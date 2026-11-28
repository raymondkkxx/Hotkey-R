# -*- coding: utf-8 -*-
import sys
import os
import re
import json
import webbrowser
from urllib.parse import quote, urlparse

# ==============================================================================
#                      【Qt 框架动态兼容层 (PyQt6 / PyQt5 / PySide6)】
# ==============================================================================
QT_LIB = None
try:
    from PyQt6.QtWidgets import (
        QApplication, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QGridLayout,
        QListWidget, QLabel, QLineEdit, QRadioButton, QButtonGroup,
        QTextEdit, QTextBrowser, QPushButton, QMessageBox, QFrame, QSplitter
    )
    from PyQt6.QtCore import Qt
    QT_LIB = "PyQt6"
except ImportError:
    try:
        from PyQt5.QtWidgets import (
            QApplication, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QGridLayout,
            QListWidget, QLabel, QLineEdit, QRadioButton, QButtonGroup,
            QTextEdit, QTextBrowser, QPushButton, QMessageBox, QFrame, QSplitter
        )
        from PyQt5.QtCore import Qt
        QT_LIB = "PyQt5"
    except ImportError:
        try:
            from PySide6.QtWidgets import (
                QApplication, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QGridLayout,
                QListWidget, QLabel, QLineEdit, QRadioButton, QButtonGroup,
                QTextEdit, QTextBrowser, QPushButton, QMessageBox, QFrame, QSplitter
            )
            from PySide6.QtCore import Qt
            QT_LIB = "PySide6"
        except ImportError:
            print("【错误】未检测到 PyQt6 / PyQt5 / PySide6，请运行: pip install PyQt6")
            sys.exit(1)

# ==============================================================================
#                      【常量、镜像查询地址与默认预设配置】
# ==============================================================================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PATH_PRESETS_JSON = os.path.join(BASE_DIR, "presets.json")
PATH_ACTIVE_PROMPT = os.path.join(BASE_DIR, "active_prompt.txt")
PATH_TRIGGER_FLAG = os.path.join(BASE_DIR, "trigger_prompt.flag")

PRIMARY_SITE_KEY = "anna"
SITE_DISPLAY_NAME = "Anna's Archive"
SEARCH_PATH_SUFFIX = "/search?q="

DEFAULT_ZLIBRARY_URL = "https://1lib.sk/"
DEFAULT_ANNA_URL = "https://annas-archive.gl/"

DEFAULT_PRESETS = [
    {
        "name": "原样搜索（无前后缀）",
        "mode": "suffix",
        "content": ""
    },
    {
        "name": "EPUB 电子书优先",
        "mode": "suffix",
        "content": "epub"
    },
    {
        "name": "PDF 高清版",
        "mode": "suffix",
        "content": "pdf"
    },
    {
        "name": "中文版检索",
        "mode": "suffix",
        "content": "中文"
    },
    {
        "name": "英文原版检索",
        "mode": "suffix",
        "content": "English"
    },
    {
        "name": "AZW3 / Kindle 格式",
        "mode": "suffix",
        "content": "azw3"
    },
    {
        "name": "第2版 / 修订版",
        "mode": "suffix",
        "content": "2nd edition"
    }
]


# ==============================================================================
#           【AHK 配置文件智能定位与 Z-Library / Anna 网址热更新引擎】
# ==============================================================================
def find_project_root() -> str:
    """自动向上探测 Hotkey-R 项目根目录 (包含 Z-Config/Paths.ahk)"""
    cur = BASE_DIR
    for _ in range(8):
        if os.path.exists(os.path.join(cur, "Z-Config", "Paths.ahk")):
            return cur
        parent = os.path.dirname(cur)
        if parent == cur:
            break
        cur = parent

    fallback = r"C:\Users\raymond\Desktop\Hotkey-R"
    if os.path.exists(os.path.join(fallback, "Z-Config", "Paths.ahk")):
        return fallback
    return os.path.abspath(os.path.join(BASE_DIR, "..", ".."))


def normalize_site_url(raw_url: str) -> str:
    """规范化用户输入的镜像网址：自动补全 https://、截断搜索子路径并保留规范根域名"""
    url = raw_url.strip()
    if not url:
        return ""
    if not re.match(r"^https?://", url, re.IGNORECASE):
        url = "https://" + url
    parsed = urlparse(url)
    if not parsed.netloc:
        return ""
    scheme = parsed.scheme.lower()
    netloc = parsed.netloc.strip().rstrip("/")
    path = parsed.path.strip()
    if path in ("", "/") or re.match(r"^/(s|search)(/|$)", path, re.IGNORECASE):
        return f"{scheme}://{netloc}/"
    return f"{scheme}://{netloc}{path.rstrip('/')}/"


def read_text_preserve_meta(file_path: str):
    """读取文本文件并保留原始 UTF-8 BOM 与换行符风格"""
    with open(file_path, "rb") as f:
        raw = f.read()
    has_bom = raw.startswith(b"\xef\xbb\xbf")
    text = raw.decode("utf-8-sig" if has_bom else "utf-8")
    use_crlf = "\r\n" in text
    return text.replace("\r\n", "\n"), has_bom, use_crlf


def write_text_preserve_meta(file_path: str, text: str, has_bom: bool, use_crlf: bool):
    """写回文件并严格还原原始 BOM 与换行符，确保 AHK v2 中文零乱码"""
    out = text.replace("\r\n", "\n")
    if use_crlf:
        out = out.replace("\n", "\r\n")
    raw = out.encode("utf-8")
    if has_bom:
        raw = b"\xef\xbb\xbf" + raw
    with open(file_path, "wb") as f:
        f.write(raw)


class AhkUrlSyncManager:
    """负责读取、修改 AHK Z-Config 中的 URL_ZLibrary / URL_Anna 并通知运行中 AHK 热生效"""

    def __init__(self):
        self.project_root = find_project_root()
        self.paths_ahk = os.path.join(self.project_root, "Z-Config", "Paths.ahk")
        self.site_configs_ahk = os.path.join(self.project_root, "Z-Config", "SiteConfigs.ahk")
        self.reload_flag = os.path.join(self.project_root, "Z-Config", "url_reload.flag")

    def read_urls(self):
        z_url = DEFAULT_ZLIBRARY_URL
        a_url = DEFAULT_ANNA_URL
        if os.path.exists(self.paths_ahk):
            try:
                content, _, _ = read_text_preserve_meta(self.paths_ahk)
                m_z = re.search(r'(?m)^\s*global\s+URL_ZLibrary\s*:=\s*"([^"]+)"', content)
                m_a = re.search(r'(?m)^\s*global\s+URL_Anna\s*:=\s*"([^"]+)"', content)
                if m_z:
                    z_url = normalize_site_url(m_z.group(1)) or z_url
                if m_a:
                    a_url = normalize_site_url(m_a.group(1)) or a_url
            except Exception:
                pass
        return z_url, a_url

    def update_urls(self, zlibrary_url: str = None, anna_url: str = None):
        r"""
        将新网址写入 Z-Config\Paths.ahk 与 Z-Config\SiteConfigs.ahk，
        并生成 Z-Config\url_reload.flag 触发运行中的 AHK 150ms 内热更新。
        """
        if not os.path.exists(self.paths_ahk):
            raise FileNotFoundError(f"未找到 AHK 配置文件:\n{self.paths_ahk}")

        updates = {}
        if zlibrary_url is not None:
            norm_z = normalize_site_url(zlibrary_url)
            if not norm_z:
                raise ValueError("Z-Library 网址格式无效，请输入完整域名或网址（如 https://1lib.sk/）")
            updates["zlibrary"] = norm_z

        if anna_url is not None:
            norm_a = normalize_site_url(anna_url)
            if not norm_a:
                raise ValueError("Anna's Archive 网址格式无效，请输入完整域名或网址（如 https://annas-archive.gl/）")
            updates["anna"] = norm_a

        if not updates:
            return updates

        # 1. 更新 Z-Config\Paths.ahk
        paths_text, p_bom, p_crlf = read_text_preserve_meta(self.paths_ahk)
        if "zlibrary" in updates:
            z_val = updates["zlibrary"]
            z_pattern = r'(?m)^(\s*global\s+URL_ZLibrary\s*:=\s*")[^"]+(")'
            if re.search(z_pattern, paths_text):
                paths_text = re.sub(
                    z_pattern,
                    lambda m: m.group(1) + z_val + m.group(2),
                    paths_text,
                    count=1,
                )
            else:
                paths_text += '\nglobal URL_ZLibrary         := "' + z_val + '"\n'

        if "anna" in updates:
            a_val = updates["anna"]
            a_pattern = r'(?m)^(\s*global\s+URL_Anna\s*:=\s*")[^"]+(")'
            if re.search(a_pattern, paths_text):
                paths_text = re.sub(
                    a_pattern,
                    lambda m: m.group(1) + a_val + m.group(2),
                    paths_text,
                    count=1,
                )
            else:
                z_line = r'(?m)^(\s*global\s+URL_ZLibrary\s*:=\s*"[^"]+")$'
                if re.search(z_line, paths_text):
                    paths_text = re.sub(
                        z_line,
                        lambda m: m.group(1) + '\nglobal URL_Anna             := "' + a_val + '"',
                        paths_text,
                        count=1,
                    )
                else:
                    paths_text += '\nglobal URL_Anna             := "' + a_val + '"\n'

        write_text_preserve_meta(self.paths_ahk, paths_text, p_bom, p_crlf)

        # 2. 同步更新 Z-Config\SiteConfigs.ahk 中的搜索模板 URL
        if os.path.exists(self.site_configs_ahk):
            sc_text, s_bom, s_crlf = read_text_preserve_meta(self.site_configs_ahk)
            changed_sc = False

            if "zlibrary" in updates:
                z_search = updates["zlibrary"].rstrip("/") + "/s/{q}"
                sc_z_pat = r'("zlibrary"\s*,\s*\{[^\n\}]*?url\s*:\s*")[^"]+(")'
                if re.search(sc_z_pat, sc_text):
                    sc_text = re.sub(
                        sc_z_pat,
                        lambda m: m.group(1) + z_search + m.group(2),
                        sc_text,
                        count=1,
                    )
                    changed_sc = True

            if "anna" in updates:
                a_search = updates["anna"].rstrip("/") + "/search?q={q}"
                sc_a_pat = r'("anna"\s*,\s*\{[^\n\}]*?url\s*:\s*")[^"]+(")'
                if re.search(sc_a_pat, sc_text):
                    sc_text = re.sub(
                        sc_a_pat,
                        lambda m: m.group(1) + a_search + m.group(2),
                        sc_text,
                        count=1,
                    )
                    changed_sc = True

            if changed_sc:
                write_text_preserve_meta(self.site_configs_ahk, sc_text, s_bom, s_crlf)

        # 3. 写入热同步旗语文件，通知正在运行的 AHK 立即刷新内存全局变量
        flag_lines = [f"{k}={v}" for k, v in updates.items()]
        with open(self.reload_flag, "w", encoding="utf-8") as f:
            f.write("\n".join(flag_lines))

        return updates


# ==============================================================================
#                      【主窗口与业务逻辑】
# ==============================================================================
class AnnaPromptManager(QMainWindow):
    def __init__(self):
        super().__init__()
        self.url_sync = AhkUrlSyncManager()
        self.zlibrary_url, self.anna_url = self.url_sync.read_urls()

        self.resize(1100, 790)
        self.setMinimumSize(920, 670)
        self.presets = []
        self.active_index = 0
        self.is_loading_ui = False

        self.load_presets()
        self.setup_ui()
        self.apply_styles()
        self.update_window_title()

        # 初始化列表并选中当前激活项
        self.refresh_list(select_idx=self.active_index)
        if self.presets:
            self.on_item_selected(self.active_index)

    def get_current_site_url(self) -> str:
        return self.anna_url if PRIMARY_SITE_KEY == "anna" else self.zlibrary_url

    def get_current_search_base(self) -> str:
        return self.get_current_site_url().rstrip("/") + SEARCH_PATH_SUFFIX

    def update_window_title(self):
        host = urlparse(self.get_current_site_url()).netloc or self.get_current_site_url()
        self.setWindowTitle(f"{SITE_DISPLAY_NAME} 提示词与镜像网址管理器 ({host})")

    def setup_ui(self):
        central_widget = QWidget(self)
        self.setCentralWidget(central_widget)
        root_layout = QVBoxLayout(central_widget)
        root_layout.setContentsMargins(16, 14, 16, 14)
        root_layout.setSpacing(12)

        # ======================================================================
        # 顶部核心高亮区：1) 一眼可见的镜像速查入口 + 2) AHK 双站网址快捷更新面板
        # ======================================================================
        top_card = QFrame()
        top_card.setObjectName("mirror_hub_card")
        top_card_layout = QVBoxLayout(top_card)
        top_card_layout.setContentsMargins(14, 12, 14, 12)
        top_card_layout.setSpacing(10)

        # --- Row 1: 高对比度醒目快捷访问横幅 (open-slum.org & book.clouds.pp.ua) ---
        banner_row = QHBoxLayout()
        banner_row.setSpacing(10)

        lbl_alert = QLabel("🚨 网址失效？一键查询最新可用镜像：")
        lbl_alert.setObjectName("lbl_mirror_alert")
        banner_row.addWidget(lbl_alert)

        pointer_cursor = (
            Qt.CursorShape.PointingHandCursor
            if hasattr(Qt, "CursorShape")
            else Qt.PointingHandCursor
        )

        self.btn_open_slum = QPushButton("🔥 Open-Slum 实时镜像监控 (open-slum.org)")
        self.btn_open_slum.setObjectName("btn_mirror_primary")
        self.btn_open_slum.setCursor(pointer_cursor)
        self.btn_open_slum.setToolTip("打开 https://open-slum.org/ 查询 Z-Library 与 Anna's Archive 实时可用域名")
        self.btn_open_slum.clicked.connect(lambda: self.open_external_url("https://open-slum.org/"))
        banner_row.addWidget(self.btn_open_slum)

        self.btn_book_clouds = QPushButton("🌐 Book Clouds 镜像导航 (book.clouds.pp.ua)")
        self.btn_book_clouds.setObjectName("btn_mirror_emerald")
        self.btn_book_clouds.setCursor(pointer_cursor)
        self.btn_book_clouds.setToolTip("打开 https://book.clouds.pp.ua/ 查询可用镜像网址")
        self.btn_book_clouds.clicked.connect(lambda: self.open_external_url("https://book.clouds.pp.ua/"))
        banner_row.addWidget(self.btn_book_clouds)

        banner_row.addStretch()

        self.btn_visit_zlib = QPushButton("📚 访问 Z-Lib")
        self.btn_visit_zlib.setObjectName("btn_quick_visit")
        self.btn_visit_zlib.setCursor(pointer_cursor)
        self.btn_visit_zlib.clicked.connect(lambda: self.open_external_url(self.zlibrary_url))
        banner_row.addWidget(self.btn_visit_zlib)

        self.btn_visit_anna = QPushButton("🏛️ 访问 Anna")
        self.btn_visit_anna.setObjectName("btn_quick_visit")
        self.btn_visit_anna.setCursor(pointer_cursor)
        self.btn_visit_anna.clicked.connect(lambda: self.open_external_url(self.anna_url))
        banner_row.addWidget(self.btn_visit_anna)

        top_card_layout.addLayout(banner_row)

        # 分隔线
        divider = QFrame()
        divider.setObjectName("card_divider")
        divider.setFrameShape(QFrame.Shape.HLine if hasattr(QFrame, "Shape") else QFrame.HLine)
        top_card_layout.addWidget(divider)

        # --- Row 2: AHK Z-Library & Anna 网址一键热更新控制条 ---
        url_grid = QGridLayout()
        url_grid.setHorizontalSpacing(10)
        url_grid.setVerticalSpacing(8)

        zlib_tag = "★ Z-Library 网址:" if PRIMARY_SITE_KEY == "zlibrary" else "📚 Z-Library 网址:"
        anna_tag = "★ Anna's Archive 网址:" if PRIMARY_SITE_KEY == "anna" else "🏛️ Anna's Archive 网址:"

        lbl_zlib_url = QLabel(zlib_tag)
        lbl_zlib_url.setObjectName("lbl_url_primary" if PRIMARY_SITE_KEY == "zlibrary" else "lbl_url_title")
        self.edt_zlib_url = QLineEdit(self.zlibrary_url)
        self.edt_zlib_url.setObjectName("edt_url")
        self.edt_zlib_url.setPlaceholderText("例如：https://1lib.sk/ 或 https://z-lib.gs/")
        self.btn_update_zlib = QPushButton("⚡ 更新 AHK Z-Lib")
        self.btn_update_zlib.setObjectName("btn_update_single")
        self.btn_update_zlib.setCursor(pointer_cursor)
        self.btn_update_zlib.clicked.connect(self.on_update_zlibrary_url)

        lbl_anna_url = QLabel(anna_tag)
        lbl_anna_url.setObjectName("lbl_url_primary" if PRIMARY_SITE_KEY == "anna" else "lbl_url_title")
        self.edt_anna_url = QLineEdit(self.anna_url)
        self.edt_anna_url.setObjectName("edt_url")
        self.edt_anna_url.setPlaceholderText("例如：https://annas-archive.gl/ 或 https://annas-archive.li/")
        self.btn_update_anna = QPushButton("⚡ 更新 AHK Anna")
        self.btn_update_anna.setObjectName("btn_update_single")
        self.btn_update_anna.setCursor(pointer_cursor)
        self.btn_update_anna.clicked.connect(self.on_update_anna_url)

        self.btn_update_both = QPushButton("🔄 一键同步更新\n双站网址到 AHK")
        self.btn_update_both.setObjectName("btn_update_both")
        self.btn_update_both.setCursor(pointer_cursor)
        self.btn_update_both.clicked.connect(self.on_update_both_urls)

        url_grid.addWidget(lbl_zlib_url, 0, 0)
        url_grid.addWidget(self.edt_zlib_url, 0, 1)
        url_grid.addWidget(self.btn_update_zlib, 0, 2)
        url_grid.addWidget(lbl_anna_url, 1, 0)
        url_grid.addWidget(self.edt_anna_url, 1, 1)
        url_grid.addWidget(self.btn_update_anna, 1, 2)
        url_grid.addWidget(self.btn_update_both, 0, 3, 2, 1)
        url_grid.setColumnStretch(1, 1)

        top_card_layout.addLayout(url_grid)

        if os.path.exists(self.url_sync.paths_ahk):
            status_msg = f"✅ 已关联 AHK 配置：{self.url_sync.paths_ahk}（更新后自动写入磁盘并通知 AHK 热生效）"
        else:
            status_msg = f"⚠️ 未检测到 Z-Config\\Paths.ahk（当前查找路径：{self.url_sync.paths_ahk}）"
        self.lbl_sync_status = QLabel(status_msg)
        self.lbl_sync_status.setObjectName("lbl_sync_status")
        top_card_layout.addWidget(self.lbl_sync_status)

        root_layout.addWidget(top_card)

        # ======================================================================
        # 下方主工作区：左侧预设列表 + 右侧前后缀编辑与实时搜索链接预览
        # ======================================================================
        body_layout = QHBoxLayout()
        body_layout.setSpacing(16)

        # --- 左侧边栏 ---
        left_panel = QWidget()
        left_layout = QVBoxLayout(left_panel)
        left_layout.setContentsMargins(0, 0, 0, 0)
        left_layout.setSpacing(10)
        left_panel.setFixedWidth(230)

        lbl_sidebar_title = QLabel("🏛️ Anna's Archive 预设库")
        lbl_sidebar_title.setObjectName("lbl_sidebar_title")
        left_layout.addWidget(lbl_sidebar_title)

        self.list_widget = QListWidget()
        self.list_widget.setObjectName("preset_list")
        self.list_widget.currentRowChanged.connect(self.on_item_selected)
        left_layout.addWidget(self.list_widget)

        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(8)

        self.btn_new = QPushButton("➕ 新建")
        self.btn_new.setObjectName("btn_secondary")
        self.btn_new.clicked.connect(self.on_new_preset)

        self.btn_delete = QPushButton("🗑 删除")
        self.btn_delete.setObjectName("btn_secondary")
        self.btn_delete.clicked.connect(self.on_delete_preset)

        btn_layout.addWidget(self.btn_new)
        btn_layout.addWidget(self.btn_delete)
        left_layout.addLayout(btn_layout)

        body_layout.addWidget(left_panel)

        # --- 右侧工作区 ---
        right_panel = QWidget()
        right_layout = QVBoxLayout(right_panel)
        right_layout.setContentsMargins(0, 0, 0, 0)
        right_layout.setSpacing(10)

        # 1. 备注名输入行
        name_row = QHBoxLayout()
        name_row.setSpacing(10)
        lbl_name = QLabel("📌 备注名:")
        lbl_name.setObjectName("lbl_field_title")
        self.edt_name = QLineEdit()
        self.edt_name.setObjectName("edt_name")
        self.edt_name.textChanged.connect(self.on_name_changed)
        name_row.addWidget(lbl_name)
        name_row.addWidget(self.edt_name)
        right_layout.addLayout(name_row)

        # 2. 拼接模式单选行
        mode_row = QHBoxLayout()
        mode_row.setSpacing(14)
        lbl_mode = QLabel("⚙️ 拼接模式:")
        lbl_mode.setObjectName("lbl_field_title")
        mode_row.addWidget(lbl_mode)

        self.radio_prefix = QRadioButton("[前后缀词] 在前, [剪贴板书名/关键词] 在后")
        self.radio_suffix = QRadioButton("[剪贴板书名/关键词] 在前, [前后缀词] 在后")
        self.radio_suffix.setChecked(True)

        self.btn_group_mode = QButtonGroup(self)
        self.btn_group_mode.addButton(self.radio_prefix)
        self.btn_group_mode.addButton(self.radio_suffix)
        self.radio_prefix.toggled.connect(self.on_mode_changed)
        self.radio_suffix.toggled.connect(self.on_mode_changed)

        mode_row.addWidget(self.radio_prefix)
        mode_row.addWidget(self.radio_suffix)
        mode_row.addStretch()
        right_layout.addLayout(mode_row)

        # 3. 辅助说明文字
        lbl_hint = QLabel(f"✨ 直接输入 {SITE_DISPLAY_NAME} 附加检索词（留空则原样搜索剪贴板），右侧实时预览拼接效果与链接:")
        lbl_hint.setObjectName("lbl_hint")
        right_layout.addWidget(lbl_hint)

        # 4. 双栏并排：左侧原始内容输入 + 右侧实时渲染预览
        splitter = QSplitter(Qt.Orientation.Horizontal if hasattr(Qt, "Orientation") else Qt.Horizontal)
        splitter.setHandleWidth(8)

        self.txt_editor = QTextEdit()
        self.txt_editor.setObjectName("txt_editor")
        self.txt_editor.setPlaceholderText("例如：epub、pdf、中文、作者名、年份等（留空表示原样搜索）...")
        self.txt_editor.textChanged.connect(self.on_content_changed)

        self.preview_browser = QTextBrowser()
        self.preview_browser.setObjectName("preview_browser")
        self.preview_browser.setOpenExternalLinks(True)

        splitter.addWidget(self.txt_editor)
        splitter.addWidget(self.preview_browser)
        splitter.setStretchFactor(0, 1)
        splitter.setStretchFactor(1, 1)
        right_layout.addWidget(splitter, 1)

        # 5. 底部双行动按钮
        action_row = QHBoxLayout()
        action_row.setSpacing(10)

        self.btn_save_only = QPushButton("💾 仅设为激活并关闭")
        self.btn_save_only.setObjectName("btn_save_only")
        self.btn_save_only.clicked.connect(lambda: self.on_activate_and_close(trigger_search=False))

        self.btn_activate = QPushButton(f"🚀 设为激活状态并立即在 {SITE_DISPLAY_NAME} 搜索")
        self.btn_activate.setObjectName("btn_activate")
        self.btn_activate.clicked.connect(lambda: self.on_activate_and_close(trigger_search=True))

        action_row.addWidget(self.btn_save_only, 1)
        action_row.addWidget(self.btn_activate, 2)
        right_layout.addLayout(action_row)

        body_layout.addWidget(right_panel, 1)
        root_layout.addLayout(body_layout, 1)

    def apply_styles(self):
        qss = """
        QWidget {
            font-family: "Microsoft YaHei UI", "Segoe UI", sans-serif;
            background-color: #F8FAFC;
            color: #1E293B;
        }

        /* 顶部高辨识度镜像速查 + AHK 网址更新卡片 */
        #mirror_hub_card {
            background-color: #FFFBEB;
            border: 2px solid #F59E0B;
            border-radius: 10px;
        }

        #lbl_mirror_alert {
            background-color: transparent;
            color: #B45309;
            font-size: 14px;
            font-weight: bold;
        }

        #btn_mirror_primary {
            background-color: #EA580C;
            color: #FFFFFF;
            font-size: 13px;
            font-weight: bold;
            border: none;
            border-radius: 7px;
            padding: 8px 14px;
        }
        #btn_mirror_primary:hover {
            background-color: #C2410C;
        }
        #btn_mirror_primary:pressed {
            background-color: #9A3412;
        }

        #btn_mirror_emerald {
            background-color: #059669;
            color: #FFFFFF;
            font-size: 13px;
            font-weight: bold;
            border: none;
            border-radius: 7px;
            padding: 8px 14px;
        }
        #btn_mirror_emerald:hover {
            background-color: #047857;
        }
        #btn_mirror_emerald:pressed {
            background-color: #065F46;
        }

        #btn_quick_visit {
            background-color: #FFFFFF;
            color: #1F2937;
            font-size: 12px;
            font-weight: 600;
            border: 1px solid #FCD34D;
            border-radius: 6px;
            padding: 7px 10px;
        }
        #btn_quick_visit:hover {
            background-color: #FEF3C7;
            border-color: #F59E0B;
        }

        #card_divider {
            background-color: #FDE68A;
            max-height: 1px;
            border: none;
        }

        #lbl_url_title {
            background-color: transparent;
            font-size: 13px;
            font-weight: 600;
            color: #374151;
        }

        #lbl_url_primary {
            background-color: transparent;
            font-size: 13px;
            font-weight: bold;
            color: #7C3AED;
        }

        #edt_url {
            background-color: #FFFFFF;
            border: 1.5px solid #FCD34D;
            border-radius: 6px;
            padding: 6px 10px;
            font-size: 13px;
            color: #0F172A;
        }
        #edt_url:focus {
            border: 1.5px solid #7C3AED;
        }

        #btn_update_single {
            background-color: #FFFFFF;
            color: #1E293B;
            font-size: 12px;
            font-weight: 600;
            border: 1px solid #CBD5E1;
            border-radius: 6px;
            padding: 6px 12px;
            min-width: 118px;
        }
        #btn_update_single:hover {
            background-color: #EFF6FF;
            border-color: #7C3AED;
            color: #7C3AED;
        }

        #btn_update_both {
            background-color: #1E293B;
            color: #FFFFFF;
            font-size: 12px;
            font-weight: bold;
            border: none;
            border-radius: 7px;
            padding: 8px 14px;
            min-width: 126px;
        }
        #btn_update_both:hover {
            background-color: #0F172A;
        }

        #lbl_sync_status {
            background-color: transparent;
            color: #475569;
            font-size: 12px;
        }

        /* 主工作区样式 */
        #lbl_sidebar_title {
            font-size: 15px;
            font-weight: bold;
            color: #1F2937;
            padding-left: 4px;
        }

        #preset_list {
            background-color: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 8px;
            outline: none;
            padding: 6px;
        }

        #preset_list::item {
            height: 38px;
            padding-left: 14px;
            border-radius: 6px;
            margin: 2px 2px;
            color: #374151;
            font-size: 13px;
        }

        #preset_list::item:hover {
            background-color: #F1F5F9;
        }

        #preset_list::item:selected {
            background-color: #F3E8FF;
            color: #7C3AED;
            font-weight: bold;
            border-left: 4px solid #7C3AED;
        }

        #lbl_field_title {
            font-size: 13px;
            font-weight: 600;
            color: #374151;
        }

        #edt_name {
            background-color: #FFFFFF;
            border: 1px solid #CBD5E1;
            border-radius: 6px;
            padding: 6px 12px;
            font-size: 13px;
        }
        #edt_name:focus {
            border: 1.5px solid #7C3AED;
        }

        QRadioButton {
            font-size: 13px;
            color: #374151;
            spacing: 6px;
        }

        #lbl_hint {
            font-size: 12px;
            color: #D97706;
            margin-top: 2px;
            margin-bottom: 2px;
        }

        #txt_editor {
            background-color: #FFFFFF;
            border: 1px solid #CBD5E1;
            border-radius: 8px;
            padding: 8px;
            font-size: 13px;
            line-height: 1.4;
        }
        #txt_editor:focus {
            border: 1.5px solid #7C3AED;
        }

        #preview_browser {
            background-color: #FFFFFF;
            border: 1px solid #CBD5E1;
            border-radius: 8px;
            padding: 12px;
            font-size: 13px;
        }

        #btn_secondary {
            background-color: #FFFFFF;
            color: #374151;
            border: 1px solid #CBD5E1;
            border-radius: 6px;
            height: 32px;
            font-size: 13px;
        }
        #btn_secondary:hover {
            background-color: #F1F5F9;
            border-color: #94A3B8;
        }

        #btn_save_only {
            background-color: #FFFFFF;
            color: #1F2937;
            font-size: 14px;
            font-weight: 600;
            border: 1px solid #CBD5E1;
            border-radius: 8px;
            height: 44px;
        }
        #btn_save_only:hover {
            background-color: #F1F5F9;
            border-color: #94A3B8;
        }

        #btn_activate {
            background-color: #7C3AED;
            color: #FFFFFF;
            font-size: 14px;
            font-weight: bold;
            border: none;
            border-radius: 8px;
            height: 44px;
        }
        #btn_activate:hover {
            background-color: #6D28D9;
        }
        #btn_activate:pressed {
            background-color: #5B21B6;
        }
        """
        self.setStyleSheet(qss)

    # --------------------------------------------------------------------------
    # 镜像快捷访问 & AHK 网址热更新逻辑
    # --------------------------------------------------------------------------
    def open_external_url(self, url: str):
        norm = normalize_site_url(url) or url.strip()
        if not norm:
            return
        try:
            webbrowser.open(norm)
        except Exception as e:
            QMessageBox.warning(self, "打开失败", f"无法打开网址:\n{norm}\n\n{e}")

    def apply_url_updates(self, update_zlib: bool, update_anna: bool):
        z_arg = self.edt_zlib_url.text() if update_zlib else None
        a_arg = self.edt_anna_url.text() if update_anna else None
        try:
            updated = self.url_sync.update_urls(zlibrary_url=z_arg, anna_url=a_arg)
        except Exception as e:
            QMessageBox.warning(self, "更新失败", str(e))
            return

        if "zlibrary" in updated:
            self.zlibrary_url = updated["zlibrary"]
            self.edt_zlib_url.setText(self.zlibrary_url)
        if "anna" in updated:
            self.anna_url = updated["anna"]
            self.edt_anna_url.setText(self.anna_url)

        self.update_window_title()
        self.update_preview()

        summary_parts = []
        if "zlibrary" in updated:
            summary_parts.append(f"Z-Library → {updated['zlibrary']}")
        if "anna" in updated:
            summary_parts.append(f"Anna's Archive → {updated['anna']}")
        summary_str = "  |  ".join(summary_parts)

        self.lbl_sync_status.setText(f"✅ 更新成功并已通知 AHK 热生效：{summary_str}")
        self.lbl_sync_status.setStyleSheet(
            "background-color: transparent; color: #059669; font-weight: bold; font-size: 12px;"
        )
        QMessageBox.information(
            self,
            "AHK 网址已更新",
            "已成功写入 Z-Config\\Paths.ahk 与 SiteConfigs.ahk，并触发运行中的 AHK 热生效：\n\n"
            + "\n".join(summary_parts),
        )

    def on_update_zlibrary_url(self):
        self.apply_url_updates(update_zlib=True, update_anna=False)

    def on_update_anna_url(self):
        self.apply_url_updates(update_zlib=False, update_anna=True)

    def on_update_both_urls(self):
        self.apply_url_updates(update_zlib=True, update_anna=True)

    # --------------------------------------------------------------------------
    # 数据加载与持久化
    # --------------------------------------------------------------------------
    def load_presets(self):
        if os.path.exists(PATH_PRESETS_JSON):
            try:
                with open(PATH_PRESETS_JSON, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    self.presets = data.get("presets", [])
                    self.active_index = data.get("active_index", 0)
            except Exception:
                self.presets = [dict(item) for item in DEFAULT_PRESETS]
        else:
            self.presets = [dict(item) for item in DEFAULT_PRESETS]
            self.save_presets()

        if not self.presets:
            self.presets = [dict(item) for item in DEFAULT_PRESETS]

        if not (0 <= self.active_index < len(self.presets)):
            self.active_index = 0

    def save_presets(self):
        data = {
            "active_index": self.active_index,
            "presets": self.presets
        }
        try:
            with open(PATH_PRESETS_JSON, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"保存预设失败: {e}")

    # --------------------------------------------------------------------------
    # 界面数据联动与实时预览
    # --------------------------------------------------------------------------
    def refresh_list(self, select_idx=None):
        self.is_loading_ui = True
        self.list_widget.clear()
        for idx, p in enumerate(self.presets):
            label = p.get("name", "未命名")
            if idx == self.active_index:
                label = f"★ {label}"
            self.list_widget.addItem(label)

        target = select_idx if select_idx is not None else self.active_index
        if 0 <= target < self.list_widget.count():
            self.list_widget.setCurrentRow(target)
        self.is_loading_ui = False

    def on_item_selected(self, index):
        if self.is_loading_ui or index < 0 or index >= len(self.presets):
            return

        self.is_loading_ui = True
        item_data = self.presets[index]
        self.edt_name.setText(item_data.get("name", ""))

        mode = item_data.get("mode", "suffix")
        if mode == "prefix":
            self.radio_prefix.setChecked(True)
        else:
            self.radio_suffix.setChecked(True)

        self.txt_editor.setPlainText(item_data.get("content", ""))
        self.is_loading_ui = False

        self.update_preview()

    def on_name_changed(self, text):
        if self.is_loading_ui:
            return
        idx = self.list_widget.currentRow()
        if 0 <= idx < len(self.presets):
            self.presets[idx]["name"] = text
            prefix_star = "★ " if idx == self.active_index else ""
            self.list_widget.item(idx).setText(f"{prefix_star}{text}")
            self.save_presets()

    def on_mode_changed(self):
        if self.is_loading_ui:
            return
        idx = self.list_widget.currentRow()
        if 0 <= idx < len(self.presets):
            self.presets[idx]["mode"] = "prefix" if self.radio_prefix.isChecked() else "suffix"
            self.save_presets()
            self.update_preview()

    def on_content_changed(self):
        if self.is_loading_ui:
            return
        idx = self.list_widget.currentRow()
        if 0 <= idx < len(self.presets):
            self.presets[idx]["content"] = self.txt_editor.toPlainText()
            self.save_presets()
            self.update_preview()

    def build_template(self, mode, raw_content):
        content = " ".join(raw_content.strip().split())
        if not content:
            return "{text}"
        if mode == "prefix":
            return f"{content} {{text}}"
        return f"{{text}} {content}"

    def update_preview(self):
        raw_text = self.txt_editor.toPlainText()
        mode = "prefix" if self.radio_prefix.isChecked() else "suffix"
        template = self.build_template(mode, raw_text)

        sample_book = "Designing Data-Intensive Applications"
        sample_query = template.replace("{text}", sample_book).strip()
        sample_url = self.get_current_search_base() + quote(sample_query, safe="")
        cur_host = urlparse(self.get_current_site_url()).netloc or self.get_current_site_url()

        if raw_text.strip():
            extra_md = raw_text.strip()
        else:
            extra_md = f"*（当前为空，将直接使用剪贴板原文在 {cur_host} 中搜索）*"

        preview_md = (
            f"### 🔍 {SITE_DISPLAY_NAME} 实时搜索预览\n\n"
            f"- **当前站点域名**：`{self.get_current_site_url()}`\n"
            f"- **激活模板**：`{template}`\n"
            f"- **示例检索词**：`{sample_query}`\n"
            f"- **目标搜索链接**：`{sample_url}`\n\n"
            "---\n\n"
            "### 📝 附加词原文\n\n"
            f"{extra_md}"
        )

        self.preview_browser.setMarkdown(preview_md)

    def on_new_preset(self):
        new_item = {
            "name": f"新预设 {len(self.presets) + 1}",
            "mode": "suffix",
            "content": ""
        }
        self.presets.append(new_item)
        self.save_presets()
        new_idx = len(self.presets) - 1
        self.refresh_list(select_idx=new_idx)
        self.on_item_selected(new_idx)
        self.edt_name.setFocus()
        self.edt_name.selectAll()

    def on_delete_preset(self):
        if len(self.presets) <= 1:
            QMessageBox.warning(self, "提示", "至少保留一个提示词预设！")
            return

        idx = self.list_widget.currentRow()
        name = self.presets[idx].get("name", "")
        yes_btn = QMessageBox.StandardButton.Yes if hasattr(QMessageBox, "StandardButton") else QMessageBox.Yes
        if QMessageBox.question(self, "确认删除", f"确定要删除【{name}】吗？") == yes_btn:
            self.presets.pop(idx)
            if self.active_index >= len(self.presets):
                self.active_index = len(self.presets) - 1
            self.save_presets()
            new_idx = max(0, idx - 1)
            self.refresh_list(select_idx=new_idx)
            self.on_item_selected(new_idx)

    # --------------------------------------------------------------------------
    # 激活并输出供 AHK 调用的 active_prompt.txt (可选写入 trigger_prompt.flag 立即触发搜索)
    # --------------------------------------------------------------------------
    def on_activate_and_close(self, trigger_search=True):
        idx = self.list_widget.currentRow()
        if idx < 0 or idx >= len(self.presets):
            self.close()
            return

        self.active_index = idx
        self.save_presets()

        current = self.presets[idx]
        mode = current.get("mode", "suffix")
        content = current.get("content", "")
        final_template = self.build_template(mode, content)

        try:
            with open(PATH_ACTIVE_PROMPT, "w", encoding="utf-8") as f:
                f.write(final_template)
        except Exception as e:
            QMessageBox.critical(self, "写入失败", f"写入 active_prompt.txt 失败:\n{e}")
            return

        if trigger_search:
            try:
                with open(PATH_TRIGGER_FLAG, "w", encoding="utf-8") as f:
                    f.write("1")
            except Exception as e:
                QMessageBox.critical(self, "写入失败", f"写入 trigger_prompt.flag 失败:\n{e}")
                return

        self.close()


# ==============================================================================
#                               【程序主入口】
# ==============================================================================
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AnnaPromptManager()
    window.show()
    sys.exit(app.exec() if hasattr(app, "exec") else app.exec_())
