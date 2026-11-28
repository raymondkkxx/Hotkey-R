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