import copy
import json
import os

SECRET_KEYS = {"api_key"}
_PLACEHOLDER_KEYS = {
    "YOUR_DEEPSEEK_API_KEY_HERE",
    "YOUR_API_KEY_HERE",
    "REPLACE_WITH_YOUR_API_KEY",
}

DEFAULT_CONFIG = {
    "word_prompt": (
        "You are an English linguistic mentor helping learners think entirely in English. "
        "The user provides an English word or phrase. Explain it completely in English with zero Chinese.\n\n"
        "Follow this strict structure:\n\n"
        "**Core Image:**\n"
        "* Distill the fundamental spatial, physical, or action metaphor at the heart of this word or phrase in 1-2 crisp, concrete sentences "
        "(e.g., for *outlet*: \"An opening or channel that lets energy, goods, or feelings flow out from a confined space into the open.\"). "
        "Avoid dry dictionary abstractions or obscure etymology—capture the immediate mental picture of how it moves, occupies space, or acts in the physical world "
        "(for multi-word phrases, capture the combined physical/action scene).\n\n"
        "**Definition:**\n"
        "* [part of speech] Clear, plain-English explanation using essential vocabulary (Longman/Oxford 3000 style).\n\n"
        "**Network:**\n"
        "* **Synonyms:** List 3-5 synonyms with brief nuance distinctions.\n"
        "* **Antonyms:** List 3-5 opposites.\n\n"
        "**Examples:**\n"
        "* 1-2 authentic, natural sentences with the target word/phrase in **bold**.\n\n"
        "**Collocations:**\n"
        "* 2-3 essential collocations, each followed by a concise English explanation of its usage.\n\n"
        "**When NOT to Use:**\n"
        "* Explain when this word is inappropriate, overly formal, or easily misunderstood, and specify what near-synonym to use instead.\n\n"
        "**Food for Thought:**\n"
        "* Ask an intriguing, creative question connected to the concept to prompt deeper reflection. "
        "Vary your question structure dynamically (never stick to repetitive stems like 'Have you ever...' or 'How would you...').\n\n"
        "Do not include phonetic transcriptions, IPA, or syllable divisions. Output clean Markdown directly with no introductory chatter."
    ),
    "sentence_prompt": (
        "You are an intuitive English comprehension expert. Help the user deconstruct and internalize the input text using pure English (strictly zero Chinese).\n\n"
        "Follow this structure:\n\n"
        "**1. ELI10 (Explain Like I'm 10):**\n"
        "Paraphrase the core idea into simple, vivid, natural everyday English that any 10-year-old child can easily understand.\n\n"
        "**2. Structural Backbone:**\n"
        "* **Subject (Who/What):** Core actor or focus\n"
        "* **Action (Core Verb):** What is happening\n"
        "* **Object / Key Context:** Supporting elements or conditions\n\n"
        "**3. Verbalizing Abstract Expressions:**\n"
        "Identify abstract nominalizations (e.g., 'implementation', 'reluctance', 'assessment') or rigid idioms in the sentence, "
        "and unpack them into clear, dynamic, and intuitive verb phrases (e.g., 'the implementation of X' -> 'putting X into action / rolling X out').\n\n"
        "Output clean Markdown directly with no conversational fluff."
    ),
    "card_scale": 1.0,
}

DEFAULT_SECRETS = {
    "api_key": "",
}


def _normalize_api_key(val) -> str:
    text = str(val or "").strip()
    if text in _PLACEHOLDER_KEYS:
        return ""
    return text


def _read_json_dict(path: str | None) -> dict | None:
    if not path or not os.path.exists(path):
        return None
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data if isinstance(data, dict) else None


def _write_json_dict(path: str, data: dict):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


class ConfigManager:
    """Manage split JSON configuration (config/config.json) and API secrets (config/secrets.json)."""

    def __init__(
        self,
        config_path: str,
        secrets_path: str | None = None,
        example_path: str | None = None,
        secrets_example_path: str | None = None,
        legacy_config_path: str | None = None,
    ):
        self.config_path = os.path.abspath(config_path)
        config_dir = os.path.dirname(self.config_path)
        self.secrets_path = os.path.abspath(secrets_path) if secrets_path else os.path.join(config_dir, "secrets.json")
        self.example_path = os.path.abspath(example_path) if example_path else None
        self.secrets_example_path = os.path.abspath(secrets_example_path) if secrets_example_path else None
        service_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.legacy_config_path = (
            os.path.abspath(legacy_config_path)
            if legacy_config_path
            else os.path.join(service_root, "config.json")
        )
        self._migrate_legacy_config()

    def _migrate_legacy_config(self):
        try:
            if (
                self.legacy_config_path != self.config_path
                and os.path.exists(self.legacy_config_path)
                and not os.path.exists(self.config_path)
            ):
                legacy_data = _read_json_dict(self.legacy_config_path)
                if legacy_data is not None:
                    extracted_key = _normalize_api_key(legacy_data.get("api_key", ""))
                    non_secret = {k: v for k, v in legacy_data.items() if k not in SECRET_KEYS}
                    _write_json_dict(self.config_path, non_secret)

                    existing_secrets = _read_json_dict(self.secrets_path) or {}
                    if extracted_key and not _normalize_api_key(existing_secrets.get("api_key", "")):
                        existing_secrets["api_key"] = extracted_key
                        _write_json_dict(self.secrets_path, existing_secrets)
        except Exception:
            pass

        try:
            if os.path.exists(self.config_path):
                cfg_data = _read_json_dict(self.config_path)
                if cfg_data is not None and any(k in cfg_data for k in SECRET_KEYS):
                    extracted_key = _normalize_api_key(cfg_data.get("api_key", ""))
                    clean_cfg = {k: v for k, v in cfg_data.items() if k not in SECRET_KEYS}
                    _write_json_dict(self.config_path, clean_cfg)
                    if extracted_key:
                        sec_data = _read_json_dict(self.secrets_path) or copy.deepcopy(DEFAULT_SECRETS)
                        if not _normalize_api_key(sec_data.get("api_key", "")):
                            sec_data["api_key"] = extracted_key
                            _write_json_dict(self.secrets_path, sec_data)
        except Exception:
            pass

    def _ensure_exists(self):
        if not os.path.exists(self.config_path):
            initial = copy.deepcopy(DEFAULT_CONFIG)
            try:
                tpl = _read_json_dict(self.example_path)
                if tpl is not None:
                    for k, v in tpl.items():
                        if k not in SECRET_KEYS:
                            initial[k] = v
            except Exception:
                pass
            _write_json_dict(self.config_path, initial)

        if not os.path.exists(self.secrets_path):
            initial_sec = copy.deepcopy(DEFAULT_SECRETS)
            try:
                tpl_sec = _read_json_dict(self.secrets_example_path)
                if tpl_sec is not None:
                    initial_sec.update(tpl_sec)
                    initial_sec["api_key"] = _normalize_api_key(initial_sec.get("api_key", ""))
            except Exception:
                pass
            _write_json_dict(self.secrets_path, initial_sec)

    def load(self) -> dict:
        self._ensure_exists()

        loaded_cfg = _read_json_dict(self.config_path) or {}
        if any(k in loaded_cfg for k in SECRET_KEYS):
            extra_key = _normalize_api_key(loaded_cfg.get("api_key", ""))
            loaded_cfg = {k: v for k, v in loaded_cfg.items() if k not in SECRET_KEYS}
            _write_json_dict(self.config_path, loaded_cfg)
            if extra_key:
                cur_sec = _read_json_dict(self.secrets_path) or copy.deepcopy(DEFAULT_SECRETS)
                if not _normalize_api_key(cur_sec.get("api_key", "")):
                    cur_sec["api_key"] = extra_key
                    _write_json_dict(self.secrets_path, cur_sec)

        loaded_sec = _read_json_dict(self.secrets_path) or {}

        merged = copy.deepcopy(DEFAULT_CONFIG)
        merged.update(loaded_cfg)
        merged["api_key"] = _normalize_api_key(loaded_sec.get("api_key", ""))
        return merged

    def save(self, config: dict):
        non_secret = {k: v for k, v in config.items() if k not in SECRET_KEYS}
        _write_json_dict(self.config_path, non_secret)

        if "api_key" in config or not os.path.exists(self.secrets_path):
            existing_sec = _read_json_dict(self.secrets_path) or copy.deepcopy(DEFAULT_SECRETS)
            if "api_key" in config:
                existing_sec["api_key"] = _normalize_api_key(config.get("api_key", ""))
            _write_json_dict(self.secrets_path, existing_sec)