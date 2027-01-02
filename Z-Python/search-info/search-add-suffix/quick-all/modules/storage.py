# -*- coding: utf-8 -*-
"""
配置持久化、旧版 config.json 迁移、常用组合存档纯逻辑与 AHK 文件导出。
"""

from __future__ import annotations

import copy
import json
import os
import time
import uuid
from pathlib import Path
from typing import Any

from .constants import (
    DEFAULT_ALWAYS_ON_TOP,
    DEFAULT_ENGINES,
    DEFAULT_PANEL_HEIGHT,
    DEFAULT_PANEL_WIDTH,
    DEFAULT_PRESETS,
    DEFAULT_PROFILES,
    ICON_SEARCH_DIRS,
    MIN_PANEL_HEIGHT,
    MIN_PANEL_WIDTH,
    PATH_ACTIVE_PROMPT,
    PATH_CONFIG_JSON,
    PATH_TASKS_TXT,
    PATH_TRIGGER_FLAG,
    clamp_dimension,
    clamp_transparency,
)


def find_icon_path(icon_name: str) -> str:
    """在约定的多个资源目录中查找图标文件，找不到则返回空字符串。"""
    if not icon_name:
        return ""
    raw = str(icon_name).strip()
    if not raw:
        return ""

    direct = Path(raw)
    if direct.is_absolute() and direct.exists() and direct.is_file():
        return str(direct)

    for directory in ICON_SEARCH_DIRS:
        candidate = directory / raw
        if candidate.exists() and candidate.is_file():
            return str(candidate)
    return ""


def atomic_write_text(path: Path, text: str, retries: int = 2) -> None:
    """通过临时文件 + os.replace 原子写入 UTF-8 文本，减少并发读取损坏风险。"""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = path.with_name(f"{path.name}.{os.getpid()}.tmp")
    last_err: Exception | None = None

    for attempt in range(retries + 1):
        try:
            with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
                f.flush()
                os.fsync(f.fileno())
            os.replace(tmp_path, path)
            return
        except OSError as exc:
            last_err = exc
            if attempt < retries:
                time.sleep(0.03)
        finally:
            if tmp_path.exists():
                try:
                    tmp_path.unlink()
                except OSError:
                    pass

    if last_err is not None:
        raise last_err


def build_unique_engine_id(existing_engines: list[dict], prefix: str = "custom") -> str:
    """生成不与现有搜索引擎冲突的唯一 ID。"""
    used = {str(e.get("id", "")).strip() for e in existing_engines if e.get("id")}
    idx = len(existing_engines) + 1
    while f"{prefix}_{idx}" in used:
        idx += 1
    candidate = f"{prefix}_{idx}"
    if candidate not in used:
        return candidate
    return f"{prefix}_{uuid.uuid4().hex[:8]}"


def build_unique_profile_id(existing_profiles: list[dict], prefix: str = "profile") -> str:
    """生成不与现有组合存档冲突的唯一 ID。"""
    used = {str(p.get("id", "")).strip() for p in existing_profiles if p.get("id")}
    while True:
        candidate = f"{prefix}_{uuid.uuid4().hex[:8]}"
        if candidate not in used:
            return candidate


def ensure_engine_ids(raw_engines: Any) -> list[dict]:
    """规整搜索引擎条目并保证每条拥有唯一 id 与完整字段。"""
    if not isinstance(raw_engines, list) or not raw_engines:
        return copy.deepcopy(DEFAULT_ENGINES)

    normalized: list[dict] = []
    used_ids: set[str] = set()

    for idx, item in enumerate(raw_engines):
        if not isinstance(item, dict):
            continue
        raw_id = str(item.get("id", "")).strip()
        is_gemini = bool(item.get("is_gemini", False)) or raw_id.lower() == "gemini"
        if not raw_id:
            raw_id = "gemini" if is_gemini else f"engine_{idx + 1}"
        eng_id = raw_id
        suffix = 2
        while eng_id in used_ids:
            eng_id = f"{raw_id}_{suffix}"
            suffix += 1
        used_ids.add(eng_id)

        normalized.append(
            {
                "id": eng_id,
                "name": str(item.get("name", "未命名")).strip() or "未命名",
                "url": str(item.get("url", "")).strip(),
                "app": bool(item.get("app", True)),
                "enabled": bool(item.get("enabled", True)),
                "icon": str(item.get("icon", "search.png")).strip() or "search.png",
                "is_gemini": is_gemini,
            }
        )

    return normalized if normalized else copy.deepcopy(DEFAULT_ENGINES)


def normalize_presets(raw_presets: Any) -> list[dict]:
    """规整前后缀模版列表，保证至少存在 1 条有效模版。"""
    if not isinstance(raw_presets, list) or not raw_presets:
        return copy.deepcopy(DEFAULT_PRESETS)

    result: list[dict] = []
    for item in raw_presets:
        if not isinstance(item, dict):
            continue
        mode = str(item.get("mode", "suffix")).strip().lower()
        if mode not in ("prefix", "suffix"):
            mode = "suffix"
        result.append(
            {
                "name": str(item.get("name", "未命名模版")),
                "mode": mode,
                "content": str(item.get("content", "")),
            }
        )
    return result if result else copy.deepcopy(DEFAULT_PRESETS)


def get_enabled_engine_ids(engines: list[dict]) -> list[str]:
    """按当前顺序返回所有已勾选引擎的 ID 列表。"""
    return [str(eng["id"]) for eng in engines if eng.get("enabled", True) and eng.get("id")]


def _filter_unique_valid_ids(raw_ids: Any, valid_ids: set[str]) -> list[str]:
    if not isinstance(raw_ids, list):
        return []
    seen: set[str] = set()
    cleaned: list[str] = []
    for eid in raw_ids:
        sid = str(eid).strip()
        if sid and sid in valid_ids and sid not in seen:
            seen.add(sid)
            cleaned.append(sid)
    return cleaned


def normalize_profiles(
    raw_profiles: Any,
    engines: list[dict],
    raw_active_profile_id: str = "",
    is_legacy_migration: bool = False,
) -> tuple[list[dict], str]:
    """
    规整常用组合存档。
    - 若旧版 config.json 不含 profiles，则保留当前勾选并匹配或新建“当前默认组合”。
    """
    valid_ids = {str(e["id"]) for e in engines if e.get("id")}
    current_enabled = get_enabled_engine_ids(engines)
    current_set = set(current_enabled)

    profiles: list[dict] = []
    used_ids: set[str] = set()

    if isinstance(raw_profiles, list) and len(raw_profiles) > 0:
        for item in raw_profiles:
            if not isinstance(item, dict):
                continue
            pid = str(item.get("id", "")).strip()
            if not pid or pid in used_ids:
                pid = build_unique_profile_id(profiles)
            used_ids.add(pid)
            name = str(item.get("name", "未命名组合")).strip() or "未命名组合"
            desc = str(item.get("desc", "")).strip()
            enabled_ids = _filter_unique_valid_ids(item.get("enabled_ids", []), valid_ids)
            profiles.append(
                {
                    "id": pid,
                    "name": name,
                    "enabled_ids": enabled_ids,
                    "desc": desc,
                }
            )
    else:
        for tpl in DEFAULT_PROFILES:
            enabled_ids = _filter_unique_valid_ids(tpl["enabled_ids"], valid_ids)
            if not enabled_ids and tpl["id"] != "profile_all":
                continue
            profiles.append(
                {
                    "id": tpl["id"],
                    "name": tpl["name"],
                    "enabled_ids": enabled_ids,
                    "desc": tpl["desc"],
                }
            )

        if is_legacy_migration:
            matched_id = ""
            for p in profiles:
                if set(p["enabled_ids"]) == current_set:
                    matched_id = p["id"]
                    break
            if matched_id:
                return profiles, matched_id
            migrated = {
                "id": "profile_migrated",
                "name": "当前默认组合",
                "enabled_ids": current_enabled,
                "desc": "从旧版配置自动迁移的勾选组合",
            }
            profiles.insert(0, migrated)
            return profiles, migrated["id"]

    if not profiles:
        fallback = {
            "id": "profile_default",
            "name": "默认组合",
            "enabled_ids": current_enabled,
            "desc": "自动生成的默认组合",
        }
        return [fallback], fallback["id"]

    active_id = str(raw_active_profile_id or "").strip()
    if any(p["id"] == active_id for p in profiles):
        return profiles, active_id

    for p in profiles:
        if set(p["enabled_ids"]) == current_set:
            return profiles, p["id"]
    return profiles, profiles[0]["id"]


def normalize_ui_config(raw_ui: Any) -> dict:
    """规整 UI 状态配置（透明度、置顶、窗口尺寸）。"""
    src = raw_ui if isinstance(raw_ui, dict) else {}
    return {
        "transparency": clamp_transparency(src.get("transparency")),
        "always_on_top": bool(src.get("always_on_top", DEFAULT_ALWAYS_ON_TOP)),
        "width": clamp_dimension(src.get("width"), MIN_PANEL_WIDTH, 3200, DEFAULT_PANEL_WIDTH),
        "height": clamp_dimension(src.get("height"), MIN_PANEL_HEIGHT, 2000, DEFAULT_PANEL_HEIGHT),
    }


def get_active_profile(profiles: list[dict], active_profile_id: str) -> dict | None:
    """根据 ID 查找当前激活的组合存档。"""
    for profile in profiles:
        if profile.get("id") == active_profile_id:
            return profile
    return None


def is_profile_dirty(engines: list[dict], profile: dict | None) -> bool:
    """判断当前搜索勾选状态是否与指定组合存档存在未保存差异。"""
    if not profile:
        return False
    valid_ids = {str(e["id"]) for e in engines if e.get("id")}
    current_set = set(get_enabled_engine_ids(engines))
    saved_set = {str(eid) for eid in profile.get("enabled_ids", []) if str(eid) in valid_ids}
    return current_set != saved_set


def apply_profile_to_engines(engines: list[dict], profile: dict) -> list[str]:
    """将组合存档的勾选集合应用到引擎列表，返回实际被启用的 ID。"""
    target_ids = {str(eid) for eid in profile.get("enabled_ids", [])}
    enabled_now: list[str] = []
    for eng in engines:
        eid = str(eng.get("id", ""))
        is_on = eid in target_ids
        eng["enabled"] = is_on
        if is_on:
            enabled_now.append(eid)
    return enabled_now


def save_engines_to_profile(profile: dict, engines: list[dict]) -> None:
    """将当前引擎勾选状态覆盖保存到指定组合存档。"""
    profile["enabled_ids"] = get_enabled_engine_ids(engines)


def create_profile(
    existing_profiles: list[dict],
    name: str,
    engines: list[dict],
    desc: str = "",
) -> dict:
    """基于当前引擎勾选状态新建一条组合存档对象。"""
    return {
        "id": build_unique_profile_id(existing_profiles),
        "name": name.strip() or f"组合存档 {len(existing_profiles) + 1}",
        "enabled_ids": get_enabled_engine_ids(engines),
        "desc": desc.strip(),
    }


def prune_engine_id_from_profiles(profiles: list[dict], engine_id: str) -> None:
    """删除搜索引擎时，同步清理所有组合存档中对该 ID 的引用。"""
    target = str(engine_id).strip()
    if not target:
        return
    for profile in profiles:
        ids = profile.get("enabled_ids", [])
        if isinstance(ids, list):
            profile["enabled_ids"] = [str(x) for x in ids if str(x) != target]


def compute_combo_stats(engines: list[dict], enabled_ids: list[str] | None = None) -> dict:
    """统计指定组合（或当前勾选状态）的 PWA / 网页 / AI 数量。"""
    if enabled_ids is None:
        target = set(get_enabled_engine_ids(engines))
    else:
        target = {str(x) for x in enabled_ids}

    pwa_count = 0
    web_count = 0
    ai_count = 0
    enabled_count = 0

    for eng in engines:
        if str(eng.get("id", "")) not in target:
            continue
        enabled_count += 1
        if eng.get("is_gemini", False):
            ai_count += 1
        elif eng.get("app", True):
            pwa_count += 1
        else:
            web_count += 1

    return {
        "total": len(engines),
        "enabled": enabled_count,
        "pwa_count": pwa_count,
        "web_count": web_count,
        "ai_count": ai_count,
    }


class ConfigStore:
    """集中管理 config.json、quick_all_tasks.txt、active_prompt.txt 与触发标记。"""

    def __init__(
        self,
        config_path: Path = PATH_CONFIG_JSON,
        tasks_path: Path = PATH_TASKS_TXT,
        active_prompt_path: Path = PATH_ACTIVE_PROMPT,
        trigger_flag_path: Path = PATH_TRIGGER_FLAG,
    ) -> None:
        self.config_path = Path(config_path)
        self.tasks_path = Path(tasks_path)
        self.active_prompt_path = Path(active_prompt_path)
        self.trigger_flag_path = Path(trigger_flag_path)

    def load(self) -> dict:
        """读取并规整配置；文件不存在或损坏时安全回退到默认结构。"""
        raw: dict = {}
        exists = self.config_path.exists()
        if exists:
            try:
                loaded = json.loads(self.config_path.read_text(encoding="utf-8"))
                if isinstance(loaded, dict):
                    raw = loaded
            except Exception as exc:
                print(f"Load config failed, fallback to defaults: {exc}")

        engines = ensure_engine_ids(raw.get("engines"))
        presets = normalize_presets(raw.get("presets"))

        try:
            active_index = int(raw.get("active_index", 0))
        except Exception:
            active_index = 0
        if active_index < 0 or active_index >= len(presets):
            active_index = 0

        is_legacy = exists and ("profiles" not in raw)
        profiles, active_profile_id = normalize_profiles(
            raw.get("profiles"),
            engines,
            raw_active_profile_id=str(raw.get("active_profile_id", "")),
            is_legacy_migration=is_legacy,
        )
        ui_cfg = normalize_ui_config(raw.get("ui"))

        return {
            "engines": engines,
            "profiles": profiles,
            "active_profile_id": active_profile_id,
            "presets": presets,
            "active_index": active_index,
            "ui": ui_cfg,
        }

    def export_tasks_txt(self, engines: list[dict]) -> int:
        """导出 AHK 专用精简清单 quick_all_tasks.txt，格式与原脚本完全一致。"""
        lines: list[str] = []
        for eng in engines:
            if eng.get("enabled", True):
                if eng.get("is_gemini", False):
                    mode_flag = "gemini"
                elif eng.get("app", True):
                    mode_flag = "app"
                else:
                    mode_flag = "web"
                lines.append(f"{mode_flag}|{eng.get('url', '')}")
        atomic_write_text(self.tasks_path, "\n".join(lines))
        return len(lines)

    def save(self, state: dict, sync_tasks: bool = True) -> tuple[bool, str]:
        """双保险写入：原子保存 config.json 并按需同步导出 quick_all_tasks.txt。"""
        payload = {
            "engines": state.get("engines", []),
            "active_index": int(state.get("active_index", 0)),
            "presets": state.get("presets", []),
            "active_profile_id": str(state.get("active_profile_id", "")),
            "profiles": state.get("profiles", []),
            "ui": normalize_ui_config(state.get("ui")),
        }
        try:
            text = json.dumps(payload, ensure_ascii=False, indent=2)
            atomic_write_text(self.config_path, text)
            if sync_tasks:
                self.export_tasks_txt(payload["engines"])
            return True, ""
        except Exception as exc:
            err = f"Save error: {exc}"
            print(err)
            return False, str(exc)

    def activate_prompt(self, preset: dict) -> tuple[bool, str]:
        """写入 active_prompt.txt 并置位 trigger_prompt.flag，供 AHK 即时触发。"""
        mode = str(preset.get("mode", "suffix")).strip().lower()
        content = str(preset.get("content", "")).strip()

        if mode == "prefix":
            final_tpl = f"{content} {{text}}" if content else "{text}"
        else:
            final_tpl = f"{{text}} {content}" if content else "{text}"

        try:
            atomic_write_text(self.active_prompt_path, final_tpl.strip())
            atomic_write_text(self.trigger_flag_path, "1")
            return True, ""
        except Exception as exc:
            return False, str(exc)