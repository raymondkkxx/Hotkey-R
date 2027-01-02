# -*- coding: utf-8 -*-
"""
Native Windows File Explorer Save As (IFileSaveDialog) and Folder Picker
(IFileOpenDialog + FOS_PICKFOLDERS) COM dialogs with SetFolder(), live
OnFolderChange sequential renumbering, and legacy fallbacks.
"""

from __future__ import annotations

import ctypes
from ctypes import wintypes
import os
from pathlib import Path
from typing import Callable

from .config import (
    CLSID_FILE_OPEN_DIALOG,
    CLSID_FILE_SAVE_DIALOG,
    CLSCTX_INPROC_SERVER,
    COINIT_APARTMENTTHREADED,
    COMDLG_FILTERSPEC,
    FOS_FORCEFILESYSTEM,
    FOS_NOCHANGEDIR,
    FOS_OVERWRITEPROMPT,
    FOS_PATHMUSTEXIST,
    FOS_PICKFOLDERS,
    GUID,
    IID_FILE_DIALOG_EVENTS,
    IID_FILE_OPEN_DIALOG,
    IID_FILE_SAVE_DIALOG,
    IID_IUNKNOWN,
    IID_SHELL_ITEM,
    OFN_EXPLORER,
    OFN_NOCHANGEDIR,
    OFN_OVERWRITEPROMPT,
    OFN_PATHMUSTEXIST,
    OPENFILENAMEW,
    SIGDN_FILESYSPATH,
    WS_EX_TOOLWINDOW,
    WS_EX_TOPMOST,
    WS_POPUP,
    comdlg32,
    get_monitor_work_area,
    get_real_desktop_path,
    ole32,
    shell32,
    user32,
)
from .naming import (
    ensure_png_extension,
    make_default_stem,
    sanitize_stem,
)

_S_OK = 0
_E_NOTIMPL = ctypes.c_long(0x80004001).value
_E_NOINTERFACE = ctypes.c_long(0x80004002).value
_E_POINTER = ctypes.c_long(0x80004003).value


def _guid_from_str(guid_str: str) -> GUID:
    g = GUID()
    hr = ole32.CLSIDFromString(guid_str, ctypes.byref(g))
    if hr != 0:
        raise OSError(f"CLSIDFromString failed for {guid_str}: 0x{hr & 0xFFFFFFFF:08X}")
    return g


def _guid_bytes(guid_str: str) -> bytes:
    g = _guid_from_str(guid_str)
    return ctypes.string_at(ctypes.byref(g), ctypes.sizeof(GUID))


def _com_call(obj_addr: int, vtbl_index: int, restype, argtypes, *args):
    ptr = ctypes.c_void_p(obj_addr)
    vtbl = ctypes.cast(ptr, ctypes.POINTER(ctypes.POINTER(ctypes.c_void_p))).contents
    fn_type = ctypes.WINFUNCTYPE(restype, ctypes.c_void_p, *argtypes)
    return fn_type(vtbl[vtbl_index])(ptr, *args)


def _com_release(obj_addr: int) -> None:
    if obj_addr:
        try:
            _com_call(obj_addr, 2, ctypes.c_ulong, [])
        except Exception:
            pass


def focus_owner_popup(owner_hwnd: int) -> bool:
    if not owner_hwnd:
        return False
    try:
        popup = user32.GetLastActivePopup(owner_hwnd)
        target = popup if popup else owner_hwnd
        return bool(user32.SetForegroundWindow(target))
    except Exception:
        return False


def _create_dialog_owner(anchor_x: int = 0, anchor_y: int = 0) -> int:
    """Create a hidden topmost owner centered on the target monitor."""
    _ax, _ay, (wL, wT, wR, wB) = get_monitor_work_area(anchor_x, anchor_y)
    cx = (wL + wR) // 2
    cy = (wT + wB) // 2
    owner_hwnd = user32.CreateWindowExW(
        WS_EX_TOPMOST | WS_EX_TOOLWINDOW,
        "STATIC", "", WS_POPUP,
        int(cx), int(cy), 0, 0,
        None, None, None, None,
    )
    if owner_hwnd:
        user32.SetForegroundWindow(owner_hwnd)
    return int(owner_hwnd or 0)


# ------------------------------------------------------------------------------
# COM IFileDialogEvents Sink (Auto-renumber on folder switch)
# ------------------------------------------------------------------------------
class _ComObject(ctypes.Structure):
    _fields_ = [("lpVtbl", ctypes.POINTER(ctypes.c_void_p))]


_FN_QI = ctypes.WINFUNCTYPE(ctypes.c_long, ctypes.c_void_p, ctypes.c_void_p, ctypes.POINTER(ctypes.c_void_p))
_FN_REF = ctypes.WINFUNCTYPE(ctypes.c_ulong, ctypes.c_void_p)
_FN_ON_FILE_OK = ctypes.WINFUNCTYPE(ctypes.c_long, ctypes.c_void_p, ctypes.c_void_p)
_FN_ON_FOLDER_CHANGING = ctypes.WINFUNCTYPE(ctypes.c_long, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p)
_FN_ON_FOLDER_CHANGE = ctypes.WINFUNCTYPE(ctypes.c_long, ctypes.c_void_p, ctypes.c_void_p)
_FN_ON_SEL_CHANGE = ctypes.WINFUNCTYPE(ctypes.c_long, ctypes.c_void_p, ctypes.c_void_p)
_FN_ON_SHARE_VIOLATION = ctypes.WINFUNCTYPE(ctypes.c_long, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p, ctypes.POINTER(ctypes.c_int))
_FN_ON_TYPE_CHANGE = ctypes.WINFUNCTYPE(ctypes.c_long, ctypes.c_void_p, ctypes.c_void_p)
_FN_ON_OVERWRITE = ctypes.WINFUNCTYPE(ctypes.c_long, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p, ctypes.POINTER(ctypes.c_int))


class _FolderChangeSink:
    """Updates the default filename only when the user navigates to a new folder and hasn't edited it."""

    def __init__(self, initial_filename: str, initial_dir: Path, name_factory: Callable[[Path], str]):
        self._ref = 1
        self._last_auto_filename = initial_filename
        self._last_folder = os.path.normcase(os.path.abspath(str(initial_dir)))
        self._name_factory = name_factory
        self._valid_iids = (_guid_bytes(IID_IUNKNOWN), _guid_bytes(IID_FILE_DIALOG_EVENTS))

        self._callbacks = [
            _FN_QI(self._query_interface),
            _FN_REF(self._add_ref),
            _FN_REF(self._release),
            _FN_ON_FILE_OK(lambda _this, _pfd: _S_OK),
            _FN_ON_FOLDER_CHANGING(lambda _this, _pfd, _psi: _S_OK),
            _FN_ON_FOLDER_CHANGE(self._on_folder_change),
            _FN_ON_SEL_CHANGE(lambda _this, _pfd: _S_OK),
            _FN_ON_SHARE_VIOLATION(lambda _this, _pfd, _psi, _resp: _E_NOTIMPL),
            _FN_ON_TYPE_CHANGE(lambda _this, _pfd: _S_OK),
            _FN_ON_OVERWRITE(lambda _this, _pfd, _psi, _resp: _E_NOTIMPL),
        ]
        self._vtbl = (ctypes.c_void_p * 10)(
            *[ctypes.cast(cb, ctypes.c_void_p).value for cb in self._callbacks]
        )
        self._obj = _ComObject(ctypes.cast(self._vtbl, ctypes.POINTER(ctypes.c_void_p)))

    def _query_interface(self, _this, riid, ppv) -> int:
        if not ppv:
            return _E_POINTER
        if not riid:
            ppv[0] = None
            return _E_POINTER
        if ctypes.string_at(riid, 16) in self._valid_iids:
            ppv[0] = ctypes.addressof(self._obj)
            self._ref += 1
            return _S_OK
        ppv[0] = None
        return _E_NOINTERFACE

    def _add_ref(self, _this) -> int:
        self._ref += 1
        return self._ref

    def _release(self, _this) -> int:
        if self._ref > 0:
            self._ref -= 1
        return self._ref

    def _on_folder_change(self, _this, pfd) -> int:
        if not pfd:
            return _S_OK
        try:
            p_folder = ctypes.c_void_p()
            if _com_call(pfd, 13, ctypes.c_long, [ctypes.POINTER(ctypes.c_void_p)], ctypes.byref(p_folder)) != 0 or not p_folder.value:
                return _S_OK

            folder_str = ""
            try:
                p_path = ctypes.c_void_p()
                if _com_call(
                    p_folder.value, 5, ctypes.c_long,
                    [wintypes.DWORD, ctypes.POINTER(ctypes.c_void_p)],
                    SIGDN_FILESYSPATH, ctypes.byref(p_path),
                ) == 0 and p_path.value:
                    try:
                        folder_str = ctypes.wstring_at(p_path.value).strip()
                    finally:
                        ole32.CoTaskMemFree(p_path.value)
            finally:
                _com_release(p_folder.value)

            if not folder_str:
                return _S_OK
            folder_path = Path(folder_str)
            if not folder_path.is_dir():
                return _S_OK

            norm_dir = os.path.normcase(os.path.abspath(folder_str))
            if norm_dir == self._last_folder:
                return _S_OK
            self._last_folder = norm_dir

            # Read current text inside File name box; skip overwrite if user typed a custom name
            cur_name = ""
            p_cur = ctypes.c_void_p()
            if _com_call(pfd, 16, ctypes.c_long, [ctypes.POINTER(ctypes.c_void_p)], ctypes.byref(p_cur)) == 0 and p_cur.value:
                try:
                    cur_name = ctypes.wstring_at(p_cur.value).strip()
                finally:
                    ole32.CoTaskMemFree(p_cur.value)

            cur_low = cur_name.lower()
            last_low = self._last_auto_filename.lower()
            last_stem_low = os.path.splitext(last_low)[0]
            if cur_low in ("", last_low, last_stem_low):
                new_stem = self._name_factory(folder_path)
                new_name = f"{new_stem}.png"
                if new_name.lower() != last_low:
                    if _com_call(pfd, 15, ctypes.c_long, [wintypes.LPCWSTR], new_name) == 0:
                        self._last_auto_filename = new_name
        except Exception:
            pass
        return _S_OK


# ------------------------------------------------------------------------------
# Native Save As & Folder Picker APIs
# ------------------------------------------------------------------------------
def _show_ifiledialog_save_png(
    initial_dir: Path,
    default_filename: str,
    title: str,
    anchor_x: int = 0,
    anchor_y: int = 0,
    on_owner_created=None,
    name_factory: Callable[[Path], str] | None = None,
) -> tuple[bool, Path | None]:
    hr_init = ole32.CoInitializeEx(None, COINIT_APARTMENTTHREADED)
    need_uninit = hr_init in (0, 1)
    p_dlg = ctypes.c_void_p()
    owner_hwnd = 0
    advised = False
    cookie = wintypes.DWORD(0)
    sink: _FolderChangeSink | None = None
    try:
        clsid = _guid_from_str(CLSID_FILE_SAVE_DIALOG)
        iid = _guid_from_str(IID_FILE_SAVE_DIALOG)
        hr = ole32.CoCreateInstance(
            ctypes.byref(clsid), None, CLSCTX_INPROC_SERVER, ctypes.byref(iid), ctypes.byref(p_dlg)
        )
        if hr != 0 or not p_dlg.value:
            return False, None

        dlg = p_dlg.value
        opts = wintypes.DWORD(0)
        if _com_call(dlg, 10, ctypes.c_long, [ctypes.POINTER(wintypes.DWORD)], ctypes.byref(opts)) == 0:
            new_opts = opts.value | FOS_OVERWRITEPROMPT | FOS_FORCEFILESYSTEM | FOS_PATHMUSTEXIST | FOS_NOCHANGEDIR
            _com_call(dlg, 9, ctypes.c_long, [wintypes.DWORD], new_opts)

        specs = (COMDLG_FILTERSPEC * 2)(
            COMDLG_FILTERSPEC("PNG 图片 (*.png)", "*.png"),
            COMDLG_FILTERSPEC("所有文件 (*.*)", "*.*"),
        )
        _com_call(dlg, 4, ctypes.c_long, [wintypes.UINT, ctypes.POINTER(COMDLG_FILTERSPEC)], 2, specs)
        _com_call(dlg, 5, ctypes.c_long, [wintypes.UINT], 1)
        _com_call(dlg, 22, ctypes.c_long, [wintypes.LPCWSTR], "png")
        _com_call(dlg, 17, ctypes.c_long, [wintypes.LPCWSTR], title)

        folder_to_open = initial_dir if initial_dir.is_dir() else get_real_desktop_path()
        clean_name = sanitize_stem(default_filename) or make_default_stem(folder_to_open)
        init_full_name = f"{clean_name}.png"
        _com_call(dlg, 15, ctypes.c_long, [wintypes.LPCWSTR], init_full_name)

        p_folder = ctypes.c_void_p()
        iid_item = _guid_from_str(IID_SHELL_ITEM)
        if shell32.SHCreateItemFromParsingName(
            str(folder_to_open), None, ctypes.byref(iid_item), ctypes.byref(p_folder)
        ) == 0 and p_folder.value:
            try:
                _com_call(dlg, 12, ctypes.c_long, [ctypes.c_void_p], p_folder)  # SetFolder
            finally:
                _com_release(p_folder.value)

        if name_factory is not None:
            try:
                sink = _FolderChangeSink(init_full_name, folder_to_open, name_factory)
                if _com_call(
                    dlg, 7, ctypes.c_long,
                    [ctypes.c_void_p, ctypes.POINTER(wintypes.DWORD)],
                    ctypes.byref(sink._obj), ctypes.byref(cookie),
                ) == 0:
                    advised = True
            except Exception:
                advised = False

        owner_hwnd = _create_dialog_owner(anchor_x, anchor_y)
        if on_owner_created is not None:
            on_owner_created(owner_hwnd)

        hr_show = _com_call(dlg, 3, ctypes.c_long, [wintypes.HWND], owner_hwnd)
        if hr_show != 0:
            return True, None

        p_res = ctypes.c_void_p()
        if _com_call(dlg, 20, ctypes.c_long, [ctypes.POINTER(ctypes.c_void_p)], ctypes.byref(p_res)) == 0 and p_res.value:
            try:
                p_name = ctypes.c_void_p()
                if _com_call(
                    p_res.value, 5, ctypes.c_long,
                    [wintypes.DWORD, ctypes.POINTER(ctypes.c_void_p)],
                    SIGDN_FILESYSPATH, ctypes.byref(p_name),
                ) == 0 and p_name.value:
                    try:
                        chosen = ctypes.wstring_at(p_name.value).strip()
                        if chosen:
                            return True, ensure_png_extension(Path(chosen))
                    finally:
                        ole32.CoTaskMemFree(p_name.value)
            finally:
                _com_release(p_res.value)

        return True, None
    except Exception:
        return False, None
    finally:
        if on_owner_created is not None:
            on_owner_created(0)
        if advised and p_dlg.value:
            try:
                _com_call(p_dlg.value, 8, ctypes.c_long, [wintypes.DWORD], cookie.value)
            except Exception:
                pass
        if owner_hwnd:
            user32.DestroyWindow(owner_hwnd)
        if p_dlg.value:
            _com_release(p_dlg.value)
        del sink
        if need_uninit:
            ole32.CoUninitialize()


def _show_legacy_save_png_dialog(
    initial_dir: Path,
    default_filename: str,
    title: str,
    anchor_x: int = 0,
    anchor_y: int = 0,
    on_owner_created=None,
) -> Path | None:
    folder_to_open = initial_dir if initial_dir.is_dir() else get_real_desktop_path()
    clean_name = sanitize_stem(default_filename) or make_default_stem(folder_to_open)
    init_file = f"{clean_name}.png"
    file_buf = ctypes.create_unicode_buffer(init_file, 32768)
    filter_buf = ctypes.create_unicode_buffer("PNG 图片 (*.png)\0*.png\0所有文件 (*.*)\0*.*\0\0")

    owner_hwnd = _create_dialog_owner(anchor_x, anchor_y)
    if on_owner_created is not None:
        on_owner_created(owner_hwnd)
    try:
        ofn = OPENFILENAMEW()
        ofn.lStructSize = ctypes.sizeof(OPENFILENAMEW)
        ofn.hwndOwner = owner_hwnd
        ofn.lpstrFilter = ctypes.cast(filter_buf, wintypes.LPWSTR)
        ofn.nFilterIndex = 1
        ofn.lpstrFile = ctypes.cast(file_buf, wintypes.LPWSTR)
        ofn.nMaxFile = len(file_buf)
        ofn.lpstrInitialDir = str(folder_to_open)
        ofn.lpstrTitle = title
        ofn.Flags = OFN_OVERWRITEPROMPT | OFN_NOCHANGEDIR | OFN_PATHMUSTEXIST | OFN_EXPLORER
        ofn.lpstrDefExt = "png"

        if not comdlg32.GetSaveFileNameW(ctypes.byref(ofn)):
            return None
        chosen = file_buf.value.strip()
        if not chosen:
            return None
        return ensure_png_extension(Path(chosen))
    finally:
        if on_owner_created is not None:
            on_owner_created(0)
        if owner_hwnd:
            user32.DestroyWindow(owner_hwnd)


def show_native_save_png_dialog(
    initial_dir: Path,
    default_filename: str,
    anchor_x: int = 0,
    anchor_y: int = 0,
    title: str = "保存无损 PNG 图片",
    on_owner_created=None,
    name_factory: Callable[[Path], str] | None = None,
) -> Path | None:
    """Open native Windows File Explorer Save As dialog, updating auto-name on folder change."""
    ok, chosen = _show_ifiledialog_save_png(
        initial_dir=initial_dir,
        default_filename=default_filename,
        title=title,
        anchor_x=anchor_x,
        anchor_y=anchor_y,
        on_owner_created=on_owner_created,
        name_factory=name_factory,
    )
    if ok:
        return chosen
    return _show_legacy_save_png_dialog(
        initial_dir=initial_dir,
        default_filename=default_filename,
        title=title,
        anchor_x=anchor_x,
        anchor_y=anchor_y,
        on_owner_created=on_owner_created,
    )


def _show_ifiledialog_pick_folder(
    initial_dir: Path,
    title: str,
    anchor_x: int = 0,
    anchor_y: int = 0,
    on_owner_created=None,
) -> tuple[bool, Path | None]:
    hr_init = ole32.CoInitializeEx(None, COINIT_APARTMENTTHREADED)
    need_uninit = hr_init in (0, 1)
    p_dlg = ctypes.c_void_p()
    owner_hwnd = 0
    try:
        clsid = _guid_from_str(CLSID_FILE_OPEN_DIALOG)
        iid = _guid_from_str(IID_FILE_OPEN_DIALOG)
        hr = ole32.CoCreateInstance(
            ctypes.byref(clsid), None, CLSCTX_INPROC_SERVER, ctypes.byref(iid), ctypes.byref(p_dlg)
        )
        if hr != 0 or not p_dlg.value:
            return False, None

        dlg = p_dlg.value
        opts = wintypes.DWORD(0)
        if _com_call(dlg, 10, ctypes.c_long, [ctypes.POINTER(wintypes.DWORD)], ctypes.byref(opts)) == 0:
            new_opts = opts.value | FOS_PICKFOLDERS | FOS_FORCEFILESYSTEM | FOS_PATHMUSTEXIST | FOS_NOCHANGEDIR
            _com_call(dlg, 9, ctypes.c_long, [wintypes.DWORD], new_opts)

        _com_call(dlg, 17, ctypes.c_long, [wintypes.LPCWSTR], title)

        folder_to_open = initial_dir if initial_dir.is_dir() else get_real_desktop_path()
        p_folder = ctypes.c_void_p()
        iid_item = _guid_from_str(IID_SHELL_ITEM)
        if shell32.SHCreateItemFromParsingName(
            str(folder_to_open), None, ctypes.byref(iid_item), ctypes.byref(p_folder)
        ) == 0 and p_folder.value:
            try:
                _com_call(dlg, 12, ctypes.c_long, [ctypes.c_void_p], p_folder)
            finally:
                _com_release(p_folder.value)

        owner_hwnd = _create_dialog_owner(anchor_x, anchor_y)
        if on_owner_created is not None:
            on_owner_created(owner_hwnd)

        hr_show = _com_call(dlg, 3, ctypes.c_long, [wintypes.HWND], owner_hwnd)
        if hr_show != 0:
            return True, None

        p_res = ctypes.c_void_p()
        if _com_call(dlg, 20, ctypes.c_long, [ctypes.POINTER(ctypes.c_void_p)], ctypes.byref(p_res)) == 0 and p_res.value:
            try:
                p_name = ctypes.c_void_p()
                if _com_call(
                    p_res.value, 5, ctypes.c_long,
                    [wintypes.DWORD, ctypes.POINTER(ctypes.c_void_p)],
                    SIGDN_FILESYSPATH, ctypes.byref(p_name),
                ) == 0 and p_name.value:
                    try:
                        chosen = ctypes.wstring_at(p_name.value).strip()
                        if chosen:
                            return True, Path(chosen)
                    finally:
                        ole32.CoTaskMemFree(p_name.value)
            finally:
                _com_release(p_res.value)

        return True, None
    except Exception:
        return False, None
    finally:
        if on_owner_created is not None:
            on_owner_created(0)
        if owner_hwnd:
            user32.DestroyWindow(owner_hwnd)
        if p_dlg.value:
            _com_release(p_dlg.value)
        if need_uninit:
            ole32.CoUninitialize()


def show_native_pick_folder_dialog(
    initial_dir: Path,
    title: str = "选择批量保存 PNG 的目标文件夹",
    anchor_x: int = 0,
    anchor_y: int = 0,
    on_owner_created=None,
) -> Path | None:
    """Open native Windows File Explorer folder picker, falling back to tkinter only if COM fails."""
    ok, chosen = _show_ifiledialog_pick_folder(
        initial_dir=initial_dir,
        title=title,
        anchor_x=anchor_x,
        anchor_y=anchor_y,
        on_owner_created=on_owner_created,
    )
    if ok:
        return chosen

    import tkinter as tk
    from tkinter import filedialog

    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)
    try:
        picked = filedialog.askdirectory(
            parent=root,
            title=title,
            initialdir=str(initial_dir) if initial_dir.is_dir() else str(get_real_desktop_path()),
            mustexist=True,
        )
        return Path(picked) if picked else None
    finally:
        try:
            root.destroy()
        except Exception:
            pass