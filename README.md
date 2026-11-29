# Hotkey-R

**把 Windows 桌面收进一枚径向面板的 AutoHotkey v2（AHK v2）生产力系统。** 右键长按 0.3 秒，光标处弹出 50+ 图标的浮窗；按图标即执行，不必记住上百个组合键。

![AutoHotkey v2.0](https://img.shields.io/badge/AutoHotkey-v2.0-334455?logo=autohotkey&logoColor=white)
![Python 3.11](https://img.shields.io/badge/Python-3.11.9-3776AB?logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows%2010%20%7C%2011-0078D6?logo=windows&logoColor=white)
![Local first](https://img.shields.io/badge/Local--first-127.0.0.1-2ea043)

![Hotkey-R](Z-Resources/docs/banner.jpg)

## 这是什么

日常用 Windows，摩擦往往不是"缺功能"，而是"每个动作都要走一遍路径"：切窗口、翻目录、复制粘贴、打开某个网站搜一句话、把截图丢给识图、把长句丢给翻译。

Hotkey-R 把这些动作压缩成**一次手势**：

- **一枚面板**：右键长按弹出径向图标环，图标环绕光标排布，松手前点一下即可；空白处按住还能整体拖走。
- **知道上下文**：剪贴板里是文本、图片还是文件，决定面板上哪些图标亮起、点了之后做什么。
- **不抢系统键位**：大量功能藏在**长按**和**连击**里——短按仍是原生行为，长按才接管。`;`、`=`、`'` 短按照常打字，长按才切输入法。
- **两层前缀键盘**：反引号与反斜杠各自是一层"前缀键"，配合任意字母数字组成第二、第三套键位表，且全部可以在配置里改。

适合喜欢把重复动作固化成肌肉记忆的人；如果你更希望"开箱即用、不改一行配置"，这个项目大概率会让你不顺手。

## 核心功能

### 径向浮窗面板

`Z-Lib/RadialCluster.ahk`（~1,100 行）用 GDI+ 画一块 95% 透明的圆角灰底，跟随鼠标、适配 DPI、4 秒自动淡出。图标按 12 点钟表布局铺在若干功能带上：AI 生产力与提示词、聚合搜索、截图贴图、剪贴板编辑、窗口控制、翻译与发音、本地检索。左键执行主动作，部分图标右键执行第二动作，还有"保持展开"的白名单（点提示词、翻页这类需要连续操作的不关闭面板）。

### 剪贴板上下文

监听 `CF_BITMAP` / `CF_DIB` / `CF_DIBV5` / `CF_HDROP`，自动分辨文本、图片、文件列表；复制即可触发（也可 F5、Alt+Z、Alt+X 手动呼出）。图片会先压到 1 MB 以内再送识图，主动操作时回写旧剪贴板内容，不污染你原来的复制栈。

### 跨站搜索与提示词注入

覆盖 17 个站点：Google、Google 图片、YouTube、Bilibili、知乎、小红书、抖音、TikTok、X、Reddit、GitHub、Z-Library、Anna's Archive、电商比价、聚合搜索，以及 Edge / Firefox 默认引擎。

重点不在"打开网站"，而在**把剪贴板内容拼上预置提示词模板再注入**。每个站点有独立的 Python 提示词管理器、`presets.json` 与 `active_prompt.txt`，换一套检索模板不用改代码。

![支持站点一览](Z-Resources/docs/sites-cover.png)

### 窗口管理

`Z-Modules/WindowTileManager.ahk`（~2,400 行）是项目里最重的一块：

- F2+1/2/3/4 一键全屏或 2×2 分屏，F2+方向键把当前窗口推到相邻槽位。
- 注册 `RegisterShellHookWindow`，新窗口出现时按所在槽位比例自动吸附，不用手动摆。
- F2+左键把悬停窗口"钉"在槽位上（12 px 卡片间隙、下方窗口立刻疏散），F2+右键解除钉住。
- End 单击把窗口甩到另一块屏并最大化；End 连击 4 次，两块屏所有窗口整组对调。
- 侧键+左键在鼠标下的槽位里轮换被遮挡的窗口——同一格堆了三个窗口时，这个手势比 Alt+Tab 更快。

### 英语学习闭环

`English-Learning/` 下是一整套取词—理解—记忆的流程：中英翻译悬浮窗（DeepSeek）、保留英文释义语境的英英词典、YouGlish 真人例句、Kokoro 与 ChatTTS 两套语音合成、划词替换翻译，以及把句子与生词沉淀到 `words.txt` / `sentences.txt` 的生词本。F8 或"侧键 Home + 左键"可以把屏幕上任意位置的英文交给 Google Lens 取词。

### 本地微服务

重活都落在 Python 侧，AHK 只做调度。9 个服务全部绑定 `127.0.0.1`：

| 端口 | 服务 | 归属 |
| --- | --- | --- |
| 15051 | 中英翻译悬浮窗 | `English-Learning/translator/translator-cn` |
| 54325 | 英英词典 | `English-Learning/translator/translator-en` |
| 54322 | Kokoro TTS | 本地语音合成 |
| 54323 | ChatTTS | 本地语音合成 |
| 15056 | Google Lens 调度 | `English-Learning/image/Google-Lens` |
| 15057 | 独立通知中心 | `Z-Modules/notification_server.py` |
| 15058 | 桌面窗口列表 | `Z-Modules/window_list_server.py` |
| 15059 | 提示词管理器 | `Z-Python/AI/prompt-manager` |
| 15060 | 固定置顶悬浮图标 | `Z-Modules/pinned_cluster_server.py` |

### 启动器与脚手架

`Z-Python/` 里是几件给自己省事的工具：bat / vbs 启动器生成器、开发者模板复制、空白项目创建、快捷方式批量生成（含图标引擎）、代码打包（`codes_pack`）、素材画廊 Markdown 生成。

## 快速开始

### 环境要求

| 项目 | 要求 | 说明 |
| --- | --- | --- |
| 系统 | Windows 10 / 11 x64 | 依赖 ShellHook、窗口句柄、注册表等 Win32 能力 |
| 运行时 | AutoHotkey v2.0+ | `Z-Install/installers/` 内有离线安装包 |
| 运行时 | Python 3.11.9 | 同上，安装器会自动注入 PATH |
| 浏览器 | Chrome（推荐） | PWA 窗口、Google Lens 取词 |
| 权限 | 管理员 | 全局热键、窗口操作、注入都需要 |

### 三步跑起来

```powershell
git clone git@github.com:raymondkkxx/Hotkey-R.git
cd Hotkey-R
```

1. **装环境**：双击 `Z-Install\setup.exe`，按向导勾选组件（它会实时探测本机已有环境，只补缺的）。不想跑 exe 就用 `Z-Install\setup-cli.bat`，五合一面板，可以只跑体检不装东西。两个安装器都没做代码签名，SmartScreen 会拦一次，选"更多信息 → 仍要运行"。
2. **填密钥**（可选，只影响翻译与词典）：把三个模块下的 `config\secrets.example.json` 复制成 `secrets.json`，填自己的 DeepSeek API Key。
3. **启动**：双击 `Hotkey-R.ahk`。脚本会自己请求管理员权限并重启；托盘出现图标后，右键长按任一窗口试试。

### 可选依赖

面板上有一批图标是"调起别人的软件"，没装也能用，只是那几个图标点了没反应：Snipaste（贴图）、PixPin（截图）、Everything（文件名搜索）、AnyTXT Searcher（全文搜索）、CopyQ（剪贴板历史）、MarkText（摘抄）、Obsidian、VS Code、微信输入法、PowerToys（FancyZones 兼容已做避让）。

## 快捷键速查

约 100 个入口，这里只列最常用的。完整的阈值、冷却时间与黑白名单见 `Z-Modules\Hotkeys.ahk` 与 `Z-Config\Settings.ahk`。

### 长按与连击

| 手势 | 动作 |
| --- | --- |
| 右键长按 0.3 s | 在光标处呼出径向面板 |
| 右键三连击 | 复制当前选区并呼出面板 |
| F5 短按 / 长按 | 复制并呼出 / 全选复制并呼出 |
| F6 短按 / 长按 | Snipaste 贴图 / PixPin 截图 |
| F8 短按 / 长按 | 压缩剪贴板图片并单图取词 / 批量归档取词 |
| End 单击 / 四连击 | 窗口甩到另一块屏并最大化 / 双屏窗口整组对调 |
| `;` 长按、`=` 长按、`'` 长按 | 切换输入法（短按仍输出原字符） |
| 反引号连击 8 次 / 反斜杠连击 8 次 | 打开 PWA 管理面板 |

### F 键

| 键 | 动作 |
| --- | --- |
| F1 / F3 / F4 | 撤销 / 粘贴 / 全选 |
| F2 + 1~4 | 全屏或 2×2 分屏 |
| F2 + 方向键 | 把当前窗口推到相邻槽位 |
| F2 + 左键 / 右键 | 钉住悬停窗口 / 疏散钉住窗口下的内容 |
| F7 | 零延迟发送 Alt+;（贴图） |
| F10 / Alt+Shift+反斜杠 | 英英词典查剪贴板 |
| F11 | 划词翻译 |
| F12 | 任务管理器 |

### 前缀层

| 组合 | 动作 |
| --- | --- |
| 反引号 + q | 书签模糊搜索后快速打开 URL |
| 反引号 + d | 提示词管理器 |
| 反引号 + p | PowerShell |
| 反引号 + v | 用 VS Code 打开当前目录 |
| 反引号 + s | 创建快捷方式 |
| 反引号 + c | 代码打包生成器 |
| 反引号 + 1 / 8 / 9 / 0 / n | 新 Chrome 窗口 / Telegram / 重启 / 关机 / 切换有线网 |
| 反引号 + 方向键、左键、右键、F2 | 窗口入槽、槽位轮换、关闭鼠标下窗口、窗口轮换 |
| 反斜杠 + b / v | bat / vbs 启动器生成器 |
| 反斜杠 + c | 开发者模板选择 |
| 反斜杠 + m | Obsidian |
| 反斜杠 + g / f / e | 新 Chrome / Firefox / Edge 窗口 |
| 反斜杠 + t | 把当前脚本复制到剪贴板 |
| 反斜杠 + p | 结束所有 Python 进程 |
| 反斜杠 + 右键 | 全部槽位顺时针轮转 |
| 反斜杠 + 0 | 暂停 / 恢复整个脚本（也可右键三连击恢复） |

### 多击

| 键 | 动作 | 键 | 动作 |
| --- | --- | --- | --- |
| q×3 | 快速打开 URL | z×4 | Z-Library |
| r×3 | Reddit | y×3 | YouTube |
| g×4 | GitHub Trending | e×4 | Everything 搜剪贴板 |
| a×4 | AnyTXT 全文搜索 | Space×4 | 全选并翻译 |
| n×5 | 记事本 | m×4 | MarkText 新窗口 |
| w×4 | WPS 速记 | c×4 | 代码打包 |
| b×4 | 新建空白项目 | p×4 | 素材画廊 Markdown |
| s×4 | Windows 安全中心 | v×4 | 录音 |
| d×4 或 d 长按 | 强制清空剪贴板 | | |

### 鼠标侧键

| 手势 | 动作 |
| --- | --- |
| 侧键 AppsKey 短按 | 打开桌面文件夹 |
| 侧键 AppsKey + 左键短击 / 长按 | 轮换槽位窗口 / 呼出窗口列表 |
| 侧键 AppsKey + 右键 | 关闭鼠标下的窗口 |
| 侧键 Home 短按 | 鼠标下窗口回退（等同 Alt+←） |
| 侧键 Home + 左键 / 右键 | Google Lens 取词 / 提示词管理器 |

## 项目结构

```text
Hotkey-R/
├─ Hotkey-R.ahk          # 入口：自提权 → 顺序加载三层模块 → 初始化托盘、面板与 9 个服务
├─ Z-Config/             # 配置层：Settings（常量/阈值/端口）、Paths（软件动态寻踪）、SiteConfigs（站点调度）
├─ Z-Lib/                # 底层库：RadialCluster、WindowCycle、MultiTap、SysUtils、HttpHelper
├─ Z-Modules/            # 业务层：Hotkeys、WindowTileManager、SiteSearch、ClipboardWatcher…+ 4 个 Python 微服务
├─ Z-Python/             # 独立工具：提示词注入、bat/vbs 启动器生成、项目模板、代码打包
├─ English-Learning/     # 英语学习：中英翻译 / 英英词典 / 划词替换 / Google Lens 取词
├─ Z-Resources/          # 图标、提示词库、浏览器备份、PowerToys 配置、本文配图（docs/）
├─ Z-Install/            # 引导安装器（GUI + CLI）与离线安装包
├─ .bat/                 # 系统与运维脚本（请先阅读再运行，见「安全与隐私」）
├─ .git-command/         # Git 日常操作封装（push / pull / discard / 分支与环境）
└─ all-AHKs.md           # 全量代码归档：36 个模块、20,521 行
```

## 架构

**单进程 AHK + 多个 Python 边车。** 入口只有 129 行：自提权后按"配置层 → 底层库 → 业务层 → 快捷键总表"的顺序 `#Include`，再挂上托盘事件、ShellHook、剪贴板监听、9 个服务的预热定时器。复杂的界面与业务逻辑不写在 AHK 里，而是交给 Python 用 PyQt6 / CustomTkinter 画，AHK 用 `HttpHelper` 往 `127.0.0.1:port` POST 一下就行。

跨进程唤醒用了三种机制，按可靠性递减：

1. **HTTP 请求**：AHK → Python 的主通道。
2. **窗口消息**：`RegisterWindowMessage("RAYMOND_TRIGGER_BATCH_LENS")`、任务栏图标 `AHK_NOTIFYICON`，用于托盘点击与跨进程触发。
3. **文件旗语**：Gemini 提示词那条链路靠 150 ms 轮询一个标记文件，最土但最不容易坏。

**热重载有语法闸门。** 在编辑器里按下 Ctrl+S 时，脚本先跑 `AutoHotkey.exe /validate` 或 `python -m py_compile`，校验通过才 `Reload()` 或重启对应的 Python 服务；不通过就弹窗拦住，避免一个手滑把常驻进程搞崩。这个细节是我最满意的一处设计。

## 配置

| 文件 | 作用 |
| --- | --- |
| `Z-Config/Settings.ahk` | 每个图标的坐标偏移与尺寸、长按阈值、端口、关闭黑名单、全局状态变量 |
| `Z-Config/Paths.ahk` | 从注册表 + 多候选路径动态定位 Chrome / Edge / Firefox 与各类脚本 |
| `Z-Config/SiteConfigs.ahk` | 17 个站点的调度字典（图标、提示词模板、URL 模板） |
| `Z-Config/pwa_configs.json` | PWA 快捷键：前缀 + 键 + URL，改这里就多一个站点入口 |
| `Z-Config/launcher_configs.json` | 文件夹与程序启动器 |
| `Z-Python/search-info/search-add-suffix/*/presets.json` | 各站点的检索提示词模板 |
| `English-Learning/*/config/secrets.json` | API 密钥（不入库） |

面板坐标是按作者显示器的分辨率与图标密度手调的，换机器后大概率需要重新排一遍——所有偏移量都集中在 `Settings.ahk` 顶部，带中文注释，逐个改即可。

## 安全与隐私

- **密钥不入库**：`secrets.json`、`.env`、`*secret.json` 全在 `.gitignore` 里，仓库只保留 `*.example.json`。
- **本地优先**：9 个服务全部绑定 `127.0.0.1`，不监听公网。
- **外呼只有两处，都由你主动触发**：翻译与词典走 DeepSeek API；图片取词会把图片经浏览器提交给 Google Lens。
- **管理员常驻**：全局热键、ShellHook、窗口句柄操作都需要提权，请理解这一点再运行。
- **注意 `.bat/` 目录**：其中一部分已被热键引用（重启、关机、切网卡），另一部分会直接改系统设置（关闭 Windows 安全中心、系统激活状态、电源与刷新率）。后者与项目主体功能无关，是我自己装机的临时脚本，建议不要在你的主力机上运行。

## 已知限制

- 仅 Windows 10/11 x64，无法在 macOS / Linux 上跑。
- 大量键位的长按语义被接管（F1–F12、`;`、`'`、`=`、End、Home），与游戏、IDE、远程桌面可能冲突；随时可以用"反斜杠 + 0"暂停。
- 面板坐标是本机手工调校的，换分辨率或缩放比例需要重排。
- 少量 JSON 仍指向作者的本地目录（例如 `launcher_configs.json` 引用的 `aaa_QuickStartAllScript.bat` 并不在仓库里），首次使用要按自己的目录改。
- 没有单元测试，验证方式是"跑起来用"，代码注释以中文为主。
- 仓库带了离线安装包（AHK v2 + Python，约 29 MB），整体约 90 MB，克隆偏慢；只要源码可以用 `git clone --depth 1`。

## 贡献

欢迎开 issue 报问题或提想法；提 PR 之前先开一个 issue 对齐方向，避免白写。新增一个站点通常是两步：在 `SiteConfigs.ahk` 里加一行调度，再复制一份提示词管理器目录。代码风格上，每个模块一个文件、文件头写清用途，注释用中文。

## 许可证

仓库目前没有附带 `LICENSE` 文件，按默认版权处理（All rights reserved）。个人使用、学习与 fork 随意；对外分发或商用请先联系作者。如果你打算长期维护，建议补一个 MIT 或 GPL-3.0 许可证。

## English

Hotkey-R is a personal productivity layer for Windows 10/11 built on AutoHotkey v2, with Python side-services handling the heavier UI work. A long right-click summons a context-aware radial panel of 50+ actions right at the cursor, and dozens of hold-and-tap gestures add a second keyboard layout without stealing the normal key behaviour. It covers cross-site search with prompt injection, clipboard-aware workflows, window tiling and pinning, and an English-learning loop (translation, learner's dictionary, TTS, vocabulary notes). Roughly 20.5k lines across 36 modules, local-first by default: every service binds to 127.0.0.1 and API keys stay out of the repository. Windows only — requires Windows 10/11, AutoHotkey v2 and Python 3.11.
