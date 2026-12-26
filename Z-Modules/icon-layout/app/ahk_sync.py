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