#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Config\Settings.ahk
; 说明: 全局常数、悬浮图标消失时长、环形浮窗坐标偏移量、死区阈值、窗口关闭黑名单与全局运行时状态锁
; ==============================================================================

A_MaxHotkeysPerInterval := 99000

; --- 悬浮图标自动消失时间配置 (单位: 毫秒 ms，修改保存后自动热重载生效) ---
global CFG_RadialFullDisplayMs      := 5500     ; 完整面板展示时长 (ms)：主动呼出(F1/右键长按/托盘)、拖拽松手、点击空白处或复制/粘贴等保活图标重置周期 (原 4000ms + 1500ms)
global CFG_RadialBriefDisplayMs     := 4000     ; 局部/划词展示时长 (ms)：鼠标划词选中文本、剪贴板自动识别新图片/文件时的展示时长 (原 2500ms + 1500ms)
global CFG_RadialItemDisplayMs      := 3500     ; 单个悬浮图标展示时长 (ms)：单独调用 ShowItem / Show*Icon 时的默认展示时长 (原 2000ms + 1500ms)
global CFG_CloseSessionDisplayMs    := 3000     ; 关闭/恢复浏览器标签页图标 (close-session.png) 专属保活延时 (ms)：点击后 3 秒无操作自动隐藏面板

; --- 全局环形疏散布局 (12点钟表对称分布，中心死区 ≥90px，图标间距 ≥25px) ---

; [顶部：AI 生产力三核 & 剪贴板图片即时贴图 & 固定置顶锁]
global CFG_PromptManagerOffsetX := -200     ; 独立提示词管理器 (h42)：位于 CopyQ 与 Undo 之间，避免与横向工具栏重叠
global CFG_PromptManagerOffsetY := 30
global CFG_PromptManagerSize    := "w47 h47"
global CFG_PromptOffsetX        := -50     ; 提示词悬浮窗 (h30)：12点钟偏左 (冠顶外圈)
global CFG_PromptOffsetY        := 425
global CFG_PromptSize           := "w89 h30"
global CFG_SnipastePasteOffsetX := -155     ; Snipaste 贴图 (h46)：位于 Gemini 左侧紧邻位置
global CFG_SnipastePasteOffsetY := -155
global CFG_SnipastePasteSize    := "w36 h46"
global CFG_OpenAIOffsetX        := -208      ; OpenAI ChatGPT (h46)：紧邻 Snipaste 贴图右侧与 Gemini 上方，零重叠
global CFG_OpenAIOffsetY        := -104
global CFG_OpenAISize           := "w41 h41"
global CFG_WeChatOffsetX        := -110        ; 微信 (h46)：位于 OpenAI 右侧，剪贴板传入新图片时同步展示
global CFG_WeChatOffsetY        := -154
global CFG_WeChatSize           := "w44 h43"
global CFG_GeminiOffsetX        := -109      ; 原生 Gemini (48x48)：12点钟偏右，与 Prompt 对称并排
global CFG_GeminiOffsetY        := -106
global CFG_GeminiSize           := "w44 h44"
global CFG_ClaudeOffsetX        := -160     ; Claude (cladue.png)：复刻 Gemini 功能，可通过 icon_layout.py 拖动微调
global CFG_ClaudeOffsetY        := -110
global CFG_ClaudeSize           := "w44 h44"
global CFG_PadlockOffsetX       := -255     ; 固定置顶锁 (padlock.png)：位于右上角，紧邻 setting 左侧
global CFG_PadlockOffsetY       := -105
global CFG_PadlockSize          := "w43 h43"

; [聚合多功能全网搜索中心]
global CFG_QuickAllOffsetX      := -109       ; 聚合搜索 (h44)：12点钟正上方核心带
global CFG_QuickAllOffsetY      := -53
global CFG_QuickAllSize         := "w42 h49"

; [截屏与贴图组]
global CFG_PixPinOffsetX        := 79       ; PixPin 截图：11点方向偏内圈
global CFG_PixPinOffsetY        := 88
global CFG_PixPinSize           := "w38 h39"
global CFG_SnipasteOffsetX      := 38       ; Snipaste 贴图：与 PixPin 相邻呼应
global CFG_SnipasteOffsetY      := 86
global CFG_SnipasteSize         := "w33 h42"

; [OCR 文本识别与 MarkText 摘抄组]
global CFG_OcrOffsetX           := 210      ; 位于 PixPin(71) 顺时针外侧，避免重叠
global CFG_OcrOffsetY           := 485
global CFG_OcrSize              := "w41 h44"
global CFG_ExcerptOffsetX       := 120      ; 摘抄图标：位于 OCR(119) 顺时针同轴外侧
global CFG_ExcerptOffsetY       := 85
global CFG_ExcerptSize          := "w34 h44"

; [右上至正右：长/短视频与全网搜索组]
global CFG_YouTubeOffsetX       := 96       ; YouTube (84x84)：11点半至12点方向
global CFG_YouTubeOffsetY       := -50
global CFG_YouTubeSize          := "w89 h37"
global CFG_GithubOffsetX        := -15      ; GitHub 仓库搜索 (h44)：11点方向，与 YouTube 镜像对称
global CFG_GithubOffsetY        := -105
global CFG_GithubSize           := "w47 h44"
global CFG_XOffsetX             := 79       ; X (Twitter) (h44)：12点半方向
global CFG_XOffsetY             := -104
global CFG_XSize                := "w46 h45"
global CFG_TikTokOffsetX        := 40      ; TikTok (h44)：2点方向
global CFG_TikTokOffsetY        := 310
global CFG_TikTokSize           := "w38 h50"
global CFG_RedditOffsetX        := 35       ; Reddit (h44)：2点方向外圈
global CFG_RedditOffsetY        := -102
global CFG_RedditSize           := "w41 h42"
global CFG_DouYinOffsetX        := 51       ; 抖音 (h44)：2点半方向
global CFG_DouYinOffsetY        := -55
global CFG_DouYinSize           := "w38 h42"
global CFG_GoogleOffsetX        := 200      ; Google 搜索 (37x37)：3点半方向
global CFG_GoogleOffsetY        := 34
global CFG_GoogleSize           := "w46 h46"
global CFG_GoogleImageOffsetX   := 148      ; Google 图片 (h52)：4点钟方向
global CFG_GoogleImageOffsetY   := 34
global CFG_GoogleImageSize      := "w46 h46"

global CFG_GoogleLensOffsetX    := -210     ; Google Lens 独立镜头：紧邻 Google 图片内侧 (等间距 54px)
global CFG_GoogleLensOffsetY    := -155
global CFG_GoogleLensSize       := "w45 h45"

; [Edge 与 Firefox 默认引擎浏览器搜索 (紧邻 Google 附近布局)]
global CFG_EdgeOffsetX          := -55      ; Edge 搜索：位于 Google 顺时针外侧
global CFG_EdgeOffsetY          := 85
global CFG_EdgeSize             := "w40 h40"
global CFG_FirefoxOffsetX       := 311      ; Firefox 搜索：位于 Edge 下方，与全网搜索组呼应
global CFG_FirefoxOffsetY       := 640
global CFG_FirefoxSize          := "w43 h44"

; [国内三大电商比价搜索：淘宝、闲鱼、京东 (紧邻 Firefox 右侧顺延布局)]
global CFG_ShoppingOffsetX      := 225      ; 电商搜索 (h44)：紧邻 Firefox(213) 顺延外侧
global CFG_ShoppingOffsetY      := -100
global CFG_ShoppingSize         := "w42 h42"

; [Z-Library 电子书搜索 (紧邻电商搜索右侧顺延布局)]
global CFG_ZLibraryOffsetX      := 169      ; Z-Library (h44)：紧邻 Shopping(203) 右侧顺延
global CFG_ZLibraryOffsetY      := -7
global CFG_ZLibrarySize         := "w87 h36"

; [Anna's Archive 电子书搜索 (紧邻 Z-Library 右侧水平并排，零重叠)]
global CFG_AnnaOffsetX          := 54       ; Anna's Archive (h44)：紧邻 Z-Library(191, -22) 右侧 51px
global CFG_AnnaOffsetY          := -4
global CFG_AnnaSize             := "w105 h36"

; [硬件工程师元器件与芯片资料搜索：半岛小芯 + 立创商城]
global CFG_SemiconductorOffsetX := 155      ; 硬件搜索 (h42)：紧邻 Z-Library 右侧、Shopping 下方空位
global CFG_SemiconductorOffsetY := -170
global CFG_SemiconductorSize    := "w64 h62"

; [TI 参考设计 / PCB 搜索 (pcb.png)：位于悬浮面板右上角，紧邻半导体图标右侧]
global CFG_PcbOffsetX           := 220      ; PCB / TI 参考设计 (h44)：右上角，与 semiconductor 垂直居中对齐
global CFG_PcbOffsetY           := -175
global CFG_PcbSize              := "w45 h66"

; [3D 数学函数绘图：CalcPlot3D (gi + 全选 + 粘贴)]
global CFG_MathOffsetX          := 204      ; CalcPlot3D 数学绘图 (math.png)：位于 Edge 下方、VS Code 右侧空位
global CFG_MathOffsetY          := 87
global CFG_MathSize             := "w56 h44"

global CFG_ZhihuOffsetX         := 176      ; 知乎 (h44)：位于 X 与 TikTok 之间
global CFG_ZhihuOffsetY         := -103
global CFG_ZhihuSize            := "w44 h44"

; [右下至正下：翻译、纯英英英词典与生词本沉淀组]
global CFG_TranslateOffsetX     := -160     ; 中英翻译悬浮窗 (48x48)：5点钟偏外
global CFG_TranslateOffsetY     := -52
global CFG_TranslateSize        := "w51 h46"
global CFG_EnglishDictOffsetX   := -210     ; 纯英英英词典 (48x48)：紧邻中英翻译左侧，保持黄金交互距
global CFG_EnglishDictOffsetY   := -52
global CFG_EnglishDictSize      := "w44 h44"
global CFG_OriginalOffsetX      := -265     ; 原句保存 (48x48)：6点钟正下方
global CFG_OriginalOffsetY      := -55
global CFG_OriginalSize         := "w49 h48"

; [左下至正左：双 TTS 与多模态发音组]
global CFG_KokoroOffsetX        := -210     ; Kokoro TTS (h40)：7点钟方向
global CFG_KokoroOffsetY        := -10
global CFG_KokoroSize           := "w46 h40"
global CFG_ChatTTSOffsetX       := -48      ; ChatTTS (h55)：8点钟方向
global CFG_ChatTTSOffsetY       := 665
global CFG_ChatTTSSize          := "w46 h38"
global CFG_YouGlishOffsetX      := -53      ; YouGlish (h32)：9点钟正左侧
global CFG_YouGlishOffsetY      := 17
global CFG_YouGlishSize         := "w109 h34"

; [左下偏外：本地全文与文件搜索组 (Everything & AnyTXT)]
global CFG_EverythingOffsetX    := -64      ; Everything 悬浮窗 (h40)
global CFG_EverythingOffsetY    := -51
global CFG_EverythingSize       := "w45 h44"
global CFG_AnytxtOffsetX        := -160     ; AnyTxt 悬浮窗 (h40)
global CFG_AnytxtOffsetY        := 670
global CFG_AnytxtSize           := "w29 h29"

; [左上/右上内容社区搜索：Bilibili & 小红书]
global CFG_BilibiliOffsetX      := 187      ; Bilibili (h78)：11点钟方向
global CFG_BilibiliOffsetY      := -50
global CFG_BilibiliSize         := "w75 h37"
global CFG_XiaohongshuOffsetX   := 127      ; 小红书 (h44)：位于 Bilibili 右侧、知乎下方空位
global CFG_XiaohongshuOffsetY   := -102
global CFG_XiaohongshuSize      := "w45 h44"

; [剪贴板极速查找、复制、粘贴、删除退格、撤销重做与当前屏幕窗口列表管理器]
global CFG_PwaOffsetX           := -11      ; Chrome 标签页与 PWA 应用窗口互转 (h44)：位于窗口列表图标左侧
global CFG_PwaOffsetY           := 83
global CFG_PwaSize              := "w44 h44"
global CFG_WindowsListOffsetX   := -155     ; 屏幕窗口列表图标 (h44)：位于复制图标左侧空位
global CFG_WindowsListOffsetY   := 83
global CFG_WindowsListSize      := "w49 h43"
global CFG_FindOffsetX          := -46      ; 查找图标 (find.png, h42)：紧邻复制图标左侧，左键 Ctrl+F 搜索剪贴板文本 / 右键 F3 查找下一个
global CFG_FindOffsetY          := -6
global CFG_FindSize             := "w50 h42"
global CFG_CopyOffsetX          := -75      ; 复制图标 (h44)：紧邻中心偏下左侧
global CFG_CopyOffsetY          := 38
global CFG_CopySize             := "w42 h42"
global CFG_PasteOffsetX         := -28        ; 粘贴图标 (h44)：紧邻复制图标右侧
global CFG_PasteOffsetY         := 39
global CFG_PasteSize            := "w33 h40"
global CFG_BackspaceOffsetX     := 10       ; 删除退格图标 (h44)：位于粘贴图标右侧
global CFG_BackspaceOffsetY     := 35
global CFG_BackspaceSize        := "w39 h47"
global CFG_UndoOffsetX          := -113     ; 撤销/重做图标 (h42)：位于查找图标左侧，左键Undo / 右键Redo
global CFG_UndoOffsetY          := 42
global CFG_UndoSize             := "w36 h34"

; [CopyQ 剪贴板历史管理器]
global CFG_CopyQOffsetX         := -150     ; CopyQ 图标 (h44)：位于 PromptManager 左侧空位
global CFG_CopyQOffsetY         := 39
global CFG_CopyQSize            := "w36 h39"

; [微信输入法快速启动]
global CFG_WeTypeOffsetX        := 168      ; 微信输入法图标 (h44)：位于左下 ChatTTS 左侧空位
global CFG_WeTypeOffsetY        := 662
global CFG_WeTypeSize           := "w44 h44"

; [脚本暂停控制]
global CFG_PauseOffsetX         := 16        ; 脚本暂停图标 (h44)：左下双 TTS 左侧
global CFG_PauseOffsetY         := 0
global CFG_PauseSize            := "w29 h28"

; [桌面分屏与窗口控制组 (Maximize / Pin / Desktop / 1~6分屏)]
global CFG_MaximizeOffsetX      := 100      ; 最大化鼠标所在窗口 (maximize.png)：位于 PinWindow 左侧
global CFG_MaximizeOffsetY      := 36
global CFG_MaximizeSize         := "w41 h42"

global CFG_PinWindowOffsetX     := -105
global CFG_PinWindowOffsetY     := 130
global CFG_PinWindowSize        := "w44 h44"

global CFG_DesktopOffsetX       := -106     ; 最小化鼠标所在屏幕全部窗口 (desktop.png)：位于 PinWindow 右侧
global CFG_DesktopOffsetY       := 83
global CFG_DesktopSize          := "w43 h42"

global CFG_Tile1OffsetX         := -57
global CFG_Tile1OffsetY         := 132
global CFG_Tile1Size            := "w23 h38"

global CFG_Tile2OffsetX         := -26
global CFG_Tile2OffsetY         := 132
global CFG_Tile2Size            := "w27 h37"

global CFG_Tile3OffsetX         := 3
global CFG_Tile3OffsetY         := 132
global CFG_Tile3Size            := "w28 h38"

global CFG_Tile4OffsetX         := 35
global CFG_Tile4OffsetY         := 132
global CFG_Tile4Size            := "w31 h40"

; [1/3 屏宽 5 窗口重叠堆叠 (等同于 F2 + 5)]
global CFG_Tile5OffsetX         := 67
global CFG_Tile5OffsetY         := 132
global CFG_Tile5Size            := "w30 h39"
global CFG_Stack5SideGap        := 15   ; 每个窗口在其 1/3 槽位内左右各留白 (px)

; [6 槽位居中叠加分屏 (等同于 F2 + 6，紧邻 5.png 右侧)]
global CFG_Tile6OffsetX         := 100
global CFG_Tile6OffsetY         := 134
global CFG_Tile6Size            := "w32 h36"

; [VS Code 智能打开当前资源管理器目录/桌面 (等同于 ` + v)]
global CFG_VSCodeOffsetX        := 158
global CFG_VSCodeOffsetY        := 88
global CFG_VSCodeSize           := "w44 h44"

; [PowerShell 智能打开当前资源管理器目录/桌面 (等同于 ` + p，直接调用不模拟按键，可通过 icon_layout.py 拖动微调)]
global CFG_PowerShellOffsetX    := -200
global CFG_PowerShellOffsetY    := 88
global CFG_PowerShellSize       := "w44 h34"

; [浏览器标签页快捷关闭/恢复 (close-session.png)：左键 Ctrl+W / 右键 Ctrl+Shift+T，支持 PWA 窗口，可通过 icon_layout.py 拖动微调]
global CFG_CloseSessionOffsetX  := 55
global CFG_CloseSessionOffsetY  := 39
global CFG_CloseSessionSize     := "w39 h39"

; [百度网盘 PWA 独立网页窗口 (baidunetdisk.png)：位于顶部 WeChat 与 DouYin 之间、Github 上方空位，可通过 icon_layout.py 拖动微调]
global CFG_BaiduNetdiskOffsetX  := -61
global CFG_BaiduNetdiskOffsetY  := -151
global CFG_BaiduNetdiskSize     := "w48 h37"

; [酷播影视搜索 (kubo.png)：位于顶部 DouYin 左侧、Reddit 上方空位，可通过 icon_layout.py 拖动微调]
global CFG_KuboOffsetX          := -4
global CFG_KuboOffsetY          := -50
global CFG_KuboSize             := "w46 h36"

; [WPS 云盘普通网页窗口 (wps.png)：紧邻 baidunetdisk 右侧空位，可通过 icon_layout.py 拖动微调]
global CFG_WpsOffsetX           := -10
global CFG_WpsOffsetY           := -150
global CFG_WpsSize              := "w52 h36"

; [WPS 听记/速记普通网页窗口 (wps-tingji.png)：紧邻 wps 右侧空位，可通过 icon_layout.py 拖动微调]
global CFG_WpsTingjiOffsetX     := 43
global CFG_WpsTingjiOffsetY     := -152
global CFG_WpsTingjiSize        := "w39 h39"

; [AZNude 站点搜索 (az.png)：位于顶部 wps-tingji 与 semiconductor 之间空位，可通过 icon_layout.py 拖动微调]
global CFG_AzOffsetX            := 136
global CFG_AzOffsetY            := 133
global CFG_AzSize               := "w38 h38"

; [Google Scholar 学术搜索 (google-scholar.png)：紧邻 az 右侧空位，可通过 icon_layout.py 拖动微调]
global CFG_GoogleScholarOffsetX := 90
global CFG_GoogleScholarOffsetY := -158
global CFG_GoogleScholarSize    := "w53 h49"

; [Tech 新闻网站集合 (news-tech.png)：左键打开全部启用网站，右键呼出管理面板，可通过 icon_layout.py 拖动微调]
global CFG_NewsTechOffsetX      := -61
global CFG_NewsTechOffsetY      := -105
global CFG_NewsTechSize         := "w44 h44"

; [CodeContext 代码打包工具 (code-pack.png / F2 + c)：运行 Z-Modules\code-pack\run.vbs 并锁定当前资源管理器目录，可通过 icon_layout.py 拖动微调]
global CFG_CodePackOffsetX      := -248
global CFG_CodePackOffsetY      := 80
global CFG_CodePackSize         := "w44 h44"

; [剪贴板图片无损粘贴为 PNG (paste-image.png)：紧邻 google_lens 左侧，左键粘贴至鼠标下资源管理器/桌面，右键另存为，可通过 icon_layout.py 拖动微调]
global CFG_PasteImageOffsetX    := -260
global CFG_PasteImageOffsetY    := -155
global CFG_PasteImageSize       := "w44 h44"

; --- 拖拽与长按阈值 ---
global MIN_DRAG_X                   := 35
global MIN_DRAG_Y                   := 45
global MIN_DRAG_TIME_MS             := 50
global MAX_DRAG_TIME_MS             := 15000
global F3_LONG_PRESS_MS             := 280      ; F3 键长按触发全选粘贴判定阈值 (毫秒，短按为普通粘贴)
global F4_LONG_PRESS_MS             := 240      ; F4 键长按触发切换输入法判定阈值 (毫秒，短按为全选)
global D_LONG_PRESS_MS              := 350      ; d 键长按触发阈值 (毫秒)
global SEMICOLON_LONG_PRESS_MS      := 220      ; 分号键长按判定阈值 (毫秒)
global APOSTROPHE_LONG_PRESS_MS     := 240      ; 单引号键 (') 长按切换输入法判定阈值 (毫秒)
global EQUAL_LONG_PRESS_MS          := 240      ; 等号键 (=) 长按切换输入法判定阈值 (毫秒)
global LBRACKET_LONG_PRESS_MS       := 240      ; 左方括号键 ([) 长按展示提示词面板判定阈值 (毫秒)
global RBUTTON_LONG_PRESS_MS        := 300      ; 鼠标右键长按呼出悬浮图标阈值 (毫秒)
global APPSKEY_SHORT_PRESS_MS       := 250      ; 侧键(AppsKey)短按打开桌面文件夹判定阈值 (毫秒，超过则视为长按不触发)
global APPSKEY_LBUTTON_HOLD_MS      := 260      ; 侧键(AppsKey)+左键长按呼出桌面窗口列表阈值 (毫秒)
global APPSKEY_DEBOUNCE_MS          := 45       ; 侧键(AppsKey)单独短按打开桌面的最小有效按压时长 (毫秒，过滤微动毛刺，不阻塞组合左键拦截)
global APPSKEY_MAX_HOLD_MS          := 3500     ; 侧键(AppsKey)单次按住硬超时上限 (毫秒，超时自动复位状态锁彻底杜绝卡死)
global APPSKEY_RELEASE_COOLDOWN_MS  := 140      ; 侧键(AppsKey)松开后的回弹屏蔽冷却期 (毫秒，防止松开回弹抖动误触发)
global APPSKEY_COMBO_COOLDOWN_MS    := 450      ; 侧键(AppsKey)+左键/右键触发后的冷却时间 (毫秒，防止松手瞬间二次误触发打开桌面)
global APPSKEY_TRAILING_GRACE_MS    := 60       ; 侧键(AppsKey)松开后的组合键宽容窗口 (毫秒，兼容快速连按时侧键先于左/右键几毫秒松开)
global APPSKEY_LBUTTON_MIN_CLICK_MS := 20       ; 侧键组合下左键有效短击最小时长 (毫秒，过滤左键接触毛刺)
global HOME_SHORT_PRESS_MS          := 250      ; 侧键(Home)短按触发鼠标所在窗口回退判定阈值 (毫秒，超过则视为长按不触发)
global HOME_DEBOUNCE_MS             := 55       ; 侧键(Home)按下硬件消抖阈值 (毫秒，低于此值的瞬时脉冲视为微动抖动忽略)
global HOME_MAX_HOLD_MS             := 3500     ; 侧键(Home)单次按住硬超时上限 (毫秒，超时自动复位状态锁彻底杜绝卡死)
global HOME_RELEASE_COOLDOWN_MS     := 140      ; 侧键(Home)松开后的回弹屏蔽冷却期 (毫秒，防止松开回弹抖动误触发浏览器回退)
global HOME_COMBO_COOLDOWN_MS       := 600      ; 侧键(Home)+左键/右键触发截图或提示词后的冷却时间 (毫秒，防止微动连击误触发回退)
global HOME_TRAILING_GRACE_MS       := 50       ; 侧键(Home)松开后的组合键宽容窗口 (毫秒，兼容快速连按时侧键先于左/右键几毫秒松开)
global HOME_LBUTTON_HOLD_MS         := 1150     ; 侧键(Home)+左键长按切换 Google Lens 暂停状态阈值 (毫秒，原 350ms 延长 800ms -> 1150ms)
global HOME_LENS_TOGGLE_TIP_MS      := 750      ; 侧键(Home)+左键长按切换 Google Lens 状态时的短时跟随鼠标通知时长 (毫秒)
global ALT_LBUTTON_SHORT_CLICK_MS   := 260      ; Alt+鼠标左键短击切换槽位窗口判定阈值 (毫秒，超时或拖拽则透传原生左键)
global ALT_LBUTTON_MIN_CLICK_MS     := 20       ; Alt+鼠标左键有效短击最小时长 (毫秒，过滤微动毛刺)
global ALT_COMBO_COOLDOWN_MS        := 200      ; Alt+鼠标左键触发后的冷却时间 (毫秒，防止连击二次误触)
global WIN_LBUTTON_HOLD_MS          := 260      ; Win+鼠标左键长按呼出桌面窗口列表阈值 (毫秒，与 Menu+左键一致)
global WIN_LBUTTON_MIN_CLICK_MS     := 20       ; Win+鼠标左键有效短击最小时长 (毫秒，过滤微动毛刺)
global WIN_COMBO_COOLDOWN_MS        := 200      ; Win+鼠标左键触发后的冷却时间 (毫秒，防止连击二次误触)
global ESC_SHORT_PRESS_MS           := 350      ; Esc 键短按放行判定阈值 (毫秒，未触发组合键且在此时间内弹起则补发原生 Esc)
global ESC_COMBO_ARM_MS             := 140      ; 长按 Esc 激活“Esc+左键关闭标签页”的最短按住预热时长 (毫秒，避免短按 Esc 与左键重叠误触)
global ESC_LBUTTON_SHORT_CLICK_MS   := 300      ; 长按 Esc+鼠标左键短击触发 Ctrl+W 的时长上限 (毫秒，超时视为放弃)
global ESC_LBUTTON_MIN_CLICK_MS     := 15       ; 长按 Esc+鼠标左键有效点击最小时长 (毫秒，过滤微动毛刺)
global ESC_LBUTTON_DRAG_PX          := 8        ; 长按 Esc+鼠标左键允许的最大抖动位移 (px，超过视为拖拽放弃触发)
global ESC_COMBO_COOLDOWN_MS        := 180      ; 长按 Esc+鼠标左键触发 Ctrl+W 后的冷却时间 (毫秒，防止微动连击误关多标签)
global ESC_MAX_HOLD_MS              := 8000     ; Esc 键组合态硬超时上限 (毫秒，超时自动复位状态锁彻底杜绝卡死)
global ARROW_LBUTTON_SHORT_CLICK_MS := 280      ; 方向左/右键+鼠标左键短击判定阈值 (毫秒，超过则视为长按不触发)
global ARROW_UD_LBUTTON_CLICK_MS    := 450      ; 方向上/下键+鼠标左键触发最大化/最小化允许的按键时长上限 (毫秒)
global ARROW_LBUTTON_MIN_CLICK_MS   := 15       ; 方向键组合下左键有效点击最小时长 (毫秒，过滤微动毛刺)
global ARROW_COMBO_COOLDOWN_MS      := 180      ; 方向键+鼠标左键触发后的冷却时间 (毫秒，防止连击误触)
global ARROW_MAX_HOLD_MS            := 2500     ; 方向键组合态最大保持时长 (毫秒，超时自动复位防止丢失 Up 事件后状态粘滞)
global ARROW_POST_MOVE_SUPPRESS_MS  := 220      ; F2/`+方向键触发分屏移动后屏蔽残留硬件连发的抑制窗口 (毫秒)

; --- 本地网络服务端口配置 ---
global PORT_Translate           := "15051"
global PORT_KokoroTTS           := "54322"
global PORT_ChatTTS             := "54323"
global PORT_EnglishDict         := "54325"
global PORT_GoogleLensService   := "15056"  ; Google Lens 本地 HTTP 调度端口
global PORT_Notification        := "15057"  ; 独立通知中心微服务端口
global PORT_WindowList          := "15058"  ; 桌面窗口列表管理微服务端口
global PORT_PromptManager       := "15059"  ; 独立提示词管理微服务端口
global PORT_PinnedCluster       := "15060"  ; 固定置顶悬浮图标窗口微服务端口
global PORT_NewsManager         := "15061"  ; 新闻网站集合管理微服务端口
global PORT_PasteImage          := "15062"  ; 剪贴板图片无损粘贴 PNG 微服务端口

; --- 核心路径与临时标记 ---
global PATH_AppDir              := A_ScriptDir "\Z-Resources\"
global PATH_RecordFlag          := A_Temp "\ahk_vocab_record.flag"
global PATH_RecordFlagEn        := A_Temp "\ahk_vocab_en_record.flag"
global PATH_ReloadFlag          := A_Temp "\ahk_reload_success.flag"

; --- 鼠标侧键(Menu)+右键 / 手势快捷关闭黑名单配置 ---
global CFG_CloseBlacklistShowTip := true
global CFG_CloseWindowBlacklist  := [
    {
        processPattern: "i)pecofence",
        mode: "windowless_only",
        allowTitlePatterns: ["i)PecoFence\s*(Settings|设置|設定)"]
    }
]

; --- 全局运行时原子锁与状态变量 ---
global g_IsScriptPaused         := false
global g_SuppressD              := false
global g_FloatingGuisActive     := false
global g_TransOriginalText      := ""
global g_TransTargetHwnd        := 0
global g_TransIsBusy            := false

global g_IsPromptGuiVisible     := false
global g_IsImageReady           := false
global g_IsTextReady            := false
global g_IsManualShowing        := false
global g_PromptShowX            := 0, g_PromptShowY := 0
global g_DragStartX             := 0, g_DragStartY  := 0, g_DragStartTime := 0
global g_DragStartWin           := 0
global g_LastActiveTargetWin    := 0
global g_ClipLastChangeTime     := 0
global g_LastImageCopyTime      := 0
global g_SavedImageClip         := ""
global g_LastCopiedText         := ""
global g_PriorClipboardAll      := ""
global g_PriorClipboardText     := ""

global g_AnchorX                := 0
global g_AnchorY                := 0
global g_CurrentScale           := 1.0

; --- 鼠标左键长按状态感知标记 (防止长按左键误触发右键长按功能) ---
global g_LastLButtonUpTime      := 0
global g_LastLButtonHoldDuration:= 0

; --- 显示器物理边界全局变量 ---
global g_MonLeft                := 0
global g_MonTop                 := 0
global g_MonRight               := 0
global g_MonBottom              := 0

; MarkText 最近使用窗口句柄缓存
global g_LastMarkTextHwnd       := 0

; 窗口轮换引擎状态
global g_CycleWinList           := []
global g_CycleIndex             := 0
global g_CycleLastTick          := 0
global g_CycleMonitor           := 0