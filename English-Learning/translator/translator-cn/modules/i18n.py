# -*- coding: utf-8 -*-
"""
中英双语本地化词典与默认提示词模板
"""
from typing import Dict

DEFAULT_WORD_PROMPT_ZH = (
    "你是一个英语翻译专家。用户输入的是单词，请提供美式音标、各个词性及其对应的中文释义, 一句简洁实用的例句。\n\n"
    "【排版格式要求】\n"
    "1. 音标独占一行：**US:** /音标/\n"
    "2. 每一个词性必须独占一行，格式为：**词性.** 释义\n"
    "3. 其他形态独占一行。\n"
    "4. 各部分之间使用换行分隔，直接输出内容，不要任何寒暄或废话。\n"
    "5. 例句也单独占一行。"
)

DEFAULT_SENTENCE_PROMPT_ZH = (
    "你是一个精通中英双语的翻译家。请将以下文本翻译为中文，务必做到'信'和'达'。直接输出最终结果，无需任何解释或废话。"
)

DEFAULT_WORD_PROMPT_EN = (
    "You are an English lexicography and translation specialist. Given an English word or short phrase, "
    "provide its US IPA pronunciation, each part of speech with clear Chinese & English definitions, inflected forms, "
    "and one concise, practical example sentence.\n\n"
    "[Formatting Rules]\n"
    "1. Pronunciation on its own line: **US:** /IPA/\n"
    "2. Each part of speech on its own line: **pos.** definition\n"
    "3. Inflected forms on their own line.\n"
    "4. Separate sections with blank lines; output directly with zero filler.\n"
    "5. Place the example sentence on its own line."
)

DEFAULT_SENTENCE_PROMPT_EN = (
    "You are an expert bilingual translator. Translate the following text into natural, accurate Simplified Chinese "
    "(or natural English if the source is Chinese). Output only the final translation with zero explanations."
)

TRANSLATIONS: Dict[str, Dict[str, str]] = {
    "zh_CN": {
        "tray_tooltip": "AI 划词词典与翻译 (端口: {port})",
        "tray_header": "AI 划词翻译服务 (端口: {port})",
        "tray_reload": "🔄 重载配置 (Reload Config)",
        "tray_restart": "⚡ 重启服务 (Restart Service)",
        "tray_settings": "⚙️ 设置面板 (Settings)",
        "tray_switch_lang": "🌐 Switch to English",
        "tray_exit": "❌ 退出程序 (Exit)",
        "msg_reloaded_title": "配置已重载",
        "msg_reloaded_desc": "翻译配置文件与提示词已重新载入！",
        "msg_ext_reload_title": "🔄 收到外部触发指令",
        "msg_ext_reload_desc": "检测到重复启动操作，已为您直接触发配置热重载！",
        "msg_restarting_title": "正在重启",
        "msg_restarting_desc": "AI 划词翻译服务正在重新启动...",
        "msg_hot_reload_title": "热重载成功",
        "msg_hot_reload_desc": "服务已更新并重新就绪！",
        "msg_saved_title": "成功",
        "msg_saved_desc": "配置已保存并生效！",
        "calling_llm": "正在呼叫大模型翻译...",
        "err_missing_key": "请先在托盘设置中配置 API Key！",
        "err_translate": "翻译出错: {err}",
        "source_meta": "原文 · {count} words",
        "tip_kokoro": "直接调用 Kokoro TTS 后台朗读（不弹出面板）",
        "tip_original": "点击标记当前词条，随后选中语境原句并点击悬浮窗 original.png 图标归档",
        "tip_original_waiting": "请立即划选包含该词汇的完整原句并点击归档图标",
        "tip_word_book": "打开生词本 (words.txt)",
        "tip_sentence_book": "打开句子本 (sentences.txt)",
        "tip_original_book": "打开语境原句词汇本 (vocabulary_in_original_sentence.txt)",
        "tip_pin": "固定窗口 (防止失去焦点自动关闭)",
        "tip_copy": "复制翻译结果",
        "tip_close": "关闭 (Esc / 双击空白处关闭)",
        "kokoro_comm_fail_title": "通信失败",
        "kokoro_not_found": "未找到 Kokoro 播放器脚本:\n{path}",
        "kokoro_launch_fail": "启动播放器失败: {err}",
        "kokoro_timeout": "播放器已唤起，但建立连接超时。",
        "vocab_empty_sentence": "原句内容为空",
        "vocab_no_pending_word": "未关联到目标词汇，请先在翻译面板点击 Original",
        "vocab_write_fail": "写入文件失败: {err}",
        "settings_title": "AI 划词词典与翻译设置",
        "lbl_api_key": "API Key:",
        "lbl_base_url": "Base URL:",
        "lbl_model": "模型 (Model):",
        "lbl_lang": "界面语言:",
        "lbl_auto_kokoro": "自动朗读:",
        "chk_auto_kokoro": "划词弹窗时自动触发 Kokoro 后台朗读一次",
        "lbl_word_prompt": "单词 Prompt:",
        "lbl_sentence_prompt": "句子 Prompt:",
        "btn_reset_prompts": "恢复默认提示词",
        "btn_save_settings": "保存设置",
    },
    "en_US": {
        "tray_tooltip": "AI Dictionary & Translator (Port: {port})",
        "tray_header": "AI Translator Service (Port: {port})",
        "tray_reload": "🔄 Reload Config",
        "tray_restart": "⚡ Restart Service",
        "tray_settings": "⚙️ Settings",
        "tray_switch_lang": "🌐 切换为简体中文",
        "tray_exit": "❌ Exit",
        "msg_reloaded_title": "Config Reloaded",
        "msg_reloaded_desc": "Configuration and prompts have been reloaded!",
        "msg_ext_reload_title": "🔄 External Trigger Received",
        "msg_ext_reload_desc": "Existing instance detected; configuration reloaded automatically!",
        "msg_restarting_title": "Restarting",
        "msg_restarting_desc": "AI translation service is restarting...",
        "msg_hot_reload_title": "Hot Reload Complete",
        "msg_hot_reload_desc": "Service updated and ready!",
        "msg_saved_title": "Saved",
        "msg_saved_desc": "Settings saved and applied!",
        "calling_llm": "Translating...",
        "err_missing_key": "Please configure your API Key in Tray -> Settings first!",
        "err_translate": "Translation error: {err}",
        "source_meta": "Source · {count} words",
        "tip_kokoro": "Read aloud directly via Kokoro TTS in background (no popup window)",
        "tip_original": "Mark this word, then select its context sentence and click the floating Original icon",
        "tip_original_waiting": "Select the context sentence containing this word now.",
        "tip_word_book": "Open Word Book (words.txt)",
        "tip_sentence_book": "Open Sentence Book (sentences.txt)",
        "tip_original_book": "Open Context Sentence Book (vocabulary_in_original_sentence.txt)",
        "tip_pin": "Pin window (prevent auto-close on focus loss)",
        "tip_copy": "Copy translation result",
        "tip_close": "Close (Esc / Double-click blank area)",
        "kokoro_comm_fail_title": "Connection Failed",
        "kokoro_not_found": "Kokoro TTS player script not found:\n{path}",
        "kokoro_launch_fail": "Failed to launch Kokoro player: {err}",
        "kokoro_timeout": "Player launched, but HTTP connection timed out.",
        "vocab_empty_sentence": "Context sentence is empty",
        "vocab_no_pending_word": "No target word linked; click 'Original' on the popup first",
        "vocab_write_fail": "Failed to write file: {err}",
        "settings_title": "AI Dictionary & Translator Settings",
        "lbl_api_key": "API Key:",
        "lbl_base_url": "Base URL:",
        "lbl_model": "Model:",
        "lbl_lang": "UI Language:",
        "lbl_auto_kokoro": "Auto Kokoro:",
        "chk_auto_kokoro": "Automatically trigger Kokoro TTS once on selection popup",
        "lbl_word_prompt": "Word Prompt:",
        "lbl_sentence_prompt": "Sentence Prompt:",
        "btn_reset_prompts": "Reset Default Prompts",
        "btn_save_settings": "Save Settings",
    },
}


def normalize_lang(lang: str) -> str:
    if lang and str(lang).lower().startswith("en"):
        return "en_US"
    return "zh_CN"


def tr(key: str, lang: str = "zh_CN", **kwargs) -> str:
    norm = normalize_lang(lang)
    table = TRANSLATIONS.get(norm, TRANSLATIONS["zh_CN"])
    text = table.get(key, TRANSLATIONS["zh_CN"].get(key, key))
    if kwargs:
        try:
            return text.format(**kwargs)
        except Exception:
            return text
    return text