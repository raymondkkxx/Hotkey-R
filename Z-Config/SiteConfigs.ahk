#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Config\SiteConfigs.ahk
; 说明: 多网站提示词搜索调度字典及图标多级动态寻踪 (零硬编码版)
; ==============================================================================

global SITE_CONFIGS := Map(
    "gemini",         { dir: "Gemini",         bat: PATH_GeminiPromptBat,           py: PATH_GeminiEditor,        prompt: PATH_ActivePrompt,              name: "Gemini" },
    "douyin",         { dir: "douyin",         bat: PATH_DouYinPromptBat,           py: PATH_DouYinEditor,        prompt: PATH_DouYinActivePrompt,        name: "抖音",     url: "https://www.douyin.com/search/{q}",         app: true },
    "tiktok",         { dir: "tiktok",         bat: PATH_TikTokPromptBat,           py: PATH_TikTokEditor,        prompt: PATH_TikTokActivePrompt,        name: "TikTok",   url: "https://www.tiktok.com/search?q={q}",         app: true },
    "x",              { dir: "x",              bat: PATH_XPromptBat,                py: PATH_XEditor,             prompt: PATH_XActivePrompt,             name: "X",        url: "https://x.com/search?q={q}",                app: true },
    "reddit",         { dir: "reddit",         bat: PATH_RedditPromptBat,           py: PATH_RedditEditor,        prompt: PATH_RedditActivePrompt,        name: "Reddit",   url: "https://www.reddit.com/search/?q={q}",      app: true },
    "bilibili",       { dir: "bilibili",       bat: PATH_BilibiliPromptBat,         py: PATH_BilibiliEditor,      prompt: PATH_BilibiliActivePrompt,      name: "Bilibili", url: "https://search.bilibili.com/all?keyword={q}", app: true },
    "xiaohongshu",    { dir: "xiaohongshu",    bat: PATH_XiaohongshuPromptBat,      py: PATH_XiaohongshuEditor,   prompt: PATH_XiaohongshuActivePrompt,   name: "小红书",   url: "https://www.xiaohongshu.com/search_result?keyword={q}&source=web_search_result_notes", app: true },
    "youtube",        { dir: "youtube",        bat: PATH_YouTubePromptBat,          py: PATH_YouTubeEditor,       prompt: PATH_YouTubeActivePrompt,       name: "YouTube",  url: "https://www.youtube.com/results?search_query={q}", app: true },
    "github",         { dir: "github",         bat: PATH_GithubPromptBat,           py: PATH_GithubEditor,        prompt: PATH_GithubActivePrompt,        name: "GitHub",   url: "https://github.com/search?q={q}&type=repositories", app: true },
    "zhihu",          { dir: "zhihu",          bat: PATH_ZhihuPromptBat,            py: PATH_ZhihuEditor,         prompt: PATH_ZhihuActivePrompt,         name: "知乎",     url: "https://www.zhihu.com/search?type=content&q={q}", app: true },
    "google",         { dir: "google",         bat: PATH_GooglePromptBat,           py: PATH_GoogleEditor,        prompt: PATH_GoogleActivePrompt,        name: "Google",   url: "https://www.google.com/search?q={q}",       app: false },
    "google-scholar", { dir: "google-scholar", vbs: PATH_GoogleScholarPromptVbs,    bat: PATH_GoogleScholarPromptBat, py: PATH_GoogleScholarEditor, prompt: PATH_GoogleScholarActivePrompt, name: "Google Scholar", url: URL_GoogleScholarSearch, app: false },
    "edge",           { dir: "edge",           vbs: PATH_EdgePromptVbs,             bat: PATH_EdgePromptBat,      py: PATH_EdgeEditor,                prompt: PATH_EdgeActivePrompt,          name: "Edge",     url: "", app: false },
    "firefox",        { dir: "firefox",        vbs: PATH_FirefoxPromptVbs,          bat: PATH_FirefoxPromptBat,   py: PATH_FirefoxEditor,             prompt: PATH_FirefoxActivePrompt,       name: "Firefox",  url: "", app: false },
    "quick-all",      { dir: "quick-all",      vbs: PATH_QuickAllPromptVbs,         bat: PATH_QuickAllPromptBat,  py: PATH_QuickAllEditor,            prompt: PATH_QuickAllActivePrompt,      name: "聚合搜索", url: "", app: false },
    "shopping",       { dir: "shopping",       vbs: PATH_ShoppingPromptVbs,         bat: PATH_ShoppingPromptBat,  py: PATH_ShoppingEditor,            prompt: PATH_ShoppingActivePrompt,      name: "电商搜索", url: "", app: false },
    "zlibrary",       { dir: "zlibrary",       vbs: PATH_ZLibraryPromptVbs,         bat: PATH_ZLibraryPromptBat,  py: PATH_ZLibraryEditor,            prompt: PATH_ZLibraryActivePrompt,      name: "Z-Library", url: "https://1lib.sk/s/{q}", app: false },
    "anna",           { dir: "anna",           vbs: PATH_AnnaPromptVbs,             bat: PATH_AnnaPromptBat,      py: PATH_AnnaEditor,                prompt: PATH_AnnaActivePrompt,          name: "WeLib", url: "https://welib.gl/search?q={q}", app: false },
    "semiconductor",  { dir: "semiconductor",  vbs: "", bat: "", py: "", prompt: "", name: "硬件搜索", url: "", app: false },
    "math",           { dir: "math",           vbs: "", bat: "", py: "", prompt: "", name: "CalcPlot3D", url: "https://c3d.libretexts.org/CalcPlot3D/index.html", app: false },
    "pcb",            { dir: "pcb",            vbs: "", bat: "", py: "", prompt: "", name: "TI 参考设计", url: URL_TiRefDesignSearch, app: false },
    "kubo",           { dir: "kubo",           vbs: "", bat: "", py: "", prompt: "", name: "酷播", url: URL_KuboSearch, app: false },
    "az",             { dir: "az",             vbs: "", bat: "", py: "", prompt: "", name: "AZNude", url: URL_AzSearch, app: false }
)

; --- 通用图标多级动态寻踪器 (仅基于相对路径，不依赖任何用户名) ---
ResolveIconPath(fileName, extraPaths*) {
    global PATH_AppDir
    candidates := [
        PATH_AppDir "photo\" fileName,
        A_ScriptDir "\Z-Resources\photo\" fileName,
        A_ScriptDir "\photo\" fileName,
        A_ScriptDir "\" fileName
    ]
    for p in extraPaths {
        if (p != "")
            candidates.Push(p)
    }
    for p in candidates {
        if (p != "" && FileExist(p))
            return p
    }
    return PATH_AppDir "photo\" fileName
}

; --- 系统托盘自定义图标 ---
global ICON_Tray          := ResolveIconPath("raymond.png", PATH_AppDir "photo\tray.png")

; --- AI 生产力与悬浮控制锁图标 ---
global ICON_Prompt        := ResolveIconPath("gemini_prompt.png")
global ICON_Gemini        := ResolveIconPath("gemini.png")
global ICON_Claude        := ResolveIconPath("cladue.png", PATH_AppDir "photo\claude.png")
global ICON_Padlock       := ResolveIconPath("padlock.png")
global ICON_OpenAI        := ResolveIconPath("openai.png")
global ICON_PromptManager := ResolveIconPath("prompt.png", A_ScriptDir "\Z-Resources\prompts\prompt.png")
global ICON_SnipastePaste := ResolveIconPath("snipaste-paste.png")
global ICON_WindowsList   := ResolveIconPath("windows.png")

; --- 聚合搜索与垂直站点图标 ---
global ICON_QuickAll      := ResolveIconPath("quick-all.png")
global ICON_Shopping      := ResolveIconPath("shopping.png")
global ICON_ZLibrary      := ResolveIconPath("zlibrary.png")
global ICON_Anna          := ResolveIconPath("anna.png")
global ICON_Semiconductor := ResolveIconPath("semiconductor.png")
global ICON_Math          := ResolveIconPath("math.png")
global ICON_Pcb           := ResolveIconPath("pcb.png")
global ICON_Kubo          := ResolveIconPath("kubo.png")
global ICON_Az            := ResolveIconPath("az.png")
global ICON_PixPin        := ResolveIconPath("pixpin.png")
global ICON_Snipaste      := ResolveIconPath("snipaste.png")
global ICON_DouYin        := ResolveIconPath("douyin.png")
global ICON_TikTok        := ResolveIconPath("tiktok.png")
global ICON_Zhihu         := ResolveIconPath("zhihu.png")
global ICON_X             := ResolveIconPath("x.png")
global ICON_Reddit        := ResolveIconPath("reddit.png")
global ICON_Bilibili      := ResolveIconPath("bilibili.png")
global ICON_Xiaohongshu   := ResolveIconPath("xiaohongshu.png")
global ICON_Github        := ResolveIconPath("github.png")

global ICON_YouTube := ResolveIconPath("youtube.png")
if !FileExist(ICON_YouTube) {
    Loop Files, A_ScriptDir "\*youtube*.png", "R" {
        ICON_YouTube := A_LoopFileFullPath
        break
    }
}

; --- 搜索引擎与视觉识别图标 ---
global ICON_Google        := ResolveIconPath("google.png")
global ICON_GoogleScholar := ResolveIconPath("google-scholar.png", PATH_AppDir "photo\google_scholar.png")
global ICON_GoogleImage   := ResolveIconPath("google_image.png")
global ICON_GoogleLens    := ResolveIconPath("google-lens.png", PATH_AppDir "photo\google_lens.png")
global ICON_Edge          := ResolveIconPath("edge.png")
global ICON_Firefox       := ResolveIconPath("firefox.png")

; --- 翻译、词典与发音图标 ---
global ICON_Translate     := ResolveIconPath("translator.png")
global ICON_EnglishDict   := ResolveIconPath(
    "translator-English.png",
    A_ScriptDir "\English-Learning\translator\translator-en\photo\translator-English.png",
    A_ScriptDir "\English-Learning\translator\translator-en\translator-English.png"
)
global ICON_YouGlish      := ResolveIconPath("youglish_auto_load.png")
global ICON_Original      := ResolveIconPath("original.png")
global ICON_KokoroTTS     := ResolveIconPath("kokoro-tts-player.png", PATH_AppDir "photo\tts.png")
global ICON_ChatTTS       := ResolveIconPath("chat-tts-player.png", PATH_AppDir "photo\tts.png")

; --- 本地检索与效率工具图标 ---
global ICON_Everything    := ResolveIconPath("everything.png", PATH_AppDir "photo\search.png")
global ICON_Anytxt        := ResolveIconPath("anytxt.png", PATH_AppDir "photo\search.png")
global ICON_Ocr           := ResolveIconPath("ocr.png")
global ICON_Excerpt       := ResolveIconPath("excerpt.png")
global ICON_CopyQ         := ResolveIconPath("copyq.png")
global ICON_WeType        := ResolveIconPath("wetype.png")
global ICON_WeChat        := ResolveIconPath("wechat.png")
global ICON_VSCode        := ResolveIconPath("vscode.png")
global ICON_PowerShell    := ResolveIconPath("powershell.png")
global ICON_Pwa           := ResolveIconPath("pwa.png")
global ICON_BaiduNetdisk  := ResolveIconPath("baidunetdisk.png")
global ICON_Wps           := ResolveIconPath("wps.png")
global ICON_WpsTingji     := ResolveIconPath("wps-tingji.png")

; --- 编辑操作与窗口分屏控制图标 ---
global ICON_Find          := ResolveIconPath("find.png")
global ICON_Copy          := ResolveIconPath("copy.png")
global ICON_Paste         := ResolveIconPath("paste.png")
global ICON_Backspace     := ResolveIconPath("backspace.png")
global ICON_Undo          := ResolveIconPath("undo.png")
global ICON_Pause         := ResolveIconPath("ahk-pause.png")
global ICON_Maximize      := ResolveIconPath("maximize.png")
global ICON_Desktop       := ResolveIconPath("desktop.png")
global ICON_PinWindow     := ResolveIconPath("thunbtack.png")
global ICON_Tile1         := ResolveIconPath("1.png")
global ICON_Tile2         := ResolveIconPath("2.png")
global ICON_Tile3         := ResolveIconPath("3.png")
global ICON_Tile4         := ResolveIconPath("4.png")
global ICON_Tile5         := ResolveIconPath("5.png")
global ICON_Tile6         := ResolveIconPath("6.png")
global ICON_CloseSession  := ResolveIconPath("close-session.png")

; --- 新闻网站集合图标 ---
global ICON_NewsTech      := ResolveIconPath(
    "news-tech.png",
    A_ScriptDir "\Z-Modules\news\tech\news-tech.png",
    A_ScriptDir "\Z-Modules\news\news-tech.png"
)

; --- CodeContext 代码打包工具图标 ---
global ICON_CodePack      := ResolveIconPath("code-pack.png")

; --- 剪贴板图片无损粘贴为 PNG 图标 ---
global ICON_PasteImage    := ResolveIconPath(
    "paste-image.png",
    A_ScriptDir "\Z-Modules\paste-image\paste-image.png"
)