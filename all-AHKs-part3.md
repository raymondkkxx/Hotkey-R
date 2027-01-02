# Hotkey-R Codebase — 第 3/3 卷 (完整模块化代码归档)

> **生成时间**：2027-01-03 00:25:53  
> **根目录位置**：`C:\Users\raymond\Desktop\Hotkey-R`  
> **当前分卷**：`all-AHKs-part3.md`（序号 **77 ~ 129** | **53** 个文件 | **14849** 行 | 源码大小 **527.85 KB**）  
> **全局总计**：共 **3** 卷 | **129** 个模块与脚本 | 总行数：**40473** 行 | 源码总大小：**1522.33 KB**  

---

## 📦 分卷总览 (Volume Map)

| 分卷 | 文件名 | 序号范围 | 文件数 | 代码行数 | 源码大小 (KB) |
| :---: | :--- | :---: | :---: | :---: | :---: |
| 1/3 | `all-AHKs-part1.md` | 01 ~ 38 | 38 | 10754 | 457.1 |
| 2/3 | `all-AHKs-part2.md` | 39 ~ 76 | 38 | 14870 | 537.37 |
| 3/3 | `all-AHKs-part3.md` **(当前卷)** | 77 ~ 129 | 53 | 14849 | 527.85 |

---

## 📑 本卷模块与文件索引 (Part 3/3)

| 序号 | 文件名 | 相对路径 | 文件类型 | 大小 (KB) | 代码行数 |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 77 | `window_chrome.py` | `Z-Modules\code-pack\widgets\main_Windows\window_chrome.py` | Python 脚本 | 9.26 | 258 |
| 78 | `EtAppLaunchers.ahk` | `Z-Modules\externaltools\EtAppLaunchers.ahk` | AutoHotkey 脚本 | 5.91 | 197 |
| 79 | `EtBrowserAndPwa.ahk` | `Z-Modules\externaltools\EtBrowserAndPwa.ahk` | AutoHotkey 脚本 | 17.78 | 508 |
| 80 | `EtDevTools.ahk` | `Z-Modules\externaltools\EtDevTools.ahk` | AutoHotkey 脚本 | 10.52 | 310 |
| 81 | `EtExplorerAndCommon.ahk` | `Z-Modules\externaltools\EtExplorerAndCommon.ahk` | AutoHotkey 脚本 | 5.37 | 184 |
| 82 | `EtMarkText.ahk` | `Z-Modules\externaltools\EtMarkText.ahk` | AutoHotkey 脚本 | 9.2 | 277 |
| 83 | `EtQuickFind.ahk` | `Z-Modules\externaltools\EtQuickFind.ahk` | AutoHotkey 脚本 | 6.19 | 189 |
| 84 | `icon-layout_config.json` | `Z-Modules\icon-layout\icon-layout_config.json` | JSON 配置文件 | 0.21 | 10 |
| 85 | `icon_layout.py` | `Z-Modules\icon-layout\icon_layout.py` | Python 脚本 | 0.83 | 30 |
| 86 | `run_test_Python.bat` | `Z-Modules\icon-layout\run_test_Python.bat` | Windows 批处理 | 2.01 | 75 |
| 87 | `__init__.py` | `Z-Modules\icon-layout\app\__init__.py` | Python 脚本 | 0.1 | 2 |
| 88 | `ahk_sync.py` | `Z-Modules\icon-layout\app\ahk_sync.py` | Python 脚本 | 24.17 | 607 |
| 89 | `config_store.py` | `Z-Modules\icon-layout\app\config_store.py` | Python 脚本 | 2.68 | 95 |
| 90 | `constants.py` | `Z-Modules\icon-layout\app\constants.py` | Python 脚本 | 6.39 | 174 |
| 91 | `designer_window.py` | `Z-Modules\icon-layout\app\designer_window.py` | Python 脚本 | 16.69 | 467 |
| 92 | `icon-layout_config.json` | `Z-Modules\icon-layout\app\icon-layout_config.json` | JSON 配置文件 | 0.2 | 10 |
| 93 | `layout_canvas.py` | `Z-Modules\icon-layout\app\layout_canvas.py` | Python 脚本 | 13.42 | 360 |
| 94 | `qt_compat.py` | `Z-Modules\icon-layout\app\qt_compat.py` | Python 脚本 | 4.3 | 125 |
| 95 | `news_config.json` | `Z-Modules\news\news_config.json` | JSON 配置文件 | 0.13 | 7 |
| 96 | `news_manager.py` | `Z-Modules\news\news_manager.py` | Python 脚本 | 3.32 | 100 |
| 97 | `run_news_manager.bat` | `Z-Modules\news\run_news_manager.bat` | Windows 批处理 | 1.8 | 70 |
| 98 | `run_news_manager.vbs` | `Z-Modules\news\run_news_manager.vbs` | VBScript 脚本 | 2.16 | 69 |
| 99 | `__init__.py` | `Z-Modules\news\app\__init__.py` | Python 脚本 | 0.1 | 2 |
| 100 | `constants.py` | `Z-Modules\news\app\constants.py` | Python 脚本 | 9.51 | 274 |
| 101 | `http_server.py` | `Z-Modules\news\app\http_server.py` | Python 脚本 | 5.5 | 151 |
| 102 | `launcher.py` | `Z-Modules\news\app\launcher.py` | Python 脚本 | 6.38 | 193 |
| 103 | `main_window.py` | `Z-Modules\news\app\main_window.py` | Python 脚本 | 67.39 | 1613 |
| 104 | `qt_compat.py` | `Z-Modules\news\app\qt_compat.py` | Python 脚本 | 8.53 | 230 |
| 105 | `store.py` | `Z-Modules\news\app\store.py` | Python 脚本 | 9.5 | 290 |
| 106 | `theme.py` | `Z-Modules\news\app\theme.py` | Python 脚本 | 19.02 | 558 |
| 107 | `tray.py` | `Z-Modules\news\app\tray.py` | Python 脚本 | 2.45 | 70 |
| 108 | `widgets.py` | `Z-Modules\news\app\widgets.py` | Python 脚本 | 14.31 | 406 |
| 109 | `sites.json` | `Z-Modules\news\tech\sites.json` | JSON 配置文件 | 1.96 | 75 |
| 110 | `paste_image_config.json` | `Z-Modules\paste-image\paste_image_config.json` | JSON 配置文件 | 0.2 | 9 |
| 111 | `paste_image_core.py` | `Z-Modules\paste-image\paste_image_core.py` | Python 脚本 | 34.04 | 921 |
| 112 | `paste_image_dialog.py` | `Z-Modules\paste-image\paste_image_dialog.py` | Python 脚本 | 11.37 | 387 |
| 113 | `paste_image_server.py` | `Z-Modules\paste-image\paste_image_server.py` | Python 脚本 | 13.19 | 413 |
| 114 | `PwaConfig.ahk` | `Z-Modules\pwa-manager\PwaConfig.ahk` | AutoHotkey 脚本 | 4.24 | 126 |
| 115 | `PwaModeConverter.ahk` | `Z-Modules\pwa-manager\PwaModeConverter.ahk` | AutoHotkey 脚本 | 4.8 | 117 |
| 116 | `PwaSlotTransfer.ahk` | `Z-Modules\pwa-manager\PwaSlotTransfer.ahk` | AutoHotkey 脚本 | 7.41 | 189 |
| 117 | `PwaUiaHelper.ahk` | `Z-Modules\pwa-manager\PwaUiaHelper.ahk` | AutoHotkey 脚本 | 5.54 | 140 |
| 118 | `PwaUrlExtractor.ahk` | `Z-Modules\pwa-manager\PwaUrlExtractor.ahk` | AutoHotkey 脚本 | 17.4 | 451 |
| 119 | `PwaWindowGuard.ahk` | `Z-Modules\pwa-manager\PwaWindowGuard.ahk` | AutoHotkey 脚本 | 6.63 | 196 |
| 120 | `SsAiUpload.ahk` | `Z-Modules\sitesearch\SsAiUpload.ahk` | AutoHotkey 脚本 | 22.88 | 711 |
| 121 | `SsDesktopTools.ahk` | `Z-Modules\sitesearch\SsDesktopTools.ahk` | AutoHotkey 脚本 | 3.02 | 98 |
| 122 | `SsEditorActions.ahk` | `Z-Modules\sitesearch\SsEditorActions.ahk` | AutoHotkey 脚本 | 10.79 | 325 |
| 123 | `SsGoogleLens.ahk` | `Z-Modules\sitesearch\SsGoogleLens.ahk` | AutoHotkey 脚本 | 17.05 | 506 |
| 124 | `SsTriggerAndPrompt.ahk` | `Z-Modules\sitesearch\SsTriggerAndPrompt.ahk` | AutoHotkey 脚本 | 14.72 | 385 |
| 125 | `SsWebSearch.ahk` | `Z-Modules\sitesearch\SsWebSearch.ahk` | AutoHotkey 脚本 | 20.0 | 549 |
| 126 | `run_symbol.vbs` | `Z-Modules\symbol-input\run_symbol.vbs` | VBScript 脚本 | 0.4 | 13 |
| 127 | `run_test_Python.bat` | `Z-Modules\symbol-input\run_test_Python.bat` | Windows 批处理 | 1.8 | 70 |
| 128 | `symbol_input.py` | `Z-Modules\symbol-input\symbol_input.py` | Python 脚本 | 42.82 | 1111 |
| 129 | `symbols_config.json` | `Z-Modules\symbol-input\symbols_config.json` | JSON 配置文件 | 2.26 | 146 |

---

## 💻 本卷代码正文详情 (Part 3/3)

### 77. `Z-Modules\code-pack\widgets\main_Windows\window_chrome.py`

* **文件名**：`window_chrome.py`
* **相对路径**：`Z-Modules\code-pack\widgets\main_Windows\window_chrome.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\code-pack\widgets\main_Windows\window_chrome.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：258 行

````python
# -*- coding: utf-8 -*-
"""
无边框窗口外框与行为控制模块:
- Win32 SetWindowPos 无闪烁置顶切换
- 多屏适配居中显示（优先定位到当前鼠标所在显示器）
- 四边与四角自由拖拽缩放
- 空白区与标题栏拖动移动 + 双击标题栏最大化/还原
"""

from __future__ import annotations

import sys
from typing import Callable, Optional

from modules.config import MIN_WINDOW_HEIGHT, MIN_WINDOW_WIDTH, RESIZE_MARGIN
from modules.qt_compat import (
    CURSOR_BDIAG,
    CURSOR_FDIAG,
    CURSOR_HOR,
    CURSOR_VER,
    EV_DBLCLICK,
    EV_MOUSE_MOVE,
    EV_MOUSE_PRESS,
    EV_MOUSE_RELEASE,
    MOUSE_LEFT,
    QApplication,
    QCheckBox,
    QComboBox,
    QCursor,
    QLineEdit,
    QPushButton,
    QRect,
    QSlider,
    QWidget,
    event_global_pos,
)


def set_win32_topmost(hwnd: int, on_top: bool) -> bool:
    """Windows 下使用 SetWindowPos 无闪烁切换置顶，避免重建句柄丢失拖放注册"""
    if sys.platform != "win32" or not hwnd:
        return False
    try:
        import ctypes
        from ctypes import wintypes

        user32 = ctypes.WinDLL("user32", use_last_error=True)
        user32.SetWindowPos.argtypes = [
            wintypes.HWND,
            wintypes.HWND,
            ctypes.c_int,
            ctypes.c_int,
            ctypes.c_int,
            ctypes.c_int,
            wintypes.UINT,
        ]
        user32.SetWindowPos.restype = wintypes.BOOL
        # HWND_TOPMOST=-1, HWND_NOTOPMOST=-2; SWP_NOSIZE|SWP_NOMOVE|SWP_NOACTIVATE=0x0013
        insert_after = wintypes.HWND(-1 if on_top else -2)
        return bool(user32.SetWindowPos(wintypes.HWND(hwnd), insert_after, 0, 0, 0, 0, 0x0013))
    except Exception:
        return False


def center_window_on_cursor_screen(
    window: QWidget,
    min_width: int = MIN_WINDOW_WIDTH,
    min_height: int = MIN_WINDOW_HEIGHT,
) -> None:
    """将窗口居中显示在当前鼠标所在显示器（失败时回退主显示器）"""
    screen = None
    try:
        if hasattr(QApplication, "screenAt"):
            screen = QApplication.screenAt(QCursor.pos())
    except Exception:
        screen = None

    if screen is None:
        screen = QApplication.primaryScreen()
    if screen is None:
        return

    avail = screen.availableGeometry()
    w = min(window.width(), max(min_width, avail.width() - 40))
    h = min(window.height(), max(min_height, avail.height() - 40))
    if w != window.width() or h != window.height():
        window.resize(w, h)
    x = avail.x() + (avail.width() - w) // 2
    y = avail.y() + (avail.height() - h) // 2
    window.move(x, y)


class WindowChromeController:
    """管理无边框窗口拖动、四边/四角缩放与标题栏双击最大化"""

    def __init__(
        self,
        window: QWidget,
        min_width: int = MIN_WINDOW_WIDTH,
        min_height: int = MIN_WINDOW_HEIGHT,
        resize_margin: int = RESIZE_MARGIN,
        interactive_check: Optional[Callable[[Optional[QWidget]], bool]] = None,
        on_toggle_maximize: Optional[Callable[[], None]] = None,
        on_size_committed: Optional[Callable[[int, int], None]] = None,
    ):
        self._window = window
        self._min_width = min_width
        self._min_height = min_height
        self._resize_margin = resize_margin
        self._header_bar: Optional[QWidget] = None
        self._interactive_check = interactive_check
        self._on_toggle_maximize = on_toggle_maximize
        self._on_size_committed = on_size_committed

        self._is_dragging = False
        self._drag_offset = None
        self._resize_edges = ""
        self._resize_start_global = None
        self._resize_start_geom: Optional[QRect] = None
        self._cursor_overridden = False

    def set_header_bar(self, header_bar: Optional[QWidget]) -> None:
        self._header_bar = header_bar

    def reset(self) -> None:
        self._is_dragging = False
        self._drag_offset = None
        self._resize_edges = ""
        self._resize_start_global = None
        self._resize_start_geom = None
        if self._cursor_overridden:
            self._window.unsetCursor()
            self._cursor_overridden = False

    def _is_interactive_widget(self, widget: Optional[QWidget]) -> bool:
        if self._interactive_check is not None:
            return self._interactive_check(widget)
        curr = widget
        while curr is not None and curr is not self._window:
            if isinstance(curr, (QPushButton, QLineEdit, QSlider, QCheckBox, QComboBox)):
                return True
            curr = curr.parentWidget()
        return False

    def detect_resize_edges(self, local_pos) -> str:
        if self._window.isMaximized():
            return ""
        x, y = local_pos.x(), local_pos.y()
        w, h = self._window.width(), self._window.height()
        m = self._resize_margin
        edges = ""
        if y <= m:
            edges += "T"
        elif y >= h - m:
            edges += "B"
        if x <= m:
            edges += "L"
        elif x >= w - m:
            edges += "R"
        return edges

    def apply_edge_cursor(self, edges: str) -> None:
        if edges in ("TL", "BR"):
            self._window.setCursor(CURSOR_FDIAG)
            self._cursor_overridden = True
        elif edges in ("TR", "BL"):
            self._window.setCursor(CURSOR_BDIAG)
            self._cursor_overridden = True
        elif edges in ("L", "R"):
            self._window.setCursor(CURSOR_HOR)
            self._cursor_overridden = True
        elif edges in ("T", "B"):
            self._window.setCursor(CURSOR_VER)
            self._cursor_overridden = True
        elif self._cursor_overridden:
            self._window.unsetCursor()
            self._cursor_overridden = False

    def handle_mouse_event(self, ev_type, obj, event) -> bool:
        if ev_type not in (EV_MOUSE_MOVE, EV_MOUSE_PRESS, EV_MOUSE_RELEASE, EV_DBLCLICK):
            return False

        # 排除独立弹窗 (QMenu / QFileDialog / QMessageBox)
        if not isinstance(obj, QWidget):
            return False
        if obj is not self._window and (obj.isWindow() or not self._window.isAncestorOf(obj)):
            return False

        gpos = event_global_pos(event)
        lpos = self._window.mapFromGlobal(gpos)

        if ev_type == EV_DBLCLICK and event.button() == MOUSE_LEFT:
            child = self._window.childAt(lpos)
            on_header = (
                self._header_bar is not None
                and (child is self._header_bar or self._header_bar.isAncestorOf(child))
            )
            if on_header and not self._is_interactive_widget(child):
                if self._on_toggle_maximize is not None:
                    self._on_toggle_maximize()
                return True
            return False

        if ev_type == EV_MOUSE_MOVE:
            if self._resize_edges and self._resize_start_geom is not None:
                dx = gpos.x() - self._resize_start_global.x()
                dy = gpos.y() - self._resize_start_global.y()
                geom = QRect(self._resize_start_geom)

                if "L" in self._resize_edges:
                    geom.setLeft(min(geom.right() - self._min_width + 1, geom.left() + dx))
                if "R" in self._resize_edges:
                    geom.setWidth(max(self._min_width, geom.width() + dx))
                if "T" in self._resize_edges:
                    geom.setTop(min(geom.bottom() - self._min_height + 1, geom.top() + dy))
                if "B" in self._resize_edges:
                    geom.setHeight(max(self._min_height, geom.height() + dy))

                self._window.setGeometry(geom)
                return True

            if self._is_dragging and self._drag_offset is not None:
                self._window.move(gpos - self._drag_offset)
                return True

            self.apply_edge_cursor(self.detect_resize_edges(lpos))
            return False

        if ev_type == EV_MOUSE_PRESS and event.button() == MOUSE_LEFT:
            edges = self.detect_resize_edges(lpos)
            if edges:
                self._resize_edges = edges
                self._resize_start_global = gpos
                self._resize_start_geom = QRect(self._window.geometry())
                return True

            if not self._window.isMaximized():
                child = self._window.childAt(lpos)
                if not self._is_interactive_widget(child):
                    self._is_dragging = True
                    self._drag_offset = gpos - self._window.frameGeometry().topLeft()
                    return True
            return False

        if ev_type == EV_MOUSE_RELEASE and event.button() == MOUSE_LEFT:
            if self._resize_edges:
                self._resize_edges = ""
                self._resize_start_global = None
                self._resize_start_geom = None
                if self._on_size_committed is not None:
                    self._on_size_committed(self._window.width(), self._window.height())
                return True
            if self._is_dragging:
                self._is_dragging = False
                self._drag_offset = None
                return True

        return False
````

---

### 78. `Z-Modules\externaltools\EtAppLaunchers.ahk`

* **文件名**：`EtAppLaunchers.ahk`
* **相对路径**：`Z-Modules\externaltools\EtAppLaunchers.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\externaltools\EtAppLaunchers.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：197 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\externaltools\EtAppLaunchers.ahk
; 说明: 桌面文件夹/指定项目置顶打开、录音机、记事本自动保存、CopyQ、微信输入法与微信快速唤起
; ==============================================================================

OpenDesktopFolderTop() {
    OpenFolderWindowTop(A_Desktop)
}

OpenDesktopItemTop(itemName) {
    cleanName := Trim(String(itemName), " `t`r`n\/")
    if (cleanName == "")
        return

    desktopRoot := RTrim(A_Desktop, "\")
    targetPath  := desktopRoot "\" cleanName

    ; 1. 优先作为桌面文件夹打开（沿用 #e 的置顶与自动分屏逻辑）
    if DirExist(targetPath) {
        OpenFolderWindowTop(targetPath, cleanName)
        return
    }

    ; 2. 若桌面上是同名文件（无后缀或已带后缀），直接调起
    exactAttr := FileExist(targetPath)
    if (exactAttr != "" && !InStr(exactAttr, "D")) {
        SysUtils.SmartRun(targetPath)
        return
    }

    ; 3. 兜底匹配桌面上的同名快捷方式 (.lnk) 或其它常规文件
    lnkPath := targetPath ".lnk"
    if FileExist(lnkPath) {
        try {
            Run('"' lnkPath '"')
        } catch as err {
            SysUtils.ShowTip("❌ 打开快捷方式失败：" . err.Message, -2200)
        }
        return
    }

    matchedFile := ""
    Loop Files, targetPath ".*", "F" {
        if (A_LoopFileAttrib ~= "[HS]")
            continue
        matchedFile := A_LoopFileFullPath
        break
    }
    if (matchedFile != "") {
        SysUtils.SmartRun(matchedFile)
        return
    }

    SysUtils.ShowTip("⚠️ 桌面上未找到：" . cleanName . "`n(" . targetPath . ")", -2200)
}

OpenFolderWindowTop(folderPath, displayName := "") {
    if !DirExist(folderPath) {
        label := (displayName != "") ? displayName : folderPath
        SysUtils.ShowTip("⚠️ 文件夹不存在：" . label . "`n" . folderPath, -2200)
        return
    }

    existingWins := Map()
    try {
        for hwnd in WinGetList("ahk_class CabinetWClass") {
            existingWins[hwnd] := true
        }
    }

    try {
        Run('explorer.exe /n, "' . folderPath . '"')
    } catch as err {
        SysUtils.ShowTip("❌ 打开文件夹失败：" . err.Message, -2200)
        return
    }

    newHwnd := 0
    startTime := A_TickCount
    while (A_TickCount - startTime < 3000) {
        try {
            for hwnd in WinGetList("ahk_class CabinetWClass") {
                if !existingWins.Has(hwnd) {
                    newHwnd := hwnd
                    break 2
                }
            }
        }
        Sleep(50)
    }

    if (newHwnd && WinExist("ahk_id " . newHwnd)) {
        SysUtils.BringToTop(newHwnd)
        WindowTileManager.ScheduleAutoTile(newHwnd, 40)
    } else {
        if WinExist("ahk_class CabinetWClass") {
            WinActivate("ahk_class CabinetWClass")
        }
    }
}

OpenVoiceRecorder() {
    global APP_VoiceRecorder
    if (APP_VoiceRecorder != "" && FileExist(APP_VoiceRecorder)) {
        try {
            Run('"' APP_VoiceRecorder '"')
            return
        }
    }
    try {
        Run("explorer.exe shell:AppsFolder\Microsoft.WindowsSoundRecorder_8wekyb3d8bbwe!App")
    } catch as err {
        SysUtils.ShowTip("无法启动录音机：" . err.Message)
    }
}

AutoSaveNotepad() {
    if (!WinActive("ahk_exe Notepad.exe") || (A_TimeIdleKeyboard < 2000)) {
        return
    }
    if (GetKeyState("Ctrl") || GetKeyState("Shift") || GetKeyState("Alt")) {
        return
    }
    title := WinGetTitle("A")
    if (InStr(title, "•") || InStr(title, "*")) {
        try {
            PostMessage(0x0111, 3, 0, , "ahk_exe Notepad.exe")
        } catch {
            SendKeyDelay := A_KeyDelay
            SetKeyDelay(10, 10)
            ControlSend("{Ctrl down}s{Ctrl up}", , "ahk_exe Notepad.exe")
            SetKeyDelay(SendKeyDelay)
        }
        SysUtils.ShowTip("已自动保存")
    }
}

; ==============================================================================
;           【CopyQ 剪贴板历史管理器快速唤起】
; ==============================================================================

TriggerCopyQ(*) {
    global APP_CopyQ
    RadialCluster.HideAll()

    if !FileExist(APP_CopyQ) {
        SysUtils.ShowTip("❌ 未找到 CopyQ 程序：`n" . APP_CopyQ, -2500)
        return
    }

    if hwnd := WinExist("ahk_exe copyq.exe") {
        SysUtils.BringToTop(hwnd)
        return
    }

    SplitPath(APP_CopyQ,, &workDir)
    try {
        Run('"' APP_CopyQ '" show', workDir)
        if WinWait("ahk_exe copyq.exe", , 3) {
            Sleep(50)
            SysUtils.BringToTop(WinExist("ahk_exe copyq.exe"))
        }
    } catch as err {
        SysUtils.ShowTip("❌ 启动 CopyQ 失败：" . err.Message, -2500)
    }
}

; ==============================================================================
;           【微信输入法快速启动】
; ==============================================================================

TriggerWeType(*) {
    global APP_WeType
    RadialCluster.HideAll()

    if !FileExist(APP_WeType) {
        SysUtils.ShowTip("❌ 未找到微信输入法快捷方式：`n" . APP_WeType, -2500)
        return
    }

    try {
        Run('"' APP_WeType '"')
        SysUtils.ShowTip("⌨️ 正在打开微信输入法...", -1500)
    } catch as err {
        SysUtils.ShowTip("❌ 启动微信输入法失败：" . err.Message, -2500)
    }
}

; ==============================================================================
;           【微信快速打开 (Ctrl+Alt+W)】
; ==============================================================================

TriggerWeChat(*) {
    RadialCluster.HideAll()
    SendEvent("^!w")
}
````

---

### 79. `Z-Modules\externaltools\EtBrowserAndPwa.ahk`

* **文件名**：`EtBrowserAndPwa.ahk`
* **相对路径**：`Z-Modules\externaltools\EtBrowserAndPwa.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\externaltools\EtBrowserAndPwa.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：508 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\externaltools\EtBrowserAndPwa.ahk
; 说明: 浏览器新窗口唤起、Chrome PWA 强开与管理器调起、
;       鼠标所在窗口快捷关闭/恢复标签页 (close-session.png)、百度网盘 PWA、WPS 云盘与 WPS 听记普通网页窗口
; ==============================================================================

OpenChromeNewWindow() {
    global PATH_Chrome
    targetExe := (IsSet(PATH_Chrome) && PATH_Chrome != "" && FileExist(PATH_Chrome)) ? PATH_Chrome : ""
    if (targetExe == "") {
        for p in [A_ProgramFiles "\Google\Chrome\Application\chrome.exe", EnvGet("LOCALAPPDATA") "\Google\Chrome\Application\chrome.exe"] {
            if (p != "" && FileExist(p)) {
                targetExe := p
                break
            }
        }
    }

    if (targetExe == "" || !FileExist(targetExe)) {
        SysUtils.ShowTip("无法启动：未在系统中找到 Chrome 浏览器")
        return
    }
    try {
        Run('"' targetExe '" --new-window')
    } catch as err {
        SysUtils.ShowTip("启动 Chrome 失败: " . err.Message)
    }
}

OpenFirefoxNewWindow() {
    global PATH_Firefox
    targetExe := (IsSet(PATH_Firefox) && PATH_Firefox != "" && FileExist(PATH_Firefox)) ? PATH_Firefox : ""
    if (targetExe == "") {
        for p in [A_ProgramFiles "\Mozilla Firefox\firefox.exe", EnvGet("ProgramFiles(x86)") "\Mozilla Firefox\firefox.exe"] {
            if (p != "" && FileExist(p)) {
                targetExe := p
                break
            }
        }
    }

    if (targetExe == "" || !FileExist(targetExe)) {
        SysUtils.ShowTip("无法启动：未在系统中找到 Firefox 浏览器")
        return
    }
    try {
        Run('"' targetExe '" -new-window')
    } catch as err {
        SysUtils.ShowTip("启动 Firefox 失败: " . err.Message)
    }
}

OpenEdgeNewWindow() {
    global PATH_Edge
    targetExe := (IsSet(PATH_Edge) && PATH_Edge != "" && FileExist(PATH_Edge)) ? PATH_Edge : ""
    if (targetExe == "") {
        for p in [EnvGet("ProgramFiles(x86)") "\Microsoft\Edge\Application\msedge.exe", A_ProgramFiles "\Microsoft\Edge\Application\msedge.exe"] {
            if (p != "" && FileExist(p)) {
                targetExe := p
                break
            }
        }
    }

    if (targetExe == "" || !FileExist(targetExe)) {
        SysUtils.ShowTip("无法启动：未在系统中找到 Edge 浏览器")
        return
    }
    try {
        Run('"' targetExe '" --new-window')
    } catch as err {
        SysUtils.ShowTip("启动 Edge 失败: " . err.Message)
    }
}

; --- 无论按几次，无脑新开独立 PWA 窗口 (--new-window --app) ---
RunChromePWA(URL) {
    global PATH_Chrome
    if (PATH_Chrome != "" && FileExist(PATH_Chrome)) {
        try {
            Run('"' PATH_Chrome '" --new-window --app="' URL '"')
        } catch as err {
            SysUtils.ShowTip("❌ 启动 PWA 失败: " . err.Message, -2000)
        }
    } else {
        SysUtils.ShowTip("无法启动：未在系统中找到 Chrome 浏览器`n" . PATH_Chrome, -2500)
    }
}

; --- 调起 Python PWA 可视化管理器 ---
LaunchPWAManager() {
    global PATH_PWAManagerVbs, PATH_PWAManagerPy
    SplitPath(PATH_PWAManagerPy,, &workDir)

    if FileExist(PATH_PWAManagerVbs) {
        try {
            Run('wscript.exe "' PATH_PWAManagerVbs '"', workDir)
            SysUtils.ShowTip("⚙️ 正在打开 PWA 快捷启动管理器...", -1200)
            return
        }
    }

    if FileExist(PATH_PWAManagerPy) {
        pywExe := SysUtils.ResolveValidPythonw(workDir)
        try {
            Run('"' pywExe '" "' PATH_PWAManagerPy '"', workDir)
            SysUtils.ShowTip("⚙️ 正在打开 PWA 快捷启动管理器...", -1200)
            return
        }
    }

    SysUtils.ShowTip("❌ 未找到 PWA 管理器脚本：`n" . PATH_PWAManagerPy, -2500)
}

; ==============================================================================
;           【鼠标所在窗口标签页快捷关闭 / 恢复 (close-session.png)】
;   - 支持任意常规应用窗口 (浏览器、PWA、VS Code、资源管理器、记事本、Obsidian、WPS 等)
;   - 空间位置优先：以唤起悬浮面板时的初始鼠标坐标为参考点精准定位；固定面板触发时穿透至当前鼠标下方窗口
;   - 左键发送 Ctrl+W，右键发送 Ctrl+Shift+T；静默执行无 Toast 提示，刷新 3s 专属保活延时并恢复面板置顶
; ==============================================================================

IsValidTabTargetWindow(hwnd, myPID := 0) {
    if (!hwnd || !WinExist("ahk_id " . hwnd))
        return false

    if (!myPID)
        myPID := ProcessExist()

    try {
        if (WinGetPID("ahk_id " . hwnd) == myPID)
            return false
    } catch {
        return false
    }

    title := ""
    try title := Trim(WinGetTitle("ahk_id " . hwnd))
    catch
        return false
    if (title == "" || title == "RaymondPinnedCluster")
        return false

    if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
        return false

    minMax := 0
    try minMax := WinGetMinMax("ahk_id " . hwnd)
    catch
        return false
    if (minMax == -1)
        return false

    cloaked := 0
    DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 14, "UInt*", &cloaked, "UInt", 4)
    if (cloaked != 0)
        return false

    exStyle := 0
    try exStyle := WinGetExStyle("ahk_id " . hwnd)
    catch
        return false
    if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
        return false

    owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
    if (owner != 0 && !(exStyle & 0x00040000))
        return false

    ww := 0, wh := 0
    try WinGetPos(,, &ww, &wh, "ahk_id " . hwnd)
    catch
        return false
    if (ww < 150 || wh < 120)
        return false

    static skipClasses := Map(
        "Progman", true,
        "WorkerW", true,
        "Shell_TrayWnd", true,
        "Shell_SecondaryTrayWnd", true,
        "Windows.UI.Core.CoreWindow", true,
        "XamlExplorerHostIslandWindow", true,
        "Shell_InputSwitchTopLevelWindow", true,
        "NotifyIconOverflowWindow", true,
        "TopLevelWindowForOverflowXamlIsland", true,
        "TaskListThumbnailWnd", true,
        "MultitaskingViewFrame", true,
        "ForegroundStaging", true
    )

    cls := ""
    try cls := WinGetClass("ahk_id " . hwnd)
    catch
        return false
    if (cls == "" || skipClasses.Has(cls) || InStr(cls, "Tray"))
        return false

    ; 尊重全局关闭黑名单配置 (如拦截 PecoFence 无窗口桌面组件，放行 PecoFence Settings)
    try {
        if (IsSet(WindowCycle) && WindowCycle.IsWindowCloseBlacklisted(hwnd))
            return false
    }

    proc := ""
    try proc := StrLower(WinGetProcessName("ahk_id " . hwnd))
    catch
        return false

    ; 仅在浏览器进程中排除独立开发者工具 (DevTools) 与画中画 (Picture-in-Picture)，允许普通窗口与 PWA 独立窗口
    isBrowser := ((proc == "chrome.exe" || proc == "msedge.exe") && cls == "Chrome_WidgetWin_1")
              || (proc == "firefox.exe" && cls == "MozillaWindowClass")
    if (isBrowser) {
        if RegExMatch(title, "i)^(DevTools|开发者工具)(\s|-|$)")
            return false
        if RegExMatch(title, "i)^(Picture in picture|Picture-in-Picture|画中画)(\s|$)")
            return false
    }

    return true
}

ResolveTabTargetWindow() {
    global g_LastActiveTargetWin
    myPID := ProcessExist()

    ; 优先使用鼠标唤起悬浮面板时的初始位置作为空间参考点；从固定面板触发时回退到当前鼠标位置
    refX := 0, refY := 0
    if (RadialCluster.hasInvokePos) {
        refX := RadialCluster.invokeMouseX
        refY := RadialCluster.invokeMouseY
    } else {
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&refX, &refY)
        CoordMode("Mouse", oldCoord)
    }

    static shellClasses := Map(
        "Progman", true,
        "WorkerW", true,
        "Windows.UI.Core.CoreWindow", true,
        "XamlExplorerHostIslandWindow", true,
        "Shell_InputSwitchTopLevelWindow", true,
        "TaskListThumbnailWnd", true,
        "MultitaskingViewFrame", true,
        "ForegroundStaging", true
    )

    static taskbarClasses := Map(
        "Shell_TrayWnd", true,
        "Shell_SecondaryTrayWnd", true,
        "NotifyIconOverflowWindow", true,
        "TopLevelWindowForOverflowXamlIsland", true
    )

    ; 1. 空间位置优先：沿 Z 序命中参考点正下方最顶层的常规应用窗口
    for hwnd in WinGetList() {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            continue

        try {
            if (WinGetPID("ahk_id " . hwnd) == myPID)
                continue
        } catch {
            continue
        }

        if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
            continue

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            continue
        if (minMax == -1)
            continue

        cloaked := 0
        DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 14, "UInt*", &cloaked, "UInt", 4)
        if (cloaked != 0)
            continue

        cls := ""
        try cls := WinGetClass("ahk_id " . hwnd)
        catch
            continue

        title := ""
        try title := Trim(WinGetTitle("ahk_id " . hwnd))
        catch
            continue
        if (title == "RaymondPinnedCluster")
            continue

        wx := 0, wy := 0, ww := 0, wh := 0
        try WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)
        catch
            continue
        if (ww <= 0 || wh <= 0)
            continue

        if (refX >= wx && refX < (wx + ww) && refY >= wy && refY < (wy + wh)) {
            ; 若参考点落在任务栏/托盘上（例如从托盘图标呼出），跳出并回退至当前前景/最近窗口
            if (taskbarClasses.Has(cls))
                break

            exStyle := 0
            try exStyle := WinGetExStyle("ahk_id " . hwnd)
            catch
                continue
            if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
                continue

            if (cls == "" || shellClasses.Has(cls) || InStr(cls, "Tray") || title == "")
                continue

            owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
            if (owner != 0 && !(exStyle & 0x00040000))
                continue

            if (ww < 150 || wh < 120)
                continue

            ; 正下方最顶层的真实窗口通过校验则返回；若为关闭黑名单组件或浏览器 DevTools/画中画则直接拦截，避免误关下层窗口标签
            if (IsValidTabTargetWindow(hwnd, myPID))
                return hwnd
            return 0
        }
    }

    ; 2. 参考点位于任务栏/托盘或无可用应用窗口（如桌面空白处）时，回退至当前前景窗口
    actHwnd := WinActive("A")
    if (actHwnd) {
        rootAct := DllCall("User32\GetAncestor", "Ptr", actHwnd, "UInt", 2, "Ptr")
        candAct := (rootAct && WinExist("ahk_id " . rootAct)) ? rootAct : actHwnd
        if (IsValidTabTargetWindow(candAct, myPID))
            return candAct
    }

    ; 3. 再回退至最近活动目标窗口
    if (IsSet(g_LastActiveTargetWin) && g_LastActiveTargetWin) {
        rootLast := DllCall("User32\GetAncestor", "Ptr", g_LastActiveTargetWin, "UInt", 2, "Ptr")
        candLast := (rootLast && WinExist("ahk_id " . rootLast)) ? rootLast : g_LastActiveTargetWin
        if (IsValidTabTargetWindow(candLast, myPID))
            return candLast
    }

    return 0
}

SendTabShortcut(actionType := "close") {
    global g_FloatingGuisActive
    static isBusy := false

    if (isBusy)
        return

    isBusy := true
    try {
        targetHwnd := ResolveTabTargetWindow()
        if (!targetHwnd || !WinExist("ahk_id " . targetHwnd))
            return

        wasActive := (WinActive("A") == targetHwnd)
        if (!wasActive) {
            SysUtils.BringToTop(targetHwnd)
            WinWaitActive("ahk_id " . targetHwnd, , 0.35)
        }

        ; 严格焦点门控：仅当前台窗口确实是已校验的目标窗口时才发送快捷键
        if (!WinExist("ahk_id " . targetHwnd) || WinActive("A") != targetHwnd || !IsValidTabTargetWindow(targetHwnd))
            return

        procName := ""
        try procName := StrLower(WinGetProcessName("ahk_id " . targetHwnd))
        isSlowFocusApp := (procName == "code.exe" || procName == "cursor.exe" || procName == "windsurf.exe"
                        || procName == "antigravity.exe" || procName == "marktext.exe" || procName == "obsidian.exe"
                        || procName == "chrome.exe" || procName == "msedge.exe" || procName == "firefox.exe"
                        || procName == "typora.exe" || procName == "notion.exe" || procName == "wps.exe"
                        || procName == "et.exe" || procName == "wpp.exe")
        Sleep(wasActive ? 15 : (isSlowFocusApp ? 55 : 25))

        SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
        Sleep(10)

        if (actionType == "restore") {
            ; vk54 = T，确保中英文输入法下均稳定触发 Ctrl+Shift+T
            SendEvent("{Ctrl Down}{Shift Down}")
            Sleep(15)
            SendEvent("{vk54}")
            Sleep(15)
            SendEvent("{Shift Up}{Ctrl Up}")
        } else {
            ; vk57 = W，确保中英文输入法下均稳定触发 Ctrl+W
            SendEvent("{Ctrl Down}")
            Sleep(15)
            SendEvent("{vk57}")
            Sleep(15)
            SendEvent("{Ctrl Up}")
        }
    } finally {
        isBusy := false
        if (g_FloatingGuisActive) {
            RadialCluster.ExtendDisplay(RadialCluster.GetCloseSessionDuration())
        }
    }
}

; 保持全局回调名与 RadialCluster.ahk 注册表兼容
; 左键：向鼠标所在窗口发送 Ctrl+W
TriggerCloseBrowserTab(*) => SendTabShortcut("close")

; 右键：向鼠标所在窗口发送 Ctrl+Shift+T
TriggerRestoreBrowserTab(*) => SendTabShortcut("restore")

; ==============================================================================
;           【百度网盘 PWA 独立网页窗口 (baidunetdisk.png / \ + b)】
; ==============================================================================

TriggerBaiduNetdiskPwa(*) {
    global URL_BaiduNetdisk
    RadialCluster.HideAll()
    targetUrl := (IsSet(URL_BaiduNetdisk) && URL_BaiduNetdisk != "")
        ? URL_BaiduNetdisk
        : "https://pan.baidu.com/disk/main#/index?category=all"
    RunChromePWA(targetUrl)
}

; ==============================================================================
;           【WPS 云盘普通网页窗口 (wps.png)】
; ==============================================================================

TriggerWpsDrive(*) {
    global URL_WpsDrive, PATH_Chrome, PATH_Edge
    RadialCluster.HideAll()
    targetUrl := (IsSet(URL_WpsDrive) && URL_WpsDrive != "")
        ? URL_WpsDrive
        : "https://www.kdocs.cn/mine/605766337559"

    targetExe := (IsSet(PATH_Chrome) && PATH_Chrome != "" && FileExist(PATH_Chrome)) ? PATH_Chrome : ""
    if (targetExe == "") {
        for p in [
            EnvGet("LOCALAPPDATA") "\Google\Chrome\Application\chrome.exe",
            A_ProgramFiles "\Google\Chrome\Application\chrome.exe",
            EnvGet("ProgramFiles(x86)") "\Google\Chrome\Application\chrome.exe"
        ] {
            if (p != "" && FileExist(p)) {
                targetExe := p
                break
            }
        }
    }
    if (targetExe == "" && IsSet(PATH_Edge) && PATH_Edge != "" && FileExist(PATH_Edge)) {
        targetExe := PATH_Edge
    }

    if (targetExe == "" || !FileExist(targetExe)) {
        SysUtils.ShowTip("无法启动：未在系统中找到 Chrome 或 Edge 浏览器", -2000)
        return
    }

    try {
        Run('"' targetExe '" --new-window "' targetUrl '"')
    } catch as err {
        SysUtils.ShowTip("❌ 打开 WPS 云盘失败: " . err.Message, -2000)
    }
}

; ==============================================================================
;           【WPS 听记/速记普通网页窗口 (wps-tingji.png)】
; ==============================================================================

TriggerWpsTingji(*) {
    global URL_WpsSuji, PATH_Chrome, PATH_Edge
    RadialCluster.HideAll()
    targetUrl := (IsSet(URL_WpsSuji) && URL_WpsSuji != "")
        ? URL_WpsSuji
        : "https://suji.wps.cn/"

    targetExe := (IsSet(PATH_Chrome) && PATH_Chrome != "" && FileExist(PATH_Chrome)) ? PATH_Chrome : ""
    if (targetExe == "") {
        for p in [
            EnvGet("LOCALAPPDATA") "\Google\Chrome\Application\chrome.exe",
            A_ProgramFiles "\Google\Chrome\Application\chrome.exe",
            EnvGet("ProgramFiles(x86)") "\Google\Chrome\Application\chrome.exe"
        ] {
            if (p != "" && FileExist(p)) {
                targetExe := p
                break
            }
        }
    }
    if (targetExe == "" && IsSet(PATH_Edge) && PATH_Edge != "" && FileExist(PATH_Edge)) {
        targetExe := PATH_Edge
    }

    if (targetExe == "" || !FileExist(targetExe)) {
        SysUtils.ShowTip("无法启动：未在系统中找到 Chrome 或 Edge 浏览器", -2000)
        return
    }

    try {
        Run('"' targetExe '" --new-window "' targetUrl '"')
    } catch as err {
        SysUtils.ShowTip("❌ 打开 WPS 听记失败: " . err.Message, -2000)
    }
}
````

---

### 80. `Z-Modules\externaltools\EtDevTools.ahk`

* **文件名**：`EtDevTools.ahk`
* **相对路径**：`Z-Modules\externaltools\EtDevTools.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\externaltools\EtDevTools.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：310 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\externaltools\EtDevTools.ahk
; 说明: 工程模板复制、代码打包、图片表格、空白文件创建、脚本源码剪贴板复制、
;       快捷方式生成器、PowerShell 智能唤起与 VS Code 目录联动
; ==============================================================================

QuickCopyLastTemplate() {
    global APP_CopyTemplate
    if !FileExist(APP_CopyTemplate) {
        SysUtils.ShowTip("❌ 未找到模板选择器脚本：`n" . APP_CopyTemplate, -2500)
        return
    }

    SplitPath(APP_CopyTemplate,, &workDir)
    pywExe := SysUtils.ResolveValidPythonw(workDir)

    try {
        Run('"' pywExe '" "' APP_CopyTemplate '" --last', workDir, "Hide")
    } catch as err {
        SysUtils.ShowTip("❌ 快速复制启动失败：" . err.Message, -2500)
    }
}

LaunchDeveloperTemplateSelector() {
    global APP_CopyTemplate
    if !FileExist(APP_CopyTemplate) {
        SysUtils.ShowTip("❌ 未找到模板选择器脚本：`n" . APP_CopyTemplate, -2500)
        return
    }

    SplitPath(APP_CopyTemplate,, &workDir)
    pyExe := ResolvePythonExe(workDir)

    try {
        Run('cmd.exe /c start "Developer Template Selector" "' pyExe '" "' APP_CopyTemplate '"', workDir)
    } catch as err {
        SysUtils.ShowTip("❌ 启动失败：" . err.Message, -2500)
    }
}

; --- 统一委托给新版 Z-Modules\code-pack.ahk (run.vbs + 锁定当前资源管理器目录) ---
LaunchCodePacker() {
    CodePack.Launch(true)
}

LaunchAssetsGalleryMd() {
    global APP_AssetsGalleryMd
    if !FileExist(APP_AssetsGalleryMd) {
        SysUtils.ShowTip("❌ 未找到图片表格生成器脚本：`n" . APP_AssetsGalleryMd, -2500)
        return
    }

    SplitPath(APP_AssetsGalleryMd,, &workDir)
    pywExe := SysUtils.ResolveValidPythonw(workDir)

    targetDir := GetBestExplorerPath()
    cleanTarget := RTrim(targetDir, "\")
    if (StrLen(cleanTarget) == 2 && SubStr(cleanTarget, 2, 1) == ":")
        cleanTarget .= "\"

    try {
        Run('"' pywExe '" "' APP_AssetsGalleryMd '" "' cleanTarget '"', workDir)
        isDesktop := (RTrim(cleanTarget, "\") == RTrim(A_Desktop, "\"))
        tipMsg := isDesktop ? "🖼️ 图片表格生成器已启动 (默认桌面)" : ("🖼️ 已锁定目录：`n" . cleanTarget)
        SysUtils.ShowTip(tipMsg, -2000)
    } catch as err {
        SysUtils.ShowTip("❌ 启动失败：" . err.Message, -2500)
    }
}

LaunchCreateBlank() {
    global APP_CreateBlank, APP_PowerShell
    if !FileExist(APP_CreateBlank) {
        SysUtils.ShowTip("❌ 未找到空白文件生成器脚本：`n" . APP_CreateBlank, -2500)
        return
    }

    SplitPath(APP_CreateBlank,, &workDir)
    pyExe := ResolvePythonExe(workDir)

    targetDir := GetBestExplorerPath()
    cleanTarget := RTrim(targetDir, "\")

    safePy     := StrReplace(pyExe, "'", "''")
    safeScript := StrReplace(APP_CreateBlank, "'", "''")
    safeTarget := StrReplace(cleanTarget, "'", "''")

    innerCmd := "& '" safePy "' '" safeScript "' '" safeTarget "'"

    isDesktop := (cleanTarget == RTrim(A_Desktop, "\"))
    tipMsg := isDesktop ? "📄 已定位【桌面】准备新建空白文件..." : ("📁 已定位当前目录准备新建：`n" . cleanTarget)
    SysUtils.ShowTip(tipMsg, -1800)

    try {
        if (FileExist(APP_PowerShell) && InStr(APP_PowerShell, "wt.exe")) {
            Run('"' APP_PowerShell '" -d "' cleanTarget '" powershell.exe -NoLogo -ExecutionPolicy Bypass -Command "' innerCmd '"', cleanTarget)
        } else {
            Run('wt.exe -d "' cleanTarget '" powershell.exe -NoLogo -ExecutionPolicy Bypass -Command "' innerCmd '"', cleanTarget)
        }
    } catch {
        try {
            Run('powershell.exe -NoLogo -ExecutionPolicy Bypass -Command "' innerCmd '"', cleanTarget)
        } catch as err {
            SysUtils.ShowTip("❌ 启动失败：" . err.Message, -2500)
        }
    }
}

; ==============================================================================
;           【脚本源码剪贴板复制、快捷方式与常用工具】
; ==============================================================================

CopyScriptToClipboard() {
    targetPath := FindTargetScript()
    if (targetPath == "") {
        SysUtils.ShowTip("❌ 未找到 run_test_Python.bat 或 run_test.bat`n请确认文件存在于项目目录中", -3000)
        return
    }

    SplitPath(targetPath, &fileName)

    fileText := ""
    try {
        fileText := FileRead(targetPath, "UTF-8")
    } catch {
        try {
            fileText := FileRead(targetPath)
        }
    }

    success := SetClipboardFileAndText(targetPath, fileText)

    if success {
        SysUtils.ShowTip("📋 已复制 " . fileName . " 到剪贴板！`n📁 资源管理器中按 Ctrl+V 可直接粘贴文件`n📝 编辑器中按 Ctrl+V 可直接粘贴脚本源码", -3000)
    } else {
        SysUtils.SafeSetClipboard(fileText)
        SysUtils.ShowTip("📋 已复制 " . fileName . " 文本内容到剪贴板！", -2000)
    }
}

FindTargetScript() {
    names := ["run_test_Python.bat", "run_test.bat"]

    quickDirs := [
        A_ScriptDir "\.bat\",
        A_ScriptDir "\",
        A_ScriptDir "\python\",
        A_ScriptDir "\scripts\"
    ]
    for name in names {
        for dir in quickDirs {
            checkPath := dir . name
            if FileExist(checkPath)
                return checkPath
        }
    }

    for name in names {
        Loop Files, A_ScriptDir "\" name, "R" {
            return A_LoopFileFullPath
        }
    }

    Loop Files, A_ScriptDir "\*run_test*.bat", "R" {
        return A_LoopFileFullPath
    }

    for name in names {
        if FileExist(A_Desktop "\" name)
            return A_Desktop "\" name
        if FileExist(A_Desktop "\.bat\" name)
            return A_Desktop "\.bat\" name
    }

    return ""
}

SetClipboardFileAndText(filePath, fileText) {
    if !FileExist(filePath)
        return false

    dropSize := 20 + (StrLen(filePath) + 2) * 2
    hDrop := DllCall("GlobalAlloc", "UInt", 0x0042, "UPtr", dropSize, "Ptr")
    if (hDrop) {
        pDrop := DllCall("GlobalLock", "Ptr", hDrop, "Ptr")
        NumPut("UInt", 20, pDrop, 0)
        NumPut("UInt", 1, pDrop, 16)
        StrPut(filePath, pDrop + 20, "UTF-16")
        DllCall("GlobalUnlock", "Ptr", hDrop)
    }

    hText := 0
    if (fileText != "") {
        textSize := (StrLen(fileText) + 1) * 2
        hText := DllCall("GlobalAlloc", "UInt", 0x0042, "UPtr", textSize, "Ptr")
        if (hText) {
            pText := DllCall("GlobalLock", "Ptr", hText, "Ptr")
            StrPut(fileText, pText, "UTF-16")
            DllCall("GlobalUnlock", "Ptr", hText)
        }
    }

    opened := false
    Loop 10 {
        if DllCall("OpenClipboard", "Ptr", A_ScriptHwnd) {
            opened := true
            break
        }
        Sleep(20)
    }

    if (!opened) {
        if (hDrop)
            DllCall("GlobalFree", "Ptr", hDrop)
        if (hText)
            DllCall("GlobalFree", "Ptr", hText)
        return false
    }

    DllCall("EmptyClipboard")
    if (hDrop)
        DllCall("SetClipboardData", "UInt", 15, "Ptr", hDrop)
    if (hText)
        DllCall("SetClipboardData", "UInt", 13, "Ptr", hText)
    DllCall("CloseClipboard")
    return true
}

RunCreateShortcut() {
    global APP_CreateShortcut
    if !FileExist(APP_CreateShortcut) {
        SysUtils.ShowTip("❌ 未找到脚本文件：`n" . APP_CreateShortcut, -2500)
        return
    }

    SplitPath(APP_CreateShortcut,, &workDir)
    pyExe := ResolvePythonExe(workDir)

    targetPath := GetActiveExplorerPath()
    paramArg := (targetPath != "") ? (' "' targetPath '"') : ""

    try {
        Run('cmd.exe /c start "Shortcut Creator" "' pyExe '" "' APP_CreateShortcut '"' paramArg, workDir)
        if (targetPath != "") {
            isDir := InStr(FileExist(targetPath), "D")
            SysUtils.ShowTip((isDir ? "📁 已锁定目录：" : "📄 已锁定文件：") . "`n" . targetPath, -2000)
        } else {
            SysUtils.ShowTip("🚀 已启动快捷方式生成器", -1500)
        }
    } catch as err {
        SysUtils.ShowTip("❌ 启动失败：" . err.Message, -2500)
    }
}

OpenPowerShellSmart() {
    global APP_PowerShell
    targetDir := GetBestExplorerPath()
    cleanTarget := RTrim(targetDir, "\")
    isDriveRoot := (StrLen(cleanTarget) == 2 && SubStr(cleanTarget, 2, 1) == ":")

    psExe := (IsSet(APP_PowerShell) && APP_PowerShell != "" && FileExist(APP_PowerShell))
        ? APP_PowerShell
        : (A_WinDir "\System32\WindowsPowerShell\v1.0\powershell.exe")

    try {
        if InStr(psExe, "wt.exe") {
            ; Windows Terminal 命令行参数中，盘符根目录需转义为 "C:\\" 避免 \" 吞掉闭合引号
            wtDirArg := isDriveRoot ? (cleanTarget . "\\") : cleanTarget
            Run('"' psExe '" -d "' wtDirArg '"')
        } else {
            workDir := isDriveRoot ? (cleanTarget . "\") : cleanTarget
            Run('"' psExe '"', workDir)
        }
    } catch as err {
        SysUtils.ShowTip("❌ 启动 PowerShell 失败：" . err.Message, -2500)
    }
}

; 悬浮图标 powershell.png 回调入口 (直接调用底层逻辑，不模拟键盘输入)
TriggerPowerShell(*) {
    RadialCluster.HideAll()
    OpenPowerShellSmart()
}

; ==============================================================================
;           【VS Code 智能唤起联动 (最近资源管理器目录 / 桌面回退)】
; ==============================================================================

OpenExplorerInVSCode() {
    global APP_VSCode
    targetDir := GetBestExplorerPath()
    cleanTarget := RTrim(targetDir, "\")

    vscodeExe := (IsSet(APP_VSCode) && APP_VSCode != "") ? APP_VSCode : "code"

    try {
        Run('"' vscodeExe '" "' cleanTarget '"')
        isDesktop := (cleanTarget == RTrim(A_Desktop, "\"))
        tipMsg := isDesktop ? "💻 已在 VS Code 打开【桌面】" : ("💻 已在 VS Code 打开目录：`n" . cleanTarget)
        SysUtils.ShowTip(tipMsg, -2000)
    } catch {
        try {
            Run('cmd.exe /c code "' cleanTarget '"', , "Hide")
            SysUtils.ShowTip("💻 正在启动 VS Code...", -1500)
        } catch as err {
            SysUtils.ShowTip("❌ 启动 VS Code 失败：" . err.Message, -2500)
        }
    }
}
````

---

### 81. `Z-Modules\externaltools\EtExplorerAndCommon.ahk`

* **文件名**：`EtExplorerAndCommon.ahk`
* **相对路径**：`Z-Modules\externaltools\EtExplorerAndCommon.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\externaltools\EtExplorerAndCommon.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：184 行

````autohotkey
﻿#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\externaltools\EtExplorerAndCommon.ahk
; 说明: Python 解释器探测与资源管理器目录智能感测引擎 (单窗口 / 多窗口MRU / 桌面回退)
; ==============================================================================

; --- 内部辅助：统一委托 SysUtils.ResolveValidPython (避开 Inkscape 等精简 Python 与旧 "D" 枚举缺陷) ---
ResolvePythonExe(workDir := "") {
    return SysUtils.ResolveValidPython(workDir)
}

; ==============================================================================
;           【资源管理器目录智能感测引擎 (单窗口 / 多窗口MRU / 桌面回退)】
; ==============================================================================

GetBestExplorerPath() {
    validExplorers := GetValidExplorerWindows()

    if (validExplorers.Length == 0) {
        return A_Desktop
    }

    targetHwnd := validExplorers[1]
    folderPath := GetExplorerDisplayedPath(targetHwnd)

    if (folderPath != "" && InStr(FileExist(folderPath), "D")) {
        return folderPath
    }

    if (validExplorers.Length > 1) {
        for idx, hwnd in validExplorers {
            if (idx == 1)
                continue
            altPath := GetExplorerDisplayedPath(hwnd)
            if (altPath != "" && InStr(FileExist(altPath), "D"))
                return altPath
        }
    }

    return A_Desktop
}

GetValidExplorerWindows() {
    validList := []

    for hwnd in WinGetList("ahk_class CabinetWClass") {
        if !WinExist("ahk_id " . hwnd)
            continue

        if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
            continue

        cloaked := 0
        DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 14, "UInt*", &cloaked, "UInt", 4)
        if (cloaked != 0)
            continue

        exStyle := WinGetExStyle("ahk_id " . hwnd)
        if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
            continue

        if (WinGetMinMax("ahk_id " . hwnd) != -1) {
            WinGetPos(,, &w, &h, "ahk_id " . hwnd)
            if (w < 100 || h < 100)
                continue
        }

        validList.Push(hwnd)
    }

    return validList
}

GetExplorerDisplayedPath(targetHwnd) {
    if !targetHwnd || !WinExist("ahk_id " . targetHwnd)
        return ""

    try {
        shell := ComObject("Shell.Application")
        activeTabPath := ""
        firstValidPath := ""

        for win in shell.Windows {
            if !win
                continue

            wHwnd := 0
            try wHwnd := win.HWND
            if (wHwnd != targetHwnd)
                continue

            curPath := ""
            try curPath := win.Document.Folder.Self.Path
            if (curPath == "" || !InStr(FileExist(curPath), "D"))
                continue

            if (firstValidPath == "")
                firstValidPath := curPath

            if IsExplorerTabActive(win) {
                activeTabPath := curPath
                break
            }
        }

        if (activeTabPath != "")
            return activeTabPath
        if (firstValidPath != "")
            return firstValidPath
    }

    return GetExplorerAddressBarPath(targetHwnd)
}

IsExplorerTabActive(win) {
    try {
        sp := ComObjQuery(win, "{6d5140c1-7436-11ce-8034-00aa00248321}")
        if !sp
            return false

        guidService := Buffer(16)
        DllCall("ole32\CLSIDFromString", "Str", "{4C96BE40-915C-11CF-99D3-00AA004AE837}", "Ptr", guidService)
        iidSB := Buffer(16)
        DllCall("ole32\CLSIDFromString", "Str", "{000214E2-0000-0000-C000-000000000046}", "Ptr", iidSB)

        pSB := 0
        hr := ComCall(3, sp, "Ptr", guidService, "Ptr", iidSB, "Ptr*", &pSB)
        if (hr == 0 && pSB) {
            tabHwnd := 0
            ComCall(3, pSB, "Ptr*", &tabHwnd)
            ObjRelease(pSB)

            if (tabHwnd && DllCall("User32\IsWindowVisible", "Ptr", tabHwnd))
                return true
        }
    }
    return false
}

GetExplorerAddressBarPath(hwnd) {
    if !hwnd || !WinExist("ahk_id " . hwnd)
        return ""

    candidateControls := [
        "Address Band Root",
        "ToolbarWindow323",
        "ToolbarWindow322",
        "Edit1"
    ]
    for ctrl in candidateControls {
        try {
            txt := ControlGetText(ctrl, "ahk_id " . hwnd)
            if (txt != "") {
                cleanTxt := RegExReplace(txt, "^(地址:\s*|Address:\s*)", "")
                cleanTxt := Trim(cleanTxt, " `t`r`n")
                if (cleanTxt != "" && InStr(FileExist(cleanTxt), "D"))
                    return cleanTxt
            }
        }
    }
    return ""
}

GetActiveExplorerPath() {
    explorerHwnd := WinActive("ahk_class CabinetWClass")
    if (!explorerHwnd)
        return ""

    try {
        shell := ComObject("Shell.Application")
        for win in shell.Windows {
            if (win.HWND == explorerHwnd) {
                sel := win.Document.SelectedItems()
                if (sel.Count > 0) {
                    for item in sel {
                        return item.Path
                    }
                }
                return win.Document.Folder.Self.Path
            }
        }
    }
    return ""
}

````

---

### 82. `Z-Modules\externaltools\EtMarkText.ahk`

* **文件名**：`EtMarkText.ahk`
* **相对路径**：`Z-Modules\externaltools\EtMarkText.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\externaltools\EtMarkText.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：277 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\externaltools\EtMarkText.ahk
; 说明: MarkText 最近焦点窗口巡检、划词摘抄追加/新建独立文件与强聚焦激活
; ==============================================================================

; --- 定时记录 MarkText 最近活动窗口 ---
TrackActiveMarkText() {
    global g_LastMarkTextHwnd
    if actHwnd := WinActive("ahk_exe marktext.exe") {
        if IsValidMarkTextWindow(actHwnd)
            g_LastMarkTextHwnd := actHwnd
    }
}

; --- MarkText 划词摘抄左键入口 (有窗口则追加，无窗口则新建) ---
TriggerExcerptSave(*) {
    global g_LastCopiedText, g_LastActiveTargetWin
    RadialCluster.HideAll()

    rawText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (rawText == "") {
        SysUtils.ShowTip("⚠️ 未检测到有效摘抄文本", -1500)
        return
    }

    ; 1. 记录触发摘抄的源窗口 (如 Chrome 浏览器)
    sourceHwnd := (g_LastActiveTargetWin && WinExist("ahk_id " . g_LastActiveTargetWin)) ? g_LastActiveTargetWin : WinActive("A")
    if (sourceHwnd && WinGetProcessName("ahk_id " . sourceHwnd) = "marktext.exe") {
        sourceHwnd := 0
    }

    ; 2. 探测 MarkText 顶层真身窗口 (MRU 优先)
    mruHwnd := GetMruMarkTextHwnd()

    if (!mruHwnd) {
        CreateAndOpenNewExcerptFile(rawText)
        return
    }

    ; 强行穿透前台锁，唤醒目标 MarkText 并追加文本
    if !ActivateAndFocusMarkText(mruHwnd) {
        SysUtils.ShowTip("❌ 唤醒并聚焦 MarkText 失败", -1500)
        return
    }

    oldClip := SysUtils.SafeGetClipboardAll()
    SysUtils.SafeSetClipboard(rawText)
    if !ClipWait(0.5, 1) {
        SysUtils.SafeSetClipboard(oldClip)
        SysUtils.ShowTip("❌ 剪贴板设置失败", -1500)
        return
    }

    SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
    Sleep(40)

    ; 3. 移动到文末 -> 单次 Shift+Enter 软换行 (仅加入一个换行符，避免段落空行) -> 粘贴文本
    SetKeyDelay(20, 20)
    SendEvent("^{End}")
    Sleep(50)
    SendEvent("+{Enter}")
    Sleep(50)
    SendEvent("^v")
    Sleep(250)
    SetKeyDelay(10, -1)

    SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")

    SysUtils.SafeSetClipboard(oldClip)
    SysUtils.ShowTip("📋 已追加摘抄至 MarkText", -2000)

    ; 4. 平滑恢复到原本的源窗口
    if (sourceHwnd && WinExist("ahk_id " . sourceHwnd)) {
        Sleep(60)
        SysUtils.BringToTop(sourceHwnd)
    }
}

; --- MarkText 划词摘抄右键入口 (强制新建独立文件，无视是否已开窗口) ---
TriggerExcerptSaveNew(*) {
    global g_LastCopiedText
    RadialCluster.HideAll()

    rawText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (rawText == "") {
        SysUtils.ShowTip("⚠️ 未检测到有效摘抄文本", -1500)
        return
    }

    SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
    CreateAndOpenNewExcerptFile(rawText)
}

; --- 通用：在桌面创建独立 Markdown 文件并使用 MarkText 打开 ---
CreateAndOpenNewExcerptFile(rawText) {
    cleanTitle := SubStr(rawText, 1, 20)
    cleanTitle := RegExReplace(cleanTitle, '[\\/:*?"<>|\r\n\t]+', "_")
    cleanTitle := Trim(cleanTitle, " _`t`r`n")
    if (cleanTitle == "") {
        cleanTitle := "摘抄_" . FormatTime(A_Now, "yyyyMMdd_HHmm")
    }

    basePath := A_Desktop "\" cleanTitle
    targetFile := basePath . ".md"
    if FileExist(targetFile) {
        idx := 1
        while FileExist(basePath . "_" . idx . ".md") {
            idx++
        }
        targetFile := basePath . "_" . idx . ".md"
    }

    try {
        FileAppend(rawText . "`n", targetFile, "UTF-8")
    } catch as err {
        SysUtils.ShowTip("❌ 创建摘抄文件失败: " . err.Message, -2500)
        return
    }

    realExe := GetMarkTextExePath()
    try {
        Run('"' realExe '" "' targetFile '"')
        SysUtils.ShowTip("📝 已新建独立摘抄文件：`n" . cleanTitle . ".md", -2000)
    } catch as err {
        SysUtils.ShowTip("❌ 启动 MarkText 失败: " . err.Message, -2500)
    }
}

; --- 突破 Windows 前台锁与最小化状态，强行激活并物理聚焦 MarkText 编辑区 ---
ActivateAndFocusMarkText(hwnd) {
    if !hwnd || !WinExist("ahk_id " . hwnd)
        return false

    if (WinGetMinMax("ahk_id " . hwnd) == -1) {
        DllCall("User32\ShowWindow", "Ptr", hwnd, "Int", 9)
        Sleep(100)
    }

    hCurWnd := DllCall("User32\GetForegroundWindow", "Ptr")
    curThread := DllCall("Kernel32\GetCurrentThreadId", "UInt")
    fgThread := DllCall("User32\GetWindowThreadProcessId", "Ptr", hCurWnd, "Ptr", 0, "UInt")
    appThread := DllCall("User32\GetWindowThreadProcessId", "Ptr", hwnd, "Ptr", 0, "UInt")

    if (fgThread != 0 && fgThread != curThread)
        DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", fgThread, "Int", 1)
    if (appThread != 0 && appThread != curThread)
        DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", appThread, "Int", 1)

    DllCall("User32\keybd_event", "UChar", 0x12, "UChar", 0, "UInt", 0, "UPtr", 0)
    DllCall("User32\keybd_event", "UChar", 0x12, "UChar", 0, "UInt", 2, "UPtr", 0)

    DllCall("User32\BringWindowToTop", "Ptr", hwnd)
    DllCall("User32\SetForegroundWindow", "Ptr", hwnd)
    WinActivate("ahk_id " . hwnd)

    if (fgThread != 0 && fgThread != curThread)
        DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", fgThread, "Int", 0)
    if (appThread != 0 && appThread != curThread)
        DllCall("User32\AttachThreadInput", "UInt", curThread, "UInt", appThread, "Int", 0)

    if !WinWaitActive("ahk_id " . hwnd, , 2) {
        WinActivate("ahk_id " . hwnd)
        Sleep(100)
    }

    CoordMode("Mouse", "Screen")
    MouseGetPos(&oldX, &oldY)
    WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)

    clickX := wx + Round(ww * 0.5)
    clickY := wy + Round(wh * 0.4)

    DllCall("User32\SetCursorPos", "Int", clickX, "Int", clickY)
    DllCall("User32\mouse_event", "UInt", 0x0002, "UInt", 0, "UInt", 0, "UInt", 0, "UPtr", 0)
    DllCall("User32\mouse_event", "UInt", 0x0004, "UInt", 0, "UInt", 0, "UInt", 0, "UPtr", 0)
    DllCall("User32\SetCursorPos", "Int", oldX, "Int", oldY)

    Sleep(120)
    return true
}

GetMruMarkTextHwnd() {
    global g_LastMarkTextHwnd

    if (g_LastMarkTextHwnd && WinExist("ahk_id " . g_LastMarkTextHwnd)) {
        if IsValidMarkTextWindow(g_LastMarkTextHwnd)
            return g_LastMarkTextHwnd
    }

    for hwnd in WinGetList("ahk_exe marktext.exe") {
        if IsValidMarkTextWindow(hwnd) {
            g_LastMarkTextHwnd := hwnd
            return hwnd
        }
    }
    return 0
}

IsValidMarkTextWindow(hwnd) {
    if !WinExist("ahk_id " . hwnd)
        return false

    title := WinGetTitle("ahk_id " . hwnd)
    if (title == "")
        return false

    exStyle := WinGetExStyle("ahk_id " . hwnd)
    if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
        return false

    class := WinGetClass("ahk_id " . hwnd)
    if (class != "Chrome_WidgetWin_1" && !InStr(class, "Widget"))
        return false

    owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
    if (owner != 0 && DllCall("User32\IsWindowVisible", "Ptr", owner))
        return false

    if (WinGetMinMax("ahk_id " . hwnd) != -1) {
        WinGetPos(,, &w, &h, "ahk_id " . hwnd)
        if (w < 200 || h < 200)
            return false
    }

    return true
}

OpenNewMarkTextWindow() {
    mruHwnd := GetMruMarkTextHwnd()

    if (mruHwnd) {
        if ActivateAndFocusMarkText(mruHwnd) {
            SendEvent("{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
            Sleep(60)
            SetKeyDelay(35, 35)
            SendEvent("{Ctrl Down}{Shift Down}n{Shift Up}{Ctrl Up}")
            SetKeyDelay(10, -1)
            SysUtils.ShowTip("🪟 已打开 MarkText 新窗口", -1500)
            return
        }
    }

    realExe := GetMarkTextExePath()
    try {
        Run('"' realExe '"')
        SysUtils.ShowTip("🚀 正在启动 MarkText 新窗口...", -1500)
    } catch as err {
        SysUtils.ShowTip("❌ 启动 MarkText 失败: " . err.Message, -2500)
    }
}

GetMarkTextExePath() {
    global APP_MarkText
    if hwnd := WinExist("ahk_exe marktext.exe") {
        try {
            procPath := WinGetProcessPath("ahk_id " . hwnd)
            if FileExist(procPath)
                return procPath
        }
    }
    if FileExist(APP_MarkText)
        return APP_MarkText

    candidates := [
        EnvGet("LOCALAPPDATA") "\Programs\marktext\MarkText.exe",
        EnvGet("LOCALAPPDATA") "\Programs\MarkText\MarkText.exe",
        EnvGet("ProgramFiles") "\MarkText\MarkText.exe",
        EnvGet("ProgramFiles") "\marktext\marktext.exe",
        EnvGet("ProgramFiles(x86)") "\MarkText\MarkText.exe"
    ]
    for p in candidates {
        if (p != "" && FileExist(p))
            return p
    }
    return "marktext.exe"
}
````

---

### 83. `Z-Modules\externaltools\EtQuickFind.ahk`

* **文件名**：`EtQuickFind.ahk`
* **相对路径**：`Z-Modules\externaltools\EtQuickFind.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\externaltools\EtQuickFind.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：189 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\externaltools\EtQuickFind.ahk
; 说明: 当前激活窗口极速 Ctrl+F 剪贴板内容查询与 F3 查找下一个 (find.png)
; ==============================================================================

IsValidFindTargetWindow(hwnd, myPID := 0) {
    if (!hwnd || !WinExist("ahk_id " . hwnd))
        return false

    if (!myPID)
        myPID := ProcessExist()

    try {
        if (WinGetPID("ahk_id " . hwnd) == myPID)
            return false
    } catch {
        return false
    }

    cls := ""
    try cls := WinGetClass("ahk_id " . hwnd)
    static shellClasses := Map(
        "Progman", true,
        "WorkerW", true,
        "Shell_TrayWnd", true,
        "Shell_SecondaryTrayWnd", true,
        "Windows.UI.Core.CoreWindow", true,
        "XamlExplorerHostIslandWindow", true,
        "NotifyIconOverflowWindow", true,
        "MultitaskingViewFrame", true,
        "ForegroundStaging", true
    )
    if (cls == "" || shellClasses.Has(cls))
        return false

    return true
}

ResolveFindTargetWindow() {
    global g_LastActiveTargetWin
    myPID := ProcessExist()

    ; 1. 优先锁定当前激活窗口（自动穿透子控件至顶层主窗口）
    actHwnd := WinActive("A")
    if (actHwnd) {
        rootHwnd := DllCall("User32\GetAncestor", "Ptr", actHwnd, "UInt", 2, "Ptr")
        candHwnd := (rootHwnd && WinExist("ahk_id " . rootHwnd)) ? rootHwnd : actHwnd
        if IsValidFindTargetWindow(candHwnd, myPID)
            return candHwnd
    }

    ; 2. 失焦或从托盘呼出时，回退至最近划词/活动目标窗口
    if (IsSet(g_LastActiveTargetWin) && g_LastActiveTargetWin) {
        rootLast := DllCall("User32\GetAncestor", "Ptr", g_LastActiveTargetWin, "UInt", 2, "Ptr")
        candLast := (rootLast && WinExist("ahk_id " . rootLast)) ? rootLast : g_LastActiveTargetWin
        if IsValidFindTargetWindow(candLast, myPID)
            return candLast
    }

    ; 3. 兜底检测鼠标指针所在窗口
    oldCoord := A_CoordModeMouse
    CoordMode("Mouse", "Screen")
    MouseGetPos(,, &hoverHwnd)
    CoordMode("Mouse", oldCoord)

    if (hoverHwnd) {
        rootHover := DllCall("User32\GetAncestor", "Ptr", hoverHwnd, "UInt", 2, "Ptr")
        candHover := (rootHover && WinExist("ahk_id " . rootHover)) ? rootHover : hoverHwnd
        if IsValidFindTargetWindow(candHover, myPID)
            return candHover
    }

    return 0
}

ExtractFindQueryText(&isImageOnly := false) {
    global g_LastCopiedText
    isImageOnly := false

    ; 1. 若剪贴板为资源管理器复制的文件 (CF_HDROP: 15)，提取首个有效文件名作为搜索词
    if DllCall("IsClipboardFormatAvailable", "UInt", 15) {
        rawPaths := SysUtils.SafeGetClipboard()
        if (rawPaths != "") {
            lines := StrSplit(rawPaths, "`n", "`r")
            for line in lines {
                cleanPath := Trim(line, ' "`t')
                if (cleanPath != "" && FileExist(cleanPath)) {
                    SplitPath(cleanPath, &outFileName)
                    if (outFileName != "")
                        return outFileName
                }
            }
        }
    }

    ; 2. 读取当前剪贴板纯文本
    rawClip := SysUtils.SafeGetClipboard()
    trimmed := Trim(rawClip, " `t`r`n")

    if (trimmed == "") {
        ; 检测是否为纯位图图像 (CF_BITMAP: 2, CF_DIB: 8, CF_DIBV5: 17)
        if (DllCall("IsClipboardFormatAvailable", "UInt", 2)
         || DllCall("IsClipboardFormatAvailable", "UInt", 8)
         || DllCall("IsClipboardFormatAvailable", "UInt", 17)) {
            isImageOnly := true
            return ""
        }
        trimmed := Trim(g_LastCopiedText, " `t`r`n")
    }

    if (trimmed == "")
        return ""

    ; 3. 多行与连续空白收敛为单空格，并限制最大长度防止撑爆单行搜索框
    queryText := RegExReplace(trimmed, "[\r\n\t]+", " ")
    queryText := RegExReplace(queryText, "\s{2,}", " ")
    queryText := Trim(queryText, " ")

    if (StrLen(queryText) > 200)
        queryText := SubStr(queryText, 1, 200)

    return queryText
}

; --- 左键点击 find.png：在目标窗口触发 Ctrl+F 并自动填入剪贴板查询词 ---
TriggerFindAction(*) {
    RadialCluster.HideAll()

    isImageOnly := false
    queryText := ExtractFindQueryText(&isImageOnly)
    if (queryText == "") {
        SysUtils.ShowTip(isImageOnly ? "⚠️ 当前剪贴板为图片，无可用查找文本" : "⚠️ 剪贴板中无有效查询文本", 1500)
        return
    }

    targetHwnd := ResolveFindTargetWindow()
    if (targetHwnd) {
        SysUtils.BringToTop(targetHwnd)
        WinWaitActive("ahk_id " . targetHwnd, , 0.45)
        Sleep(25)
    }

    rawClip := SysUtils.SafeGetClipboard()
    needRestoreClip := false
    oldClip := ""
    if (rawClip !== queryText) {
        oldClip := SysUtils.SafeGetClipboardAll()
        ClipboardWatcher.SuppressAutoImage(1200)
        if SysUtils.SafeSetClipboard(queryText) {
            needRestoreClip := true
        }
    }

    try {
        SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
        Sleep(20)
        SendEvent("^f")
        Sleep(120)
        SendEvent("^a")
        Sleep(25)
        SendEvent("^v")
        Sleep(45)

        preview := (StrLen(queryText) > 24) ? (SubStr(queryText, 1, 24) . "…") : queryText
        SysUtils.ShowTip("🔍 已查找：" . preview, 1200)
    } finally {
        if (needRestoreClip && IsObject(oldClip)) {
            ClipboardWatcher.SuppressAutoImage(1200)
            SysUtils.SafeSetClipboard(oldClip)
        }
    }
}

; --- 右键点击 find.png：在当前激活窗口发送 F3 跳转到下一个匹配项 ---
TriggerFindNextAction(*) {
    RadialCluster.HideAll()

    targetHwnd := ResolveFindTargetWindow()
    if (targetHwnd) {
        SysUtils.BringToTop(targetHwnd)
        WinWaitActive("ahk_id " . targetHwnd, , 0.45)
        Sleep(20)
    }

    SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
    Sleep(15)
    SendEvent("{F3}")
}
````

---

### 84. `Z-Modules\icon-layout\icon-layout_config.json`

* **文件名**：`icon-layout_config.json`
* **相对路径**：`Z-Modules\icon-layout\icon-layout_config.json`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\icon-layout\icon-layout_config.json`
* **文件类型**：JSON 配置文件 (`.json`)
* **代码行数**：10 行

````json
{
  "transparency": 15,
  "lock_aspect": false,
  "auto_save": true,
  "auto_reload_ahk": true,
  "show_polar_grid": true,
  "snap_guides": true,
  "show_panel_bounds": true,
  "preview_mode": "full"
}
````

---

### 85. `Z-Modules\icon-layout\icon_layout.py`

* **文件名**：`icon_layout.py`
* **相对路径**：`Z-Modules\icon-layout\icon_layout.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\icon-layout\icon_layout.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：30 行

````python
# -*- coding: utf-8 -*-
"""
Visual Radial Cluster Layout Designer for Hotkey-R Project
Path: Z-Modules/icon-layout/icon-layout.py
Companion Style: Z-Modules/window_list_server.py (Pure White / Dark Glass, Rose & Orange Accents)
"""

import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from app.constants import enforce_single_instance
from app.qt_compat import QApplication, make_ui_font
from app.designer_window import LayoutDesigner


def main():
    enforce_single_instance()
    app = QApplication.instance() or QApplication(sys.argv)
    app.setFont(make_ui_font(9))
    win = LayoutDesigner()
    win.show()
    sys.exit(app.exec() if hasattr(app, "exec") else app.exec_())


if __name__ == "__main__":
    main()
````

---

### 86. `Z-Modules\icon-layout\run_test_Python.bat`

* **文件名**：`run_test_Python.bat`
* **相对路径**：`Z-Modules\icon-layout\run_test_Python.bat`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\icon-layout\run_test_Python.bat`
* **文件类型**：Windows 批处理 (`.bat`)
* **代码行数**：75 行

````batch
@echo off
chcp 65001 >nul
cd /d "%~dp0"
setlocal enabledelayedexpansion

set "py_count=0"

:: 遍历当前目录下的所有 .py 文件并记录编号
for %%f in (*.py) do (
    set /a py_count+=1
    set "py_!py_count!=%%f"
)

:: 判断文件数量
if !py_count! equ 0 goto :no_py
if !py_count! equ 1 (
    set "target_py=!py_1!"
    goto :run_py
)

:: 存在多个 Python 文件时，进入交互选择菜单
:select_py
cls
echo ========================================================
echo 检测到当前目录下存在 !py_count! 个 Python 脚本，请选择：
echo ========================================================
for /l %%i in (1, 1, !py_count!) do (
    echo   [%%i] !py_%%i!
)
echo ========================================================
echo.

set "choice="
set /p "choice=请输入要运行的脚本序号 (1-!py_count!): "

:: 校验输入有效性
if not defined choice goto :invalid_choice
for /f "delims=0123456789" %%a in ("!choice!") do goto :invalid_choice
if !choice! lss 1 goto :invalid_choice
if !choice! gtr !py_count! goto :invalid_choice

set "target_py=!py_%choice%!"
goto :run_py

:invalid_choice
echo.
echo [错误] 输入的序号无效，按任意键重新选择...
pause >nul
goto :select_py

:run_py
echo.
echo ========================================================
echo [已选定] !target_py!
echo [运行中] 正在启动 Python 脚本...
echo ========================================================
echo.

:: 运行选定的 Python 脚本
python "!target_py!"

echo.
echo ========================================================
echo [提示] 脚本执行完毕。终端保持就绪状态，可继续输入命令。
echo ========================================================
goto :keep_terminal

:no_py
echo ========================================================
echo [错误] 当前目录下未找到任何 .py 文件！
echo ========================================================
goto :keep_terminal

:keep_terminal
cmd /k
````

---

### 87. `Z-Modules\icon-layout\app\__init__.py`

* **文件名**：`__init__.py`
* **相对路径**：`Z-Modules\icon-layout\app\__init__.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\icon-layout\app\__init__.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：2 行

````python
# -*- coding: utf-8 -*-
"""Modular package for Hotkey-R RadialCluster layout designer (icon-layout)."""
````

---

### 88. `Z-Modules\icon-layout\app\ahk_sync.py`

* **文件名**：`ahk_sync.py`
* **相对路径**：`Z-Modules\icon-layout\app\ahk_sync.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\icon-layout\app\ahk_sync.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：607 行

````python
# -*- coding: utf-8 -*-
"""
Modular AHK Codebase Sync Engine.
Supports the refactored Z-Lib/RadialCluster.ahk facade and Z-Lib/radialcluster/*.ahk submodules:
  - RcState.ahk      -> BG_PADDING, BG_CORNER_RADIUS, BG_TRANSPARENCY_PERCENT, BG_COLOR_RGB, keepAliveMap
  - RcController.ahk -> ShowImageMode() image / pure_file item sets
  - RcLayout.ahk     -> offY hide threshold
  - RadialCluster.ahk (or radialcluster/*.ahk) -> RegisterAllItems() AddItem(...) entries
  - Z-Config/Settings.ahk & Z-Config/SiteConfigs.ahk -> offsets, sizes & icon paths
"""

from dataclasses import dataclass, field
import os
from pathlib import Path
import re
import subprocess
import threading
import time

from .config_store import send_toast_notification
from .constants import (
    DEFAULT_BG_COLOR_RGB,
    DEFAULT_BG_CORNER_RADIUS,
    DEFAULT_BG_PADDING,
    DEFAULT_BG_TRANSPARENCY,
    DEFAULT_HIDE_Y_THRESHOLD,
    DEFAULT_IMAGE_MODE_IDS,
    DEFAULT_KEEP_ALIVE_IDS,
    DEFAULT_PURE_FILE_MODE_IDS,
    FRIENDLY_LABELS,
    SCRIPT_DIR,
)
from .qt_compat import QPixmap


@dataclass
class RadialClusterSpec:
    bg_padding: int = DEFAULT_BG_PADDING
    bg_corner_radius: int = DEFAULT_BG_CORNER_RADIUS
    bg_transparency: int = DEFAULT_BG_TRANSPARENCY
    bg_color_rgb: int = DEFAULT_BG_COLOR_RGB
    hide_y_threshold: int = DEFAULT_HIDE_Y_THRESHOLD
    image_mode_ids: set = field(default_factory=lambda: set(DEFAULT_IMAGE_MODE_IDS))
    pure_file_mode_ids: set = field(default_factory=lambda: set(DEFAULT_PURE_FILE_MODE_IDS))
    keep_alive_ids: set = field(default_factory=lambda: set(DEFAULT_KEEP_ALIVE_IDS))


def _read_text_preserve_bom(path: Path) -> tuple:
    raw = path.read_bytes()
    has_bom = raw.startswith(b"\xef\xbb\xbf")
    enc = "utf-8-sig" if has_bom else "utf-8"
    return raw.decode(enc, errors="ignore"), has_bom


def _write_text_preserve_bom(path: Path, text: str, has_bom: bool):
    enc = "utf-8-sig" if has_bom else "utf-8"
    with open(path, "w", encoding=enc, newline="") as f:
        f.write(text)


def _strip_ahk_comment_line(line: str) -> str:
    in_quote = False
    quote_char = ""
    for i, ch in enumerate(line):
        if not in_quote:
            if ch in ('"', "'"):
                in_quote = True
                quote_char = ch
            elif ch == ";" and (i == 0 or line[i - 1].isspace()):
                return line[:i]
        elif ch == quote_char:
            if i == 0 or line[i - 1] != "`":
                in_quote = False
    return line


def _strip_ahk_comments(text: str) -> str:
    return "\n".join(_strip_ahk_comment_line(line) for line in text.splitlines())


def _parse_args_respecting_quotes(s: str) -> list:
    args = []
    cur = []
    in_quote = False
    quote_char = ""
    for i, ch in enumerate(s):
        if not in_quote:
            if ch in ('"', "'"):
                in_quote = True
                quote_char = ch
                cur.append(ch)
            elif ch == ",":
                args.append("".join(cur).strip())
                cur = []
            else:
                cur.append(ch)
        else:
            cur.append(ch)
            if ch == quote_char and (i == 0 or s[i - 1] != "`"):
                in_quote = False
    if cur:
        args.append("".join(cur).strip())
    return args


class CodebaseSyncEngine:
    def __init__(self, project_root: Path = None):
        self.project_root = self.detect_project_root(project_root)
        self.update_paths(self.project_root)
        self.spec = RadialClusterSpec()
        self._reload_lock = threading.Lock()
        self._is_reloading = False

    @staticmethod
    def detect_project_root(hint: Path = None) -> Path:
        candidates = []
        if hint:
            candidates.append(Path(hint))
        candidates.extend([
            SCRIPT_DIR,
            SCRIPT_DIR.parent,
            SCRIPT_DIR.parent.parent,
            Path(r"C:\Users\raymond\Desktop\Hotkey-R"),
            Path.cwd(),
        ])
        for c in candidates:
            try:
                c_res = c.resolve()
                if (c_res / "Hotkey-R.ahk").is_file() or (c_res / "Z-Config").is_dir():
                    return c_res
            except Exception:
                continue
        return Path(r"C:\Users\raymond\Desktop\Hotkey-R")

    def update_paths(self, root: Path):
        self.project_root = Path(root).resolve()
        self.path_main_ahk = self.project_root / "Hotkey-R.ahk"
        self.path_settings = self.project_root / "Z-Config" / "Settings.ahk"
        self.path_site_configs = self.project_root / "Z-Config" / "SiteConfigs.ahk"
        self.path_cluster = self.project_root / "Z-Lib" / "RadialCluster.ahk"
        self.path_cluster_dir = self.project_root / "Z-Lib" / "radialcluster"
        self.path_rc_state = self.path_cluster_dir / "RcState.ahk"
        self.path_rc_layout = self.path_cluster_dir / "RcLayout.ahk"
        self.path_rc_controller = self.path_cluster_dir / "RcController.ahk"
        self.photo_dir = self.project_root / "Z-Resources" / "photo"

    def _read_first_existing(self, *paths: Path) -> str:
        for p in paths:
            if p and p.is_file():
                text, _ = _read_text_preserve_bom(p)
                return text
        return ""

    # --- Parse constants & mode sets from Z-Lib\radialcluster\*.ahk ---
    def load_cluster_spec(self) -> RadialClusterSpec:
        spec = RadialClusterSpec()

        state_text = self._read_first_existing(self.path_rc_state, self.path_cluster)
        if state_text:
            m = re.search(r'static\s+BG_PADDING\s*:=\s*(\d+)', state_text)
            if m:
                spec.bg_padding = max(0, int(m.group(1)))

            m = re.search(r'static\s+BG_CORNER_RADIUS\s*:=\s*(\d+)', state_text)
            if m:
                spec.bg_corner_radius = max(0, int(m.group(1)))

            m = re.search(r'static\s+BG_TRANSPARENCY_PERCENT\s*:=\s*(\d+)', state_text)
            if m:
                spec.bg_transparency = max(0, min(100, int(m.group(1))))

            m = re.search(r'static\s+BG_COLOR_RGB\s*:=\s*(0x[0-9a-fA-F]+|\d+)', state_text)
            if m:
                spec.bg_color_rgb = int(m.group(1), 0)

            m_ka = re.search(r'keepAliveMap\s*:=\s*Map\s*\((.*?)\)', state_text, re.DOTALL)
            if m_ka:
                ka_ids = set(re.findall(r'"([^"]+)"\s*,\s*true', m_ka.group(1), re.IGNORECASE))
                if ka_ids:
                    spec.keep_alive_ids = ka_ids

        layout_text = self._read_first_existing(self.path_rc_layout, self.path_rc_controller, self.path_cluster)
        if layout_text:
            m_hide = re.search(r'offY\s*>=\s*(\d+)', layout_text)
            if m_hide:
                spec.hide_y_threshold = int(m_hide.group(1))

        ctrl_text = self._read_first_existing(self.path_rc_controller, self.path_cluster)
        if ctrl_text:
            m_img = re.search(
                r'if\s*\(\s*isPureFile\s*\)\s*\{([^}]*)\}\s*else\s*\{([^}]*)\}',
                ctrl_text,
                re.DOTALL,
            )
            if m_img:
                pure_ids = set(re.findall(r'id\s*==\s*"([^"]+)"', m_img.group(1)))
                img_ids = set(re.findall(r'id\s*==\s*"([^"]+)"', m_img.group(2)))
                if pure_ids:
                    spec.pure_file_mode_ids = pure_ids
                if img_ids:
                    spec.image_mode_ids = img_ids

        self.spec = spec
        return spec

    # --- Resolve ICON_* definitions (supports multi-line ResolveIconPath & A_ScriptDir paths) ---
    def _resolve_icon_candidate(self, raw_token: str) -> str:
        token = raw_token.strip().strip('"').strip("'")
        if not token:
            return ""

        candidates = []
        rel_path = Path(token)

        # Case 1: Absolute path
        if rel_path.is_absolute() and ":" in token:
            candidates.append(rel_path)
        # Case 2: Fragment from A_ScriptDir "\English-Learning\..."
        elif token.startswith(("\\", "/")):
            cleaned = token.lstrip("\\/")
            candidates.append(self.project_root / cleaned)
            candidates.append(self.photo_dir / Path(cleaned).name)
        else:
            cleaned = token.lstrip("\\/")
            candidates.extend([
                self.project_root / "Z-Resources" / cleaned,
                self.project_root / cleaned,
            ])
            base_name = Path(cleaned).name
            alt_name = base_name.replace("_", "-") if "_" in base_name else base_name.replace("-", "_")
            for d in (
                self.photo_dir,
                self.project_root / "photo",
                self.project_root / "Z-Resources" / "prompts",
                self.project_root,
            ):
                candidates.append(d / base_name)
                if alt_name != base_name:
                    candidates.append(d / alt_name)

        for cand in candidates:
            try:
                if cand.is_file():
                    return str(cand)
            except Exception:
                continue
        return ""

    def resolve_icon_map(self) -> dict:
        resolved = {}
        if not self.path_site_configs.is_file():
            return resolved

        raw_text, _ = _read_text_preserve_bom(self.path_site_configs)
        text = _strip_ahk_comments(raw_text)

        # 1. Single-line or multi-line ResolveIconPath(...)
        resolve_pat = re.compile(
            r'(?:global\s+)?(ICON_[A-Za-z0-9_]+)\s*:=\s*ResolveIconPath\s*\((.*?)\)',
            re.DOTALL,
        )
        for m in resolve_pat.finditer(text):
            var_name = m.group(1)
            for qm in re.finditer(r'"([^"\r\n]+)"', m.group(2)):
                found = self._resolve_icon_candidate(qm.group(1))
                if found:
                    resolved[var_name] = found
                    break

        # 2. Fallback: direct path assignments containing image files
        direct_pat = re.compile(r'(?:global\s+)?(ICON_[A-Za-z0-9_]+)\s*:=\s*([^\r\n]+)')
        for m in direct_pat.finditer(text):
            var_name = m.group(1)
            if var_name in resolved:
                continue
            for qm in re.finditer(r'"([^"\r\n]+\.(?:png|ico|jpg|jpeg|bmp|webp))"', m.group(2), re.IGNORECASE):
                found = self._resolve_icon_candidate(qm.group(1))
                if found:
                    resolved[var_name] = found
                    break

        return resolved

    def find_fallback_icon(self, item_id: str) -> str:
        names = [f"{item_id}.png", f"{item_id.replace('_', '-')}.png", f"{item_id.replace('-', '_')}.png"]
        for d in (self.photo_dir, self.project_root / "photo", self.project_root):
            if not d.is_dir():
                continue
            for fn in names:
                p = d / fn
                if p.is_file():
                    return str(p)
        return ""

    # --- Locate RadialCluster.ahk and/or radialcluster\*.ahk files containing AddItem(...) ---
    def find_item_files(self) -> list:
        candidates = []
        if self.path_cluster.is_file():
            candidates.append(self.path_cluster)
        if self.path_cluster_dir.is_dir():
            candidates.extend(sorted(self.path_cluster_dir.glob("*.ahk")))

        matched = []
        pat = re.compile(r'(?:this\.)?AddItem\s*\(\s*["\']')
        for p in candidates:
            text, _ = _read_text_preserve_bom(p)
            for line in text.splitlines():
                stripped = line.lstrip()
                if stripped.startswith(";"):
                    continue
                if re.search(r'\bstatic\s+AddItem', line):
                    continue
                if pat.search(line):
                    matched.append(p)
                    break
        return matched

    def load_all_items(self) -> list:
        if not self.path_settings.is_file():
            return []

        spec = self.load_cluster_spec()
        item_files = self.find_item_files()
        if not item_files:
            return []

        settings_text, _ = _read_text_preserve_bom(self.path_settings)
        icon_map = self.resolve_icon_map()

        offset_vars = {}
        for m in re.finditer(r'global\s+(CFG_\w+Offset[XY])\s*:=\s*(-?\d+)', settings_text):
            offset_vars[m.group(1)] = int(m.group(2))

        size_vars = {}
        for m in re.finditer(r'global\s+(CFG_\w+Size)\s*:=\s*"([^"]*)"', settings_text):
            size_vars[m.group(1)] = m.group(2)

        items = []
        for src_file in item_files:
            text, _ = _read_text_preserve_bom(src_file)
            for line in text.splitlines():
                if line.lstrip().startswith(";"):
                    continue
                m = re.search(r'(?:this\.)?AddItem\s*\(\s*(?=["\'])', line)
                if not m or re.search(r'\bstatic\s+AddItem', line):
                    continue
                start_idx = m.end()
                end_idx = line.rfind(")")
                if end_idx == -1:
                    continue
                args = _parse_args_respecting_quotes(line[start_idx:end_idx])
                if len(args) < 6:
                    continue

                item_id = args[0].strip("'\"")
                raw_title = args[1].strip("'\"")
                icon_var = args[2].strip()
                offx_var = args[3].strip()
                offy_var = args[4].strip()
                action = args[5].strip("'\"")
                r_action = args[6].strip("'\"") if len(args) > 6 else ""
                size_opt = args[7].strip("'\"") if len(args) > 7 else "h44 w-1"
                fallback_text = args[8].strip("'\"") if len(args) > 8 else item_id
                is_special = (args[9].strip().lower() == "true") if len(args) > 9 else False

                if size_opt in size_vars:
                    size_opt = size_vars[size_opt]

                x_val = offset_vars.get(offx_var, 0)
                y_val = offset_vars.get(offy_var, 0)

                img_path = icon_map.get(icon_var, "") or self.find_fallback_icon(item_id)
                pixmap = QPixmap()
                orig_w, orig_h = 44, 44
                if img_path and os.path.isfile(img_path):
                    pm = QPixmap(img_path)
                    if not pm.isNull():
                        pixmap = pm
                        orig_w, orig_h = pm.width(), pm.height()

                aspect_ratio = orig_w / max(1, orig_h)
                w, h = self.compute_dimensions_from_size_opt(size_opt, aspect_ratio)
                size_var = offx_var.replace("OffsetX", "Size") if offx_var.endswith("OffsetX") else ""

                items.append({
                    "index": len(items) + 1,
                    "id": item_id,
                    "title": FRIENDLY_LABELS.get(item_id, raw_title or item_id),
                    "raw_title": raw_title,
                    "icon_var": icon_var,
                    "img_path": img_path,
                    "pixmap": pixmap,
                    "offx_var": offx_var,
                    "offy_var": offy_var,
                    "size_var": size_var,
                    "x": x_val,
                    "y": y_val,
                    "w": w,
                    "h": h,
                    "aspect_ratio": aspect_ratio,
                    "size_opt": size_opt,
                    "fallback_text": fallback_text,
                    "is_special_align": is_special,
                    "is_keep_alive": item_id in spec.keep_alive_ids,
                    "in_image_mode": item_id in spec.image_mode_ids,
                    "in_pure_file_mode": item_id in spec.pure_file_mode_ids,
                    "source_file": src_file,
                    "action": action,
                    "r_action": r_action,
                })

        return items

    @staticmethod
    def compute_dimensions_from_size_opt(size_opt: str, aspect_ratio: float) -> tuple:
        mh = re.search(r'\bh(\d+)', size_opt, re.IGNORECASE)
        mw = re.search(r'\bw(\d+)', size_opt, re.IGNORECASE)
        base_h = int(mh.group(1)) if mh else -1
        base_w = int(mw.group(1)) if mw else -1

        if base_h > 0 and base_w <= 0:
            h_val = max(16, base_h)
            w_val = max(16, int(round(h_val * aspect_ratio)))
            return w_val, h_val
        if base_w > 0 and base_h <= 0:
            w_val = max(16, base_w)
            h_val = max(16, int(round(w_val / max(0.1, aspect_ratio))))
            return w_val, h_val
        if base_w > 0 and base_h > 0:
            return max(16, base_w), max(16, base_h)
        return 44, 44

    @staticmethod
    def update_item_size_in_line(line: str, new_size_opt: str) -> str:
        m = re.search(r'(?:this\.)?AddItem\s*\(', line)
        if not m:
            return line
        start_idx = m.end()
        end_idx = line.rfind(")")
        if end_idx == -1:
            return line
        inside = line[start_idx:end_idx]

        args_spans = []
        cur_start = 0
        in_quote = False
        quote_char = ""
        for i, ch in enumerate(inside):
            if not in_quote:
                if ch in ('"', "'"):
                    in_quote = True
                    quote_char = ch
                elif ch == ",":
                    args_spans.append((cur_start, i))
                    cur_start = i + 1
            elif ch == quote_char and (i == 0 or inside[i - 1] != "`"):
                in_quote = False
        args_spans.append((cur_start, len(inside)))

        if len(args_spans) > 7:
            s_pos, e_pos = args_spans[7]
            arg_str = inside[s_pos:e_pos]
            stripped_arg = arg_str.strip()
            # Only overwrite literal strings; preserve variable references like CFG_*Size
            if not stripped_arg or stripped_arg[0] not in ('"', "'"):
                return line
            lead_ws = re.match(r'^\s*', arg_str).group(0)
            trail_ws = re.search(r'\s*$', arg_str).group(0)
            new_arg_str = f'{lead_ws}"{new_size_opt}"{trail_ws}'
            new_inside = inside[:s_pos] + new_arg_str + inside[e_pos:]
            return line[:start_idx] + new_inside + line[end_idx:]
        return line

    def save_items(self, items: list, lock_aspect: bool = True) -> tuple:
        if not self.path_settings.is_file():
            return False, "Missing Z-Config/Settings.ahk"

        try:
            settings_text, settings_bom = _read_text_preserve_bom(self.path_settings)
            items_by_file = {}

            for it in items:
                offx_var = it["offx_var"]
                offy_var = it["offy_var"]
                size_var = it.get("size_var", "")

                if lock_aspect:
                    orig_opt = it.get("size_opt", "h44 w-1")
                    new_opt = f"w{it['w']} h-1" if "h-1" in orig_opt else f"h{it['h']} w-1"
                else:
                    new_opt = f"w{it['w']} h{it['h']}"
                it["size_opt"] = new_opt

                pat_x = rf'(global\s+{re.escape(offx_var)}\s*:=\s*)-?\d+'
                pat_y = rf'(global\s+{re.escape(offy_var)}\s*:=\s*)-?\d+'
                has_x = bool(re.search(pat_x, settings_text))
                has_y = bool(re.search(pat_y, settings_text))

                if has_x:
                    settings_text = re.sub(pat_x, rf'\g<1>{int(it["x"])}', settings_text)
                if has_y:
                    settings_text = re.sub(pat_y, rf'\g<1>{int(it["y"])}', settings_text)

                if size_var:
                    pat_sz = rf'(global\s+{re.escape(size_var)}\s*:=\s*)"[^"]*"'
                    if re.search(pat_sz, settings_text):
                        settings_text = re.sub(pat_sz, rf'\g<1>"{new_opt}"', settings_text)

                valid_vars = all(re.fullmatch(r'CFG_\w+Offset[XY]', v or "") for v in (offx_var, offy_var))
                if (not has_x or not has_y) and valid_vars:
                    safe_x = re.sub(r'[^a-zA-Z0-9_]', '_', offx_var)
                    safe_y = re.sub(r'[^a-zA-Z0-9_]', '_', offy_var)
                    safe_sz = re.sub(r'[^a-zA-Z0-9_]', '_', size_var or f"CFG_{it['id']}Size")
                    settings_text += (
                        f"\nglobal {safe_x} := {int(it['x'])}\n"
                        f"global {safe_y} := {int(it['y'])}\n"
                        f"global {safe_sz} := \"{new_opt}\"\n"
                    )

                src_file = it.get("source_file") or self.path_cluster
                items_by_file.setdefault(Path(src_file), {})[it["id"]] = it

            _write_text_preserve_bom(self.path_settings, settings_text, settings_bom)

            for src_file, id_map in items_by_file.items():
                if not src_file.is_file():
                    continue
                content, has_bom = _read_text_preserve_bom(src_file)
                lines = content.splitlines(keepends=True)
                updated_lines = []
                for line in lines:
                    if not line.lstrip().startswith(";") and not re.search(r'\bstatic\s+AddItem', line):
                        m_id = re.search(r'(?:this\.)?AddItem\s*\(\s*["\']([^"\']+)["\']', line)
                        if m_id and m_id.group(1) in id_map:
                            line = self.update_item_size_in_line(line, id_map[m_id.group(1)]["size_opt"])
                    updated_lines.append(line)
                _write_text_preserve_bom(src_file, "".join(updated_lines), has_bom)

            return True, ""
        except Exception as e:
            return False, str(e)

    @staticmethod
    def resolve_ahk_exe() -> str:
        candidates = [
            r"C:\Program Files\AutoHotkey\v2\AutoHotkey64.exe",
            r"C:\Program Files\AutoHotkey\v2\AutoHotkey32.exe",
            os.path.join(os.environ.get("ProgramFiles", r"C:\Program Files"), "AutoHotkey", "v2", "AutoHotkey64.exe"),
            os.path.join(os.environ.get("LOCALAPPDATA", ""), "Programs", "AutoHotkey", "v2", "AutoHotkey64.exe"),
        ]
        for c in candidates:
            if c and os.path.isfile(c):
                return c
        return "AutoHotkey64.exe"

    def trigger_safe_ahk_reload(self, on_done=None):
        if not self.path_main_ahk.is_file():
            return

        def _worker():
            with self._reload_lock:
                if self._is_reloading:
                    return
                self._is_reloading = True
            try:
                ahk_exe = self.resolve_ahk_exe()
                creation_flags = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)

                val_proc = subprocess.run(
                    [ahk_exe, "/validate", "/ErrorStdOut", str(self.path_main_ahk)],
                    cwd=str(self.project_root),
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    errors="ignore",
                    creationflags=creation_flags,
                    timeout=5,
                )
                if val_proc.returncode != 0:
                    err_msg = (val_proc.stderr or "Syntax validation failed").strip()[:120]
                    send_toast_notification(f"AHK Reload Aborted: {err_msg}", 3000, "error")
                    if on_done:
                        on_done(False, err_msg)
                    return

                flag_path = Path(os.environ.get("TEMP", "")) / "ahk_reload_success.flag"
                try:
                    flag_path.write_text("1", encoding="utf-8")
                except Exception:
                    pass

                subprocess.Popen(
                    [ahk_exe, "/restart", str(self.path_main_ahk)],
                    cwd=str(self.project_root),
                    creationflags=creation_flags,
                )
                if on_done:
                    on_done(True, "AHK Reloaded")
            except Exception as e:
                if on_done:
                    on_done(False, str(e))
            finally:
                time.sleep(0.35)
                with self._reload_lock:
                    self._is_reloading = False

        threading.Thread(target=_worker, daemon=True).start()
````

---

### 89. `Z-Modules\icon-layout\app\config_store.py`

* **文件名**：`config_store.py`
* **相对路径**：`Z-Modules\icon-layout\app\config_store.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\icon-layout\app\config_store.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：95 行

````python
# -*- coding: utf-8 -*-
"""
Persistent UI configuration (with automatic migration from icon_layout_config.json)
and non-blocking toast notification helper.
"""

import json
import threading
import urllib.request

from .constants import (
    CONFIG_FILE,
    DEFAULT_TRANSPARENCY,
    LEGACY_CONFIG_FILE,
    NOTIFICATION_PORT,
)

VALID_PREVIEW_MODES = ("full", "image", "pure_file")


def clamp_transparency(val) -> int:
    try:
        v = int(val)
    except Exception:
        v = DEFAULT_TRANSPARENCY
    return max(0, min(95, v))


def normalize_preview_mode(mode) -> str:
    if isinstance(mode, str) and mode in VALID_PREVIEW_MODES:
        return mode
    return "full"


def load_ui_config() -> dict:
    defaults = {
        "transparency": DEFAULT_TRANSPARENCY,
        "lock_aspect": True,
        "auto_save": True,
        "auto_reload_ahk": True,
        "show_polar_grid": True,
        "snap_guides": True,
        "show_panel_bounds": True,
        "preview_mode": "full",
    }

    source_file = CONFIG_FILE if CONFIG_FILE.is_file() else (
        LEGACY_CONFIG_FILE if LEGACY_CONFIG_FILE.is_file() else None
    )
    if source_file is not None:
        try:
            data = json.loads(source_file.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                defaults.update(data)
        except Exception:
            pass

    defaults["transparency"] = clamp_transparency(defaults.get("transparency", DEFAULT_TRANSPARENCY))
    defaults["preview_mode"] = normalize_preview_mode(defaults.get("preview_mode", "full"))

    # Auto-persist migrated config into icon-layout_config.json
    if source_file == LEGACY_CONFIG_FILE and not CONFIG_FILE.is_file():
        save_ui_config(defaults)

    return defaults


def save_ui_config(cfg: dict):
    try:
        CONFIG_FILE.write_text(json.dumps(cfg, indent=2, ensure_ascii=False), encoding="utf-8")
    except Exception:
        pass


def send_toast_notification(text: str, duration: int = 1600, tip_type: str = "info"):
    def _worker():
        payload = json.dumps({
            "text": text,
            "duration": duration,
            "type": tip_type,
        }, ensure_ascii=False).encode("utf-8")
        url = f"http://127.0.0.1:{NOTIFICATION_PORT}/toast"
        req = urllib.request.Request(
            url,
            data=payload,
            headers={"Content-Type": "application/json; charset=utf-8"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=0.35):
                pass
        except Exception:
            pass

    threading.Thread(target=_worker, daemon=True).start()
````

---

### 90. `Z-Modules\icon-layout\app\constants.py`

* **文件名**：`constants.py`
* **相对路径**：`Z-Modules\icon-layout\app\constants.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\icon-layout\app\constants.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：174 行

````python
# -*- coding: utf-8 -*-
"""
Constants, palette, icon labels and Windows single-instance guard.
"""

import os
import sys
import ctypes
from ctypes import wintypes
from pathlib import Path

# ------------------------------------------------------------------------------
# Paths & Service Config
# ------------------------------------------------------------------------------
APP_DIR = Path(__file__).resolve().parent
SCRIPT_DIR = APP_DIR.parent
CONFIG_FILE = SCRIPT_DIR / "icon-layout_config.json"
LEGACY_CONFIG_FILE = SCRIPT_DIR / "icon_layout_config.json"

NOTIFICATION_PORT = 15057
DEFAULT_WINDOW_WIDTH = 1360
DEFAULT_WINDOW_HEIGHT = 860
DEFAULT_TRANSPARENCY = 0       # 0% = pure white (#FFFFFF), 1%~95% = dark glass

MUTEX_NAME = "Local\\Raymond_IconLayoutDesigner_Mutex"
WINDOW_TITLE = "Raymond Radial Cluster Layout Designer"

# ------------------------------------------------------------------------------
# RadialCluster Default Fallbacks (Overridden dynamically from radialcluster\*.ahk)
# ------------------------------------------------------------------------------
DEFAULT_BG_PADDING = 10
DEFAULT_BG_CORNER_RADIUS = 16
DEFAULT_BG_TRANSPARENCY = 95
DEFAULT_BG_COLOR_RGB = 0x808080
DEFAULT_HIDE_Y_THRESHOLD = 230
AHK_DEADZONE_R = 90

DEFAULT_IMAGE_MODE_IDS = {
    "prompt", "gemini", "claude", "openai",
    "wechat", "google_lens", "snipaste_paste", "paste_image", "padlock",
}
DEFAULT_PURE_FILE_MODE_IDS = {
    "prompt", "gemini", "claude", "openai", "padlock",
}
DEFAULT_KEEP_ALIVE_IDS = {
    "copy", "paste", "backspace", "undo", "close_session",
}

# ------------------------------------------------------------------------------
# Unified Accent Palette (Synced with window_list_server.py)
# ------------------------------------------------------------------------------
FONT_STYLE_BASE = 'font-family: "Consolas", "Microsoft YaHei UI", monospace;'
PALETTE_BLACK = "#18181B"
PALETTE_BLACK_SUB = "#52525B"
PALETTE_ROSE = "#E11D48"
PALETTE_ROSE_LIGHT = "#FB7185"
PALETTE_ROSE_DEEP = "#BE123C"
PALETTE_ORANGE = "#C2410C"
PALETTE_ORANGE_LIGHT = "#FB923C"
PALETTE_ORANGE_DEEP = "#9A3412"

# ------------------------------------------------------------------------------
# Human-friendly Display Labels (RadialCluster items)
# ------------------------------------------------------------------------------
FRIENDLY_LABELS = {
    "prompt_manager": "提示词库",
    "prompt": "Gemini Prompt",
    "snipaste_paste": "Snipaste 贴图(直达)",
    "openai": "ChatGPT 上传",
    "wechat": "微信 (Ctrl+Alt+W)",
    "gemini": "Gemini 上传",
    "claude": "Claude 上传",
    "padlock": "固定圆盘",
    "quick-all": "聚合全网搜索",
    "pixpin": "PixPin 截图",
    "snipaste": "Snipaste 截图/贴图",
    "ocr": "PowerToys OCR",
    "excerpt": "MarkText 摘抄",
    "douyin": "抖音搜索",
    "tiktok": "TikTok 搜索",
    "x": "X (Twitter)",
    "reddit": "Reddit 搜索",
    "zhihu": "知乎搜索",
    "bilibili": "Bilibili 搜索",
    "xiaohongshu": "小红书搜索",
    "youtube": "YouTube 搜索",
    "github": "GitHub 仓库搜索",
    "google": "Google 搜索",
    "google_image": "Google 图片搜索",
    "google_lens": "Google Lens",
    "google_scholar": "Google Scholar 学术",
    "edge": "Edge 搜索",
    "firefox": "Firefox 搜索",
    "shopping": "电商比价 (淘/闲/京)",
    "zlibrary": "Z-Library 电子书",
    "anna": "WeLib / Anna 电子书",
    "semiconductor": "硬件资料 (芯/立创)",
    "math": "CalcPlot3D 数学绘图",
    "pcb": "TI 参考设计 / PCB",
    "translate": "DeepSeek 翻译",
    "english_dict": "纯英英词典",
    "original": "生词本原句保存",
    "youglish": "YouGlish 发音",
    "kokoro_tts": "Kokoro TTS 朗读",
    "chat_tts": "ChatTTS 朗读",
    "everything": "Everything 搜索",
    "anytxt": "AnyTXT 全文搜索",
    "pwa": "Chrome / PWA 互转",
    "windows_list": "屏幕窗口列表",
    "find": "快速查找 (Ctrl+F)",
    "copy": "快速复制",
    "paste": "快速粘贴",
    "backspace": "退格删除",
    "undo": "撤销 / 重做",
    "copyq": "CopyQ 剪贴板历史",
    "wetype": "微信输入法",
    "pause": "脚本暂停控制",
    "maximize_win": "窗口最大化",
    "pin_window": "窗口固定置顶",
    "show_desktop": "显示桌面",
    "tile_1": "分屏 1 (全屏)",
    "tile_2": "分屏 2 (二分屏)",
    "tile_3": "分屏 3 (三分屏)",
    "tile_4": "分屏 4 (四分屏)",
    "tile_5": "分屏 5 (1/3 宽五叠)",
    "tile_6": "分屏 6 (居中六槽)",
    "vscode": "VS Code 打开目录",
    "powershell": "PowerShell 打开目录",
    "close_session": "关闭/恢复标签页",
    "baidunetdisk": "百度网盘 PWA",
    "kubo": "酷播影视搜索",
    "wps": "WPS 云盘",
    "wps_tingji": "WPS 听记",
    "az": "AZNude 搜索",
    "code_pack": "CodeContext 代码打包",
    "paste_image": "粘贴图片为 PNG",
}

# ------------------------------------------------------------------------------
# Single Instance Guard (Windows Named Mutex)
# ------------------------------------------------------------------------------
if os.name == "nt":
    _kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    _user32 = ctypes.WinDLL("user32", use_last_error=True)

    _kernel32.CreateMutexW.argtypes = [wintypes.LPVOID, wintypes.BOOL, wintypes.LPCWSTR]
    _kernel32.CreateMutexW.restype = wintypes.HANDLE
    _user32.FindWindowW.argtypes = [wintypes.LPCWSTR, wintypes.LPCWSTR]
    _user32.FindWindowW.restype = wintypes.HWND
    _user32.ShowWindow.argtypes = [wintypes.HWND, ctypes.c_int]
    _user32.ShowWindow.restype = wintypes.BOOL
    _user32.SetForegroundWindow.argtypes = [wintypes.HWND]
    _user32.SetForegroundWindow.restype = wintypes.BOOL
    _user32.IsIconic.argtypes = [wintypes.HWND]
    _user32.IsIconic.restype = wintypes.BOOL
else:
    _kernel32 = None
    _user32 = None

_g_mutex = None


def enforce_single_instance():
    global _g_mutex
    if os.name != "nt" or _kernel32 is None:
        return
    _g_mutex = _kernel32.CreateMutexW(None, True, MUTEX_NAME)
    if ctypes.get_last_error() == 183:  # ERROR_ALREADY_EXISTS
        hwnd = _user32.FindWindowW(None, WINDOW_TITLE)
        if hwnd:
            if _user32.IsIconic(hwnd):
                _user32.ShowWindow(hwnd, 9)
            _user32.SetForegroundWindow(hwnd)
        sys.exit(0)
````

---

### 91. `Z-Modules\icon-layout\app\designer_window.py`

* **文件名**：`designer_window.py`
* **相对路径**：`Z-Modules\icon-layout\app\designer_window.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\icon-layout\app\designer_window.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：467 行

````python
# -*- coding: utf-8 -*-
"""
Main window UI for the RadialCluster visual layout designer.
"""

from .ahk_sync import CodebaseSyncEngine
from .config_store import load_ui_config, normalize_preview_mode, save_ui_config, send_toast_notification
from .constants import (
    DEFAULT_WINDOW_HEIGHT,
    DEFAULT_WINDOW_WIDTH,
    PALETTE_BLACK_SUB,
    PALETTE_ORANGE,
    PALETTE_ROSE,
    WINDOW_TITLE,
)
from .layout_canvas import LayoutCanvas
from .qt_compat import (
    KEY_DOWN,
    KEY_ESC,
    KEY_LEFT,
    KEY_RIGHT,
    KEY_S,
    KEY_UP,
    KEY_Y,
    KEY_Z,
    MOD_CTRL,
    MOD_SHIFT,
    QComboBox,
    QFrame,
    QHBoxLayout,
    QIcon,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QPushButton,
    QPointF,
    QSize,
    QSpinBox,
    QTimer,
    QVBoxLayout,
    QWidget,
    ROLE_USER,
    SCROLL_PER_PIXEL,
    SHAPE_HLINE,
    has_mod,
    make_ui_font,
)


class LayoutDesigner(QWidget):
    def __init__(self):
        super().__init__()
        self.cfg = load_ui_config()
        self.engine = CodebaseSyncEngine()
        self.items = []
        self.undo_stack = []
        self.redo_stack = []
        self.dirty = False
        self._syncing_ui = False
        self._press_snapshot = None

        self.setWindowTitle(WINDOW_TITLE)
        self.resize(DEFAULT_WINDOW_WIDTH, DEFAULT_WINDOW_HEIGHT)
        icon_path = self.engine.photo_dir / "quick-all.png"
        if icon_path.is_file():
            self.setWindowIcon(QIcon(str(icon_path)))

        self.save_timer = QTimer(self)
        self.save_timer.setSingleShot(True)
        self.save_timer.timeout.connect(self.save)

        self._build_ui()
        self.reload_items()

    # --- UI Construction ------------------------------------------------------
    def _build_ui(self):
        root = QHBoxLayout(self)
        root.setContentsMargins(10, 10, 10, 10)
        root.setSpacing(10)

        # Left: search + list
        left = QVBoxLayout()
        self.search = QLineEdit()
        self.search.setPlaceholderText("搜索图标 (id / 名称)...")
        self.search.textChanged.connect(self.refresh_list)
        self.list = QListWidget()
        self.list.setIconSize(QSize(24, 24))
        self.list.setVerticalScrollMode(SCROLL_PER_PIXEL)
        self.list.currentItemChanged.connect(self.on_list_selected)
        self.list.setFixedWidth(270)
        left.addWidget(self.search)
        left.addWidget(self.list)
        root.addLayout(left)

        # Center: interactive canvas
        self.canvas = LayoutCanvas()
        self.canvas.lock_aspect = bool(self.cfg.get("lock_aspect", True))
        self.canvas.show_grid = bool(self.cfg.get("show_polar_grid", True))
        self.canvas.show_panel_bounds = bool(self.cfg.get("show_panel_bounds", True))
        self.canvas.snap = bool(self.cfg.get("snap_guides", True))
        self.canvas.preview_mode = normalize_preview_mode(self.cfg.get("preview_mode", "full"))
        self.canvas.dark = self.cfg.get("transparency", 0) > 0

        self.canvas.selectionChanged.connect(self.on_canvas_selected)
        self.canvas.dragStarted.connect(self._capture_press_snapshot)
        self.canvas.itemsEditing.connect(self.sync_editor)
        self.canvas.itemsEdited.connect(self.on_edit_committed)
        root.addWidget(self.canvas, 1)

        # Right: property & settings panel
        right = QVBoxLayout()
        right.setSpacing(6)
        self.lbl_title = QLabel("未选择图标")
        self.lbl_title.setFont(make_ui_font(11, True))
        self.lbl_title.setWordWrap(True)
        self.lbl_info = QLabel("")
        self.lbl_info.setWordWrap(True)
        self.lbl_info.setStyleSheet(f"color:{PALETTE_BLACK_SUB};")
        right.addWidget(self.lbl_title)
        right.addWidget(self.lbl_info)

        def make_spin(lo, hi):
            s = QSpinBox()
            s.setRange(lo, hi)
            s.valueChanged.connect(self.on_spin_changed)
            return s

        self.sp_x, self.sp_y = make_spin(-2000, 2000), make_spin(-2000, 2000)
        self.sp_w, self.sp_h = make_spin(16, 400), make_spin(16, 400)
        for label, widget in (("X 偏移", self.sp_x), ("Y 偏移", self.sp_y), ("宽 W", self.sp_w), ("高 H", self.sp_h)):
            row = QHBoxLayout()
            lb = QLabel(label)
            lb.setFixedWidth(56)
            row.addWidget(lb)
            row.addWidget(widget)
            right.addLayout(row)

        self.btn_hide = QPushButton("隐藏 / 显示该图标")
        self.btn_hide.clicked.connect(self.toggle_hidden)
        right.addWidget(self.btn_hide)

        # Preview mode selector (Full / Image Mode / Pure File Mode)
        mode_row = QHBoxLayout()
        mode_lbl = QLabel("预览")
        mode_lbl.setFixedWidth(40)
        self.mode_combo = QComboBox()
        self.mode_combo.addItem("完整面板 (Full)", "full")
        self.mode_combo.addItem("图片模式 (Image)", "image")
        self.mode_combo.addItem("纯文件模式 (Pure File)", "pure_file")
        init_idx = self.mode_combo.findData(self.canvas.preview_mode)
        self.mode_combo.setCurrentIndex(init_idx if init_idx >= 0 else 0)
        self.mode_combo.currentIndexChanged.connect(self.on_preview_mode_changed)
        mode_row.addWidget(mode_lbl)
        mode_row.addWidget(self.mode_combo, 1)
        right.addLayout(mode_row)

        line = QFrame()
        line.setFrameShape(SHAPE_HLINE)
        right.addWidget(line)

        def make_toggle(text, key, attr=None):
            b = QPushButton()
            b.setCheckable(True)
            b.setChecked(bool(self.cfg.get(key, True)))

            def upd():
                b.setText(f"{text}: {'开' if b.isChecked() else '关'}")
                self.cfg[key] = b.isChecked()
                if attr:
                    setattr(self.canvas, attr, b.isChecked())
                    self.canvas.update()
                save_ui_config(self.cfg)

            b.toggled.connect(lambda _: upd())
            upd()
            right.addWidget(b)
            return b

        make_toggle("圆角面板框预览", "show_panel_bounds", "show_panel_bounds")
        make_toggle("锁定宽高比", "lock_aspect", "lock_aspect")
        make_toggle("网格/极坐标", "show_polar_grid", "show_grid")
        make_toggle("5px 吸附 (Shift 关闭)", "snap_guides", "snap")
        make_toggle("自动保存", "auto_save")
        make_toggle("保存后重载 AHK", "auto_reload_ahk")

        self.btn_theme = QPushButton("切换深色 / 浅色画布")
        self.btn_theme.clicked.connect(self.toggle_theme)
        right.addWidget(self.btn_theme)

        right.addStretch(1)
        for text, fn in (
            ("撤销 (Ctrl+Z)", self.undo),
            ("重做 (Ctrl+Y)", self.redo),
            ("重新读取 AHK 配置", self.reload_items),
            ("居中视图", self.reset_view),
            ("保存 (Ctrl+S)", self.save),
        ):
            b = QPushButton(text)
            b.clicked.connect(fn)
            right.addWidget(b)

        self.lbl_status = QLabel("")
        self.lbl_status.setWordWrap(True)
        right.addWidget(self.lbl_status)

        hint = QLabel("拖动=移动 · 拖右下角=缩放 · 方向键=微调 (Shift×10)\n滚轮=缩放画布 · 中键拖动=平移 · Esc=退出")
        hint.setWordWrap(True)
        hint.setStyleSheet(f"color:{PALETTE_BLACK_SUB};")
        right.addWidget(hint)

        panel = QWidget()
        panel.setLayout(right)
        panel.setFixedWidth(258)
        root.addWidget(panel)

    # --- Data & Persistence ---------------------------------------------------
    def reload_items(self):
        sel = self.canvas.selected_id
        self.items = self.engine.load_all_items()
        self.canvas.set_items(self.items, self.engine.spec)
        if sel:
            self.canvas.select(sel)
        self.undo_stack.clear()
        self.redo_stack.clear()
        self.dirty = False
        self.refresh_list()
        self.sync_editor()
        if not self.items:
            self.status(f"未读取到图标: 请检查 {self.engine.path_cluster}", error=True)
        else:
            spec = self.engine.spec
            self.status(
                f"已加载 {len(self.items)} 个图标 (pad={spec.bg_padding}, r={spec.bg_corner_radius}, y≥{spec.hide_y_threshold} 隐藏)"
            )

    def _capture_press_snapshot(self):
        self._press_snapshot = self.snapshot()

    def snapshot(self):
        return [(it["x"], it["y"], it["w"], it["h"]) for it in self.items]

    def restore(self, snap):
        for it, (x, y, w, h) in zip(self.items, snap):
            it["x"], it["y"], it["w"], it["h"] = x, y, w, h
        self.canvas.update()
        self.sync_editor()
        self.refresh_list()
        self.mark_dirty()

    def push_undo(self, snap):
        if snap is None or snap == self.snapshot():
            return
        self.undo_stack.append(snap)
        self.undo_stack = self.undo_stack[-200:]
        self.redo_stack.clear()

    def undo(self):
        if self.undo_stack:
            self.redo_stack.append(self.snapshot())
            self.restore(self.undo_stack.pop())

    def redo(self):
        if self.redo_stack:
            self.undo_stack.append(self.snapshot())
            self.restore(self.redo_stack.pop())

    def mark_dirty(self):
        self.dirty = True
        self.status("有未保存的修改" + (" (将自动保存)" if self.cfg.get("auto_save") else ""))
        if self.cfg.get("auto_save"):
            self.save_timer.start(1200)

    def save(self):
        self.save_timer.stop()
        if not self.items:
            return
        ok, err = self.engine.save_items(self.items, self.cfg.get("lock_aspect", True))
        if not ok:
            self.status(f"保存失败: {err}", error=True)
            send_toast_notification(f"图标布局保存失败: {err}", 2500, "error")
            return
        self.dirty = False
        self.status("已保存到 Settings.ahk / RadialCluster.ahk")
        if self.cfg.get("auto_reload_ahk"):
            self.engine.trigger_safe_ahk_reload(
                lambda ok2, msg: send_toast_notification(
                    "图标布局已保存并重载" if ok2 else f"重载失败: {msg}",
                    1600,
                    "info" if ok2 else "error",
                )
            )
        else:
            send_toast_notification("图标布局已保存", 1400, "info")

    # --- UI Sync & Handlers ---------------------------------------------------
    def status(self, text: str, error: bool = False):
        self.lbl_status.setText(text)
        self.lbl_status.setStyleSheet(f"color:{PALETTE_ROSE if error else PALETTE_ORANGE};")

    def refresh_list(self):
        kw = self.search.text().strip().lower()
        hide_y = self.engine.spec.hide_y_threshold
        self._syncing_ui = True
        self.list.clear()
        for it in self.items:
            if kw and kw not in it["id"].lower() and kw not in it["title"].lower():
                continue
            tags = []
            if it["y"] >= hide_y:
                tags.append("隐藏")
            if it.get("is_keep_alive"):
                tags.append("保活")
            suffix = f"  [{'/'.join(tags)}]" if tags else ""
            li = QListWidgetItem(f"{it['title']}{suffix}")
            li.setData(ROLE_USER, it["id"])
            pm = it.get("pixmap")
            if pm is not None and not pm.isNull():
                li.setIcon(QIcon(pm))
            self.list.addItem(li)
            if it["id"] == self.canvas.selected_id:
                self.list.setCurrentItem(li)
        self._syncing_ui = False

    def sync_editor(self):
        it = self.canvas.selected()
        self._syncing_ui = True
        for w in (self.sp_x, self.sp_y, self.sp_w, self.sp_h, self.btn_hide):
            w.setEnabled(it is not None)
        if it:
            src_name = it["source_file"].name if it.get("source_file") else "RadialCluster.ahk"
            mode_tags = []
            if it.get("in_image_mode"):
                mode_tags.append("图片模式")
            if it.get("in_pure_file_mode"):
                mode_tags.append("纯文件")
            if it.get("is_keep_alive"):
                mode_tags.append("保活")
            if it.get("is_special_align"):
                mode_tags.append("右对齐")
            tags_line = ("模式: " + " · ".join(mode_tags)) if mode_tags else "模式: 完整面板"
            self.lbl_title.setText(it["title"])
            self.lbl_info.setText(
                f"id: {it['id']}\n"
                f"定义: {src_name}\n"
                f"变量: {it['offx_var']} / {it['offy_var']}\n"
                f"尺寸: {it['size_opt']}\n"
                f"{tags_line}"
            )
            self.sp_x.setValue(it["x"])
            self.sp_y.setValue(it["y"])
            self.sp_w.setValue(it["w"])
            self.sp_h.setValue(it["h"])
        else:
            self.lbl_title.setText("未选择图标")
            self.lbl_info.setText("")
        self._syncing_ui = False

    def on_preview_mode_changed(self):
        mode = normalize_preview_mode(self.mode_combo.currentData())
        self.canvas.preview_mode = mode
        self.cfg["preview_mode"] = mode
        save_ui_config(self.cfg)
        self.canvas.update()

    def on_list_selected(self, cur, _prev):
        if self._syncing_ui or cur is None:
            return
        self.canvas.select(cur.data(ROLE_USER))
        self.sync_editor()

    def on_canvas_selected(self, _id):
        self.refresh_list()
        self.sync_editor()

    def on_edit_committed(self):
        self.push_undo(self._press_snapshot)
        self._press_snapshot = None
        self.sync_editor()
        self.refresh_list()
        self.mark_dirty()

    def on_spin_changed(self, _v):
        if self._syncing_ui:
            return
        it = self.canvas.selected()
        if not it:
            return
        snap = self.snapshot()
        sender = self.sender()
        if sender is self.sp_w and self.canvas.lock_aspect:
            it["w"] = self.sp_w.value()
            it["h"] = max(16, int(round(it["w"] / max(0.1, it["aspect_ratio"]))))
        elif sender is self.sp_h and self.canvas.lock_aspect:
            it["h"] = self.sp_h.value()
            it["w"] = max(16, int(round(it["h"] * it["aspect_ratio"])))
        else:
            it["x"], it["y"] = self.sp_x.value(), self.sp_y.value()
            it["w"], it["h"] = self.sp_w.value(), self.sp_h.value()
        self.push_undo(snap)
        self.canvas.update()
        self.sync_editor()
        self.mark_dirty()

    def toggle_hidden(self):
        it = self.canvas.selected()
        if not it:
            return
        hide_y = self.engine.spec.hide_y_threshold
        snap = self.snapshot()
        if it["y"] >= hide_y:
            it["y"] = hide_y - 100
        else:
            it["y"] = hide_y + 20
        self.push_undo(snap)
        self.canvas.update()
        self.sync_editor()
        self.refresh_list()
        self.mark_dirty()

    def toggle_theme(self):
        self.canvas.dark = not self.canvas.dark
        self.cfg["transparency"] = 15 if self.canvas.dark else 0
        save_ui_config(self.cfg)
        self.canvas.update()

    def reset_view(self):
        self.canvas.zoom = 1.6
        self.canvas.pan = QPointF(0, 0)
        self.canvas.update()

    # --- Keyboard Shortcuts ---------------------------------------------------
    def keyPressEvent(self, e):
        k, mods = e.key(), e.modifiers()
        ctrl = has_mod(mods, MOD_CTRL)
        if ctrl and k == KEY_S:
            self.save()
        elif ctrl and k == KEY_Z:
            self.undo()
        elif ctrl and k == KEY_Y:
            self.redo()
        elif k == KEY_ESC:
            self.close()
        elif k in (KEY_LEFT, KEY_RIGHT, KEY_UP, KEY_DOWN) and self.canvas.selected() and not self.search.hasFocus():
            it = self.canvas.selected()
            step = 10 if has_mod(mods, MOD_SHIFT) else 1
            snap = self.snapshot()
            if k == KEY_LEFT:
                it["x"] -= step
            elif k == KEY_RIGHT:
                it["x"] += step
            elif k == KEY_UP:
                it["y"] -= step
            else:
                it["y"] += step
            self.push_undo(snap)
            self.canvas.update()
            self.sync_editor()
            self.mark_dirty()
        else:
            super().keyPressEvent(e)

    def closeEvent(self, e):
        if self.dirty:
            self.save()
        save_ui_config(self.cfg)
        super().closeEvent(e)
````

---

### 92. `Z-Modules\icon-layout\app\icon-layout_config.json`

* **文件名**：`icon-layout_config.json`
* **相对路径**：`Z-Modules\icon-layout\app\icon-layout_config.json`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\icon-layout\app\icon-layout_config.json`
* **文件类型**：JSON 配置文件 (`.json`)
* **代码行数**：10 行

````json
{
  "transparency": 15,
  "lock_aspect": true,
  "auto_save": true,
  "auto_reload_ahk": true,
  "show_polar_grid": true,
  "snap_guides": true,
  "show_panel_bounds": true,
  "preview_mode": "full"
}
````

---

### 93. `Z-Modules\icon-layout\app\layout_canvas.py`

* **文件名**：`layout_canvas.py`
* **相对路径**：`Z-Modules\icon-layout\app\layout_canvas.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\icon-layout\app\layout_canvas.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：360 行

````python
# -*- coding: utf-8 -*-
"""
Interactive visual layout canvas mirroring RcLayout.UpdateLayout() and RcGdipRenderer.RenderCanvas().
"""

from .ahk_sync import RadialClusterSpec
from .constants import (
    AHK_DEADZONE_R,
    PALETTE_BLACK,
    PALETTE_BLACK_SUB,
    PALETTE_ORANGE_LIGHT,
    PALETTE_ROSE,
    PALETTE_ROSE_LIGHT,
)
from .qt_compat import (
    ALIGN_CENTER,
    ANTIALIAS,
    CURSOR_ARROW,
    CURSOR_CLOSEDHAND,
    CURSOR_FDIAG,
    CURSOR_SIZEALL,
    FOCUS_STRONG,
    MOD_SHIFT,
    MOUSE_LEFT,
    MOUSE_MID,
    NO_BRUSH,
    PEN_DASH,
    PEN_DOT,
    QBrush,
    QColor,
    QPainter,
    QPen,
    QPointF,
    QRectF,
    QWidget,
    SMOOTH_PIXMAP,
    Signal,
    evt_mods,
    evt_pos,
    has_mod,
    make_ui_font,
)


def item_top_left(it: dict) -> tuple:
    """Mirror RcLayout.ahk anchor logic (offset = icon top-left relative to cursor)."""
    x, y = it["x"], it["y"]
    if it.get("is_special_align"):
        x -= it["w"]
        y -= it["h"] // 2
    return x, y


def set_item_top_left(it: dict, tlx: int, tly: int):
    if it.get("is_special_align"):
        tlx += it["w"]
        tly += it["h"] // 2
    it["x"], it["y"] = int(round(tlx)), int(round(tly))


class LayoutCanvas(QWidget):
    selectionChanged = Signal(object)      # emits item id (str) or None
    dragStarted = Signal()                 # emitted before move / resize modifies items
    itemsEdited = Signal()                 # emitted after a finished drag / resize
    itemsEditing = Signal()                # emitted continuously while dragging

    HANDLE = 8

    def __init__(self, parent=None):
        super().__init__(parent)
        self.items = []
        self.spec = RadialClusterSpec()
        self.selected_id = None
        self.zoom = 1.6
        self.pan = QPointF(0, 0)
        self.dark = False
        self.show_grid = True
        self.show_panel_bounds = True
        self.snap = True
        self.lock_aspect = True
        self.preview_mode = "full"         # "full" | "image" | "pure_file"
        self._drag_mode = None             # "move" | "resize" | "pan"
        self._drag_start = QPointF()
        self._drag_orig = None
        self._moved = False

        self.setMouseTracking(True)
        self.setFocusPolicy(FOCUS_STRONG)
        self.setMinimumSize(600, 500)

    # --- Coordinate Transforms ------------------------------------------------
    def origin_px(self) -> QPointF:
        return QPointF(self.width() / 2 + self.pan.x(), self.height() / 2 + self.pan.y())

    def to_screen(self, x, y) -> QPointF:
        o = self.origin_px()
        return QPointF(o.x() + x * self.zoom, o.y() + y * self.zoom)

    def item_rect(self, it: dict) -> QRectF:
        tlx, tly = item_top_left(it)
        tl = self.to_screen(tlx, tly)
        return QRectF(tl.x(), tl.y(), it["w"] * self.zoom, it["h"] * self.zoom)

    def is_item_in_preview(self, it: dict) -> bool:
        if it["y"] >= self.spec.hide_y_threshold:
            return False
        if self.preview_mode == "image":
            return it["id"] in self.spec.image_mode_ids
        if self.preview_mode == "pure_file":
            return it["id"] in self.spec.pure_file_mode_ids
        return True

    def selected(self):
        for it in self.items:
            if it["id"] == self.selected_id:
                return it
        return None

    def set_items(self, items: list, spec: RadialClusterSpec = None):
        self.items = items
        if spec is not None:
            self.spec = spec
        if not self.selected():
            self.selected_id = None
        self.update()

    def select(self, item_id):
        self.selected_id = item_id
        self.update()

    def hit_test(self, p: QPointF):
        sel = self.selected()
        if sel:
            r = self.item_rect(sel)
            h = QRectF(r.right() - self.HANDLE, r.bottom() - self.HANDLE, self.HANDLE * 2, self.HANDLE * 2)
            if h.contains(p):
                return sel, "resize"
        for it in reversed(self.items):
            if self.item_rect(it).contains(p):
                return it, "move"
        return None, None

    # --- Panel Bounding Box (Mirrors RcLayout.UpdateLayout) -------------------
    def _compute_panel_box_layout(self):
        min_x = 999999
        min_y = 999999
        max_x = -999999
        max_y = -999999
        found = False

        for it in self.items:
            if not self.is_item_in_preview(it):
                continue
            tlx, tly = item_top_left(it)
            min_x = min(min_x, tlx)
            min_y = min(min_y, tly)
            max_x = max(max_x, tlx + it["w"])
            max_y = max(max_y, tly + it["h"])
            found = True

        if not found:
            return None

        pad = self.spec.bg_padding
        return QRectF(min_x - pad, min_y - pad, (max_x - min_x) + pad * 2, (max_y - min_y) + pad * 2)

    # --- Painting -------------------------------------------------------------
    def paintEvent(self, _):
        p = QPainter(self)
        p.setRenderHint(ANTIALIAS)
        p.setRenderHint(SMOOTH_PIXMAP)

        bg = QColor("#1F1F23") if self.dark else QColor("#FFFFFF")
        fg = QColor("#E4E4E7") if self.dark else QColor(PALETTE_BLACK)
        grid = QColor(255, 255, 255, 28) if self.dark else QColor(0, 0, 0, 22)
        p.fillRect(self.rect(), bg)
        o = self.origin_px()

        # 1. Grid (10px layout units) + polar rings
        if self.show_grid:
            p.setPen(QPen(grid, 1))
            step = 10 * self.zoom
            if step >= 6:
                x = o.x() % step
                while x < self.width():
                    p.drawLine(QPointF(x, 0), QPointF(x, self.height()))
                    x += step
                y = o.y() % step
                while y < self.height():
                    p.drawLine(QPointF(0, y), QPointF(self.width(), y))
                    y += step
            p.setPen(QPen(QColor(PALETTE_ORANGE_LIGHT), 1, PEN_DOT))
            p.setBrush(QBrush(NO_BRUSH))
            for r in (50, 100, 150, 200):
                p.drawEllipse(o, r * self.zoom, r * self.zoom)

        # 2. Live Rounded-Rect Panel Preview (RcLayout + RcGdipRenderer)
        if self.show_panel_bounds:
            box = self._compute_panel_box_layout()
            if box is not None:
                tl = self.to_screen(box.left(), box.top())
                screen_box = QRectF(tl.x(), tl.y(), box.width() * self.zoom, box.height() * self.zoom)
                rgb = self.spec.bg_color_rgb
                br = (rgb >> 16) & 0xFF
                bg_c = (rgb >> 8) & 0xFF
                bb = rgb & 0xFF
                real_alpha = round(255 * (100 - self.spec.bg_transparency) / 100.0)
                preview_alpha = max(24, min(72, real_alpha + 14))
                radius_px = self.spec.bg_corner_radius * self.zoom

                p.setBrush(QBrush(QColor(br, bg_c, bb, preview_alpha)))
                p.setPen(QPen(QColor(148, 163, 184, 150), 1.2, PEN_DASH))
                p.drawRoundedRect(screen_box, radius_px, radius_px)

                p.setFont(make_ui_font(7.5))
                p.setPen(QPen(QColor("#A1A1AA") if self.dark else QColor(PALETTE_BLACK_SUB), 1))
                mode_label = {"full": "完整面板", "image": "图片模式", "pure_file": "纯文件模式"}.get(self.preview_mode, self.preview_mode)
                p.drawText(
                    QPointF(screen_box.left() + 6, screen_box.top() - 5),
                    f"{mode_label} {int(round(box.width()))}×{int(round(box.height()))} "
                    f"(pad={self.spec.bg_padding}, r={self.spec.bg_corner_radius}, {self.spec.bg_transparency}%透明)",
                )

        # 3. Deadzone, origin axes, hidden line
        p.setBrush(QBrush(NO_BRUSH))
        p.setPen(QPen(QColor(PALETTE_ROSE_LIGHT), 1, PEN_DASH))
        p.drawEllipse(o, AHK_DEADZONE_R * self.zoom, AHK_DEADZONE_R * self.zoom)
        p.setPen(QPen(QColor(PALETTE_ROSE), 1))
        p.drawLine(QPointF(o.x() - 12, o.y()), QPointF(o.x() + 12, o.y()))
        p.drawLine(QPointF(o.x(), o.y() - 12), QPointF(o.x(), o.y() + 12))

        hide_y = self.spec.hide_y_threshold
        hy = self.to_screen(0, hide_y).y()
        p.setPen(QPen(QColor(PALETTE_BLACK_SUB), 1, PEN_DASH))
        p.drawLine(QPointF(0, hy), QPointF(self.width(), hy))
        p.setFont(make_ui_font(8))
        p.drawText(QPointF(6, hy - 4), f"y >= {hide_y}: 隐藏区 (不显示在圆盘中)")

        # 4. Items
        p.setFont(make_ui_font(8, True))
        for it in self.items:
            r = self.item_rect(it)
            hidden = it["y"] >= hide_y
            in_preview = self.is_item_in_preview(it)

            if hidden:
                p.setOpacity(0.32)
            elif not in_preview:
                p.setOpacity(0.20)
            else:
                p.setOpacity(1.0)

            pm = it.get("pixmap")
            if pm is not None and not pm.isNull():
                p.drawPixmap(r.toRect(), pm)
            else:
                p.setPen(QPen(fg, 1))
                p.setBrush(QBrush(QColor(PALETTE_ORANGE_LIGHT)))
                p.drawRoundedRect(r, 6, 6)
                p.drawText(r, int(ALIGN_CENTER), it.get("fallback_text") or it["id"])

            p.setOpacity(1.0)
            if it["id"] == self.selected_id:
                p.setPen(QPen(QColor(PALETTE_ROSE), 2))
                p.setBrush(QBrush(NO_BRUSH))
                p.drawRect(r.adjusted(-2, -2, 2, 2))
                p.setBrush(QBrush(QColor(PALETTE_ROSE)))
                p.drawRect(QRectF(r.right() - 4, r.bottom() - 4, 8, 8))
                p.setPen(QPen(fg, 1))
                tags = []
                if it.get("is_keep_alive"):
                    tags.append("保活")
                if it.get("is_special_align"):
                    tags.append("右对齐")
                if hidden:
                    tags.append("隐藏")
                tag_str = ("  [" + "/".join(tags) + "]") if tags else ""
                p.drawText(
                    QPointF(r.left(), r.top() - 6),
                    f"{it['title']}  ({it['x']}, {it['y']})  {it['w']}×{it['h']}{tag_str}",
                )
        p.end()

    # --- Mouse Interaction ----------------------------------------------------
    def mousePressEvent(self, e):
        self.setFocus()
        pos = evt_pos(e)
        if e.button() == MOUSE_MID:
            self._drag_mode = "pan"
            self._drag_start = pos
            self._drag_orig = QPointF(self.pan)
            self.setCursor(CURSOR_CLOSEDHAND)
            return
        if e.button() != MOUSE_LEFT:
            return
        it, mode = self.hit_test(pos)
        self.selected_id = it["id"] if it else None
        self.selectionChanged.emit(self.selected_id)
        if it:
            self.dragStarted.emit()
            self._drag_mode = mode
            self._drag_start = pos
            self._drag_orig = dict(x=it["x"], y=it["y"], w=it["w"], h=it["h"], tl=item_top_left(it))
            self._moved = False
        self.update()

    def mouseMoveEvent(self, e):
        pos = evt_pos(e)
        if self._drag_mode == "pan":
            d = pos - self._drag_start
            self.pan = QPointF(self._drag_orig.x() + d.x(), self._drag_orig.y() + d.y())
            self.update()
            return
        it = self.selected()
        if self._drag_mode and it:
            dx = (pos.x() - self._drag_start.x()) / self.zoom
            dy = (pos.y() - self._drag_start.y()) / self.zoom
            grid = 5 if (self.snap and not has_mod(evt_mods(e), MOD_SHIFT)) else 1
            if self._drag_mode == "move":
                tlx = round((self._drag_orig["tl"][0] + dx) / grid) * grid
                tly = round((self._drag_orig["tl"][1] + dy) / grid) * grid
                set_item_top_left(it, tlx, tly)
            else:
                tl = self._drag_orig["tl"]
                if self.lock_aspect:
                    nh = max(16, int(round(self._drag_orig["h"] + dy)))
                    nw = max(16, int(round(nh * it["aspect_ratio"])))
                else:
                    nw = max(16, int(round(self._drag_orig["w"] + dx)))
                    nh = max(16, int(round(self._drag_orig["h"] + dy)))
                it["w"], it["h"] = nw, nh
                set_item_top_left(it, tl[0], tl[1])
            self._moved = True
            self.itemsEditing.emit()
            self.update()
            return
        _, mode = self.hit_test(pos)
        self.setCursor(CURSOR_FDIAG if mode == "resize" else CURSOR_SIZEALL if mode == "move" else CURSOR_ARROW)

    def mouseReleaseEvent(self, _e):
        was = self._drag_mode
        self._drag_mode = None
        self.unsetCursor()
        if was in ("move", "resize") and self._moved:
            self.itemsEdited.emit()

    def wheelEvent(self, e):
        delta = e.angleDelta().y()
        if delta == 0:
            return
        factor = 1.12 if delta > 0 else 1 / 1.12
        new_zoom = max(0.5, min(5.0, self.zoom * factor))
        pos = evt_pos(e)
        o_before = self.origin_px()
        lx = (pos.x() - o_before.x()) / self.zoom
        ly = (pos.y() - o_before.y()) / self.zoom
        self.zoom = new_zoom
        after = self.to_screen(lx, ly)
        self.pan = QPointF(self.pan.x() + pos.x() - after.x(), self.pan.y() + pos.y() - after.y())
        self.update()
````

---

### 94. `Z-Modules\icon-layout\app\qt_compat.py`

* **文件名**：`qt_compat.py`
* **相对路径**：`Z-Modules\icon-layout\app\qt_compat.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\icon-layout\app\qt_compat.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：125 行

````python
# -*- coding: utf-8 -*-
"""
Adaptive Qt import layer (PySide6 / PyQt6 / PyQt5) and shared UI helpers.
"""

try:
    from PySide6 import QtCore, QtGui, QtWidgets
    from PySide6.QtCore import Qt, QTimer, Signal, QSize, QRectF, QRect, QPointF
    from PySide6.QtWidgets import (
        QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
        QPushButton, QListWidget, QListWidgetItem, QComboBox,
        QLineEdit, QAbstractItemView, QFrame, QSpinBox
    )
    from PySide6.QtGui import (
        QIcon, QFont, QColor, QPixmap, QPainter, QBrush, QPen
    )
    QT_FRAMEWORK = "PySide6"
except ImportError:
    try:
        from PyQt6 import QtCore, QtGui, QtWidgets
        from PyQt6.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRectF, QRect, QPointF
        from PyQt6.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
            QPushButton, QListWidget, QListWidgetItem, QComboBox,
            QLineEdit, QAbstractItemView, QFrame, QSpinBox
        )
        from PyQt6.QtGui import (
            QIcon, QFont, QColor, QPixmap, QPainter, QBrush, QPen
        )
        QT_FRAMEWORK = "PyQt6"
    except ImportError:
        from PyQt5 import QtCore, QtGui, QtWidgets
        from PyQt5.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRectF, QRect, QPointF
        from PyQt5.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
            QPushButton, QListWidget, QListWidgetItem, QComboBox,
            QLineEdit, QAbstractItemView, QFrame, QSpinBox
        )
        from PyQt5.QtGui import (
            QIcon, QFont, QColor, QPixmap, QPainter, QBrush, QPen
        )
        QT_FRAMEWORK = "PyQt5"

if hasattr(Qt, "WindowType"):
    KEY_ESC = Qt.Key.Key_Escape
    KEY_UP = Qt.Key.Key_Up
    KEY_DOWN = Qt.Key.Key_Down
    KEY_LEFT = Qt.Key.Key_Left
    KEY_RIGHT = Qt.Key.Key_Right
    KEY_Z = Qt.Key.Key_Z
    KEY_Y = Qt.Key.Key_Y
    KEY_S = Qt.Key.Key_S
    MOD_CTRL = Qt.KeyboardModifier.ControlModifier
    MOD_SHIFT = Qt.KeyboardModifier.ShiftModifier
    MOUSE_LEFT = Qt.MouseButton.LeftButton
    MOUSE_MID = Qt.MouseButton.MiddleButton
    SCROLL_PER_PIXEL = QAbstractItemView.ScrollMode.ScrollPerPixel
    ALIGN_CENTER = Qt.AlignmentFlag.AlignCenter
    PEN_DASH = Qt.PenStyle.DashLine
    PEN_DOT = Qt.PenStyle.DotLine
    NO_BRUSH = Qt.BrushStyle.NoBrush
    ANTIALIAS = QPainter.RenderHint.Antialiasing
    SMOOTH_PIXMAP = QPainter.RenderHint.SmoothPixmapTransform
    CURSOR_ARROW = Qt.CursorShape.ArrowCursor
    CURSOR_POINTER = Qt.CursorShape.PointingHandCursor
    CURSOR_SIZEALL = Qt.CursorShape.SizeAllCursor
    CURSOR_CLOSEDHAND = Qt.CursorShape.ClosedHandCursor
    CURSOR_FDIAG = Qt.CursorShape.SizeFDiagCursor
    ROLE_USER = Qt.ItemDataRole.UserRole
    SHAPE_HLINE = QFrame.Shape.HLine
    FOCUS_STRONG = Qt.FocusPolicy.StrongFocus
else:
    KEY_ESC = Qt.Key_Escape
    KEY_UP = Qt.Key_Up
    KEY_DOWN = Qt.Key_Down
    KEY_LEFT = Qt.Key_Left
    KEY_RIGHT = Qt.Key_Right
    KEY_Z = Qt.Key_Z
    KEY_Y = Qt.Key_Y
    KEY_S = Qt.Key_S
    MOD_CTRL = Qt.ControlModifier
    MOD_SHIFT = Qt.ShiftModifier
    MOUSE_LEFT = Qt.LeftButton
    MOUSE_MID = Qt.MiddleButton
    SCROLL_PER_PIXEL = QAbstractItemView.ScrollPerPixel
    ALIGN_CENTER = Qt.AlignCenter
    PEN_DASH = Qt.DashLine
    PEN_DOT = Qt.DotLine
    NO_BRUSH = Qt.NoBrush
    ANTIALIAS = QPainter.Antialiasing
    SMOOTH_PIXMAP = QPainter.SmoothPixmapTransform
    CURSOR_ARROW = Qt.ArrowCursor
    CURSOR_POINTER = Qt.PointingHandCursor
    CURSOR_SIZEALL = Qt.SizeAllCursor
    CURSOR_CLOSEDHAND = Qt.ClosedHandCursor
    CURSOR_FDIAG = Qt.SizeFDiagCursor
    ROLE_USER = Qt.UserRole
    SHAPE_HLINE = QFrame.HLine
    FOCUS_STRONG = Qt.StrongFocus


def make_ui_font(pt_size: float, bold: bool = False) -> QFont:
    f = QFont()
    f.setFamilies(["Consolas", "Microsoft YaHei UI"])
    f.setPointSizeF(pt_size)
    if bold:
        f.setBold(True)
    return f


def evt_pos(e) -> QPointF:
    if hasattr(e, "position"):
        return QPointF(e.position())
    return QPointF(e.pos())


def evt_mods(e):
    return e.modifiers()


def has_mod(mods, flag) -> bool:
    try:
        return bool(mods & flag)
    except TypeError:
        return bool(int(mods) & int(flag))
````

---

### 95. `Z-Modules\news\news_config.json`

* **文件名**：`news_config.json`
* **相对路径**：`Z-Modules\news\news_config.json`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\news\news_config.json`
* **文件类型**：JSON 配置文件 (`.json`)
* **代码行数**：7 行

````json
{
  "transparency": 15,
  "default_browser": "chrome",
  "last_category": "tech",
  "panel_width": 1049,
  "panel_height": 708
}
````

---

### 96. `Z-Modules\news\news_manager.py`

* **文件名**：`news_manager.py`
* **相对路径**：`Z-Modules\news\news_manager.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\news\news_manager.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：100 行

````python
# -*- coding: utf-8 -*-
"""
Independent News Collection Manager Service for Hotkey-R Project (Entrypoint)
Path: Z-Modules/news/news_manager.py
Port: 127.0.0.1:15061
Architecture: Mirrors Z-Modules/icon-layout/ (thin entrypoint + app/ package)
"""

import argparse
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from app.constants import (
    acquire_single_instance_mutex,
    forward_to_running_instance,
    install_excepthook,
)
from app.launcher import open_category_sites, send_toast_notification
from app.store import ensure_default_tech_category, load_ui_config


def parse_args():
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--background", action="store_true")
    parser.add_argument("--show", action="store_true")
    parser.add_argument("--setting", action="store_true")
    parser.add_argument("--category", type=str, default="")
    parser.add_argument("--open", type=str, default="")
    args, _ = parser.parse_known_args()
    return args


def dispatch_args_to_running(args):
    if args.open:
        forward_to_running_instance("open", args.open)
    elif args.setting:
        forward_to_running_instance("setting", args.category or "")
    elif not args.background:
        forward_to_running_instance("show", args.category or "")


def enforce_single_instance(args):
    if forward_to_running_instance("ping"):
        dispatch_args_to_running(args)
        sys.exit(0)
    if not acquire_single_instance_mutex():
        dispatch_args_to_running(args)
        sys.exit(0)


def main():
    install_excepthook(send_toast_notification)
    args = parse_args()
    ensure_default_tech_category()

    # Fast CLI path: open category immediately without importing/loading Qt when offline
    if args.open and not forward_to_running_instance("ping"):
        cfg = load_ui_config()
        ok, msg = open_category_sites(args.open, cfg["default_browser"])
        send_toast_notification(msg, 1800, "info" if ok else "error")
        sys.exit(0 if ok else 1)

    enforce_single_instance(args)

    from app.http_server import LocalHttpController, NewsBridge
    from app.main_window import NewsManagerPopup
    from app.qt_compat import QApplication, QTimer, resolve_tray_icon, run_app
    from app.tray import NewsTrayController

    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    app.setWindowIcon(resolve_tray_icon())

    bridge = NewsBridge()
    popup = NewsManagerPopup()
    bridge.show_signal.connect(popup.show_panel)
    bridge.setting_signal.connect(popup.open_with_setting)
    bridge.open_cat_signal.connect(popup.open_category_and_toast)

    http_ctrl = LocalHttpController(bridge)
    http_ctrl.start()

    # Keep strong reference on app lifecycle so the tray icon stays alive
    tray_ctrl = NewsTrayController(app, popup, http_ctrl)
    app._news_tray_ctrl = tray_ctrl  # type: ignore[attr-defined]

    if args.setting:
        QTimer.singleShot(80, lambda: popup.open_with_setting(category=args.category))
    elif not args.background:
        QTimer.singleShot(80, lambda: popup.show_panel(category=args.category, x=0, y=0))

    sys.exit(run_app(app))


if __name__ == "__main__":
    main()
````

---

### 97. `Z-Modules\news\run_news_manager.bat`

* **文件名**：`run_news_manager.bat`
* **相对路径**：`Z-Modules\news\run_news_manager.bat`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\news\run_news_manager.bat`
* **文件类型**：Windows 批处理 (`.bat`)
* **代码行数**：70 行

````batch
@echo off
chcp 65001 >nul
cd /d "%~dp0"
setlocal enabledelayedexpansion

set "py_count=0"

:: 遍历当前目录下的所有 .py 文件并记录编号
for %%f in (*.py) do (
    set /a py_count+=1
    set "py_!py_count!=%%f"
)

:: 判断文件数量
if !py_count! equ 0 goto :no_py
if !py_count! equ 1 (
    set "target_py=!py_1!"
    goto :run_py
)

:: 存在多个 Python 文件时，进入交互选择菜单
:select_py
cls
echo ========================================================
echo 检测到当前目录下存在 !py_count! 个 Python 脚本，请选择：
echo ========================================================
for /l %%i in (1, 1, !py_count!) do (
    echo   [%%i] !py_%%i!
)
echo ========================================================
echo.

set "choice="
set /p "choice=请输入要运行的脚本序号 (1-!py_count!): "

:: 校验输入有效性
if not defined choice goto :invalid_choice
for /f "delims=0123456789" %%a in ("!choice!") do goto :invalid_choice
if !choice! lss 1 goto :invalid_choice
if !choice! gtr !py_count! goto :invalid_choice

set "target_py=!py_%choice%!"
goto :run_py

:invalid_choice
echo.
echo [错误] 输入的序号无效，按任意键重新选择...
pause >nul
goto :select_py

:run_py
echo.
echo ========================================================
echo [已选定] !target_py!
echo [运行中] 正在启动 Python 脚本...
echo ========================================================
echo.

:: 运行选定的 Python 脚本
python "!target_py!"

:: 执行完毕后立即退出并关闭窗口
exit

:no_py
echo ========================================================
echo [错误] 当前目录下未找到任何 .py 文件！
echo ========================================================
timeout /t 2 >nul
exit
````

---

### 98. `Z-Modules\news\run_news_manager.vbs`

* **文件名**：`run_news_manager.vbs`
* **相对路径**：`Z-Modules\news\run_news_manager.vbs`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\news\run_news_manager.vbs`
* **文件类型**：VBScript 脚本 (`.vbs`)
* **代码行数**：69 行

````vbscript
Option Explicit
Dim ws, fso, currentDir, folder, file
Dim pyFileCount, pyFiles(), i, targetPy
Dim promptText, userInput, chosenIdx

Set ws = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")

' 1. 获取当前脚本所在绝对目录
currentDir = fso.GetParentFolderName(WScript.ScriptFullName)
ws.CurrentDirectory = currentDir

' 2. 统计当前目录下的 .py 文件数量
Set folder = fso.GetFolder(currentDir)
pyFileCount = 0

For Each file In folder.Files
    If LCase(fso.GetExtensionName(file.Name)) = "py" Then
        pyFileCount = pyFileCount + 1
    End If
Next

' 3. 校验并选择入口脚本
If pyFileCount = 0 Then
    MsgBox "No Python (.py) scripts found in the current folder!", vbCritical, "Launch Error"
    WScript.Quit
ElseIf pyFileCount = 1 Then
    ' 唯一脚本直接运行
    For Each file In folder.Files
        If LCase(fso.GetExtensionName(file.Name)) = "py" Then
            targetPy = file.Name
            Exit For
        End If
    Next
Else
    ' 多个脚本弹窗询问序号
    ReDim pyFiles(pyFileCount)
    promptText = "Multiple Python scripts found. Enter the index to launch:" & vbCrLf & vbCrLf
    
    i = 1
    For Each file In folder.Files
        If LCase(fso.GetExtensionName(file.Name)) = "py" Then
            pyFiles(i) = file.Name
            promptText = promptText & "[" & i & "] " & file.Name & vbCrLf
            i = i + 1
        End If
    Next

    Do
        userInput = InputBox(promptText, "Select Python Script", "1")
        If userInput = "" Then WScript.Quit
        
        If IsNumeric(userInput) Then
            chosenIdx = CInt(userInput)
            If chosenIdx >= 1 And chosenIdx <= pyFileCount Then
                targetPy = pyFiles(chosenIdx)
                Exit Do
            End If
        End If
        MsgBox "Invalid index! Please enter a valid number.", vbExclamation, "Prompt"
    Loop
End If

' 4. 完全静默执行：输出直接丢弃到 nul，绝不生成、绝不弹出任何 log 文件
ws.Run "cmd /c python """ & targetPy & """ > nul 2>&1", 0, False

Set folder = Nothing
Set fso = Nothing
Set ws = Nothing
````

---

### 99. `Z-Modules\news\app\__init__.py`

* **文件名**：`__init__.py`
* **相对路径**：`Z-Modules\news\app\__init__.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\news\app\__init__.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：2 行

````python
# -*- coding: utf-8 -*-
"""Modular package for Hotkey-R News Collection Manager (Z-Modules/news)."""
````

---

### 100. `Z-Modules\news\app\constants.py`

* **文件名**：`constants.py`
* **相对路径**：`Z-Modules\news\app\constants.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\news\app\constants.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：274 行

````python
# -*- coding: utf-8 -*-
"""
Constants, palette, default seed data, logging, Win32 helpers, IPC client
and single-instance mutex guard for News Collection Manager.
"""

import atexit
import ctypes
import os
import socket
import sys
import time
import traceback
import urllib.parse
from ctypes import wintypes
from pathlib import Path

# ------------------------------------------------------------------------------
# Service & Layout Constants
# ------------------------------------------------------------------------------
PORT = 15061
NOTIFICATION_PORT = 15057
DEFAULT_PANEL_WIDTH = 860
DEFAULT_PANEL_HEIGHT = 600
MIN_PANEL_WIDTH = 700
MIN_PANEL_HEIGHT = 500
DEFAULT_TRANSPARENCY = 15
DEFAULT_BROWSER = "chrome"
VALID_BROWSERS = ("chrome", "edge", "firefox")
VALID_CATEGORY_BROWSERS = ("default", "chrome", "edge", "firefox")
MAX_HTTP_BODY_BYTES = 65536
OPEN_ALL_COOLDOWN_SEC = 0.45

# ------------------------------------------------------------------------------
# Paths & Identifiers
# ------------------------------------------------------------------------------
APP_DIR = Path(__file__).resolve().parent          # Z-Modules\news\app
SCRIPT_DIR = APP_DIR.parent                        # Z-Modules\news
ZMODULES_DIR = SCRIPT_DIR.parent                   # Z-Modules
PROJECT_DIR = ZMODULES_DIR.parent                  # Hotkey-R
ENTRY_SCRIPT = SCRIPT_DIR / "news_manager.py"
CONFIG_FILE = SCRIPT_DIR / "news_config.json"
LOG_FILE = SCRIPT_DIR / "news_manager.log"
MUTEX_NAME = "Local\\Raymond_NewsManagerService_Mutex_15061"
WINDOW_TITLE = "Raymond News Manager"

RESERVED_WIN_NAMES = {
    "con", "prn", "aux", "nul",
    *(f"com{i}" for i in range(1, 10)),
    *(f"lpt{i}" for i in range(1, 10)),
}
# Protect Python package / bytecode directories inside Z-Modules\news\
RESERVED_CATEGORY_IDS = {"app", "__pycache__"}

# ------------------------------------------------------------------------------
# Unified Palette (Synced with Z-Modules/window_list_server.py)
# ------------------------------------------------------------------------------
FONT_STYLE_BASE = 'font-family: "Consolas", "Microsoft YaHei UI", monospace;'
PALETTE_BLACK = "#18181B"
PALETTE_BLACK_SUB = "#52525B"
PALETTE_ROSE = "#E11D48"
PALETTE_ROSE_LIGHT = "#FB7185"
PALETTE_ROSE_DEEP = "#BE123C"
PALETTE_ORANGE = "#C2410C"
PALETTE_ORANGE_LIGHT = "#FB923C"
PALETTE_ORANGE_DEEP = "#9A3412"

# ------------------------------------------------------------------------------
# Seed Data for Default Category (tech)
# ------------------------------------------------------------------------------
DEFAULT_TECH_SITES = {
    "id": "tech",
    "name": "Tech 新闻",
    "icon": "news-tech.png",
    "description": "科技、AI、开源与创投资讯聚合",
    "browser": "default",
    "sites": [
        {
            "name": "NewsNow | 关注",
            "url": "https://newsnow.busiyi.world/c/focus",
            "enabled": True,
            "note": "聚合热点关注",
        },
        {
            "name": "Hacker News 中文摘要",
            "url": "https://zeli.app/zh",
            "enabled": True,
            "note": "每日 AI / HN 中文摘要",
        },
        {
            "name": "Daily Papers - Hugging Face",
            "url": "https://huggingface.co/papers",
            "enabled": True,
            "note": "每日热门 AI 论文",
        },
        {
            "name": "Hacker News",
            "url": "https://news.ycombinator.com",
            "enabled": True,
            "note": "HN 英文原站",
        },
        {
            "name": "Product Hunt",
            "url": "https://www.producthunt.com",
            "enabled": True,
            "note": "新产品发布榜单",
        },
        {
            "name": "GitHub Trending (Daily)",
            "url": "https://github.com/trending?since=daily",
            "enabled": True,
            "note": "GitHub 每日趋势仓库",
        },
        {
            "name": "Artificial Analysis",
            "url": "https://artificialanalysis.ai",
            "enabled": True,
            "note": "AI 模型与 API 性能评测",
        },
        {
            "name": "crunch news - Google Search",
            "url": "https://www.google.com/search?q=crunch+news",
            "enabled": True,
            "note": "已清理截断的搜索附加参数",
        },
        {
            "name": "Crunchbase News",
            "url": "https://news.crunchbase.com/page/1/",
            "enabled": True,
            "note": "创投与初创公司资讯",
        },
    ],
}

# ------------------------------------------------------------------------------
# Utilities, Logging & Exception Hook
# ------------------------------------------------------------------------------
def safe_int(val, default: int) -> int:
    try:
        return int(val)
    except (TypeError, ValueError):
        return default


def log(msg: str):
    ts = time.strftime("%Y-%m-%d %H:%M:%S")
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(f"[{ts}] {msg}\n")
    except Exception:
        pass


def install_excepthook(notify_fn=None):
    def _hook(exc_type, exc_value, exc_tb):
        if issubclass(exc_type, KeyboardInterrupt):
            sys.__excepthook__(exc_type, exc_value, exc_tb)
            return
        detail = "".join(traceback.format_exception(exc_type, exc_value, exc_tb))
        log(f"UNCAUGHT EXCEPTION:\n{detail.rstrip()}")
        if notify_fn is not None:
            try:
                notify_fn(f"News Manager 异常: {exc_value}", 2400, "error")
            except Exception:
                pass

    sys.excepthook = _hook


# ------------------------------------------------------------------------------
# Win32 Helpers & Single-Instance Named Mutex
# ------------------------------------------------------------------------------
if os.name == "nt":
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    user32 = ctypes.WinDLL("user32", use_last_error=True)

    class MONITORINFOEXW(ctypes.Structure):
        _fields_ = [
            ("cbSize", wintypes.DWORD),
            ("rcMonitor", wintypes.RECT),
            ("rcWork", wintypes.RECT),
            ("dwFlags", wintypes.DWORD),
            ("szDevice", wintypes.WCHAR * 32),
        ]

    kernel32.CreateMutexW.argtypes = [wintypes.LPVOID, wintypes.BOOL, wintypes.LPCWSTR]
    kernel32.CreateMutexW.restype = wintypes.HANDLE
    kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
    kernel32.CloseHandle.restype = wintypes.BOOL

    user32.MonitorFromPoint.argtypes = [wintypes.POINT, wintypes.DWORD]
    user32.MonitorFromPoint.restype = wintypes.HMONITOR
    user32.GetMonitorInfoW.argtypes = [wintypes.HMONITOR, ctypes.POINTER(MONITORINFOEXW)]
    user32.GetMonitorInfoW.restype = wintypes.BOOL
    user32.GetCursorPos.argtypes = [ctypes.POINTER(wintypes.POINT)]
    user32.GetCursorPos.restype = wintypes.BOOL
    user32.SetWindowPos.argtypes = [
        wintypes.HWND, wintypes.HWND,
        ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
        wintypes.UINT,
    ]
    user32.SetWindowPos.restype = wintypes.BOOL
else:
    kernel32 = None
    user32 = None

_g_mutex = None


def acquire_single_instance_mutex() -> bool:
    global _g_mutex
    if os.name != "nt" or kernel32 is None:
        return True
    handle = kernel32.CreateMutexW(None, True, MUTEX_NAME)
    if not handle:
        return True
    if ctypes.get_last_error() == 183:  # ERROR_ALREADY_EXISTS
        kernel32.CloseHandle(handle)
        return False
    _g_mutex = handle
    return True


def cleanup_mutex():
    global _g_mutex
    if _g_mutex and kernel32 is not None:
        handle = _g_mutex
        _g_mutex = None
        try:
            kernel32.CloseHandle(handle)
        except Exception:
            pass


atexit.register(cleanup_mutex)


def forward_to_running_instance(action: str, category: str = "") -> bool:
    try:
        query = f"?category={urllib.parse.quote(category)}" if category else ""
        path = f"/{action}{query}"
        req = f"GET {path} HTTP/1.1\r\nHost: 127.0.0.1\r\nConnection: close\r\n\r\n"
        with socket.create_connection(("127.0.0.1", PORT), timeout=0.35) as s:
            s.sendall(req.encode("utf-8"))
            resp = s.recv(512)
            first_line = resp.split(b"\r\n", 1)[0]
            return first_line.startswith(b"HTTP/") and b" 200 " in first_line
    except Exception:
        return False


def get_cursor_work_area(anchor_x: int = 0, anchor_y: int = 0) -> tuple:
    if os.name == "nt" and user32 is not None:
        if anchor_x == 0 and anchor_y == 0:
            pt = wintypes.POINT()
            if user32.GetCursorPos(ctypes.byref(pt)):
                anchor_x, anchor_y = pt.x, pt.y
        pt = wintypes.POINT(anchor_x, anchor_y)
        hmon = user32.MonitorFromPoint(pt, 2)
        mi = MONITORINFOEXW()
        mi.cbSize = ctypes.sizeof(MONITORINFOEXW)
        if user32.GetMonitorInfoW(hmon, ctypes.byref(mi)):
            return (
                anchor_x,
                anchor_y,
                (mi.rcWork.left, mi.rcWork.top, mi.rcWork.right, mi.rcWork.bottom),
            )
    return anchor_x, anchor_y, (0, 0, 1920, 1080)


def bring_window_topmost_hwnd(hwnd: int):
    if os.name == "nt" and user32 is not None and hwnd:
        # HWND_TOPMOST (-1), SWP_NOSIZE (0x01) | SWP_NOMOVE (0x02) | SWP_SHOWWINDOW (0x40) = 0x0043
        user32.SetWindowPos(hwnd, -1, 0, 0, 0, 0, 0x0043)
````

---

### 101. `Z-Modules\news\app\http_server.py`

* **文件名**：`http_server.py`
* **相对路径**：`Z-Modules\news\app\http_server.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\news\app\http_server.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：151 行

````python
# -*- coding: utf-8 -*-
"""
Local HTTP control server (127.0.0.1:15061) and thread-safe Qt signal bridge.
"""

import json
import threading
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .constants import MAX_HTTP_BODY_BYTES, PORT, log, safe_int
from .qt_compat import QtCore, Signal
from .store import list_categories


class NewsBridge(QtCore.QObject):
    show_signal = Signal(str, int, int)
    setting_signal = Signal(str)
    open_cat_signal = Signal(str)


class ReusableThreadingHTTPServer(ThreadingHTTPServer):
    allow_reuse_address = True
    daemon_threads = True


def _make_request_handler(bridge: NewsBridge):
    class RequestHandler(BaseHTTPRequestHandler):
        def log_message(self, format, *args):
            pass

        def _send_bytes(self, data: bytes, content_type: str, status: int = 200):
            try:
                self.send_response(status)
                self.send_header("Content-Type", content_type)
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
            except (BrokenPipeError, ConnectionResetError, OSError):
                pass

        def _send_text(self, body: str = "OK", status: int = 200):
            self._send_bytes(body.encode("utf-8"), "text/plain; charset=utf-8", status)

        def _send_json(self, obj, status: int = 200):
            payload = json.dumps(obj, ensure_ascii=False).encode("utf-8")
            self._send_bytes(payload, "application/json; charset=utf-8", status)

        def do_GET(self):
            parsed = urllib.parse.urlparse(self.path)
            qs = urllib.parse.parse_qs(parsed.query)
            cat = (qs.get("category", [""])[0] or "").strip().lower()

            if parsed.path == "/ping":
                self._send_text("OK")
            elif parsed.path == "/categories":
                summary = [
                    {
                        "id": c["id"],
                        "name": c["name"],
                        "icon": c["icon"],
                        "browser": c["browser"],
                        "total": len(c["sites"]),
                        "enabled": sum(1 for s in c["sites"] if s.get("enabled", True)),
                        "error": bool(c.get("_load_error")),
                    }
                    for c in list_categories()
                ]
                self._send_json(summary)
            elif parsed.path == "/show":
                bridge.show_signal.emit(cat, 0, 0)
                self._send_text("OK")
            elif parsed.path in ("/setting", "/control"):
                bridge.setting_signal.emit(cat)
                self._send_text("OK")
            elif parsed.path == "/open":
                bridge.open_cat_signal.emit(cat or "tech")
                self._send_text("OK")
            else:
                self._send_text("READY")

        def do_POST(self):
            parsed = urllib.parse.urlparse(self.path)
            qs = urllib.parse.parse_qs(parsed.query)
            qs_cat = (qs.get("category", [""])[0] or "").strip().lower()

            content_len = min(MAX_HTTP_BODY_BYTES, max(0, safe_int(self.headers.get("Content-Length", 0), 0)))
            raw = self.rfile.read(content_len).decode("utf-8", errors="ignore") if content_len > 0 else "{}"
            try:
                payload = json.loads(raw)
                if not isinstance(payload, dict):
                    payload = {}
            except Exception:
                payload = {}

            cat = str(payload.get("category", "") or qs_cat).strip().lower()
            mx = safe_int(payload.get("x", 0), 0)
            my = safe_int(payload.get("y", 0), 0)

            if parsed.path == "/show":
                bridge.show_signal.emit(cat, mx, my)
                self._send_text("OK")
            elif parsed.path in ("/setting", "/control"):
                bridge.setting_signal.emit(cat)
                self._send_text("OK")
            elif parsed.path == "/open":
                bridge.open_cat_signal.emit(cat or "tech")
                self._send_text("OK")
            else:
                self._send_text("OK")

    return RequestHandler


class LocalHttpController:
    def __init__(self, bridge: NewsBridge, host: str = "127.0.0.1", port: int = PORT):
        self.bridge = bridge
        self.host = host
        self.port = port
        self._server = None
        self._thread = None

    def start(self):
        if self._thread is not None and self._thread.is_alive():
            return
        self._thread = threading.Thread(target=self._serve, daemon=True)
        self._thread.start()

    def _serve(self):
        try:
            handler_cls = _make_request_handler(self.bridge)
            server = ReusableThreadingHTTPServer((self.host, self.port), handler_cls)
            self._server = server
            server.serve_forever()
        except OSError as e:
            log(f"HTTP server failed to bind {self.host}:{self.port}: {e}")

    def stop(self, timeout: float = 1.0):
        srv = self._server
        self._server = None
        if srv is not None:
            def _shut():
                try:
                    srv.shutdown()
                    srv.server_close()
                except Exception:
                    pass

            t = threading.Thread(target=_shut, daemon=True)
            t.start()
            t.join(timeout=timeout)
````

---

### 102. `Z-Modules\news\app\launcher.py`

* **文件名**：`launcher.py`
* **相对路径**：`Z-Modules\news\app\launcher.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\news\app\launcher.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：193 行

````python
# -*- coding: utf-8 -*-
"""
Browser executable resolution (with cache), multi-tab normal-window launcher,
companion toast notifier, folder opener and background self-respawn helper.
"""

import json
import os
import subprocess
import sys
import threading
import urllib.request
from pathlib import Path

from .constants import (
    DEFAULT_BROWSER,
    ENTRY_SCRIPT,
    NOTIFICATION_PORT,
    SCRIPT_DIR,
    VALID_BROWSERS,
    log,
)
from .store import (
    load_category,
    normalize_browser,
    resolve_effective_browser,
    sanitize_url,
)

if os.name == "nt":
    import winreg
else:
    winreg = None

_browser_exe_cache = {}


def _read_app_path_reg(exe_name: str) -> str:
    if winreg is None:
        return ""
    subkey = rf"Software\Microsoft\Windows\CurrentVersion\App Paths\{exe_name}"
    for root in (winreg.HKEY_CURRENT_USER, winreg.HKEY_LOCAL_MACHINE):
        try:
            with winreg.OpenKey(root, subkey) as k:
                val, _ = winreg.QueryValueEx(k, "")
                if val:
                    cleaned = str(val).strip().strip('"')
                    if os.path.isfile(cleaned):
                        return cleaned
        except OSError:
            continue
    return ""


def _find_single_browser(cand: str) -> str:
    local_app = os.environ.get("LOCALAPPDATA", "")
    pf = os.environ.get("ProgramFiles", r"C:\Program Files")
    pf86 = os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")

    if cand == "chrome":
        reg_path = _read_app_path_reg("chrome.exe")
        if reg_path:
            return reg_path
        candidates = (
            os.path.join(local_app, "Google", "Chrome", "Application", "chrome.exe"),
            os.path.join(pf, "Google", "Chrome", "Application", "chrome.exe"),
            os.path.join(pf86, "Google", "Chrome", "Application", "chrome.exe"),
        )
    elif cand == "edge":
        reg_path = _read_app_path_reg("msedge.exe")
        if reg_path:
            return reg_path
        candidates = (
            os.path.join(pf86, "Microsoft", "Edge", "Application", "msedge.exe"),
            os.path.join(pf, "Microsoft", "Edge", "Application", "msedge.exe"),
            os.path.join(local_app, "Microsoft", "Edge", "Application", "msedge.exe"),
        )
    else:
        reg_path = _read_app_path_reg("firefox.exe")
        if reg_path:
            return reg_path
        candidates = (
            os.path.join(pf, "Mozilla Firefox", "firefox.exe"),
            os.path.join(pf86, "Mozilla Firefox", "firefox.exe"),
            os.path.join(local_app, "Mozilla Firefox", "firefox.exe"),
        )

    for path in candidates:
        if path and os.path.isfile(path):
            return path
    return ""


def resolve_browser_exe(browser_name: str = DEFAULT_BROWSER) -> str:
    b = normalize_browser(browser_name)
    cached = _browser_exe_cache.get(b)
    if cached and os.path.isfile(cached):
        return cached

    order = [b] + [x for x in VALID_BROWSERS if x != b]
    for cand in order:
        found = _find_single_browser(cand)
        if found:
            _browser_exe_cache[cand] = found
            _browser_exe_cache[b] = found
            return found
    return ""


def open_urls_in_normal_window(urls: list, browser_pref: str = DEFAULT_BROWSER) -> tuple:
    safe_urls = [u for u in (sanitize_url(x) for x in urls) if u]
    if not safe_urls:
        return False, "没有可打开的有效网址（请确认至少有一条已启用）"

    exe = resolve_browser_exe(browser_pref)
    if not exe:
        return False, "未在系统中找到可用的 Chrome / Edge / Firefox 浏览器"

    flag = "-new-window" if "firefox.exe" in os.path.basename(exe).lower() else "--new-window"
    try:
        subprocess.Popen([exe, flag, *safe_urls], close_fds=True)
        return True, ""
    except Exception as e:
        log(f"Failed to launch browser: {e}")
        return False, str(e)


def open_category_sites(cat_id: str, default_browser: str = DEFAULT_BROWSER) -> tuple:
    data = load_category(cat_id)
    if data is None:
        return False, f"未找到分类文件夹: {cat_id}"
    if data.get("_load_error"):
        return False, f"分类 [{data['name']}] 的 sites.json 解析失败"
    urls = [s["url"] for s in data["sites"] if s.get("enabled", True)]
    if not urls:
        return False, f"分类 [{data['name']}] 下没有已启用的网站"
    browser = resolve_effective_browser(data.get("browser", "default"), default_browser)
    ok, err = open_urls_in_normal_window(urls, browser)
    if ok:
        return True, f"已在普通网页窗口打开 [{data['name']}] 的 {len(urls)} 个网站"
    return False, err


def send_toast_notification(text: str, duration: int = 1600, tip_type: str = "info"):
    def _worker():
        payload = json.dumps({
            "text": text,
            "duration": duration,
            "type": tip_type,
        }, ensure_ascii=False).encode("utf-8")
        url = f"http://127.0.0.1:{NOTIFICATION_PORT}/toast"
        req = urllib.request.Request(
            url,
            data=payload,
            headers={"Content-Type": "application/json; charset=utf-8"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=0.35):
                pass
        except Exception:
            pass

    threading.Thread(target=_worker, daemon=True).start()


def open_folder_in_explorer(folder_path: Path):
    try:
        if not folder_path.exists():
            return
        if os.name == "nt":
            os.startfile(str(folder_path))
        else:
            subprocess.Popen(["xdg-open", str(folder_path)])
    except Exception:
        try:
            subprocess.Popen(["explorer.exe", str(folder_path)])
        except Exception as e:
            log(f"Failed to open folder {folder_path}: {e}")


def spawn_background_self(script_path: Path = ENTRY_SCRIPT, cwd_dir: Path = SCRIPT_DIR):
    pyw = sys.executable
    if pyw.lower().endswith("python.exe"):
        cand = Path(pyw).with_name("pythonw.exe")
        if cand.exists():
            pyw = str(cand)
    creation_flags = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)
    subprocess.Popen(
        [pyw, str(script_path.resolve()), "--background"],
        cwd=str(cwd_dir),
        creationflags=creation_flags,
    )
````

---

### 103. `Z-Modules\news\app\main_window.py`

* **文件名**：`main_window.py`
* **相对路径**：`Z-Modules\news\app\main_window.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\news\app\main_window.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：1613 行

````python
# -*- coding: utf-8 -*-
"""
Main frameless translucent manager popup with inline site/category editors,
delete confirmation bar, JSON error guard, free drag/edge-resize and shortcuts.
Zero modal QDialog / QMessageBox windows.
"""

import re
import time

from .constants import (
    MIN_PANEL_HEIGHT,
    MIN_PANEL_WIDTH,
    OPEN_ALL_COOLDOWN_SEC,
    SCRIPT_DIR,
    WINDOW_TITLE,
    get_cursor_work_area,
)
from .launcher import (
    open_category_sites,
    open_folder_in_explorer,
    open_urls_in_normal_window,
    send_toast_notification,
)
from .qt_compat import (
    CONTEXT_CUSTOM,
    CURSOR_BDIAG,
    CURSOR_FDIAG,
    CURSOR_HOR,
    CURSOR_POINTER,
    CURSOR_SIZEALL,
    CURSOR_VER,
    EV_MOVE,
    EV_PRESS,
    EV_RELEASE,
    FLAG_POPUP,
    KEY_DELETE,
    KEY_ENTER,
    KEY_ESC,
    KEY_RETURN,
    KEY_S,
    MOD_CTRL,
    MOUSE_LEFT,
    ORIENT_HORIZONTAL,
    QAbstractButton,
    QAbstractSlider,
    QAbstractSpinBox,
    QApplication,
    QCheckBox,
    QColor,
    QComboBox,
    QFrame,
    QGraphicsDropShadowEffect,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QMenu,
    QPushButton,
    QRect,
    QSize,
    QSlider,
    QTimer,
    QVBoxLayout,
    QWidget,
    ROLE_USER,
    SCROLL_OFF,
    SCROLL_PER_PIXEL,
    WA_TRANSLUCENT,
    bring_window_topmost,
    event_global_pos,
    exec_menu,
    has_mod,
    make_ui_font,
)
from .store import (
    clamp_transparency,
    default_site_name_from_url,
    delete_category_folder,
    discover_icon_names,
    list_categories,
    load_category,
    load_ui_config,
    normalize_browser,
    normalize_category_browser,
    resolve_effective_browser,
    sanitize_url,
    save_category,
    save_ui_config,
    validate_category_id,
)
from .theme import (
    build_menu_css,
    build_popup_stylesheets,
    build_setting_btn_css,
    build_theme_tokens,
    format_opacity_label,
)
from .widgets import CategoryRowWidget, ElidedLabel, SiteRowWidget


class NewsManagerPopup(QWidget):
    RESIZE_MARGIN = 12
    OUTER_MARGIN = 10

    def __init__(self):
        super().__init__()
        self.setWindowTitle(WINDOW_TITLE)
        self.setWindowFlags(FLAG_POPUP)
        self.setAttribute(WA_TRANSLUCENT)
        self.setMouseTracking(True)

        self.cfg = load_ui_config()
        self.transparency = self.cfg["transparency"]
        self.default_browser = self.cfg["default_browser"]
        self.categories = []
        self.current_cat_id = self.cfg.get("last_category", "tech")

        self.is_setting_open = False
        self.is_context_menu_open = False
        self._editing_site_idx = None       # None = adding new site, int = editing real_idx
        self._editing_cat_mode = "new"      # "new" | "edit"
        self._pending_delete_cat_id = ""
        self._last_open_all_ts = 0.0
        self._flash_msg = ""

        self._is_dragging = False
        self._drag_offset = None
        self._resize_edges = ""
        self._resize_start_global = None
        self._resize_start_geom = None

        self.save_cfg_timer = QTimer(self)
        self.save_cfg_timer.setSingleShot(True)
        self.save_cfg_timer.timeout.connect(self.flush_ui_config)

        self.flash_timer = QTimer(self)
        self.flash_timer.setSingleShot(True)
        self.flash_timer.timeout.connect(self._clear_flash_status)

        self.init_ui()
        self.reload_categories(select_cat_id=self.current_cat_id, close_editors=True)
        self.apply_transparency_theme(self.transparency, save=False)
        QApplication.instance().installEventFilter(self)

    # ------------------------------------------------------------------
    # UI Construction
    # ------------------------------------------------------------------
    def init_ui(self):
        outer = QVBoxLayout(self)
        outer.setContentsMargins(self.OUTER_MARGIN, self.OUTER_MARGIN, self.OUTER_MARGIN, self.OUTER_MARGIN)

        self.card = QWidget(self)
        self.card.setObjectName("mainCard")
        self.card.setMouseTracking(True)

        self.shadow_effect = QGraphicsDropShadowEffect(self)
        self.shadow_effect.setBlurRadius(26)
        self.shadow_effect.setOffset(0, 6)
        self.shadow_effect.setColor(QColor(24, 24, 27, 48))
        self.card.setGraphicsEffect(self.shadow_effect)

        card_layout = QVBoxLayout(self.card)
        card_layout.setContentsMargins(12, 10, 12, 10)
        card_layout.setSpacing(8)

        card_layout.addWidget(self._build_header_bar())
        card_layout.addWidget(self._build_setting_panel())
        card_layout.addLayout(self._build_body(), 1)
        card_layout.addLayout(self._build_footer())

        outer.addWidget(self.card)
        self.setMinimumSize(MIN_PANEL_WIDTH, MIN_PANEL_HEIGHT)
        self.resize(self.cfg["panel_width"], self.cfg["panel_height"])

    def _build_header_bar(self) -> QWidget:
        self.header_bar = QWidget(self.card)
        self.header_bar.setMouseTracking(True)
        self.header_bar.setCursor(CURSOR_SIZEALL)
        header = QHBoxLayout(self.header_bar)
        header.setContentsMargins(2, 0, 2, 0)
        header.setSpacing(7)

        self.count_lbl = QLabel("tech · 0 站", self.header_bar)
        self.count_lbl.setFont(make_ui_font(8.5, bold=True))

        self.header_title_lbl = QLabel("News Manager", self.header_bar)
        self.header_title_lbl.setFont(make_ui_font(9.0, bold=True))

        self.setting_btn = QPushButton("setting", self.header_bar)
        self.setting_btn.setCursor(CURSOR_POINTER)
        self.setting_btn.setToolTip("Setting (透明度与默认浏览器)")
        self.setting_btn.setFont(make_ui_font(8, bold=True))
        self.setting_btn.clicked.connect(self.toggle_setting_panel)

        self.hide_btn = QPushButton("×", self.header_bar)
        self.hide_btn.setFixedSize(26, 24)
        self.hide_btn.setCursor(CURSOR_POINTER)
        self.hide_btn.setToolTip("隐藏到系统托盘 (Esc)")
        self.hide_btn.setFont(make_ui_font(12, bold=True))
        self.hide_btn.clicked.connect(self.hide)

        header.addWidget(self.count_lbl)
        header.addWidget(self.header_title_lbl)
        header.addStretch(1)
        header.addWidget(self.setting_btn)
        header.addWidget(self.hide_btn)
        return self.header_bar

    def _build_setting_panel(self) -> QFrame:
        self.setting_panel = QFrame(self.card)
        self.setting_panel.setObjectName("settingPanel")
        self.setting_panel.setVisible(False)
        cp_layout = QVBoxLayout(self.setting_panel)
        cp_layout.setContentsMargins(10, 8, 10, 8)
        cp_layout.setSpacing(6)

        cp_top = QHBoxLayout()
        cp_top.setContentsMargins(0, 0, 0, 0)
        cp_top.setSpacing(6)

        self.cp_title_lbl = QLabel("Setting · 透明度", self.setting_panel)
        self.cp_title_lbl.setFont(make_ui_font(8.5, bold=True))
        self.opacity_val_lbl = QLabel("", self.setting_panel)
        self.opacity_val_lbl.setFont(make_ui_font(8, bold=True))

        cp_top.addWidget(self.cp_title_lbl)
        cp_top.addStretch(1)
        cp_top.addWidget(self.opacity_val_lbl)
        cp_layout.addLayout(cp_top)

        self.opacity_slider = QSlider(ORIENT_HORIZONTAL, self.setting_panel)
        self.opacity_slider.setRange(0, 95)
        self.opacity_slider.setSingleStep(1)
        self.opacity_slider.setPageStep(5)
        self.opacity_slider.setValue(self.transparency)
        self.opacity_slider.setCursor(CURSOR_POINTER)
        self.opacity_slider.valueChanged.connect(self.on_opacity_slider_changed)
        cp_layout.addWidget(self.opacity_slider)

        preset_row = QHBoxLayout()
        preset_row.setContentsMargins(0, 0, 0, 0)
        preset_row.setSpacing(5)
        self.preset_buttons = []
        for label_txt, preset_val in (
            ("0% 白底", 0),
            ("15%", 15),
            ("40%", 40),
            ("70%", 70),
            ("95% (最低5%)", 95),
        ):
            btn = QPushButton(label_txt, self.setting_panel)
            btn.setCursor(CURSOR_POINTER)
            btn.setFont(make_ui_font(7.5, bold=True))
            btn.clicked.connect(lambda _=False, v=preset_val: self.set_transparency_from_preset(v))
            preset_row.addWidget(btn)
            self.preset_buttons.append((btn, preset_val))

        preset_row.addStretch(1)

        self.def_browser_lbl = QLabel("默认浏览器:", self.setting_panel)
        self.def_browser_lbl.setFont(make_ui_font(8, bold=False))
        self.def_browser_combo = QComboBox(self.setting_panel)
        self.def_browser_combo.setFont(make_ui_font(8, bold=False))
        self.def_browser_combo.setCursor(CURSOR_POINTER)
        self.def_browser_combo.addItem("Chrome", "chrome")
        self.def_browser_combo.addItem("Edge", "edge")
        self.def_browser_combo.addItem("Firefox", "firefox")
        b_idx = self.def_browser_combo.findData(self.default_browser)
        self.def_browser_combo.setCurrentIndex(b_idx if b_idx >= 0 else 0)
        self.def_browser_combo.currentIndexChanged.connect(self.on_default_browser_changed)

        preset_row.addWidget(self.def_browser_lbl)
        preset_row.addWidget(self.def_browser_combo)
        cp_layout.addLayout(preset_row)
        return self.setting_panel

    def _build_body(self) -> QHBoxLayout:
        body = QHBoxLayout()
        body.setContentsMargins(0, 0, 0, 0)
        body.setSpacing(10)

        # Left: category folders
        left_col = QWidget(self.card)
        left_col.setFixedWidth(205)
        left_layout = QVBoxLayout(left_col)
        left_layout.setContentsMargins(0, 0, 0, 0)
        left_layout.setSpacing(6)

        cat_hdr = QHBoxLayout()
        cat_hdr.setContentsMargins(2, 0, 0, 0)
        cat_hdr.setSpacing(4)
        self.cat_hdr_lbl = QLabel("分类文件夹", left_col)
        self.cat_hdr_lbl.setFont(make_ui_font(8.0, bold=True))

        self.add_cat_btn = QPushButton("+", left_col)
        self.add_cat_btn.setFixedSize(24, 22)
        self.add_cat_btn.setCursor(CURSOR_POINTER)
        self.add_cat_btn.setToolTip("新建新闻分类文件夹")
        self.add_cat_btn.setFont(make_ui_font(10, bold=True))
        self.add_cat_btn.clicked.connect(self.open_add_category_panel)

        cat_hdr.addWidget(self.cat_hdr_lbl)
        cat_hdr.addStretch(1)
        cat_hdr.addWidget(self.add_cat_btn)
        left_layout.addLayout(cat_hdr)

        self.cat_list = QListWidget(left_col)
        self.cat_list.setVerticalScrollMode(SCROLL_PER_PIXEL)
        self.cat_list.setHorizontalScrollBarPolicy(SCROLL_OFF)
        self.cat_list.setSpacing(2)
        self.cat_list.setContextMenuPolicy(CONTEXT_CUSTOM)
        self.cat_list.currentItemChanged.connect(self.on_category_selected)
        self.cat_list.customContextMenuRequested.connect(self.on_category_context_menu)
        left_layout.addWidget(self.cat_list, 1)
        body.addWidget(left_col)

        # Right: info bar, inline panels, filter & site list
        right_col = QWidget(self.card)
        right_layout = QVBoxLayout(right_col)
        right_layout.setContentsMargins(0, 0, 0, 0)
        right_layout.setSpacing(6)

        info_row = QHBoxLayout()
        info_row.setContentsMargins(2, 0, 0, 0)
        info_row.setSpacing(6)

        self.cat_info_lbl = ElidedLabel("", right_col)
        self.cat_info_lbl.setFont(make_ui_font(8.0, bold=False))

        self.edit_cat_btn = QPushButton("编辑分类", right_col)
        self.edit_cat_btn.setCursor(CURSOR_POINTER)
        self.edit_cat_btn.setFont(make_ui_font(7.8, bold=True))
        self.edit_cat_btn.clicked.connect(self.open_edit_category_panel)

        self.open_dir_btn = QPushButton("打开目录", right_col)
        self.open_dir_btn.setCursor(CURSOR_POINTER)
        self.open_dir_btn.setFont(make_ui_font(7.8, bold=True))
        self.open_dir_btn.clicked.connect(self.open_current_category_dir)

        info_row.addWidget(self.cat_info_lbl, 1)
        info_row.addWidget(self.edit_cat_btn)
        info_row.addWidget(self.open_dir_btn)
        right_layout.addLayout(info_row)

        right_layout.addWidget(self._build_error_bar(right_col))
        right_layout.addWidget(self._build_confirm_bar(right_col))
        right_layout.addWidget(self._build_site_editor(right_col))
        right_layout.addWidget(self._build_cat_editor(right_col))

        self.search_input = QLineEdit(right_col)
        self.search_input.setFont(make_ui_font(9, bold=False))
        self.search_input.setPlaceholderText("filter")
        self.search_input.setClearButtonEnabled(True)
        self.search_input.textChanged.connect(lambda _t: self.render_sites(preserve_scroll=False))
        right_layout.addWidget(self.search_input)

        self.site_list = QListWidget(right_col)
        self.site_list.setVerticalScrollMode(SCROLL_PER_PIXEL)
        self.site_list.setHorizontalScrollBarPolicy(SCROLL_OFF)
        self.site_list.setSpacing(2)
        self.site_list.setContextMenuPolicy(CONTEXT_CUSTOM)
        self.site_list.currentRowChanged.connect(self.on_site_row_selected)
        self.site_list.itemDoubleClicked.connect(self.on_site_double_clicked)
        self.site_list.customContextMenuRequested.connect(self.on_site_context_menu)
        right_layout.addWidget(self.site_list, 1)

        body.addWidget(right_col, 1)
        return body

    def _build_error_bar(self, parent: QWidget) -> QFrame:
        self.load_error_bar = QFrame(parent)
        self.load_error_bar.setObjectName("errorBar")
        self.load_error_bar.setVisible(False)
        err_layout = QHBoxLayout(self.load_error_bar)
        err_layout.setContentsMargins(10, 6, 8, 6)
        err_layout.setSpacing(8)
        self.load_error_lbl = ElidedLabel("", self.load_error_bar)
        self.load_error_lbl.setFont(make_ui_font(8.0, bold=True))
        self.load_error_dir_btn = QPushButton("打开目录修复", self.load_error_bar)
        self.load_error_dir_btn.setCursor(CURSOR_POINTER)
        self.load_error_dir_btn.setFont(make_ui_font(7.8, bold=True))
        self.load_error_dir_btn.clicked.connect(self.open_current_category_dir)
        err_layout.addWidget(self.load_error_lbl, 1)
        err_layout.addWidget(self.load_error_dir_btn)
        return self.load_error_bar

    def _build_confirm_bar(self, parent: QWidget) -> QFrame:
        self.confirm_bar = QFrame(parent)
        self.confirm_bar.setObjectName("confirmBar")
        self.confirm_bar.setVisible(False)
        cf_layout = QHBoxLayout(self.confirm_bar)
        cf_layout.setContentsMargins(10, 7, 8, 7)
        cf_layout.setSpacing(8)
        self.confirm_lbl = ElidedLabel("", self.confirm_bar)
        self.confirm_lbl.setFont(make_ui_font(8.2, bold=True))
        self.confirm_cancel_btn = QPushButton("取消", self.confirm_bar)
        self.confirm_cancel_btn.setCursor(CURSOR_POINTER)
        self.confirm_cancel_btn.setFont(make_ui_font(7.8, bold=True))
        self.confirm_cancel_btn.clicked.connect(self._close_confirm_bar)
        self.confirm_ok_btn = QPushButton("确认删除", self.confirm_bar)
        self.confirm_ok_btn.setCursor(CURSOR_POINTER)
        self.confirm_ok_btn.setFont(make_ui_font(7.8, bold=True))
        self.confirm_ok_btn.clicked.connect(self._execute_pending_delete_category)
        cf_layout.addWidget(self.confirm_lbl, 1)
        cf_layout.addWidget(self.confirm_cancel_btn)
        cf_layout.addWidget(self.confirm_ok_btn)
        return self.confirm_bar

    def _build_site_editor(self, parent: QWidget) -> QFrame:
        self.site_editor_panel = QFrame(parent)
        self.site_editor_panel.setObjectName("editorPanel")
        self.site_editor_panel.setVisible(False)
        se_layout = QVBoxLayout(self.site_editor_panel)
        se_layout.setContentsMargins(12, 9, 12, 9)
        se_layout.setSpacing(6)

        se_hdr = QHBoxLayout()
        se_hdr.setContentsMargins(0, 0, 0, 0)
        self.se_title_lbl = QLabel("新增网站", self.site_editor_panel)
        self.se_title_lbl.setFont(make_ui_font(8.8, bold=True))
        self.se_close_btn = QPushButton("×", self.site_editor_panel)
        self.se_close_btn.setFixedSize(22, 20)
        self.se_close_btn.setCursor(CURSOR_POINTER)
        self.se_close_btn.setFont(make_ui_font(11, bold=True))
        self.se_close_btn.setToolTip("关闭编辑栏 (Esc)")
        self.se_close_btn.clicked.connect(self._close_site_editor)
        se_hdr.addWidget(self.se_title_lbl)
        se_hdr.addStretch(1)
        se_hdr.addWidget(self.se_close_btn)
        se_layout.addLayout(se_hdr)

        se_grid = QGridLayout()
        se_grid.setContentsMargins(0, 0, 0, 0)
        se_grid.setHorizontalSpacing(8)
        se_grid.setVerticalSpacing(5)

        url_lbl = QLabel("网址 URL:", self.site_editor_panel)
        url_lbl.setFont(make_ui_font(8.0, bold=False))
        url_row = QHBoxLayout()
        url_row.setContentsMargins(0, 0, 0, 0)
        url_row.setSpacing(5)
        self.se_url_edit = QLineEdit(self.site_editor_panel)
        self.se_url_edit.setFont(make_ui_font(8.5, bold=False))
        self.se_url_edit.setPlaceholderText("https://news.ycombinator.com")
        self.se_url_edit.returnPressed.connect(self._submit_site_editor)
        self.se_url_edit.textChanged.connect(lambda _t: self.se_err_lbl.setVisible(False))
        self.se_paste_btn = QPushButton("粘贴", self.site_editor_panel)
        self.se_paste_btn.setCursor(CURSOR_POINTER)
        self.se_paste_btn.setFont(make_ui_font(7.8, bold=True))
        self.se_paste_btn.setToolTip("从剪贴板填入网址")
        self.se_paste_btn.clicked.connect(self._paste_url_from_clipboard)
        url_row.addWidget(self.se_url_edit, 1)
        url_row.addWidget(self.se_paste_btn)

        name_lbl = QLabel("网站名称:", self.site_editor_panel)
        name_lbl.setFont(make_ui_font(8.0, bold=False))
        self.se_name_edit = QLineEdit(self.site_editor_panel)
        self.se_name_edit.setFont(make_ui_font(8.5, bold=False))
        self.se_name_edit.setPlaceholderText("留空则自动使用域名")
        self.se_name_edit.returnPressed.connect(self._submit_site_editor)

        note_lbl = QLabel("备注说明:", self.site_editor_panel)
        note_lbl.setFont(make_ui_font(8.0, bold=False))
        self.se_note_edit = QLineEdit(self.site_editor_panel)
        self.se_note_edit.setFont(make_ui_font(8.5, bold=False))
        self.se_note_edit.setPlaceholderText("可选备注说明")
        self.se_note_edit.returnPressed.connect(self._submit_site_editor)

        se_grid.addWidget(url_lbl, 0, 0)
        se_grid.addLayout(url_row, 0, 1)
        se_grid.addWidget(name_lbl, 1, 0)
        se_grid.addWidget(self.se_name_edit, 1, 1)
        se_grid.addWidget(note_lbl, 2, 0)
        se_grid.addWidget(self.se_note_edit, 2, 1)
        se_grid.setColumnStretch(1, 1)
        se_layout.addLayout(se_grid)

        self.se_err_lbl = QLabel("", self.site_editor_panel)
        self.se_err_lbl.setFont(make_ui_font(7.8, bold=True))
        self.se_err_lbl.setWordWrap(True)
        self.se_err_lbl.setVisible(False)
        se_layout.addWidget(self.se_err_lbl)

        se_foot = QHBoxLayout()
        se_foot.setContentsMargins(0, 2, 0, 0)
        se_foot.setSpacing(6)
        self.se_enabled_chk = QCheckBox("启用（点击悬浮图标时一同打开）", self.site_editor_panel)
        self.se_enabled_chk.setFont(make_ui_font(8.0, bold=False))
        self.se_enabled_chk.setCursor(CURSOR_POINTER)
        self.se_enabled_chk.setChecked(True)

        self.se_cancel_btn = QPushButton("取消", self.site_editor_panel)
        self.se_cancel_btn.setCursor(CURSOR_POINTER)
        self.se_cancel_btn.setFont(make_ui_font(8.0, bold=True))
        self.se_cancel_btn.clicked.connect(self._close_site_editor)

        self.se_save_btn = QPushButton("保存", self.site_editor_panel)
        self.se_save_btn.setCursor(CURSOR_POINTER)
        self.se_save_btn.setFont(make_ui_font(8.0, bold=True))
        self.se_save_btn.clicked.connect(self._submit_site_editor)

        se_foot.addWidget(self.se_enabled_chk)
        se_foot.addStretch(1)
        se_foot.addWidget(self.se_cancel_btn)
        se_foot.addWidget(self.se_save_btn)
        se_layout.addLayout(se_foot)
        return self.site_editor_panel

    def _build_cat_editor(self, parent: QWidget) -> QFrame:
        self.cat_editor_panel = QFrame(parent)
        self.cat_editor_panel.setObjectName("editorPanel")
        self.cat_editor_panel.setVisible(False)
        ce_layout = QVBoxLayout(self.cat_editor_panel)
        ce_layout.setContentsMargins(12, 9, 12, 9)
        ce_layout.setSpacing(6)

        ce_hdr = QHBoxLayout()
        ce_hdr.setContentsMargins(0, 0, 0, 0)
        self.ce_title_lbl = QLabel("新建分类文件夹", self.cat_editor_panel)
        self.ce_title_lbl.setFont(make_ui_font(8.8, bold=True))
        self.ce_close_btn = QPushButton("×", self.cat_editor_panel)
        self.ce_close_btn.setFixedSize(22, 20)
        self.ce_close_btn.setCursor(CURSOR_POINTER)
        self.ce_close_btn.setFont(make_ui_font(11, bold=True))
        self.ce_close_btn.setToolTip("关闭分类编辑栏 (Esc)")
        self.ce_close_btn.clicked.connect(self._close_cat_editor)
        ce_hdr.addWidget(self.ce_title_lbl)
        ce_hdr.addStretch(1)
        ce_hdr.addWidget(self.ce_close_btn)
        ce_layout.addLayout(ce_hdr)

        ce_grid = QGridLayout()
        ce_grid.setContentsMargins(0, 0, 0, 0)
        ce_grid.setHorizontalSpacing(8)
        ce_grid.setVerticalSpacing(5)

        id_lbl = QLabel("文件夹名:", self.cat_editor_panel)
        id_lbl.setFont(make_ui_font(8.0, bold=False))
        self.ce_id_edit = QLineEdit(self.cat_editor_panel)
        self.ce_id_edit.setFont(make_ui_font(8.5, bold=False))
        self.ce_id_edit.setPlaceholderText("finance / ai / world（英文小写）")
        self.ce_id_edit.textChanged.connect(lambda _t: self.ce_err_lbl.setVisible(False))
        self.ce_id_edit.returnPressed.connect(self._submit_cat_editor)

        name_lbl = QLabel("显示名称:", self.cat_editor_panel)
        name_lbl.setFont(make_ui_font(8.0, bold=False))
        self.ce_name_edit = QLineEdit(self.cat_editor_panel)
        self.ce_name_edit.setFont(make_ui_font(8.5, bold=False))
        self.ce_name_edit.setPlaceholderText("例如: 财经新闻")
        self.ce_name_edit.returnPressed.connect(self._submit_cat_editor)

        icon_lbl = QLabel("关联图标:", self.cat_editor_panel)
        icon_lbl.setFont(make_ui_font(8.0, bold=False))
        self.ce_icon_combo = QComboBox(self.cat_editor_panel)
        self.ce_icon_combo.setEditable(True)
        self.ce_icon_combo.setFont(make_ui_font(8.3, bold=False))
        self.ce_icon_combo.setCursor(CURSOR_POINTER)

        br_lbl = QLabel("打开浏览器:", self.cat_editor_panel)
        br_lbl.setFont(make_ui_font(8.0, bold=False))
        self.ce_browser_combo = QComboBox(self.cat_editor_panel)
        self.ce_browser_combo.setFont(make_ui_font(8.3, bold=False))
        self.ce_browser_combo.setCursor(CURSOR_POINTER)
        self.ce_browser_combo.addItem("跟随默认", "default")
        self.ce_browser_combo.addItem("Chrome", "chrome")
        self.ce_browser_combo.addItem("Edge", "edge")
        self.ce_browser_combo.addItem("Firefox", "firefox")

        desc_lbl = QLabel("分类描述:", self.cat_editor_panel)
        desc_lbl.setFont(make_ui_font(8.0, bold=False))
        self.ce_desc_edit = QLineEdit(self.cat_editor_panel)
        self.ce_desc_edit.setFont(make_ui_font(8.5, bold=False))
        self.ce_desc_edit.setPlaceholderText("可选分类描述")
        self.ce_desc_edit.returnPressed.connect(self._submit_cat_editor)

        ce_grid.addWidget(id_lbl, 0, 0)
        ce_grid.addWidget(self.ce_id_edit, 0, 1)
        ce_grid.addWidget(name_lbl, 0, 2)
        ce_grid.addWidget(self.ce_name_edit, 0, 3)
        ce_grid.addWidget(icon_lbl, 1, 0)
        ce_grid.addWidget(self.ce_icon_combo, 1, 1)
        ce_grid.addWidget(br_lbl, 1, 2)
        ce_grid.addWidget(self.ce_browser_combo, 1, 3)
        ce_grid.addWidget(desc_lbl, 2, 0)
        ce_grid.addWidget(self.ce_desc_edit, 2, 1, 1, 3)
        ce_grid.setColumnStretch(1, 1)
        ce_grid.setColumnStretch(3, 1)
        ce_layout.addLayout(ce_grid)

        self.ce_err_lbl = QLabel("", self.cat_editor_panel)
        self.ce_err_lbl.setFont(make_ui_font(7.8, bold=True))
        self.ce_err_lbl.setWordWrap(True)
        self.ce_err_lbl.setVisible(False)
        ce_layout.addWidget(self.ce_err_lbl)

        ce_foot = QHBoxLayout()
        ce_foot.setContentsMargins(0, 2, 0, 0)
        ce_foot.setSpacing(6)
        ce_foot.addStretch(1)
        self.ce_cancel_btn = QPushButton("取消", self.cat_editor_panel)
        self.ce_cancel_btn.setCursor(CURSOR_POINTER)
        self.ce_cancel_btn.setFont(make_ui_font(8.0, bold=True))
        self.ce_cancel_btn.clicked.connect(self._close_cat_editor)
        self.ce_save_btn = QPushButton("创建", self.cat_editor_panel)
        self.ce_save_btn.setCursor(CURSOR_POINTER)
        self.ce_save_btn.setFont(make_ui_font(8.0, bold=True))
        self.ce_save_btn.clicked.connect(self._submit_cat_editor)
        ce_foot.addWidget(self.ce_cancel_btn)
        ce_foot.addWidget(self.ce_save_btn)
        ce_layout.addLayout(ce_foot)
        return self.cat_editor_panel

    def _build_footer(self) -> QHBoxLayout:
        footer = QHBoxLayout()
        footer.setSpacing(6)

        self.add_site_btn = QPushButton("＋ 新增网站", self.card)
        self.add_site_btn.setCursor(CURSOR_POINTER)
        self.add_site_btn.setFont(make_ui_font(8, bold=True))
        self.add_site_btn.clicked.connect(self.open_add_site_panel)

        self.refresh_btn = QPushButton("Refresh", self.card)
        self.refresh_btn.setCursor(CURSOR_POINTER)
        self.refresh_btn.setFont(make_ui_font(8, bold=True))
        self.refresh_btn.clicked.connect(
            lambda _=False: self.reload_categories(select_cat_id=self.current_cat_id, close_editors=True)
        )

        self.open_all_btn = QPushButton("打开全部网站", self.card)
        self.open_all_btn.setCursor(CURSOR_POINTER)
        self.open_all_btn.setFont(make_ui_font(8, bold=True))
        self.open_all_btn.clicked.connect(self.open_current_category_all)

        footer.addWidget(self.add_site_btn)
        footer.addWidget(self.refresh_btn)
        footer.addStretch(1)
        footer.addWidget(self.open_all_btn)
        return footer

    # ------------------------------------------------------------------
    # State & Config Helpers
    # ------------------------------------------------------------------
    def _get_current_category(self):
        for c in self.categories:
            if c["id"] == self.current_cat_id:
                return c
        return None

    def _flash_status(self, msg: str, duration_ms: int = 2400):
        self._flash_msg = msg
        self._refresh_cat_info_text()
        self.flash_timer.start(duration_ms)

    def _clear_flash_status(self):
        self._flash_msg = ""
        self._refresh_cat_info_text()

    def _notify(self, msg: str, tip_type: str = "info", duration_ms: int = 1600):
        send_toast_notification(msg, duration_ms, tip_type)
        self._flash_status(msg, max(duration_ms, 2000))

    def _close_site_editor(self):
        self.site_editor_panel.setVisible(False)
        self.se_err_lbl.setVisible(False)
        self._editing_site_idx = None

    def _close_cat_editor(self):
        self.cat_editor_panel.setVisible(False)
        self.ce_err_lbl.setVisible(False)

    def _close_confirm_bar(self):
        self.confirm_bar.setVisible(False)
        self._pending_delete_cat_id = ""

    def _close_all_aux_panels(self, include_setting: bool = False):
        self._close_site_editor()
        self._close_cat_editor()
        self._close_confirm_bar()
        if include_setting:
            self.is_setting_open = False
            self.setting_panel.setVisible(False)
            self._update_setting_btn_style()

    def flush_ui_config(self):
        self.cfg["transparency"] = self.transparency
        self.cfg["default_browser"] = self.default_browser
        self.cfg["last_category"] = self.current_cat_id
        self.cfg["panel_width"] = max(MIN_PANEL_WIDTH, self.width())
        self.cfg["panel_height"] = max(MIN_PANEL_HEIGHT, self.height())
        save_ui_config(self.cfg)

    def _schedule_save_ui_config(self):
        self.save_cfg_timer.start(220)

    def _clamp_to_screen(self, anchor_x: int, anchor_y: int):
        ax, ay, (wL, wT, wR, wB) = get_cursor_work_area(anchor_x, anchor_y)
        panel_w = min(self.width(), max(MIN_PANEL_WIDTH, wR - wL - 24))
        panel_h = min(self.height(), max(MIN_PANEL_HEIGHT, wB - wT - 24))
        if panel_w != self.width() or panel_h != self.height():
            self.resize(panel_w, panel_h)
        pos_x = max(wL + 12, min(ax - panel_w // 2, wR - panel_w - 12))
        pos_y = max(wT + 12, min(ay - panel_h // 3, wB - panel_h - 12))
        self.move(pos_x, pos_y)

    # ------------------------------------------------------------------
    # Public Slots (Connected to LocalHttpController Bridge & Tray)
    # ------------------------------------------------------------------
    def show_panel(self, category: str = "", x: int = 0, y: int = 0):
        req_cat = category.strip().lower() if category else ""
        switching_cat = bool(req_cat and req_cat != self.current_cat_id)
        keep_editor = (
            not switching_cat
            and (self.site_editor_panel.isVisible() or self.cat_editor_panel.isVisible())
        )
        if not keep_editor:
            self.reload_categories(select_cat_id=(req_cat or self.current_cat_id), close_editors=switching_cat)
        self._clamp_to_screen(x, y)
        self.show()
        self.raise_()
        self.activateWindow()
        bring_window_topmost(self)

    def open_with_setting(self, category: str = ""):
        if not self.isVisible():
            self.show_panel(category=category, x=0, y=0)
        elif category:
            self.reload_categories(select_cat_id=category, close_editors=True)
        self._close_all_aux_panels(include_setting=False)
        self.is_setting_open = True
        self.setting_panel.setVisible(True)
        self._update_setting_btn_style()

    def open_category_and_toast(self, cat_id: str):
        now = time.monotonic()
        if now - self._last_open_all_ts < OPEN_ALL_COOLDOWN_SEC:
            return
        self._last_open_all_ts = now
        ok, msg = open_category_sites(cat_id, self.default_browser)
        self._notify(msg, "info" if ok else "error", 1800)

    # ------------------------------------------------------------------
    # Data Loading & Incremental Rendering
    # ------------------------------------------------------------------
    def reload_categories(self, select_cat_id: str = "", close_editors: bool = False):
        if close_editors:
            self._close_all_aux_panels(include_setting=False)

        self.categories = list_categories()
        ids = [c["id"] for c in self.categories]
        if select_cat_id and select_cat_id in ids:
            self.current_cat_id = select_cat_id
        elif self.current_cat_id not in ids:
            self.current_cat_id = ids[0] if ids else ""

        is_dark = self.transparency > 0
        self.cat_list.blockSignals(True)
        self.cat_list.clear()
        sel_row = -1
        for idx, cat in enumerate(self.categories):
            is_sel = (cat["id"] == self.current_cat_id)
            if is_sel:
                sel_row = idx
            rw = CategoryRowWidget(cat, is_dark=is_dark, selected=is_sel, parent=self.cat_list)
            item = QListWidgetItem(self.cat_list)
            item.setSizeHint(QSize(0, 46))
            item.setData(ROLE_USER, cat["id"])
            self.cat_list.addItem(item)
            self.cat_list.setItemWidget(item, rw)
        if sel_row >= 0:
            self.cat_list.setCurrentRow(sel_row)
        self.cat_list.blockSignals(False)

        self.render_sites(preserve_scroll=False)
        self._schedule_save_ui_config()

    def _update_active_category_row_in_place(self, cat: dict):
        is_dark = self.transparency > 0
        for i in range(self.cat_list.count()):
            it = self.cat_list.item(i)
            if it is not None and it.data(ROLE_USER) == cat["id"]:
                w = self.cat_list.itemWidget(it)
                if isinstance(w, CategoryRowWidget):
                    w.update_content(cat)
                    w.update_style(True, is_dark)
                break

    def _refresh_cat_info_text(self):
        if self._flash_msg:
            self.cat_info_lbl.setText(self._flash_msg)
            self.cat_info_lbl.setToolTip(self._flash_msg)
            return

        cat = self._get_current_category()
        if cat is None:
            self.cat_info_lbl.setText("请在左侧点击 + 新建分类文件夹")
            self.cat_info_lbl.setToolTip("")
            return

        cat_b = normalize_category_browser(cat.get("browser", "default"))
        b_label = f"默认({self.default_browser.capitalize()})" if cat_b == "default" else cat_b.capitalize()

        info_parts = [f"news\\{cat['id']}\\", f"图标: {cat.get('icon', '')}", f"浏览器: {b_label}"]
        if cat.get("description"):
            info_parts.append(cat["description"])
        full_txt = "  |  ".join(info_parts)
        self.cat_info_lbl.setText(full_txt)
        self.cat_info_lbl.setToolTip(full_txt)

    def render_sites(self, preserve_scroll: bool = True, select_real_idx=None):
        cat = self._get_current_category()
        is_dark = self.transparency > 0
        sb = self.site_list.verticalScrollBar()
        saved_scroll = sb.value() if preserve_scroll else 0

        if select_real_idx is None:
            cur_row = self.site_list.currentRow()
            if cur_row >= 0:
                cur_item = self.site_list.item(cur_row)
                if cur_item is not None:
                    select_real_idx = cur_item.data(ROLE_USER)

        self.site_list.blockSignals(True)
        self.site_list.clear()

        if cat is None:
            self.site_list.blockSignals(False)
            self.count_lbl.setText("0 分类")
            self.load_error_bar.setVisible(False)
            self._refresh_cat_info_text()
            self.add_site_btn.setEnabled(False)
            self.edit_cat_btn.setEnabled(False)
            self.open_dir_btn.setEnabled(False)
            self.open_all_btn.setEnabled(False)
            return

        load_err = cat.get("_load_error", "")
        self.load_error_bar.setVisible(bool(load_err))
        if load_err:
            self.load_error_lbl.setText(load_err)
            self.load_error_lbl.setToolTip(load_err)

        editable = not bool(load_err)
        self.add_site_btn.setEnabled(editable)
        self.edit_cat_btn.setEnabled(editable)
        self.open_dir_btn.setEnabled(True)

        sites = cat.get("sites", [])
        enabled_cnt = sum(1 for s in sites if s.get("enabled", True))
        self.open_all_btn.setEnabled(editable and enabled_cnt > 0)

        kw = self.search_input.text().strip().lower()
        filtered = [
            (real_idx, site)
            for real_idx, site in enumerate(sites)
            if not kw or kw in f"{site.get('name', '')} {site.get('url', '')} {site.get('note', '')}".lower()
        ]

        if kw and len(filtered) != len(sites):
            self.count_lbl.setText(f"{cat['id']} · {len(filtered)}/{len(sites)} 站")
        else:
            self.count_lbl.setText(f"{cat['id']} · {enabled_cnt}/{len(sites)} 站")

        self._refresh_cat_info_text()

        allow_reorder = (not kw) and editable
        target_row = 0
        for display_idx, (real_idx, site) in enumerate(filtered):
            rw = SiteRowWidget(
                display_idx + 1,
                real_idx,
                site,
                can_move_up=allow_reorder and (real_idx > 0),
                can_move_down=allow_reorder and (real_idx < len(sites) - 1),
                is_dark=is_dark,
                parent=self.site_list,
            )
            rw.toggle_clicked.connect(self.toggle_site_enabled)
            rw.move_up_clicked.connect(lambda idx: self.move_site(idx, -1))
            rw.move_down_clicked.connect(lambda idx: self.move_site(idx, 1))
            rw.open_clicked.connect(self.open_single_site)
            rw.edit_clicked.connect(self.open_edit_site_panel)
            rw.delete_clicked.connect(self.delete_site)

            item = QListWidgetItem(self.site_list)
            item.setSizeHint(QSize(0, 48))
            item.setData(ROLE_USER, real_idx)
            self.site_list.addItem(item)
            self.site_list.setItemWidget(item, rw)

            if select_real_idx is not None and real_idx == select_real_idx:
                target_row = display_idx

        if filtered:
            self.site_list.setCurrentRow(target_row)
            cur_item = self.site_list.item(target_row)
            if cur_item is not None:
                cur_w = self.site_list.itemWidget(cur_item)
                if isinstance(cur_w, SiteRowWidget):
                    cur_w.update_style(True, is_dark)

        self.site_list.blockSignals(False)
        if preserve_scroll:
            sb.setValue(min(saved_scroll, sb.maximum()))

    def _save_current_category(self, msg: str = "", select_real_idx=None, preserve_scroll: bool = True) -> bool:
        cat = self._get_current_category()
        if cat is None:
            return False
        ok, err = save_category(cat)
        if not ok:
            self._notify(err, "error", 2600)
            return False
        self._update_active_category_row_in_place(cat)
        self.render_sites(preserve_scroll=preserve_scroll, select_real_idx=select_real_idx)
        if msg:
            self._notify(msg, "info", 1400)
        return True

    # ------------------------------------------------------------------
    # Inline Site Editor
    # ------------------------------------------------------------------
    def open_add_site_panel(self):
        cat = self._get_current_category()
        if cat is None or cat.get("_load_error"):
            return
        self._close_all_aux_panels(include_setting=True)
        self._editing_site_idx = None
        self.se_title_lbl.setText(f"新增网站 · {cat['name']}")
        self.se_url_edit.clear()
        self.se_name_edit.clear()
        self.se_note_edit.clear()
        self.se_enabled_chk.setChecked(True)
        self.se_save_btn.setText("添加")
        self.se_err_lbl.setVisible(False)
        self.site_editor_panel.setVisible(True)
        self.se_url_edit.setFocus()

    def open_edit_site_panel(self, real_idx: int):
        cat = self._get_current_category()
        if cat is None or cat.get("_load_error") or not (0 <= real_idx < len(cat["sites"])):
            return
        site = cat["sites"][real_idx]
        self._close_all_aux_panels(include_setting=True)
        self._editing_site_idx = real_idx
        self.se_title_lbl.setText(f"编辑网站 · #{real_idx + 1:02d}")
        self.se_url_edit.setText(site.get("url", ""))
        self.se_name_edit.setText(site.get("name", ""))
        self.se_note_edit.setText(site.get("note", ""))
        self.se_enabled_chk.setChecked(bool(site.get("enabled", True)))
        self.se_save_btn.setText("保存")
        self.se_err_lbl.setVisible(False)
        self.site_editor_panel.setVisible(True)
        self.se_name_edit.setFocus()
        self.se_name_edit.selectAll()

    def _paste_url_from_clipboard(self):
        raw = QApplication.clipboard().text() or ""
        cleaned = re.sub(r"[\r\n\t]+", "", raw).strip()
        if cleaned:
            self.se_url_edit.setText(cleaned)
            if not self.se_name_edit.text().strip():
                sanitized = sanitize_url(cleaned)
                if sanitized:
                    self.se_name_edit.setPlaceholderText(f"留空则使用: {default_site_name_from_url(sanitized)}")
            self.se_url_edit.setFocus()

    def _submit_site_editor(self):
        cat = self._get_current_category()
        if cat is None or cat.get("_load_error"):
            return

        url = sanitize_url(self.se_url_edit.text())
        if not url:
            self.se_err_lbl.setText("请输入合法的 http:// 或 https:// 网址。")
            self.se_err_lbl.setVisible(True)
            self.se_url_edit.setFocus()
            return

        name = self.se_name_edit.text().strip() or default_site_name_from_url(url)
        note = self.se_note_edit.text().strip()
        enabled = self.se_enabled_chk.isChecked()

        sites = cat["sites"]
        is_duplicate = any(
            i != self._editing_site_idx and s.get("url", "").rstrip("/").lower() == url.rstrip("/").lower()
            for i, s in enumerate(sites)
        )

        if self._editing_site_idx is None:
            sites.append({"name": name, "url": url, "enabled": enabled, "note": note})
            target_idx = len(sites) - 1
            msg = f"已添加: {name}" + ("（网址与已有条目重复）" if is_duplicate else "")
            if self._save_current_category(msg, select_real_idx=target_idx, preserve_scroll=False):
                self._close_site_editor()
                self.site_list.scrollToBottom()
        else:
            idx = self._editing_site_idx
            if not (0 <= idx < len(sites)):
                self._close_site_editor()
                return
            updated = dict(sites[idx])
            updated.update({"name": name, "url": url, "enabled": enabled, "note": note})
            sites[idx] = updated
            msg = f"已保存: {name}" + ("（网址与已有条目重复）" if is_duplicate else "")
            if self._save_current_category(msg, select_real_idx=idx, preserve_scroll=True):
                self._close_site_editor()

    # ------------------------------------------------------------------
    # Inline Category Editor & Delete Confirmation
    # ------------------------------------------------------------------
    def _populate_icon_combo(self, current_icon: str, cat_id: str = ""):
        self.ce_icon_combo.clear()
        for fn in discover_icon_names(cat_id):
            self.ce_icon_combo.addItem(fn)
        self.ce_icon_combo.setEditText(current_icon)

    def open_add_category_panel(self):
        self._close_all_aux_panels(include_setting=True)
        self._editing_cat_mode = "new"
        self.ce_title_lbl.setText("新建分类文件夹")
        self.ce_id_edit.setReadOnly(False)
        self.ce_id_edit.setToolTip("")
        self.ce_id_edit.clear()
        self.ce_name_edit.clear()
        self._populate_icon_combo("", "")
        self.ce_browser_combo.setCurrentIndex(0)
        self.ce_desc_edit.clear()
        self.ce_save_btn.setText("创建")
        self.ce_err_lbl.setVisible(False)
        self.cat_editor_panel.setVisible(True)
        self.ce_id_edit.setFocus()

    def open_edit_category_panel(self):
        cat = self._get_current_category()
        if cat is None or cat.get("_load_error"):
            return
        self._close_all_aux_panels(include_setting=True)
        self._editing_cat_mode = "edit"
        self.ce_title_lbl.setText(f"编辑分类 · {cat['id']}")
        self.ce_id_edit.setText(cat["id"])
        self.ce_id_edit.setReadOnly(True)
        self.ce_id_edit.setToolTip("已有分类目录名固定，以防破坏 AHK 联动绑定")
        self.ce_name_edit.setText(cat.get("name", ""))
        self._populate_icon_combo(cat.get("icon", f"news-{cat['id']}.png"), cat["id"])
        b_idx = self.ce_browser_combo.findData(normalize_category_browser(cat.get("browser", "default")))
        self.ce_browser_combo.setCurrentIndex(b_idx if b_idx >= 0 else 0)
        self.ce_desc_edit.setText(cat.get("description", ""))
        self.ce_save_btn.setText("保存")
        self.ce_err_lbl.setVisible(False)
        self.cat_editor_panel.setVisible(True)
        self.ce_name_edit.setFocus()
        self.ce_name_edit.selectAll()

    def _submit_cat_editor(self):
        if self._editing_cat_mode == "new":
            cid, err = validate_category_id(self.ce_id_edit.text())
            if err:
                self.ce_err_lbl.setText(err)
                self.ce_err_lbl.setVisible(True)
                self.ce_id_edit.setFocus()
                return
            if (SCRIPT_DIR / cid).exists():
                self.ce_err_lbl.setText(f"Z-Modules\\news\\{cid} 已存在，请换一个名称。")
                self.ce_err_lbl.setVisible(True)
                self.ce_id_edit.setFocus()
                return

            new_cat = {
                "id": cid,
                "name": self.ce_name_edit.text().strip() or f"{cid.title()} 新闻",
                "icon": self.ce_icon_combo.currentText().strip() or f"news-{cid}.png",
                "browser": normalize_category_browser(self.ce_browser_combo.currentData()),
                "description": self.ce_desc_edit.text().strip(),
                "sites": [],
            }
            ok, save_err = save_category(new_cat)
            if not ok:
                self.ce_err_lbl.setText(save_err)
                self.ce_err_lbl.setVisible(True)
                return
            self._close_cat_editor()
            self.reload_categories(select_cat_id=cid, close_editors=False)
            self._notify(f"已创建分类文件夹: news\\{cid}", "info", 1600)
        else:
            cat = self._get_current_category()
            if cat is None or cat.get("_load_error"):
                return
            cat["name"] = self.ce_name_edit.text().strip() or cat["id"]
            cat["icon"] = self.ce_icon_combo.currentText().strip() or f"news-{cat['id']}.png"
            cat["browser"] = normalize_category_browser(self.ce_browser_combo.currentData())
            cat["description"] = self.ce_desc_edit.text().strip()
            if self._save_current_category(f"已更新分类 [{cat['name']}]"):
                self._close_cat_editor()

    def request_delete_category(self, cat_id: str):
        cat = load_category(cat_id)
        if cat is None:
            return
        self._close_all_aux_panels(include_setting=True)
        self._pending_delete_cat_id = cat_id
        self.confirm_lbl.setText(f"确认删除分类 [{cat['name']}]（news\\{cat_id}\\）及其全部配置？")
        self.confirm_bar.setVisible(True)

    def _execute_pending_delete_category(self):
        cat_id = self._pending_delete_cat_id
        self._close_confirm_bar()
        if not cat_id:
            return
        cat = load_category(cat_id)
        display_name = cat["name"] if cat else cat_id
        ok, err = delete_category_folder(cat_id)
        if not ok:
            self._notify(f"删除失败: {err}", "error", 2400)
            return
        self.reload_categories(close_editors=True)
        self._notify(f"已删除分类 [{display_name}]", "info", 1600)

    # ------------------------------------------------------------------
    # Category & Site Operations
    # ------------------------------------------------------------------
    def on_category_selected(self, cur_item, _prev_item):
        if cur_item is None:
            return
        new_id = cur_item.data(ROLE_USER)
        if not new_id or new_id == self.current_cat_id:
            return
        self._close_all_aux_panels(include_setting=False)
        self.current_cat_id = new_id
        self.search_input.blockSignals(True)
        self.search_input.clear()
        self.search_input.blockSignals(False)

        is_dark = self.transparency > 0
        for i in range(self.cat_list.count()):
            it = self.cat_list.item(i)
            w = self.cat_list.itemWidget(it)
            if isinstance(w, CategoryRowWidget):
                w.update_style(it.data(ROLE_USER) == new_id, is_dark)

        self.render_sites(preserve_scroll=False)
        self._schedule_save_ui_config()

    def open_current_category_dir(self):
        if self.current_cat_id:
            open_folder_in_explorer(SCRIPT_DIR / self.current_cat_id)

    def open_current_category_all(self):
        if self.current_cat_id:
            self.open_category_and_toast(self.current_cat_id)

    def delete_site(self, real_idx: int):
        cat = self._get_current_category()
        if cat is None or cat.get("_load_error") or not (0 <= real_idx < len(cat["sites"])):
            return
        if self.site_editor_panel.isVisible() and self._editing_site_idx is not None:
            if self._editing_site_idx == real_idx:
                self._close_site_editor()
            elif self._editing_site_idx > real_idx:
                self._editing_site_idx -= 1
        target_name = cat["sites"][real_idx]["name"]
        cat["sites"].pop(real_idx)
        next_idx = min(real_idx, len(cat["sites"]) - 1) if cat["sites"] else None
        self._save_current_category(f"已删除: {target_name}", select_real_idx=next_idx, preserve_scroll=True)

    def toggle_site_enabled(self, real_idx: int):
        cat = self._get_current_category()
        if cat is None or cat.get("_load_error") or not (0 <= real_idx < len(cat["sites"])):
            return
        cur = bool(cat["sites"][real_idx].get("enabled", True))
        cat["sites"][real_idx]["enabled"] = not cur
        state_txt = "已启用" if not cur else "已停用"
        self._save_current_category(
            f"{state_txt}: {cat['sites'][real_idx]['name']}",
            select_real_idx=real_idx,
            preserve_scroll=True,
        )

    def move_site(self, real_idx: int, delta: int):
        cat = self._get_current_category()
        if cat is None or cat.get("_load_error"):
            return
        sites = cat["sites"]
        new_idx = real_idx + delta
        if not (0 <= real_idx < len(sites) and 0 <= new_idx < len(sites)):
            return
        sites[real_idx], sites[new_idx] = sites[new_idx], sites[real_idx]
        if self._editing_site_idx == real_idx:
            self._editing_site_idx = new_idx
        elif self._editing_site_idx == new_idx:
            self._editing_site_idx = real_idx
        self._save_current_category("", select_real_idx=new_idx, preserve_scroll=True)

    def move_site_to_top(self, real_idx: int):
        cat = self._get_current_category()
        if cat is None or cat.get("_load_error"):
            return
        sites = cat["sites"]
        if not (0 < real_idx < len(sites)):
            return
        item = sites.pop(real_idx)
        sites.insert(0, item)
        self._close_site_editor()
        self._save_current_category(f"已置顶: {item['name']}", select_real_idx=0, preserve_scroll=False)

    def open_single_site(self, real_idx: int):
        cat = self._get_current_category()
        if cat is None or not (0 <= real_idx < len(cat["sites"])):
            return
        site = cat["sites"][real_idx]
        browser = resolve_effective_browser(cat.get("browser", "default"), self.default_browser)
        ok, err = open_urls_in_normal_window([site["url"]], browser)
        if ok:
            self._notify(f"已打开: {site['name']}", "info", 1300)
        else:
            self._notify(err, "error", 2000)

    def on_site_row_selected(self, row: int):
        is_dark = self.transparency > 0
        for i in range(self.site_list.count()):
            item = self.site_list.item(i)
            w = self.site_list.itemWidget(item)
            if isinstance(w, SiteRowWidget):
                w.update_style(i == row, is_dark)

    def on_site_double_clicked(self, item: QListWidgetItem):
        real_idx = item.data(ROLE_USER)
        if real_idx is not None:
            self.open_edit_site_panel(int(real_idx))

    # ------------------------------------------------------------------
    # Context Menus
    # ------------------------------------------------------------------
    def _build_menu(self) -> QMenu:
        menu = QMenu(self)
        menu.setFont(make_ui_font(9, bold=False))
        menu.setStyleSheet(build_menu_css(self.transparency > 0))
        return menu

    def on_category_context_menu(self, pos):
        item = self.cat_list.itemAt(pos)
        if not item:
            return
        cat_id = item.data(ROLE_USER)
        if not cat_id:
            return
        self.cat_list.setCurrentItem(item)

        self.is_context_menu_open = True
        menu = self._build_menu()
        act_open_all = menu.addAction("打开该分类全部网站")
        act_edit = menu.addAction("编辑分类信息")
        act_dir = menu.addAction("打开所在文件夹")
        menu.addSeparator()
        act_del = menu.addAction("删除分类文件夹")

        chosen = exec_menu(menu, self.cat_list.mapToGlobal(pos))
        self.is_context_menu_open = False

        if chosen == act_open_all:
            self.open_category_and_toast(cat_id)
        elif chosen == act_edit:
            self.open_edit_category_panel()
        elif chosen == act_dir:
            open_folder_in_explorer(SCRIPT_DIR / cat_id)
        elif chosen == act_del:
            self.request_delete_category(cat_id)

    def on_site_context_menu(self, pos):
        item = self.site_list.itemAt(pos)
        if not item:
            return
        real_idx = item.data(ROLE_USER)
        cat = self._get_current_category()
        if real_idx is None or cat is None or not (0 <= int(real_idx) < len(cat["sites"])):
            return
        real_idx = int(real_idx)
        site = cat["sites"][real_idx]
        editable = not bool(cat.get("_load_error"))

        self.is_context_menu_open = True
        menu = self._build_menu()
        act_open = menu.addAction("在浏览器打开此网站")
        act_copy = menu.addAction("复制网址")
        act_edit = menu.addAction("编辑网站信息")
        act_toggle = menu.addAction("停用" if site.get("enabled", True) else "启用")
        menu.addSeparator()
        act_top = menu.addAction("移到顶部")
        act_up = menu.addAction("上移")
        act_down = menu.addAction("下移")
        menu.addSeparator()
        act_del = menu.addAction("删除")

        is_filtering = bool(self.search_input.text().strip())
        for act in (act_edit, act_toggle, act_del):
            act.setEnabled(editable)
        act_top.setEnabled(editable and not is_filtering and real_idx > 0)
        act_up.setEnabled(editable and not is_filtering and real_idx > 0)
        act_down.setEnabled(editable and not is_filtering and real_idx < len(cat["sites"]) - 1)

        chosen = exec_menu(menu, self.site_list.mapToGlobal(pos))
        self.is_context_menu_open = False

        if chosen == act_open:
            self.open_single_site(real_idx)
        elif chosen == act_copy:
            QApplication.clipboard().setText(site["url"])
            self._notify(f"已复制网址: {site['name']}", "info", 1300)
        elif chosen == act_edit:
            self.open_edit_site_panel(real_idx)
        elif chosen == act_toggle:
            self.toggle_site_enabled(real_idx)
        elif chosen == act_top:
            self.move_site_to_top(real_idx)
        elif chosen == act_up:
            self.move_site(real_idx, -1)
        elif chosen == act_down:
            self.move_site(real_idx, 1)
        elif chosen == act_del:
            self.delete_site(real_idx)

    # ------------------------------------------------------------------
    # Settings & Theme Application
    # ------------------------------------------------------------------
    def toggle_setting_panel(self):
        new_state = not self.is_setting_open
        if new_state:
            self._close_all_aux_panels(include_setting=False)
        self.is_setting_open = new_state
        self.setting_panel.setVisible(self.is_setting_open)
        self._update_setting_btn_style()

    def on_opacity_slider_changed(self, value: int):
        self.apply_transparency_theme(value, save=True)

    def set_transparency_from_preset(self, value: int):
        clamped = clamp_transparency(value)
        if self.opacity_slider.value() != clamped:
            self.opacity_slider.setValue(clamped)
        else:
            self.apply_transparency_theme(clamped, save=True)

    def on_default_browser_changed(self):
        self.default_browser = normalize_browser(self.def_browser_combo.currentData())
        self._refresh_cat_info_text()
        self._schedule_save_ui_config()

    def _update_setting_btn_style(self):
        tokens = build_theme_tokens(self.transparency)
        self.setting_btn.setStyleSheet(build_setting_btn_css(tokens, self.is_setting_open))

    def apply_transparency_theme(self, transparency: int, save: bool = True):
        t = clamp_transparency(transparency)
        self.transparency = t
        tokens = build_theme_tokens(t)
        css = build_popup_stylesheets(tokens)

        self.opacity_val_lbl.setText(format_opacity_label(t))
        self.shadow_effect.setEnabled(not tokens.is_dark)

        self.card.setStyleSheet(css["main_card"])
        self.setting_panel.setStyleSheet(css["setting_panel"])
        self.cp_title_lbl.setStyleSheet(css["cp_title"])
        self.def_browser_lbl.setStyleSheet(css["def_browser_lbl"])
        self.opacity_val_lbl.setStyleSheet(css["opacity_val"])
        self.opacity_slider.setStyleSheet(css["slider"])

        for btn, p_val in self.preset_buttons:
            btn.setStyleSheet(css["preset_active"] if p_val == t else css["preset_idle"])

        self.load_error_bar.setStyleSheet(css["error_bar"])
        self.load_error_lbl.setStyleSheet(css["error_lbl"])
        self.confirm_bar.setStyleSheet(css["confirm_bar"])
        self.confirm_lbl.setStyleSheet(css["confirm_lbl"])

        self.site_editor_panel.setStyleSheet(css["editor_panel"])
        self.cat_editor_panel.setStyleSheet(css["editor_panel"])
        for lbl in (self.se_title_lbl, self.ce_title_lbl):
            lbl.setStyleSheet(css["editor_title"])
        for lbl in (self.se_err_lbl, self.ce_err_lbl):
            lbl.setStyleSheet(css["editor_err"])

        self.count_lbl.setStyleSheet(css["count_lbl"])
        self.header_title_lbl.setStyleSheet(css["header_title"])
        self.cat_hdr_lbl.setStyleSheet(css["cat_hdr_lbl"])
        self.cat_info_lbl.setStyleSheet(css["cat_info_lbl"])

        for b in (self.hide_btn, self.se_close_btn, self.ce_close_btn):
            b.setStyleSheet(css["close_icon_btn"])

        self.def_browser_combo.setStyleSheet(css["def_browser_combo"])
        self.search_input.setStyleSheet(css["search_input"])
        self.cat_list.setStyleSheet(css["list_widget"])
        self.site_list.setStyleSheet(css["list_widget"])

        for b in (
            self.add_cat_btn,
            self.edit_cat_btn,
            self.open_dir_btn,
            self.load_error_dir_btn,
            self.confirm_cancel_btn,
            self.se_paste_btn,
            self.se_cancel_btn,
            self.ce_cancel_btn,
            self.refresh_btn,
        ):
            b.setStyleSheet(css["subtle_btn"])

        for b in (self.se_save_btn, self.ce_save_btn, self.confirm_ok_btn):
            b.setStyleSheet(css["primary_rose_btn"])

        self.add_site_btn.setStyleSheet(css["add_site_btn"])
        self.open_all_btn.setStyleSheet(css["open_all_btn"])
        self.setting_btn.setStyleSheet(build_setting_btn_css(tokens, self.is_setting_open))

        for i in range(self.cat_list.count()):
            it = self.cat_list.item(i)
            w = self.cat_list.itemWidget(it)
            if isinstance(w, CategoryRowWidget):
                w.update_style(it.data(ROLE_USER) == self.current_cat_id, tokens.is_dark)

        cur_site_row = self.site_list.currentRow()
        for i in range(self.site_list.count()):
            it = self.site_list.item(i)
            w = self.site_list.itemWidget(it)
            if isinstance(w, SiteRowWidget):
                w.update_style(i == cur_site_row, tokens.is_dark)

        if save:
            self._schedule_save_ui_config()

    # ------------------------------------------------------------------
    # All-Edge Borderless Resize & Drag-to-Move
    # ------------------------------------------------------------------
    def _detect_resize_edges(self, local_pos) -> str:
        x, y = local_pos.x(), local_pos.y()
        w, h = self.width(), self.height()
        m = self.RESIZE_MARGIN
        edges = ""
        if y <= m:
            edges += "T"
        elif y >= h - m:
            edges += "B"
        if x <= m:
            edges += "L"
        elif x >= w - m:
            edges += "R"
        return edges

    def _apply_edge_cursor(self, edges: str):
        if edges in ("TL", "BR"):
            self.setCursor(CURSOR_FDIAG)
        elif edges in ("TR", "BL"):
            self.setCursor(CURSOR_BDIAG)
        elif edges in ("L", "R"):
            self.setCursor(CURSOR_HOR)
        elif edges in ("T", "B"):
            self.setCursor(CURSOR_VER)
        else:
            self.unsetCursor()

    def _is_interactive_child(self, child) -> bool:
        if child is None:
            return False
        if isinstance(child, (QAbstractButton, QComboBox, QLineEdit, QAbstractSlider, QAbstractSpinBox)):
            return True
        if child is self.site_list or child is self.cat_list:
            return True
        if self.site_list.isAncestorOf(child) or self.cat_list.isAncestorOf(child):
            return True
        return False

    def _is_in_outer_border(self, lpos) -> bool:
        m = self.OUTER_MARGIN
        return lpos.x() <= m or lpos.y() <= m or lpos.x() >= self.width() - m or lpos.y() >= self.height() - m

    def eventFilter(self, obj, event):
        if not self.isVisible():
            return super().eventFilter(obj, event)
        if not isinstance(obj, QWidget) or obj.window() is not self:
            return super().eventFilter(obj, event)

        ev_type = event.type()
        if ev_type in (EV_MOVE, EV_PRESS, EV_RELEASE):
            gpos = event_global_pos(event)
            lpos = self.mapFromGlobal(gpos)

            if ev_type == EV_MOVE:
                if (self._resize_edges or self._is_dragging) and not bool(event.buttons() & MOUSE_LEFT):
                    if self._resize_edges:
                        self._schedule_save_ui_config()
                    self._resize_edges = ""
                    self._resize_start_global = None
                    self._resize_start_geom = None
                    self._is_dragging = False
                    self._drag_offset = None
                    self.unsetCursor()
                    return super().eventFilter(obj, event)

                if self._resize_edges and self._resize_start_geom is not None:
                    dx = gpos.x() - self._resize_start_global.x()
                    dy = gpos.y() - self._resize_start_global.y()
                    geom = QRect(self._resize_start_geom)
                    min_w, min_h = self.minimumWidth(), self.minimumHeight()
                    if "L" in self._resize_edges:
                        geom.setLeft(min(geom.right() - min_w + 1, geom.left() + dx))
                    if "R" in self._resize_edges:
                        geom.setWidth(max(min_w, geom.width() + dx))
                    if "T" in self._resize_edges:
                        geom.setTop(min(geom.bottom() - min_h + 1, geom.top() + dy))
                    if "B" in self._resize_edges:
                        geom.setHeight(max(min_h, geom.height() + dy))
                    self.setGeometry(geom)
                    return True

                if self._is_dragging and self._drag_offset is not None:
                    self.move(gpos - self._drag_offset)
                    return True

                self._apply_edge_cursor(self._detect_resize_edges(lpos))

            elif ev_type == EV_PRESS and event.button() == MOUSE_LEFT:
                child = self.childAt(lpos)
                edges = self._detect_resize_edges(lpos)
                if edges and (self._is_in_outer_border(lpos) or not self._is_interactive_child(child)):
                    self._resize_edges = edges
                    self._resize_start_global = gpos
                    self._resize_start_geom = QRect(self.geometry())
                    return True

                if not self._is_interactive_child(child):
                    self._is_dragging = True
                    self._drag_offset = gpos - self.frameGeometry().topLeft()
                    return True

            elif ev_type == EV_RELEASE and event.button() == MOUSE_LEFT:
                if self._resize_edges:
                    self._resize_edges = ""
                    self._resize_start_global = None
                    self._resize_start_geom = None
                    self._schedule_save_ui_config()
                    return True
                if self._is_dragging:
                    self._is_dragging = False
                    self._drag_offset = None
                    return True

        return super().eventFilter(obj, event)

    # ------------------------------------------------------------------
    # Keyboard & Window Lifecycle Events
    # ------------------------------------------------------------------
    def keyPressEvent(self, event):
        key = event.key()
        if has_mod(event.modifiers(), MOD_CTRL) and key == KEY_S:
            if self.site_editor_panel.isVisible():
                self._submit_site_editor()
                return
            if self.cat_editor_panel.isVisible():
                self._submit_cat_editor()
                return

        if key == KEY_ESC:
            if self.confirm_bar.isVisible():
                self._close_confirm_bar()
            elif self.site_editor_panel.isVisible():
                self._close_site_editor()
            elif self.cat_editor_panel.isVisible():
                self._close_cat_editor()
            elif self.is_setting_open:
                self.is_setting_open = False
                self.setting_panel.setVisible(False)
                self._update_setting_btn_style()
            else:
                self.hide()
            return

        in_editor = (
            self.site_editor_panel.isVisible()
            or self.cat_editor_panel.isVisible()
            or self.search_input.hasFocus()
        )
        if not in_editor and key == KEY_DELETE:
            cur = self.site_list.currentItem()
            if cur is not None:
                real_idx = cur.data(ROLE_USER)
                if real_idx is not None:
                    self.delete_site(int(real_idx))
            return
        if not in_editor and key in (KEY_RETURN, KEY_ENTER):
            cur = self.site_list.currentItem()
            if cur is not None:
                real_idx = cur.data(ROLE_USER)
                if real_idx is not None:
                    self.open_edit_site_panel(int(real_idx))
            return

        super().keyPressEvent(event)

    def hideEvent(self, event):
        if self.save_cfg_timer.isActive():
            self.save_cfg_timer.stop()
            self.flush_ui_config()
        self._is_dragging = False
        self._drag_offset = None
        self._resize_edges = ""
        super().hideEvent(event)

    def closeEvent(self, event):
        event.ignore()
        self.hide()
````

---

### 104. `Z-Modules\news\app\qt_compat.py`

* **文件名**：`qt_compat.py`
* **相对路径**：`Z-Modules\news\app\qt_compat.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\news\app\qt_compat.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：230 行

````python
# -*- coding: utf-8 -*-
"""
Adaptive Qt import layer (PySide6 / PyQt6 / PyQt5), font helper,
icon pixmap cache and window topmost helper.
"""

from pathlib import Path

from .constants import (
    PALETTE_BLACK,
    PALETTE_ORANGE,
    PALETTE_ROSE,
    PROJECT_DIR,
    SCRIPT_DIR,
    bring_window_topmost_hwnd,
)

try:
    from PySide6 import QtCore, QtGui, QtWidgets
    from PySide6.QtCore import Qt, QTimer, Signal, QSize, QRect
    from PySide6.QtWidgets import (
        QApplication, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
        QLabel, QPushButton, QListWidget, QListWidgetItem,
        QGraphicsDropShadowEffect, QMenu, QComboBox, QLineEdit,
        QAbstractItemView, QSystemTrayIcon, QSlider, QFrame,
        QCheckBox, QAbstractSlider, QAbstractButton, QAbstractSpinBox,
        QSizePolicy,
    )
    from PySide6.QtGui import (
        QIcon, QFont, QColor, QPixmap, QPainter, QBrush, QFontMetrics,
    )
    QT_FRAMEWORK = "PySide6"
except ImportError:
    try:
        from PyQt6 import QtCore, QtGui, QtWidgets
        from PyQt6.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRect
        from PyQt6.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
            QLabel, QPushButton, QListWidget, QListWidgetItem,
            QGraphicsDropShadowEffect, QMenu, QComboBox, QLineEdit,
            QAbstractItemView, QSystemTrayIcon, QSlider, QFrame,
            QCheckBox, QAbstractSlider, QAbstractButton, QAbstractSpinBox,
            QSizePolicy,
        )
        from PyQt6.QtGui import (
            QIcon, QFont, QColor, QPixmap, QPainter, QBrush, QFontMetrics,
        )
        QT_FRAMEWORK = "PyQt6"
    except ImportError:
        from PyQt5 import QtCore, QtGui, QtWidgets
        from PyQt5.QtCore import Qt, QTimer, pyqtSignal as Signal, QSize, QRect
        from PyQt5.QtWidgets import (
            QApplication, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
            QLabel, QPushButton, QListWidget, QListWidgetItem,
            QGraphicsDropShadowEffect, QMenu, QComboBox, QLineEdit,
            QAbstractItemView, QSystemTrayIcon, QSlider, QFrame,
            QCheckBox, QAbstractSlider, QAbstractButton, QAbstractSpinBox,
            QSizePolicy,
        )
        from PyQt5.QtGui import (
            QIcon, QFont, QColor, QPixmap, QPainter, QBrush, QFontMetrics,
        )
        QT_FRAMEWORK = "PyQt5"

if hasattr(Qt, "WindowType"):
    FLAG_POPUP = Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.Tool
    WA_TRANSLUCENT = Qt.WidgetAttribute.WA_TranslucentBackground
    WA_STYLED_BG = Qt.WidgetAttribute.WA_StyledBackground
    KEY_ESC = Qt.Key.Key_Escape
    KEY_RETURN = Qt.Key.Key_Return
    KEY_ENTER = Qt.Key.Key_Enter
    KEY_DELETE = Qt.Key.Key_Delete
    KEY_S = Qt.Key.Key_S
    MOD_CTRL = Qt.KeyboardModifier.ControlModifier
    CONTEXT_CUSTOM = Qt.ContextMenuPolicy.CustomContextMenu
    SCROLL_PER_PIXEL = QAbstractItemView.ScrollMode.ScrollPerPixel
    SCROLL_OFF = Qt.ScrollBarPolicy.ScrollBarAlwaysOff
    CURSOR_POINTER = Qt.CursorShape.PointingHandCursor
    CURSOR_SIZEALL = Qt.CursorShape.SizeAllCursor
    CURSOR_HOR = Qt.CursorShape.SizeHorCursor
    CURSOR_VER = Qt.CursorShape.SizeVerCursor
    CURSOR_FDIAG = Qt.CursorShape.SizeFDiagCursor
    CURSOR_BDIAG = Qt.CursorShape.SizeBDiagCursor
    MOUSE_LEFT = Qt.MouseButton.LeftButton
    TRAY_TRIGGER = QSystemTrayIcon.ActivationReason.Trigger
    ORIENT_HORIZONTAL = Qt.Orientation.Horizontal
    ALIGN_CENTER = Qt.AlignmentFlag.AlignCenter
    ALIGN_LEFT_VCENTER = Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter
    ROLE_USER = Qt.ItemDataRole.UserRole
    GLOBAL_TRANSPARENT = Qt.GlobalColor.transparent
    RENDER_AA = QPainter.RenderHint.Antialiasing
    PEN_NONE = Qt.PenStyle.NoPen
    SMOOTH_TRANSFORM = Qt.TransformationMode.SmoothTransformation
    KEEP_ASPECT = Qt.AspectRatioMode.KeepAspectRatio
    ELIDE_RIGHT = Qt.TextElideMode.ElideRight
    SIZE_IGNORED = QSizePolicy.Policy.Ignored
    SIZE_PREFERRED = QSizePolicy.Policy.Preferred
    EV_MOVE = QtCore.QEvent.Type.MouseMove
    EV_PRESS = QtCore.QEvent.Type.MouseButtonPress
    EV_RELEASE = QtCore.QEvent.Type.MouseButtonRelease
else:
    FLAG_POPUP = Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool
    WA_TRANSLUCENT = Qt.WA_TranslucentBackground
    WA_STYLED_BG = Qt.WA_StyledBackground
    KEY_ESC = Qt.Key_Escape
    KEY_RETURN = Qt.Key_Return
    KEY_ENTER = Qt.Key_Enter
    KEY_DELETE = Qt.Key_Delete
    KEY_S = Qt.Key_S
    MOD_CTRL = Qt.ControlModifier
    CONTEXT_CUSTOM = Qt.CustomContextMenu
    SCROLL_PER_PIXEL = QAbstractItemView.ScrollPerPixel
    SCROLL_OFF = Qt.ScrollBarAlwaysOff
    CURSOR_POINTER = Qt.PointingHandCursor
    CURSOR_SIZEALL = Qt.SizeAllCursor
    CURSOR_HOR = Qt.SizeHorCursor
    CURSOR_VER = Qt.SizeVerCursor
    CURSOR_FDIAG = Qt.SizeFDiagCursor
    CURSOR_BDIAG = Qt.SizeBDiagCursor
    MOUSE_LEFT = Qt.LeftButton
    TRAY_TRIGGER = QSystemTrayIcon.Trigger
    ORIENT_HORIZONTAL = Qt.Horizontal
    ALIGN_CENTER = Qt.AlignCenter
    ALIGN_LEFT_VCENTER = Qt.AlignLeft | Qt.AlignVCenter
    ROLE_USER = Qt.UserRole
    GLOBAL_TRANSPARENT = Qt.transparent
    RENDER_AA = QPainter.Antialiasing
    PEN_NONE = Qt.NoPen
    SMOOTH_TRANSFORM = Qt.SmoothTransformation
    KEEP_ASPECT = Qt.KeepAspectRatio
    ELIDE_RIGHT = Qt.ElideRight
    SIZE_IGNORED = QSizePolicy.Ignored
    SIZE_PREFERRED = QSizePolicy.Preferred
    EV_MOVE = QtCore.QEvent.MouseMove
    EV_PRESS = QtCore.QEvent.MouseButtonPress
    EV_RELEASE = QtCore.QEvent.MouseButtonRelease


def exec_menu(menu: QMenu, global_pos):
    return menu.exec(global_pos) if hasattr(menu, "exec") else menu.exec_(global_pos)


def run_app(app: QApplication):
    return app.exec() if hasattr(app, "exec") else app.exec_()


def has_mod(mods, flag) -> bool:
    try:
        return bool(mods & flag)
    except TypeError:
        return bool(int(mods) & int(flag))


def event_global_pos(event):
    return event.globalPosition().toPoint() if hasattr(event, "globalPosition") else event.globalPos()


def make_ui_font(pt_size: float, bold: bool = False) -> QFont:
    f = QFont()
    f.setFamilies(["Consolas", "Microsoft YaHei UI"])
    f.setPointSizeF(pt_size)
    if bold:
        f.setBold(True)
    return f


def bring_window_topmost(widget: QWidget):
    hwnd = int(widget.winId()) if widget.winId() else 0
    if hwnd:
        bring_window_topmost_hwnd(hwnd)


_pixmap_cache = {}


def resolve_icon_pixmap(icon_name: str, cat_id: str = "") -> QPixmap:
    key = (str(icon_name or "").strip().lower(), str(cat_id or "").strip().lower())
    candidates = []
    if icon_name:
        p_name = Path(icon_name)
        if p_name.is_absolute():
            candidates.append(p_name)
        else:
            candidates.extend([
                PROJECT_DIR / "Z-Resources" / "photo" / icon_name,
                PROJECT_DIR / "photo" / icon_name,
                SCRIPT_DIR / cat_id / icon_name if cat_id else SCRIPT_DIR / icon_name,
                SCRIPT_DIR / icon_name,
                PROJECT_DIR / icon_name,
            ])

    for p in candidates:
        if p.is_file():
            try:
                mtime = p.stat().st_mtime
            except OSError:
                mtime = 0
            cached = _pixmap_cache.get(key)
            if cached and cached[0] == str(p) and cached[1] == mtime:
                return cached[2]
            pm = QPixmap(str(p))
            if not pm.isNull():
                _pixmap_cache[key] = (str(p), mtime, pm)
                return pm
    return QPixmap()


def make_fallback_badge_icon(label: str = "N", size: int = 32) -> QIcon:
    pm = QPixmap(size, size)
    pm.fill(GLOBAL_TRANSPARENT)
    painter = QPainter(pm)
    painter.setRenderHint(RENDER_AA)
    painter.setBrush(QBrush(QColor(PALETTE_BLACK)))
    painter.setPen(PEN_NONE)
    painter.drawRoundedRect(2, 2, size - 4, size - 4, 7, 7)
    painter.setBrush(QBrush(QColor(PALETTE_ROSE)))
    painter.drawRoundedRect(6, 7, size - 12, 5, 2, 2)
    painter.setBrush(QBrush(QColor(PALETTE_ORANGE)))
    painter.drawRoundedRect(6, 15, size - 16, 4, 2, 2)
    painter.setBrush(QBrush(QColor("#FFFFFF")))
    painter.drawRoundedRect(6, 22, size - 12, 3, 1, 1)
    painter.end()
    return QIcon(pm)


def resolve_tray_icon() -> QIcon:
    pm = resolve_icon_pixmap("news-tech.png", "tech")
    if not pm.isNull():
        return QIcon(pm)
    return make_fallback_badge_icon("N", 32)
````

---

### 105. `Z-Modules\news\app\store.py`

* **文件名**：`store.py`
* **相对路径**：`Z-Modules\news\app\store.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\news\app\store.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：290 行

````python
# -*- coding: utf-8 -*-
"""
Persistent JSON configuration store, category/site validation, atomic writes,
URL sanitization and news-*.png icon auto-discovery.
"""

import json
import os
import re
import shutil
import urllib.parse
from pathlib import Path

from .constants import (
    CONFIG_FILE,
    DEFAULT_BROWSER,
    DEFAULT_PANEL_HEIGHT,
    DEFAULT_PANEL_WIDTH,
    DEFAULT_TECH_SITES,
    DEFAULT_TRANSPARENCY,
    MIN_PANEL_HEIGHT,
    MIN_PANEL_WIDTH,
    PROJECT_DIR,
    RESERVED_CATEGORY_IDS,
    RESERVED_WIN_NAMES,
    SCRIPT_DIR,
    VALID_BROWSERS,
    VALID_CATEGORY_BROWSERS,
    log,
    safe_int,
)


def clamp_transparency(val) -> int:
    return max(0, min(95, safe_int(val, DEFAULT_TRANSPARENCY)))


def normalize_browser(val) -> str:
    b = str(val or "").strip().lower()
    return b if b in VALID_BROWSERS else DEFAULT_BROWSER


def normalize_category_browser(val) -> str:
    b = str(val or "").strip().lower()
    return b if b in VALID_CATEGORY_BROWSERS else "default"


def resolve_effective_browser(cat_browser: str, default_browser: str = DEFAULT_BROWSER) -> str:
    cb = normalize_category_browser(cat_browser)
    if cb == "default":
        return normalize_browser(default_browser)
    return cb


def sanitize_url(raw: str) -> str:
    u = re.sub(r"[\r\n\t]+", "", str(raw or "")).strip()
    if not u:
        return ""
    if u.startswith("//"):
        u = "https:" + u
    elif "://" not in u:
        u = "https://" + u
    u = u.replace(" ", "%20").replace('"', "%22")
    try:
        parsed = urllib.parse.urlparse(u)
        if parsed.scheme.lower() not in ("http", "https") or not parsed.netloc:
            return ""
    except Exception:
        return ""
    return u


def default_site_name_from_url(url: str) -> str:
    try:
        host = urllib.parse.urlparse(url).netloc
        return host[4:] if host.lower().startswith("www.") else (host or url)
    except Exception:
        return url


def _atomic_write_json(path: Path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    os.replace(str(tmp), str(path))


def load_ui_config() -> dict:
    cfg = {
        "transparency": DEFAULT_TRANSPARENCY,
        "default_browser": DEFAULT_BROWSER,
        "last_category": "tech",
        "panel_width": DEFAULT_PANEL_WIDTH,
        "panel_height": DEFAULT_PANEL_HEIGHT,
    }
    if CONFIG_FILE.is_file():
        try:
            old = json.loads(CONFIG_FILE.read_text(encoding="utf-8-sig"))
            if isinstance(old, dict):
                cfg.update(old)
        except Exception as e:
            log(f"Failed to read news_config.json: {e}")

    cfg["transparency"] = clamp_transparency(cfg.get("transparency", DEFAULT_TRANSPARENCY))
    cfg["default_browser"] = normalize_browser(cfg.get("default_browser", DEFAULT_BROWSER))
    cfg["panel_width"] = max(MIN_PANEL_WIDTH, safe_int(cfg.get("panel_width"), DEFAULT_PANEL_WIDTH))
    cfg["panel_height"] = max(MIN_PANEL_HEIGHT, safe_int(cfg.get("panel_height"), DEFAULT_PANEL_HEIGHT))
    cfg["last_category"] = str(cfg.get("last_category") or "tech").strip().lower()
    return cfg


def save_ui_config(cfg: dict):
    try:
        out = dict(cfg)
        out["transparency"] = clamp_transparency(out.get("transparency", DEFAULT_TRANSPARENCY))
        out["default_browser"] = normalize_browser(out.get("default_browser", DEFAULT_BROWSER))
        out["panel_width"] = max(MIN_PANEL_WIDTH, safe_int(out.get("panel_width"), DEFAULT_PANEL_WIDTH))
        out["panel_height"] = max(MIN_PANEL_HEIGHT, safe_int(out.get("panel_height"), DEFAULT_PANEL_HEIGHT))
        _atomic_write_json(CONFIG_FILE, out)
    except Exception as e:
        log(f"Failed to save news_config.json: {e}")


def validate_category_id(raw_id: str) -> tuple:
    cid = str(raw_id or "").strip().lower()
    if not cid:
        return "", "文件夹名称不能为空"
    if not re.fullmatch(r"[a-z0-9][a-z0-9_-]*", cid):
        return "", "仅支持小写字母、数字、中划线(-)和下划线(_)，且须以字母或数字开头"
    if cid in RESERVED_WIN_NAMES:
        return "", f"'{cid}' 是 Windows 系统保留名称，请换一个"
    if cid in RESERVED_CATEGORY_IDS:
        return "", f"'{cid}' 是程序保留目录名，请换一个"
    return cid, ""


def ensure_default_tech_category():
    tech_file = SCRIPT_DIR / "tech" / "sites.json"
    if not tech_file.is_file():
        try:
            _atomic_write_json(tech_file, DEFAULT_TECH_SITES)
        except Exception as e:
            log(f"Failed to seed tech/sites.json: {e}")


def normalize_category_data(cat_id: str, raw) -> dict:
    if isinstance(raw, list):
        sites_raw = raw
        meta = {}
    elif isinstance(raw, dict):
        sites_raw = raw.get("sites", [])
        meta = raw
    else:
        sites_raw = []
        meta = {}

    sites = []
    if isinstance(sites_raw, list):
        for item in sites_raw:
            if not isinstance(item, dict):
                continue
            url = sanitize_url(item.get("url", ""))
            if not url:
                continue
            name = str(item.get("name", "")).strip() or default_site_name_from_url(url)
            clean_site = dict(item)
            clean_site["name"] = name
            clean_site["url"] = url
            clean_site["enabled"] = bool(item.get("enabled", True))
            clean_site["note"] = str(item.get("note", "")).strip()
            sites.append(clean_site)

    known_meta = {"id", "name", "icon", "description", "browser", "sites"}
    extra_meta = {k: v for k, v in meta.items() if k not in known_meta and not str(k).startswith("_")}

    out = dict(extra_meta)
    out.update({
        "id": cat_id,
        "name": str(meta.get("name", "")).strip() or cat_id,
        "icon": str(meta.get("icon", "")).strip() or f"news-{cat_id}.png",
        "description": str(meta.get("description", "")).strip(),
        "browser": normalize_category_browser(meta.get("browser", "default")),
        "sites": sites,
    })
    return out


def list_categories() -> list:
    ensure_default_tech_category()
    cats = []
    if not SCRIPT_DIR.is_dir():
        return cats

    for entry in sorted(SCRIPT_DIR.iterdir(), key=lambda p: p.name.lower()):
        if not entry.is_dir() or entry.name.startswith(".") or entry.name.lower() in RESERVED_CATEGORY_IDS:
            continue
        sites_file = entry / "sites.json"
        if not sites_file.is_file():
            continue
        data = load_category(entry.name)
        if data is not None:
            cats.append(data)
    return cats


def load_category(cat_id: str):
    cid, err = validate_category_id(cat_id)
    if err:
        return None
    sites_file = SCRIPT_DIR / cid / "sites.json"
    if not sites_file.is_file():
        return None
    try:
        raw = json.loads(sites_file.read_text(encoding="utf-8-sig"))
        return normalize_category_data(cid, raw)
    except Exception as e:
        log(f"Failed to load {sites_file}: {e}")
        broken = normalize_category_data(cid, {"name": cid, "sites": []})
        broken["_load_error"] = f"sites.json 解析失败（已锁定写入防丢数据）：{e}"
        return broken


def save_category(cat_data: dict) -> tuple:
    if cat_data.get("_load_error"):
        return False, "当前分类的 sites.json 存在语法错误，请先手动修复后再保存，以免覆盖原数据。"
    cid, err = validate_category_id(cat_data.get("id", ""))
    if err:
        return False, err
    clean = normalize_category_data(cid, cat_data)
    sites_file = SCRIPT_DIR / cid / "sites.json"
    try:
        _atomic_write_json(sites_file, clean)
        return True, ""
    except Exception as e:
        log(f"Failed to save {sites_file}: {e}")
        return False, str(e)


def delete_category_folder(cat_id: str) -> tuple:
    cid, err = validate_category_id(cat_id)
    if err:
        return False, err
    target = SCRIPT_DIR / cid
    if not target.exists() and not target.is_symlink():
        return False, "目录不存在"
    try:
        if target.is_symlink():
            target.unlink()
            return True, ""
        resolved = target.resolve()
        if resolved.parent != SCRIPT_DIR.resolve():
            return False, "非法目录路径，已拦截删除"
        shutil.rmtree(str(resolved))
        return True, ""
    except Exception as e:
        log(f"Failed to delete {target}: {e}")
        return False, str(e)


def discover_icon_names(cat_id: str = "") -> list:
    names = []
    seen = set()

    def _add(fn: str):
        low = fn.lower()
        if low not in seen:
            seen.add(low)
            names.append(fn)

    scan_dirs = [
        (PROJECT_DIR / "Z-Resources" / "photo", "news-*.png"),
        (PROJECT_DIR / "photo", "news-*.png"),
        (SCRIPT_DIR, "news-*.png"),
    ]
    if cat_id:
        scan_dirs.append((SCRIPT_DIR / cat_id, "*.png"))

    for folder, pat in scan_dirs:
        if not folder.is_dir():
            continue
        try:
            for p in sorted(folder.glob(pat), key=lambda x: x.name.lower()):
                if p.is_file():
                    _add(p.name)
        except Exception:
            continue

    if not any(n.lower() == "news-tech.png" for n in names):
        _add("news-tech.png")
    return names
````

---

### 106. `Z-Modules\news\app\theme.py`

* **文件名**：`theme.py`
* **相对路径**：`Z-Modules\news\app\theme.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\news\app\theme.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：558 行

````python
# -*- coding: utf-8 -*-
"""
Theme tokens and QSS stylesheet builders (0% pure white / 1%~95% dark glass,
matching Z-Modules/window_list_server.py visual style).
"""

from dataclasses import dataclass

from .constants import (
    FONT_STYLE_BASE,
    PALETTE_BLACK,
    PALETTE_BLACK_SUB,
    PALETTE_ORANGE,
    PALETTE_ORANGE_LIGHT,
    PALETTE_ROSE,
    PALETTE_ROSE_DEEP,
    PALETTE_ROSE_LIGHT,
)


@dataclass(frozen=True)
class ThemeTokens:
    transparency: int
    opacity_pct: int
    is_dark: bool
    rose_accent: str
    orange_accent: str
    rose_pill_bg: str
    groove_bg: str
    handle_bg: str
    preset_idle_bg: str
    preset_idle_fg: str
    preset_idle_hv: str
    card_bg: str
    card_border: str
    ctrl_bg: str
    ctrl_hover: str
    text_fg: str
    sub_fg: str
    cp_bg: str
    cp_border: str
    ed_bg: str
    ed_border: str
    ed_inp_bg: str
    ed_inp_focus: str
    count_bg: str
    count_fg: str
    count_border: str
    scroll_col: str
    combo_popup_bg: str
    combo_popup_border: str
    combo_popup_fg: str
    chk_bd: str
    err_bg: str
    err_bd: str
    close_hv_bg: str
    rose_btn_bg: str
    rose_btn_hv: str
    orange_bg: str
    orange_hv: str
    disabled_fg: str


def format_opacity_label(transparency: int) -> str:
    if transparency == 0:
        return "0% (白底)"
    if transparency == 95:
        return "95% (最低5%可见)"
    return f"{transparency}% (可见{100 - transparency}%)"


def build_theme_tokens(transparency: int) -> ThemeTokens:
    t = max(0, min(95, int(transparency)))
    opacity_pct = 100 - t
    is_dark = t > 0

    if not is_dark:
        return ThemeTokens(
            transparency=t,
            opacity_pct=opacity_pct,
            is_dark=False,
            rose_accent=PALETTE_ROSE,
            orange_accent=PALETTE_ORANGE,
            rose_pill_bg="rgba(225, 29, 72, 24)",
            groove_bg="rgba(24, 24, 27, 38)",
            handle_bg="#FFFFFF",
            preset_idle_bg="rgba(24, 24, 27, 14)",
            preset_idle_fg=PALETTE_BLACK,
            preset_idle_hv="rgba(225, 29, 72, 24)",
            card_bg="#FFFFFF",
            card_border="none",
            ctrl_bg="#F4F4F5",
            ctrl_hover="#E4E4E7",
            text_fg=PALETTE_BLACK,
            sub_fg=PALETTE_BLACK_SUB,
            cp_bg="#FAFAFA",
            cp_border="1px solid #E4E4E7",
            ed_bg="#FAFAFA",
            ed_border="1px solid #D4D4D8",
            ed_inp_bg="#FFFFFF",
            ed_inp_focus="#F4F4F5",
            count_bg=PALETTE_BLACK,
            count_fg="#FFFFFF",
            count_border="none",
            scroll_col="rgba(24, 24, 27, 70)",
            combo_popup_bg="#FAFAFA",
            combo_popup_border="1px solid #D4D4D8",
            combo_popup_fg=PALETTE_BLACK,
            chk_bd="#A1A1AA",
            err_bg="rgba(225, 29, 72, 22)",
            err_bd="1px solid rgba(225, 29, 72, 72)",
            close_hv_bg="rgba(225, 29, 72, 26)",
            rose_btn_bg="rgba(225, 29, 72, 24)",
            rose_btn_hv="rgba(225, 29, 72, 42)",
            orange_bg="rgba(194, 65, 12, 26)",
            orange_hv="rgba(194, 65, 12, 46)",
            disabled_fg="#A1A1AA",
        )

    card_alpha = max(13, int(round(255 * opacity_pct / 100.0)))
    edge_alpha = max(18, min(56, int(card_alpha * 0.24)))
    sub_alpha = max(18, min(36, int(card_alpha * 0.16)))
    sub_hover = max(28, min(52, int(card_alpha * 0.26)))
    panel_alpha = max(220, card_alpha)

    return ThemeTokens(
        transparency=t,
        opacity_pct=opacity_pct,
        is_dark=True,
        rose_accent=PALETTE_ROSE_LIGHT,
        orange_accent=PALETTE_ORANGE_LIGHT,
        rose_pill_bg="rgba(244, 63, 94, 34)",
        groove_bg="rgba(255, 255, 255, 34)",
        handle_bg="#18181B",
        preset_idle_bg="rgba(255, 255, 255, 20)",
        preset_idle_fg="#E4E4E7",
        preset_idle_hv="rgba(244, 63, 94, 34)",
        card_bg=f"rgba(18, 20, 24, {card_alpha})",
        card_border=f"1px solid rgba(255, 255, 255, {edge_alpha})",
        ctrl_bg=f"rgba(255, 255, 255, {sub_alpha})",
        ctrl_hover=f"rgba(255, 255, 255, {sub_hover})",
        text_fg="#F4F4F5",
        sub_fg="#A1A1AA",
        cp_bg=f"rgba(24, 26, 32, {panel_alpha})",
        cp_border="1px solid rgba(255, 255, 255, 42)",
        ed_bg=f"rgba(24, 26, 32, {max(230, card_alpha)})",
        ed_border="1px solid rgba(255, 255, 255, 48)",
        ed_inp_bg="rgba(255, 255, 255, 22)",
        ed_inp_focus="rgba(255, 255, 255, 34)",
        count_bg=f"rgba(255, 255, 255, {max(22, min(46, int(card_alpha * 0.20)))})",
        count_fg="#F4F4F5",
        count_border=f"1px solid rgba(255, 255, 255, {max(18, min(44, int(card_alpha * 0.20)))})",
        scroll_col="rgba(255, 255, 255, 62)",
        combo_popup_bg="#181A1F",
        combo_popup_border="1px solid rgba(255, 255, 255, 42)",
        combo_popup_fg="#F4F4F5",
        chk_bd="rgba(255, 255, 255, 96)",
        err_bg="rgba(225, 29, 72, 42)",
        err_bd="1px solid rgba(251, 113, 133, 96)",
        close_hv_bg="rgba(244, 63, 94, 38)",
        rose_btn_bg="rgba(244, 63, 94, 34)",
        rose_btn_hv="rgba(244, 63, 94, 54)",
        orange_bg="rgba(251, 146, 60, 32)",
        orange_hv="rgba(251, 146, 60, 52)",
        disabled_fg="#71717A",
    )


def build_setting_btn_css(tokens: ThemeTokens, is_open: bool) -> str:
    if is_open:
        bg = "rgba(244, 63, 94, 42)" if tokens.is_dark else "rgba(225, 29, 72, 26)"
        hv = "rgba(244, 63, 94, 62)" if tokens.is_dark else "rgba(225, 29, 72, 42)"
        return f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {bg};
                color: {tokens.rose_accent};
                border: none;
                outline: none;
                border-radius: 6px;
                padding: 3px 9px;
            }}
            QPushButton:hover {{
                background-color: {hv};
            }}
        """
    bg = "rgba(255, 255, 255, 20)" if tokens.is_dark else "#F4F4F5"
    fg = "#E4E4E7" if tokens.is_dark else PALETTE_BLACK
    hv = "rgba(255, 255, 255, 36)" if tokens.is_dark else "#E4E4E7"
    return f"""
        QPushButton {{
            {FONT_STYLE_BASE}
            background-color: {bg};
            color: {fg};
            border: none;
            outline: none;
            border-radius: 6px;
            padding: 3px 9px;
        }}
        QPushButton:hover {{
            background-color: {hv};
            color: {tokens.rose_accent};
        }}
    """


def build_menu_css(is_dark: bool) -> str:
    bg = "#181A1F" if is_dark else "#FAFAFA"
    bd = "1px solid rgba(255, 255, 255, 36)" if is_dark else "1px solid #D4D4D8"
    fg = "#F4F4F5" if is_dark else PALETTE_BLACK
    sel_bg = "rgba(244, 63, 94, 42)" if is_dark else "rgba(225, 29, 72, 26)"
    sel_fg = PALETTE_ROSE_LIGHT if is_dark else PALETTE_ROSE
    return f"""
        QMenu {{
            {FONT_STYLE_BASE}
            background-color: {bg};
            border: {bd};
            border-radius: 8px;
            padding: 4px;
        }}
        QMenu::item {{
            padding: 6px 18px;
            border-radius: 5px;
            color: {fg};
        }}
        QMenu::item:selected {{
            background-color: {sel_bg};
            color: {sel_fg};
        }}
    """


def build_tray_menu_css() -> str:
    return build_menu_css(is_dark=True)


def build_popup_stylesheets(tokens: ThemeTokens) -> dict:
    return {
        "main_card": f"""
            QWidget#mainCard {{
                {FONT_STYLE_BASE}
                background-color: {tokens.card_bg};
                border: {tokens.card_border};
                border-radius: 12px;
            }}
        """,
        "setting_panel": f"""
            QFrame#settingPanel {{
                background-color: {tokens.cp_bg};
                border: {tokens.cp_border};
                border-radius: 8px;
            }}
        """,
        "cp_title": f"{FONT_STYLE_BASE} color: {tokens.text_fg}; background: transparent; border: none;",
        "def_browser_lbl": f"{FONT_STYLE_BASE} color: {tokens.sub_fg}; background: transparent; border: none;",
        "opacity_val": (
            f"{FONT_STYLE_BASE} color: {tokens.rose_accent}; background: {tokens.rose_pill_bg}; "
            f"border-radius: 5px; padding: 2px 7px;"
        ),
        "slider": f"""
            QSlider::groove:horizontal {{
                height: 5px;
                background: {tokens.groove_bg};
                border-radius: 2px;
            }}
            QSlider::sub-page:horizontal {{
                background: {tokens.rose_accent};
                border-radius: 2px;
            }}
            QSlider::handle:horizontal {{
                background: {tokens.handle_bg};
                border: 2px solid {tokens.rose_accent};
                width: 13px;
                height: 13px;
                margin: -4px 0;
                border-radius: 7px;
            }}
            QSlider::handle:horizontal:hover {{
                border: 2px solid {tokens.orange_accent};
            }}
        """,
        "preset_active": f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {PALETTE_ROSE};
                color: #FFFFFF;
                border: none;
                outline: none;
                border-radius: 5px;
                padding: 3px 6px;
            }}
        """,
        "preset_idle": f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {tokens.preset_idle_bg};
                color: {tokens.preset_idle_fg};
                border: none;
                outline: none;
                border-radius: 5px;
                padding: 3px 6px;
            }}
            QPushButton:hover {{
                background-color: {tokens.preset_idle_hv};
                color: {tokens.rose_accent};
            }}
        """,
        "error_bar": f"""
            QFrame#errorBar {{
                background-color: {tokens.err_bg};
                border: {tokens.err_bd};
                border-radius: 8px;
            }}
        """,
        "error_lbl": f"{FONT_STYLE_BASE} color: {tokens.rose_accent}; background: transparent; border: none;",
        "confirm_bar": f"""
            QFrame#confirmBar {{
                background-color: {tokens.ed_bg};
                border: {tokens.err_bd};
                border-radius: 8px;
            }}
        """,
        "confirm_lbl": f"{FONT_STYLE_BASE} color: {tokens.text_fg}; background: transparent; border: none;",
        "editor_panel": f"""
            QFrame#editorPanel {{
                background-color: {tokens.ed_bg};
                border: {tokens.ed_border};
                border-radius: 8px;
            }}
            QLabel {{
                {FONT_STYLE_BASE}
                color: {tokens.sub_fg};
                background: transparent;
                border: none;
            }}
            QLineEdit {{
                {FONT_STYLE_BASE}
                background-color: {tokens.ed_inp_bg};
                color: {tokens.text_fg};
                selection-background-color: {PALETTE_ROSE};
                selection-color: #FFFFFF;
                border: none;
                outline: none;
                border-radius: 6px;
                padding: 5px 9px;
            }}
            QLineEdit:focus {{
                background-color: {tokens.ed_inp_focus};
                border: none;
                outline: none;
            }}
            QLineEdit:read-only {{
                color: {tokens.sub_fg};
            }}
            QComboBox {{
                {FONT_STYLE_BASE}
                background-color: {tokens.ed_inp_bg};
                color: {tokens.text_fg};
                border: none;
                outline: none;
                border-radius: 6px;
                padding: 4px 8px;
            }}
            QComboBox:hover {{
                background-color: {tokens.ed_inp_focus};
            }}
            QComboBox QLineEdit {{
                background: transparent;
                padding: 0px 2px;
                border-radius: 0px;
            }}
            QComboBox::drop-down {{
                border: none;
            }}
            QComboBox QAbstractItemView {{
                background-color: {tokens.combo_popup_bg};
                color: {tokens.combo_popup_fg};
                border: {tokens.combo_popup_border};
                selection-background-color: rgba(244, 63, 94, 42);
                selection-color: {tokens.rose_accent};
                outline: none;
            }}
            QCheckBox {{
                {FONT_STYLE_BASE}
                color: {tokens.text_fg};
                background: transparent;
                spacing: 6px;
            }}
            QCheckBox::indicator {{
                width: 14px;
                height: 14px;
                border-radius: 4px;
                border: 1px solid {tokens.chk_bd};
                background: transparent;
            }}
            QCheckBox::indicator:checked {{
                background-color: {PALETTE_ROSE};
                border: 1px solid {PALETTE_ROSE};
            }}
        """,
        "editor_title": f"{FONT_STYLE_BASE} color: {tokens.orange_accent}; background: transparent; border: none;",
        "editor_err": f"{FONT_STYLE_BASE} color: {tokens.rose_accent}; background: transparent; border: none;",
        "count_lbl": (
            f"{FONT_STYLE_BASE} color: {tokens.count_fg}; background: {tokens.count_bg}; "
            f"border: {tokens.count_border}; border-radius: 5px; padding: 2px 8px;"
        ),
        "header_title": f"{FONT_STYLE_BASE} color: {tokens.text_fg}; background: transparent; border: none;",
        "cat_hdr_lbl": f"{FONT_STYLE_BASE} color: {tokens.sub_fg}; background: transparent; border: none;",
        "cat_info_lbl": f"{FONT_STYLE_BASE} color: {tokens.sub_fg}; background: transparent; border: none;",
        "close_icon_btn": f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: transparent;
                color: {tokens.sub_fg};
                border: none;
                outline: none;
                border-radius: 6px;
            }}
            QPushButton:hover {{
                background-color: {tokens.close_hv_bg};
                color: {tokens.rose_accent};
            }}
        """,
        "def_browser_combo": f"""
            QComboBox {{
                {FONT_STYLE_BASE}
                background-color: {tokens.ctrl_bg};
                color: {tokens.text_fg};
                border: none;
                outline: none;
                border-radius: 6px;
                padding: 3px 9px;
                min-width: 92px;
            }}
            QComboBox:hover {{
                background-color: {tokens.ctrl_hover};
            }}
            QComboBox::drop-down {{
                border: none;
            }}
            QComboBox QAbstractItemView {{
                background-color: {tokens.combo_popup_bg};
                color: {tokens.combo_popup_fg};
                border: {tokens.combo_popup_border};
                selection-background-color: rgba(244, 63, 94, 42);
                selection-color: {tokens.rose_accent};
                outline: none;
            }}
        """,
        "search_input": f"""
            QLineEdit {{
                {FONT_STYLE_BASE}
                background-color: {tokens.ctrl_bg};
                color: {tokens.text_fg};
                selection-background-color: {PALETTE_ROSE};
                selection-color: #FFFFFF;
                border: none;
                outline: none;
                border-radius: 7px;
                padding: 6px 10px;
            }}
            QLineEdit:focus {{
                background-color: {tokens.ctrl_hover};
                border: none;
                outline: none;
            }}
        """,
        "list_widget": f"""
            QListWidget {{
                background-color: transparent;
                border: none;
                outline: none;
            }}
            QListWidget::item {{
                background-color: transparent;
                border: none;
                padding: 0px;
            }}
            QScrollBar:vertical {{
                width: 5px;
                background: transparent;
            }}
            QScrollBar::handle:vertical {{
                background: {tokens.scroll_col};
                border-radius: 2px;
                min-height: 24px;
            }}
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
                height: 0px;
            }}
        """,
        "subtle_btn": f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {tokens.ctrl_bg};
                color: {tokens.text_fg};
                border: none;
                outline: none;
                border-radius: 6px;
                padding: 4px 10px;
            }}
            QPushButton:hover {{
                background-color: {tokens.ctrl_hover};
                color: {tokens.rose_accent};
            }}
            QPushButton:disabled {{
                color: {tokens.disabled_fg};
            }}
        """,
        "primary_rose_btn": f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {PALETTE_ROSE};
                color: #FFFFFF;
                border: none;
                outline: none;
                border-radius: 6px;
                padding: 4px 14px;
            }}
            QPushButton:hover {{
                background-color: {PALETTE_ROSE_DEEP};
            }}
        """,
        "add_site_btn": f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {tokens.rose_btn_bg};
                color: {tokens.rose_accent};
                border: none;
                outline: none;
                border-radius: 6px;
                padding: 5px 12px;
            }}
            QPushButton:hover {{
                background-color: {tokens.rose_btn_hv};
            }}
            QPushButton:disabled {{
                color: {tokens.disabled_fg};
            }}
        """,
        "open_all_btn": f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: {tokens.orange_bg};
                color: {tokens.orange_accent};
                border: none;
                outline: none;
                border-radius: 6px;
                padding: 5px 14px;
            }}
            QPushButton:hover {{
                background-color: {tokens.orange_hv};
            }}
            QPushButton:disabled {{
                color: {tokens.disabled_fg};
            }}
        """,
    }
````

---

### 107. `Z-Modules\news\app\tray.py`

* **文件名**：`tray.py`
* **相对路径**：`Z-Modules\news\app\tray.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\news\app\tray.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：70 行

````python
# -*- coding: utf-8 -*-
"""
System tray controller with quick launch, reload and safe shutdown.
"""

from .constants import PORT, SCRIPT_DIR, cleanup_mutex
from .launcher import open_folder_in_explorer, spawn_background_self
from .qt_compat import (
    QApplication,
    QMenu,
    QSystemTrayIcon,
    TRAY_TRIGGER,
    make_ui_font,
    resolve_tray_icon,
)
from .theme import build_tray_menu_css


class NewsTrayController:
    def __init__(self, app: QApplication, popup, http_ctrl):
        self.app = app
        self.popup = popup
        self.http_ctrl = http_ctrl

        self.tray = QSystemTrayIcon(resolve_tray_icon(), self.app)
        self.tray.setToolTip(f"Raymond News Manager (端口 {PORT})")

        self.menu = QMenu()
        self.menu.setFont(make_ui_font(9, bold=False))
        self.menu.setStyleSheet(build_tray_menu_css())

        act_show = self.menu.addAction("打开新闻管理面板")
        act_open_tech = self.menu.addAction("打开 Tech 全部新闻")
        act_setting = self.menu.addAction("Setting (透明度/浏览器)")
        self.menu.addSeparator()
        act_dir = self.menu.addAction("打开 news 文件夹")
        act_reload = self.menu.addAction("重载新闻管理服务")
        act_exit = self.menu.addAction("退出新闻管理服务")

        act_show.triggered.connect(lambda _=False: self.popup.show_panel())
        act_open_tech.triggered.connect(lambda _=False: self.popup.open_category_and_toast("tech"))
        act_setting.triggered.connect(lambda _=False: self.popup.open_with_setting())
        act_dir.triggered.connect(lambda _=False: open_folder_in_explorer(SCRIPT_DIR))
        act_reload.triggered.connect(self.reload_service)
        act_exit.triggered.connect(self.exit_service)

        self.tray.setContextMenu(self.menu)
        self.tray.activated.connect(self.on_tray_activated)
        self.tray.show()

    def on_tray_activated(self, reason):
        if reason == TRAY_TRIGGER:
            self.popup.show_panel()

    def _shutdown_resources(self):
        self.popup.flush_ui_config()
        if self.http_ctrl is not None:
            self.http_ctrl.stop(timeout=1.0)
        cleanup_mutex()

    def reload_service(self):
        self._shutdown_resources()
        spawn_background_self()
        self.tray.hide()
        self.app.quit()

    def exit_service(self):
        self._shutdown_resources()
        self.tray.hide()
        self.app.quit()
````

---

### 108. `Z-Modules\news\app\widgets.py`

* **文件名**：`widgets.py`
* **相对路径**：`Z-Modules\news\app\widgets.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\news\app\widgets.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：406 行

````python
# -*- coding: utf-8 -*-
"""
Reusable UI widgets: ElidedLabel, CategoryRowWidget and SiteRowWidget.
"""

from .constants import (
    FONT_STYLE_BASE,
    PALETTE_BLACK,
    PALETTE_BLACK_SUB,
    PALETTE_ORANGE,
    PALETTE_ORANGE_LIGHT,
    PALETTE_ROSE,
    PALETTE_ROSE_DEEP,
    PALETTE_ROSE_LIGHT,
)
from .qt_compat import (
    ALIGN_CENTER,
    ALIGN_LEFT_VCENTER,
    CURSOR_POINTER,
    ELIDE_RIGHT,
    KEEP_ASPECT,
    QHBoxLayout,
    QFont,
    QFontMetrics,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
    SIZE_IGNORED,
    SIZE_PREFERRED,
    SMOOTH_TRANSFORM,
    Signal,
    WA_STYLED_BG,
    make_fallback_badge_icon,
    make_ui_font,
    resolve_icon_pixmap,
)


class ElidedLabel(QLabel):
    def __init__(self, text: str = "", parent=None):
        super().__init__(parent)
        self._full_text = ""
        self.setSizePolicy(SIZE_IGNORED, SIZE_PREFERRED)
        self.setMinimumWidth(0)
        self.setAlignment(ALIGN_LEFT_VCENTER)
        self.setText(text)

    def setText(self, text: str):
        self._full_text = str(text or "")
        self._refresh_elide()

    def fullText(self) -> str:
        return self._full_text

    def setFont(self, font: QFont):
        super().setFont(font)
        if hasattr(self, "_full_text"):
            self._refresh_elide()

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self._refresh_elide()

    def _refresh_elide(self):
        w = self.width()
        if w > 8 and self._full_text:
            fm = QFontMetrics(self.font())
            super().setText(fm.elidedText(self._full_text, ELIDE_RIGHT, w))
        else:
            super().setText(self._full_text)


class CategoryRowWidget(QWidget):
    def __init__(self, cat: dict, is_dark: bool = True, selected: bool = False, parent=None):
        super().__init__(parent)
        self.cat_id = cat["id"]
        self.is_selected = selected
        self.is_dark = is_dark
        self.has_error = bool(cat.get("_load_error"))

        self.setObjectName("catRow")
        self.setFixedHeight(44)
        self.setAttribute(WA_STYLED_BG, True)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(8, 4, 8, 4)
        layout.setSpacing(8)

        self.icon_lbl = QLabel(self)
        self.icon_lbl.setFixedSize(22, 22)
        self.icon_lbl.setAlignment(ALIGN_CENTER)
        layout.addWidget(self.icon_lbl)

        text_box = QVBoxLayout()
        text_box.setContentsMargins(0, 0, 0, 0)
        text_box.setSpacing(1)

        self.name_lbl = ElidedLabel("", self)
        self.name_lbl.setFont(make_ui_font(8.5, bold=True))

        self.sub_lbl = ElidedLabel("", self)
        self.sub_lbl.setFont(make_ui_font(7.5, bold=False))

        text_box.addWidget(self.name_lbl)
        text_box.addWidget(self.sub_lbl)
        layout.addLayout(text_box, 1)

        self.update_content(cat)
        self.update_style(selected, is_dark)

    def update_content(self, cat: dict):
        self.has_error = bool(cat.get("_load_error"))
        pm = resolve_icon_pixmap(cat.get("icon", ""), cat["id"])
        if not pm.isNull():
            self.icon_lbl.setPixmap(pm.scaled(22, 22, KEEP_ASPECT, SMOOTH_TRANSFORM))
        else:
            self.icon_lbl.setPixmap(make_fallback_badge_icon(cat["id"][:1].upper(), 22).pixmap(22, 22))

        self.name_lbl.setText(cat["name"])
        if self.has_error:
            self.sub_lbl.setText(f"{cat['id']} · JSON错误")
        else:
            total = len(cat.get("sites", []))
            enabled_cnt = sum(1 for s in cat.get("sites", []) if s.get("enabled", True))
            self.sub_lbl.setText(f"{cat['id']} · {enabled_cnt}/{total}")
        self.setToolTip(cat.get("_load_error") or f"{cat['name']} ({cat['id']})")

    def update_style(self, selected: bool, is_dark: bool):
        self.is_selected = selected
        self.is_dark = is_dark
        if not is_dark:
            if selected:
                bg = "rgba(225, 29, 72, 22)"
                hv = "rgba(225, 29, 72, 34)"
                fg = PALETTE_ROSE_DEEP
                sub = PALETTE_ROSE
            else:
                bg = "transparent"
                hv = "rgba(24, 24, 27, 14)"
                fg = PALETTE_BLACK
                sub = PALETTE_ROSE if self.has_error else PALETTE_BLACK_SUB
        else:
            if selected:
                bg = "rgba(244, 63, 94, 38)"
                hv = "rgba(244, 63, 94, 54)"
                fg = "#FFE4E6"
                sub = PALETTE_ROSE_LIGHT
            else:
                bg = "transparent"
                hv = "rgba(255, 255, 255, 22)"
                fg = "#F4F4F5"
                sub = PALETTE_ROSE_LIGHT if self.has_error else "#A1A1AA"

        self.setStyleSheet(f"""
            QWidget#catRow {{
                background-color: {bg};
                border: none;
                border-radius: 7px;
            }}
            QWidget#catRow:hover {{
                background-color: {hv};
                border: none;
            }}
        """)
        self.name_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {fg}; background: transparent; border: none;")
        self.sub_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {sub}; background: transparent; border: none;")


class SiteRowWidget(QWidget):
    toggle_clicked = Signal(int)
    move_up_clicked = Signal(int)
    move_down_clicked = Signal(int)
    open_clicked = Signal(int)
    edit_clicked = Signal(int)
    delete_clicked = Signal(int)

    def __init__(
        self,
        display_idx: int,
        real_idx: int,
        site: dict,
        can_move_up: bool,
        can_move_down: bool,
        is_dark: bool = True,
        parent=None,
    ):
        super().__init__(parent)
        self.real_idx = real_idx
        self.is_enabled = bool(site.get("enabled", True))
        self.is_selected = False
        self.is_dark = is_dark

        self.setObjectName("siteRow")
        self.setFixedHeight(46)
        self.setAttribute(WA_STYLED_BG, True)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(6, 3, 4, 3)
        layout.setSpacing(5)

        self.index_lbl = QLabel(f"{display_idx:02d}", self)
        self.index_lbl.setFixedWidth(22)
        self.index_lbl.setFont(make_ui_font(8.5, bold=True))
        self.index_lbl.setAlignment(ALIGN_CENTER)
        layout.addWidget(self.index_lbl)

        self.toggle_btn = QPushButton("●" if self.is_enabled else "○", self)
        self.toggle_btn.setFixedSize(24, 24)
        self.toggle_btn.setCursor(CURSOR_POINTER)
        self.toggle_btn.setFont(make_ui_font(10, bold=True))
        self.toggle_btn.setToolTip("点击停用此网站" if self.is_enabled else "点击启用此网站")
        self.toggle_btn.clicked.connect(lambda _=False: self.toggle_clicked.emit(self.real_idx))
        layout.addWidget(self.toggle_btn)

        text_box = QVBoxLayout()
        text_box.setContentsMargins(0, 0, 0, 0)
        text_box.setSpacing(1)

        title_txt = site.get("name", "")
        if not self.is_enabled:
            title_txt = f"[停用] {title_txt}"
        self.title_lbl = ElidedLabel(title_txt, self)
        self.title_lbl.setFont(make_ui_font(8.5, bold=True))

        note = site.get("note", "").strip()
        sub_txt = f"{site.get('url', '')}  ·  {note}" if note else site.get("url", "")
        self.url_lbl = ElidedLabel(sub_txt, self)
        self.url_lbl.setFont(make_ui_font(7.5, bold=False))

        tip_lines = [site.get("name", ""), site.get("url", "")]
        if note:
            tip_lines.append(f"备注: {note}")
        self.setToolTip("\n".join(tip_lines))

        text_box.addWidget(self.title_lbl)
        text_box.addWidget(self.url_lbl)
        layout.addLayout(text_box, 1)

        self.up_btn = QPushButton("↑", self)
        self.up_btn.setFixedSize(24, 26)
        self.up_btn.setCursor(CURSOR_POINTER)
        self.up_btn.setFont(make_ui_font(9, bold=True))
        self.up_btn.setEnabled(can_move_up)
        self.up_btn.setToolTip("上移（调整标签页顺序）")
        self.up_btn.clicked.connect(lambda _=False: self.move_up_clicked.emit(self.real_idx))
        layout.addWidget(self.up_btn)

        self.down_btn = QPushButton("↓", self)
        self.down_btn.setFixedSize(24, 26)
        self.down_btn.setCursor(CURSOR_POINTER)
        self.down_btn.setFont(make_ui_font(9, bold=True))
        self.down_btn.setEnabled(can_move_down)
        self.down_btn.setToolTip("下移（调整标签页顺序）")
        self.down_btn.clicked.connect(lambda _=False: self.move_down_clicked.emit(self.real_idx))
        layout.addWidget(self.down_btn)

        self.open_btn = QPushButton("↗", self)
        self.open_btn.setFixedSize(28, 28)
        self.open_btn.setCursor(CURSOR_POINTER)
        self.open_btn.setFont(make_ui_font(11, bold=True))
        self.open_btn.setToolTip("在浏览器新窗口打开此网站")
        self.open_btn.clicked.connect(lambda _=False: self.open_clicked.emit(self.real_idx))
        layout.addWidget(self.open_btn)

        self.edit_btn = QPushButton("✎", self)
        self.edit_btn.setFixedSize(28, 28)
        self.edit_btn.setCursor(CURSOR_POINTER)
        self.edit_btn.setFont(make_ui_font(10, bold=True))
        self.edit_btn.setToolTip("编辑此网站信息")
        self.edit_btn.clicked.connect(lambda _=False: self.edit_clicked.emit(self.real_idx))
        layout.addWidget(self.edit_btn)

        self.del_btn = QPushButton("×", self)
        self.del_btn.setFixedSize(28, 28)
        self.del_btn.setCursor(CURSOR_POINTER)
        self.del_btn.setFont(make_ui_font(14, bold=True))
        self.del_btn.setToolTip("删除此网站")
        self.del_btn.clicked.connect(lambda _=False: self.delete_clicked.emit(self.real_idx))
        layout.addWidget(self.del_btn)

        self.update_style(False, is_dark)

    def update_style(self, selected: bool, is_dark: bool):
        self.is_selected = selected
        self.is_dark = is_dark

        if not is_dark:
            if selected:
                bg = "rgba(225, 29, 72, 22)"
                hv = "rgba(225, 29, 72, 34)"
                idx_col = PALETTE_ROSE
                title_col = PALETTE_ROSE_DEEP
                url_col = PALETTE_ROSE
            elif not self.is_enabled:
                bg = "transparent"
                hv = "rgba(24, 24, 27, 10)"
                idx_col = "#A1A1AA"
                title_col = "#71717A"
                url_col = "#A1A1AA"
            else:
                bg = "transparent"
                hv = "rgba(24, 24, 27, 14)"
                idx_col = PALETTE_BLACK_SUB
                title_col = PALETTE_BLACK
                url_col = PALETTE_BLACK_SUB

            toggle_col = PALETTE_ORANGE if self.is_enabled else "#A1A1AA"
            btn_fg = PALETTE_BLACK_SUB
            btn_dis = "#D4D4D8"
            act_hv_bg = "rgba(194, 65, 12, 26)"
            act_hv_fg = PALETTE_ORANGE
            cls_hv_bg = "rgba(225, 29, 72, 26)"
            cls_hv_fg = PALETTE_ROSE
        else:
            if selected:
                bg = "rgba(244, 63, 94, 38)"
                hv = "rgba(244, 63, 94, 54)"
                idx_col = PALETTE_ROSE_LIGHT
                title_col = "#FFE4E6"
                url_col = PALETTE_ROSE_LIGHT
            elif not self.is_enabled:
                bg = "transparent"
                hv = "rgba(255, 255, 255, 14)"
                idx_col = "#71717A"
                title_col = "#71717A"
                url_col = "#71717A"
            else:
                bg = "transparent"
                hv = "rgba(255, 255, 255, 22)"
                idx_col = "#A1A1AA"
                title_col = "#F4F4F5"
                url_col = "#A1A1AA"

            toggle_col = PALETTE_ORANGE_LIGHT if self.is_enabled else "#71717A"
            btn_fg = "#A1A1AA"
            btn_dis = "rgba(255, 255, 255, 42)"
            act_hv_bg = "rgba(251, 146, 60, 38)"
            act_hv_fg = PALETTE_ORANGE_LIGHT
            cls_hv_bg = "rgba(244, 63, 94, 38)"
            cls_hv_fg = PALETTE_ROSE_LIGHT

        self.setStyleSheet(f"""
            QWidget#siteRow {{
                background-color: {bg};
                border: none;
                border-radius: 7px;
            }}
            QWidget#siteRow:hover {{
                background-color: {hv};
                border: none;
            }}
        """)
        self.index_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {idx_col}; background: transparent; border: none;")
        self.title_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {title_col}; background: transparent; border: none;")
        self.url_lbl.setStyleSheet(f"{FONT_STYLE_BASE} color: {url_col}; background: transparent; border: none;")

        self.toggle_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: transparent;
                color: {toggle_col};
                border: none;
                outline: none;
                border-radius: 6px;
            }}
            QPushButton:hover {{
                background-color: {act_hv_bg};
            }}
        """)

        normal_btn_css = f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: transparent;
                color: {btn_fg};
                border: none;
                outline: none;
                border-radius: 6px;
            }}
            QPushButton:hover {{
                background-color: {act_hv_bg};
                color: {act_hv_fg};
            }}
            QPushButton:disabled {{
                color: {btn_dis};
                background-color: transparent;
            }}
        """
        for b in (self.up_btn, self.down_btn, self.open_btn, self.edit_btn):
            b.setStyleSheet(normal_btn_css)

        self.del_btn.setStyleSheet(f"""
            QPushButton {{
                {FONT_STYLE_BASE}
                background-color: transparent;
                color: {btn_fg};
                border: none;
                outline: none;
                border-radius: 6px;
            }}
            QPushButton:hover {{
                background-color: {cls_hv_bg};
                color: {cls_hv_fg};
            }}
        """)
````

---

### 109. `Z-Modules\news\tech\sites.json`

* **文件名**：`sites.json`
* **相对路径**：`Z-Modules\news\tech\sites.json`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\news\tech\sites.json`
* **文件类型**：JSON 配置文件 (`.json`)
* **代码行数**：75 行

````json
{
  "id": "tech",
  "name": "Tech 新闻",
  "icon": "news-tech.png",
  "description": "科技、AI、开源与创投资讯聚合",
  "browser": "chrome",
  "sites": [
    {
      "name": "NewsNow | 关注",
      "url": "https://newsnow.busiyi.world/c/focus",
      "enabled": true,
      "note": "聚合热点关注"
    },
    {
      "name": "Hacker News 中文摘要",
      "url": "https://zeli.app/zh",
      "enabled": true,
      "note": "每日 AI / HN 中文摘要"
    },
    {
      "name": "tophub.today",
      "url": "https://tophub.today/c/all?&p=1",
      "enabled": true,
      "note": "相当全"
    },
    {
      "name": "Buzzing",
      "url": "https://www.buzzing.cc/#hn",
      "enabled": true,
      "note": "外网信息中文解读"
    },
    {
      "name": "Daily Papers - Hugging Face",
      "url": "https://huggingface.co/papers",
      "enabled": true,
      "note": "每日热门 AI 论文"
    },
    {
      "name": "Hacker News",
      "url": "https://news.ycombinator.com",
      "enabled": true,
      "note": "HN 英文原站"
    },
    {
      "name": "Product Hunt",
      "url": "https://www.producthunt.com",
      "enabled": true,
      "note": "新产品发布榜单"
    },
    {
      "name": "GitHub Trending (Daily)",
      "url": "https://github.com/trending?since=daily",
      "enabled": true,
      "note": "GitHub 每日趋势仓库"
    },
    {
      "name": "Artificial Analysis",
      "url": "https://artificialanalysis.ai",
      "enabled": true,
      "note": "AI 模型与 API 性能评测"
    },
    {
      "name": "crunch news - Google Search",
      "url": "https://www.google.com/search?q=crunch+news",
      "enabled": true,
      "note": "已清理截断的搜索附加参数"
    },
    {
      "name": "Crunchbase News",
      "url": "https://news.crunchbase.com/page/1/",
      "enabled": true,
      "note": "创投与初创公司资讯"
    }
  ]
}
````

---

### 110. `Z-Modules\paste-image\paste_image_config.json`

* **文件名**：`paste_image_config.json`
* **相对路径**：`Z-Modules\paste-image\paste_image_config.json`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\paste-image\paste_image_config.json`
* **文件类型**：JSON 配置文件 (`.json`)
* **代码行数**：9 行

````json
{
  "transparency": 15,
  "png_compress_level": 1,
  "raw_png_passthrough": true,
  "default_name_prefix": "paste_",
  "show_preview": true,
  "auto_trim_working_set": true,
  "last_save_dir": ""
}
````

---

### 111. `Z-Modules\paste-image\paste_image_core.py`

* **文件名**：`paste_image_core.py`
* **相对路径**：`Z-Modules\paste-image\paste_image_core.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\paste-image\paste_image_core.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：921 行

````python
# -*- coding: utf-8 -*-
"""
Core clipboard image extraction, lossless PNG conversion/passthrough,
native Windows Save dialog, shell notification and memory trimming.
Only standard library + Win32 ctypes are loaded at module import time.
Pillow is lazy-imported strictly when converting non-PNG formats or decoding exotic DIBs.
"""

from __future__ import annotations

import ctypes
from ctypes import wintypes
import datetime
import gc
import io
import json
import os
from pathlib import Path
import re
import shutil
import struct
import threading
import urllib.request
import zlib

# ------------------------------------------------------------------------------
# Paths & Constants
# ------------------------------------------------------------------------------
SCRIPT_DIR = Path(__file__).resolve().parent
CONFIG_FILE = SCRIPT_DIR / "paste_image_config.json"
NOTIFICATION_PORT = 15057

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"

IMAGE_EXTENSIONS = {
    ".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif",
    ".jfif", ".tif", ".tiff", ".ico", ".avif",
}

RESERVED_WIN_NAMES = {
    "con", "prn", "aux", "nul",
    *(f"com{i}" for i in range(1, 10)),
    *(f"lpt{i}" for i in range(1, 10)),
}

INVALID_FILENAME_RE = re.compile(r'[\\/:*?"<>|\x00-\x1f]')

CF_BITMAP = 2
CF_DIB = 8
CF_HDROP = 15
CF_DIBV5 = 17

BI_RGB = 0
BI_BITFIELDS = 3
BI_ALPHABITFIELDS = 6

OFN_OVERWRITEPROMPT = 0x00000002
OFN_NOCHANGEDIR = 0x00000008
OFN_PATHMUSTEXIST = 0x00000800
OFN_EXPLORER = 0x00080000

SHCNE_CREATE = 0x00000002
SHCNE_UPDATEDIR = 0x00001000
SHCNF_PATHW = 0x0005

DEFAULT_CONFIG = {
    "transparency": 15,
    "png_compress_level": 1,
    "raw_png_passthrough": True,
    "default_name_prefix": "paste_",
    "show_preview": True,
    "auto_trim_working_set": True,
    "last_save_dir": "",
}

# ------------------------------------------------------------------------------
# Win32 API Declarations (64-bit pointer-safe)
# ------------------------------------------------------------------------------
kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
user32 = ctypes.WinDLL("user32", use_last_error=True)
gdi32 = ctypes.WinDLL("gdi32", use_last_error=True)
shell32 = ctypes.WinDLL("shell32", use_last_error=True)
ole32 = ctypes.WinDLL("ole32", use_last_error=True)
comdlg32 = ctypes.WinDLL("comdlg32", use_last_error=True)


class GUID(ctypes.Structure):
    _fields_ = [
        ("Data1", wintypes.DWORD),
        ("Data2", wintypes.WORD),
        ("Data3", wintypes.WORD),
        ("Data4", ctypes.c_ubyte * 8),
    ]


class MONITORINFOEXW(ctypes.Structure):
    _fields_ = [
        ("cbSize", wintypes.DWORD),
        ("rcMonitor", wintypes.RECT),
        ("rcWork", wintypes.RECT),
        ("dwFlags", wintypes.DWORD),
        ("szDevice", wintypes.WCHAR * 32),
    ]


class BITMAP(ctypes.Structure):
    _fields_ = [
        ("bmType", wintypes.LONG),
        ("bmWidth", wintypes.LONG),
        ("bmHeight", wintypes.LONG),
        ("bmWidthBytes", wintypes.LONG),
        ("bmPlanes", wintypes.WORD),
        ("bmBitsPixel", wintypes.WORD),
        ("bmBits", wintypes.LPVOID),
    ]


class BITMAPINFOHEADER(ctypes.Structure):
    _fields_ = [
        ("biSize", wintypes.DWORD),
        ("biWidth", wintypes.LONG),
        ("biHeight", wintypes.LONG),
        ("biPlanes", wintypes.WORD),
        ("biBitCount", wintypes.WORD),
        ("biCompression", wintypes.DWORD),
        ("biSizeImage", wintypes.DWORD),
        ("biXPelsPerMeter", wintypes.LONG),
        ("biYPelsPerMeter", wintypes.LONG),
        ("biClrUsed", wintypes.DWORD),
        ("biClrImportant", wintypes.DWORD),
    ]


class OPENFILENAMEW(ctypes.Structure):
    _fields_ = [
        ("lStructSize", wintypes.DWORD),
        ("hwndOwner", wintypes.HWND),
        ("hInstance", wintypes.HINSTANCE),
        ("lpstrFilter", wintypes.LPWSTR),
        ("lpstrCustomFilter", wintypes.LPWSTR),
        ("nMaxCustFilter", wintypes.DWORD),
        ("nFilterIndex", wintypes.DWORD),
        ("lpstrFile", wintypes.LPWSTR),
        ("nMaxFile", wintypes.DWORD),
        ("lpstrFileTitle", wintypes.LPWSTR),
        ("nMaxFileTitle", wintypes.DWORD),
        ("lpstrInitialDir", wintypes.LPCWSTR),
        ("lpstrTitle", wintypes.LPCWSTR),
        ("Flags", wintypes.DWORD),
        ("nFileOffset", wintypes.WORD),
        ("nFileExtension", wintypes.WORD),
        ("lpstrDefExt", wintypes.LPCWSTR),
        ("lCustData", wintypes.LPARAM),
        ("lpfnHook", wintypes.LPVOID),
        ("lpTemplateName", wintypes.LPCWSTR),
        ("pvReserved", wintypes.LPVOID),
        ("dwReserved", wintypes.DWORD),
        ("FlagsEx", wintypes.DWORD),
    ]


kernel32.GlobalLock.argtypes = [wintypes.HGLOBAL]
kernel32.GlobalLock.restype = wintypes.LPVOID
kernel32.GlobalUnlock.argtypes = [wintypes.HGLOBAL]
kernel32.GlobalUnlock.restype = wintypes.BOOL
kernel32.GlobalSize.argtypes = [wintypes.HGLOBAL]
kernel32.GlobalSize.restype = ctypes.c_size_t
kernel32.GetCurrentProcess.argtypes = []
kernel32.GetCurrentProcess.restype = wintypes.HANDLE
kernel32.SetProcessWorkingSetSize.argtypes = [wintypes.HANDLE, ctypes.c_size_t, ctypes.c_size_t]
kernel32.SetProcessWorkingSetSize.restype = wintypes.BOOL

user32.OpenClipboard.argtypes = [wintypes.HWND]
user32.OpenClipboard.restype = wintypes.BOOL
user32.CloseClipboard.argtypes = []
user32.CloseClipboard.restype = wintypes.BOOL
user32.IsClipboardFormatAvailable.argtypes = [wintypes.UINT]
user32.IsClipboardFormatAvailable.restype = wintypes.BOOL
user32.GetClipboardData.argtypes = [wintypes.UINT]
user32.GetClipboardData.restype = wintypes.HANDLE
user32.RegisterClipboardFormatW.argtypes = [wintypes.LPCWSTR]
user32.RegisterClipboardFormatW.restype = wintypes.UINT
user32.GetDC.argtypes = [wintypes.HWND]
user32.GetDC.restype = wintypes.HDC
user32.ReleaseDC.argtypes = [wintypes.HWND, wintypes.HDC]
user32.ReleaseDC.restype = ctypes.c_int
user32.GetCursorPos.argtypes = [ctypes.POINTER(wintypes.POINT)]
user32.GetCursorPos.restype = wintypes.BOOL
user32.MonitorFromPoint.argtypes = [wintypes.POINT, wintypes.DWORD]
user32.MonitorFromPoint.restype = wintypes.HMONITOR
user32.GetMonitorInfoW.argtypes = [wintypes.HMONITOR, ctypes.POINTER(MONITORINFOEXW)]
user32.GetMonitorInfoW.restype = wintypes.BOOL
user32.CreateWindowExW.argtypes = [
    wintypes.DWORD, wintypes.LPCWSTR, wintypes.LPCWSTR, wintypes.DWORD,
    ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
    wintypes.HWND, wintypes.HMENU, wintypes.HINSTANCE, wintypes.LPVOID,
]
user32.CreateWindowExW.restype = wintypes.HWND
user32.DestroyWindow.argtypes = [wintypes.HWND]
user32.DestroyWindow.restype = wintypes.BOOL
user32.SetForegroundWindow.argtypes = [wintypes.HWND]
user32.SetForegroundWindow.restype = wintypes.BOOL

gdi32.GetObjectW.argtypes = [wintypes.HGDIOBJ, ctypes.c_int, wintypes.LPVOID]
gdi32.GetObjectW.restype = ctypes.c_int
gdi32.GetDIBits.argtypes = [
    wintypes.HDC, wintypes.HBITMAP, wintypes.UINT, wintypes.UINT,
    wintypes.LPVOID, wintypes.LPVOID, wintypes.UINT,
]
gdi32.GetDIBits.restype = ctypes.c_int

shell32.DragQueryFileW.argtypes = [wintypes.HANDLE, wintypes.UINT, wintypes.LPWSTR, wintypes.UINT]
shell32.DragQueryFileW.restype = wintypes.UINT
shell32.SHChangeNotify.argtypes = [ctypes.c_long, wintypes.UINT, wintypes.LPCWSTR, wintypes.LPCWSTR]
shell32.SHChangeNotify.restype = None
shell32.SHGetKnownFolderPath.argtypes = [
    ctypes.POINTER(GUID), wintypes.DWORD, wintypes.HANDLE, ctypes.POINTER(ctypes.c_void_p)
]
shell32.SHGetKnownFolderPath.restype = ctypes.HRESULT

ole32.CoTaskMemFree.argtypes = [wintypes.LPVOID]
ole32.CoTaskMemFree.restype = None

comdlg32.GetSaveFileNameW.argtypes = [ctypes.POINTER(OPENFILENAMEW)]
comdlg32.GetSaveFileNameW.restype = wintypes.BOOL

CF_PNG = user32.RegisterClipboardFormatW("PNG")

# FOLDERID_Desktop = {B4BFCC3A-DB2C-424C-B029-7FE99A87C641}
FOLDERID_DESKTOP = GUID(
    0xB4BFCC3A, 0xDB2C, 0x424C,
    (ctypes.c_ubyte * 8)(0xB0, 0x29, 0x7F, 0xE9, 0x9A, 0x87, 0xC6, 0x41),
)


# ------------------------------------------------------------------------------
# Config & System Helpers
# ------------------------------------------------------------------------------
def load_config() -> dict:
    cfg = dict(DEFAULT_CONFIG)
    if CONFIG_FILE.is_file():
        try:
            loaded = json.loads(CONFIG_FILE.read_text(encoding="utf-8-sig"))
            if isinstance(loaded, dict):
                cfg.update(loaded)
        except Exception:
            pass
    try:
        cfg["transparency"] = max(0, min(95, int(cfg.get("transparency", 15))))
    except Exception:
        cfg["transparency"] = 15
    try:
        cfg["png_compress_level"] = max(0, min(9, int(cfg.get("png_compress_level", 1))))
    except Exception:
        cfg["png_compress_level"] = 1
    cfg["raw_png_passthrough"] = bool(cfg.get("raw_png_passthrough", True))
    cfg["show_preview"] = bool(cfg.get("show_preview", True))
    cfg["auto_trim_working_set"] = bool(cfg.get("auto_trim_working_set", True))
    prefix = str(cfg.get("default_name_prefix", "paste_"))
    cfg["default_name_prefix"] = sanitize_stem(prefix) or "paste_"
    cfg["last_save_dir"] = str(cfg.get("last_save_dir", "") or "")
    return cfg


def save_config_key(key: str, value) -> None:
    try:
        cfg = load_config()
        cfg[key] = value
        tmp = CONFIG_FILE.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(cfg, indent=2, ensure_ascii=False), encoding="utf-8")
        os.replace(str(tmp), str(CONFIG_FILE))
    except Exception:
        pass


def send_toast(text: str, duration: int = 1800, tip_type: str = "info") -> None:
    def _worker():
        payload = json.dumps({
            "text": text,
            "duration": duration,
            "type": tip_type,
        }, ensure_ascii=False).encode("utf-8")
        req = urllib.request.Request(
            f"http://127.0.0.1:{NOTIFICATION_PORT}/toast",
            data=payload,
            headers={"Content-Type": "application/json; charset=utf-8"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=0.35):
                pass
        except Exception:
            pass

    threading.Thread(target=_worker, daemon=True).start()


def trim_working_set() -> None:
    """Ask Windows to trim idle resident pages back to the standby list."""
    try:
        gc.collect()
        kernel32.SetProcessWorkingSetSize(
            kernel32.GetCurrentProcess(),
            ctypes.c_size_t(-1),
            ctypes.c_size_t(-1),
        )
    except Exception:
        pass


def get_real_desktop_path() -> Path:
    p_path = ctypes.c_void_p()
    try:
        hr = shell32.SHGetKnownFolderPath(ctypes.byref(FOLDERID_DESKTOP), 0, None, ctypes.byref(p_path))
        if hr == 0 and p_path.value:
            val = ctypes.wstring_at(p_path.value)
            if val and Path(val).is_dir():
                return Path(val)
    except Exception:
        pass
    finally:
        if p_path.value:
            ole32.CoTaskMemFree(p_path)
    return Path.home() / "Desktop"


def resolve_valid_target_dir(raw_dir: str) -> tuple[Path, bool]:
    """Return (dir_path, used_desktop_fallback)."""
    cleaned = str(raw_dir or "").strip().strip('"')
    if cleaned:
        p = Path(cleaned)
        try:
            if p.is_dir():
                return p, False
        except OSError:
            pass
    return get_real_desktop_path(), True


def get_monitor_work_area(anchor_x: int = 0, anchor_y: int = 0) -> tuple[int, int, tuple[int, int, int, int]]:
    if anchor_x == 0 and anchor_y == 0:
        pt = wintypes.POINT()
        if user32.GetCursorPos(ctypes.byref(pt)):
            anchor_x, anchor_y = pt.x, pt.y
    pt = wintypes.POINT(int(anchor_x), int(anchor_y))
    hmon = user32.MonitorFromPoint(pt, 2)
    mi = MONITORINFOEXW()
    mi.cbSize = ctypes.sizeof(MONITORINFOEXW)
    if user32.GetMonitorInfoW(hmon, ctypes.byref(mi)):
        return (
            anchor_x,
            anchor_y,
            (mi.rcWork.left, mi.rcWork.top, mi.rcWork.right, mi.rcWork.bottom),
        )
    return anchor_x, anchor_y, (0, 0, 1920, 1080)


def notify_shell_created(file_path: Path) -> None:
    try:
        shell32.SHChangeNotify(SHCNE_CREATE, SHCNF_PATHW, str(file_path), None)
    except Exception:
        pass


def notify_shell_dir_updated(dir_path: Path) -> None:
    try:
        shell32.SHChangeNotify(SHCNE_UPDATEDIR, SHCNF_PATHW, str(dir_path), None)
    except Exception:
        pass


# ------------------------------------------------------------------------------
# Filename Helpers & Atomic Write
# ------------------------------------------------------------------------------
def make_default_stem(prefix: str = "paste_") -> str:
    ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"{prefix}{ts}"


def sanitize_stem(raw_name: str) -> str:
    name = str(raw_name or "").strip()
    if name.lower().endswith(".png"):
        name = name[:-4]
    name = INVALID_FILENAME_RE.sub("_", name).strip(" .")
    return name


def validate_stem(raw_name: str) -> tuple[str, str]:
    """Return (clean_stem, error_message). Empty error means valid."""
    text = str(raw_name or "").strip()
    if text.lower().endswith(".png"):
        text = text[:-4].strip()
    if not text:
        return "", "文件名不能为空"
    if INVALID_FILENAME_RE.search(text):
        return "", r'不能包含 \ / : * ? " < > |'
    clean = text.rstrip(" .")
    if not clean:
        return "", "文件名不能全为点或空格"
    if clean.lower() in RESERVED_WIN_NAMES:
        return "", f"'{clean}' 是 Windows 保留名称"
    return clean, ""


def make_unique_path(target_dir: Path, stem: str, ext: str = ".png") -> Path:
    safe_stem = sanitize_stem(stem) or make_default_stem()
    if not ext.startswith("."):
        ext = "." + ext
    candidate = target_dir / f"{safe_stem}{ext}"
    if not candidate.exists():
        return candidate
    idx = 1
    while True:
        candidate = target_dir / f"{safe_stem}_{idx}{ext}"
        if not candidate.exists():
            return candidate
        idx += 1


def atomic_write_bytes(dest: Path, data: bytes) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.parent / f".{dest.name}.{os.getpid()}.tmp"
    try:
        with open(tmp, "wb") as f:
            f.write(data)
            f.flush()
        os.replace(str(tmp), str(dest))
    except Exception:
        try:
            if tmp.exists():
                tmp.unlink()
        except OSError:
            pass
        raise


def copy_file_atomic(src: Path, dest: Path) -> bool:
    """Lossless byte-exact copy. Returns False if src and dest are identical."""
    try:
        if os.path.normcase(os.path.abspath(str(src))) == os.path.normcase(os.path.abspath(str(dest))):
            return False
    except OSError:
        pass
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.parent / f".{dest.name}.{os.getpid()}.tmp"
    try:
        shutil.copy2(str(src), str(tmp))
        os.replace(str(tmp), str(dest))
        return True
    except Exception:
        try:
            if tmp.exists():
                tmp.unlink()
        except OSError:
            pass
        raise


# ------------------------------------------------------------------------------
# Pure-Python Lossless PNG Encoder & DIB/BMP Decoders
# ------------------------------------------------------------------------------
def _png_chunk(chunk_type: bytes, data: bytes) -> bytes:
    crc = zlib.crc32(chunk_type)
    crc = zlib.crc32(data, crc) & 0xFFFFFFFF
    return struct.pack(">I", len(data)) + chunk_type + data + struct.pack(">I", crc)


def get_png_dimensions(png_bytes: bytes) -> tuple[int, int]:
    if len(png_bytes) >= 24 and png_bytes[:8] == PNG_SIGNATURE and png_bytes[12:16] == b"IHDR":
        return struct.unpack(">II", png_bytes[16:24])
    return 0, 0


def _encode_png_raw(width: int, height: int, scanlines: bytes, color_type: int, compress_level: int) -> bytes:
    ihdr = struct.pack(">IIBBBBB", width, height, 8, color_type, 0, 0, 0)
    compressed = zlib.compress(scanlines, level=max(0, min(9, int(compress_level))))
    return PNG_SIGNATURE + _png_chunk(b"IHDR", ihdr) + _png_chunk(b"IDAT", compressed) + _png_chunk(b"IEND", b"")


def _dib_to_png_stdlib(dib_bytes: bytes, compress_level: int) -> tuple[bytes, int, int] | None:
    """
    Fast pure-Python lossless encoder for 24-bit/32-bit BI_RGB and standard 32-bit BI_BITFIELDS DIBs.
    Uses C-level slice assignment in bytearray so even 4K screenshots encode quickly.
    """
    if len(dib_bytes) < 40:
        return None
    bi_size, width, raw_height, _planes, bit_count, compression = struct.unpack_from("<IiiHHI", dib_bytes, 0)
    clr_used = struct.unpack_from("<I", dib_bytes, 32)[0]
    if bi_size < 40 or width <= 0 or raw_height == 0:
        return None

    top_down = raw_height < 0
    height = abs(raw_height)

    # Validate mask layout for BI_BITFIELDS
    if compression == BI_RGB:
        palette_bytes = (clr_used * 4) if clr_used > 0 else 0
        if bit_count <= 8:
            return None
        pixel_offset = bi_size + palette_bytes
    elif compression in (BI_BITFIELDS, BI_ALPHABITFIELDS) and bit_count == 32:
        if bi_size == 40:
            mask_count = 4 if compression == BI_ALPHABITFIELDS else 3
            if len(dib_bytes) < 40 + mask_count * 4:
                return None
            r_mask, g_mask, b_mask = struct.unpack_from("<III", dib_bytes, 40)
            a_mask = struct.unpack_from("<I", dib_bytes, 52)[0] if mask_count == 4 else 0
            pixel_offset = 40 + mask_count * 4 + (clr_used * 4 if clr_used > 0 else 0)
        elif bi_size >= 56:
            r_mask, g_mask, b_mask, a_mask = struct.unpack_from("<IIII", dib_bytes, 40)
            pixel_offset = bi_size + (clr_used * 4 if clr_used > 0 else 0)
        else:
            return None
        # Only fast-path standard BGRA/BGRX channel order
        if (r_mask, g_mask, b_mask) != (0x00FF0000, 0x0000FF00, 0x000000FF) or a_mask not in (0, 0xFF000000):
            return None
    else:
        return None

    if bit_count not in (24, 32):
        return None

    row_stride = ((width * bit_count + 31) // 32) * 4
    expected_pixels = row_stride * height
    if bi_size >= 124 and len(dib_bytes) >= 120:
        prof_data, prof_size = struct.unpack_from("<II", dib_bytes, 112)
        if prof_data == pixel_offset and prof_size > 0:
            if pixel_offset + prof_size + expected_pixels <= len(dib_bytes):
                pixel_offset += prof_size

    if pixel_offset + expected_pixels > len(dib_bytes):
        return None

    mv = memoryview(dib_bytes)
    row_indices = range(height) if top_down else range(height - 1, -1, -1)

    if bit_count == 24:
        row_px_bytes = width * 3
        scanline_len = 1 + row_px_bytes
        out = bytearray(scanline_len * height)
        for dst_y, src_y in enumerate(row_indices):
            s_off = pixel_offset + src_y * row_stride
            d_off = dst_y * scanline_len
            row_view = mv[s_off : s_off + row_px_bytes]
            out[d_off] = 0
            out[d_off + 1 : d_off + scanline_len : 3] = row_view[2::3]
            out[d_off + 2 : d_off + scanline_len : 3] = row_view[1::3]
            out[d_off + 3 : d_off + scanline_len : 3] = row_view[0::3]
        png_bytes = _encode_png_raw(width, height, bytes(out), color_type=2, compress_level=compress_level)
        return png_bytes, width, height

    # 32-bit BGRA: check if all alpha bytes are zero (common Win32 opaque screenshot quirk)
    has_alpha = False
    if compression == BI_RGB or (compression == BI_BITFIELDS and a_mask == 0xFF000000) or compression == BI_ALPHABITFIELDS:
        zero_row = b"\x00" * width
        row_px_bytes = width * 4
        for src_y in row_indices:
            s_off = pixel_offset + src_y * row_stride
            if bytes(mv[s_off + 3 : s_off + row_px_bytes : 4]) != zero_row:
                has_alpha = True
                break

    row_px_bytes = width * 4
    if has_alpha:
        scanline_len = 1 + width * 4
        out = bytearray(scanline_len * height)
        for dst_y, src_y in enumerate(row_indices):
            s_off = pixel_offset + src_y * row_stride
            d_off = dst_y * scanline_len
            row_view = mv[s_off : s_off + row_px_bytes]
            out[d_off] = 0
            out[d_off + 1 : d_off + scanline_len : 4] = row_view[2::4]
            out[d_off + 2 : d_off + scanline_len : 4] = row_view[1::4]
            out[d_off + 3 : d_off + scanline_len : 4] = row_view[0::4]
            out[d_off + 4 : d_off + scanline_len : 4] = row_view[3::4]
        png_bytes = _encode_png_raw(width, height, bytes(out), color_type=6, compress_level=compress_level)
        return png_bytes, width, height

    # All-zero alpha or BGRX -> store opaque RGB (smaller & prevents invisible images)
    scanline_len = 1 + width * 3
    out = bytearray(scanline_len * height)
    for dst_y, src_y in enumerate(row_indices):
        s_off = pixel_offset + src_y * row_stride
        d_off = dst_y * scanline_len
        row_view = mv[s_off : s_off + row_px_bytes]
        out[d_off] = 0
        out[d_off + 1 : d_off + scanline_len : 3] = row_view[2::4]
        out[d_off + 2 : d_off + scanline_len : 3] = row_view[1::4]
        out[d_off + 3 : d_off + scanline_len : 3] = row_view[0::4]
    png_bytes = _encode_png_raw(width, height, bytes(out), color_type=2, compress_level=compress_level)
    return png_bytes, width, height


def _build_bmp_file_bytes(dib_bytes: bytes) -> bytes:
    bi_size = struct.unpack_from("<I", dib_bytes, 0)[0]
    bit_count = struct.unpack_from("<H", dib_bytes, 14)[0]
    compression = struct.unpack_from("<I", dib_bytes, 16)[0]
    clr_used = struct.unpack_from("<I", dib_bytes, 32)[0]

    if clr_used > 0:
        palette_bytes = clr_used * 4
    elif bit_count <= 8:
        palette_bytes = (1 << bit_count) * 4
    elif bi_size == 40 and compression == BI_BITFIELDS:
        palette_bytes = 12
    elif bi_size == 40 and compression == BI_ALPHABITFIELDS:
        palette_bytes = 16
    else:
        palette_bytes = 0

    pixel_offset = 14 + bi_size + palette_bytes
    file_size = 14 + len(dib_bytes)
    bfh = struct.pack("<2sIHHI", b"BM", file_size, 0, 0, pixel_offset)
    return bfh + dib_bytes


def dib_bytes_to_png(dib_bytes: bytes, compress_level: int = 1) -> tuple[bytes, int, int]:
    """Decode CF_DIB / CF_DIBV5 to lossless PNG bytes."""
    fast = _dib_to_png_stdlib(dib_bytes, compress_level)
    if fast is not None:
        return fast

    # Fallback to lazy-imported Pillow for palette / 16-bit / exotic bitfield DIBs
    from PIL import Image

    bmp_bytes = _build_bmp_file_bytes(dib_bytes)
    with Image.open(io.BytesIO(bmp_bytes)) as img:
        img.load()
        icc = img.info.get("icc_profile")
        if img.mode == "RGBA":
            if img.getextrema()[3] == (0, 0):
                img = img.convert("RGB")
        elif img.mode not in ("RGB", "RGBA", "L", "LA"):
            img = img.convert("RGBA" if "A" in img.mode or "transparency" in img.info else "RGB")

        buf = io.BytesIO()
        kwargs = {"format": "PNG", "compress_level": max(0, min(9, int(compress_level)))}
        if icc:
            kwargs["icc_profile"] = icc
        img.save(buf, **kwargs)
        return buf.getvalue(), img.width, img.height


def convert_image_file_to_png_bytes(src: Path, compress_level: int = 1) -> tuple[bytes, int, int]:
    """Convert a non-PNG image file to lossless PNG bytes while preserving orientation & ICC."""
    from PIL import Image, ImageOps

    with Image.open(str(src)) as raw_img:
        raw_img.load()
        img = ImageOps.exif_transpose(raw_img)
        icc = img.info.get("icc_profile") or raw_img.info.get("icc_profile")
        dpi = img.info.get("dpi") or raw_img.info.get("dpi")

        if img.mode in ("RGBA", "LA", "RGB", "L", "I;16", "I;16B", "I;16L", "I;16N"):
            out_img = img
        elif img.mode == "P":
            out_img = img.convert("RGBA" if "transparency" in img.info else "RGB")
        elif "A" in img.mode:
            out_img = img.convert("RGBA")
        else:
            out_img = img.convert("RGB")

        buf = io.BytesIO()
        kwargs = {"format": "PNG", "compress_level": max(0, min(9, int(compress_level)))}
        if icc:
            kwargs["icc_profile"] = icc
        if dpi:
            kwargs["dpi"] = dpi
        out_img.save(buf, **kwargs)
        return buf.getvalue(), out_img.width, out_img.height


# ------------------------------------------------------------------------------
# Clipboard Snapshot Reader
# ------------------------------------------------------------------------------
def _read_global_handle_bytes(h_data: int) -> bytes:
    if not h_data:
        return b""
    size = kernel32.GlobalSize(h_data)
    if size <= 0:
        return b""
    ptr = kernel32.GlobalLock(h_data)
    if not ptr:
        return b""
    try:
        return ctypes.string_at(ptr, size)
    finally:
        kernel32.GlobalUnlock(h_data)


def _read_cf_bitmap_as_dib(h_bmp: int) -> bytes:
    if not h_bmp:
        return b""
    bmp = BITMAP()
    if not gdi32.GetObjectW(h_bmp, ctypes.sizeof(BITMAP), ctypes.byref(bmp)):
        return b""
    w = int(bmp.bmWidth)
    h = abs(int(bmp.bmHeight))
    if w <= 0 or h <= 0:
        return b""

    bih = BITMAPINFOHEADER()
    bih.biSize = ctypes.sizeof(BITMAPINFOHEADER)
    bih.biWidth = w
    bih.biHeight = -h  # top-down
    bih.biPlanes = 1
    bih.biBitCount = 32
    bih.biCompression = BI_RGB

    pixel_buf = ctypes.create_string_buffer(w * h * 4)
    hdc = user32.GetDC(0)
    try:
        rows = gdi32.GetDIBits(hdc, h_bmp, 0, h, pixel_buf, ctypes.byref(bih), 0)
    finally:
        user32.ReleaseDC(0, hdc)
    if not rows:
        return b""
    return bytes(bih) + pixel_buf.raw


def read_clipboard_payload(compress_level: int = 1, raw_png_passthrough: bool = True) -> dict:
    """
    Snapshot clipboard image content immediately before showing any UI.
    Returns one of:
      {"kind": "files", "paths": [Path, ...]}
      {"kind": "image", "png_bytes": bytes, "width": int, "height": int, "source_fmt": str}
      {"kind": "empty", "reason": str}
    """
    opened = False
    for _ in range(15):
        if user32.OpenClipboard(0):
            opened = True
            break
        ctypes.windll.kernel32.Sleep(20)

    if not opened:
        return {"kind": "empty", "reason": "剪贴板正被其他程序占用，请稍后重试"}

    raw_png = b""
    dib_bytes = b""
    dib_fmt = ""
    hdrop_paths: list[Path] = []
    bmp_dib = b""

    try:
        # 1. Check CF_HDROP first (preserves exact source image files)
        if user32.IsClipboardFormatAvailable(CF_HDROP):
            h_drop = user32.GetClipboardData(CF_HDROP)
            if h_drop:
                count = shell32.DragQueryFileW(h_drop, 0xFFFFFFFF, None, 0)
                for i in range(count):
                    needed = shell32.DragQueryFileW(h_drop, i, None, 0)
                    if needed > 0:
                        buf = ctypes.create_unicode_buffer(needed + 1)
                        shell32.DragQueryFileW(h_drop, i, buf, needed + 1)
                        p = Path(buf.value)
                        if p.is_file() and p.suffix.lower() in IMAGE_EXTENSIONS:
                            hdrop_paths.append(p)

        if not hdrop_paths:
            # 2. Prefer registered "PNG" clipboard format (lossless raw PNG stream with alpha)
            if CF_PNG and user32.IsClipboardFormatAvailable(CF_PNG):
                data = _read_global_handle_bytes(user32.GetClipboardData(CF_PNG))
                if data.startswith(PNG_SIGNATURE):
                    raw_png = data

            # 3. Fallback to CF_DIBV5 -> CF_DIB
            if not raw_png and user32.IsClipboardFormatAvailable(CF_DIBV5):
                dib_bytes = _read_global_handle_bytes(user32.GetClipboardData(CF_DIBV5))
                if len(dib_bytes) >= 40:
                    dib_fmt = "CF_DIBV5"

            if not raw_png and not dib_bytes and user32.IsClipboardFormatAvailable(CF_DIB):
                dib_bytes = _read_global_handle_bytes(user32.GetClipboardData(CF_DIB))
                if len(dib_bytes) >= 40:
                    dib_fmt = "CF_DIB"

            # 4. Last resort: CF_BITMAP handle read via GetDIBits
            if not raw_png and not dib_bytes and user32.IsClipboardFormatAvailable(CF_BITMAP):
                bmp_dib = _read_cf_bitmap_as_dib(user32.GetClipboardData(CF_BITMAP))
                if len(bmp_dib) >= 40:
                    dib_bytes = bmp_dib
                    dib_fmt = "CF_BITMAP"
    finally:
        user32.CloseClipboard()

    if hdrop_paths:
        return {"kind": "files", "paths": hdrop_paths}

    if raw_png:
        w, h = get_png_dimensions(raw_png)
        if raw_png_passthrough:
            return {"kind": "image", "png_bytes": raw_png, "width": w, "height": h, "source_fmt": "PNG"}
        # Re-compress losslessly only if user explicitly disabled passthrough
        try:
            from PIL import Image

            with Image.open(io.BytesIO(raw_png)) as im:
                im.load()
                icc = im.info.get("icc_profile")
                out = io.BytesIO()
                kwargs = {"format": "PNG", "compress_level": max(0, min(9, int(compress_level)))}
                if icc:
                    kwargs["icc_profile"] = icc
                im.save(out, **kwargs)
                return {"kind": "image", "png_bytes": out.getvalue(), "width": im.width, "height": im.height, "source_fmt": "PNG"}
        except Exception:
            return {"kind": "image", "png_bytes": raw_png, "width": w, "height": h, "source_fmt": "PNG"}

    if dib_bytes:
        try:
            png_bytes, w, h = dib_bytes_to_png(dib_bytes, compress_level=compress_level)
            return {"kind": "image", "png_bytes": png_bytes, "width": w, "height": h, "source_fmt": dib_fmt}
        except Exception as exc:
            return {"kind": "empty", "reason": f"解析剪贴板图片失败: {exc}"}

    return {"kind": "empty", "reason": "剪贴板中没有有效图片或图片文件"}


def save_image_file_as_png(
    src: Path,
    dest: Path,
    compress_level: int = 1,
    raw_png_passthrough: bool = True,
) -> tuple[bool, str]:
    """
    Save an existing image file to dest as lossless PNG.
    Returns (wrote_new_or_overwrote, status_note).
    """
    if src.suffix.lower() == ".png" and raw_png_passthrough:
        copied = copy_file_atomic(src, dest)
        if not copied:
            return False, "源文件与目标路径相同，已保留原文件"
        notify_shell_created(dest)
        return True, f"已保存原画质 PNG: {dest.name}"

    png_bytes, _w, _h = convert_image_file_to_png_bytes(src, compress_level=compress_level)
    atomic_write_bytes(dest, png_bytes)
    notify_shell_created(dest)
    return True, f"已无损转为 PNG: {dest.name}"


# ------------------------------------------------------------------------------
# Native Windows Save As Dialog (comdlg32.GetSaveFileNameW)
# ------------------------------------------------------------------------------
def show_native_save_png_dialog(
    initial_dir: Path,
    default_filename: str,
    anchor_x: int = 0,
    anchor_y: int = 0,
) -> Path | None:
    """Open native Windows Explorer Save As dialog positioned on the active monitor."""
    clean_name = sanitize_stem(default_filename) or make_default_stem()
    init_file = f"{clean_name}.png"
    file_buf = ctypes.create_unicode_buffer(init_file, 32768)
    filter_buf = ctypes.create_unicode_buffer("PNG 图片 (*.png)\0*.png\0所有文件 (*.*)\0*.*\0\0")

    ax, ay, _work = get_monitor_work_area(anchor_x, anchor_y)
    # Create an invisible topmost owner window at the cursor coordinates so the dialog
    # opens in the foreground on the correct monitor.
    owner_hwnd = user32.CreateWindowExW(
        0x00000008,  # WS_EX_TOPMOST
        "STATIC", "", 0,
        int(ax), int(ay), 0, 0,
        None, None, None, None,
    )
    if owner_hwnd:
        user32.SetForegroundWindow(owner_hwnd)

    try:
        ofn = OPENFILENAMEW()
        ofn.lStructSize = ctypes.sizeof(OPENFILENAMEW)
        ofn.hwndOwner = owner_hwnd
        ofn.lpstrFilter = ctypes.cast(filter_buf, wintypes.LPWSTR)
        ofn.nFilterIndex = 1
        ofn.lpstrFile = ctypes.cast(file_buf, wintypes.LPWSTR)
        ofn.nMaxFile = len(file_buf)
        ofn.lpstrInitialDir = str(initial_dir) if initial_dir.is_dir() else str(get_real_desktop_path())
        ofn.lpstrTitle = "另存为无损 PNG 图片"
        ofn.Flags = OFN_OVERWRITEPROMPT | OFN_NOCHANGEDIR | OFN_PATHMUSTEXIST | OFN_EXPLORER
        ofn.lpstrDefExt = "png"

        ok = comdlg32.GetSaveFileNameW(ctypes.byref(ofn))
        if not ok:
            return None

        chosen = file_buf.value.strip()
        if not chosen:
            return None
        dest = Path(chosen)
        if dest.suffix.lower() != ".png":
            dest = dest.with_suffix(".png")
        return dest
    finally:
        if owner_hwnd:
            user32.DestroyWindow(owner_hwnd)


def show_native_pick_folder_dialog(initial_dir: Path, title: str = "选择批量保存 PNG 的目标文件夹") -> Path | None:
    """Lazy-import tkinter filedialog strictly for multi-file right-click save."""
    import tkinter as tk
    from tkinter import filedialog

    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)
    try:
        chosen = filedialog.askdirectory(
            parent=root,
            title=title,
            initialdir=str(initial_dir) if initial_dir.is_dir() else str(get_real_desktop_path()),
            mustexist=True,
        )
        if chosen:
            return Path(chosen)
        return None
    finally:
        try:
            root.destroy()
        except Exception:
            pass
````

---

### 112. `Z-Modules\paste-image\paste_image_dialog.py`

* **文件名**：`paste_image_dialog.py`
* **相对路径**：`Z-Modules\paste-image\paste_image_dialog.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\paste-image\paste_image_dialog.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：387 行

````python
# -*- coding: utf-8 -*-
"""
Lightweight lazy-loaded tkinter naming popup for clipboard pixel images.
Only imported on demand when the user left-clicks paste-image.png with raw bitmap data.
Matches the Hotkey-R palette (Black / Rose / Orange, 0% white or 1%~95% dark glass).
"""

from __future__ import annotations

import base64
import ctypes
import io
import math
from pathlib import Path
import tkinter as tk

from paste_image_core import (
    get_monitor_work_area,
    make_unique_path,
    validate_stem,
)

user32 = ctypes.WinDLL("user32", use_last_error=True)
dwmapi = ctypes.WinDLL("dwmapi", use_last_error=True)

_active_root: tk.Tk | None = None


def focus_active_dialog() -> bool:
    """Bring an already-open naming dialog to the foreground."""
    root = _active_root
    if root is None:
        return False
    try:
        wid = root.winfo_id()
        parent = user32.GetParent(wid)
        hwnd = parent if parent else wid
        user32.SetForegroundWindow(hwnd)
        root.after(0, lambda: (root.lift(), root.focus_force()))
        return True
    except Exception:
        return False


def _elide_middle(text: str, max_len: int = 48) -> str:
    if len(text) <= max_len:
        return text
    keep = max(10, (max_len - 5) // 2)
    return f"{text[:keep]} ... {text[-keep:]}"


def _format_bytes(size: int) -> str:
    if size < 1024:
        return f"{size} B"
    if size < 1024 * 1024:
        return f"{size / 1024:.1f} KB"
    return f"{size / (1024 * 1024):.2f} MB"


def _apply_win11_round_corners(hwnd: int) -> None:
    try:
        pref = ctypes.c_int(2)  # DWMWCP_ROUND
        dwmapi.DwmSetWindowAttribute(hwnd, 33, ctypes.byref(pref), ctypes.sizeof(pref))
    except Exception:
        pass


def _build_thumbnail(master: tk.Misc, png_bytes: bytes, max_w: int = 396, max_h: int = 160):
    """Return a Tk PhotoImage thumbnail without mutating the saved full-resolution bytes."""
    try:
        from PIL import Image, ImageTk

        with Image.open(io.BytesIO(png_bytes)) as im:
            im.load()
            resample = getattr(getattr(Image, "Resampling", Image), "LANCZOS", Image.BICUBIC)
            im.thumbnail((max_w, max_h), resample)
            return ImageTk.PhotoImage(im, master=master)
    except Exception:
        pass

    try:
        raw_img = tk.PhotoImage(master=master, data=base64.b64encode(png_bytes))
        w, h = raw_img.width(), raw_img.height()
        if w > max_w or h > max_h:
            factor = max(1, math.ceil(max(w / max_w, h / max_h)))
            scaled = raw_img.subsample(factor, factor)
            del raw_img
            return scaled
        return raw_img
    except Exception:
        return None


def show_name_dialog(
    target_dir: Path,
    default_stem: str,
    png_bytes: bytes,
    img_width: int,
    img_height: int,
    source_fmt: str,
    anchor_x: int,
    anchor_y: int,
    transparency: int = 15,
    show_preview: bool = True,
) -> Path | None:
    """
    Display naming popup and return final destination Path (auto-deduplicated),
    or None if cancelled.
    """
    global _active_root

    is_dark = int(transparency) > 0
    if is_dark:
        bg_card = "#16181D"
        bg_panel = "#1F222A"
        bg_input = "#262A34"
        border_col = "#363B48"
        fg_main = "#F4F4F5"
        fg_sub = "#A1A1AA"
        rose = "#FB7185"
        orange = "#FB923C"
        btn_rose_bg = "#E11D48"
        btn_rose_hv = "#BE123C"
        btn_idle_bg = "#262A34"
        btn_idle_hv = "#323744"
        win_alpha = max(0.55, (100 - min(95, max(0, int(transparency)))) / 100.0)
    else:
        bg_card = "#FFFFFF"
        bg_panel = "#F4F4F5"
        bg_input = "#FFFFFF"
        border_col = "#D4D4D8"
        fg_main = "#18181B"
        fg_sub = "#52525B"
        rose = "#E11D48"
        orange = "#C2410C"
        btn_rose_bg = "#E11D48"
        btn_rose_hv = "#BE123C"
        btn_idle_bg = "#F4F4F5"
        btn_idle_hv = "#E4E4E7"
        win_alpha = 1.0

    result: list[Path | None] = [None]

    root = tk.Tk()
    _active_root = root
    root.withdraw()
    root.title("粘贴图片为 PNG")
    root.overrideredirect(True)
    root.attributes("-topmost", True)
    if win_alpha < 0.999:
        root.attributes("-alpha", win_alpha)
    root.configure(bg=border_col)

    card = tk.Frame(root, bg=bg_card, padx=16, pady=13)
    card.pack(fill="both", expand=True, padx=1, pady=1)

    drag_state = {"x": 0, "y": 0}

    def start_drag(ev):
        drag_state["x"] = ev.x_root - root.winfo_x()
        drag_state["y"] = ev.y_root - root.winfo_y()

    def do_drag(ev):
        root.geometry(f"+{ev.x_root - drag_state['x']}+{ev.y_root - drag_state['y']}")

    # --- Header Bar ---
    header = tk.Frame(card, bg=bg_card, cursor="fleur")
    header.pack(fill="x", pady=(0, 8))
    header.bind("<ButtonPress-1>", start_drag)
    header.bind("<B1-Motion>", do_drag)

    title_lbl = tk.Label(
        header,
        text="粘贴图片为 PNG",
        bg=bg_card,
        fg=fg_main,
        font=("Microsoft YaHei UI", 10, "bold"),
        cursor="fleur",
    )
    title_lbl.pack(side="left")
    title_lbl.bind("<ButtonPress-1>", start_drag)
    title_lbl.bind("<B1-Motion>", do_drag)

    dim_parts = []
    if img_width > 0 and img_height > 0:
        dim_parts.append(f"{img_width}×{img_height}")
    dim_parts.append(_format_bytes(len(png_bytes)))
    if source_fmt:
        dim_parts.append(source_fmt)
    meta_lbl = tk.Label(
        header,
        text="  ·  ".join(dim_parts),
        bg=bg_panel,
        fg=orange,
        font=("Consolas", 8, "bold"),
        padx=7,
        pady=2,
    )
    meta_lbl.pack(side="left", padx=(10, 0))

    def on_cancel(_ev=None):
        result[0] = None
        root.destroy()

    close_btn = tk.Label(
        header,
        text="×",
        bg=bg_card,
        fg=fg_sub,
        font=("Consolas", 13, "bold"),
        padx=6,
        cursor="hand2",
    )
    close_btn.pack(side="right")
    close_btn.bind("<Button-1>", on_cancel)
    close_btn.bind("<Enter>", lambda _e: close_btn.configure(fg=rose))
    close_btn.bind("<Leave>", lambda _e: close_btn.configure(fg=fg_sub))

    # --- Optional Thumbnail Preview ---
    thumb_ref = [None]
    if show_preview and png_bytes:
        thumb = _build_thumbnail(card, png_bytes)
        if thumb is not None:
            thumb_ref[0] = thumb
            preview_box = tk.Frame(card, bg=bg_panel, padx=6, pady=6)
            preview_box.pack(fill="x", pady=(0, 9))
            img_lbl = tk.Label(preview_box, image=thumb, bg=bg_panel, bd=0)
            img_lbl.pack(anchor="center")

    # --- Target Directory Info ---
    dir_frame = tk.Frame(card, bg=bg_panel, padx=9, pady=5)
    dir_frame.pack(fill="x", pady=(0, 9))
    tk.Label(
        dir_frame,
        text="保存目录:",
        bg=bg_panel,
        fg=fg_sub,
        font=("Microsoft YaHei UI", 8),
    ).pack(side="left")
    tk.Label(
        dir_frame,
        text=_elide_middle(str(target_dir), 46),
        bg=bg_panel,
        fg=fg_main,
        font=("Consolas", 8),
    ).pack(side="left", padx=(6, 0))

    # --- Filename Input Row ---
    input_wrap = tk.Frame(card, bg=border_col, padx=1, pady=1)
    input_wrap.pack(fill="x")
    input_inner = tk.Frame(input_wrap, bg=bg_input)
    input_inner.pack(fill="x")

    name_var = tk.StringVar(value=default_stem)
    entry = tk.Entry(
        input_inner,
        textvariable=name_var,
        bg=bg_input,
        fg=fg_main,
        insertbackground=rose,
        selectbackground="#E11D48",
        selectforeground="#FFFFFF",
        relief="flat",
        bd=0,
        font=("Consolas", 10),
    )
    entry.pack(side="left", fill="x", expand=True, padx=(10, 4), pady=7)

    tk.Label(
        input_inner,
        text=".png",
        bg=bg_input,
        fg=rose,
        font=("Consolas", 10, "bold"),
        padx=10,
    ).pack(side="right")

    # --- Live Validation Hint ---
    hint_lbl = tk.Label(
        card,
        text="输入名称后按 Enter 保存，Esc 取消",
        bg=bg_card,
        fg=fg_sub,
        font=("Microsoft YaHei UI", 8),
        anchor="w",
    )
    hint_lbl.pack(fill="x", pady=(5, 10))

    def refresh_hint(*_args):
        clean, err = validate_stem(name_var.get())
        if err:
            hint_lbl.configure(text=err, fg=rose)
            save_btn.configure(bg=btn_idle_bg, fg=fg_sub)
            return
        save_btn.configure(bg=btn_rose_bg, fg="#FFFFFF")
        dest_plain = target_dir / f"{clean}.png"
        if dest_plain.exists():
            dedup = make_unique_path(target_dir, clean, ".png")
            hint_lbl.configure(text=f"已存在同名文件，将自动保存为: {dedup.name}", fg=orange)
        else:
            hint_lbl.configure(text=f"将保存为: {dest_plain.name} (无损 PNG)", fg=fg_sub)

    name_var.trace_add("write", refresh_hint)

    def on_confirm(_ev=None):
        clean, err = validate_stem(name_var.get())
        if err:
            hint_lbl.configure(text=err, fg=rose)
            entry.focus_set()
            return
        result[0] = make_unique_path(target_dir, clean, ".png")
        root.destroy()

    # --- Footer Buttons ---
    footer = tk.Frame(card, bg=bg_card)
    footer.pack(fill="x")

    cancel_btn = tk.Label(
        footer,
        text="取消 (Esc)",
        bg=btn_idle_bg,
        fg=fg_main,
        font=("Microsoft YaHei UI", 9),
        padx=14,
        pady=5,
        cursor="hand2",
    )
    cancel_btn.pack(side="left")
    cancel_btn.bind("<Button-1>", on_cancel)
    cancel_btn.bind("<Enter>", lambda _e: cancel_btn.configure(bg=btn_idle_hv))
    cancel_btn.bind("<Leave>", lambda _e: cancel_btn.configure(bg=btn_idle_bg))

    save_btn = tk.Label(
        footer,
        text="保存 PNG (Enter)",
        bg=btn_rose_bg,
        fg="#FFFFFF",
        font=("Microsoft YaHei UI", 9, "bold"),
        padx=16,
        pady=5,
        cursor="hand2",
    )
    save_btn.pack(side="right")
    save_btn.bind("<Button-1>", on_confirm)
    save_btn.bind("<Enter>", lambda _e: save_btn.configure(bg=btn_rose_hv))
    save_btn.bind("<Leave>", lambda _e: refresh_hint())

    refresh_hint()

    root.bind("<Return>", on_confirm)
    root.bind("<Escape>", on_cancel)
    root.protocol("WM_DELETE_WINDOW", on_cancel)

    # Position on the target monitor work area
    root.update_idletasks()
    win_w = max(430, root.winfo_reqwidth())
    win_h = root.winfo_reqheight()
    ax, ay, (wL, wT, wR, wB) = get_monitor_work_area(anchor_x, anchor_y)
    pos_x = max(wL + 16, min(ax - win_w // 2, wR - win_w - 16))
    pos_y = max(wT + 16, min(ay - win_h // 2, wB - win_h - 16))
    root.geometry(f"{win_w}x{win_h}+{pos_x}+{pos_y}")

    root.deiconify()
    root.update_idletasks()

    try:
        wid = root.winfo_id()
        parent = user32.GetParent(wid)
        hwnd = parent if parent else wid
        _apply_win11_round_corners(hwnd)
        user32.SetForegroundWindow(hwnd)
    except Exception:
        pass

    root.lift()
    root.focus_force()
    entry.focus_set()
    entry.selection_range(0, "end")
    entry.icursor("end")

    try:
        root.mainloop()
    finally:
        thumb_ref[0] = None
        _active_root = None

    return result[0]
````

---

### 113. `Z-Modules\paste-image\paste_image_server.py`

* **文件名**：`paste_image_server.py`
* **相对路径**：`Z-Modules\paste-image\paste_image_server.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\paste-image\paste_image_server.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：413 行

````python
# -*- coding: utf-8 -*-
"""
Ultra-lightweight resident clipboard-image-to-PNG service for Hotkey-R.
Path: Z-Modules/paste-image/paste_image_server.py
Port: 127.0.0.1:15062
Architecture:
  - Pure stdlib + ctypes at idle (no Qt / Pillow loaded until needed)
  - ThreadingHTTPServer daemon thread + main-thread blocking Queue (0% idle CPU)
  - Graceful /shutdown + Named Mutex + PID file for fast reload with main AHK
"""

from __future__ import annotations

import atexit
import ctypes
from ctypes import wintypes
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import queue
import sys
import threading

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from paste_image_core import (
    atomic_write_bytes,
    load_config,
    make_default_stem,
    make_unique_path,
    notify_shell_created,
    notify_shell_dir_updated,
    read_clipboard_payload,
    resolve_valid_target_dir,
    save_config_key,
    save_image_file_as_png,
    send_toast,
    show_native_pick_folder_dialog,
    show_native_save_png_dialog,
    trim_working_set,
)

PORT = 15062
MUTEX_NAME = "Local\\Raymond_PasteImageService_Mutex_15062"
PID_FILE = SCRIPT_DIR / "paste_image.pid"
MAX_BODY_BYTES = 16384

kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
user32 = ctypes.WinDLL("user32", use_last_error=True)

kernel32.CreateMutexW.argtypes = [wintypes.LPVOID, wintypes.BOOL, wintypes.LPCWSTR]
kernel32.CreateMutexW.restype = wintypes.HANDLE
kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
kernel32.CloseHandle.restype = wintypes.BOOL

_g_mutex = None
_g_task_queue: queue.Queue = queue.Queue()
_g_busy_lock = threading.Lock()
_g_is_busy = False
_g_httpd: ThreadingHTTPServer | None = None


def _enable_dpi_awareness() -> None:
    try:
        shcore = ctypes.WinDLL("shcore", use_last_error=True)
        shcore.SetProcessDpiAwareness(2)  # Per-Monitor DPI aware
    except Exception:
        try:
            user32.SetProcessDPIAware()
        except Exception:
            pass


def _acquire_single_instance() -> bool:
    global _g_mutex
    handle = kernel32.CreateMutexW(None, True, MUTEX_NAME)
    if not handle:
        return True
    if ctypes.get_last_error() == 183:  # ERROR_ALREADY_EXISTS
        kernel32.CloseHandle(handle)
        return False
    _g_mutex = handle
    try:
        PID_FILE.write_text(str(os.getpid()), encoding="utf-8")
    except OSError:
        pass
    return True


def _cleanup_instance() -> None:
    global _g_mutex
    try:
        if PID_FILE.is_file() and PID_FILE.read_text(encoding="utf-8").strip() == str(os.getpid()):
            PID_FILE.unlink()
    except OSError:
        pass
    if _g_mutex:
        handle = _g_mutex
        _g_mutex = None
        try:
            kernel32.CloseHandle(handle)
        except Exception:
            pass


atexit.register(_cleanup_instance)


def _focus_existing_dialog() -> None:
    try:
        dlg_mod = sys.modules.get("paste_image_dialog")
        if dlg_mod is not None:
            dlg_mod.focus_active_dialog()
    except Exception:
        pass


def _set_busy(flag: bool) -> None:
    global _g_is_busy
    with _g_busy_lock:
        _g_is_busy = flag


def _try_acquire_busy() -> bool:
    global _g_is_busy
    with _g_busy_lock:
        if _g_is_busy:
            return False
        _g_is_busy = True
        return True


def _handle_left_paste(raw_target_dir: str, ax: int, ay: int) -> None:
    cfg = load_config()
    target_dir, used_desktop = resolve_valid_target_dir(raw_target_dir)
    payload = read_clipboard_payload(
        compress_level=cfg["png_compress_level"],
        raw_png_passthrough=cfg["raw_png_passthrough"],
    )
    kind = payload["kind"]

    if kind == "empty":
        send_toast(payload["reason"], 1800, "error")
        return

    where_tag = "桌面" if used_desktop else target_dir.name

    if kind == "files":
        src_paths: list[Path] = payload["paths"]
        saved_count = 0
        skipped_same = 0
        errors = []
        last_name = ""

        for src in src_paths:
            try:
                dest = make_unique_path(target_dir, src.stem, ".png")
                wrote, _note = save_image_file_as_png(
                    src,
                    dest,
                    compress_level=cfg["png_compress_level"],
                    raw_png_passthrough=cfg["raw_png_passthrough"],
                )
                if wrote:
                    saved_count += 1
                    last_name = dest.name
                else:
                    skipped_same += 1
            except Exception as exc:
                errors.append(f"{src.name}: {exc}")

        if saved_count > 1:
            notify_shell_dir_updated(target_dir)

        if saved_count == 1 and not errors:
            send_toast(f"已保存 PNG 到 [{where_tag}]: {last_name}", 1800, "info")
        elif saved_count > 1:
            msg = f"已保存 {saved_count} 张 PNG 到 [{where_tag}]"
            if errors:
                msg += f"（失败 {len(errors)} 张）"
            send_toast(msg, 2200, "info" if not errors else "error")
        elif skipped_same > 0 and not errors:
            send_toast("源文件已在目标目录，未重复复制", 1600, "info")
        else:
            send_toast(f"保存失败: {errors[0] if errors else '未知错误'}", 2400, "error")
        return

    # kind == "image" (clipboard raw bitmap/PNG bytes) -> popup naming dialog
    from paste_image_dialog import show_name_dialog

    default_stem = make_default_stem(cfg["default_name_prefix"])
    dest = show_name_dialog(
        target_dir=target_dir,
        default_stem=default_stem,
        png_bytes=payload["png_bytes"],
        img_width=payload["width"],
        img_height=payload["height"],
        source_fmt=payload["source_fmt"],
        anchor_x=ax,
        anchor_y=ay,
        transparency=cfg["transparency"],
        show_preview=cfg["show_preview"],
    )
    if dest is None:
        return

    try:
        atomic_write_bytes(dest, payload["png_bytes"])
        notify_shell_created(dest)
        send_toast(f"已保存无损 PNG 到 [{where_tag}]: {dest.name}", 1800, "info")
    except Exception as exc:
        send_toast(f"保存失败: {exc}", 2400, "error")


def _handle_right_save_as(raw_target_dir: str, ax: int, ay: int) -> None:
    cfg = load_config()
    init_dir, _used_desktop = resolve_valid_target_dir(raw_target_dir)
    payload = read_clipboard_payload(
        compress_level=cfg["png_compress_level"],
        raw_png_passthrough=cfg["raw_png_passthrough"],
    )
    kind = payload["kind"]

    if kind == "empty":
        send_toast(payload["reason"], 1800, "error")
        return

    if kind == "files":
        src_paths: list[Path] = payload["paths"]
        if len(src_paths) == 1:
            src = src_paths[0]
            dest = show_native_save_png_dialog(init_dir, src.stem, ax, ay)
            if dest is None:
                return
            try:
                wrote, note = save_image_file_as_png(
                    src,
                    dest,
                    compress_level=cfg["png_compress_level"],
                    raw_png_passthrough=cfg["raw_png_passthrough"],
                )
                save_config_key("last_save_dir", str(dest.parent))
                send_toast(note if not wrote else f"已保存: {dest.name}", 1800, "info")
            except Exception as exc:
                send_toast(f"保存失败: {exc}", 2400, "error")
            return

        # Multiple image files on right-click -> pick destination folder
        chosen_dir = show_native_pick_folder_dialog(init_dir, f"选择保存 {len(src_paths)} 张 PNG 的目标文件夹")
        if chosen_dir is None:
            return
        saved = 0
        errors = []
        for src in src_paths:
            try:
                dest = make_unique_path(chosen_dir, src.stem, ".png")
                wrote, _ = save_image_file_as_png(
                    src,
                    dest,
                    compress_level=cfg["png_compress_level"],
                    raw_png_passthrough=cfg["raw_png_passthrough"],
                )
                if wrote:
                    saved += 1
            except Exception as exc:
                errors.append(str(exc))
        notify_shell_dir_updated(chosen_dir)
        save_config_key("last_save_dir", str(chosen_dir))
        msg = f"已保存 {saved} 张 PNG 到 [{chosen_dir.name}]"
        if errors:
            msg += f"（失败 {len(errors)} 张）"
        send_toast(msg, 2200, "info" if not errors else "error")
        return

    # kind == "image" -> native Windows Explorer Save As dialog
    default_stem = make_default_stem(cfg["default_name_prefix"])
    dest = show_native_save_png_dialog(init_dir, default_stem, ax, ay)
    if dest is None:
        return

    try:
        atomic_write_bytes(dest, payload["png_bytes"])
        notify_shell_created(dest)
        save_config_key("last_save_dir", str(dest.parent))
        send_toast(f"已保存无损 PNG: {dest.name}", 1800, "info")
    except Exception as exc:
        send_toast(f"保存失败: {exc}", 2400, "error")


class ReusableThreadingHTTPServer(ThreadingHTTPServer):
    allow_reuse_address = True
    daemon_threads = True


class RequestHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def _send(self, body: str, content_type: str = "text/plain; charset=utf-8", status: int = 200) -> None:
        data = body.encode("utf-8")
        try:
            self.send_response(status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        except OSError:
            pass

    def _read_json(self) -> dict:
        try:
            length = min(MAX_BODY_BYTES, max(0, int(self.headers.get("Content-Length", 0))))
        except ValueError:
            length = 0
        raw = self.rfile.read(length).decode("utf-8", errors="ignore") if length > 0 else "{}"
        try:
            obj = json.loads(raw)
            return obj if isinstance(obj, dict) else {}
        except Exception:
            return {}

    def do_GET(self):
        if self.path.startswith("/ping"):
            body = json.dumps({"status": "OK", "pid": os.getpid()})
            self._send(body, "application/json; charset=utf-8")
        else:
            self._send("READY")

    def do_POST(self):
        if self.path == "/shutdown":
            self._send("OK")
            _g_task_queue.put({"action": "shutdown"})
            return

        if self.path in ("/paste", "/save_as"):
            payload = self._read_json()
            if not _try_acquire_busy():
                _focus_existing_dialog()
                send_toast("请先完成当前的图片保存窗口", 1400, "info")
                self._send("BUSY")
                return

            action = "left" if self.path == "/paste" else "right"
            _g_task_queue.put({
                "action": action,
                "target_dir": str(payload.get("target_dir", "") or ""),
                "x": int(payload.get("x", 0) or 0),
                "y": int(payload.get("y", 0) or 0),
            })
            self._send("OK")
            return

        self._send("OK")


def _run_http_server() -> None:
    global _g_httpd
    try:
        server = ReusableThreadingHTTPServer(("127.0.0.1", PORT), RequestHandler)
        _g_httpd = server
        server.serve_forever()
    except OSError:
        _g_task_queue.put({"action": "shutdown"})


def main() -> None:
    _enable_dpi_awareness()
    if not _acquire_single_instance():
        sys.exit(0)

    http_thread = threading.Thread(target=_run_http_server, daemon=True)
    http_thread.start()

    # Initial working-set trim for ultra-low idle RAM footprint
    cfg_init = load_config()
    if cfg_init["auto_trim_working_set"]:
        trim_working_set()

    try:
        while True:
            task = _g_task_queue.get()
            action = task.get("action")
            if action == "shutdown":
                break

            try:
                if action == "left":
                    _handle_left_paste(task["target_dir"], task["x"], task["y"])
                elif action == "right":
                    _handle_right_save_as(task["target_dir"], task["x"], task["y"])
            except Exception as exc:
                send_toast(f"粘贴图片异常: {exc}", 2400, "error")
            finally:
                _set_busy(False)
                task.clear()
                if load_config()["auto_trim_working_set"]:
                    trim_working_set()
    finally:
        srv = _g_httpd
        if srv is not None:
            try:
                srv.shutdown()
                srv.server_close()
            except Exception:
                pass
        _cleanup_instance()


if __name__ == "__main__":
    main()
````

---

### 114. `Z-Modules\pwa-manager\PwaConfig.ahk`

* **文件名**：`PwaConfig.ahk`
* **相对路径**：`Z-Modules\pwa-manager\PwaConfig.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\pwa-manager\PwaConfig.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：126 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\pwa-manager\PwaConfig.ahk
; 说明: PWA 配置读取解析 (htmlfile JSON.parse + 正则兜底) 与自定义热键动态注册
; ==============================================================================

class PwaConfig {
    static registeredHotkeys := []

    ; --- 启动时初始化并挂载所有已启用的 PWA 快捷键 ---
    static Init() {
        global PATH_PWAConfigs
        configs := this.LoadConfigs(PATH_PWAConfigs)
        this.RegisterAll(configs)
    }

    ; --- 读取并解析 pwa_configs.json ---
    static LoadConfigs(cfgPath) {
        configs := []
        if !FileExist(cfgPath)
            return configs

        content := ""
        try content := FileRead(cfgPath, "UTF-8")
        if (content == "")
            return configs

        ; 1. 优先使用 Windows htmlfile COM 原生 JSON.parse
        try {
            html := ComObject("htmlfile")
            html.write("<meta http-equiv='X-UA-Compatible' content='IE=edge'>")
            jsObj := html.parentWindow.JSON.parse(content)
            len := jsObj.length
            Loop len {
                item := jsObj[A_Index - 1]
                p  := String(item.prefix)
                k  := String(item.key)
                u  := String(item.url)
                n  := String(item.name)
                en := (item.enabled == true)

                if (p != "" && k != "" && u != "") {
                    configs.Push({
                        name: n,
                        prefix: p,
                        key: k,
                        url: u,
                        enabled: en
                    })
                }
            }
            if (configs.Length > 0)
                return configs
        }

        ; 2. 兜底回退：正则健壮容错解析器 (杜绝系统环境/COM 缺失异常)
        return this.ParseJsonFallback(content)
    }

    ; --- 正则容错解析 ---
    static ParseJsonFallback(content) {
        configs := []
        pos := 1
        while RegExMatch(content, 's)\{([^{}]+)\}', &blockMatch, pos) {
            block := blockMatch[1]
            pos := blockMatch.Pos + blockMatch.Len

            name := "", prefix := "", key := "", url := "", enabled := true
            if RegExMatch(block, '"name"\s*:\s*"([^"]+)"', &m)
                name := m[1]
            if RegExMatch(block, '"prefix"\s*:\s*"([^"]+)"', &m)
                prefix := StrReplace(m[1], "\\", "\")
            if RegExMatch(block, '"key"\s*:\s*"([^"]+)"', &m)
                key := m[1]
            if RegExMatch(block, '"url"\s*:\s*"([^"]+)"', &m)
                url := m[1]
            if RegExMatch(block, '"enabled"\s*:\s*(true|false)', &m)
                enabled := (StrLower(m[1]) == "true")

            if (prefix != "" && key != "" && url != "") {
                configs.Push({
                    name: name,
                    prefix: prefix,
                    key: key,
                    url: url,
                    enabled: enabled
                })
            }
        }
        return configs
    }

    ; --- 批量动态注册热键 ---
    static RegisterAll(configs) {
        this.registeredHotkeys := []

        for item in configs {
            if (!item.enabled)
                continue

            prefix := item.prefix
            if (StrLower(prefix) == "f2") {
                prefix := "F2"
            }

            if (prefix != "``" && prefix != "\" && prefix != "F2") {
                continue
            }

            ; 保留 F2 & c 专用于代码打包工具 (LaunchCodePacker)，防止被 pwa_configs.json 覆盖
            if (prefix == "F2" && StrLower(item.key) == "c") {
                continue
            }

            hotkeyStr := prefix . " & " . item.key
            url := item.url

            try {
                Hotkey(hotkeyStr, ((targetUrl, *) => RunChromePWA(targetUrl)).Bind(url), "On")
                this.registeredHotkeys.Push(hotkeyStr)
            } catch as err {
                ; 忽略单个非法按键，保证其他应用正常注册
            }
        }
    }
}
````

---

### 115. `Z-Modules\pwa-manager\PwaModeConverter.ahk`

* **文件名**：`PwaModeConverter.ahk`
* **相对路径**：`Z-Modules\pwa-manager\PwaModeConverter.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\pwa-manager\PwaModeConverter.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：117 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\pwa-manager\PwaModeConverter.ahk
; 说明: Chrome 标签页 <-> 独立应用窗口 (--app) 双向互转主流程调度器
; ==============================================================================

class PwaModeConverter {
    static isConverting := false

    ; --- 双向互转主入口 (支持 F2 + c 与悬浮图标 pwa.png 触发) ---
    static ToggleChromeAppMode(fromFloatingIcon := false) {
        if (this.isConverting)
            return

        this.isConverting := true
        try {
            if (fromFloatingIcon) {
                RadialCluster.HideAll()
                Sleep(30)
            } else if GetKeyState("F2", "P") {
                KeyWait("F2", "T0.25")
            }

            ; 1. 定位并校验目标 Chrome 窗口
            origHwnd := PwaWindowGuard.ResolveTargetChromeHwnd(fromFloatingIcon)
            errMsg := ""
            if !PwaWindowGuard.ValidateChromeWindow(&origHwnd, &errMsg) {
                SysUtils.ShowTip(errMsg, 1800)
                return
            }

            ; 2. 判定窗口形态 (标准窗口 vs 应用窗口) 并多通道提取当前页面 URL
            isAppWindow := false
            url := PwaUrlExtractor.DetectModeAndGetUrl(origHwnd, &isAppWindow)
            if !PwaWindowGuard.ValidateTargetUrl(url, &errMsg) {
                SysUtils.ShowTip(errMsg, 2000)
                return
            }

            safeUrl := StrReplace(Trim(url, " `t`r`n"), '"', "%22")

            ; 3. 完整采集原窗口所属显示器、槽位、几何尺寸、最大化与置顶状态
            slotState := PwaSlotTransfer.CaptureWindowSlotState(origHwnd)
            chromeExe := PwaWindowGuard.ResolveChromeExe()

            ; 4. 启动前记录现有全部 Chrome 顶层句柄用于毫秒级差集捕获
            existingWins := PwaWindowGuard.GetAllChromeTopWindows()

            if (isAppWindow) {
                this.ConvertAppToStandard(chromeExe, safeUrl, existingWins, origHwnd, slotState)
            } else {
                this.ConvertStandardToApp(chromeExe, safeUrl, existingWins, origHwnd, slotState)
            }
        } finally {
            this.isConverting := false
        }
    }

    ; --- 方向 A：应用窗口 (--app) -> 反向还原为带标签栏的标准单标签窗口 ---
    static ConvertAppToStandard(chromeExe, safeUrl, existingWins, origHwnd, slotState) {
        try {
            Run('"' . chromeExe . '" --new-window "' . safeUrl . '"')
        } catch as err {
            SysUtils.ShowTip("❌ 启动 Chrome 标准窗口失败：" . err.Message, 2200)
            return
        }

        newHwnd := PwaSlotTransfer.WaitAndClaimNewChromeWindow(existingWins, origHwnd, 6000)
        if (!newHwnd) {
            SysUtils.ShowTip("⚠️ 等待新标准窗口超时", 1800)
            return
        }

        ; 继承原槽位并无缝剥离关闭原应用窗口
        PwaSlotTransfer.ApplyInheritedSlotState(newHwnd, origHwnd, slotState, true)
        if WinExist("ahk_id " . origHwnd) {
            try WinClose("ahk_id " . origHwnd)
        }

        SetTimer(() => PwaSlotTransfer.ReassertInheritedSlotState(newHwnd, slotState), -220)
        SysUtils.ShowTip("🌐 已还原为带标签栏的标准窗口", 1600)
    }

    ; --- 方向 B：标准窗口当前标签页 -> 剥离原标签并在原槽位转为独立应用窗口 ---
    static ConvertStandardToApp(chromeExe, safeUrl, existingWins, origHwnd, slotState) {
        if (WinActive("A") != origHwnd) {
            SysUtils.BringToTop(origHwnd)
            WinWaitActive("ahk_id " . origHwnd, , 0.6)
            Sleep(30)
        }

        ; 剥离原标签页（多标签时仅关当前标签，单标签时原窗口自动关闭）
        SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
        Sleep(15)
        SendEvent("{Ctrl Down}w{Ctrl Up}")
        Sleep(45)

        try {
            Run('"' . chromeExe . '" --new-window --app="' . safeUrl . '"')
        } catch as err {
            SysUtils.ShowTip("❌ 启动 Chrome 应用窗口失败：" . err.Message, 2200)
            return
        }

        newHwnd := PwaSlotTransfer.WaitAndClaimNewChromeWindow(existingWins, origHwnd, 6000)
        if (!newHwnd) {
            SysUtils.ShowTip("⚠️ 等待新应用窗口超时", 1800)
            return
        }

        ; 继承原窗口的槽位/尺寸/最大化/置顶状态
        PwaSlotTransfer.ApplyInheritedSlotState(newHwnd, origHwnd, slotState, false)

        SetTimer(() => PwaSlotTransfer.ReassertInheritedSlotState(newHwnd, slotState), -220)
        SysUtils.ShowTip("📱 已转换为独立应用窗口", 1600)
    }
}
````

---

### 116. `Z-Modules\pwa-manager\PwaSlotTransfer.ahk`

* **文件名**：`PwaSlotTransfer.ahk`
* **相对路径**：`Z-Modules\pwa-manager\PwaSlotTransfer.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\pwa-manager\PwaSlotTransfer.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：189 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\pwa-manager\PwaSlotTransfer.ahk
; 说明: 原窗口槽位/显示器/置顶状态快照、新建窗口差集抢占与状态继承/延迟复检
; ==============================================================================

class PwaSlotTransfer {
    ; --- 采集原窗口完整槽位与布局快照 ---
    static CaptureWindowSlotState(hwnd) {
        minMax := 0
        wx := 0, wy := 0, ww := 0, wh := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        try WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)

        mon := 1
        slotIdx := 0
        try mon := WindowTileManager.GetWindowMonitor(hwnd)
        try slotIdx := WindowTileManager.GetWindowSlotIndex(hwnd, mon)

        wasPinned := WindowTileManager.pinnedWindows.Has(hwnd)
        pinSnapshot := ""
        if (wasPinned) {
            p := WindowTileManager.pinnedWindows[hwnd]
            pinSnapshot := {
                mon: p.mon,
                slotIdx: p.slotIdx,
                slot: p.slot,
                w: p.HasOwnProp("w") ? p.w : ww,
                h: p.HasOwnProp("h") ? p.h : wh
            }
        }

        return {
            minMax: minMax,
            x: wx,
            y: wy,
            w: ww,
            h: wh,
            mon: mon,
            slotIdx: slotIdx,
            wasPinned: wasPinned,
            pin: pinSnapshot
        }
    }

    ; --- 高频轮询锁定刚创建的新 Chrome 窗口并第一时间阻止 WindowTileManager 自动分屏改槽 ---
    static WaitAndClaimNewChromeWindow(existingWins, origHwnd, timeoutMs := 6000) {
        newHwnd := 0
        startTime := A_TickCount

        while (A_TickCount - startTime < timeoutMs) {
            curWins := PwaWindowGuard.GetAllChromeTopWindows()
            for hwnd, _ in curWins {
                if (!existingWins.Has(hwnd) && hwnd != origHwnd) {
                    WindowTileManager.SuppressAutoTile(hwnd, 3000)

                    if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
                        continue

                    owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
                    if (owner != 0)
                        continue

                    w := 0, h := 0
                    try WinGetPos(,, &w, &h, "ahk_id " . hwnd)
                    if (w > 120 && h > 120) {
                        newHwnd := hwnd
                        break 2
                    }
                }
            }
            Sleep(15)
        }
        return newHwnd
    }

    ; --- 复用逻辑：在原窗口所属显示器工作区最大化目标窗口 (附带 SW_MAXIMIZE 兜底) ---
    static MaximizeOnStateMonitor(hwnd, state, forceRestore := false) {
        curMinMax := 0
        try curMinMax := WinGetMinMax("ahk_id " . hwnd)
        wrongMon := (curMinMax == 1 && state.mon > 0 && WindowTileManager.GetWindowMonitor(hwnd) != state.mon)

        if (curMinMax == -1 || wrongMon || (forceRestore && curMinMax != 0)) {
            try WinRestore("ahk_id " . hwnd)
            Sleep(20)
            curMinMax := 0
        }

        if (curMinMax != 1) {
            mwL := state.x, mwT := state.y, mwR := state.x + state.w, mwB := state.y + state.h
            if (state.mon > 0)
                try MonitorGetWorkArea(state.mon, &mwL, &mwT, &mwR, &mwB)
            try WinMove(mwL, mwT, mwR - mwL, mwB - mwT, "ahk_id " . hwnd)
            Sleep(20)
        }

        try WinMaximize("ahk_id " . hwnd)
        if (WinExist("ahk_id " . hwnd) && WinGetMinMax("ahk_id " . hwnd) != 1)
            DllCall("User32\ShowWindow", "Ptr", hwnd, "Int", 3) ; SW_MAXIMIZE 兜底
    }

    ; --- 将新窗口精准定位至原窗口继承的显示器、槽位、最大化或置顶状态 ---
    static ApplyInheritedSlotState(newHwnd, origHwnd, state, isClosingOrig := false) {
        if (!newHwnd || !WinExist("ahk_id " . newHwnd))
            return

        WindowTileManager.SuppressAutoTile(newHwnd, 3000)

        if (state.wasPinned && IsObject(state.pin)) {
            if (WindowTileManager.pinnedWindows.Has(origHwnd)) {
                WindowTileManager.pinnedWindows.Delete(origHwnd)
                if WinExist("ahk_id " . origHwnd) {
                    try WinSetAlwaysOnTop(0, "ahk_id " . origHwnd)
                }
            }

            if (WinGetMinMax("ahk_id " . newHwnd) != 0)
                try WinRestore("ahk_id " . newHwnd)

            try WinMove(state.x, state.y, state.w, state.h, "ahk_id " . newHwnd)
            try WinSetAlwaysOnTop(1, "ahk_id " . newHwnd)

            actW := 0, actH := 0
            try WinGetPos(,, &actW, &actH, "ahk_id " . newHwnd)

            WindowTileManager.pinnedWindows[newHwnd] := {
                mon: state.pin.mon,
                slotIdx: state.pin.slotIdx,
                slot: state.pin.slot,
                time: A_TickCount,
                w: (actW > 0 ? actW : state.w),
                h: (actH > 0 ? actH : state.h),
                graceTime: A_TickCount + 1500
            }

            if (!isClosingOrig && origHwnd && WinExist("ahk_id " . origHwnd)) {
                try WindowTileManager.EvacuateSlot(state.pin.mon, state.pin.slotIdx, newHwnd)
            }
        } else if (state.minMax == 1) {
            this.MaximizeOnStateMonitor(newHwnd, state)
        } else {
            if (WinGetMinMax("ahk_id " . newHwnd) != 0)
                try WinRestore("ahk_id " . newHwnd)

            try WinMove(state.x, state.y, state.w, state.h, "ahk_id " . newHwnd)
        }

        if (state.mon > 0 && state.slotIdx > 0) {
            WindowTileManager.slotLastActiveTime[state.mon . "_" . state.slotIdx] := A_TickCount
        }

        SysUtils.BringToTop(newHwnd)
    }

    ; --- 延迟复检：防止 Chrome 首帧自绘时回写上次默认窗口坐标覆盖继承槽位 ---
    static ReassertInheritedSlotState(newHwnd, state) {
        if (!newHwnd || !WinExist("ahk_id " . newHwnd))
            return

        if (state.minMax == 1) {
            curMinMax := 0
            try curMinMax := WinGetMinMax("ahk_id " . newHwnd)
            wrongMon := (curMinMax == 1 && state.mon > 0 && WindowTileManager.GetWindowMonitor(newHwnd) != state.mon)
            if (curMinMax != 1 || wrongMon) {
                this.MaximizeOnStateMonitor(newHwnd, state)
            }
        } else {
            cx := 0, cy := 0, cw := 0, ch := 0
            try WinGetPos(&cx, &cy, &cw, &ch, "ahk_id " . newHwnd)
            if (Abs(cx - state.x) > 8 || Abs(cy - state.y) > 8 || Abs(cw - state.w) > 8 || Abs(ch - state.h) > 8) {
                if (WinGetMinMax("ahk_id " . newHwnd) != 0)
                    try WinRestore("ahk_id " . newHwnd)
                try WinMove(state.x, state.y, state.w, state.h, "ahk_id " . newHwnd)
            }

            if (state.wasPinned && WindowTileManager.pinnedWindows.Has(newHwnd)) {
                actW := 0, actH := 0
                try WinGetPos(,, &actW, &actH, "ahk_id " . newHwnd)
                pData := WindowTileManager.pinnedWindows[newHwnd]
                if (actW > 0 && actH > 0) {
                    pData.w := actW
                    pData.h := actH
                }
                pData.graceTime := A_TickCount + 1000
            }
        }
        SysUtils.BringToTop(newHwnd)
    }
}
````

---

### 117. `Z-Modules\pwa-manager\PwaUiaHelper.ahk`

* **文件名**：`PwaUiaHelper.ahk`
* **相对路径**：`Z-Modules\pwa-manager\PwaUiaHelper.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\pwa-manager\PwaUiaHelper.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：140 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\pwa-manager\PwaUiaHelper.ahk
; 说明: Chromium 渲染子窗口探测、无障碍树唤醒与 Windows UIA 底层 COM 辅助工具
; ==============================================================================

class PwaUiaHelper {
    static UIA_CLSID := "{ff48dba4-60ef-4201-aa87-54103eef594e}"
    static UIA_IID   := "{30cbe57d-d9d0-452a-ab13-7ac5ac4825ee}"

    ; --- 创建 IUIAutomation COM 实例 ---
    static CreateUia() {
        return ComObject(this.UIA_CLSID, this.UIA_IID)
    }

    ; --- 构造 VT_I4 整型属性检索条件 ---
    static CreateIntCondition(uia, propId, intVal) {
        varType := Buffer(24, 0)
        NumPut("UShort", 3, varType, 0)     ; VT_I4
        NumPut("Int", intVal, varType, 8)
        pCond := 0
        ComCall(23, uia, "Int", propId, "Ptr", varType, "Ptr*", &pCond)
        return pCond
    }

    ; --- 查找所有 Chrome_RenderWidgetHostHWND 渲染子窗口 ---
    static GetChromeRenderHwnds(hwnd) {
        list := []
        child := 0
        Loop 8 {
            child := DllCall("User32\FindWindowExW", "Ptr", hwnd, "Ptr", child, "Str", "Chrome_RenderWidgetHostHWND", "Ptr", 0, "Ptr")
            if (!child)
                break
            list.Push(child)
        }
        return list
    }

    ; --- 发送非阻塞 WM_GETOBJECT 唤醒 Chromium 渲染器网页无障碍树 (kWebContents) ---
    static WakeChromiumAccessibility(hwnd, renderHwnds) {
        ; WM_GETOBJECT = 0x003D, SMTO_ABORTIFHUNG = 0x0002
        ; lParam = 1 (Chromium MSAA 唤醒信号), -4 (OBJID_CLIENT), -25 (UiaRootObjectId)
        res := 0
        for rh in renderHwnds {
            try DllCall("User32\SendMessageTimeoutW", "Ptr", rh, "UInt", 0x003D, "UPtr", 0, "Ptr", 1, "UInt", 0x0002, "UInt", 150, "UPtr*", &res)
            try DllCall("User32\SendMessageTimeoutW", "Ptr", rh, "UInt", 0x003D, "UPtr", 0, "Ptr", -4, "UInt", 0x0002, "UInt", 150, "UPtr*", &res)
            try DllCall("User32\SendMessageTimeoutW", "Ptr", rh, "UInt", 0x003D, "UPtr", 0, "Ptr", -25, "UInt", 0x0002, "UInt", 150, "UPtr*", &res)
        }
        try DllCall("User32\SendMessageTimeoutW", "Ptr", hwnd, "UInt", 0x003D, "UPtr", 0, "Ptr", 1, "UInt", 0x0002, "UInt", 150, "UPtr*", &res)
        try DllCall("User32\SendMessageTimeoutW", "Ptr", hwnd, "UInt", 0x003D, "UPtr", 0, "Ptr", -4, "UInt", 0x0002, "UInt", 150, "UPtr*", &res)
    }

    ; --- 校验 UIA 控件是否在屏幕上真实可见且非零尺寸 ---
    static IsUiaElementVisibleOnScreen(pElem) {
        if (!pElem)
            return false

        ; 1. 检查 UIA_IsOffscreenPropertyId (30022)
        outVar := Buffer(24, 0)
        if (ComCall(10, pElem, "Int", 30022, "Ptr", outVar) == 0) {
            isOffscreen := false
            if (NumGet(outVar, 0, "UShort") == 11) { ; VT_BOOL
                isOffscreen := (NumGet(outVar, 8, "Short") != 0)
            }
            DllCall("OleAut32\VariantClear", "Ptr", outVar)
            if (isOffscreen)
                return false
        }

        ; 2. 检查 BoundingRectangle 宽高必须 > 5px (过滤折叠/零尺寸占位控件)
        rectBuf := Buffer(16, 0)
        if (ComCall(43, pElem, "Ptr", rectBuf) == 0) {
            rL := NumGet(rectBuf, 0, "Int")
            rT := NumGet(rectBuf, 4, "Int")
            rR := NumGet(rectBuf, 8, "Int")
            rB := NumGet(rectBuf, 12, "Int")
            if ((rR - rL) > 5 && (rB - rT) > 5)
                return true
        }
        return false
    }

    ; --- 按 UIA ClassName 查找首个后代节点 ---
    static FindUiaElementByClassName(uia, pRoot, clsName) {
        bstr := DllCall("OleAut32\SysAllocString", "WStr", clsName, "Ptr")
        if !bstr
            return 0

        pFound := 0
        try {
            varCls := Buffer(24, 0)
            NumPut("UShort", 8, varCls, 0) ; VT_BSTR
            NumPut("Ptr", bstr, varCls, 8)

            pCond := 0
            ComCall(23, uia, "Int", 30012, "Ptr", varCls, "Ptr*", &pCond) ; UIA_ClassNamePropertyId
            if (pCond) {
                try {
                    ComCall(5, pRoot, "Int", 4, "Ptr", pCond, "Ptr*", &pFound) ; FindFirst(Descendants)
                } finally {
                    ObjRelease(pCond)
                }
            }
        } finally {
            DllCall("OleAut32\SysFreeString", "Ptr", bstr)
        }
        return pFound
    }

    ; --- 安全读取 UIA 字符串属性并释放 VARIANT ---
    static ReadUiaStringProp(pElem, propId) {
        val := ""
        outVar := Buffer(24, 0)
        if (ComCall(10, pElem, "Int", propId, "Ptr", outVar) == 0) {
            try {
                if (NumGet(outVar, 0, "UShort") == 8) { ; VT_BSTR
                    bstr := NumGet(outVar, 8, "Ptr")
                    if (bstr) {
                        val := StrGet(bstr, "UTF-16")
                    }
                }
            } finally {
                DllCall("OleAut32\VariantClear", "Ptr", outVar)
            }
        }
        return val
    }

    ; --- 依次尝试 UIA Value / LegacyIAccessibleValue 提取合法协议 URL ---
    static ExtractUrlFromUiaElement(pElem) {
        if !pElem
            return ""
        for propId in [30045, 30093] {
            val := Trim(this.ReadUiaStringProp(pElem, propId), " `t`r`n")
            if (val != "" && RegExMatch(val, "i)^[a-zA-Z][a-zA-Z0-9+\-.]*:"))
                return val
        }
        return ""
    }
}
````

---

### 118. `Z-Modules\pwa-manager\PwaUrlExtractor.ahk`

* **文件名**：`PwaUrlExtractor.ahk`
* **相对路径**：`Z-Modules\pwa-manager\PwaUrlExtractor.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\pwa-manager\PwaUrlExtractor.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：451 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\pwa-manager\PwaUrlExtractor.ahk
; 说明: 窗口形态精准识别 (标准 vs --app) 与三级 URL 提取引擎
;       通道 1: UIA Document 节点扫描 (30045 + 30093)
;       通道 2: MSAA IAccessible accValue(0)
;       通道 3: 标准窗口地址栏无痕复制 / PWA 应用菜单「复制网址」兜底
; ==============================================================================

class PwaUrlExtractor {
    ; --- 判定窗口形态并多通道提取当前页面 URL ---
    static DetectModeAndGetUrl(hwnd, &isAppWindow) {
        hasVisibleBrowserChrome := false
        hasWebAppToolbar := false
        omniboxUrl := ""

        ; 1. 先检查顶层框架控件 (严格校验可见性与非零尺寸，防止隐藏节点误判)
        this.InspectBrowserFrameUia(hwnd, &hasVisibleBrowserChrome, &hasWebAppToolbar, &omniboxUrl)

        title := ""
        try title := Trim(WinGetTitle("ahk_id " . hwnd))
        hasChromeTitleSuffix := RegExMatch(title, "i)\s-\sGoogle Chrome$") ? true : false

        if (hasVisibleBrowserChrome) {
            isAppWindow := false
        } else if (hasWebAppToolbar) {
            isAppWindow := true
        } else {
            isAppWindow := !hasChromeTitleSuffix
        }

        ; 2. 查找渲染子窗口并立即主动唤醒 Chromium 网页无障碍树
        renderHwnds := PwaUiaHelper.GetChromeRenderHwnds(hwnd)
        PwaUiaHelper.WakeChromiumAccessibility(hwnd, renderHwnds)

        ; 3. 通道 1 & 2：轮询 UIA 全量 Document 节点与 MSAA accValue(0)
        ;    首次唤醒 Chromium AXTree 为异步过程，最多给 ~950ms 缓冲（通常 1~2 轮即命中）
        bestSpecialUrl := ""
        maxLoops := isAppWindow ? 12 : 4
        Loop maxLoops {
            docUrl := this.ReadDocumentUrlViaUia(hwnd, renderHwnds)
            if (docUrl != "") {
                if RegExMatch(docUrl, "i)^https?://")
                    return docUrl
                if (bestSpecialUrl == "")
                    bestSpecialUrl := docUrl
            }

            msaaUrl := this.ReadUrlViaMsaa(hwnd, renderHwnds)
            if (msaaUrl != "") {
                if RegExMatch(msaaUrl, "i)^https?://")
                    return msaaUrl
                if (bestSpecialUrl == "")
                    bestSpecialUrl := msaaUrl
            }

            if (A_Index == 2 || A_Index == 5) {
                PwaUiaHelper.WakeChromiumAccessibility(hwnd, renderHwnds)
            }
            if (A_Index < maxLoops)
                Sleep(80)
        }

        if (bestSpecialUrl != "")
            return bestSpecialUrl

        ; 4. 通道 3：按窗口形态走专属兜底
        if (!isAppWindow) {
            if (omniboxUrl != "" && RegExMatch(omniboxUrl, "i)^[a-zA-Z][a-zA-Z0-9+\-.]*:")) {
                return Trim(omniboxUrl, " `t`r`n")
            }
            return this.ReadUrlViaAddressBarFallback(hwnd)
        } else {
            return this.ReadPwaUrlViaAppMenuFallback(hwnd)
        }
    }

    ; --- 探测 Chrome 顶层框架：区分标准窗口控件与 PWA 应用工具栏 ---
    static InspectBrowserFrameUia(hwnd, &hasVisibleBrowserChrome, &hasWebAppToolbar, &omniboxUrl) {
        hasVisibleBrowserChrome := false
        hasWebAppToolbar := false
        omniboxUrl := ""

        try {
            uia := PwaUiaHelper.CreateUia()
            if !uia
                return

            pRoot := 0
            ComCall(6, uia, "Ptr", hwnd, "Ptr*", &pRoot)
            if !pRoot
                return

            try {
                ; 1. 检查可见的地址栏 (OmniboxViewViews)
                pOmni := PwaUiaHelper.FindUiaElementByClassName(uia, pRoot, "OmniboxViewViews")
                if (pOmni) {
                    try {
                        if PwaUiaHelper.IsUiaElementVisibleOnScreen(pOmni) {
                            hasVisibleBrowserChrome := true
                            omniboxUrl := PwaUiaHelper.ReadUiaStringProp(pOmni, 30045)
                            if (omniboxUrl == "")
                                omniboxUrl := PwaUiaHelper.ReadUiaStringProp(pOmni, 30093)
                        }
                    } finally {
                        ObjRelease(pOmni)
                    }
                }

                ; 2. 检查可见的标签栏 (TabStrip)
                if (!hasVisibleBrowserChrome) {
                    pTabStrip := PwaUiaHelper.FindUiaElementByClassName(uia, pRoot, "TabStrip")
                    if (pTabStrip) {
                        try {
                            if PwaUiaHelper.IsUiaElementVisibleOnScreen(pTabStrip) {
                                hasVisibleBrowserChrome := true
                            }
                        } finally {
                            ObjRelease(pTabStrip)
                        }
                    }
                }

                ; 3. 检查 PWA / --app 专属工具栏或应用菜单按钮
                if (!hasVisibleBrowserChrome) {
                    for appCls in ["WebAppFrameToolbarView", "WebAppMenuButton"] {
                        pAppCtrl := PwaUiaHelper.FindUiaElementByClassName(uia, pRoot, appCls)
                        if (pAppCtrl) {
                            try {
                                if PwaUiaHelper.IsUiaElementVisibleOnScreen(pAppCtrl) {
                                    hasWebAppToolbar := true
                                    break
                                }
                            } finally {
                                ObjRelease(pAppCtrl)
                            }
                        }
                    }
                }
            } finally {
                ObjRelease(pRoot)
            }
        }
    }

    ; --- 通道 1：通过 UIA 遍历渲染子窗口及顶层窗口的所有 Document 节点提取 URL ---
    static ReadDocumentUrlViaUia(hwnd, renderHwnds) {
        bestSpecial := ""
        try {
            uia := PwaUiaHelper.CreateUia()
            if !uia
                return ""

            ; UIA_ControlTypePropertyId (30003) == UIA_DocumentControlTypeId (50030)
            pCondDoc := PwaUiaHelper.CreateIntCondition(uia, 30003, 50030)
            if !pCondDoc
                return ""

            try {
                targets := []
                for rh in renderHwnds
                    targets.Push(rh)
                targets.Push(hwnd)

                for target in targets {
                    pRoot := 0
                    try ComCall(6, uia, "Ptr", target, "Ptr*", &pRoot)
                    if !pRoot
                        continue

                    try {
                        rootUrl := PwaUiaHelper.ExtractUrlFromUiaElement(pRoot)
                        if (rootUrl != "") {
                            if RegExMatch(rootUrl, "i)^https?://")
                                return rootUrl
                            if (bestSpecial == "")
                                bestSpecial := rootUrl
                        }

                        ; 使用 TreeScope_Subtree (7) + FindAll 扫描所有 Document 节点，避免命中空白 iframe
                        pArr := 0
                        try ComCall(6, pRoot, "Int", 7, "Ptr", pCondDoc, "Ptr*", &pArr)
                        if (pArr) {
                            try {
                                arrLen := 0
                                ComCall(3, pArr, "Int*", &arrLen)
                                Loop Min(arrLen, 16) {
                                    pDoc := 0
                                    ComCall(4, pArr, "Int", A_Index - 1, "Ptr*", &pDoc)
                                    if !pDoc
                                        continue
                                    try {
                                        u := PwaUiaHelper.ExtractUrlFromUiaElement(pDoc)
                                        if (u != "") {
                                            if RegExMatch(u, "i)^https?://")
                                                return u
                                            if (bestSpecial == "" && !RegExMatch(u, "i)^about:blank$"))
                                                bestSpecial := u
                                        }
                                    } finally {
                                        ObjRelease(pDoc)
                                    }
                                }
                            } finally {
                                ObjRelease(pArr)
                            }
                        }
                    } finally {
                        ObjRelease(pRoot)
                    }
                }
            } finally {
                ObjRelease(pCondDoc)
            }
        }
        return bestSpecial
    }

    ; --- 通道 2：通过 MSAA IAccessible 直读 Chrome_RenderWidgetHostHWND 根文档 URL ---
    static ReadUrlViaMsaa(hwnd, renderHwnds) {
        bestSpecial := ""
        try {
            iidAcc := Buffer(16)
            DllCall("ole32\CLSIDFromString", "Str", "{618736E0-3C3D-11CF-810C-00AA00389B71}", "Ptr", iidAcc)

            targets := []
            for rh in renderHwnds
                targets.Push(rh)
            targets.Push(hwnd)

            for target in targets {
                pAcc := 0
                if (DllCall("oleacc\AccessibleObjectFromWindow", "Ptr", target, "UInt", 0xFFFFFFFC, "Ptr", iidAcc, "Ptr*", &pAcc) == 0 && pAcc) {
                    try {
                        acc := ComValue(9, pAcc)
                        try _ := acc.accName(0)
                        val := ""
                        try val := Trim(String(acc.accValue(0)), " `t`r`n")
                        if (val != "" && RegExMatch(val, "i)^[a-zA-Z][a-zA-Z0-9+\-.]*:")) {
                            if RegExMatch(val, "i)^https?://")
                                return val
                            if (bestSpecial == "" && !RegExMatch(val, "i)^about:blank$"))
                                bestSpecial := val
                        }
                    }
                }
            }
        }
        return bestSpecial
    }

    ; --- 通道 3（PWA 专属兜底）：通过 UIA 触发右上角应用菜单中的「复制网址 / Copy URL」 ---
    static ReadPwaUrlViaAppMenuFallback(hwnd) {
        url := ""

        try {
            uia := PwaUiaHelper.CreateUia()
            if !uia
                return ""

            pRoot := 0
            ComCall(6, uia, "Ptr", hwnd, "Ptr*", &pRoot)
            if !pRoot
                return ""

            pMenuBtn := 0
            try {
                for btnCls in ["WebAppMenuButton", "BrowserAppMenuButton", "AppMenuButton"] {
                    pCand := PwaUiaHelper.FindUiaElementByClassName(uia, pRoot, btnCls)
                    if (pCand) {
                        if PwaUiaHelper.IsUiaElementVisibleOnScreen(pCand) {
                            pMenuBtn := pCand
                            break
                        }
                        ObjRelease(pCand)
                    }
                }
            } finally {
                ObjRelease(pRoot)
            }

            if !pMenuBtn
                return ""

            ClipboardWatcher.SuppressAutoImage(1200)
            oldClip := SysUtils.SafeGetClipboardAll()

            menuOpened := false
            try {
                if (WinActive("A") != hwnd) {
                    SysUtils.BringToTop(hwnd)
                    WinWaitActive("ahk_id " . hwnd, , 0.6)
                    Sleep(30)
                }

                SysUtils.SafeSetClipboard("")

                ; 优先通过 InvokePattern (10000) 打开应用菜单
                pInvoke := 0
                try ComCall(16, pMenuBtn, "Int", 10000, "Ptr*", &pInvoke)
                if (pInvoke) {
                    try {
                        if (ComCall(3, pInvoke) == 0)
                            menuOpened := true
                    } finally {
                        ObjRelease(pInvoke)
                    }
                }

                ; 回退：使用 ExpandCollapsePattern (10005)
                if (!menuOpened) {
                    pExpand := 0
                    try ComCall(16, pMenuBtn, "Int", 10005, "Ptr*", &pExpand)
                    if (pExpand) {
                        try {
                            if (ComCall(3, pExpand) == 0)
                                menuOpened := true
                        } finally {
                            ObjRelease(pExpand)
                        }
                    }
                }

                if (menuOpened) {
                    Sleep(140)
                    clicked := false
                    Loop 5 {
                        if this.ClickChromeMenuCopyUrlItem(uia) {
                            clicked := true
                            break
                        }
                        Sleep(70)
                    }

                    if (clicked) {
                        if ClipWait(0.5, 1) {
                            url := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
                        }
                    } else {
                        SendEvent("{Esc}")
                        Sleep(30)
                    }
                }
            } finally {
                ObjRelease(pMenuBtn)
                SysUtils.SafeSetClipboard(oldClip)
            }
        }
        return url
    }

    ; --- 在当前可见的 Chrome 弹出菜单中定位并触发「复制网址 / Copy URL」 ---
    static ClickChromeMenuCopyUrlItem(uia) {
        ; UIA_ControlTypePropertyId (30003) == UIA_MenuItemControlTypeId (50011)
        pCondItem := PwaUiaHelper.CreateIntCondition(uia, 30003, 50011)
        if !pCondItem
            return false

        try {
            for winHwnd in WinGetList("ahk_exe chrome.exe") {
                if !WinExist("ahk_id " . winHwnd)
                    continue
                if !DllCall("User32\IsWindowVisible", "Ptr", winHwnd)
                    continue

                cls := ""
                try cls := WinGetClass("ahk_id " . winHwnd)
                if !InStr(cls, "Chrome_WidgetWin_")
                    continue

                pWinRoot := 0
                try ComCall(6, uia, "Ptr", winHwnd, "Ptr*", &pWinRoot)
                if !pWinRoot
                    continue

                try {
                    pArr := 0
                    try ComCall(6, pWinRoot, "Int", 4, "Ptr", pCondItem, "Ptr*", &pArr)
                    if !pArr
                        continue

                    try {
                        arrLen := 0
                        ComCall(3, pArr, "Int*", &arrLen)
                        Loop arrLen {
                            pItem := 0
                            ComCall(4, pArr, "Int", A_Index - 1, "Ptr*", &pItem)
                            if !pItem
                                continue
                            try {
                                itemName := Trim(PwaUiaHelper.ReadUiaStringProp(pItem, 30005))
                                if RegExMatch(itemName, "i)^(复制网址|复制链接|Copy URL)(\s|$|\()|复制网址|Copy URL") {
                                    pInvoke := 0
                                    try ComCall(16, pItem, "Int", 10000, "Ptr*", &pInvoke)
                                    if (pInvoke) {
                                        try {
                                            ComCall(3, pInvoke)
                                            return true
                                        } finally {
                                            ObjRelease(pInvoke)
                                        }
                                    }
                                }
                            } finally {
                                ObjRelease(pItem)
                            }
                        }
                    } finally {
                        ObjRelease(pArr)
                    }
                } finally {
                    ObjRelease(pWinRoot)
                }
            }
        } finally {
            ObjRelease(pCondItem)
        }
        return false
    }

    ; --- 标准窗口地址栏无痕兜底读 URL (临时屏蔽 ClipboardWatcher，读完恢复原剪贴板) ---
    static ReadUrlViaAddressBarFallback(hwnd) {
        url := ""

        ClipboardWatcher.SuppressAutoImage(750)
        oldClip := SysUtils.SafeGetClipboardAll()
        try {
            if (WinActive("A") != hwnd) {
                SysUtils.BringToTop(hwnd)
                WinWaitActive("ahk_id " . hwnd, , 0.6)
                Sleep(30)
            }

            SysUtils.SafeSetClipboard("")
            SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
            Sleep(20)
            SendEvent("{Ctrl Down}l{Ctrl Up}")
            Sleep(65)
            SendEvent("{Ctrl Down}c{Ctrl Up}")

            if ClipWait(0.35, 1) {
                url := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
            }
            SendEvent("{Esc}")
            Sleep(20)
        } finally {
            SysUtils.SafeSetClipboard(oldClip)
        }
        return url
    }
}
````

---

### 119. `Z-Modules\pwa-manager\PwaWindowGuard.ahk`

* **文件名**：`PwaWindowGuard.ahk`
* **相对路径**：`Z-Modules\pwa-manager\PwaWindowGuard.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\pwa-manager\PwaWindowGuard.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：196 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\pwa-manager\PwaWindowGuard.ahk
; 说明: Chrome 路径解析、目标顶层窗口定位、窗口合法性拦截与目标 URL 协议校验
; ==============================================================================

class PwaWindowGuard {
    ; --- 解析 Chrome 可执行文件路径 ---
    static ResolveChromeExe() {
        global PATH_Chrome
        if (IsSet(PATH_Chrome) && PATH_Chrome != "" && FileExist(PATH_Chrome))
            return PATH_Chrome

        defaultChrome := "C:\Program Files\Google\Chrome\Application\chrome.exe"
        if FileExist(defaultChrome)
            return defaultChrome

        return "chrome.exe"
    }

    ; --- 穿透子控件获取顶层根窗口句柄 ---
    static GetRootHwnd(hwnd) {
        rootHwnd := DllCall("User32\GetAncestor", "Ptr", hwnd, "UInt", 2, "Ptr")
        return (rootHwnd && WinExist("ahk_id " . rootHwnd)) ? rootHwnd : hwnd
    }

    ; --- 解析目标 Chrome 窗口 (快捷键取前台；悬浮图标支持前台 -> 最近焦点 -> 鼠标下方) ---
    static ResolveTargetChromeHwnd(fromFloatingIcon := false) {
        global g_LastActiveTargetWin

        actHwnd := WinActive("A")
        if (!fromFloatingIcon) {
            return actHwnd
        }

        if this.IsChromeTopWindow(actHwnd)
            return actHwnd

        if (IsSet(g_LastActiveTargetWin) && g_LastActiveTargetWin && this.IsChromeTopWindow(g_LastActiveTargetWin))
            return g_LastActiveTargetWin

        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)

        hoverHwnd := GetTargetWindowUnderMouse(mX, mY)
        if this.IsChromeTopWindow(hoverHwnd)
            return hoverHwnd

        return actHwnd
    }

    static IsChromeTopWindow(hwnd) {
        if (!hwnd || !WinExist("ahk_id " . hwnd))
            return false

        hwnd := this.GetRootHwnd(hwnd)
        try {
            if (StrLower(WinGetProcessName("ahk_id " . hwnd)) != "chrome.exe")
                return false
            return (WinGetClass("ahk_id " . hwnd) == "Chrome_WidgetWin_1")
        }
        return false
    }

    ; --- 严格校验窗口合法性并拦截特殊 Chrome 窗口 ---
    static ValidateChromeWindow(&hwnd, &errMsg) {
        errMsg := ""
        if (!hwnd || !WinExist("ahk_id " . hwnd)) {
            errMsg := "⚠️ 未检测到可转换的窗口"
            return false
        }

        hwnd := this.GetRootHwnd(hwnd)

        proc := ""
        cls  := ""
        try {
            proc := StrLower(WinGetProcessName("ahk_id " . hwnd))
            cls  := WinGetClass("ahk_id " . hwnd)
        } catch {
            errMsg := "⚠️ 读取窗口信息失败"
            return false
        }

        if (proc != "chrome.exe") {
            errMsg := "⚠️ 当前窗口不是 Chrome 浏览器"
            return false
        }

        if (cls != "Chrome_WidgetWin_1") {
            errMsg := "🚫 已拦截：非 Chrome 主窗口"
            return false
        }

        ; 拦截子弹窗、扩展浮窗与工具条窗口
        owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
        if (owner != 0) {
            errMsg := "🚫 已拦截：子弹窗/扩展浮窗不支持转换"
            return false
        }

        exStyle := 0
        try exStyle := WinGetExStyle("ahk_id " . hwnd)
        if ((exStyle & 0x00000080) && !(exStyle & 0x00040000)) {
            errMsg := "🚫 已拦截：工具浮窗不支持转换"
            return false
        }

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        if (minMax == -1) {
            errMsg := "⚠️ 窗口已最小化，请先恢复后再转换"
            return false
        }

        ww := 0, wh := 0
        try WinGetPos(,, &ww, &wh, "ahk_id " . hwnd)
        if (ww < 200 || wh < 150) {
            errMsg := "🚫 已拦截：微型浮窗不支持转换"
            return false
        }

        title := ""
        try title := Trim(WinGetTitle("ahk_id " . hwnd))
        if (title == "") {
            errMsg := "🚫 已拦截：无效空白窗口"
            return false
        }

        ; 拦截开发者工具 (DevTools)
        if RegExMatch(title, "i)^(DevTools|开发者工具)(\s|-|$)") {
            errMsg := "🚫 已拦截：开发者工具窗口不支持转换"
            return false
        }

        ; 拦截画中画 (Picture-in-Picture)
        if RegExMatch(title, "i)^(Picture in picture|Picture-in-Picture|画中画)(\s|$)") {
            errMsg := "🚫 已拦截：画中画窗口不支持转换"
            return false
        }

        ; 拦截无痕模式与访客模式窗口
        if RegExMatch(title, "i)(Incognito|无痕|\(Guest\)|（访客）|\s-\sGuest$|\s-\s访客$)") {
            errMsg := "🚫 已拦截：无痕/访客窗口不支持转换"
            return false
        }

        return true
    }

    ; --- 校验目标 URL，拦截浏览器内置页面与非法协议 ---
    static ValidateTargetUrl(url, &errMsg) {
        errMsg := ""
        cleanUrl := Trim(url, " `t`r`n")
        if (cleanUrl == "") {
            errMsg := "🚫 已拦截：当前为空白页或无法读取网页地址"
            return false
        }

        if RegExMatch(cleanUrl, "i)^(chrome|chrome-extension|chrome-search|chrome-untrusted|devtools|edge|about|view-source|javascript|data|blob):") {
            errMsg := "🚫 已拦截：浏览器内置/特殊页面不支持转换"
            return false
        }

        if RegExMatch(cleanUrl, "i)^file://") {
            errMsg := "🚫 已拦截：本地文件页面不支持转换"
            return false
        }

        if !RegExMatch(cleanUrl, "i)^https?://") {
            errMsg := "🚫 已拦截：仅支持普通网页 (http/https) 转换"
            return false
        }

        return true
    }

    ; --- 采集当前全部 Chrome 顶层主窗口句柄 ---
    static GetAllChromeTopWindows() {
        winMap := Map()
        try {
            for hwnd in WinGetList("ahk_class Chrome_WidgetWin_1") {
                if !WinExist("ahk_id " . hwnd)
                    continue
                proc := ""
                try proc := StrLower(WinGetProcessName("ahk_id " . hwnd))
                if (proc == "chrome.exe") {
                    winMap[hwnd] := true
                }
            }
        }
        return winMap
    }
}
````

---

### 120. `Z-Modules\sitesearch\SsAiUpload.ahk`

* **文件名**：`SsAiUpload.ahk`
* **相对路径**：`Z-Modules\sitesearch\SsAiUpload.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\sitesearch\SsAiUpload.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：711 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\sitesearch\SsAiUpload.ahk
; 说明: Gemini / Claude / ChatGPT (OpenAI) 多模态自动投递与窗口 / UIA 焦点探测
; ==============================================================================

TriggerPromptUploadFromClipboard(*) {
    global g_LastCopiedText, g_IsTextReady
    clipText := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
    if (clipText != "") {
        g_LastCopiedText := clipText
        g_IsTextReady    := true
    }
    TriggerPromptUpload()
}

TriggerPromptUpload(*) {
    global g_LastCopiedText, g_SavedImageClip, g_LastImageCopyTime, PATH_ActivePrompt, PATH_Chrome
    RadialCluster.HideAll()
    
    srcText := (g_LastCopiedText != "") ? g_LastCopiedText : SysUtils.SafeGetClipboard()
    template := (FileExist(PATH_ActivePrompt)) ? FileRead(PATH_ActivePrompt, "UTF-8") : "{text}"
    finalText := Trim(StrReplace(template, "{text}", srcText), " `t`r`n")
    
    if (finalText != "") {
        RecordGeminiHistory(finalText)
    }
    
    existingWins := Map()
    try {
        for hwnd in WinGetList("Gemini")
            existingWins[hwnd] := true
    }
    
    Run('"' PATH_Chrome '" --new-window --app="https://gemini.google.com/app"')
    
    newHwnd := 0
    startTime := A_TickCount
    while (A_TickCount - startTime < 10000) {
        try {
            for hwnd in WinGetList("Gemini") {
                if !existingWins.Has(hwnd) {
                    newHwnd := hwnd
                    break 2  
                }
            }
        }
        Sleep(150)
    }
    
    if (newHwnd) {
        WinActivate("ahk_id " newHwnd)
        WinWaitActive("ahk_id " newHwnd, , 3)
        Sleep(2500) 
        
        Loop 3 {
            WinActivate("ahk_id " newHwnd) 
            Send("{Esc}")
            Sleep(100)
            Send("gi")
            Sleep(400)
        }
        
        oldClip := SysUtils.SafeGetClipboardAll()
        hasImg  := (g_LastImageCopyTime > 0 && (A_TickCount - g_LastImageCopyTime) < 8000)
        
        if (hasImg && g_SavedImageClip != "") {
            SysUtils.SafeSetClipboard(g_SavedImageClip)
            if ClipWait(1, 1) {
                Sleep(100)
                Send("^v")
                Sleep(2000) 
            }
        }
        
        if (finalText != "") {
            SysUtils.SafeSetClipboard(finalText)
            if ClipWait(1) {
                Sleep(100)
                Send("^v")
                Sleep(800) 
            }
        }
        
        Sleep(300)
        SysUtils.SafeSetClipboard(oldClip)
    } else {
        SysUtils.ShowTip("打开 Gemini 新窗口超时，请重试。", 2000)
    }
}

TriggerUpload(*) {
    global g_IsImageReady, g_IsTextReady, g_SavedImageClip, g_LastImageCopyTime, g_LastCopiedText, URL_Gemini, PATH_Chrome
    RadialCluster.HideAll()
    g_IsImageReady := false
    g_IsTextReady  := false
    
    try {
        SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
        Sleep(30)

        oldMode := A_TitleMatchMode
        SetTitleMatchMode(2)
        targetTitle := "Gemini"
        
        if WinActive(targetTitle) {
            if !IsGeminiInputFocused() {
                Send("gi")
                Sleep(150)
                Send("^{End}")
                Sleep(60)
            }
        } else if WinExist(targetTitle) {
            WinActivate(targetTitle)
            WinWaitActive(targetTitle, , 2)
            Sleep(100)
            if !IsGeminiInputFocused() {
                Send("gi")
                Sleep(150)
                Send("^{End}")
                Sleep(60)
            }
        } else {
            browserExe := (PATH_Chrome != "" && FileExist(PATH_Chrome)) ? ('"' PATH_Chrome '"') : "chrome.exe"
            Run(browserExe ' --app="' URL_Gemini '"')
            if WinWait(targetTitle, , 6) {
                WinActivate(targetTitle)
                WinWaitActive(targetTitle, , 2)
                Sleep(2000)
                Send("{Esc}")
                Sleep(60)
                Send("gi")
                Sleep(300)
            } else {
                Sleep(1000)
            }
        }
        SetTitleMatchMode(oldMode)

        hasRecentImg := (IsSet(g_SavedImageClip) && g_SavedImageClip != "" && (g_LastImageCopyTime > 0 && (A_TickCount - g_LastImageCopyTime < 8000)))
        if (hasRecentImg) {
            SysUtils.SafeSetClipboard(g_SavedImageClip)
            ClipWait(0.5, 1)
            Sleep(80)
        } else if (SysUtils.SafeGetClipboard() == "" && IsSet(g_LastCopiedText) && g_LastCopiedText != "") {
            SysUtils.SafeSetClipboard(g_LastCopiedText)
            ClipWait(0.5, 1)
            Sleep(50)
        }

        SendEvent("{Blind}{Ctrl Down}v{Ctrl Up}")
        Sleep(200)

    } catch as err {
        MsgBox("无法启动或投递至 Gemini：`n" . err.Message, "启动错误")
    }
}

IsGeminiInputFocused() {
    try {
        uia := ComObject("{ff48dba4-60ef-4201-aa87-54103eef594e}", "{30cbe57d-d9d0-452a-ab13-7ac5ac4825ee}")
        if !uia
            return false

        pElem := 0
        ComCall(8, uia, "Ptr*", &pElem)
        if !pElem
            return false

        try {
            ctrlType := 0
            if (ComCall(21, pElem, "Int*", &ctrlType) == 0 && ctrlType == 50004)
                return true
        } finally {
            ObjRelease(pElem)
        }
    }
    return false
}

TriggerUploadNewWindow(customText := "", autoSend := false) {
    global g_LastCopiedText, g_SavedImageClip, g_LastImageCopyTime, g_IsImageReady, g_IsTextReady, URL_Gemini, PATH_Chrome
    RadialCluster.HideAll()
    g_IsImageReady := false
    g_IsTextReady  := false

    srcText := (customText != "") ? customText : ((g_LastCopiedText != "") ? g_LastCopiedText : SysUtils.SafeGetClipboard())
    hasImg  := (customText == "") && ((g_LastImageCopyTime > 0 && (A_TickCount - g_LastImageCopyTime) < 8000 && g_SavedImageClip != "")
            || DllCall("IsClipboardFormatAvailable", "UInt", 2)
            || DllCall("IsClipboardFormatAvailable", "UInt", 8)
            || DllCall("IsClipboardFormatAvailable", "UInt", 17)
            || DllCall("IsClipboardFormatAvailable", "UInt", 15))

    if (hasImg && customText == "")
        srcText := ""

    if (srcText == "" && !hasImg && SysUtils.SafeGetClipboard() == "") {
        SysUtils.ShowTip("⚠️ 剪贴板中无有效内容", 1500)
        return
    }

    existingWins := Map()
    try {
        for hwnd in WinGetList("Gemini")
            existingWins[hwnd] := true
    }

    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"
    try {
        Run(browserExe ' --new-window --app="' URL_Gemini '"')
    } catch as err {
        MsgBox("无法启动 Gemini，请检查路径。`n" . URL_Gemini, "启动错误")
        return
    }

    newHwnd := 0
    startTime := A_TickCount
    while (A_TickCount - startTime < 10000) {
        try {
            for hwnd in WinGetList("Gemini") {
                if !existingWins.Has(hwnd) {
                    newHwnd := hwnd
                    break 2
                }
            }
        }
        Sleep(150)
    }

    if (newHwnd) {
        WinActivate("ahk_id " newHwnd)
        WinWaitActive("ahk_id " newHwnd, , 3)
        Sleep(2500)

        Loop 3 {
            WinActivate("ahk_id " newHwnd)
            Send("{Esc}")
            Sleep(100)
            Send("gi")
            Sleep(400)
        }

        oldClip := SysUtils.SafeGetClipboardAll()

        if (hasImg) {
            if (g_SavedImageClip != "") {
                SysUtils.SafeSetClipboard(g_SavedImageClip)
            }
            if ClipWait(1, 1) {
                Sleep(100)
                Send("^v")
                Sleep(2000)
            }
        }

        if (srcText != "") {
            SysUtils.SafeSetClipboard(srcText)
            if ClipWait(1) {
                Sleep(100)
                Send("^v")
                Sleep(800)
            }
        } else if (!hasImg && SysUtils.SafeGetClipboard() != "") {
            Send("^v")
            Sleep(400)
        }

        if (autoSend) {
            SendEvent("{Ctrl down}{Enter}{Ctrl up}")
            Sleep(400)
        }

        SysUtils.SafeSetClipboard(oldClip)
    } else {
        SysUtils.ShowTip("打开 Gemini 新窗口超时，请重试。", 2000)
    }
}

; ==============================================================================
;   【Claude (cladue.png) 悬浮图标：完全复刻 Gemini 左键当前窗口 / 右键新窗口投递】
; ==============================================================================

TriggerClaudeUpload(*) {
    global g_IsImageReady, g_IsTextReady, g_SavedImageClip, g_LastImageCopyTime, g_LastCopiedText, URL_Claude, PATH_Chrome
    RadialCluster.HideAll()
    g_IsImageReady := false
    g_IsTextReady  := false
    
    try {
        SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
        Sleep(30)

        oldMode := A_TitleMatchMode
        SetTitleMatchMode(2)
        targetTitle := "Claude"
        
        if WinActive(targetTitle) {
            if !IsGeminiInputFocused() {
                Send("gi")
                Sleep(150)
                Send("^{End}")
                Sleep(60)
            }
        } else if WinExist(targetTitle) {
            WinActivate(targetTitle)
            WinWaitActive(targetTitle, , 2)
            Sleep(100)
            if !IsGeminiInputFocused() {
                Send("gi")
                Sleep(150)
                Send("^{End}")
                Sleep(60)
            }
        } else {
            browserExe := (PATH_Chrome != "" && FileExist(PATH_Chrome)) ? ('"' PATH_Chrome '"') : "chrome.exe"
            Run(browserExe ' --app="' URL_Claude '"')
            if WinWait(targetTitle, , 6) {
                WinActivate(targetTitle)
                WinWaitActive(targetTitle, , 2)
                Sleep(2000)
                Send("{Esc}")
                Sleep(60)
                Send("gi")
                Sleep(300)
            } else {
                Sleep(1000)
            }
        }
        SetTitleMatchMode(oldMode)

        hasRecentImg := (IsSet(g_SavedImageClip) && g_SavedImageClip != "" && (g_LastImageCopyTime > 0 && (A_TickCount - g_LastImageCopyTime < 8000)))
        if (hasRecentImg) {
            SysUtils.SafeSetClipboard(g_SavedImageClip)
            ClipWait(0.5, 1)
            Sleep(80)
        } else if (SysUtils.SafeGetClipboard() == "" && IsSet(g_LastCopiedText) && g_LastCopiedText != "") {
            SysUtils.SafeSetClipboard(g_LastCopiedText)
            ClipWait(0.5, 1)
            Sleep(50)
        }

        SendEvent("{Blind}{Ctrl Down}v{Ctrl Up}")
        Sleep(200)

    } catch as err {
        MsgBox("无法启动或投递至 Claude：`n" . err.Message, "启动错误")
    }
}

TriggerClaudeUploadNewWindow(customText := "", autoSend := false) {
    global g_LastCopiedText, g_SavedImageClip, g_LastImageCopyTime, g_IsImageReady, g_IsTextReady, URL_Claude, PATH_Chrome
    RadialCluster.HideAll()
    g_IsImageReady := false
    g_IsTextReady  := false

    srcText := (customText != "") ? customText : ((g_LastCopiedText != "") ? g_LastCopiedText : SysUtils.SafeGetClipboard())
    hasImg  := (customText == "") && ((g_LastImageCopyTime > 0 && (A_TickCount - g_LastImageCopyTime) < 8000 && g_SavedImageClip != "")
            || DllCall("IsClipboardFormatAvailable", "UInt", 2)
            || DllCall("IsClipboardFormatAvailable", "UInt", 8)
            || DllCall("IsClipboardFormatAvailable", "UInt", 17)
            || DllCall("IsClipboardFormatAvailable", "UInt", 15))

    if (hasImg && customText == "")
        srcText := ""

    if (srcText == "" && !hasImg && SysUtils.SafeGetClipboard() == "") {
        SysUtils.ShowTip("⚠️ 剪贴板中无有效内容", 1500)
        return
    }

    existingWins := Map()
    try {
        for hwnd in WinGetList("Claude")
            existingWins[hwnd] := true
    }

    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"
    try {
        Run(browserExe ' --new-window --app="' URL_Claude '"')
    } catch as err {
        MsgBox("无法启动 Claude，请检查路径。`n" . URL_Claude, "启动错误")
        return
    }

    newHwnd := 0
    startTime := A_TickCount
    while (A_TickCount - startTime < 10000) {
        try {
            for hwnd in WinGetList("Claude") {
                if !existingWins.Has(hwnd) {
                    newHwnd := hwnd
                    break 2
                }
            }
        }
        Sleep(150)
    }

    if (newHwnd) {
        WinActivate("ahk_id " newHwnd)
        WinWaitActive("ahk_id " newHwnd, , 3)
        Sleep(2500)

        Loop 3 {
            WinActivate("ahk_id " newHwnd)
            Send("{Esc}")
            Sleep(100)
            Send("gi")
            Sleep(400)
        }

        oldClip := SysUtils.SafeGetClipboardAll()

        if (hasImg) {
            if (g_SavedImageClip != "") {
                SysUtils.SafeSetClipboard(g_SavedImageClip)
            }
            if ClipWait(1, 1) {
                Sleep(100)
                Send("^v")
                Sleep(2000)
            }
        }

        if (srcText != "") {
            SysUtils.SafeSetClipboard(srcText)
            if ClipWait(1) {
                Sleep(100)
                Send("^v")
                Sleep(800)
            }
        } else if (!hasImg && SysUtils.SafeGetClipboard() != "") {
            Send("^v")
            Sleep(400)
        }

        if (autoSend) {
            SendEvent("{Ctrl down}{Enter}{Ctrl up}")
            Sleep(400)
        }

        SysUtils.SafeSetClipboard(oldClip)
    } else {
        SysUtils.ShowTip("打开 Claude 新窗口超时，请重试。", 2000)
    }
}

; ==============================================================================
;   【ChatGPT (OpenAI) 悬浮图标左键当前窗口投递 / 右键普通新对话投递】
; ==============================================================================

FindChatGPTWindow() {
    oldMode := A_TitleMatchMode
    SetTitleMatchMode(2)
    try {
        ; 1. 优先匹配标题包含 "ChatGPT" 的浏览器窗口
        for hwnd in WinGetList("ChatGPT") {
            if !WinExist("ahk_id " . hwnd)
                continue
            proc := ""
            try proc := StrLower(WinGetProcessName("ahk_id " . hwnd))
            if (proc == "chrome.exe" || proc == "msedge.exe" || proc == "firefox.exe") {
                return hwnd
            }
        }
        if (hwnd := WinExist("ChatGPT")) {
            return hwnd
        }

        ; 2. 兜底：ChatGPT 进入历史对话后标题会变为对话摘要，通过 UIA 探测页面 URL 是否包含 chatgpt.com
        for hwnd in WinGetList("ahk_exe chrome.exe") {
            if !WinExist("ahk_id " . hwnd)
                continue
            cls := ""
            try cls := WinGetClass("ahk_id " . hwnd)
            if (cls != "Chrome_WidgetWin_1")
                continue
            pageUrl := GetBrowserWindowUrlUia(hwnd)
            if InStr(pageUrl, "chatgpt.com") {
                return hwnd
            }
        }
    } finally {
        SetTitleMatchMode(oldMode)
    }
    return 0
}

GetBrowserWindowUrlUia(hwnd) {
    url := ""
    try {
        uia := ComObject("{ff48dba4-60ef-4201-aa87-54103eef594e}", "{30cbe57d-d9d0-452a-ab13-7ac5ac4825ee}")
        if !uia
            return ""

        pRoot := 0
        ComCall(6, uia, "Ptr", hwnd, "Ptr*", &pRoot)
        if !pRoot
            return ""

        try {
            varType := Buffer(24, 0)
            NumPut("UShort", 3, varType, 0)
            NumPut("Int", 50030, varType, 8)

            pCond := 0
            ComCall(23, uia, "Int", 30003, "Ptr", varType, "Ptr*", &pCond)
            if !pCond
                return ""

            try {
                pDoc := 0
                ComCall(5, pRoot, "Int", 4, "Ptr", pCond, "Ptr*", &pDoc)
                if !pDoc
                    return ""

                try {
                    outVar := Buffer(24, 0)
                    if (ComCall(10, pDoc, "Int", 30045, "Ptr", outVar) == 0) {
                        vt := NumGet(outVar, 0, "UShort")
                        if (vt == 8) {
                            bstr := NumGet(outVar, 8, "Ptr")
                            if (bstr) {
                                url := StrGet(bstr, "UTF-16")
                                DllCall("OleAut32\SysFreeString", "Ptr", bstr)
                            }
                        }
                    }
                } finally {
                    ObjRelease(pDoc)
                }
            } finally {
                ObjRelease(pCond)
            }
        } finally {
            ObjRelease(pRoot)
        }
    }
    return url
}

TriggerOpenAIUpload(*) {
    global g_IsImageReady, g_IsTextReady, g_SavedImageClip, g_LastImageCopyTime, g_LastCopiedText, URL_ChatGPT, PATH_Chrome
    RadialCluster.HideAll()
    g_IsImageReady := false
    g_IsTextReady  := false

    try {
        SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
        Sleep(30)

        targetHwnd := FindChatGPTWindow()
        if (targetHwnd && WinExist("ahk_id " . targetHwnd)) {
            if (WinActive("A") != targetHwnd) {
                SysUtils.BringToTop(targetHwnd)
                WinActivate("ahk_id " . targetHwnd)
                WinWaitActive("ahk_id " . targetHwnd, , 2)
                Sleep(100)
            }
            SendEvent("{Shift Down}{Esc}{Shift Up}")
            Sleep(140)
            SendEvent("^{End}")
            Sleep(60)
        } else {
            existingWins := Map()
            try {
                for hwnd in WinGetList("ahk_exe chrome.exe")
                    existingWins[hwnd] := true
            }

            browserExe := (PATH_Chrome != "" && FileExist(PATH_Chrome)) ? ('"' PATH_Chrome '"') : "chrome.exe"
            Run(browserExe ' --app="' URL_ChatGPT '"')

            newHwnd := 0
            startTime := A_TickCount
            while (A_TickCount - startTime < 8000) {
                try {
                    for hwnd in WinGetList("ahk_exe chrome.exe") {
                        if !existingWins.Has(hwnd) {
                            newHwnd := hwnd
                            break 2
                        }
                    }
                }
                Sleep(120)
            }

            if (newHwnd && WinExist("ahk_id " . newHwnd)) {
                SysUtils.BringToTop(newHwnd)
                WinActivate("ahk_id " . newHwnd)
                WinWaitActive("ahk_id " . newHwnd, , 2)
                Sleep(2000)
                SendEvent("{Shift Down}{Esc}{Shift Up}")
                Sleep(200)
            } else {
                Sleep(1500)
            }
        }

        hasRecentMedia := (IsSet(g_SavedImageClip) && g_SavedImageClip != "" && (g_LastImageCopyTime > 0 && (A_TickCount - g_LastImageCopyTime < 8000)))
        if (hasRecentMedia) {
            SysUtils.SafeSetClipboard(g_SavedImageClip)
            ClipWait(0.5, 1)
            Sleep(80)
        } else if (SysUtils.SafeGetClipboard() == "" && IsSet(g_LastCopiedText) && g_LastCopiedText != "") {
            SysUtils.SafeSetClipboard(g_LastCopiedText)
            ClipWait(0.5, 1)
            Sleep(50)
        }

        SendEvent("{Blind}{Ctrl Down}v{Ctrl Up}")
        Sleep(200)
    } catch as err {
        MsgBox("无法启动或投递至 ChatGPT：`n" . err.Message, "启动错误")
    }
}

TriggerOpenAIUploadNewWindow(customText := "", autoSend := false) {
    global g_LastCopiedText, g_SavedImageClip, g_LastImageCopyTime, g_IsImageReady, g_IsTextReady, URL_ChatGPT, PATH_Chrome
    RadialCluster.HideAll()
    g_IsImageReady := false
    g_IsTextReady  := false

    hasMedia := (customText == "") && ((g_LastImageCopyTime > 0 && (A_TickCount - g_LastImageCopyTime) < 8000 && g_SavedImageClip != "")
             || DllCall("IsClipboardFormatAvailable", "UInt", 2)
             || DllCall("IsClipboardFormatAvailable", "UInt", 8)
             || DllCall("IsClipboardFormatAvailable", "UInt", 17)
             || DllCall("IsClipboardFormatAvailable", "UInt", 15))

    srcText := hasMedia ? "" : ((customText != "") ? customText : ((g_LastCopiedText != "") ? g_LastCopiedText : SysUtils.SafeGetClipboard()))

    if (srcText == "" && !hasMedia && SysUtils.SafeGetClipboard() == "") {
        SysUtils.ShowTip("⚠️ 剪贴板中无有效内容", 1500)
        return
    }

    existingWins := Map()
    try {
        for hwnd in WinGetList("ahk_exe chrome.exe")
            existingWins[hwnd] := true
    }

    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"
    try {
        Run(browserExe ' --new-window --app="' URL_ChatGPT '"')
    } catch as err {
        MsgBox("无法启动 ChatGPT，请检查路径。`n" . URL_ChatGPT, "启动错误")
        return
    }

    newHwnd := 0
    startTime := A_TickCount
    while (A_TickCount - startTime < 10000) {
        try {
            for hwnd in WinGetList("ahk_exe chrome.exe") {
                if !existingWins.Has(hwnd) {
                    newHwnd := hwnd
                    break 2
                }
            }
        }
        Sleep(150)
    }

    if (newHwnd && WinExist("ahk_id " . newHwnd)) {
        SysUtils.BringToTop(newHwnd)
        WinActivate("ahk_id " newHwnd)
        WinWaitActive("ahk_id " newHwnd, , 3)
        Sleep(2200)

        Loop 2 {
            WinActivate("ahk_id " newHwnd)
            SendEvent("{Shift Down}{Esc}{Shift Up}")
            Sleep(250)
        }

        oldClip := SysUtils.SafeGetClipboardAll()

        if (hasMedia) {
            if (g_SavedImageClip != "") {
                SysUtils.SafeSetClipboard(g_SavedImageClip)
            }
            if ClipWait(1, 1) {
                Sleep(100)
                SendEvent("{Blind}{Ctrl Down}v{Ctrl Up}")
                Sleep(1600)
            }
        }

        if (srcText != "") {
            SysUtils.SafeSetClipboard(srcText)
            if ClipWait(1) {
                Sleep(100)
                SendEvent("{Blind}{Ctrl Down}v{Ctrl Up}")
                Sleep(600)
            }
        } else if (!hasMedia && SysUtils.SafeGetClipboard() != "") {
            SendEvent("{Blind}{Ctrl Down}v{Ctrl Up}")
            Sleep(400)
        }

        if (autoSend) {
            SendEvent("{Enter}")
            Sleep(400)
        }

        SysUtils.SafeSetClipboard(oldClip)
    } else {
        SysUtils.ShowTip("打开 ChatGPT 新窗口超时，请重试。", 2000)
    }
}
````

---

### 121. `Z-Modules\sitesearch\SsDesktopTools.ahk`

* **文件名**：`SsDesktopTools.ahk`
* **相对路径**：`Z-Modules\sitesearch\SsDesktopTools.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\sitesearch\SsDesktopTools.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：98 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\sitesearch\SsDesktopTools.ahk
; 说明: 截图/贴图/OCR 工具 (PixPin / PowerToys OCR / Snipaste) 与本地双引擎搜索 (Everything / AnyTXT)
; ==============================================================================

TriggerPixPin(*) {
    RadialCluster.HideAll()
    if (GetKeyState("Ctrl", "P") || GetKeyState("Shift", "P") || GetKeyState("Alt", "P"))
        SendInput("{Blind}{Ctrl Up}{Shift Up}{Alt Up}")
    SendInput("^1")
}

TriggerPowerToysOCR(*) {
    RadialCluster.HideAll()
    Sleep(60)
    SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
    Sleep(30)
    SendEvent("{LWin Down}{LShift Down}")
    Sleep(30)
    SendEvent("{Blind}t")
    Sleep(30)
    SendEvent("{LShift Up}{LWin Up}")
}

TriggerSnipastePin(*) {
    RadialCluster.HideAll()
    if (GetKeyState("Ctrl", "P") || GetKeyState("Shift", "P") || GetKeyState("Alt", "P"))
        SendInput("{Blind}{Ctrl Up}{Shift Up}{Alt Up}")
    SendInput("!+;")
}

TriggerSnipasteSnip(*) {
    RadialCluster.HideAll()
    if (GetKeyState("Ctrl", "P") || GetKeyState("Shift", "P") || GetKeyState("Alt", "P"))
        SendInput("{Blind}{Ctrl Up}{Shift Up}{Alt Up}")
    SendInput("!;")
}

TriggerSnipaste(*) => TriggerSnipastePin()

TriggerEverythingSearch(*) {
    RadialCluster.HideAll()
    SearchEverythingWithClipboard()
}

SearchEverythingWithClipboard() {
    global APP_Everything, g_LastCopiedText
    if !FileExist(APP_Everything) {
        SysUtils.ShowTip("❌ 未找到 Everything 路径：`n" . APP_Everything, 2000)
        return
    }

    kw := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    SplitPath(APP_Everything,, &workDir)

    if (kw != "") {
        Run('"' APP_Everything '" -s "' kw '"', workDir)
        targetWin := "ahk_exe Everything.exe"
        if WinWait(targetWin, , 2) {
            SysUtils.BringToTop(WinExist(targetWin))
        }
    } else {
        SysUtils.SmartRun(APP_Everything)
    }
}

TriggerAnytxtSearch(*) {
    RadialCluster.HideAll()
    SearchAnytxtWithClipboard()
}

SearchAnytxtWithClipboard() {
    global APP_Anytxt, g_LastCopiedText
    if !FileExist(APP_Anytxt) {
        SysUtils.ShowTip("❌ 未找到 AnyTXT 路径：`n" . APP_Anytxt, 2000)
        return
    }

    kw := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    SplitPath(APP_Anytxt,, &workDir)

    if (kw != "") {
        safeKw := StrReplace(kw, '"', '\"')
        targetWin := "ahk_exe ATGUI.exe"

        try {
            Run('"' APP_Anytxt '" /s "' safeKw '"', workDir)
            if WinWait(targetWin, , 3) {
                SysUtils.BringToTop(WinExist(targetWin))
            }
        } catch as err {
            SysUtils.ShowTip("❌ AnyTXT 启动失败：" . err.Message, 2500)
        }
    } else {
        SysUtils.SmartRun(APP_Anytxt)
    }
}
````

---

### 122. `Z-Modules\sitesearch\SsEditorActions.ahk`

* **文件名**：`SsEditorActions.ahk`
* **相对路径**：`Z-Modules\sitesearch\SsEditorActions.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\sitesearch\SsEditorActions.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：325 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\sitesearch\SsEditorActions.ahk
; 说明: 剪贴板极速操作组 (Copy / Paste / Backspace / Undo / Redo) 与鼠标下方窗口探测
;       适配 VS Code 等 Electron/Chromium 编辑器，防止空行覆盖剪贴板，点击延长 4 秒展示
; ==============================================================================

ActivateTargetEditorWindow() {
    global g_LastActiveTargetWin

    targetHwnd := 0
    if (g_LastActiveTargetWin && WinExist("ahk_id " . g_LastActiveTargetWin)) {
        rootHwnd := DllCall("User32\GetAncestor", "Ptr", g_LastActiveTargetWin, "UInt", 2, "Ptr")
        targetHwnd := (rootHwnd && WinExist("ahk_id " . rootHwnd)) ? rootHwnd : g_LastActiveTargetWin
    }

    if (!targetHwnd || !WinExist("ahk_id " . targetHwnd)) {
        oldCoord := A_CoordModeMouse
        CoordMode("Mouse", "Screen")
        MouseGetPos(&mX, &mY)
        CoordMode("Mouse", oldCoord)
        targetHwnd := GetTargetWindowUnderMouse(mX, mY)
    }

    if (!targetHwnd || !WinExist("ahk_id " . targetHwnd)) {
        targetHwnd := WinActive("A")
    }

    if (targetHwnd && WinExist("ahk_id " . targetHwnd)) {
        wasActive := (WinActive("A") == targetHwnd)
        if (!wasActive) {
            SysUtils.BringToTop(targetHwnd)
            WinWaitActive("ahk_id " . targetHwnd, , 0.5)
        }

        procName := ""
        try procName := StrLower(WinGetProcessName("ahk_id " . targetHwnd))
        if (procName == "code.exe" || procName == "cursor.exe" || procName == "windsurf.exe"
         || procName == "marktext.exe" || procName == "obsidian.exe" || procName == "chrome.exe" || procName == "msedge.exe") {
            Sleep(wasActive ? 35 : 85)
        } else {
            Sleep(wasActive ? 15 : 35)
        }
    }
    return targetHwnd
}

SendEditorKeyChord(keys, afterDelayMs := 0) {
    oldDelay := A_KeyDelay
    oldDur   := A_KeyDuration
    SetKeyDelay(25, 25)
    try {
        SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}{LWin Up}{RWin Up}")
        Sleep(15)
        SendEvent(keys)
        if (afterDelayMs > 0) {
            Sleep(afterDelayMs)
        }
    } finally {
        SetKeyDelay(oldDelay, oldDur)
    }
}

EnsureClipboardReadyForPaste() {
    global g_LastCopiedText, g_PriorClipboardText
    hasBinary := DllCall("IsClipboardFormatAvailable", "UInt", 2)
              || DllCall("IsClipboardFormatAvailable", "UInt", 8)
              || DllCall("IsClipboardFormatAvailable", "UInt", 17)
              || DllCall("IsClipboardFormatAvailable", "UInt", 15)
    if (hasBinary)
        return true

    curText := SysUtils.SafeGetClipboard()
    if (Trim(curText, " `t`r`n") != "")
        return true

    fallbackText := (g_LastCopiedText != "") ? g_LastCopiedText : Trim(g_PriorClipboardText, " `t`r`n")
    if (fallbackText != "") {
        SysUtils.SafeSetClipboard(fallbackText)
        ClipWait(0.2, 1)
        return true
    }
    return (curText != "")
}

TriggerCopyAction(*) {
    global g_LastCopiedText, g_IsTextReady, g_IsImageReady

    ActivateTargetEditorWindow()
    oldClip := SysUtils.SafeGetClipboardAll()
    SysUtils.SafeSetClipboard("")

    SendEditorKeyChord("{Ctrl Down}c{Ctrl Up}")

    if ClipWait(0.3, 1) {
        if (DllCall("IsClipboardFormatAvailable", "UInt", 2) 
         || DllCall("IsClipboardFormatAvailable", "UInt", 8) 
         || DllCall("IsClipboardFormatAvailable", "UInt", 17)
         || DllCall("IsClipboardFormatAvailable", "UInt", 15)) {
            SysUtils.ShowTip("📋 已复制内容", 1500)
        } else {
            txt := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
            if (txt != "") {
                g_LastCopiedText := txt
                g_IsTextReady := true
                g_IsImageReady := false
                SysUtils.ShowTip("📋 已复制文本", 1500)
            } else {
                ; 防止 VS Code 在空行复制出 \r\n 覆盖原有剪贴板
                SysUtils.SafeSetClipboard(oldClip)
                SysUtils.ShowTip("⚠️ 当前行为空，已保留原剪贴板", 1500)
            }
        }
    } else {
        SysUtils.SafeSetClipboard(oldClip)
        SysUtils.ShowTip("⚠️ 未选中可复制内容", 1500)
    }

    RadialCluster.ExtendDisplay(4000)
}

TriggerSelectAllCopyAction(*) {
    global g_LastCopiedText, g_IsTextReady, g_IsImageReady

    ActivateTargetEditorWindow()

    oldClip := SysUtils.SafeGetClipboardAll()
    SysUtils.SafeSetClipboard("")

    SendEditorKeyChord("{Ctrl Down}a{Ctrl Up}", 85)
    SendEditorKeyChord("{Ctrl Down}c{Ctrl Up}")

    if ClipWait(0.35, 1) {
        txt := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
        if (txt != "") {
            g_LastCopiedText := txt
            g_IsTextReady := true
            g_IsImageReady := false
            SysUtils.ShowTip("📋 已全选并复制文本", 1500)
        } else {
            ; 防止 VS Code 在空白文件全选复制出 \r\n 覆盖原有剪贴板
            SysUtils.SafeSetClipboard(oldClip)
            SysUtils.ShowTip("⚠️ 文档为空，已保留原剪贴板", 1500)
        }
    } else {
        SysUtils.SafeSetClipboard(oldClip)
        SysUtils.ShowTip("⚠️ 未检测到可复制文本", 1500)
    }

    RadialCluster.ExtendDisplay(4000)
}

TriggerPasteAction(*) {
    if !EnsureClipboardReadyForPaste() {
        SysUtils.ShowTip("⚠️ 剪贴板为空，无法粘贴", 1500)
        RadialCluster.ExtendDisplay(4000)
        return
    }

    ActivateTargetEditorWindow()
    SendEditorKeyChord("{Ctrl Down}v{Ctrl Up}")

    SysUtils.ShowTip("📋 已粘贴", 1300)
    RadialCluster.ExtendDisplay(4000)
}

TriggerSelectAllPasteAction(*) {
    if !EnsureClipboardReadyForPaste() {
        SysUtils.ShowTip("⚠️ 剪贴板为空，无法全选粘贴", 1500)
        RadialCluster.ExtendDisplay(4000)
        return
    }

    ActivateTargetEditorWindow()
    SendEditorKeyChord("{Ctrl Down}a{Ctrl Up}", 85)
    SendEditorKeyChord("{Ctrl Down}v{Ctrl Up}")

    SysUtils.ShowTip("📋 已全选并粘贴", 1300)
    RadialCluster.ExtendDisplay(4000)
}

TriggerBackspaceAction(*) {
    ActivateTargetEditorWindow()
    SendEditorKeyChord("{Backspace}")

    SysUtils.ShowTip("⌫ 已退格删除", 1300)
    RadialCluster.ExtendDisplay(4000)
}

TriggerSelectAllBackspaceAction(*) {
    ActivateTargetEditorWindow()
    SendEditorKeyChord("{Ctrl Down}a{Ctrl Up}", 85)
    SendEditorKeyChord("{Backspace}")

    SysUtils.ShowTip("🗑️ 已全选并删除", 1300)
    RadialCluster.ExtendDisplay(4000)
}

; ==============================================================================
;   【Undo / Redo 图标动作：定向送达鼠标当前所在窗口 + 防穿透 + 延长 4 秒展示】
; ==============================================================================

TriggerUndoAction(*) {
    SendUndoRedoToWindowUnderMouse(false)
}

TriggerRedoAction(*) {
    SendUndoRedoToWindowUnderMouse(true)
}

SendUndoRedoToWindowUnderMouse(isRedo := false) {
    global g_LastActiveTargetWin

    oldCoord := A_CoordModeMouse
    CoordMode("Mouse", "Screen")
    MouseGetPos(&mX, &mY)
    CoordMode("Mouse", oldCoord)

    targetHwnd := GetTargetWindowUnderMouse(mX, mY)
    if (!targetHwnd || !WinExist("ahk_id " . targetHwnd)) {
        targetHwnd := (g_LastActiveTargetWin && WinExist("ahk_id " . g_LastActiveTargetWin)) ? g_LastActiveTargetWin : WinActive("A")
    }

    procName := ""
    if (targetHwnd && WinExist("ahk_id " . targetHwnd)) {
        wasActive := (WinActive("A") == targetHwnd)
        if (!wasActive) {
            SysUtils.BringToTop(targetHwnd)
            WinWaitActive("ahk_id " . targetHwnd, , 0.5)
        }
        try procName := StrLower(WinGetProcessName("ahk_id " . targetHwnd))
        if (procName == "code.exe" || procName == "cursor.exe" || procName == "windsurf.exe"
         || procName == "marktext.exe" || procName == "obsidian.exe" || procName == "chrome.exe" || procName == "msedge.exe") {
            Sleep(wasActive ? 35 : 85)
        } else {
            Sleep(wasActive ? 15 : 35)
        }
    }

    if (!isRedo) {
        SendEditorKeyChord("{Ctrl Down}z{Ctrl Up}")
        SysUtils.ShowTip("↩️ 已发送 Undo 至当前窗口", 1300)
    } else {
        if (procName == "code.exe" || procName == "cursor.exe" || procName == "windsurf.exe"
         || procName == "marktext.exe" || procName == "obsidian.exe" || procName == "typora.exe"
         || procName == "notion.exe" || procName == "figma.exe") {
            SendEditorKeyChord("{Ctrl Down}{Shift Down}z{Shift Up}{Ctrl Up}")
        } else {
            SendEditorKeyChord("{Ctrl Down}y{Ctrl Up}")
        }
        SysUtils.ShowTip("↪️ 已发送 Redo 至当前窗口", 1300)
    }

    RadialCluster.ExtendDisplay(4000)
}

GetTargetWindowUnderMouse(screenX, screenY) {
    myPID := ProcessExist()
    desktopHwnd := 0

    static skipClasses := Map(
        "Shell_TrayWnd", true,
        "Shell_SecondaryTrayWnd", true,
        "Windows.UI.Core.CoreWindow", true,
        "XamlExplorerHostIslandWindow", true,
        "TPd6k3yfK9GC8Xa2gUWQYDbrJDfVrQmjhWd", true,
        "MultitaskingViewFrame", true,
        "ForegroundStaging", true
    )

    for hwnd in WinGetList() {
        if !WinExist("ahk_id " . hwnd)
            continue

        try {
            if (WinGetPID("ahk_id " . hwnd) == myPID)
                continue
        } catch {
            continue
        }

        if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
            continue

        minMax := 0
        try minMax := WinGetMinMax("ahk_id " . hwnd)
        catch
            continue
        if (minMax == -1)
            continue

        cloaked := 0
        DllCall("dwmapi\DwmGetWindowAttribute", "Ptr", hwnd, "UInt", 14, "UInt*", &cloaked, "UInt", 4)
        if (cloaked != 0)
            continue

        exStyle := 0
        try exStyle := WinGetExStyle("ahk_id " . hwnd)
        catch
            continue
        if ((exStyle & 0x00000080) && !(exStyle & 0x00040000))
            continue

        cls := ""
        try cls := WinGetClass("ahk_id " . hwnd)
        if skipClasses.Has(cls)
            continue

        wx := 0, wy := 0, ww := 0, wh := 0
        try WinGetPos(&wx, &wy, &ww, &wh, "ahk_id " . hwnd)
        if (ww <= 0 || wh <= 0)
            continue

        if (screenX >= wx && screenX < (wx + ww) && screenY >= wy && screenY < (wy + wh)) {
            if (cls == "Progman" || cls == "WorkerW") {
                if (!desktopHwnd)
                    desktopHwnd := hwnd
                continue
            }
            return hwnd
        }
    }

    return desktopHwnd
}
````

---

### 123. `Z-Modules\sitesearch\SsGoogleLens.ahk`

* **文件名**：`SsGoogleLens.ahk`
* **相对路径**：`Z-Modules\sitesearch\SsGoogleLens.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\sitesearch\SsGoogleLens.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：506 行

````autohotkey
﻿#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\sitesearch\SsGoogleLens.ahk
; 说明: Google Lens 方案 C 识图、图片压缩、批量归档、非阻塞服务守护与图片文件提取
; ==============================================================================

GetVisibleChromiumTopWindows(browserExeName := "chrome.exe") {
    winMap := Map()
    targetExe := StrLower(Trim(browserExeName))
    try {
        for hwnd in WinGetList("ahk_class Chrome_WidgetWin_1") {
            if !WinExist("ahk_id " . hwnd)
                continue
            if !DllCall("User32\IsWindowVisible", "Ptr", hwnd)
                continue
            owner := DllCall("User32\GetWindow", "Ptr", hwnd, "UInt", 4, "Ptr")
            if (owner != 0 && DllCall("User32\IsWindowVisible", "Ptr", owner))
                continue
            proc := ""
            try proc := StrLower(WinGetProcessName("ahk_id " . hwnd))
            if (targetExe != "" && proc != targetExe)
                continue
            w := 0, h := 0
            try WinGetPos(,, &w, &h, "ahk_id " . hwnd)
            if (w >= 200 && h >= 150) {
                winMap[hwnd] := true
            }
        }
    }
    return winMap
}

IsInitialGoogleLensTitle(title) {
    low := StrLower(Trim(title))
    if (low == "")
        return true
    if InStr(low, "new tab") || InStr(low, "新标签页") || InStr(low, "lens.google.com")
        return true
    if (low == "google" || low == "google - google chrome" || low == "google lens" || low == "google lens - google chrome")
        return true
    if (InStr(low, "google search") == 1 || InStr(low, "google 搜索") == 1)
        return true
    return false
}

TriggerGoogleLensSearch(isPwa := false) {
    global g_SavedImageClip, g_IsManualShowing, PATH_Chrome, URL_GoogleLens
    RadialCluster.HideAll()

    g_IsManualShowing := true
    SetTimer(() => (g_IsManualShowing := false), -2500)

    targetImgFile := ""
    hasImg := false

    actExplorer := WinActive("ahk_class CabinetWClass")
    if (actExplorer) {
        selImgs := GetExplorerSelectedImages(actExplorer)
        if (selImgs.Length > 0) {
            targetImgFile := selImgs[1]
            hasImg := true
        }
    }

    if (!hasImg) {
        clipImgFiles := GetClipboardImageFiles()
        if (clipImgFiles.Length > 0) {
            targetImgFile := clipImgFiles[1]
            hasImg := true
        }
    }

    if (!hasImg) {
        hasImg := (DllCall("IsClipboardFormatAvailable", "UInt", 2)
                || DllCall("IsClipboardFormatAvailable", "UInt", 8)
                || DllCall("IsClipboardFormatAvailable", "UInt", 17))

        if (!hasImg && IsSet(g_SavedImageClip) && g_SavedImageClip != "") {
            SysUtils.SafeSetClipboard(g_SavedImageClip)
            hasImg := ClipWait(0.4, 1)
        }
    }

    rawText := (!hasImg) ? Trim(SysUtils.SafeGetClipboard(), " `t`r`n") : ""
    hasText := (rawText != "")

    if (!hasImg && !hasText) {
        SysUtils.ShowTip("⚠️ 剪贴板无有效图片或链接", 1500)
        return
    }

    lensMode := ""
    lensSizeInfo := ""
    if (hasImg) {
        CompressImageForGoogleLens(targetImgFile, &lensMode, &lensSizeInfo)
        Sleep(30)
        g_SavedImageClip := SysUtils.SafeGetClipboardAll()
    }

    lensUrl := (IsSet(URL_GoogleLens) && URL_GoogleLens != "") ? URL_GoogleLens : "https://lens.google.com/"
    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"
    browserExeName := "chrome.exe"
    if FileExist(PATH_Chrome) {
        SplitPath(PATH_Chrome, &browserExeName)
    }

    ; 启动前采集当前所有可见顶层 Chromium 窗口句柄 (用于精准差集锁定新窗口)
    existingWins := GetVisibleChromiumTopWindows(browserExeName)

    ; Plan C: 默认使用 --new-window 新建带标签页的独立窗口
    launchParam := isPwa ? (' --new-window --app="' . lensUrl . '"') : (' --new-window "' . lensUrl . '"')

    try {
        Run(browserExe . launchParam)
    } catch as err {
        SysUtils.ShowTip("❌ 启动 Chrome 失败: " . err.Message, 2000)
        return
    }

    ; 1. 严格通过前后句柄差集锁定刚创建的新窗口
    newHwnd := 0
    startTime := A_TickCount
    while (A_TickCount - startTime < 8000) {
        curWins := GetVisibleChromiumTopWindows(browserExeName)
        for hwnd, _ in curWins {
            if !existingWins.Has(hwnd) {
                newHwnd := hwnd
                tLow := ""
                try tLow := StrLower(WinGetTitle("ahk_id " . hwnd))
                if InStr(tLow, "google") || InStr(tLow, "lens")
                    break 2
            }
        }
        if (newHwnd)
            break
        Sleep(80)
    }

    if (!newHwnd || !WinExist("ahk_id " . newHwnd)) {
        SysUtils.ShowTip("❌ 打开 Google Lens 新窗口超时", 2000)
        return
    }

    ; 2. 等待新标签页从空白页加载至 Google / Lens 页面并满足最低就绪缓冲
    loadStart := A_TickCount
    while (A_TickCount - loadStart < 6000) {
        if !WinExist("ahk_id " . newHwnd)
            return
        tLow := ""
        try tLow := StrLower(WinGetTitle("ahk_id " . newHwnd))
        if ((InStr(tLow, "google") || InStr(tLow, "lens")) && (A_TickCount - startTime >= 950))
            break
        Sleep(100)
    }

    if !WinExist("ahk_id " . newHwnd)
        return

    SysUtils.BringToTop(newHwnd)
    WinActivate("ahk_id " . newHwnd)
    WinWaitActive("ahk_id " . newHwnd, , 3)

    if (hasImg) {
        if (!DllCall("IsClipboardFormatAvailable", "UInt", 2)
         && !DllCall("IsClipboardFormatAvailable", "UInt", 8)
         && !DllCall("IsClipboardFormatAvailable", "UInt", 17)
         && !DllCall("IsClipboardFormatAvailable", "UInt", 15)) {
            if (IsSet(g_SavedImageClip) && g_SavedImageClip != "")
                SysUtils.SafeSetClipboard(g_SavedImageClip)
        }
        Sleep(500)

        initialTitle := ""
        try initialTitle := WinGetTitle("ahk_id " . newHwnd)

        Loop 4 {
            if !WinExist("ahk_id " . newHwnd)
                break

            SysUtils.BringToTop(newHwnd)
            WinActivate("ahk_id " . newHwnd)
            Sleep(80)
            SendEvent("{Blind}{Ctrl Down}v{Ctrl Up}")
            Sleep(450)

            if !WinExist("ahk_id " . newHwnd)
                break

            curTitle := ""
            try curTitle := WinGetTitle("ahk_id " . newHwnd)
            if (curTitle != "" && curTitle != initialTitle && !IsInitialGoogleLensTitle(curTitle)) {
                break
            }
        }

        if (lensMode == "ORIGINAL") {
            SysUtils.ShowTip("🚀 原图已在新窗口发送至 Google Lens (" . lensSizeInfo . ")", 2200)
        } else if (lensMode == "COMPRESSED") {
            SysUtils.ShowTip("✅ 图片已压缩至 " . lensSizeInfo . " (<1MB) 并在新窗口发送", 2200)
        }
    } else if (hasText) {
        Sleep(600)
        if WinExist("ahk_id " . newHwnd) {
            SysUtils.BringToTop(newHwnd)
            WinActivate("ahk_id " . newHwnd)
            SendEvent("{Blind}{Ctrl Down}v{Ctrl Up}")
            Sleep(200)
            SendEvent("{Enter}")
        }
    }
}

CompressImageForGoogleLens(targetImgPath := "", &outMode := "", &outSizeInfo := "") {
    global PORT_GoogleLensService
    outMode := ""
    outSizeInfo := ""
    port := IsSet(PORT_GoogleLensService) ? PORT_GoogleLensService : "15056"

    if !EnsureLensServerRunning(true)
        return false

    reqUrl := "http://127.0.0.1:" . port . "/compress_clipboard?max_kb=1024"
    if (targetImgPath != "") {
        reqUrl .= "&path=" . SysUtils.UriEncode(targetImgPath)
    }

    Loop 2 {
        try {
            http := ComObject("WinHttp.WinHttpRequest.5.1")
            http.Open("GET", reqUrl, true)
            http.SetTimeouts(500, 500, 5000, 5000)
            http.Send()
            if http.WaitForResponse(5.0) {
                status := http.Status
                resp := Trim(http.ResponseText, " `t`r`n")
                if (status == 200 && InStr(resp, "OK|") == 1) {
                    parts := StrSplit(resp, "|")
                    if (parts.Length >= 3) {
                        outMode := parts[2]
                        outSizeInfo := parts[3]
                    } else if (parts.Length == 2) {
                        outMode := "COMPRESSED"
                        outSizeInfo := parts[2]
                    }
                    return true
                }
            }
        }
        break
    }
    return false
}

RestartLensServerProcess() {
    global APP_GoogleLensServerPy
    serverScript := IsSet(APP_GoogleLensServerPy) ? APP_GoogleLensServerPy : (A_ScriptDir "\all_for_ahk\google_lens_batch\lens_server.py")
    if !FileExist(serverScript)
        return

    psKill := "Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*lens_server.py*' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }"
    try RunWait('powershell.exe -NoProfile -WindowStyle Hidden -Command "' . psKill . '"', , "Hide")
    Sleep(150)
    EnsureLensServerRunning(true, true)
    Sleep(300)
}

; Plan C: 保留原有全局入口名称向下兼容，全部统一启动带标签页的新独立 Chrome 窗口
TriggerGoogleLensPwa(*)     => TriggerGoogleLensSearch(false)
TriggerGoogleLensWindow(*)  => TriggerGoogleLensSearch(false)

TriggerGoogleLensCapture(*) {
    global PORT_GoogleLensService
    static isCapturing := false
    static lastCaptureReqTick := 0

    if (isCapturing)
        return

    now := A_TickCount
    if (lastCaptureReqTick > 0 && (now - lastCaptureReqTick < 900))
        return

    ; 若截图遮罩层已处于前台激活状态，直接忽略以防二次触发导致冻结或退出截图
    if WinActive("ahk_exe Snipaste.exe") || WinActive("ahk_exe PixPin.exe")
    || WinActive("ahk_exe SnippingTool.exe") || WinActive("ahk_exe SnippingToolApp.exe")
    || WinActive("ahk_exe ScreenClippingHost.exe") {
        return
    }

    isCapturing := true
    lastCaptureReqTick := now
    try {
        RadialCluster.HideAll()

        ; 等待左键物理释放，防止左键按住状态干扰 Alt+; 截图热键
        if GetKeyState("LButton", "P")
            KeyWait("LButton", "T0.25")

        ; 仅释放标准修饰键，严禁发送 {Home Up} 导致 AHK 逻辑 Home 状态与物理状态脱节
        SendEvent("{Blind}{Ctrl Up}{Shift Up}{Alt Up}")

        serverReady := EnsureLensServerRunning(true)
        if (!serverReady) {
            SysUtils.ShowTip("⚠️ Google Lens 后台服务启动失败", -2000)
            return
        }

        port := IsSet(PORT_GoogleLensService) ? PORT_GoogleLensService : "15056"
        res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/capture", "{}", false, 800)
        if (res == "") {
            Sleep(300)
            res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/capture", "{}", false, 800)
        }
        if (res == "") {
            SysUtils.ShowTip("⚠️ Google Lens 后台服务未响应 (端口 " . port . ")", -2000)
        }
    } finally {
        isCapturing := false
    }
}

ToggleGoogleLensPauseMode(*) {
    global PORT_GoogleLensService
    static isToggling := false
    if (isToggling)
        return
    isToggling := true
    try {
        RadialCluster.HideAll()
        serverReady := EnsureLensServerRunning(true)
        if (!serverReady) {
            SysUtils.ShowTip("⚠️ Google Lens 后台服务启动失败", -2000)
            return
        }

        port := IsSet(PORT_GoogleLensService) ? PORT_GoogleLensService : "15056"
        res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/toggle_pause", "{}", false, 1200)
        if (res == "") {
            Sleep(300)
            res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/toggle_pause", "{}", false, 1200)
        }
        if (res == "") {
            SysUtils.ShowTip("⚠️ Google Lens 后台服务未响应 (端口 " . port . ")", -2000)
        }
    } finally {
        isToggling := false
    }
}

TriggerBatchGoogleLens(*) {
    global PORT_GoogleLensService
    RadialCluster.HideAll()

    if !EnsureLensServerRunning(true) {
        port := IsSet(PORT_GoogleLensService) ? PORT_GoogleLensService : "15056"
        SysUtils.ShowTip("⚠️ Google Lens 后台服务未响应 (端口 " . port . ")", -2000)
        return
    }

    bestDir := GetBestExplorerPath()
    actExplorer := WinActive("ahk_class CabinetWClass")
    selImages := actExplorer ? GetExplorerSelectedImages(actExplorer) : []

    payload := '{"dir": "' . HttpHelper.EscapeJson(bestDir) . '"'
    if (selImages.Length > 0) {
        payload .= ', "selected": ['
        for idx, p in selImages {
            payload .= (idx > 1 ? ', "' : '"') . HttpHelper.EscapeJson(p) . '"'
        }
        payload .= ']'
    }
    payload .= '}'

    port := IsSet(PORT_GoogleLensService) ? PORT_GoogleLensService : "15056"
    res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/show_menu", payload, false, 300)
    if (res == "") {
        Sleep(400)
        res := HttpHelper.PostJson("http://127.0.0.1:" . port . "/show_menu", payload, false, 300)
    }
    if (res == "") {
        SysUtils.ShowTip("⚠️ Google Lens 后台服务未响应 (端口 " . port . ")", -2000)
    }
}

EnsureLensServerRunning(waitReady := true, forceRestart := false) {
    global PORT_GoogleLensService, APP_GoogleLensServerPy
    static lastLaunchTick := 0
    static launchCooldown := 30000
    port := IsSet(PORT_GoogleLensService) ? PORT_GoogleLensService : "15056"

    if (!forceRestart) {
        try {
            http := ComObject("WinHttp.WinHttpRequest.5.1")
            http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
            http.SetTimeouts(80, 80, 80, 120)
            http.Send()
            if (http.Status == 200) {
                lastLaunchTick := 0
                return true
            }
        }

        if (lastLaunchTick > 0 && (A_TickCount - lastLaunchTick < launchCooldown))
            return false
    }

    serverScript := IsSet(APP_GoogleLensServerPy) ? APP_GoogleLensServerPy : (A_ScriptDir "\all_for_ahk\google_lens_batch\lens_server.py")
    if !FileExist(serverScript)
        return false

    lastLaunchTick := A_TickCount
    SplitPath(serverScript,, &workDir)
    pywExe := ResolveValidPythonw(workDir)

    try {
        Run('"' pywExe '" "' serverScript '"', workDir, "Hide")
        if (!waitReady)
            return false

        Loop 15 {
            Sleep(100)
            try {
                http := ComObject("WinHttp.WinHttpRequest.5.1")
                http.Open("GET", "http://127.0.0.1:" . port . "/ping", false)
                http.SetTimeouts(80, 80, 80, 120)
                http.Send()
                if (http.Status == 200) {
                    lastLaunchTick := 0
                    return true
                }
            }
        }
    } catch {
        return false
    }
    return false
}

ResolveValidPythonw(workDir := "") {
    return SysUtils.ResolveValidPythonw(workDir)
}

GetExplorerSelectedImages(explorerHwnd) {
    imgList := []
    if (!explorerHwnd || !WinExist("ahk_id " . explorerHwnd))
        return imgList

    try {
        shell := ComObject("Shell.Application")
        fallbackItems := ""

        for win in shell.Windows {
            if !win
                continue
            wHwnd := 0
            try wHwnd := win.HWND
            if (wHwnd != explorerHwnd)
                continue

            sel := ""
            try sel := win.Document.SelectedItems()
            if (!sel || sel.Count == 0)
                continue

            if (fallbackItems == "")
                fallbackItems := sel

            if IsExplorerTabActive(win) {
                fallbackItems := sel
                break
            }
        }

        if (fallbackItems != "") {
            for item in fallbackItems {
                p := item.Path
                if (p != "" && FileExist(p) && !InStr(FileExist(p), "D")) {
                    if RegExMatch(p, "i)\.(png|jpg|jpeg|webp|bmp|gif|jfif)$") {
                        imgList.Push(p)
                    }
                }
            }
        }
    }
    return imgList
}

GetClipboardImageFiles() {
    imgList := []
    if !DllCall("IsClipboardFormatAvailable", "UInt", 15)
        return imgList

    clipText := SysUtils.SafeGetClipboard()
    if (clipText == "")
        return imgList

    Loop Parse, clipText, "`n", "`r" {
        cleanPath := Trim(A_LoopField, ' "`t')
        if (cleanPath != "" && FileExist(cleanPath) && !InStr(FileExist(cleanPath), "D")) {
            if RegExMatch(cleanPath, "i)\.(png|jpg|jpeg|webp|bmp|gif|jfif)$") {
                imgList.Push(cleanPath)
            }
        }
    }
    return imgList
}

````

---

### 124. `Z-Modules\sitesearch\SsTriggerAndPrompt.ahk`

* **文件名**：`SsTriggerAndPrompt.ahk`
* **相对路径**：`Z-Modules\sitesearch\SsTriggerAndPrompt.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\sitesearch\SsTriggerAndPrompt.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：385 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\sitesearch\SsTriggerAndPrompt.ahk
; 说明: Gemini 历史记录、电子书网址热同步、目录变更通知旗语监听与各站点前后缀管理器 UI 调度
; ==============================================================================

class TriggerFlagWatcher {
    static validFlags       := []
    static hSuffixDir       := 0
    static hUrlDir          := 0
    static suffixRoot       := ""
    static urlDir           := ""
    static pollTimerFn      := ""
    static retrySuffixFn    := ""
    static fallbackSuffix   := false
    static fallbackUrl      := false
    static lastFallbackTick := 0
    static isCheckingSuffix := false
    static exitRegistered   := false
    static initialized      := false

    static IsValidHandle(h) => (h != 0 && h != -1)

    static NormalizeWatchDir(dirPath) {
        clean := RTrim(dirPath, "\")
        if (StrLen(clean) == 2 && SubStr(clean, 2, 1) == ":")
            clean .= "\"
        return clean
    }

    static OpenDirWatcher(dirPath, watchSubtree := false) {
        clean := this.NormalizeWatchDir(dirPath)
        if (clean == "" || !DirExist(clean))
            return 0
        ; FILE_NOTIFY_CHANGE_FILE_NAME (0x01) | FILE_NOTIFY_CHANGE_LAST_WRITE (0x10) = 0x11
        h := DllCall("Kernel32\FindFirstChangeNotificationW", "WStr", clean, "Int", watchSubtree ? 1 : 0, "UInt", 0x00000011, "Ptr")
        return this.IsValidHandle(h) ? h : 0
    }

    static CloseHandle(propName) {
        h := this.%propName%
        if this.IsValidHandle(h) {
            try DllCall("Kernel32\FindCloseChangeNotification", "Ptr", h, "Int")
        }
        this.%propName% := 0
    }

    ; 仅缓存真正配置了管理器的站点，跳过 semiconductor / math / pcb / kubo 等空条目
    static BuildValidFlagList() {
        global SITE_CONFIGS
        list := []
        for siteKey, cfg in SITE_CONFIGS {
            if !IsObject(cfg)
                continue
            if (!cfg.HasOwnProp("dir") || cfg.dir == "")
                continue
            hasPy  := cfg.HasOwnProp("py")  && cfg.py  != ""
            hasBat := cfg.HasOwnProp("bat") && cfg.bat != ""
            hasVbs := cfg.HasOwnProp("vbs") && cfg.vbs != ""
            if (!hasPy && !hasBat && !hasVbs)
                continue
            list.Push({
                key: siteKey,
                flagPath: A_ScriptDir "\Z-Python\search-info\search-add-suffix\" cfg.dir "\trigger_prompt.flag"
            })
        }
        return list
    }

    static Init() {
        global PATH_UrlReloadFlag
        this.validFlags := this.BuildValidFlagList()
        this.suffixRoot := A_ScriptDir "\Z-Python\search-info\search-add-suffix"

        urlFlagPath := IsSet(PATH_UrlReloadFlag) ? PATH_UrlReloadFlag : (A_ScriptDir "\Z-Config\url_reload.flag")
        SplitPath(urlFlagPath, , &uDir)
        this.urlDir := uDir

        if (this.pollTimerFn == "")
            this.pollTimerFn := () => TriggerFlagWatcher.Poll()
        if (this.retrySuffixFn == "")
            this.retrySuffixFn := () => TriggerFlagWatcher.CheckSuffixFlags()

        if (!this.exitRegistered) {
            OnExit((*) => TriggerFlagWatcher.Shutdown())
            this.exitRegistered := true
        }

        ; 启动时先先做一次兜底检查，处理重载前残留的待执行旗语
        CheckBookUrlHotReload()
        this.CheckSuffixFlags()

        this.CloseHandle("hSuffixDir")
        this.CloseHandle("hUrlDir")

        this.hSuffixDir     := this.OpenDirWatcher(this.suffixRoot, true)
        this.hUrlDir        := this.OpenDirWatcher(this.urlDir, false)
        this.fallbackSuffix := !this.IsValidHandle(this.hSuffixDir)
        this.fallbackUrl    := !this.IsValidHandle(this.hUrlDir)
        this.lastFallbackTick := A_TickCount
        this.initialized    := true

        ; 空闲期间仅执行内存级 WaitForSingleObject(h, 0)，不触碰磁盘 FileExist
        SetTimer(this.pollTimerFn, 150)
    }

    static EnsureActive() {
        if (!this.initialized) {
            this.Init()
            return
        }
        if (!this.IsValidHandle(this.hSuffixDir)) {
            this.hSuffixDir := this.OpenDirWatcher(this.suffixRoot, true)
            this.fallbackSuffix := !this.IsValidHandle(this.hSuffixDir)
        }
        if (!this.IsValidHandle(this.hUrlDir)) {
            this.hUrlDir := this.OpenDirWatcher(this.urlDir, false)
            this.fallbackUrl := !this.IsValidHandle(this.hUrlDir)
        }
    }

    static Shutdown() {
        if (this.pollTimerFn != "")
            try SetTimer(this.pollTimerFn, 0)
        if (this.retrySuffixFn != "")
            try SetTimer(this.retrySuffixFn, 0)
        this.CloseHandle("hSuffixDir")
        this.CloseHandle("hUrlDir")
        this.initialized := false
    }

    static Poll() {
        ; 1. 检查各站点前后缀管理器目录变更通知
        if this.IsValidHandle(this.hSuffixDir) {
            res := DllCall("Kernel32\WaitForSingleObject", "Ptr", this.hSuffixDir, "UInt", 0, "UInt")
            if (res == 0) {
                ; 先重武装再扫盘，避免并发写入在扫盘瞬间丢失事件
                if !DllCall("Kernel32\FindNextChangeNotification", "Ptr", this.hSuffixDir, "Int") {
                    this.CloseHandle("hSuffixDir")
                    this.fallbackSuffix := true
                }
                this.CheckSuffixFlags()
            } else if (res == 0xFFFFFFFF) {
                this.CloseHandle("hSuffixDir")
                this.fallbackSuffix := true
            }
        }

        ; 2. 检查电子书网址热同步目录变更通知
        if this.IsValidHandle(this.hUrlDir) {
            res := DllCall("Kernel32\WaitForSingleObject", "Ptr", this.hUrlDir, "UInt", 0, "UInt")
            if (res == 0) {
                if !DllCall("Kernel32\FindNextChangeNotification", "Ptr", this.hUrlDir, "Int") {
                    this.CloseHandle("hUrlDir")
                    this.fallbackUrl := true
                }
                CheckBookUrlHotReload()
            } else if (res == 0xFFFFFFFF) {
                this.CloseHandle("hUrlDir")
                this.fallbackUrl := true
            }
        }

        ; 3. 仅在目录通知句柄不可用（例如目录尚未创建）时低频降级检查并尝试自愈升级
        if ((this.fallbackSuffix || this.fallbackUrl) && (A_TickCount - this.lastFallbackTick >= 1000)) {
            this.lastFallbackTick := A_TickCount
            if (this.fallbackSuffix) {
                hNew := this.OpenDirWatcher(this.suffixRoot, true)
                if this.IsValidHandle(hNew) {
                    this.hSuffixDir := hNew
                    this.fallbackSuffix := false
                    this.CheckSuffixFlags()
                } else if DirExist(this.suffixRoot) {
                    this.CheckSuffixFlags()
                }
            }
            if (this.fallbackUrl) {
                hNew := this.OpenDirWatcher(this.urlDir, false)
                if this.IsValidHandle(hNew) {
                    this.hUrlDir := hNew
                    this.fallbackUrl := false
                    CheckBookUrlHotReload()
                } else if (this.urlDir != "" && DirExist(this.urlDir)) {
                    CheckBookUrlHotReload()
                }
            }
        }
    }

    static CheckSuffixFlags() {
        global g_LastCopiedText, g_IsTextReady
        if (this.isCheckingSuffix)
            return

        if (this.validFlags.Length == 0)
            this.validFlags := this.BuildValidFlagList()

        this.isCheckingSuffix := true
        shouldRetry := false
        try {
            for entry in this.validFlags {
                if !FileExist(entry.flagPath)
                    continue

                deleted := false
                try {
                    FileDelete(entry.flagPath)
                    deleted := true
                }

                clipText := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
                if (clipText != "") {
                    g_LastCopiedText := clipText
                    g_IsTextReady    := true
                }

                targetText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
                if (targetText == "") {
                    SysUtils.ShowTip("✅ 已设为激活状态（剪贴板为空，未触发跳转）", 1500)
                    shouldRetry := deleted
                    return
                }

                shouldRetry := deleted
                switch entry.key {
                    case "gemini":
                        TriggerPromptUpload()
                    case "edge":
                        TriggerEdgeSearch()
                    case "firefox":
                        TriggerFirefoxSearch()
                    case "quick-all":
                        TriggerQuickAllSearch()
                    case "shopping":
                        TriggerShoppingSearch()
                    case "zlibrary":
                        TriggerZLibrarySearch()
                    case "anna":
                        TriggerAnnaSearch()
                    case "google-scholar":
                        TriggerGoogleScholarSearch()
                    default:
                        ExecuteSiteSearch(entry.key)
                }
                break
            }
        } finally {
            this.isCheckingSuffix := false
            ; 仅在刚成功消费一个旗语后单次补检 50ms，避免多站点同时触发时遗漏
            if (shouldRetry && this.retrySuffixFn != "")
                SetTimer(this.retrySuffixFn, -50)
        }
    }
}

RecordGeminiHistory(promptContent) {
    global PATH_GeminiHistory
    if (promptContent == "")
        return
    try {
        timeStr := FormatTime(A_Now, "yyyy-MM-dd HH:mm:ss")
        sep := "================================================================================`n"
        logEntry := sep "[" timeStr "]`n" promptContent "`n`n"
        FileAppend(logEntry, PATH_GeminiHistory, "UTF-8")
    }
}

CheckBookUrlHotReload() {
    global PATH_UrlReloadFlag, URL_ZLibrary, URL_Anna, SITE_CONFIGS
    flagPath := IsSet(PATH_UrlReloadFlag) ? PATH_UrlReloadFlag : (A_ScriptDir "\Z-Config\url_reload.flag")
    if !FileExist(flagPath)
        return

    content := ""
    try content := FileRead(flagPath, "UTF-8")
    ; 兼容创建与写入分两步完成的非原子操作，避免通知到达瞬间读到空文件
    if (Trim(content, " `t`r`n") == "") {
        Sleep(25)
        try content := FileRead(flagPath, "UTF-8")
    }
    try FileDelete(flagPath)

    updatedMsgs := []
    Loop Parse, content, "`n", "`r" {
        line := Trim(A_LoopField, " `t`r`n")
        if (line == "")
            continue
        sepPos := InStr(line, "=")
        if (!sepPos)
            continue
        key := StrLower(Trim(SubStr(line, 1, sepPos - 1)))
        val := Trim(SubStr(line, sepPos + 1))
        if (val == "")
            continue

        cleanRoot := RTrim(val, "/") . "/"
        if (key == "zlibrary") {
            URL_ZLibrary := cleanRoot
            if (SITE_CONFIGS.Has("zlibrary")) {
                SITE_CONFIGS["zlibrary"].url := RTrim(cleanRoot, "/") . "/s/{q}"
            }
            updatedMsgs.Push("Z-Library -> " . cleanRoot)
        } else if (key == "anna") {
            URL_Anna := cleanRoot
            if (SITE_CONFIGS.Has("anna")) {
                SITE_CONFIGS["anna"].url := RTrim(cleanRoot, "/") . "/search?q={q}"
            }
            updatedMsgs.Push("WeLib -> " . cleanRoot)
        }
    }

    if (updatedMsgs.Length > 0) {
        tipText := "🔄 AHK 网址已热更新生效："
        for msg in updatedMsgs {
            tipText .= "`n" . msg
        }
        SysUtils.ShowTip(tipText, 2400)
    }
}

InitTriggerFlagWatcher() => TriggerFlagWatcher.Init()

CheckGeminiTriggerFlag() {
    CheckBookUrlHotReload()
    TriggerFlagWatcher.CheckSuffixFlags()
}

OpenSitePromptManager(siteKey) {
    global SITE_CONFIGS
    RadialCluster.HideAll()
    if !SITE_CONFIGS.Has(siteKey)
        return
    cfg := SITE_CONFIGS[siteKey]
    if !IsObject(cfg)
        return

    hasPy  := cfg.HasOwnProp("py")  && cfg.py  != ""
    hasBat := cfg.HasOwnProp("bat") && cfg.bat != ""
    hasVbs := cfg.HasOwnProp("vbs") && cfg.vbs != ""
    if (!cfg.HasOwnProp("dir") || cfg.dir == "" || (!hasPy && !hasBat && !hasVbs)) {
        SysUtils.ShowTip("ℹ " . (cfg.HasOwnProp("name") ? cfg.name : siteKey) . " 无需配置前后缀管理器", 1500)
        return
    }

    TriggerFlagWatcher.EnsureActive()
    workDir := A_ScriptDir "\Z-Python\search-info\search-add-suffix\" cfg.dir "\"

    vbsPath := cfg.HasOwnProp("vbs") ? cfg.vbs : (workDir "run_" cfg.dir "_manager.vbs")
    if (vbsPath != "" && FileExist(vbsPath)) {
        Run('wscript.exe "' vbsPath '"', workDir)
        return
    }

    if (cfg.HasOwnProp("bat") && cfg.bat != "" && FileExist(cfg.bat)) {
        Run('cmd.exe /c start "" "' cfg.bat '"', workDir, "Hide")
        return
    }

    if (cfg.HasOwnProp("py") && cfg.py != "" && FileExist(cfg.py)) {
        Run('pythonw.exe "' cfg.py '"', workDir)
        return
    }

    MsgBox("找不到 " cfg.name " 提示词管理器：`n" (cfg.HasOwnProp("py") ? cfg.py : ""), "缺少文件")
}

OpenQuickAllPromptUI(*)      => OpenSitePromptManager("quick-all")
OpenGeminiPromptUI(*)        => OpenSitePromptManager("gemini")
OpenDouYinPromptUI(*)        => OpenSitePromptManager("douyin")
OpenTikTokPromptUI(*)        => OpenSitePromptManager("tiktok")
OpenXPromptUI(*)             => OpenSitePromptManager("x")
OpenRedditPromptUI(*)        => OpenSitePromptManager("reddit")
OpenBilibiliPromptUI(*)      => OpenSitePromptManager("bilibili")
OpenXiaohongshuPromptUI(*)   => OpenSitePromptManager("xiaohongshu")
OpenYouTubePromptUI(*)       => OpenSitePromptManager("youtube")
OpenGithubPromptUI(*)        => OpenSitePromptManager("github")
OpenGooglePromptUI(*)        => OpenSitePromptManager("google")
OpenGoogleScholarPromptUI(*) => OpenSitePromptManager("google-scholar")
OpenZhihuPromptUI(*)         => OpenSitePromptManager("zhihu")
OpenEdgePromptUI(*)          => OpenSitePromptManager("edge")
OpenFirefoxPromptUI(*)       => OpenSitePromptManager("firefox")
OpenShoppingPromptUI(*)      => OpenSitePromptManager("shopping")
OpenZLibraryPromptUI(*)      => OpenSitePromptManager("zlibrary")
OpenAnnaPromptUI(*)          => OpenSitePromptManager("anna")
OpenPromptUI(*)              => OpenSitePromptManager("gemini")
````

---

### 125. `Z-Modules\sitesearch\SsWebSearch.ahk`

* **文件名**：`SsWebSearch.ahk`
* **相对路径**：`Z-Modules\sitesearch\SsWebSearch.ahk`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\sitesearch\SsWebSearch.ahk`
* **文件类型**：AutoHotkey 脚本 (`.ahk`)
* **代码行数**：549 行

````autohotkey
#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\sitesearch\SsWebSearch.ahk
; 说明: 聚合搜索、电商比价、单站搜索、Edge/Firefox、Google 图片/学术+知网、Z-Library/WeLib 与 YouGlish
; ==============================================================================

TriggerQuickAllSearch(*) {
    global g_LastCopiedText, PATH_Chrome, PATH_QuickAllActivePrompt, PATH_QuickAllConfig
    RadialCluster.HideAll()

    rawText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (rawText == "") {
        SysUtils.ShowTip("⚠️ 未检测到有效搜索文本", 1500)
        return
    }

    template := FileExist(PATH_QuickAllActivePrompt) ? FileRead(PATH_QuickAllActivePrompt, "UTF-8") : "{text}"
    finalQuery := Trim(StrReplace(template, "{text}", rawText), " `t`r`n")
    if (finalQuery == "")
        finalQuery := rawText

    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"
    encoded := SysUtils.UriEncode(finalQuery)

    tasksFile := A_ScriptDir "\Z-Python\search-info\search-add-suffix\quick-all\quick_all_tasks.txt"
    launchedCount := 0
    geminiFound := false

    if FileExist(tasksFile) {
        content := FileRead(tasksFile, "UTF-8")
        Loop Parse, content, "`n", "`r" {
            line := Trim(A_LoopField)
            if (line == "")
                continue

            parts := StrSplit(line, "|")
            if (parts.Length < 2)
                continue

            mode := parts[1]
            rawUrl := parts[2]

            if (mode == "gemini") {
                geminiFound := true
                continue
            }

            targetUrl := StrReplace(rawUrl, "{q}", encoded)
            if (targetUrl == "")
                continue

            launchParam := (mode == "app") ? (' --new-window --app="' targetUrl '"') : (' --new-window "' targetUrl '"')
            try {
                Run(browserExe . launchParam)
                launchedCount++
                Sleep(120)
            }
        }
    } else {
        engines := LoadQuickAllEngines(PATH_QuickAllConfig)
        for eng in engines {
            if (!eng.enabled)
                continue
            if (eng.isGemini) {
                geminiFound := true
                continue
            }
            targetUrl := StrReplace(eng.url, "{q}", encoded)
            if (targetUrl == "")
                continue

            launchParam := eng.app ? (' --new-window --app="' targetUrl '"') : (' --new-window "' targetUrl '"')
            try {
                Run(browserExe . launchParam)
                launchedCount++
                Sleep(120)
            }
        }
    }

    if (geminiFound) {
        Sleep(250)
        TriggerUploadNewWindow(finalQuery, true)
        launchedCount++
    }

    if (launchedCount == 0) {
        SysUtils.ShowTip("ℹ 当前未勾选任何搜索项目，请右键图标进行勾选配置", 2000)
    } else {
        SysUtils.ShowTip("🚀 已启动 " . launchedCount . " 个搜索应用", 1500)
    }
}

LoadQuickAllEngines(cfgPath) {
    engines := []
    if !FileExist(cfgPath)
        return engines

    content := ""
    try content := FileRead(cfgPath, "UTF-8")
    if (content == "")
        return engines

    inEngines := false
    curObj := Map()
    Loop Parse, content, "`n", "`r" {
        line := Trim(A_LoopField)
        if InStr(line, '"engines"') {
            inEngines := true
            continue
        }
        if (!inEngines)
            continue

        if (line == "]" || line == "]," ) {
            inEngines := false
            break
        }

        if (line == "{" ) {
            curObj := Map("id", "", "name", "", "url", "", "app", false, "enabled", true, "is_gemini", false)
            continue
        }

        if (line == "}" || line == "}," ) {
            if (curObj.Has("id") && curObj["id"] != "") {
                engines.Push({
                    id: curObj["id"],
                    name: curObj["name"],
                    url: curObj["url"],
                    app: curObj["app"],
                    enabled: curObj["enabled"],
                    isGemini: curObj["is_gemini"] || (curObj["id"] == "gemini")
                })
            }
            curObj := Map()
            continue
        }

        if RegExMatch(line, '^"([^"]+)"\s*:\s*(.+)$', &m) {
            k := m[1]
            v := Trim(m[2], ' ,"')
            if (k == "enabled")
                curObj["enabled"] := (v == "true")
            else if (k == "app")
                curObj["app"] := (v == "true")
            else if (k == "is_gemini")
                curObj["is_gemini"] := (v == "true")
            else
                curObj[k] := v
        }
    }
    return engines
}

TriggerShoppingSearch(*) {
    global g_LastCopiedText, PATH_Chrome, PATH_ShoppingActivePrompt
    RadialCluster.HideAll()

    rawText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (rawText == "") {
        SysUtils.ShowTip("⚠️ 未检测到有效搜索文本", 1500)
        return
    }

    template := FileExist(PATH_ShoppingActivePrompt) ? FileRead(PATH_ShoppingActivePrompt, "UTF-8") : "{text}"
    finalQuery := Trim(StrReplace(template, "{text}", rawText), " `t`r`n")
    if (finalQuery == "")
        finalQuery := rawText

    encoded := SysUtils.UriEncode(finalQuery)
    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"

    urlTaobao  := "https://s.taobao.com/search?q=" . encoded
    urlGoofish := "https://www.goofish.com/search?q=" . encoded
    urlJd      := "https://search.jd.com/Search?keyword=" . encoded

    try {
        Run(browserExe . ' --new-window "' . urlTaobao . '" "' . urlGoofish . '" "' . urlJd . '"')
        SysUtils.ShowTip("🛍️ 已在淘宝、闲鱼、京东并发检索: " . finalQuery, 2000)
    } catch as err {
        SysUtils.ShowTip("❌ 电商搜索启动失败: " . err.Message, 2500)
    }
}

ExecuteSiteSearch(siteKey) {
    global g_LastCopiedText, PATH_Chrome, SITE_CONFIGS
    RadialCluster.HideAll()
    if !SITE_CONFIGS.Has(siteKey)
        return

    cfg := SITE_CONFIGS[siteKey]
    rawText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (rawText == "")
        return

    template := FileExist(cfg.prompt) ? FileRead(cfg.prompt, "UTF-8") : "{text}"
    finalQuery := Trim(StrReplace(template, "{text}", rawText), " `t`r`n")

    finalUrl := ""
    if (siteKey == "google" && template == "{text}") {
        if RegExMatch(rawText, "i)^(https?:\/\/|ftp:\/\/|file:\/\/)")
            finalUrl := rawText
        else if RegExMatch(rawText, "i)^www\.[a-zA-Z0-9\-]+(\.[a-zA-Z0-9\-]+)+")
            finalUrl := "https://" rawText
    }
    
    if (finalUrl == "") {
        finalUrl := StrReplace(cfg.url, "{q}", SysUtils.UriEncode(finalQuery))
    }

    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"
    launchParam := cfg.app ? (' --new-window --app="' finalUrl '"') : (' --new-window "' finalUrl '"')

    try {
        Run(browserExe launchParam)
    } catch {
        MsgBox("打开 " cfg.name " 搜索失败：`n" finalUrl, "错误")
    }
}

TriggerEdgeSearch(*) {
    global g_LastCopiedText, PATH_Edge, PATH_EdgeActivePrompt
    RadialCluster.HideAll()

    if !FileExist(PATH_Edge) {
        SysUtils.ShowTip("❌ 未找到 Edge 浏览器：`n" . PATH_Edge, 2500)
        return
    }

    rawText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (rawText == "")
        return

    template := FileExist(PATH_EdgeActivePrompt) ? FileRead(PATH_EdgeActivePrompt, "UTF-8") : "{text}"
    finalQuery := Trim(StrReplace(template, "{text}", rawText), " `t`r`n")

    if (template == "{text}") {
        if RegExMatch(rawText, "i)^(https?:\/\/|ftp:\/\/|file:\/\/)") {
            try Run('"' PATH_Edge '" --new-window "' rawText '"')
            return
        } else if RegExMatch(rawText, "i)^www\.[a-zA-Z0-9\-]+(\.[a-zA-Z0-9\-]+)+") {
            try Run('"' PATH_Edge '" --new-window "https://' rawText '"')
            return
        }
    }

    try {
        Run('"' PATH_Edge '" --new-window "? ' finalQuery '"')
    } catch as err {
        SysUtils.ShowTip("Edge 搜索启动失败: " . err.Message, 2500)
    }
}

TriggerFirefoxSearch(*) {
    global g_LastCopiedText, PATH_Firefox, PATH_FirefoxActivePrompt
    RadialCluster.HideAll()

    if !FileExist(PATH_Firefox) {
        SysUtils.ShowTip("❌ 未找到 Firefox 浏览器：`n" . PATH_Firefox, 2500)
        return
    }

    rawText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (rawText == "")
        return

    template := FileExist(PATH_FirefoxActivePrompt) ? FileRead(PATH_FirefoxActivePrompt, "UTF-8") : "{text}"
    finalQuery := Trim(StrReplace(template, "{text}", rawText), " `t`r`n")

    if (template == "{text}") {
        if RegExMatch(rawText, "i)^(https?:\/\/|ftp:\/\/|file:\/\/)") {
            try Run('"' PATH_Firefox '" -new-window "' rawText '"')
            return
        } else if RegExMatch(rawText, "i)^www\.[a-zA-Z0-9\-]+(\.[a-zA-Z0-9\-]+)+") {
            try Run('"' PATH_Firefox '" -new-window "https://' rawText '"')
            return
        }
    }

    try {
        Run('"' PATH_Firefox '" -new-window -search "' finalQuery '"')
    } catch as err {
        SysUtils.ShowTip("Firefox 搜索启动失败: " . err.Message, 2500)
    }
}

TriggerDouYinSearch(*)      => ExecuteSiteSearch("douyin")
TriggerTikTokSearch(*)      => ExecuteSiteSearch("tiktok")
TriggerXSearch(*)           => ExecuteSiteSearch("x")
TriggerRedditSearch(*)      => ExecuteSiteSearch("reddit")
TriggerBilibiliSearch(*)    => ExecuteSiteSearch("bilibili")
TriggerXiaohongshuSearch(*) => ExecuteSiteSearch("xiaohongshu")
TriggerYouTubeSearch(*)     => ExecuteSiteSearch("youtube")
TriggerGithubSearch(*)      => ExecuteSiteSearch("github")
TriggerGoogleSearch(*)      => ExecuteSiteSearch("google")
TriggerZhihuSearch(*)       => ExecuteSiteSearch("zhihu")

; ==============================================================================
;   【`+g 智能剪贴板调度：图片 -> Google Lens，文本 -> Google 搜索】
; ==============================================================================
TriggerGoogleOrLensFromClipboard(*) {
    global g_IsImageReady, g_IsTextReady, g_SavedImageClip, g_LastCopiedText
    RadialCluster.HideAll()

    ; 1. 优先检测当前剪贴板是否为图片（位图格式或复制的图片文件）
    hasClipBitmap := (DllCall("IsClipboardFormatAvailable", "UInt", 2)
                   || DllCall("IsClipboardFormatAvailable", "UInt", 8)
                   || DllCall("IsClipboardFormatAvailable", "UInt", 17))
    if (hasClipBitmap || GetClipboardImageFiles().Length > 0) {
        TriggerGoogleLensSearch(false)
        return
    }

    ; 2. 检测当前剪贴板是否为有效文本（同步更新 g_LastCopiedText 避免读取旧缓存）
    clipText := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
    if (clipText != "") {
        g_LastCopiedText := clipText
        g_IsTextReady := true
        g_IsImageReady := false
        ExecuteSiteSearch("google")
        return
    }

    ; 3. 当前剪贴板为空时，回退检查最近缓存状态
    if (g_IsImageReady && IsSet(g_SavedImageClip) && g_SavedImageClip != "") {
        TriggerGoogleLensSearch(false)
        return
    }
    if (g_IsTextReady && IsSet(g_LastCopiedText) && Trim(g_LastCopiedText, " `t`r`n") != "") {
        ExecuteSiteSearch("google")
        return
    }

    SysUtils.ShowTip("剪贴板中无有效图片或文本")
}

TriggerGoogleImageSearch(*) {
    global g_LastCopiedText, PATH_Chrome
    RadialCluster.HideAll()
    
    targetText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    if (targetText == "")
        return
    
    encodedQuery := SysUtils.UriEncode(targetText)
    finalUrl := "https://www.google.com/search?tbm=isch&q=" encodedQuery
    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"
    
    try {
        Run(browserExe ' --new-window "' finalUrl '"')
    } catch {
        MsgBox("打开 Google 图片搜索失败：`n" finalUrl, "错误")
    }
}

TriggerGoogleScholarSearch(*) {
    global g_LastCopiedText, PATH_Chrome
    global URL_GoogleScholar, URL_GoogleScholarSearch, PATH_GoogleScholarActivePrompt
    global URL_Cnki, URL_CnkiSearch
    RadialCluster.HideAll()

    clipText := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
    rawText := (clipText != "") ? clipText : Trim(g_LastCopiedText, " `t`r`n")

    scholarHome := (IsSet(URL_GoogleScholar) && URL_GoogleScholar != "")
        ? URL_GoogleScholar
        : "https://scholar.google.com/"
    scholarTpl := (IsSet(URL_GoogleScholarSearch) && URL_GoogleScholarSearch != "")
        ? URL_GoogleScholarSearch
        : "https://scholar.google.com/scholar?hl=en&as_sdt=0%2C5&q={q}"

    cnkiHome := (IsSet(URL_Cnki) && URL_Cnki != "")
        ? URL_Cnki
        : "https://www.cnki.net/"
    cnkiTpl := (IsSet(URL_CnkiSearch) && URL_CnkiSearch != "")
        ? URL_CnkiSearch
        : "https://kns.cnki.net/kns8s/defaultresult/index?crossids=YSTT4HG0%2CLSTPFY1C%2CEMRPGLPA%2CJUP3MUPD%2CMPMFIG1A%2CWQ0UVIAA%2CBLZOG7CK%2CPWFIRAGL%2CNLBO1Z6R%2CNN3FJMUV&korder=SU&kw={q}"

    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"

    if (rawText == "") {
        try {
            Run(browserExe . ' --new-window "' . scholarHome . '" "' . cnkiHome . '"')
            SysUtils.ShowTip("🎓 剪贴板为空，已打开 Google Scholar & 中国知网首页", 1600)
        } catch as err {
            SysUtils.ShowTip("❌ 打开 Google Scholar / 中国知网失败: " . err.Message, 2200)
        }
        return
    }

    template := (IsSet(PATH_GoogleScholarActivePrompt) && FileExist(PATH_GoogleScholarActivePrompt))
        ? Trim(FileRead(PATH_GoogleScholarActivePrompt, "UTF-8"), " `t`r`n")
        : "{text}"
    if (template == "")
        template := "{text}"

    finalQuery := InStr(template, "{text}")
        ? StrReplace(template, "{text}", rawText)
        : (rawText . " " . template)
    finalQuery := Trim(RegExReplace(finalQuery, "\s+", " "))
    if (finalQuery == "")
        finalQuery := rawText

    ; 若前后缀含 Google 专属语法 (site:/filetype:/allintitle:/大写 OR 等)，知网侧自动回退为原始关键词
    affixOnly := StrReplace(template, "{text}", "")
    hasGoogleOnlySyntax := RegExMatch(affixOnly, "i)(^|[\s(])(site|filetype|ext|allintitle|intitle|inurl|allinurl|intext|allintext|author|source|related):|(?-i:\bOR\b)")
    cnkiQuery := hasGoogleOnlySyntax ? rawText : finalQuery

    scholarUrl := StrReplace(scholarTpl, "{q}", SysUtils.UriEncode(finalQuery))
    cnkiUrl    := StrReplace(cnkiTpl, "{q}", SysUtils.UriEncode(cnkiQuery))

    try {
        Run(browserExe . ' --new-window "' . scholarUrl . '" "' . cnkiUrl . '"')
        preview := (StrLen(rawText) > 24) ? (SubStr(rawText, 1, 24) . "…") : rawText
        tipMsg := hasGoogleOnlySyntax
            ? ("🎓 学术搜索（知网已用原词）：" . preview)
            : ("🎓 学术搜索（Scholar + 知网）：" . preview)
        SysUtils.ShowTip(tipMsg, 1600)
    } catch as err {
        SysUtils.ShowTip("❌ 打开 Google Scholar / 中国知网搜索失败: " . err.Message, 2500)
    }
}

TriggerZLibrarySearch(*) {
    global g_LastCopiedText, PATH_Chrome, URL_ZLibrary, PATH_ZLibraryActivePrompt
    RadialCluster.HideAll()

    clipText := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
    rawText := (clipText != "") ? clipText : Trim(g_LastCopiedText, " `t`r`n")

    baseUrl := (IsSet(URL_ZLibrary) && URL_ZLibrary != "") ? RTrim(URL_ZLibrary, "/") : "https://1lib.sk"
    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"

    if (rawText == "") {
        try {
            Run(browserExe . ' --new-window "' . baseUrl . '/"')
            SysUtils.ShowTip("📚 剪贴板为空，已直接打开 Z-Library 首页", 1500)
        } catch as err {
            SysUtils.ShowTip("❌ 打开 Z-Library 失败: " . err.Message, 2000)
        }
        return
    }

    template := (IsSet(PATH_ZLibraryActivePrompt) && FileExist(PATH_ZLibraryActivePrompt))
        ? Trim(FileRead(PATH_ZLibraryActivePrompt, "UTF-8"), " `t`r`n")
        : "{text}"
    if (template == "")
        template := "{text}"

    finalQuery := InStr(template, "{text}")
        ? StrReplace(template, "{text}", rawText)
        : (rawText . " " . template)
    finalQuery := Trim(RegExReplace(finalQuery, "\s+", " "))
    if (finalQuery == "")
        finalQuery := rawText

    encodedQuery := SysUtils.UriEncode(finalQuery)
    finalUrl := baseUrl . "/s/" . encodedQuery

    try {
        Run(browserExe . ' --new-window "' . finalUrl . '"')
    } catch as err {
        SysUtils.ShowTip("❌ 打开 Z-Library 搜索失败: " . err.Message, 2500)
    }
}

OpenZLibraryHome(*) {
    global URL_ZLibrary
    RadialCluster.HideAll()
    targetUrl := (IsSet(URL_ZLibrary) && URL_ZLibrary != "") ? URL_ZLibrary : "https://1lib.sk/"
    RunChromePWA(targetUrl)
}

TriggerAnnaSearch(*) {
    global g_LastCopiedText, PATH_Chrome, URL_Anna, PATH_AnnaActivePrompt
    RadialCluster.HideAll()

    clipText := Trim(SysUtils.SafeGetClipboard(), " `t`r`n")
    rawText := (clipText != "") ? clipText : Trim(g_LastCopiedText, " `t`r`n")

    baseUrl := (IsSet(URL_Anna) && URL_Anna != "") ? RTrim(URL_Anna, "/") : "https://welib.gl"
    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"

    if (rawText == "") {
        try {
            Run(browserExe . ' --new-window "' . baseUrl . '/"')
            SysUtils.ShowTip("🏛️ 剪贴板为空，已直接打开 WeLib 首页", 1500)
        } catch as err {
            SysUtils.ShowTip("❌ 打开 WeLib 失败: " . err.Message, 2000)
        }
        return
    }

    template := (IsSet(PATH_AnnaActivePrompt) && FileExist(PATH_AnnaActivePrompt))
        ? Trim(FileRead(PATH_AnnaActivePrompt, "UTF-8"), " `t`r`n")
        : "{text}"
    if (template == "")
        template := "{text}"

    finalQuery := InStr(template, "{text}")
        ? StrReplace(template, "{text}", rawText)
        : (rawText . " " . template)
    finalQuery := Trim(RegExReplace(finalQuery, "\s+", " "))
    if (finalQuery == "")
        finalQuery := rawText

    encodedQuery := SysUtils.UriEncode(finalQuery)
    finalUrl := baseUrl . "/search?q=" . encodedQuery

    try {
        Run(browserExe . ' --new-window "' . finalUrl . '"')
    } catch as err {
        SysUtils.ShowTip("❌ 打开 WeLib 搜索失败: " . err.Message, 2500)
    }
}

OpenAnnaHome(*) {
    global URL_Anna
    RadialCluster.HideAll()
    targetUrl := (IsSet(URL_Anna) && URL_Anna != "") ? URL_Anna : "https://welib.gl/"
    RunChromePWA(targetUrl)
}

TriggerYouGlish(*) {
    global g_LastCopiedText, PATH_Chrome
    RadialCluster.HideAll()

    rawText := Trim(g_LastCopiedText != "" ? g_LastCopiedText : SysUtils.SafeGetClipboard(), " `t`r`n")
    browserExe := FileExist(PATH_Chrome) ? ('"' PATH_Chrome '"') : "chrome.exe"

    if (rawText == "") {
        try {
            Run(browserExe . ' --new-window --app="https://youglish.com/"')
        } catch as err {
            SysUtils.ShowTip("❌ 启动 YouGlish 失败: " . err.Message, 2000)
        }
        return
    }

    encoded := SysUtils.UriEncode(rawText)
    finalUrl := "https://youglish.com/pronounce/" . encoded . "/english"

    try {
        Run(browserExe . ' --new-window --app="' . finalUrl . '"')
    } catch as err {
        SysUtils.ShowTip("❌ 启动 YouGlish 失败: " . err.Message, 2000)
    }
}
````

---

### 126. `Z-Modules\symbol-input\run_symbol.vbs`

* **文件名**：`run_symbol.vbs`
* **相对路径**：`Z-Modules\symbol-input\run_symbol.vbs`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\symbol-input\run_symbol.vbs`
* **文件类型**：VBScript 脚本 (`.vbs`)
* **代码行数**：13 行

````vbscript
Set WshShell = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")

scriptDir = fso.GetParentFolderName(WScript.ScriptFullName)
pyScript = Chr(34) & scriptDir & "\symbol_input.py" & Chr(34)

pageArg = "0"
If WScript.Arguments.Count > 0 Then
    pageArg = WScript.Arguments(0)
End If

cmd = "pythonw.exe " & pyScript & " --page " & pageArg
WshShell.Run cmd, 0, False
````

---

### 127. `Z-Modules\symbol-input\run_test_Python.bat`

* **文件名**：`run_test_Python.bat`
* **相对路径**：`Z-Modules\symbol-input\run_test_Python.bat`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\symbol-input\run_test_Python.bat`
* **文件类型**：Windows 批处理 (`.bat`)
* **代码行数**：70 行

````batch
@echo off
chcp 65001 >nul
cd /d "%~dp0"
setlocal enabledelayedexpansion

set "py_count=0"

:: 遍历当前目录下的所有 .py 文件并记录编号
for %%f in (*.py) do (
    set /a py_count+=1
    set "py_!py_count!=%%f"
)

:: 判断文件数量
if !py_count! equ 0 goto :no_py
if !py_count! equ 1 (
    set "target_py=!py_1!"
    goto :run_py
)

:: 存在多个 Python 文件时，进入交互选择菜单
:select_py
cls
echo ========================================================
echo 检测到当前目录下存在 !py_count! 个 Python 脚本，请选择：
echo ========================================================
for /l %%i in (1, 1, !py_count!) do (
    echo   [%%i] !py_%%i!
)
echo ========================================================
echo.

set "choice="
set /p "choice=请输入要运行的脚本序号 (1-!py_count!): "

:: 校验输入有效性
if not defined choice goto :invalid_choice
for /f "delims=0123456789" %%a in ("!choice!") do goto :invalid_choice
if !choice! lss 1 goto :invalid_choice
if !choice! gtr !py_count! goto :invalid_choice

set "target_py=!py_%choice%!"
goto :run_py

:invalid_choice
echo.
echo [错误] 输入的序号无效，按任意键重新选择...
pause >nul
goto :select_py

:run_py
echo.
echo ========================================================
echo [已选定] !target_py!
echo [运行中] 正在启动 Python 脚本...
echo ========================================================
echo.

:: 运行选定的 Python 脚本
python "!target_py!"

:: 执行完毕后立即退出并关闭窗口
exit

:no_py
echo ========================================================
echo [错误] 当前目录下未找到任何 .py 文件！
echo ========================================================
timeout /t 2 >nul
exit
````

---

### 128. `Z-Modules\symbol-input\symbol_input.py`

* **文件名**：`symbol_input.py`
* **相对路径**：`Z-Modules\symbol-input\symbol_input.py`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\symbol-input\symbol_input.py`
* **文件类型**：Python 脚本 (`.py`)
* **代码行数**：1111 行

````python
# -*- coding: utf-8 -*-
"""
Hotkey-R - Iridescent Light Acrylic Symbol Input Palette
高透亮色亚克力单页符号面板 (独立钩子线程防失灵 + 64位指针安全 + 单实例互斥版)
"""

import sys
import os
import time
import json
import queue
import atexit
import argparse
import threading
import ctypes
from ctypes import wintypes
import tkinter as tk
import tkinter.font as tkFont

# ==============================================================================
# 0. 全局异常防护与日志记录
# ==============================================================================
def handle_fatal_exception(exc_type, exc_value, exc_traceback):
    import traceback
    err_msg = "".join(traceback.format_exception(exc_type, exc_value, exc_traceback))
    log_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "symbol_error.log")
    try:
        with open(log_path, "a", encoding="utf-8") as f:
            f.write(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}]\n{err_msg}\n{'-'*60}\n")
    except Exception:
        pass
    ctypes.windll.user32.MessageBoxW(0, f"Symbol Input error:\n\n{err_msg[:600]}", "Symbol Input Error", 0x10)

sys.excepthook = handle_fatal_exception

# ==============================================================================
# 1. 核心 Unicode 上下角标字典
# ==============================================================================
SUPERSCRIPT_MAP = {
    '0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴',
    '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹',
    '+': '⁺', '-': '⁻', '=': '⁼', '(': '⁽', ')': '⁾',
    'n': 'ⁿ', 'i': 'ⁱ', 'x': 'ˣ', 'y': 'ʸ', 'z': 'ᶻ',
    'a': 'ᵃ', 'b': 'ᵇ', 'c': 'ᶜ', 'd': 'ᵈ', 'e': 'ᵉ',
    'f': 'ᶠ', 'g': 'ᵍ', 'h': 'ʰ', 'j': 'ʲ', 'k': 'ᵏ',
    'l': 'ˡ', 'm': 'ᵐ', 'o': 'ᵒ', 'p': 'ᵖ', 'r': 'ʳ',
    's': 'ˢ', 't': 'ᵗ', 'u': 'ᵘ', 'v': 'ᵛ', 'w': 'ʷ',
    'A': 'ᴬ', 'B': 'ᴮ', 'D': 'ᴰ', 'E': 'ᴱ', 'G': 'ᴳ',
    'H': 'ᴴ', 'I': 'ᴵ', 'J': 'ᴶ', 'K': 'ᴷ', 'L': 'ᴸ',
    'M': 'ᴹ', 'N': 'ᴺ', 'O': 'ᴼ', 'P': 'ᴾ', 'R': 'ᴿ',
    'T': 'ᵀ', 'U': 'ᵁ', 'V': 'ⱽ', 'W': 'ᵂ'
}

SUBSCRIPT_MAP = {
    '0': '₀', '1': '₁', '2': '₂', '3': '₃', '4': '₄',
    '5': '₅', '6': '₆', '7': '₇', '8': '₈', '9': '₉',
    '+': '₊', '-': '₋', '=': '₌', '(': '₍', ')': '₎',
    'a': 'ₐ', 'e': 'ₑ', 'h': 'ₕ', 'i': 'ᵢ', 'j': 'ⱼ',
    'k': 'ₖ', 'l': 'ₗ', 'm': 'ₘ', 'n': 'ₙ', 'o': 'ₒ',
    'p': 'ₚ', 'r': 'ᵣ', 's': 'ₛ', 't': 'ₜ', 'u': 'ᵤ',
    'v': 'ᵥ', 'x': 'ₓ'
}

def convert_to_superscript(text: str) -> str:
    return "".join(SUPERSCRIPT_MAP.get(ch, ch) for ch in text)

def convert_to_subscript(text: str) -> str:
    return "".join(SUBSCRIPT_MAP.get(ch, ch) for ch in text)

# ==============================================================================
# 2. 默认 32 个精选单页符号排布 (4行 x 8列) 与配置管理
# ==============================================================================
CONFIG_FILE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "symbols_config.json")

DEFAULT_SINGLE_PAGE_CONFIG = [
    [
        [{"disp": "“ ”", "out": "“”", "offset": 1}, {"disp": "‘ ’", "out": "‘’", "offset": 1}, {"disp": "《》", "out": "《》", "offset": 1}, {"disp": "【】", "out": "【】", "offset": 1}, {"disp": "—", "out": "—"}, {"disp": "•", "out": "•"}, {"disp": "§", "out": "§"}, {"disp": "℃", "out": "℃"}],
        [{"disp": "→", "out": "→"}, {"disp": "←", "out": "←"}, {"disp": "↑", "out": "↑"}, {"disp": "↓", "out": "↓"}, {"disp": "↔", "out": "↔"}, {"disp": "⇒", "out": "⇒"}, {"disp": "⇐", "out": "⇐"}, {"disp": "►", "out": "►"}],
        [{"disp": "✓", "out": "✓"}, {"disp": "✗", "out": "✗"}, {"disp": "±", "out": "±"}, {"disp": "×", "out": "×"}, {"disp": "÷", "out": "÷"}, {"disp": "≠", "out": "≠"}, {"disp": "≈", "out": "≈"}, {"disp": "°", "out": "°"}],
        [{"disp": "≤", "out": "≤"}, {"disp": "≥", "out": "≥"}, {"disp": "√", "out": "√"}, {"disp": "²", "out": "²"}, {"disp": "³", "out": "³"}, {"disp": "ⁿ", "out": "ⁿ"}, {"disp": "xⁿ", "act": "custom_super"}, {"disp": "xₙ", "act": "custom_sub"}]
    ]
]

def load_pages_config():
    if os.path.exists(CONFIG_FILE_PATH):
        try:
            with open(CONFIG_FILE_PATH, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, list) and len(data) == 1 and len(data[0]) == 4 and len(data[0][0]) == 8:
                    return data
        except Exception:
            pass
    save_pages_config(DEFAULT_SINGLE_PAGE_CONFIG)
    return DEFAULT_SINGLE_PAGE_CONFIG

def save_pages_config(config_data):
    try:
        with open(CONFIG_FILE_PATH, "w", encoding="utf-8") as f:
            json.dump(config_data, f, ensure_ascii=False, indent=2)
    except Exception:
        pass

COLUMN_COLORS = [
    "#E65100",  # 列 0: 暖阳琥珀橙
    "#E91E63",  # 列 1: 珊瑚粉红
    "#8E24AA",  # 列 2: 晶石紫晶
    "#0288D1",  # 列 3: 电光天青
    "#00897B",  # 列 4: 冰透翡翠
    "#F57C00",  # 列 5: 耀金琥珀
    "#D81B60",  # 列 6: 玫瑰晶红
    "#0097A7"   # 列 7: 孔雀深青
]

# ==============================================================================
# 3. Windows 底层 API 严格 64 位类型绑定与穿透激活引擎
# ==============================================================================
user32 = ctypes.WinDLL("user32", use_last_error=True)
kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)

LRESULT = ctypes.c_ssize_t
ULONG_PTR = ctypes.c_size_t

class GUITHREADINFO(ctypes.Structure):
    _fields_ = [
        ("cbSize", wintypes.DWORD),
        ("flags", wintypes.DWORD),
        ("hwndActive", wintypes.HWND),
        ("hwndFocus", wintypes.HWND),
        ("hwndCapture", wintypes.HWND),
        ("hwndMenuOwner", wintypes.HWND),
        ("hwndMoveSize", wintypes.HWND),
        ("hwndCaret", wintypes.HWND),
        ("rcCaret", wintypes.RECT)
    ]

class MOUSEINPUT(ctypes.Structure):
    _fields_ = [
        ("dx", wintypes.LONG),
        ("dy", wintypes.LONG),
        ("mouseData", wintypes.DWORD),
        ("dwFlags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ULONG_PTR)
    ]

class KEYBDINPUT(ctypes.Structure):
    _fields_ = [
        ("wVk", wintypes.WORD),
        ("wScan", wintypes.WORD),
        ("dwFlags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ULONG_PTR)
    ]

class HARDWAREINPUT(ctypes.Structure):
    _fields_ = [
        ("uMsg", wintypes.DWORD),
        ("wParamL", wintypes.WORD),
        ("wParamH", wintypes.WORD)
    ]

class INPUT_UNION(ctypes.Union):
    _fields_ = [
        ("mi", MOUSEINPUT),
        ("ki", KEYBDINPUT),
        ("hi", HARDWAREINPUT)
    ]

class INPUT(ctypes.Structure):
    _fields_ = [
        ("type", wintypes.DWORD),
        ("u", INPUT_UNION)
    ]

class KBDLLHOOKSTRUCT(ctypes.Structure):
    _fields_ = [
        ("vkCode", wintypes.DWORD),
        ("scanCode", wintypes.DWORD),
        ("flags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ULONG_PTR)
    ]

INPUT_KEYBOARD = 1
KEYEVENTF_KEYUP = 0x0002
KEYEVENTF_UNICODE = 0x0004
VK_LEFT = 0x25

WH_KEYBOARD_LL = 13
WM_KEYDOWN = 0x0100
WM_KEYUP = 0x0101
WM_SYSKEYDOWN = 0x0104
WM_SYSKEYUP = 0x0105
WM_QUIT = 0x0012
WM_CLOSE = 0x0010

HOOKPROC = ctypes.WINFUNCTYPE(LRESULT, ctypes.c_int, wintypes.WPARAM, wintypes.LPARAM)

# Kernel32 64-bit safe prototypes
kernel32.GetModuleHandleW.argtypes = [wintypes.LPCWSTR]
kernel32.GetModuleHandleW.restype = wintypes.HMODULE
kernel32.GetCurrentThreadId.argtypes = []
kernel32.GetCurrentThreadId.restype = wintypes.DWORD
kernel32.CreateMutexW.argtypes = [wintypes.LPVOID, wintypes.BOOL, wintypes.LPCWSTR]
kernel32.CreateMutexW.restype = wintypes.HANDLE
kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
kernel32.CloseHandle.restype = wintypes.BOOL

# User32 64-bit safe prototypes
user32.SendInput.argtypes = [wintypes.UINT, ctypes.POINTER(INPUT), ctypes.c_int]
user32.SendInput.restype = wintypes.UINT
user32.CallNextHookEx.argtypes = [wintypes.HHOOK, ctypes.c_int, wintypes.WPARAM, wintypes.LPARAM]
user32.CallNextHookEx.restype = LRESULT
user32.SetWindowsHookExW.argtypes = [ctypes.c_int, HOOKPROC, wintypes.HINSTANCE, wintypes.DWORD]
user32.SetWindowsHookExW.restype = wintypes.HHOOK
user32.UnhookWindowsHookEx.argtypes = [wintypes.HHOOK]
user32.UnhookWindowsHookEx.restype = wintypes.BOOL
user32.GetMessageW.argtypes = [ctypes.POINTER(wintypes.MSG), wintypes.HWND, wintypes.UINT, wintypes.UINT]
user32.GetMessageW.restype = wintypes.BOOL
user32.TranslateMessage.argtypes = [ctypes.POINTER(wintypes.MSG)]
user32.TranslateMessage.restype = wintypes.BOOL
user32.DispatchMessageW.argtypes = [ctypes.POINTER(wintypes.MSG)]
user32.DispatchMessageW.restype = LRESULT
user32.PostThreadMessageW.argtypes = [wintypes.DWORD, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
user32.PostThreadMessageW.restype = wintypes.BOOL
user32.GetForegroundWindow.argtypes = []
user32.GetForegroundWindow.restype = wintypes.HWND
user32.IsWindow.argtypes = [wintypes.HWND]
user32.IsWindow.restype = wintypes.BOOL
user32.SetForegroundWindow.argtypes = [wintypes.HWND]
user32.SetForegroundWindow.restype = wintypes.BOOL
user32.BringWindowToTop.argtypes = [wintypes.HWND]
user32.BringWindowToTop.restype = wintypes.BOOL
user32.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
user32.GetWindowThreadProcessId.restype = wintypes.DWORD
user32.AttachThreadInput.argtypes = [wintypes.DWORD, wintypes.DWORD, wintypes.BOOL]
user32.AttachThreadInput.restype = wintypes.BOOL
user32.GetGUIThreadInfo.argtypes = [wintypes.DWORD, ctypes.POINTER(GUITHREADINFO)]
user32.GetGUIThreadInfo.restype = wintypes.BOOL
user32.ClientToScreen.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.POINT)]
user32.ClientToScreen.restype = wintypes.BOOL
user32.GetCursorPos.argtypes = [ctypes.POINTER(wintypes.POINT)]
user32.GetCursorPos.restype = wintypes.BOOL
user32.GetParent.argtypes = [wintypes.HWND]
user32.GetParent.restype = wintypes.HWND
user32.GetWindowLongW.argtypes = [wintypes.HWND, ctypes.c_int]
user32.GetWindowLongW.restype = wintypes.LONG
user32.SetWindowLongW.argtypes = [wintypes.HWND, ctypes.c_int, wintypes.LONG]
user32.SetWindowLongW.restype = wintypes.LONG
user32.FindWindowW.argtypes = [wintypes.LPCWSTR, wintypes.LPCWSTR]
user32.FindWindowW.restype = wintypes.HWND
user32.PostMessageW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
user32.PostMessageW.restype = wintypes.BOOL

WINDOW_TITLE = "RaymondSymbolPalette"
MUTEX_NAME = "Local\\Raymond_SymbolPalette_SingleInstance_Mutex"
g_instance_mutex = None

def acquire_single_instance_and_close_previous():
    """清理可能残留的旧符号面板实例并建立单实例互斥锁，防止钩子冲突"""
    global g_instance_mutex
    old_hwnd = user32.FindWindowW(None, WINDOW_TITLE)
    if old_hwnd and user32.IsWindow(old_hwnd):
        user32.PostMessageW(old_hwnd, WM_CLOSE, 0, 0)
        time.sleep(0.04)

    g_instance_mutex = kernel32.CreateMutexW(None, True, MUTEX_NAME)

def release_single_instance_mutex():
    global g_instance_mutex
    if g_instance_mutex:
        try:
            kernel32.CloseHandle(g_instance_mutex)
        except Exception:
            pass
        g_instance_mutex = None

atexit.register(release_single_instance_mutex)

def focus_target_window(target_hwnd: int):
    if not target_hwnd or not user32.IsWindow(target_hwnd):
        return
    fg = user32.GetForegroundWindow()
    if fg == target_hwnd:
        return

    cur_tid = kernel32.GetCurrentThreadId()
    fg_tid = user32.GetWindowThreadProcessId(fg, None) if fg else 0
    tgt_tid = user32.GetWindowThreadProcessId(target_hwnd, None)

    attached_fg = False
    attached_tgt = False
    try:
        if fg_tid and fg_tid != cur_tid:
            attached_fg = bool(user32.AttachThreadInput(cur_tid, fg_tid, True))
        if tgt_tid and tgt_tid != cur_tid:
            attached_tgt = bool(user32.AttachThreadInput(cur_tid, tgt_tid, True))

        user32.BringWindowToTop(target_hwnd)
        user32.SetForegroundWindow(target_hwnd)
    finally:
        if attached_fg:
            user32.AttachThreadInput(cur_tid, fg_tid, False)
        if attached_tgt:
            user32.AttachThreadInput(cur_tid, tgt_tid, False)

def send_text_and_offset(text_to_send: str, target_hwnd: int, cursor_offset: int = 0):
    if not text_to_send:
        return

    if target_hwnd and user32.GetForegroundWindow() != target_hwnd and user32.IsWindow(target_hwnd):
        focus_target_window(target_hwnd)
        time.sleep(0.025)

    # 1. 注入 Unicode 字符串
    inputs_list = []
    for ch in text_to_send:
        code = ord(ch)
        inp_down = INPUT(type=INPUT_KEYBOARD)
        inp_down.u.ki = KEYBDINPUT(wVk=0, wScan=code, dwFlags=KEYEVENTF_UNICODE, time=0, dwExtraInfo=0)
        inp_up = INPUT(type=INPUT_KEYBOARD)
        inp_up.u.ki = KEYBDINPUT(wVk=0, wScan=code, dwFlags=KEYEVENTF_UNICODE | KEYEVENTF_KEYUP, time=0, dwExtraInfo=0)
        inputs_list.extend([inp_down, inp_up])

    c_inputs = (INPUT * len(inputs_list))(*inputs_list)
    user32.SendInput(len(inputs_list), c_inputs, ctypes.sizeof(INPUT))

    # 2. 成对符号回退光标（左退格）
    if cursor_offset > 0:
        time.sleep(0.02)
        left_inputs = []
        for _ in range(cursor_offset):
            k_down = INPUT(type=INPUT_KEYBOARD)
            k_down.u.ki = KEYBDINPUT(wVk=VK_LEFT, wScan=0, dwFlags=0, time=0, dwExtraInfo=0)
            k_up = INPUT(type=INPUT_KEYBOARD)
            k_up.u.ki = KEYBDINPUT(wVk=VK_LEFT, wScan=0, dwFlags=KEYEVENTF_KEYUP, time=0, dwExtraInfo=0)
            left_inputs.extend([k_down, k_up])

        c_left = (INPUT * len(left_inputs))(*left_inputs)
        user32.SendInput(len(left_inputs), c_left, ctypes.sizeof(INPUT))

def get_caret_anchor() -> tuple:
    fg_hwnd = user32.GetForegroundWindow()
    try:
        gui_info = GUITHREADINFO()
        gui_info.cbSize = ctypes.sizeof(GUITHREADINFO)
        fg_thread = user32.GetWindowThreadProcessId(fg_hwnd, None)

        if fg_thread and user32.GetGUIThreadInfo(fg_thread, ctypes.byref(gui_info)):
            if gui_info.hwndCaret:
                pt = wintypes.POINT(gui_info.rcCaret.left, gui_info.rcCaret.bottom + 4)
                user32.ClientToScreen(gui_info.hwndCaret, ctypes.byref(pt))
                if pt.x > 0 or pt.y > 0:
                    return pt.x, pt.y, fg_hwnd
    except Exception:
        pass

    pt_cursor = wintypes.POINT()
    user32.GetCursorPos(ctypes.byref(pt_cursor))
    return pt_cursor.x + 14, pt_cursor.y + 18, fg_hwnd

# ==============================================================================
# 4. 独立低级键盘钩子线程 (彻底隔离 UI 渲染延迟，杜绝 Windows 超时摘除钩子)
# ==============================================================================
g_hook_capture_grid = False
g_hook_event_queue = queue.SimpleQueue()
g_swallowed_vks = set()

INTERCEPT_VKS = {
    0x1B: "esc",    # Escape
    0x0D: "enter",  # Return
    0x20: "space",  # Space
    0x26: "up",     # Up
    0x28: "down",   # Down
    0x25: "left",   # Left
    0x27: "right",  # Right
}

def _low_level_keyboard_proc(nCode, wParam, lParam):
    global g_hook_capture_grid, g_swallowed_vks
    if nCode >= 0:
        kb = KBDLLHOOKSTRUCT.from_address(lParam)
        vk = kb.vkCode

        if vk in INTERCEPT_VKS:
            if wParam in (WM_KEYDOWN, WM_SYSKEYDOWN):
                if g_hook_capture_grid:
                    g_swallowed_vks.add(vk)
                    g_hook_event_queue.put(INTERCEPT_VKS[vk])
                    return 1
            elif wParam in (WM_KEYUP, WM_SYSKEYUP):
                if vk in g_swallowed_vks:
                    g_swallowed_vks.discard(vk)
                    return 1

    return user32.CallNextHookEx(None, nCode, wParam, lParam)

# 保持全局强引用防止 C 回调函数被 Python GC 回收
HOOK_PROC_DELEGATE = HOOKPROC(_low_level_keyboard_proc)

class KeyboardHookWorker:
    def __init__(self):
        self.thread = None
        self.thread_id = 0
        self.hook_handle = None
        self._ready_event = threading.Event()

    def start(self):
        if self.thread and self.thread.is_alive():
            return
        self._ready_event.clear()
        self.thread = threading.Thread(target=self._run_loop, name="SymbolHookThread", daemon=True)
        self.thread.start()
        self._ready_event.wait(timeout=0.5)

    def _run_loop(self):
        self.thread_id = kernel32.GetCurrentThreadId()
        # 对于 WH_KEYBOARD_LL (dwThreadId=0)，hMod 传入 None 最安全且完全免疫 ASLR 基址问题
        self.hook_handle = user32.SetWindowsHookExW(WH_KEYBOARD_LL, HOOK_PROC_DELEGATE, None, 0)
        if not self.hook_handle:
            h_mod = kernel32.GetModuleHandleW(None)
            self.hook_handle = user32.SetWindowsHookExW(WH_KEYBOARD_LL, HOOK_PROC_DELEGATE, h_mod, 0)

        self._ready_event.set()
        if not self.hook_handle:
            return

        msg = wintypes.MSG()
        try:
            while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) > 0:
                user32.TranslateMessage(ctypes.byref(msg))
                user32.DispatchMessageW(ctypes.byref(msg))
        finally:
            if self.hook_handle:
                user32.UnhookWindowsHookEx(self.hook_handle)
                self.hook_handle = None

    def stop(self):
        global g_hook_capture_grid
        g_hook_capture_grid = False
        if self.thread_id:
            try:
                user32.PostThreadMessageW(self.thread_id, WM_QUIT, 0, 0)
            except Exception:
                pass
            self.thread_id = 0

# ==============================================================================
# 5. 亮色亚克力水晶单页面板管理器
# ==============================================================================
class SymbolPaletteApp:
    def __init__(self, target_hwnd: int = 0, caret_x=None, caret_y=None):
        global g_hook_capture_grid

        try:
            ctypes.windll.shcore.SetProcessDpiAwareness(1)
        except Exception:
            pass

        self.root = tk.Tk()
        self.root.title(WINDOW_TITLE)
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        self.root.attributes("-alpha", 0.94)
        self.root.protocol("WM_DELETE_WINDOW", self.safe_destroy)

        self.pages_config = load_pages_config()
        self.current_page = 0
        self.selected_row = 0
        self.selected_col = 0
        self.mode = "grid"             # "grid", "custom_script", "edit_mode", "closing"
        self.script_target = "super"

        self.swap_source = None
        self.editing_slot = None
        self._destroyed = False

        # 4行 x 8列 几何尺寸
        self.cell_w = 46
        self.cell_h = 40
        self.spacing = 6
        self.pad_x = 14
        self.pad_top = 44
        self.pad_bottom = 28

        self.grid_rows = 4
        self.grid_cols = 8

        self.win_w = self.pad_x * 2 + (self.grid_cols * self.cell_w) + ((self.grid_cols - 1) * self.spacing)
        self.win_h = self.pad_top + self.pad_bottom + (self.grid_rows * self.cell_h) + ((self.grid_rows - 1) * self.spacing)

        # 捕获启动时的真实目标输入窗口与锚点坐标
        detected_x, detected_y, detected_hwnd = get_caret_anchor()
        self.target_hwnd = target_hwnd if (target_hwnd and user32.IsWindow(target_hwnd)) else detected_hwnd
        anchor_x = caret_x if caret_x is not None else detected_x
        anchor_y = caret_y if caret_y is not None else detected_y

        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()

        pos_x = anchor_x
        pos_y = anchor_y
        if pos_x + self.win_w > screen_w - 12:
            pos_x = screen_w - self.win_w - 12
        if pos_x < 12:
            pos_x = 12

        if pos_y + self.win_h > screen_h - 12:
            pos_y = anchor_y - self.win_h - 26
        if pos_y < 12:
            pos_y = 12

        self.root.geometry(f"{self.win_w}x{self.win_h}+{pos_x}+{pos_y}")
        self.root.configure(bg="#F1F3F9")

        # 设置 WS_EX_NOACTIVATE 避免点击抢占输入框焦点
        self.apply_no_activate()

        self.canvas = tk.Canvas(
            self.root,
            width=self.win_w,
            height=self.win_h,
            bg="#F1F3F9",
            highlightthickness=0
        )
        self.canvas.pack(fill="both", expand=True)

        # 字体
        self.font_btn = tkFont.Font(family="Segoe UI", size=8, weight="bold")
        self.font_title = tkFont.Font(family="Segoe UI", size=9, weight="bold")
        self.font_symbol = tkFont.Font(family="Segoe UI Symbol", size=14, weight="bold")
        self.font_symbol_pair = tkFont.Font(family="Segoe UI Symbol", size=10, weight="bold")
        self.font_symbol_sel = tkFont.Font(family="Segoe UI Symbol", size=15, weight="bold")
        self.font_tip = tkFont.Font(family="Segoe UI", size=8)

        # 自定义角标输入框
        self.entry_var = tk.StringVar()
        self.entry_var.trace_add("write", self.on_custom_input_change)
        self.custom_entry = tk.Entry(
            self.root,
            textvariable=self.entry_var,
            font=("Segoe UI", 12, "bold"),
            justify="center",
            bg="#FFFFFF",
            fg="#1E293B",
            relief="solid",
            bd=1,
            highlightcolor="#0288D1",
            highlightthickness=2
        )
        self.custom_entry.bind("<Return>", lambda e: self.commit_selection())
        self.custom_entry.bind("<Escape>", lambda e: self.exit_custom_mode())

        # 详细修改卡片
        self.edit_frame = tk.Frame(self.root, bg="#FFFFFF", bd=1, relief="solid", highlightthickness=1, highlightbackground="#0288D1")
        self.init_edit_frame_widgets()

        # 事件监听
        self.root.bind("<Key>", self.on_key_press)
        self.canvas.bind("<Motion>", self.on_mouse_move)
        self.canvas.bind("<Button-1>", self.on_mouse_click)
        self.canvas.bind("<Button-3>", self.on_mouse_right_click)

        # 启动独立后台钩子线程并激活 grid 拦截
        self.hook_worker = KeyboardHookWorker()
        self.hook_worker.start()
        g_hook_capture_grid = True
        atexit.register(self.hook_worker.stop)

        # 10ms 高频轮询无锁按键事件队列
        self.root.after(10, self.poll_hook_queue)

        # 10秒无操作自毁定时器
        self.auto_close_id = self.root.after(10000, self.safe_destroy)

        self.render()

    def apply_no_activate(self):
        self.root.update_idletasks()
        hwnd = user32.GetParent(self.root.winfo_id())
        if not hwnd:
            hwnd = self.root.winfo_id()
        self.panel_hwnd = hwnd
        GWL_EXSTYLE = -20
        WS_EX_NOACTIVATE = 0x08000000
        WS_EX_TOPMOST = 0x00000008
        WS_EX_TOOLWINDOW = 0x00000080
        style = user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
        user32.SetWindowLongW(hwnd, GWL_EXSTYLE, style | WS_EX_NOACTIVATE | WS_EX_TOPMOST | WS_EX_TOOLWINDOW)

    def set_hook_enabled(self, enabled: bool):
        global g_hook_capture_grid
        g_hook_capture_grid = enabled

    def poll_hook_queue(self):
        if self._destroyed:
            return
        try:
            while True:
                action = g_hook_event_queue.get_nowait()
                if self.mode != "grid":
                    continue
                if action == "esc":
                    self.safe_destroy()
                    return
                elif action in ("enter", "space"):
                    self.commit_selection()
                    return
                elif action == "up":
                    self.move_selection(-1, 0)
                elif action == "down":
                    self.move_selection(1, 0)
                elif action == "left":
                    self.move_selection(0, -1)
                elif action == "right":
                    self.move_selection(0, 1)
        except queue.Empty:
            pass

        if not self._destroyed:
            self.root.after(10, self.poll_hook_queue)

    def reset_timer(self):
        if self.mode in ("edit_mode", "closing") or self._destroyed:
            return
        if self.auto_close_id:
            try:
                self.root.after_cancel(self.auto_close_id)
            except Exception:
                pass
        self.auto_close_id = self.root.after(10000, self.safe_destroy)

    def safe_destroy(self):
        if self._destroyed:
            return
        self._destroyed = True
        self.mode = "closing"
        self.set_hook_enabled(False)
        if getattr(self, "hook_worker", None):
            self.hook_worker.stop()
        release_single_instance_mutex()
        try:
            self.root.destroy()
        except Exception:
            pass

    def move_selection(self, dr, dc):
        if self.mode != "grid":
            return
        self.reset_timer()
        self.selected_row = (self.selected_row + dr) % self.grid_rows
        self.selected_col = (self.selected_col + dc) % self.grid_cols
        self.render()

    def init_edit_frame_widgets(self):
        title_lbl = tk.Label(self.edit_frame, text="Customize Symbol", font=("Segoe UI", 9, "bold"), bg="#FFFFFF", fg="#1E293B")
        title_lbl.pack(pady=(6, 4))

        form_frame = tk.Frame(self.edit_frame, bg="#FFFFFF")
        form_frame.pack(padx=10, pady=2)

        tk.Label(form_frame, text="Display Name:", font=("Segoe UI", 8), bg="#FFFFFF", fg="#64748B").grid(row=0, column=0, sticky="w", pady=2)
        self.edit_disp_entry = tk.Entry(form_frame, font=("Segoe UI", 9), width=14, bd=1, relief="solid")
        self.edit_disp_entry.grid(row=0, column=1, pady=2, padx=(4, 0))

        tk.Label(form_frame, text="Output Text:", font=("Segoe UI", 8), bg="#FFFFFF", fg="#64748B").grid(row=1, column=0, sticky="w", pady=2)
        self.edit_out_entry = tk.Entry(form_frame, font=("Segoe UI", 9), width=14, bd=1, relief="solid")
        self.edit_out_entry.grid(row=1, column=1, pady=2, padx=(4, 0))

        tk.Label(form_frame, text="Cursor Offset:", font=("Segoe UI", 8), bg="#FFFFFF", fg="#64748B").grid(row=2, column=0, sticky="w", pady=2)
        self.edit_offset_entry = tk.Entry(form_frame, font=("Segoe UI", 9), width=14, bd=1, relief="solid")
        self.edit_offset_entry.grid(row=2, column=1, pady=2, padx=(4, 0))

        btn_box = tk.Frame(self.edit_frame, bg="#FFFFFF")
        btn_box.pack(pady=(6, 8))

        save_btn = tk.Button(btn_box, text="Save", font=("Segoe UI", 8, "bold"), bg="#0288D1", fg="#FFFFFF", relief="flat", padx=10, command=self.save_slot_edit)
        save_btn.pack(side="left", padx=4)

        cancel_btn = tk.Button(btn_box, text="Cancel", font=("Segoe UI", 8), bg="#E2E8F0", fg="#475569", relief="flat", padx=8, command=self.close_slot_edit)
        cancel_btn.pack(side="left", padx=4)

    def draw_round_rect(self, x1, y1, x2, y2, radius=10, **kwargs):
        points = [
            x1 + radius, y1,
            x2 - radius, y1,
            x2, y1,
            x2, y1 + radius,
            x2, y2 - radius,
            x2, y2,
            x2 - radius, y2,
            x1 + radius, y2,
            x1, y2,
            x1, y2 - radius,
            x1, y1 + radius,
            x1, y1
        ]
        return self.canvas.create_polygon(points, smooth=True, **kwargs)

    def render(self):
        if self._destroyed:
            return
        self.canvas.delete("all")
        w, h = self.win_w, self.win_h

        # 1. 冰晶浅色亚克力底板
        self.draw_round_rect(2, 2, w - 2, h - 2, radius=16, fill="#FBFBFE", outline="#DCE2EE", width=1.5)

        # 2. 顶部棱镜折射渐变光条
        seg = (w - 48) / 3
        x_start = 24
        self.canvas.create_line(x_start, 2, x_start + seg, 2, fill="#FFA726", width=2)
        self.canvas.create_line(x_start + seg, 2, x_start + seg * 2, 2, fill="#FF4081", width=2)
        self.canvas.create_line(x_start + seg * 2, 2, x_start + seg * 3, 2, fill="#00E5FF", width=2)

        if self.mode == "custom_script":
            self.render_custom_mode()
        else:
            self.render_grid_mode()

    def render_grid_mode(self):
        w, h = self.win_w, self.win_h
        self.custom_entry.place_forget()

        if self.mode == "edit_mode":
            self.draw_round_rect(12, 13, 62, 31, radius=5, fill="#E0F2FE", outline="#0288D1", width=1)
            self.canvas.create_text(37, 22, text="✓ Done", font=self.font_btn, fill="#0288D1")

            self.draw_round_rect(68, 13, 114, 31, radius=5, fill="#F1F5F9", outline="#CBD5E1", width=1)
            self.canvas.create_text(91, 22, text="+ Add", font=self.font_btn, fill="#475569")

            self.canvas.create_text(122, 22, text="Edit Mode", font=self.font_title, fill="#E65100", anchor="w")
        else:
            self.draw_round_rect(12, 13, 60, 31, radius=5, fill="#F1F5F9", outline="#CBD5E1", width=1)
            self.canvas.create_text(36, 22, text="⚙ Edit", font=self.font_btn, fill="#64748B")

            self.canvas.create_text(68, 22, text="Symbol Palette", font=self.font_title, fill="#374151", anchor="w")

        page_items = self.pages_config[0]

        for r in range(self.grid_rows):
            for c in range(self.grid_cols):
                item = page_items[r][c]
                disp_text = item["disp"]
                cx = self.pad_x + c * (self.cell_w + self.spacing)
                cy = self.pad_top + r * (self.cell_h + self.spacing)

                is_cursor_selected = (r == self.selected_row and c == self.selected_col)
                is_swap_source = (self.swap_source == (r, c))
                col_accent = COLUMN_COLORS[c % len(COLUMN_COLORS)]

                font_to_use = self.font_symbol_pair if len(disp_text) > 1 else self.font_symbol
                if is_cursor_selected:
                    font_to_use = self.font_symbol_sel

                if is_swap_source:
                    self.draw_round_rect(
                        cx, cy, cx + self.cell_w, cy + self.cell_h,
                        radius=8,
                        fill="#FCE4EC",
                        outline="#E91E63",
                        width=2.5
                    )
                    self.canvas.create_text(
                        cx + self.cell_w // 2, cy + self.cell_h // 2,
                        text=disp_text,
                        font=font_to_use,
                        fill="#E91E63"
                    )
                elif is_cursor_selected:
                    self.draw_round_rect(
                        cx, cy, cx + self.cell_w, cy + self.cell_h,
                        radius=8,
                        fill="#FFF3E0",
                        outline=col_accent,
                        width=2.5
                    )
                    self.canvas.create_text(
                        cx + self.cell_w // 2, cy + self.cell_h // 2,
                        text=disp_text,
                        font=font_to_use,
                        fill=col_accent
                    )
                else:
                    self.draw_round_rect(
                        cx, cy, cx + self.cell_w, cy + self.cell_h,
                        radius=8,
                        fill="#EEF2F6",
                        outline="#E2E8F0",
                        width=1
                    )
                    self.canvas.create_text(
                        cx + self.cell_w // 2, cy + self.cell_h // 2,
                        text=disp_text,
                        font=font_to_use,
                        fill=col_accent
                    )

        if self.mode == "edit_mode":
            bottom_hint = "Click 2 to Swap | Right-Click to Edit | '+ Add' Top"
        else:
            bottom_hint = "Enter / Space Confirm  |  Click to Send  |  10s Auto Close"

        self.canvas.create_text(
            w // 2, h - 14,
            text=bottom_hint,
            font=self.font_tip,
            fill="#94A3B8",
            anchor="center"
        )

    def render_custom_mode(self):
        w, h = self.win_w, self.win_h
        title_text = "Custom Superscript (xⁿ)" if self.script_target == "super" else "Custom Subscript (xₙ)"
        accent_color = "#E65100" if self.script_target == "super" else "#00897B"

        self.canvas.create_text(
            self.pad_x + 4, 22,
            text=title_text,
            font=self.font_title,
            fill=accent_color,
            anchor="w"
        )

        self.canvas.create_text(
            w // 2, 54,
            text="Type characters below (e.g. 2, 3, +, -, n):",
            font=self.font_tip,
            fill="#64748B",
            anchor="center"
        )

        entry_w = 170
        entry_h = 30
        self.custom_entry.place(x=(w - entry_w) // 2, y=72, width=entry_w, height=entry_h)
        focus_target_window(self.panel_hwnd)
        self.custom_entry.focus_set()

        raw_val = self.entry_var.get()
        converted = convert_to_superscript(raw_val) if self.script_target == "super" else convert_to_subscript(raw_val)
        preview_text = converted if converted else "(empty)"

        self.draw_round_rect(
            (w - 200) // 2, 118, (w + 200) // 2, 170,
            radius=9, fill="#EEF2F6", outline="#CBD5E1", width=1
        )
        self.canvas.create_text(
            w // 2, 132,
            text="Real-time Preview",
            font=self.font_tip,
            fill="#94A3B8",
            anchor="center"
        )
        self.canvas.create_text(
            w // 2, 154,
            text=preview_text,
            font=("Segoe UI Symbol", 16, "bold"),
            fill=accent_color,
            anchor="center"
        )

        self.canvas.create_text(
            w // 2, h - 14,
            text="Enter Send  |  Esc Cancel",
            font=self.font_tip,
            fill="#94A3B8",
            anchor="center"
        )

    def on_custom_input_change(self, *args):
        self.reset_timer()
        if self.mode == "custom_script":
            self.render()

    def enter_custom_mode(self, target_type: str):
        self.mode = "custom_script"
        self.set_hook_enabled(False)
        self.script_target = target_type
        self.entry_var.set("")
        self.render()

    def exit_custom_mode(self):
        self.mode = "grid"
        self.set_hook_enabled(True)
        self.reset_timer()
        self.render()

    def toggle_edit_mode(self):
        if self.mode == "edit_mode":
            self.mode = "grid"
            self.set_hook_enabled(True)
            self.swap_source = None
            self.close_slot_edit()
            self.reset_timer()
        else:
            self.mode = "edit_mode"
            self.set_hook_enabled(False)
            self.swap_source = None
            if self.auto_close_id:
                try:
                    self.root.after_cancel(self.auto_close_id)
                except Exception:
                    pass
        self.render()

    def open_slot_edit(self, r, c):
        self.editing_slot = (r, c)
        item = self.pages_config[0][r][c]

        self.edit_disp_entry.delete(0, tk.END)
        self.edit_disp_entry.insert(0, item.get("disp", ""))

        self.edit_out_entry.delete(0, tk.END)
        self.edit_out_entry.insert(0, item.get("out", item.get("disp", "")))

        self.edit_offset_entry.delete(0, tk.END)
        self.edit_offset_entry.insert(0, str(item.get("offset", 0)))

        frame_w = 210
        frame_h = 138
        self.edit_frame.place(x=(self.win_w - frame_w) // 2, y=(self.win_h - frame_h) // 2, width=frame_w, height=frame_h)
        focus_target_window(self.panel_hwnd)
        self.edit_disp_entry.focus_set()

    def close_slot_edit(self):
        self.edit_frame.place_forget()
        self.editing_slot = None

    def save_slot_edit(self):
        if not self.editing_slot:
            return
        r, c = self.editing_slot
        disp = self.edit_disp_entry.get().strip()
        out = self.edit_out_entry.get().strip()
        try:
            offset = int(self.edit_offset_entry.get().strip())
        except Exception:
            offset = 0

        if disp:
            self.pages_config[0][r][c] = {
                "disp": disp,
                "out": out if out else disp,
                "offset": offset
            }
            save_pages_config(self.pages_config)

        self.close_slot_edit()
        self.render()

    def commit_selection(self):
        if self.mode == "closing" or self._destroyed:
            return

        saved_hwnd = self.target_hwnd

        if self.mode == "custom_script":
            self.mode = "closing"
            self.set_hook_enabled(False)
            raw_val = self.entry_var.get()
            converted = convert_to_superscript(raw_val) if self.script_target == "super" else convert_to_subscript(raw_val)
            self.root.withdraw()
            self.root.update()
            if converted:
                send_text_and_offset(converted, saved_hwnd, 0)
            self.safe_destroy()
            return

        item = self.pages_config[0][self.selected_row][self.selected_col]
        if "act" in item:
            if item["act"] == "custom_super":
                self.enter_custom_mode("super")
                return
            elif item["act"] == "custom_sub":
                self.enter_custom_mode("sub")
                return

        self.mode = "closing"
        self.set_hook_enabled(False)
        out_text = item["out"]
        offset = item.get("offset", 0)

        self.root.withdraw()
        self.root.update()
        send_text_and_offset(out_text, saved_hwnd, offset)
        self.safe_destroy()

    def on_key_press(self, event):
        self.reset_timer()
        k = event.keysym

        if self.mode == "custom_script":
            if k == "Escape":
                self.exit_custom_mode()
                return
            elif k in ("Return", "KP_Enter"):
                self.commit_selection()
                return
            return

        if self.mode == "edit_mode":
            if k == "Escape":
                if self.edit_frame.winfo_ismapped():
                    self.close_slot_edit()
                else:
                    self.toggle_edit_mode()
                return

        if k == "Escape":
            self.safe_destroy()
            return
        elif k in ("Return", "KP_Enter", "space"):
            self.commit_selection()
            return
        elif k == "Up":
            self.move_selection(-1, 0)
        elif k == "Down":
            self.move_selection(1, 0)
        elif k == "Left":
            self.move_selection(0, -1)
        elif k == "Right":
            self.move_selection(0, 1)

    def on_mouse_move(self, event):
        self.reset_timer()
        if self.mode not in ("grid", "edit_mode"):
            return
        mx, my = event.x, event.y
        for r in range(self.grid_rows):
            for c in range(self.grid_cols):
                cx = self.pad_x + c * (self.cell_w + self.spacing)
                cy = self.pad_top + r * (self.cell_h + self.spacing)
                if cx <= mx <= cx + self.cell_w and cy <= my <= cy + self.cell_h:
                    if self.selected_row != r or self.selected_col != c:
                        self.selected_row = r
                        self.selected_col = c
                        self.render()
                    return

    def on_mouse_click(self, event):
        mx, my = event.x, event.y

        if 12 <= mx <= 62 and 13 <= my <= 31:
            self.toggle_edit_mode()
            return

        if self.mode == "edit_mode" and 68 <= mx <= 114 and 13 <= my <= 31:
            self.open_slot_edit(self.selected_row, self.selected_col)
            return

        for r in range(self.grid_rows):
            for c in range(self.grid_cols):
                cx = self.pad_x + c * (self.cell_w + self.spacing)
                cy = self.pad_top + r * (self.cell_h + self.spacing)
                if cx <= mx <= cx + self.cell_w and cy <= my <= cy + self.cell_h:
                    self.selected_row = r
                    self.selected_col = c

                    if self.mode == "edit_mode":
                        if self.swap_source is None:
                            self.swap_source = (r, c)
                        elif self.swap_source == (r, c):
                            self.swap_source = None
                        else:
                            sr, sc = self.swap_source
                            self.pages_config[0][sr][sc], self.pages_config[0][r][c] = (
                                self.pages_config[0][r][c],
                                self.pages_config[0][sr][sc]
                            )
                            save_pages_config(self.pages_config)
                            self.swap_source = None
                        self.render()
                        return

                    elif self.mode == "grid":
                        self.commit_selection()
                        return

    def on_mouse_right_click(self, event):
        if self.mode != "edit_mode":
            return
        mx, my = event.x, event.y
        for r in range(self.grid_rows):
            for c in range(self.grid_cols):
                cx = self.pad_x + c * (self.cell_w + self.spacing)
                cy = self.pad_top + r * (self.cell_h + self.spacing)
                if cx <= mx <= cx + self.cell_w and cy <= my <= cy + self.cell_h:
                    self.open_slot_edit(r, c)
                    return

    def run(self):
        self.root.mainloop()

# ==============================================================================
# 6. 启动入口
# ==============================================================================
if __name__ == "__main__":
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--page", type=int, default=0)
    parser.add_argument("--target-hwnd", type=int, default=0)
    parser.add_argument("--caret-x", type=int, default=None)
    parser.add_argument("--caret-y", type=int, default=None)
    args, _ = parser.parse_known_args()

    acquire_single_instance_and_close_previous()
    app = SymbolPaletteApp(
        target_hwnd=args.target_hwnd,
        caret_x=args.caret_x,
        caret_y=args.caret_y
    )
    app.run()
````

---

### 129. `Z-Modules\symbol-input\symbols_config.json`

* **文件名**：`symbols_config.json`
* **相对路径**：`Z-Modules\symbol-input\symbols_config.json`
* **绝对路径**：`C:\Users\raymond\Desktop\Hotkey-R\Z-Modules\symbol-input\symbols_config.json`
* **文件类型**：JSON 配置文件 (`.json`)
* **代码行数**：146 行

````json
[
  [
    [
      {
        "disp": "，cn",
        "out": "，",
        "offset": 0
      },
      {
        "disp": "。cn",
        "out": "。",
        "offset": 0
      },
      {
        "disp": "、cn",
        "out": "、",
        "offset": 0
      },
      {
        "disp": "《》",
        "out": "《》",
        "offset": 1
      },
      {
        "disp": "—",
        "out": "—"
      },
      {
        "disp": "•",
        "out": "•"
      },
      {
        "disp": "≥",
        "out": "≥"
      },
      {
        "disp": "≤",
        "out": "≤"
      }
    ],
    [
      {
        "disp": "⇒",
        "out": "⇒"
      },
      {
        "disp": "⇐",
        "out": "⇐"
      },
      {
        "disp": "↔",
        "out": "↔"
      },
      {
        "disp": "←",
        "out": "←"
      },
      {
        "disp": "↑",
        "out": "↑"
      },
      {
        "disp": "↓",
        "out": "↓"
      },
      {
        "disp": "→",
        "out": "→"
      },
      {
        "disp": "℃",
        "out": "℃"
      }
    ],
    [
      {
        "disp": "xⁿ",
        "act": "custom_super"
      },
      {
        "disp": "xₙ",
        "act": "custom_sub"
      },
      {
        "disp": "ⁿ",
        "out": "ⁿ"
      },
      {
        "disp": "²",
        "out": "²"
      },
      {
        "disp": "³",
        "out": "³"
      },
      {
        "disp": "§",
        "out": "§"
      },
      {
        "disp": "✓",
        "out": "✓"
      },
      {
        "disp": "✗",
        "out": "✗"
      }
    ],
    [
      {
        "disp": "“ ”",
        "out": "“”",
        "offset": 1
      },
      {
        "disp": "‘ ’",
        "out": "‘’",
        "offset": 1
      },
      {
        "disp": "×",
        "out": "×"
      },
      {
        "disp": "±",
        "out": "±"
      },
      {
        "disp": "°",
        "out": "°"
      },
      {
        "disp": "√",
        "out": "√"
      },
      {
        "disp": "≈",
        "out": "≈"
      },
      {
        "disp": "≠",
        "out": "≠"
      }
    ]
  ]
]
````

---
