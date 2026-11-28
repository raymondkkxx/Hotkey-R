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


def detect_python_env(target_dir: str) -> tuple[bool, str, str]:
  """检测目标目录本身是否为独立的 Python 运行环境/虚拟环境"""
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
  return is_env, python_exe, site_packages


def format_distribution_line(dist) -> tuple[str, str]:
  """智能格式化单个依赖包条目，自动识别外部直链、spaCy 模型及 CUDA 后缀"""
  name = dist.metadata.get("Name", "").strip()
  version = dist.version.strip()
  if not name:
    return "", ""

  cuda_tag = ""
  if name.lower() == "torch" and "+cu" in version:
    match = re.search(r"\+(cu\d+)", version)
    if match:
      cuda_tag = match.group(1)

  # 1. 检查 PEP 610 direct_url.json（保留从 GitHub / 自定义 URL 安装的包）
  try:
    direct_url_raw = dist.read_text("direct_url.json")
    if direct_url_raw:
      info = json.loads(direct_url_raw)
      url = info.get("url", "")
      if url.startswith(("http://", "https://")) and "pypi.org" not in url:
        vcs_info = info.get("vcs_info")
        if vcs_info and vcs_info.get("vcs") == "git":
          commit = vcs_info.get("commit_id", "")
          git_url = f"git+{url}@{commit}" if commit else f"git+{url}"
          return f"{name} @ {git_url}", cuda_tag
        return f"{name} @ {url}", cuda_tag
  except Exception:
    pass

  # 2. 自动识别 spaCy 语言模型（如 en_core_web_sm, zh_core_web_sm 等）
  norm_name = name.replace("-", "_")
  if re.match(
      r"^[a-z]{2}_(core|ent|dep|sent)_(web|news|wiki|ud)_(sm|md|lg|trf)$",
      norm_name,
  ):
    spacy_url = (
        f"https://github.com/explosion/spacy-models/releases/download/"
        f"{norm_name}-{version}/{norm_name}-{version}-py3-none-any.whl"
    )
    return f"{norm_name} @ {spacy_url}", cuda_tag

  return f"{name}=={version}", cuda_tag


class RequirementsExporterApp:

  def __init__(self, root: tk.Tk):
    self.root = root
    self.root.title("Python 依赖一键导出工具 (Requirements Exporter)")
    self.root.geometry("650x530")
    self.root.resizable(False, False)

    self.source_dir_var = tk.StringVar()
    self.output_dir_var = tk.StringVar(value=get_desktop_path())
    self.prefix_name_var = tk.BooleanVar(value=False)
    self.ignore_venv_var = tk.BooleanVar(value=True)

    self._build_ui()

  def _build_ui(self):
    main_frame = ttk.Frame(self.root, padding="20")
    main_frame.pack(fill=tk.BOTH, expand=True)

    ttk.Label(
        main_frame,
        text="1. 选择 Python 项目文件夹（或便携版 Python 环境目录）：",
        font=("Microsoft YaHei", 10, "bold"),
    ).pack(anchor=tk.W, pady=(0, 5))
    src_frame = ttk.Frame(main_frame)
    src_frame.pack(fill=tk.X, pady=(0, 15))

    ttk.Entry(src_frame, textvariable=self.source_dir_var, width=62).pack(
        side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8)
    )
    ttk.Button(
        src_frame, text="选择文件夹...", command=self._choose_source_dir
    ).pack(side=tk.RIGHT)

    ttk.Label(
        main_frame,
        text="2. 选择导出保存位置（默认桌面）：",
        font=("Microsoft YaHei", 10, "bold"),
    ).pack(anchor=tk.W, pady=(0, 5))
    dst_frame = ttk.Frame(main_frame)
    dst_frame.pack(fill=tk.X, pady=(0, 15))

    ttk.Entry(dst_frame, textvariable=self.output_dir_var, width=62).pack(
        side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8)
    )
    ttk.Button(
        dst_frame, text="更改位置...", command=self._choose_output_dir
    ).pack(side=tk.RIGHT)

    opt_frame = ttk.LabelFrame(main_frame, text="导出选项", padding="10")
    opt_frame.pack(fill=tk.X, pady=(0, 15))

    ttk.Checkbutton(
        opt_frame,
        text="在文件名中添加项目文件夹前缀（如：KokoroTTS_requirements.txt，防止覆盖桌面同名文件）",
        variable=self.prefix_name_var,
    ).pack(anchor=tk.W, pady=(0, 4))

    ttk.Checkbutton(
        opt_frame,
        text="自动跳过虚拟环境与内置依赖目录（venv / Lib / site-packages / .git，强烈建议开启）",
        variable=self.ignore_venv_var,
    ).pack(anchor=tk.W)

    btn_frame = ttk.Frame(main_frame)
    btn_frame.pack(fill=tk.X, pady=(0, 15))

    self.export_btn = ttk.Button(
        btn_frame,
        text="🚀 一键生成 requirements.txt",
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

    ttk.Label(
        main_frame,
        text="执行日志与生成结果预览：",
        font=("Microsoft YaHei", 9, "bold"),
    ).pack(anchor=tk.W, pady=(0, 5))
    self.log_box = scrolledtext.ScrolledText(
        main_frame, height=12, font=("Consolas", 9), state=tk.DISABLED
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
        title="请选择 requirements.txt 的保存位置",
        initialdir=self.output_dir_var.get(),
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
  ) -> list[str]:
    """直接从独立 Python 运行环境提取所有已安装包（自动兼容 spaCy 模型、GitHub 源与 CUDA 源）"""
    packages = set()
    cuda_tag = ""

    # 优先直接扫描 site-packages（支持跨 Python 版本读取元数据且能解析 direct_url.json）
    if site_packages and os.path.isdir(site_packages):
      for dist in importlib.metadata.distributions(path=[site_packages]):
        line, detected_cuda = format_distribution_line(dist)
        if line:
          packages.add(line)
        if detected_cuda:
          cuda_tag = detected_cuda

    # 若未定位到 site-packages，则通过目标环境的 python.exe 提取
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
            packages.add(line.strip())

    sorted_pkgs = sorted(packages, key=str.lower)

    # 若检测到 PyTorch GPU 版本，自动在文件头添加对应的 PyTorch 索引源
    if cuda_tag:
      self._log(f"⚡ 检测到 PyTorch GPU ({cuda_tag})，已自动注入对应索引源！")
      sorted_pkgs.insert(
          0, f"--extra-index-url https://download.pytorch.org/whl/{cuda_tag}"
      )

    for pkg in sorted_pkgs:
      if " @ https://" in pkg:
        self._log(f"🔗 已自动保留外部直链包: {pkg.split(' @ ')[0]}")

    return sorted_pkgs

  def _prepare_clean_utf8_workspace(self, source_dir: str, temp_dir: str) -> int:
    """将项目源码中的 .py 文件安全转码为 UTF-8 放入临时目录，跳过所有运行环境目录"""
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
          is_sub_env, _, _ = detect_python_env(sub_path)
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

        text, used_enc = decode_bytes_safely(raw_bytes)
        if used_enc not in ("utf-8", "utf-8-sig"):
          self._log(f"ℹ️ 自动兼容非 UTF-8 编码文件 ({used_enc}): {rel_path}")

        with open(dst_file, "w", encoding="utf-8") as f:
          f.write(text)

        py_count += 1

    return py_count

  def _run_export(self, source_dir: str, output_dir: str):
    try:
      project_name = os.path.basename(os.path.abspath(source_dir))
      filename = (
          f"{project_name}_requirements.txt"
          if self.prefix_name_var.get()
          else "requirements.txt"
      )
      output_path = os.path.join(output_dir, filename)

      self._log(f"🔍 正在分析文件夹: {source_dir}")
      self._log(f"💾 目标保存路径: {output_path}\n")

      is_env, python_exe, site_packages = detect_python_env(source_dir)

      if is_env:
        self._log("📦 检测到目标为独立 Python 运行环境目录，正在提取并转换依赖格式...")
        pkg_list = self._export_from_python_env(python_exe, site_packages)
        content = "\n".join(pkg_list)
        with open(output_path, "w", encoding="utf-8") as f:
          f.write(content + ("\n" if content else ""))

      else:
        if importlib.util.find_spec("pipreqs") is None:
          self._log("⏳ 检测到当前环境未安装 pipreqs，正在自动安装...")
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
          self._log("✅ pipreqs 安装成功！\n")

        with tempfile.TemporaryDirectory() as temp_dir:
          py_count = self._prepare_clean_utf8_workspace(source_dir, temp_dir)
          if py_count == 0:
            self._log("⚠️ 未在该文件夹下找到任何业务 .py 文件。")
            return

          self._log(
              f"⏳ 共发现 {py_count} 个业务 Python 文件，正在匹配依赖版本号...\n"
          )

          cmd = [
              sys.executable,
              "-c",
              "from pipreqs.pipreqs import main; main()",
              temp_dir,
              "--encoding=utf8",
              "--force",
              "--savepath",
              output_path,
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
            self._log(f"❌ 导出过程中出现异常：\n{proc.stderr or proc.stdout}")
            return

      self._log("\n🎉 导出成功！生成内容如下：")
      self._log("-" * 45)
      if os.path.exists(output_path):
        with open(output_path, "r", encoding="utf-8") as f:
          content = f.read().strip()
        self._log(
            content
            if content
            else "（未检测到任何第三方依赖库，仅使用了 Python 标准库）"
        )
      self._log("-" * 45)

      self.root.after(0, lambda: self.open_dir_btn.config(state=tk.NORMAL))
      self.root.after(
          0,
          lambda: messagebox.showinfo("导出完成", f"依赖清单已保存至：\n{output_path}"),
      )

    except subprocess.TimeoutExpired:
      self._log("❌ 操作超时（超过 60 秒）：可能是网络连接 PyPI 过慢，或选择的目录过大。")
    except Exception as e:
      self._log(f"❌ 发生未知错误：{str(e)}")
    finally:
      self.root.after(0, lambda: self.export_btn.config(state=tk.NORMAL))


if __name__ == "__main__":
  root = tk.Tk()
  app = RequirementsExporterApp(root)
  root.mainloop()