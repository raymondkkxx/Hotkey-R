STRINGS = {
    "en": {
        "dep_error_title": "Python Dependency Error",
        "dep_error_msg": (
            "Failed to import openai:\n\n{err}\n\n"
            "Try running: python -m pip install --upgrade --force-reinstall pydantic pydantic-core openai"
        ),
        "tray_tooltip": "DeepSeek English-to-English Assistant (Port: {port})",
        "tray_menu_title": "English Assistant (Port: {port})",
        "tray_menu_reload": "🔄 Reload Config",
        "tray_menu_restart": "⚡ Restart Service",
        "tray_menu_settings": "⚙️ Settings",
        "tray_menu_exit": "❌ Exit",
        "tray_msg_reloaded_title": "Config Reloaded",
        "tray_msg_reloaded_desc": "Settings and prompts successfully refreshed.",
        "tray_msg_ext_reload_title": "🔄 External Trigger Received",
        "tray_msg_ext_reload_desc": "Configuration hot-reloaded successfully.",
        "tray_msg_restarting_title": "Restarting",
        "tray_msg_restarting_desc": "English Assistant service is restarting...",
        "tray_msg_ready_title": "Service Ready",
        "tray_msg_ready_desc": "English Assistant is updated and running.",
        "btn_kokoro": "Kokoro",
        "tip_kokoro": "Push text silently to Kokoro TTS (background playback without popup window)",
        "btn_context": "Context",
        "btn_waiting": "Waiting...",
        "btn_saved": "✔Saved",
        "tip_context": "Record context sentence: click to start selecting context sentence in your text, then trigger save",
        "tip_context_guide": "Highlight the context sentence in your document now, then trigger save.",
        "tip_word_book": "Open Vocabulary Notebook (words.txt)",
        "tip_sentence_book": "Open Sentence Notebook (sentences.txt)",
        "tip_orig_book": "Open Vocabulary in Context Notebook (vocabulary_in_context.txt)",
        "tip_zoom_out": "Shrink card (Ctrl + - or Ctrl + Wheel Down)",
        "tip_zoom_in": "Enlarge card (Ctrl + = or Ctrl + Wheel Up)",
        "tip_resize_grip": "Drag to resize card (aspect ratio locked)",
        "tip_pin": "Pin Window",
        "tip_copy": "Copy result",
        "tip_close": "Close (Esc or Double-Click Blank)",
        "meta_words": "Source · {count} words",
        "consulting_status": "Consulting DeepSeek...",
        "comm_failed_title": "Communication Failed",
        "settings_title": "English-to-English Assistant Settings",
        "settings_api_key": "DeepSeek API Key:",
        "settings_word_prompt": "Word / Phrase Prompt:",
        "settings_sentence_prompt": "Sentence Paraphrase Prompt:",
        "settings_save_btn": "Save Settings",
        "settings_saved_title": "Success",
        "settings_saved_msg": "Configuration saved successfully!",
        "err_no_api_key": "Please configure your DeepSeek API Key in Tray Settings.",
        "err_query": "Query Error: {err}",
    }
}


def tr(key: str, lang: str = "en", **kwargs) -> str:
    """Retrieve formatted UI text string."""
    catalog = STRINGS.get(lang, STRINGS["en"])
    template = catalog.get(key, STRINGS["en"].get(key, key))
    if kwargs:
        return template.format(**kwargs)
    return template