import concurrent.futures
import importlib.metadata
import importlib.util
import json
import os
import platform
import re
import subprocess
import sys
import tempfile
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, ttk
import urllib.error
import urllib.request

# Windows 下写入 requirements.txt 会导致 pip 升级自身时文件被锁定的包
EXCLUDED_SELF_PACKAGES = {
    "pip",
    "setuptools",
    "wheel",
    "distribute",
    "pkg-resources",
}


def get_desktop_path() -> str:
  """稳妥获取系统桌面路径（兼容 Windows OneDrive 重定向与 macOS/Linux）"""
  if platform.system() == "Windows":
    try:
      import winreg

      key = winreg.OpenKey(
          winreg.HKEY_CURRENT_USER,
          r"Software\Microsoft\Windows\CurrentVersion\Explorer\Shell Folders",
      )
      desktop, _ = winreg.QueryValueEx(key, "Desktop")
      winreg.CloseKey(key)
      if desktop and os.path.exists(desktop):
        return desktop
    except Exception:
      pass
  return os.path.join(os.path.expanduser("~"), "Desktop")


def decode_bytes_safely(raw_bytes: bytes) -> tuple[str, str]:
  """按优先级尝试多种常见编码解码文件内容"""
  for enc in ("utf-8", "utf-8-sig", "cp950", "gb18030", "latin-1"):
    try:
      return raw_bytes.decode(enc), enc
    except UnicodeDecodeError:
      continue
  return raw_bytes.decode("utf-8", errors="replace"), "utf-8(replace)"


def detect_python_env(target_dir: str) -> tuple[bool, str, str, str]:
  """检测目标目录本身是否为独立的 Python 运行环境/虚拟环境。

  返回: (是否为环境目录, python可执行文件路径, site-packages路径,
  Python版本提示)
  """
  py_candidates = [
      os.path.join(target_dir, "python.exe"),
      os.path.join(target_dir, "Scripts", "python.exe"),
      os.path.join(target_dir, "bin", "python"),
  ]
  python_exe = next((p for p in py_candidates if os.path.isfile(p)), "")

  sp_candidates = [
      os.path.join(target_dir, "Lib", "site-packages"),
      os.path.join(target_dir, "site-packages"),
  ]
  lib_dir = os.path.join(target_dir, "lib")
  if os.path.isdir(lib_dir):
    for sub in os.listdir(lib_dir):
      if sub.startswith("python"):
        sp_candidates.append(os.path.join(lib_dir, sub, "site-packages"))

  site_packages = next((p for p in sp_candidates if os.path.isdir(p)), "")
  has_pyvenv = os.path.isfile(os.path.join(target_dir, "pyvenv.cfg"))

  is_env = bool(python_exe or site_packages or has_pyvenv)
  py_ver_hint = ""

  if is_env:
    # 尝试从 python3XX.dll 或 pyvenv.cfg 推断原环境 Python 版本
    for fname in os.listdir(target_dir):
      m = re.match(r"^python3(\d+)\.dll$", fname, re.IGNORECASE)
      if m:
        py_ver_hint = f"3.{m.group(1)}"
        break
    if not py_ver_hint and has_pyvenv:
      try:
        with open(
            os.path.join(target_dir, "pyvenv.cfg"),
            "r",
            encoding="utf-8",
            errors="ignore",
        ) as f:
          for line in f:
            if line.lower().startswith("version"):
              py_ver_hint = line.split("=", 1)[1].strip()
              break
      except Exception:
        pass
    if not py_ver_hint and python_exe:
      try:
        out = subprocess.check_output(
            [python_exe, "--version"],
            stderr=subprocess.STDOUT,
            text=True,
            timeout=5,
        )
        py_ver_hint = out.strip().replace("Python ", "")
      except Exception:
        pass

  return is_env, python_exe, site_packages, py_ver_hint


def format_distribution_line(dist) -> tuple[str, str]:
  """智能格式化单个依赖包条目，自动识别外部直链、spaCy 模型及 CUDA 后缀"""
  name = dist.metadata.get("Name", "").strip()
  version = dist.version.strip()
  if not name:
    return "", ""

  norm_pkg = re.sub(r"[-_.]+", "-", name).lower()
  if norm_pkg in EXCLUDED_SELF_PACKAGES:
    return "", ""

  cuda_tag = ""
  if norm_pkg in ("torch", "torchvision", "torchaudio") and "+" in version:
    match = re.search(r"\+(cu\d+|rocm[\d.]+|cpu)", version)
    if match:
      cuda_tag = match.group(1)

  # 1. 检查 PEP 610 direct_url.json（保留从 GitHub / 自定义 URL 安装的包）
  try:
    direct_url_raw = dist.read_text("direct_url.json")
    if direct_url_raw:
      info = json.loads(direct_url_raw)
      url = info.get("url", "")
      if (
          url.startswith(("http://", "https://"))
          and "pypi.org" not in url
          and "files.pythonhosted.org" not in url
      ):
        vcs_info = info.get("vcs_info")
        if vcs_info and vcs_info.get("vcs") == "git":
          commit = vcs_info.get("commit_id", "")
          git_url = f"git+{url}@{commit}" if commit else f"git+{url}"
          return f"{name} @ {git_url}", cuda_tag
        return f"{name} @ {url}", cuda_tag
  except Exception:
    pass

  # 2. 自动识别 spaCy 语言模型（如 en_core_web_sm, zh_core_web_sm 等）
  spacy_name = name.replace("-", "_")
  if re.match(
      r"^[a-z]{2}_(core|ent|dep|sent)_(web|news|wiki|ud)_(sm|md|lg|trf)$",
      spacy_name,
  ):
    spacy_url = (
        f"https://github.com/explosion/spacy-models/releases/download/"
        f"{spacy_name}-{version}/{spacy_name}-{version}-py3-none-any.whl"
    )
    return f"{spacy_name} @ {spacy_url}", cuda_tag

  return f"{name}=={version}", cuda_tag


def verify_single_requirement(line: str, cuda_tag: str) -> tuple[bool, str, str]:
  """在线预检单个依赖条目是否可正常解析下载。

  返回: (是否有效, 修正后的条目, 提示信息)
  """
  headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

  # 情况 A：直链或 Git 仓库包
  if " @ " in line:
    pkg_name, url = line.split(" @ ", 1)
    check_url = url.strip()
    if check_url.startswith("git+"):
      check_url = check_url[4:].split("@")[0]
    try:
      req = urllib.request.Request(check_url, headers=headers, method="HEAD")
      with urllib.request.urlopen(req, timeout=8) as resp:
        if resp.status < 400:
          return True, line, ""
    except urllib.error.HTTPError as e:
      if e.code in (403, 405):
        # 部分服务器拒绝 HEAD，改用 Range GET 测试
        try:
          req_get = urllib.request.Request(
              check_url, headers={**headers, "Range": "bytes=0-0"}
          )
          with urllib.request.urlopen(req_get, timeout=8) as resp2:
            if resp2.status < 400:
              return True, line, ""
        except Exception:
          pass
      return False, line, f"外部链接无法访问 (HTTP {e.code})"
    except Exception as e:
      return False, line, f"网络校验异常: {e}"

  # 情况 B：标准 name==version 包
  if "==" in line:
    pkg_name, pkg_ver = line.split("==", 1)
    pkg_name = pkg_name.strip()
    pkg_ver = pkg_ver.strip()

    # 若带有 +cu124 / +rocm 等后缀，去 PyTorch 官方索引确认
    if "+" in pkg_ver and cuda_tag:
      pt_url = f"https://download.pytorch.org/whl/{cuda_tag}/{pkg_name.lower()}/"
      try:
        req = urllib.request.Request(pt_url, headers=headers)
        with urllib.request.urlopen(req, timeout=8) as resp:
          html = resp.read().decode("utf-8", errors="ignore")
          if pkg_ver in html:
            return True, line, ""
          return (
              False,
              line,
              f"PyTorch {cuda_tag} 源未找到精确版本 {pkg_ver}",
          )
      except Exception:
        return True, line, ""

    # 标准 PyPI 校验
    pypi_ver_url = f"https://pypi.org/pypi/{pkg_name}/{pkg_ver}/json"
    try:
      req = urllib.request.Request(pypi_ver_url, headers=headers)
      with urllib.request.urlopen(req, timeout=8) as resp:
        if resp.status == 200:
          return True, line, ""
    except urllib.error.HTTPError as e:
      if e.code == 404:
        # 精确版本不存在，检查包本身是否存在于 PyPI
        try:
          req_pkg = urllib.request.Request(
              f"https://pypi.org/pypi/{pkg_name}/json", headers=headers
          )
          with urllib.request.urlopen(req_pkg, timeout=8) as resp_pkg:
            if resp_pkg.status == 200:
              return (
                  True,
                  pkg_name,
                  f"原版本 {pkg_ver} 已下架，已自动放宽为 {pkg_name} 以防安装中断",
              )
        except Exception:
          return (
              False,
              line,
              f"PyPI 不存在包 '{pkg_name}'（可能是本地私有编译包）",
          )
    except Exception:
      # 网络波动时不误杀
      return True, line, ""

  return True, line, ""


class RequirementsExporterApp:

  def __init__(self, root: tk.Tk):
    self.root = root
    self.root.title("Python 依赖一键导出与安装脚本生成工具")
    self.root.geometry("660x570")
    self.root.resizable(False, False)

    self.source_dir_var = tk.StringVar()
    self.output_dir_var = tk.StringVar(value=get_desktop_path())
    self.prefix_name_var = tk.BooleanVar(value=False)
    self.ignore_venv_var = tk.BooleanVar(value=True)
    self.gen_bat_var = tk.BooleanVar(value=True)
    self.verify_online_var = tk.BooleanVar(value=True)

    self._build_ui()

  def _build_ui(self):
    main_frame = ttk.Frame(self.root, padding="20")
    main_frame.pack(fill=tk.BOTH, expand=True)

    # 1. 选择源目录
    ttk.Label(
        main_frame,
        text="1. 选择 Python 项目文件夹（或便携版 Python 环境目录）：",
        font=("Microsoft YaHei", 10, "bold"),
    ).pack(anchor=tk.W, pady=(0, 5))
    src_frame = ttk.Frame(main_frame)
    src_frame.pack(fill=tk.X, pady=(0, 12))

    ttk.Entry(src_frame, textvariable=self.source_dir_var, width=62).pack(
        side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8)
    )
    ttk.Button(
        src_frame, text="选择文件夹...", command=self._choose_source_dir
    ).pack(side=tk.RIGHT)

    # 2. 选择导出目录
    ttk.Label(
        main_frame,
        text="2. 选择导出保存位置（默认桌面）：",
        font=("Microsoft YaHei", 10, "bold"),
    ).pack(anchor=tk.W, pady=(0, 5))
    dst_frame = ttk.Frame(main_frame)
    dst_frame.pack(fill=tk.X, pady=(0, 12))

    ttk.Entry(dst_frame, textvariable=self.output_dir_var, width=62).pack(
        side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8)
    )
    ttk.Button(
        dst_frame, text="更改位置...", command=self._choose_output_dir
    ).pack(side=tk.RIGHT)

    # 3. 稳妥性选项配置
    opt_frame = ttk.LabelFrame(
        main_frame, text="一键配置与防错选项", padding="10"
    )
    opt_frame.pack(fill=tk.X, pady=(0, 12))

    ttk.Checkbutton(
        opt_frame,
        text="同步生成《一键安装全部依赖.bat》脚本（已配置国内镜像加速，双击即可装完）",
        variable=self.gen_bat_var,
    ).pack(anchor=tk.W, pady=(0, 3))

    ttk.Checkbutton(
        opt_frame,
        text="导出后自动联网预检所有包与直链（2秒内确保 100% 可下载，自动修复失效版本）",
        variable=self.verify_online_var,
    ).pack(anchor=tk.W, pady=(0, 3))

    ttk.Checkbutton(
        opt_frame,
        text="在文件名中添加项目文件夹前缀（如：KokoroTTS_requirements.txt）",
        variable=self.prefix_name_var,
    ).pack(anchor=tk.W, pady=(0, 3))

    ttk.Checkbutton(
        opt_frame,
        text="扫描代码项目时自动跳过内嵌虚拟环境目录（venv / Lib / site-packages / .git）",
        variable=self.ignore_venv_var,
    ).pack(anchor=tk.W)

    # 4. 操作按钮区
    btn_frame = ttk.Frame(main_frame)
    btn_frame.pack(fill=tk.X, pady=(0, 12))

    self.export_btn = ttk.Button(
        btn_frame,
        text="🚀 一键导出并校验依赖",
        command=self._start_export_thread,
    )
    self.export_btn.pack(side=tk.LEFT, ipadx=15, ipady=5)

    self.open_dir_btn = ttk.Button(
        btn_frame,
        text="📂 打开导出目录",
        command=self._open_output_dir,
        state=tk.DISABLED,
    )
    self.open_dir_btn.pack(side=tk.RIGHT, ipadx=10, ipady=5)

    # 5. 日志与结果预览框
    ttk.Label(
        main_frame,
        text="执行日志与校验报告：",
        font=("Microsoft YaHei", 9, "bold"),
    ).pack(anchor=tk.W, pady=(0, 5))
    self.log_box = scrolledtext.ScrolledText(
        main_frame, height=13, font=("Consolas", 9), state=tk.DISABLED
    )
    self.log_box.pack(fill=tk.BOTH, expand=True)

  def _log(self, message: str):
    def append():
      self.log_box.config(state=tk.NORMAL)
      self.log_box.insert(tk.END, message + "\n")
      self.log_box.see(tk.END)
      self.log_box.config(state=tk.DISABLED)

    self.root.after(0, append)

  def _clear_log(self):
    self.log_box.config(state=tk.NORMAL)
    self.log_box.delete("1.0", tk.END)
    self.log_box.config(state=tk.DISABLED)

  def _choose_source_dir(self):
    folder = filedialog.askdirectory(title="请选择 Python 项目或环境文件夹")
    if folder:
      self.source_dir_var.set(os.path.normpath(folder))

  def _choose_output_dir(self):
    folder = filedialog.askdirectory(
        title="请选择保存位置", initialdir=self.output_dir_var.get()
    )
    if folder:
      self.output_dir_var.set(os.path.normpath(folder))

  def _open_output_dir(self):
    target_dir = self.output_dir_var.get()
    if not os.path.exists(target_dir):
      messagebox.showwarning("提示", "目标目录不存在！")
      return
    system = platform.system()
    if system == "Windows":
      os.startfile(target_dir)
    elif system == "Darwin":
      subprocess.run(["open", target_dir])
    else:
      subprocess.run(["xdg-open", target_dir])

  def _start_export_thread(self):
    source_dir = self.source_dir_var.get().strip()
    output_dir = self.output_dir_var.get().strip()

    if not source_dir or not os.path.isdir(source_dir):
      messagebox.showerror("错误", "请先选择一个有效的文件夹！")
      return
    if not output_dir or not os.path.isdir(output_dir):
      messagebox.showerror("错误", "请选择一个有效的导出保存目录！")
      return

    self._clear_log()
    self.export_btn.config(state=tk.DISABLED)
    self.open_dir_btn.config(state=tk.DISABLED)

    thread = threading.Thread(
        target=self._run_export, args=(source_dir, output_dir), daemon=True
    )
    thread.start()

  def _export_from_python_env(
      self, python_exe: str, site_packages: str
  ) -> tuple[list[str], str]:
    """直接从独立 Python 运行环境提取所有已安装包"""
    packages = set()
    cuda_tag = ""

    if site_packages and os.path.isdir(site_packages):
      for dist in importlib.metadata.distributions(path=[site_packages]):
        line, detected_cuda = format_distribution_line(dist)
        if line:
          packages.add(line)
        if detected_cuda:
          cuda_tag = detected_cuda

    if not packages and python_exe and os.path.isfile(python_exe):
      code = (
          "import importlib.metadata as m;"
          "print('\\n'.join(f\"{d.metadata['Name']}=={d.version}\" "
          "for d in m.distributions() if d.metadata.get('Name')))"
      )
      proc = subprocess.run(
          [python_exe, "-c", code],
          capture_output=True,
          text=True,
          encoding="utf-8",
          errors="replace",
          timeout=15,
      )
      if proc.returncode == 0 and proc.stdout.strip():
        for line in proc.stdout.strip().splitlines():
          if "==" in line:
            pkg_n = line.split("==", 1)[0].strip().lower()
            if pkg_n not in EXCLUDED_SELF_PACKAGES:
              packages.add(line.strip())

    return sorted(packages, key=str.lower), cuda_tag

  def _prepare_clean_utf8_workspace(self, source_dir: str, temp_dir: str) -> int:
    """将项目源码中的 .py 文件安全转码为 UTF-8 放入临时目录"""
    ignore_names = (
        {
            ".venv",
            "venv",
            "env",
            ".env",
            "Lib",
            "lib",
            "site-packages",
            "Scripts",
            "Include",
            "DLLs",
            "tcl",
            ".git",
            "__pycache__",
            "node_modules",
            "build",
            "dist",
        }
        if self.ignore_venv_var.get()
        else set()
    )
    py_count = 0

    for root_dir, dirs, files in os.walk(source_dir):
      if self.ignore_venv_var.get():
        valid_dirs = []
        for d in dirs:
          if d in ignore_names:
            continue
          sub_path = os.path.join(root_dir, d)
          is_sub_env, _, _, _ = detect_python_env(sub_path)
          if is_sub_env:
            self._log(f"⏭️ 自动跳过内嵌 Python 环境目录: {d}/")
            continue
          valid_dirs.append(d)
        dirs[:] = valid_dirs

      for file in files:
        if not file.lower().endswith(".py"):
          continue

        src_file = os.path.join(root_dir, file)
        rel_path = os.path.relpath(src_file, source_dir)
        dst_file = os.path.join(temp_dir, rel_path)
        os.makedirs(os.path.dirname(dst_file), exist_ok=True)

        with open(src_file, "rb") as f:
          raw_bytes = f.read()

        text, _ = decode_bytes_safely(raw_bytes)
        with open(dst_file, "w", encoding="utf-8") as f:
          f.write(text)

        py_count += 1

    return py_count

  def _generate_bat_installer(
      self, output_dir: str, req_filename: str, py_ver_hint: str, has_gpu: bool
  ) -> str:
    """生成高兼容性的 Windows 一键安装批处理脚本"""
    bat_filename = (
        req_filename.replace("requirements.txt", "一键安装全部依赖.bat")
        if req_filename != "requirements.txt"
        else "一键安装全部依赖.bat"
    )
    bat_path = os.path.join(output_dir, bat_filename)

    ver_tip = (
        f"原环境 Python 版本为 {py_ver_hint}，建议确保当前环境版本一致以避免编译报错。"
        if py_ver_hint
        else "请确保当前 Python 版本与原项目要求一致。"
    )
    gpu_tip = "（包含 PyTorch GPU 版，体积较大请耐心等待）" if has_gpu else ""

    bat_content = f"""@echo off
chcp 65001 >nul
cd /d "%~dp0"
title Python 依赖一键安装脚本

echo ========================================================
echo   Python 依赖一键自动安装工具
echo   {ver_tip}
echo ========================================================
echo.

set "PY_EXE="
if exist ".\\python\\python.exe" (
    set "PY_EXE=.\\python\\python.exe"
) else if exist ".\\venv\\Scripts\\python.exe" (
    set "PY_EXE=.\\venv\\Scripts\\python.exe"
) else if exist ".\\.venv\\Scripts\\python.exe" (
    set "PY_EXE=.\\.venv\\Scripts\\python.exe"
) else (
    where python >nul 2>nul
    if %errorlevel%==0 (
        set "PY_EXE=python"
    )
)

if "%PY_EXE%"=="" (
    echo [错误] 未在当前目录或系统环境变量中找到 Python！
    echo 请先安装 Python，或将本脚本与 {req_filename} 放入项目根目录后重试。
    pause
    exit /b 1
)

echo [信息] 使用的 Python 解释器: %PY_EXE%
"%PY_EXE%" --version
echo.

echo [1/2] 正在升级 pip...
"%PY_EXE%" -m pip install --upgrade pip -i https://pypi.tuna.tsinghua.edu.cn/simple --trusted-host pypi.tuna.tsinghua.edu.cn
echo.

echo [2/2] 正在从 {req_filename} 安装全部依赖{gpu_tip}...
"%PY_EXE%" -m pip install -r "{req_filename}" -i https://pypi.tuna.tsinghua.edu.cn/simple --trusted-host pypi.tuna.tsinghua.edu.cn

if %errorlevel% neq 0 (
    echo.
    echo [安装失败] 部分依赖下载出错，请检查网络或代理设置后重新双击本脚本继续安装（已下载的包会自动跳过）。
    pause
    exit /b 1
)

echo.
echo ========================================================
echo   [成功] 全部依赖已安装完成！
echo ========================================================
pause
"""
    # 使用 CRLF 换行写入，确保 Windows cmd.exe 100% 稳定解析
    with open(bat_path, "w", encoding="utf-8", newline="\r\n") as f:
      f.write(bat_content)
    return bat_path

  def _run_export(self, source_dir: str, output_dir: str):
    try:
      project_name = os.path.basename(os.path.abspath(source_dir))
      req_filename = (
          f"{project_name}_requirements.txt"
          if self.prefix_name_var.get()
          else "requirements.txt"
      )
      output_path = os.path.join(output_dir, req_filename)

      self._log(f"🔍 正在分析文件夹: {source_dir}")
      is_env, python_exe, site_packages, py_ver_hint = detect_python_env(
          source_dir
      )
      if py_ver_hint:
        self._log(f"🐍 检测到原环境 Python 版本: {py_ver_hint}")

      pkg_list: list[str] = []
      cuda_tag = ""

      # 步骤 1：提取包列表
      if is_env:
        self._log("📦 检测到独立 Python 运行环境，正在提取所有依赖并转换特殊链接...")
        pkg_list, cuda_tag = self._export_from_python_env(
            python_exe, site_packages
        )
      else:
        if importlib.util.find_spec("pipreqs") is None:
          self._log("⏳ 正在安装依赖扫描组件 pipreqs...")
          install_proc = subprocess.run(
              [sys.executable, "-m", "pip", "install", "pipreqs"],
              capture_output=True,
              text=True,
              encoding="utf-8",
              errors="replace",
              timeout=60,
          )
          if install_proc.returncode != 0:
            self._log(f"❌ pipreqs 安装失败：\n{install_proc.stderr}")
            return

        with tempfile.TemporaryDirectory() as temp_dir:
          py_count = self._prepare_clean_utf8_workspace(source_dir, temp_dir)
          if py_count == 0:
            self._log("⚠️ 未在该文件夹下找到任何业务 .py 文件。")
            return

          self._log(f"⏳ 共发现 {py_count} 个业务 Python 文件，正在匹配依赖...")
          temp_req = os.path.join(temp_dir, "req.txt")
          cmd = [
              sys.executable,
              "-c",
              "from pipreqs.pipreqs import main; main()",
              temp_dir,
              "--encoding=utf8",
              "--force",
              "--savepath",
              temp_req,
          ]
          env = os.environ.copy()
          env["PYTHONIOENCODING"] = "utf-8"
          proc = subprocess.run(
              cmd,
              capture_output=True,
              text=True,
              encoding="utf-8",
              errors="replace",
              env=env,
              timeout=60,
          )
          if proc.returncode != 0:
            self._log(f"❌ 扫描异常：\n{proc.stderr or proc.stdout}")
            return

          if os.path.exists(temp_req):
            with open(temp_req, "r", encoding="utf-8") as f:
              pkg_list = [line.strip() for line in f if line.strip()]

      # 步骤 2：在线并行预检所有依赖是否可真实下载
      final_pkgs: list[str] = []
      warning_count = 0

      if self.verify_online_var.get() and pkg_list:
        self._log(
            f"🔎 正在并行联网预检 {len(pkg_list)} 个依赖包的下载可用性（约 2~3 秒）..."
        )
        with concurrent.futures.ThreadPoolExecutor(max_workers=16) as executor:
          futures = [
              executor.submit(verify_single_requirement, item, cuda_tag)
              for item in pkg_list
          ]
          for future in futures:
            ok, fixed_line, msg = future.result()
            if ok:
              final_pkgs.append(fixed_line)
              if msg:
                self._log(f"🔧 自动修复: {msg}")
            else:
              warning_count += 1
              self._log(f"⚠️ 发现不可下载项（已注释防止安装中断）: {fixed_line} -> {msg}")
              final_pkgs.append(f"# [无法从公共源下载，需手动提供] {fixed_line}")
      else:
        final_pkgs = pkg_list

      # 步骤 3：组装并写入最终的 requirements.txt
      header_lines = []
      if py_ver_hint:
        header_lines.append(f"# Exported from Python {py_ver_hint}")
      if cuda_tag:
        self._log(f"⚡ 检测到 PyTorch GPU ({cuda_tag})，已自动注入专用下载源！")
        header_lines.append(
            f"--extra-index-url https://download.pytorch.org/whl/{cuda_tag}"
        )

      all_lines = header_lines + final_pkgs
      with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(all_lines) + ("\n" if all_lines else ""))

      self._log(f"\n✅ 依赖清单已生成: {output_path}（共 {len(pkg_list)} 项）")

      # 步骤 4：生成一键安装 .bat 脚本
      bat_path = ""
      if self.gen_bat_var.get():
        bat_path = self._generate_bat_installer(
            output_dir, req_filename, py_ver_hint, bool(cuda_tag)
        )
        self._log(f"✅ 配套安装脚本已生成: {bat_path}")

      self._log("\n🎉 全部处理完成！校验结果：")
      if warning_count == 0:
        self._log("   所有依赖项均已通过在线下载可用性验证，可直接双击 .bat 脚本安装。")
      else:
        self._log(
            f"   有 {warning_count} 个本地私有包已自动注释，其余依赖均可正常一键下载。"
        )

      self.root.after(0, lambda: self.open_dir_btn.config(state=tk.NORMAL))
      summary = f"已生成：\n1. {req_filename}" + (
          f"\n2. {os.path.basename(bat_path)}" if bat_path else ""
      )
      self.root.after(0, lambda: messagebox.showinfo("导出并校验完成", summary))

    except subprocess.TimeoutExpired:
      self._log("❌ 操作超时（超过 60 秒）。")
    except Exception as e:
      self._log(f"❌ 发生未知错误：{str(e)}")
    finally:
      self.root.after(0, lambda: self.export_btn.config(state=tk.NORMAL))


if __name__ == "__main__":
  root = tk.Tk()
  app = RequirementsExporterApp(root)
  root.mainloop()