using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.IO;
using System.Net;
using System.Reflection;
using System.Runtime.InteropServices;
using System.Security.Principal;
using System.Text;
using System.Text.RegularExpressions;
using Microsoft.Win32;

namespace HotkeyRSetupCli
{
    public class Program
    {
        [StructLayout(LayoutKind.Sequential, CharSet = CharSet.Unicode)]
        private struct CONSOLE_FONT_INFOEX
        {
            public uint cbSize;
            public uint nFont;
            public short dwFontSizeX;
            public short dwFontSizeY;
            public int FontFamily;
            public int FontWeight;
            [MarshalAs(UnmanagedType.ByValTStr, SizeConst = 32)]
            public string FaceName;
        }

        [DllImport("kernel32.dll", SetLastError = true)]
        private static extern IntPtr GetStdHandle(int nStdHandle);

        [DllImport("kernel32.dll", CharSet = CharSet.Unicode, SetLastError = true)]
        private static extern bool SetCurrentConsoleFontEx(IntPtr hConsoleOutput, bool bMaximumWindow, ref CONSOLE_FONT_INFOEX lpConsoleCurrentFontEx);

        [DllImport("kernel32.dll", SetLastError = true)]
        private static extern bool SetConsoleOutputCP(uint wCodePageID);

        [DllImport("kernel32.dll", SetLastError = true)]
        private static extern bool SetConsoleCP(uint wCodePageID);

        [DllImport("kernel32.dll", CharSet = CharSet.Unicode, SetLastError = true)]
        private static extern bool ReadConsoleW(IntPtr hConsoleInput, [Out] StringBuilder lpBuffer, uint nNumberOfCharsToRead, out uint lpNumberOfCharsRead, IntPtr pInputControl);

        [DllImport("kernel32.dll", SetLastError = true)]
        private static extern bool GetConsoleMode(IntPtr hConsoleHandle, out uint lpMode);

        [DllImport("kernel32.dll", SetLastError = true)]
        private static extern bool SetConsoleMode(IntPtr hConsoleHandle, uint dwMode);

        private static string installDir;
        private static string projectRoot;
        private static string offlineDir;
        private static string reqFilePath;

        private static string ahkExePath = "";
        private static string pyExePath = "";
        private static string pyVerStr = "";
        private static string pyUnregisteredDir = "";

        public static int Main(string[] args)
        {
            InitUnicodeConsole();
            ResolveDirectories();

            try
            {
                ServicePointManager.SecurityProtocol = (SecurityProtocolType)3072 | SecurityProtocolType.Tls | SecurityProtocolType.Ssl3;
            }
            catch { }

            if (args != null && args.Length > 0 && args[0] == "__VERIFY__")
            {
                RunFullDiagnostics();
                return 0;
            }

            if (!IsAdministrator())
            {
                try
                {
                    string selfExe = Assembly.GetExecutingAssembly().Location;
                    string wtExe = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData), @"Microsoft\WindowsApps\wt.exe");

                    ProcessStartInfo psi = new ProcessStartInfo();
                    if (File.Exists(wtExe))
                    {
                        psi.FileName = wtExe;
                        psi.Arguments = string.Format("-d \"{0}\" \"{1}\"", installDir, selfExe);
                    }
                    else
                    {
                        psi.FileName = selfExe;
                    }
                    psi.WorkingDirectory = installDir;
                    psi.Verb = "runas";
                    psi.UseShellExecute = true;
                    Process.Start(psi);
                    return 0;
                }
                catch
                {
                    WriteColor("  [!] 未授予管理员权限，将继续以当前用户权限运行。", ConsoleColor.Yellow);
                }
            }

            while (true)
            {
                try { Console.Clear(); } catch { }
                Console.Title = "Hotkey-R - 方式二：命令行交互式全环境引导安装向导";

                WriteColor("==============================================================================", ConsoleColor.Cyan);
                WriteColor("           Hotkey-R 全环境引导式部署向导 [方式二：CLI 终端交互版]", ConsoleColor.Cyan);
                WriteColor("==============================================================================", ConsoleColor.Cyan);
                Console.WriteLine("  项目根目录: " + projectRoot);
                Console.WriteLine("  安装器目录: " + installDir);
                Console.WriteLine("  离线包目录: " + offlineDir);
                WriteColor("------------------------------------------------------------------------------", ConsoleColor.DarkCyan);
                Console.WriteLine("  本向导将为您检测并引导部署以下全部环境：");
                Console.WriteLine("    1. AutoHotkey v2.0+ 全局运行环境 (含 .ahk 文件关联)");
                Console.WriteLine("    2. Python 3.11.9 全局运行环境 (自动配置系统 PATH 环境变量与 Tkinter)");
                Console.WriteLine("    3. Python 全量依赖库安装 + pywin32 底层 COM/DLL 注册自愈");
                Console.WriteLine("    4. AI 翻译模块配置文件初始化与 DeepSeek API Key 同步写入");
                Console.WriteLine("    5. 核心运行库与外部协作软件 (Chrome/Snipaste/Everything等) 闭环体检");
                WriteColor("==============================================================================", ConsoleColor.Cyan);
                Console.WriteLine();
                WriteColor("  请选择引导安装模式：", ConsoleColor.Yellow);
                Console.WriteLine("    [1] 全自动一键引导安装 (推荐：自动检测缺失项并一气呵成完成部署)");
                Console.WriteLine("    [2] 分步交互确认式安装 (每一步操作前均询问确认，可自由跳过)");
                Console.WriteLine("    [3] 仅部署 Python 依赖池与 pywin32 自愈 (适用于已装好 Python 的机器)");
                Console.WriteLine("    [4] 预下载/更新本地离线安装包 (下载 AHK v2 与 Python 3.11.9 到 installers/)");
                Console.WriteLine("    [5] 仅运行全环境诊断体检 (只检查当前电脑环境状态，不执行任何安装)");
                Console.WriteLine("    [0] 退出向导");
                Console.WriteLine();

                string choice = PromptInput("  请输入选项序号并按回车 [默认 1]: ", "1");

                if (choice == "0")
                {
                    return 0;
                }
                else if (choice == "5")
                {
                    Console.WriteLine();
                    WriteStageHeader("【全环境诊断体检】 正在扫描系统组件状态...");
                    RunFullDiagnostics();
                    WaitReturnToMenu();
                }
                else if (choice == "4")
                {
                    PreDownloadOfflinePackages();
                    WaitReturnToMenu();
                }
                else if (choice == "3")
                {
                    RefreshSessionPath();
                    if (!DetectPythonEnv())
                    {
                        WriteColor("  [×] 未检测到可用的 Python 环境，请先选择 [1] 或 [2] 安装 Python！", ConsoleColor.Red);
                    }
                    else
                    {
                        InstallPythonDependencies();
                        Console.WriteLine();
                        WriteStageHeader("【闭环体检】 正在校验安装结果...");
                        RunFullDiagnostics();
                    }
                    WaitReturnToMenu();
                }
                else if (choice == "1" || choice == "2")
                {
                    bool stepByStep = (choice == "2");
                    RunGuidedInstallationFlow(stepByStep);
                    WaitReturnToMenu();
                }
                else
                {
                    WriteColor("  [!] 无效的选项序号: " + choice + "，请重新输入。", ConsoleColor.Red);
                    System.Threading.Thread.Sleep(1000);
                }
            }
        }

        // =====================================================================
        // 核心修复：强制修复 conhost.exe 点阵字体与 Unicode 输入输出缓冲区
        // =====================================================================
        private static bool IsAdministrator()
        {
            try
            {
                WindowsIdentity id = WindowsIdentity.GetCurrent();
                WindowsPrincipal principal = new WindowsPrincipal(id);
                return principal.IsInRole(WindowsBuiltInRole.Administrator);
            }
            catch
            {
                return false;
            }
        }

        private static void InitUnicodeConsole()
        {
            try
            {
                // 1. 先切到 936 激活 conhost.exe 的 DBCS 中文字体挂载表 (936:*新宋体)
                SetConsoleOutputCP(936);
                SetConsoleCP(936);

                // 2. 通过 Win32 API 实时切换当前控制台窗口为新宋体 (NSimSun) TrueType 矢量中文字体
                IntPtr hOut = GetStdHandle(-11);
                if (hOut != IntPtr.Zero && hOut != new IntPtr(-1))
                {
                    string[] cjkFonts = new string[] { "新宋体", "NSimSun", "Consolas" };
                    foreach (string fn in cjkFonts)
                    {
                        CONSOLE_FONT_INFOEX info = new CONSOLE_FONT_INFOEX();
                        info.cbSize = (uint)Marshal.SizeOf(typeof(CONSOLE_FONT_INFOEX));
                        info.FontFamily = 54; // TMPF_TRUETYPE | TMPF_FIXED_PITCH | FF_MODERN
                        info.FontWeight = 400;
                        info.dwFontSizeX = 0;
                        info.dwFontSizeY = 16;
                        info.FaceName = fn;
                        if (SetCurrentConsoleFontEx(hOut, false, ref info))
                        {
                            break;
                        }
                    }
                }

                // 3. 字体挂载完成后切回 UTF-8 (65001)，保证 Windows Terminal (wt.exe) 与管道流均无乱码
                SetConsoleOutputCP(65001);
                SetConsoleCP(65001);
                Console.OutputEncoding = Encoding.UTF8;
                Console.InputEncoding = Encoding.UTF8;
            }
            catch { }

            try
            {
                // 4. 确保标准输入句柄开启行缓冲输入与键盘回显 (ENABLE_PROCESSED_INPUT | ENABLE_LINE_INPUT | ENABLE_ECHO_INPUT = 0x0007)
                IntPtr hIn = GetStdHandle(-10);
                if (hIn != IntPtr.Zero && hIn != new IntPtr(-1))
                {
                    uint mode = 0;
                    if (GetConsoleMode(hIn, out mode))
                    {
                        SetConsoleMode(hIn, mode | 0x0007u);
                    }
                }
            }
            catch { }
        }

        private static string ReadConsoleLineNative()
        {
            try
            {
                IntPtr hIn = GetStdHandle(-10);
                uint mode = 0;
                if (hIn != IntPtr.Zero && hIn != new IntPtr(-1) && GetConsoleMode(hIn, out mode))
                {
                    SetConsoleMode(hIn, mode | 0x0007u);
                    StringBuilder sb = new StringBuilder(512);
                    uint charsRead = 0;
                    if (ReadConsoleW(hIn, sb, 500, out charsRead, IntPtr.Zero) && charsRead > 0)
                    {
                        string s = sb.ToString(0, (int)charsRead);
                        return s.TrimEnd('\r', '\n');
                    }
                }
            }
            catch { }

            try
            {
                return Console.ReadLine();
            }
            catch
            {
                return "";
            }
        }

        private static string PromptInput(string promptText, string defaultVal)
        {
            InitUnicodeConsole();
            Console.ForegroundColor = ConsoleColor.White;
            Console.Write(promptText);
            Console.ResetColor();

            string line = ReadConsoleLineNative();
            if (line == null)
            {
                return defaultVal;
            }
            line = line.Trim();
            return string.IsNullOrEmpty(line) ? defaultVal : line;
        }

        private static bool PromptYesNo(string question, bool defaultYes)
        {
            string suffix = defaultYes ? " [Y/n]: " : " [y/N]: ";
            string ans = PromptInput(question + suffix, defaultYes ? "Y" : "N");
            if (ans.Equals("Y", StringComparison.OrdinalIgnoreCase) || ans.Equals("YES", StringComparison.OrdinalIgnoreCase))
                return true;
            if (ans.Equals("N", StringComparison.OrdinalIgnoreCase) || ans.Equals("NO", StringComparison.OrdinalIgnoreCase))
                return false;
            return defaultYes;
        }

        private static void WaitReturnToMenu()
        {
            Console.WriteLine();
            WriteColor("==============================================================================", ConsoleColor.Cyan);
            Console.Write("  按回车键 (Enter) 返回主菜单...");
            ReadConsoleLineNative();
        }

        private static void WriteColor(string text, ConsoleColor color)
        {
            ConsoleColor old = Console.ForegroundColor;
            Console.ForegroundColor = color;
            Console.WriteLine(text);
            Console.ForegroundColor = old;
        }

        private static void WriteStageHeader(string title)
        {
            WriteColor("==============================================================================", ConsoleColor.Cyan);
            WriteColor(" " + title, ConsoleColor.Yellow);
            WriteColor("==============================================================================", ConsoleColor.Cyan);
        }

        private static void ResolveDirectories()
        {
            string exePath = Assembly.GetExecutingAssembly().Location;
            string exeDir = Path.GetDirectoryName(exePath);
            if (string.IsNullOrEmpty(exeDir)) exeDir = Directory.GetCurrentDirectory();

            // 如果位于 Z-Install\src，则向上退一级到 Z-Install
            if (Path.GetFileName(exeDir).Equals("src", StringComparison.OrdinalIgnoreCase))
            {
                installDir = Directory.GetParent(exeDir).FullName;
            }
            else
            {
                installDir = exeDir;
            }

            DirectoryInfo parent = Directory.GetParent(installDir);
            projectRoot = (parent != null) ? parent.FullName : installDir;
            offlineDir = Path.Combine(installDir, "installers");
            reqFilePath = Path.Combine(installDir, "requirements.txt");
        }

        // =====================================================================
        // 主引导流程 (5 步闭环)
        // =====================================================================
        private static void RunGuidedInstallationFlow(bool stepByStep)
        {
            // 阶段 1: AutoHotkey v2
            Console.WriteLine();
            WriteStageHeader("【阶段 1/5】 检测并部署 AutoHotkey v2.0+ 全局环境");
            if (DetectAhkV2())
            {
                WriteColor("  [√] 已检测到 AutoHotkey v2 环境:", ConsoleColor.Green);
                Console.WriteLine("      路径: " + ahkExePath);
            }
            else
            {
                WriteColor("  [!] 当前系统未检测到 AutoHotkey v2.0+ 环境！", ConsoleColor.Yellow);
                bool doInstall = true;
                if (stepByStep)
                {
                    doInstall = PromptYesNo("  [?] 是否立即自动下载并安装 AutoHotkey v2.0+?", true);
                }
                if (doInstall)
                {
                    InstallAhkV2();
                }
                else
                {
                    Console.WriteLine("  [-] 已跳过 AutoHotkey v2 安装。");
                }
            }

            // 阶段 2: Python 3.11.9
            Console.WriteLine();
            WriteStageHeader("【阶段 2/5】 检测并部署 Python 3.11.9 全局环境与系统 PATH");
            RefreshSessionPath();
            if (!DetectPythonEnv() && !string.IsNullOrEmpty(pyUnregisteredDir))
            {
                WriteColor("  [!] 检测到本地已安装 Python: " + pyUnregisteredDir, ConsoleColor.Yellow);
                Console.WriteLine("      但尚未加入系统 PATH 环境变量，正在自动修复系统 PATH...");
                InjectPythonToUserPath(pyUnregisteredDir);
                RefreshSessionPath();
            }

            if (DetectPythonEnv())
            {
                WriteColor("  [√] 已检测到可用的全局 Python 环境:", ConsoleColor.Green);
                Console.WriteLine("      版本: " + pyVerStr);
                Console.WriteLine("      路径: " + pyExePath);
            }
            else
            {
                WriteColor("  [!] 当前系统未检测到可用的 Python 3.10+ 全局环境！", ConsoleColor.Yellow);
                bool doPy = true;
                if (stepByStep)
                {
                    doPy = PromptYesNo("  [?] 是否立即自动安装 Python 3.11.9 (自动勾选 PATH 与 Tkinter)?", true);
                }
                if (doPy)
                {
                    InstallPython311();
                    RefreshSessionPath();
                    DetectPythonEnv();
                }
                else
                {
                    Console.WriteLine("  [-] 已跳过 Python 安装。");
                }
            }

            // 阶段 3: Python 依赖库
            Console.WriteLine();
            WriteStageHeader("【阶段 3/5】 部署项目 Python 依赖池与 pywin32 底层自愈");
            if (!DetectPythonEnv())
            {
                WriteColor("  [×] 由于当前未就绪 Python 环境，无法执行 pip 依赖安装！", ConsoleColor.Red);
            }
            else
            {
                bool doPip = true;
                if (stepByStep)
                {
                    doPip = PromptYesNo("  [?] 是否开始安装 requirements.txt 全部 Python 依赖库并注册 pywin32?", true);
                }
                if (doPip)
                {
                    InstallPythonDependencies();
                }
                else
                {
                    Console.WriteLine("  [-] 已跳过 Python 依赖库安装。");
                }
            }

            // 阶段 4: 配置文件与 API Key
            Console.WriteLine();
            WriteStageHeader("【阶段 4/5】 初始化 AI 翻译模块配置文件与 DeepSeek API Key");
            InitConfigFiles(stepByStep);

            // 阶段 5: 闭环体检
            Console.WriteLine();
            WriteStageHeader("【阶段 5/5】 全模块闭环体检与外部协作工具扫描报告");
            RunFullDiagnostics();

            Console.WriteLine();
            WriteColor("  [完成] 全部引导部署流程执行完毕！", ConsoleColor.Green);
        }

        // =====================================================================
        // 环境检测与安装实现
        // =====================================================================
        private static void RefreshSessionPath()
        {
            try
            {
                string m = Environment.GetEnvironmentVariable("Path", EnvironmentVariableTarget.Machine) ?? "";
                string u = Environment.GetEnvironmentVariable("Path", EnvironmentVariableTarget.User) ?? "";
                Environment.SetEnvironmentVariable("Path", m + ";" + u, EnvironmentVariableTarget.Process);
            }
            catch { }
        }

        private static bool DetectAhkV2()
        {
            ahkExePath = "";
            string localAppData = Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData);
            string[] candidates = new string[]
            {
                @"C:\Program Files\AutoHotkey\v2\AutoHotkey64.exe",
                @"C:\Program Files\AutoHotkey\v2\AutoHotkey.exe",
                Path.Combine(localAppData, @"Programs\AutoHotkey\v2\AutoHotkey64.exe"),
                Path.Combine(localAppData, @"Programs\AutoHotkey\v2\AutoHotkey.exe")
            };
            foreach (string p in candidates)
            {
                if (File.Exists(p))
                {
                    ahkExePath = p;
                    return true;
                }
            }
            try
            {
                using (RegistryKey k = Registry.LocalMachine.OpenSubKey(@"SOFTWARE\AutoHotkey"))
                {
                    if (k != null)
                    {
                        object val = k.GetValue("InstallDir");
                        if (val != null)
                        {
                            string p = Path.Combine(val.ToString(), @"v2\AutoHotkey64.exe");
                            if (File.Exists(p))
                            {
                                ahkExePath = p;
                                return true;
                            }
                        }
                    }
                }
            }
            catch { }
            return false;
        }

        private static void InstallAhkV2()
        {
            if (!Directory.Exists(offlineDir)) Directory.CreateDirectory(offlineDir);
            string installer = Path.Combine(offlineDir, "ahk-v2.exe");

            if (File.Exists(installer) && new FileInfo(installer).Length > 1000000)
            {
                Console.WriteLine("  [*] 发现本地离线安装包: " + installer);
            }
            else
            {
                Console.WriteLine("  [*] 正在从官方源下载 AutoHotkey v2 安装包 (~3.7MB)...");
                RunDirectProcess("curl.exe", string.Format("-L -A \"Mozilla/5.0 (Windows NT 10.0; Win64; x64)\" -o \"{0}\" \"https://www.autohotkey.com/download/ahk-v2.exe\"", installer));
                if (!File.Exists(installer) || new FileInfo(installer).Length < 1000000)
                {
                    RunDirectProcess("curl.exe", string.Format("-L -A \"Mozilla/5.0 (Windows NT 10.0; Win64; x64)\" -o \"{0}\" \"https://github.com/AutoHotkey/AutoHotkey/releases/download/v2.0.19/AutoHotkey_2.0.19_setup.exe\"", installer));
                }
            }

            if (File.Exists(installer) && new FileInfo(installer).Length > 1000000)
            {
                Console.WriteLine("  [*] 正在静默安装 AutoHotkey v2.0+ 并关联 .ahk 脚本...");
                Process p = Process.Start(new ProcessStartInfo(installer, "/silent") { UseShellExecute = true });
                if (p != null) p.WaitForExit();

                if (DetectAhkV2())
                {
                    WriteColor("  [√] AutoHotkey v2 安装成功: " + ahkExePath, ConsoleColor.Green);
                }
                else
                {
                    Console.WriteLine("  [!] 正在调起 AutoHotkey 安装界面，请点击 Install 完成安装...");
                    Process p2 = Process.Start(new ProcessStartInfo(installer) { UseShellExecute = true });
                    if (p2 != null) p2.WaitForExit();
                    DetectAhkV2();
                }
            }
            else
            {
                Console.WriteLine("  [!] 尝试通过 winget 安装 AutoHotkey v2...");
                RunDirectProcess("winget", "install --id AutoHotkey.AutoHotkey -e --accept-source-agreements --accept-package-agreements");
                DetectAhkV2();
            }
        }

        private static bool DetectPythonEnv()
        {
            pyExePath = "";
            pyVerStr = "";
            pyUnregisteredDir = "";

            string outStr = RunCaptureCommand("python", "-c \"import sys; print(sys.executable + '|' + str(sys.version_info.major) + '.' + str(sys.version_info.minor) + '.' + str(sys.version_info.micro))\"");
            if (!string.IsNullOrEmpty(outStr) && outStr.Contains("|") && outStr.IndexOf("WindowsApps", StringComparison.OrdinalIgnoreCase) < 0)
            {
                string[] parts = outStr.Trim().Split('|');
                if (parts.Length >= 2 && File.Exists(parts[0]))
                {
                    pyExePath = parts[0];
                    pyVerStr = "Python " + parts[1];
                    return true;
                }
            }

            string localAppData = Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData);
            string[] unregDirs = new string[]
            {
                Path.Combine(localAppData, @"Programs\Python\Python311"),
                @"C:\Program Files\Python311",
                @"C:\Python311",
                Path.Combine(localAppData, @"Programs\Python\Python312"),
                @"C:\Program Files\Python312"
            };
            foreach (string d in unregDirs)
            {
                if (File.Exists(Path.Combine(d, "python.exe")))
                {
                    pyUnregisteredDir = d;
                    break;
                }
            }
            return false;
        }

        private static void InjectPythonToUserPath(string pyDir)
        {
            try
            {
                string scriptsDir = Path.Combine(pyDir, "Scripts");
                string curUserPath = Environment.GetEnvironmentVariable("Path", EnvironmentVariableTarget.User) ?? "";
                if (curUserPath.IndexOf(pyDir, StringComparison.OrdinalIgnoreCase) < 0)
                {
                    Environment.SetEnvironmentVariable("Path", pyDir + ";" + scriptsDir + ";" + curUserPath, EnvironmentVariableTarget.User);
                }
            }
            catch { }
        }

        private static void InstallPython311()
        {
            if (!Directory.Exists(offlineDir)) Directory.CreateDirectory(offlineDir);
            string installer = Path.Combine(offlineDir, "python-3.11.9-amd64.exe");

            if (File.Exists(installer) && new FileInfo(installer).Length > 15000000)
            {
                Console.WriteLine("  [*] 发现本地离线安装包: " + installer);
            }
            else
            {
                Console.WriteLine("  [*] 正在从国内高速镜像源下载 Python 3.11.9 安装包 (~25MB)...");
                RunDirectProcess("curl.exe", string.Format("-L -A \"Mozilla/5.0 (Windows NT 10.0; Win64; x64)\" -o \"{0}\" \"https://registry.npmmirror.com/-/binary/python/3.11.9/python-3.11.9-amd64.exe\"", installer));
                if (!File.Exists(installer) || new FileInfo(installer).Length < 15000000)
                {
                    RunDirectProcess("curl.exe", string.Format("-L -A \"Mozilla/5.0 (Windows NT 10.0; Win64; x64)\" -o \"{0}\" \"https://repo.huaweicloud.com/python/3.11.9/python-3.11.9-amd64.exe\"", installer));
                }
            }

            if (File.Exists(installer) && new FileInfo(installer).Length > 15000000)
            {
                Console.WriteLine("  [*] 正在启动 Python 3.11.9 自动化部署...");
                Console.WriteLine("      已自动启用参数: PrependPath=1 (全局环境变量) + Include_tcltk=1 (内置 Tkinter)");
                Process p = Process.Start(new ProcessStartInfo(installer, "/passive InstallAllUsers=1 PrependPath=1 Include_tcltk=1 Include_pip=1 Include_test=0") { UseShellExecute = true });
                if (p != null) p.WaitForExit();
                WriteColor("  [√] Python 3.11.9 安装流程执行完毕！", ConsoleColor.Green);
            }
            else
            {
                Console.WriteLine("  [!] 尝试通过 winget 安装 Python 3.11...");
                RunDirectProcess("winget", "install --id Python.Python.3.11 -e --accept-source-agreements --accept-package-agreements");
            }
        }

        private static void InstallPythonDependencies()
        {
            Console.WriteLine("  [3.1] 正在升级基础构建链 (pip, setuptools, wheel)...");
            if (RunDirectProcess("python", "-m pip install --upgrade pip setuptools wheel -i https://pypi.tuna.tsinghua.edu.cn/simple --timeout 15") != 0)
            {
                RunDirectProcess("python", "-m pip install --upgrade pip setuptools wheel -i https://mirrors.aliyun.com/pypi/simple/ --timeout 20");
            }

            Console.WriteLine("  [3.2] 正在部署项目核心运行时保底依赖 (PyQt6, Flask, openai, pywin32, pillow, pystray 等)...");
            string coreCmd = "-m pip install \"pywin32>=306\" \"pillow>=10.0.0\" \"PyQt6>=6.7.0\" \"Flask>=3.0.0\" \"openai>=1.50.0\" pynput pyautogui keyboard pyperclip requests pystray customtkinter -i https://pypi.tuna.tsinghua.edu.cn/simple --timeout 25";
            if (RunDirectProcess("python", coreCmd) != 0)
            {
                WriteColor("  [!] 清华源部分超时，正在切换至阿里云镜像补齐核心包...", ConsoleColor.Yellow);
                RunDirectProcess("python", "-m pip install \"pywin32>=306\" \"pillow>=10.0.0\" \"PyQt6>=6.7.0\" \"Flask>=3.0.0\" \"openai>=1.50.0\" pynput pyautogui keyboard pyperclip requests pystray customtkinter -i https://mirrors.aliyun.com/pypi/simple/");
            }

            Console.WriteLine("  [3.3] 正在对齐 pydantic 数据验证核心...");
            if (RunDirectProcess("python", "-m pip install --upgrade --force-reinstall pydantic==2.13.4 pydantic-core==2.46.4 -i https://pypi.tuna.tsinghua.edu.cn/simple") != 0)
            {
                RunDirectProcess("python", "-m pip install --upgrade \"pydantic>=2.7.0\" -i https://pypi.tuna.tsinghua.edu.cn/simple");
            }

            Console.WriteLine("  [3.4] 正在校验并自愈 pywin32 底层 COM 与系统 DLL...");
            string w32 = RunCaptureCommand("python", "-c \"import win32api, win32clipboard, win32com.client; print('OK')\"");
            if (w32 == null || !w32.Contains("OK"))
            {
                WriteColor("        [!] 检测到 pywin32 未完成系统 DLL 注册，正在自动修复...", ConsoleColor.Yellow);
                RunDirectProcess("python", "-c \"import os, sys, shutil; p=os.path.join(sys.prefix, 'Lib', 'site-packages', 'pywin32_system32'); [shutil.copy(os.path.join(p, f), os.path.join(sys.prefix, f)) for f in os.listdir(p)] if os.path.exists(p) else None\"");
                WriteColor("        [√] pywin32 DLL 自愈完成。", ConsoleColor.Green);
            }
            else
            {
                WriteColor("        [√] pywin32 底层 COM 及剪贴板 DLL 状态正常。", ConsoleColor.Green);
            }

            if (File.Exists(reqFilePath))
            {
                Console.WriteLine("  [3.5] 正在安装 Z-Install\\requirements.txt 全量扩展依赖池...");
                if (RunDirectProcess("python", "-m pip install -r \"" + reqFilePath + "\" -i https://pypi.tuna.tsinghua.edu.cn/simple") != 0)
                {
                    WriteColor("        [!] 正在使用阿里云镜像源重试未完成的扩展包...", ConsoleColor.Yellow);
                    RunDirectProcess("python", "-m pip install -r \"" + reqFilePath + "\" -i https://mirrors.aliyun.com/pypi/simple/");
                }
            }

            // 某些子进程可能会重置控制台代码页，重新加固一次 Unicode 控制台字体与编码
            InitUnicodeConsole();
        }

        private static void InitConfigFiles(bool askEvenIfConfigured)
        {
            string[] mods = new string[] { "replace", "translator-cn", "translator-en" };
            foreach (string m in mods)
            {
                string cfgDir = Path.Combine(projectRoot, @"English-Learning\translator\" + m + @"\config");
                if (!Directory.Exists(cfgDir)) continue;

                string cfgJson = Path.Combine(cfgDir, "config.json");
                string cfgEx = Path.Combine(cfgDir, "config.example.json");
                string secJson = Path.Combine(cfgDir, "secrets.json");
                string secEx = Path.Combine(cfgDir, "secrets.example.json");

                if (!File.Exists(cfgJson) && File.Exists(cfgEx))
                {
                    try
                    {
                        File.Copy(cfgEx, cfgJson, true);
                        WriteColor("  [√] 已初始化默认配置: English-Learning\\translator\\" + m + "\\config\\config.json", ConsoleColor.Green);
                    }
                    catch { }
                }
                if (!File.Exists(secJson) && File.Exists(secEx))
                {
                    try
                    {
                        File.Copy(secEx, secJson, true);
                        WriteColor("  [√] 已生成密钥模板: English-Learning\\translator\\" + m + "\\config\\secrets.json", ConsoleColor.Green);
                    }
                    catch { }
                }
            }

            string checkSec = Path.Combine(projectRoot, @"English-Learning\translator\replace\config\secrets.json");
            bool hasValidKey = false;
            if (File.Exists(checkSec))
            {
                try
                {
                    string raw = File.ReadAllText(checkSec, Encoding.UTF8);
                    hasValidKey = (raw.IndexOf("YOUR_DEEPSEEK_API_KEY_HERE", StringComparison.OrdinalIgnoreCase) < 0 && raw.Contains("sk-"));
                }
                catch { }
            }

            if (hasValidKey && !askEvenIfConfigured)
            {
                WriteColor("  [√] 翻译模块 secrets.json 已包含有效 DeepSeek API Key 配置。", ConsoleColor.Green);
                return;
            }

            if (hasValidKey)
            {
                WriteColor("  [√] 当前已配置有效的 DeepSeek API Key。", ConsoleColor.Green);
                if (!PromptYesNo("  [?] 是否需要重新输入并更新 DeepSeek API Key?", false))
                {
                    return;
                }
            }
            else
            {
                WriteColor("  [*] 检测到翻译模块尚未配置有效的 DeepSeek API Key。", ConsoleColor.Yellow);
            }

            string userKey = PromptInput("  [?] 请输入您的 DeepSeek API Key (以 sk- 开头，直接回车可跳过): ", "");
            if (!string.IsNullOrEmpty(userKey))
            {
                foreach (string m in mods)
                {
                    string secJson = Path.Combine(projectRoot, @"English-Learning\translator\" + m + @"\config\secrets.json");
                    try
                    {
                        string escaped = userKey.Replace("\\", "\\\\").Replace("\"", "\\\"");
                        File.WriteAllText(secJson, "{\r\n  \"api_key\": \"" + escaped + "\"\r\n}\r\n", new UTF8Encoding(false));
                    }
                    catch { }
                }
                WriteColor("  [√] DeepSeek API Key 已成功同步写入 replace / translator-cn / translator-en 三个模块！", ConsoleColor.Green);
            }
            else
            {
                Console.WriteLine("  [-] 已跳过 API Key 填写 (后续可随时在托盘设置或 secrets.json 中填入)。");
            }
        }

        private static void PreDownloadOfflinePackages()
        {
            Console.WriteLine();
            WriteStageHeader("正在预下载离线安装包至: " + offlineDir);
            if (!Directory.Exists(offlineDir)) Directory.CreateDirectory(offlineDir);

            string ahkDest = Path.Combine(offlineDir, "ahk-v2.exe");
            Console.WriteLine("  [1/2] 正在下载 AutoHotkey v2 官方安装包 (~3.7MB)...");
            RunDirectProcess("curl.exe", string.Format("-L -A \"Mozilla/5.0 (Windows NT 10.0; Win64; x64)\" -o \"{0}\" \"https://www.autohotkey.com/download/ahk-v2.exe\"", ahkDest));

            string pyDest = Path.Combine(offlineDir, "python-3.11.9-amd64.exe");
            Console.WriteLine("  [2/2] 正在下载 Python 3.11.9 官方安装包 (~25MB)...");
            RunDirectProcess("curl.exe", string.Format("-L -A \"Mozilla/5.0 (Windows NT 10.0; Win64; x64)\" -o \"{0}\" \"https://registry.npmmirror.com/-/binary/python/3.11.9/python-3.11.9-amd64.exe\"", pyDest));

            WriteColor("  [√] 离线安装包更新完毕！", ConsoleColor.Green);
        }

        private static void RunFullDiagnostics()
        {
            InitUnicodeConsole();
            WriteColor("  --- [A] 核心运行时环境检验 ---", ConsoleColor.Cyan);
            if (DetectAhkV2())
                WriteColor("   [+] [PASS] AutoHotkey v2.0+      : " + ahkExePath, ConsoleColor.Green);
            else
                WriteColor("   [×] [FAIL] AutoHotkey v2.0+      : 未安装", ConsoleColor.Red);

            RefreshSessionPath();
            if (DetectPythonEnv())
            {
                WriteColor("   [+] [PASS] Python 全局解释器     : " + pyVerStr + " (" + pyExePath + ")", ConsoleColor.Green);
                string pyDir = Path.GetDirectoryName(pyExePath);
                if (File.Exists(Path.Combine(pyDir, "pythonw.exe")))
                    WriteColor("   [+] [PASS] pythonw 静默解释器    : PATH 调用正常", ConsoleColor.Green);
                else
                    WriteColor("   [×] [FAIL] pythonw 静默解释器    : 未找到", ConsoleColor.Red);
            }
            else
            {
                WriteColor("   [×] [FAIL] Python 全局解释器     : 未安装或未加入 PATH", ConsoleColor.Red);
            }

            if (!string.IsNullOrEmpty(pyExePath))
            {
                Console.WriteLine();
                WriteColor("  --- [B] Python 关键依赖模块隔离导入检验 ---", ConsoleColor.Cyan);
                CheckPyModule("GUI 内置基础库        : tkinter", "import tkinter");
                CheckPyModule("现代桌面微服务 UI     : PyQt6", "import PyQt6.QtWidgets");
                CheckPyModule("图像与图标渲染引擎    : Pillow", "import PIL");
                CheckPyModule("Windows COM 与剪贴板  : pywin32", "import win32com.client, win32clipboard");
                CheckPyModule("数据结构校验核心      : pydantic", "import pydantic");
                CheckPyModule("微服务与 AI 翻译核心  : Flask / requests / openai / pystray", "import flask, requests, openai, pystray");
                CheckPyModule("键鼠自动化监听库      : keyboard / pynput", "import keyboard, pynput");
            }

            Console.WriteLine();
            WriteColor("  --- [C] 外部协作软件探测 (非强制，按需安装) ---", ConsoleColor.Cyan);
            string pf = Environment.GetFolderPath(Environment.SpecialFolder.ProgramFiles);
            string pf86 = Environment.GetFolderPath(Environment.SpecialFolder.ProgramFilesX86);
            string localApp = Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData);

            CheckExternalApp("Google Chrome (PWA/AI投递核心)", new string[] {
                Path.Combine(pf, @"Google\Chrome\Application\chrome.exe"),
                Path.Combine(localApp, @"Google\Chrome\Application\chrome.exe")
            });
            CheckExternalApp("Microsoft Edge (备用浏览器)", new string[] {
                Path.Combine(pf86, @"Microsoft\Edge\Application\msedge.exe"),
                Path.Combine(pf, @"Microsoft\Edge\Application\msedge.exe")
            });
            CheckExternalApp("Everything (本地极速文件搜索)", new string[] {
                Path.Combine(pf, @"Everything\Everything.exe"),
                Path.Combine(pf86, @"Everything\Everything.exe")
            });
            CheckExternalApp("MarkText (划词自动摘抄编辑器)", new string[] {
                Path.Combine(localApp, @"Programs\marktext\MarkText.exe"),
                Path.Combine(pf, @"MarkText\MarkText.exe")
            });
            CheckExternalApp("CopyQ (剪贴板历史管理器)", new string[] {
                Path.Combine(pf, @"CopyQ\copyq.exe"),
                Path.Combine(localApp, @"Programs\CopyQ\copyq.exe")
            });
        }

        private static void CheckPyModule(string label, string importStmt)
        {
            string res = RunCaptureCommand("python", "-c \"" + importStmt + "; print('PASS_OK')\"");
            if (res != null && res.Contains("PASS_OK"))
            {
                WriteColor("   [+] [PASS] " + label, ConsoleColor.Green);
            }
            else
            {
                WriteColor("   [×] [FAIL] " + label + " (缺失或异常)", ConsoleColor.Red);
            }
        }

        private static void CheckExternalApp(string name, string[] paths)
        {
            bool found = false;
            foreach (string p in paths)
            {
                if (File.Exists(p)) { found = true; break; }
            }
            if (found)
                WriteColor("   [√] 已安装 : " + name, ConsoleColor.Green);
            else
                WriteColor("   [-] 未检出 : " + name, ConsoleColor.DarkYellow);
        }

        private static int RunDirectProcess(string fileName, string args)
        {
            try
            {
                ProcessStartInfo psi = new ProcessStartInfo();
                psi.FileName = fileName;
                psi.Arguments = args;
                psi.WorkingDirectory = installDir;
                psi.UseShellExecute = false;
                using (Process p = Process.Start(psi))
                {
                    p.WaitForExit();
                    return p.ExitCode;
                }
            }
            catch (Exception ex)
            {
                WriteColor("  [!] 启动命令异常 (" + fileName + "): " + ex.Message, ConsoleColor.Red);
                return -1;
            }
        }

        private static string RunCaptureCommand(string fileName, string args)
        {
            try
            {
                ProcessStartInfo psi = new ProcessStartInfo();
                psi.FileName = fileName;
                psi.Arguments = args;
                psi.WorkingDirectory = installDir;
                psi.UseShellExecute = false;
                psi.RedirectStandardOutput = true;
                psi.RedirectStandardError = true;
                psi.CreateNoWindow = true;
                psi.StandardOutputEncoding = Encoding.UTF8;
                using (Process p = Process.Start(psi))
                {
                    string output = p.StandardOutput.ReadToEnd();
                    p.WaitForExit(5000);
                    if (p.ExitCode == 0) return output;
                }
            }
            catch { }
            return null;
        }
    }
}
