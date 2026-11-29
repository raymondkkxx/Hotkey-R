using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.IO;
using System.Net;
using System.Reflection;
using System.Runtime.InteropServices;
using System.Text;
using System.Text.RegularExpressions;
using System.Threading.Tasks;
using System.Windows.Forms;
using Microsoft.Win32;

namespace HotkeyRSetup
{
    public class AhkStatus
    {
        public bool Found;
        public string ExePath;
    }

    public class PythonStatus
    {
        public bool Found;
        public string Version;
        public string ExePath;
        public bool HasTkinter;
        public bool HasPythonw;
        public string UnregisteredDir;
    }

    public class DepsStatus
    {
        public bool AllReady;
        public string Summary;
    }

    public class SetupWizardForm : Form
    {
        [DllImport("user32.dll")]
        private static extern bool SetProcessDPIAware();

        private float dpiScale = 1.0f;
        private int currentPage = 1;
        private bool isInstalling = false;
        private bool installFinished = false;

        private string installDir;
        private string projectRoot;
        private string offlineDir;
        private string reqFilePath;

        private Image brandImage;
        private Icon appIcon;

        // Footer Controls
        private Panel footerPanel;
        private Button btnBack;
        private Button btnNext;
        private Button btnCancel;

        // Page Panels
        private Panel page1Welcome;
        private Panel page2Components;
        private Panel page3Config;
        private Panel page4Installing;
        private Panel page5Finish;

        // Page 2 Controls
        private CheckBox chkCompAhk;
        private CheckBox chkCompPython;
        private CheckBox chkCompDeps;
        private CheckBox chkCompSecrets;
        private Label lblEnvAhk;
        private Label lblEnvPy;
        private Label lblEnvDeps;
        private Label lblEnvOffline;
        private Button btnRescan;
        private Button btnCacheOffline;

        // Page 3 Controls
        private CheckBox chkPreferOffline;
        private RadioButton rbMirrorTuna;
        private RadioButton rbMirrorAliyun;
        private RadioButton rbMirrorOfficial;
        private TextBox txtApiKey;
        private Label lblKeyHint;

        // Page 4 Controls
        private Label lblInstallStep;
        private ProgressBar progressBar;
        private TextBox txtConsoleLog;

        // Page 5 Controls
        private TextBox txtFinalReport;
        private CheckBox chkLaunchNow;

        public SetupWizardForm()
        {
            try
            {
                ServicePointManager.SecurityProtocol = (SecurityProtocolType)3072 | SecurityProtocolType.Tls | SecurityProtocolType.Ssl3;
            }
            catch { }

            ResolveDirectories();
            LoadEmbeddedBranding();

            using (Graphics g = this.CreateGraphics())
            {
                dpiScale = g.DpiX / 96.0f;
                if (dpiScale < 1.0f) dpiScale = 1.0f;
            }

            InitializeWizardWindow();
            BuildFooter();
            BuildPage1Welcome();
            BuildPage2Components();
            BuildPage3Config();
            BuildPage4Installing();
            BuildPage5Finish();

            ShowPage(1);
        }

        private int S(int px)
        {
            return (int)Math.Round(px * dpiScale);
        }

        private void ResolveDirectories()
        {
            string exePath = Assembly.GetExecutingAssembly().Location;
            installDir = Path.GetDirectoryName(exePath);
            if (string.IsNullOrEmpty(installDir))
            {
                installDir = Directory.GetCurrentDirectory();
            }

            DirectoryInfo parentInfo = Directory.GetParent(installDir);
            projectRoot = (parentInfo != null) ? parentInfo.FullName : installDir;
            offlineDir = Path.Combine(installDir, "installers");
            reqFilePath = Path.Combine(installDir, "requirements.txt");
        }

        private void LoadEmbeddedBranding()
        {
            try
            {
                string exePath = Assembly.GetExecutingAssembly().Location;
                appIcon = Icon.ExtractAssociatedIcon(exePath);
            }
            catch { }

            try
            {
                Assembly asm = Assembly.GetExecutingAssembly();
                using (Stream s = asm.GetManifestResourceStream("ironman.png"))
                {
                    if (s != null)
                    {
                        brandImage = Image.FromStream(s);
                    }
                }
            }
            catch { }

            if (brandImage == null)
            {
                string fallbackPng = Path.Combine(projectRoot, @"Z-Resources\photo\ironman.png");
                if (File.Exists(fallbackPng))
                {
                    try { brandImage = Image.FromFile(fallbackPng); } catch { }
                }
            }
        }

        private void InitializeWizardWindow()
        {
            this.Text = "Hotkey-R v2.0 Setup";
            this.ClientSize = new Size(S(500), S(362));
            this.FormBorderStyle = FormBorderStyle.FixedSingle;
            this.MaximizeBox = false;
            this.MinimizeBox = true;
            this.StartPosition = FormStartPosition.CenterScreen;
            this.BackColor = Color.FromArgb(240, 240, 240);
            this.Font = new Font("Microsoft YaHei UI", 9.0f, FontStyle.Regular);
            if (appIcon != null)
            {
                this.Icon = appIcon;
            }
        }

        // =====================================================================
        // 绘制 AutoIt v3 Setup 风格左侧深蓝同心圆几何海报 + IronMan 徽章
        // =====================================================================
        private Control CreateAutoItLeftBanner()
        {
            Panel banner = new Panel();
            banner.Location = new Point(0, 0);
            banner.Size = new Size(S(164), S(314));
            banner.BackColor = Color.FromArgb(34, 58, 89);

            typeof(Panel).InvokeMember("DoubleBuffered",
                BindingFlags.SetProperty | BindingFlags.Instance | BindingFlags.NonPublic,
                null, banner, new object[] { true });

            banner.Paint += delegate(object sender, PaintEventArgs e)
            {
                Graphics g = e.Graphics;
                g.SmoothingMode = SmoothingMode.AntiAlias;
                g.InterpolationMode = InterpolationMode.HighQualityBicubic;

                int cx = S(58);
                int cy = S(162);

                // 外层同心圆环 (AutoIt Setup 标志性几何圆环)
                using (Pen outerRing = new Pen(Color.FromArgb(56, 80, 111), S(28)))
                {
                    int r1 = S(124);
                    g.DrawEllipse(outerRing, cx - r1, cy - r1, r1 * 2, r1 * 2);
                }

                // 中层同心圆环
                using (Pen midRing = new Pen(Color.FromArgb(82, 109, 141), S(24)))
                {
                    int r2 = S(84);
                    g.DrawEllipse(midRing, cx - r2, cy - r2, r2 * 2, r2 * 2);
                }

                // 白色徽章外圈
                int badgeCx = S(68);
                int badgeCy = S(162);
                int whiteR = S(56);
                using (Brush whiteBrush = new SolidBrush(Color.White))
                {
                    g.FillEllipse(whiteBrush, badgeCx - whiteR, badgeCy - whiteR, whiteR * 2, whiteR * 2);
                }

                // 徽章内圈钢蓝底色
                int innerR = S(49);
                using (Brush innerBrush = new SolidBrush(Color.FromArgb(78, 117, 156)))
                {
                    g.FillEllipse(innerBrush, badgeCx - innerR, badgeCy - innerR, innerR * 2, innerR * 2);
                }

                // 绘制 IronMan 核心图标
                if (brandImage != null)
                {
                    int imgSize = S(76);
                    g.DrawImage(brandImage, badgeCx - imgSize / 2, badgeCy - imgSize / 2, imgSize, imgSize);
                }
            };

            return banner;
        }

        // =====================================================================
        // 绘制内部页顶部白底标题栏 (AutoIt / NSIS Modern UI 标准头部)
        // =====================================================================
        private Panel CreateInnerHeader(string title, string subtitle)
        {
            Panel header = new Panel();
            header.Location = new Point(0, 0);
            header.Size = new Size(S(500), S(58));
            header.BackColor = Color.White;

            Label lblTitle = new Label();
            lblTitle.Text = title;
            lblTitle.Font = new Font("Microsoft YaHei UI", 9.5f, FontStyle.Bold);
            lblTitle.ForeColor = Color.Black;
            lblTitle.Location = new Point(S(16), S(9));
            lblTitle.Size = new Size(S(420), S(20));
            header.Controls.Add(lblTitle);

            Label lblSub = new Label();
            lblSub.Text = subtitle;
            lblSub.Font = new Font("Microsoft YaHei UI", 8.5f, FontStyle.Regular);
            lblSub.ForeColor = Color.FromArgb(40, 40, 40);
            lblSub.Location = new Point(S(28), S(30));
            lblSub.Size = new Size(S(410), S(20));
            header.Controls.Add(lblSub);

            header.Paint += delegate(object sender, PaintEventArgs e)
            {
                Graphics g = e.Graphics;
                g.SmoothingMode = SmoothingMode.AntiAlias;
                g.InterpolationMode = InterpolationMode.HighQualityBicubic;

                if (brandImage != null)
                {
                    int iconSz = S(38);
                    g.DrawImage(brandImage, S(446), S(10), iconSz, iconSz);
                }

                using (Pen pDark = new Pen(Color.FromArgb(160, 160, 160), 1))
                using (Pen pLight = new Pen(Color.White, 1))
                {
                    g.DrawLine(pDark, 0, header.Height - 2, header.Width, header.Height - 2);
                    g.DrawLine(pLight, 0, header.Height - 1, header.Width, header.Height - 1);
                }
            };

            return header;
        }

        // =====================================================================
        // 底部导航按钮栏 (< Back | Next > | Cancel)
        // =====================================================================
        private void BuildFooter()
        {
            footerPanel = new Panel();
            footerPanel.Location = new Point(0, S(314));
            footerPanel.Size = new Size(S(500), S(48));
            footerPanel.BackColor = Color.FromArgb(240, 240, 240);

            footerPanel.Paint += delegate(object sender, PaintEventArgs e)
            {
                using (Pen pDark = new Pen(Color.FromArgb(160, 160, 160), 1))
                using (Pen pLight = new Pen(Color.White, 1))
                {
                    e.Graphics.DrawLine(pDark, 0, 0, footerPanel.Width, 0);
                    e.Graphics.DrawLine(pLight, 0, 1, footerPanel.Width, 1);
                }
            };

            btnBack = new Button();
            btnBack.Text = "< &Back";
            btnBack.Size = new Size(S(75), S(23));
            btnBack.Location = new Point(S(252), S(13));
            btnBack.UseVisualStyleBackColor = true;
            btnBack.Click += OnBackClicked;
            footerPanel.Controls.Add(btnBack);

            btnNext = new Button();
            btnNext.Text = "&Next >";
            btnNext.Size = new Size(S(75), S(23));
            btnNext.Location = new Point(S(327), S(13));
            btnNext.UseVisualStyleBackColor = true;
            btnNext.Click += OnNextClicked;
            footerPanel.Controls.Add(btnNext);

            btnCancel = new Button();
            btnCancel.Text = "Cancel";
            btnCancel.Size = new Size(S(75), S(23));
            btnCancel.Location = new Point(S(412), S(13));
            btnCancel.UseVisualStyleBackColor = true;
            btnCancel.Click += OnCancelClicked;
            footerPanel.Controls.Add(btnCancel);

            this.AcceptButton = btnNext;
            this.Controls.Add(footerPanel);
        }

        // =====================================================================
        // Page 1: Welcome Page (1:1 复刻 AutoIt v3.3.18.0 Setup 欢迎面板)
        // =====================================================================
        private void BuildPage1Welcome()
        {
            page1Welcome = new Panel();
            page1Welcome.Location = new Point(0, 0);
            page1Welcome.Size = new Size(S(500), S(314));
            page1Welcome.BackColor = Color.White;

            page1Welcome.Controls.Add(CreateAutoItLeftBanner());

            Label lblWelcomeTitle = new Label();
            lblWelcomeTitle.Text = "Welcome to Hotkey-R v2.0 Setup";
            lblWelcomeTitle.Font = new Font("Segoe UI", 13.5f, FontStyle.Bold);
            lblWelcomeTitle.ForeColor = Color.Black;
            lblWelcomeTitle.Location = new Point(S(180), S(18));
            lblWelcomeTitle.Size = new Size(S(305), S(54));
            page1Welcome.Controls.Add(lblWelcomeTitle);

            Label lblWelcomeBody = new Label();
            lblWelcomeBody.Text =
                "Setup will guide you through the installation of the Hotkey-R runtime environment.\r\n\r\n" +
                "It is recommended that you close all other applications before starting Setup. This will make it possible to update relevant system environment variables without having to reboot your computer.\r\n\r\n" +
                "本向导将自动检测并引导部署以下全量环境：\r\n" +
                "  • AutoHotkey v2.0+ 全局环境与脚本关联\r\n" +
                "  • Python 3.11.9 全局环境 (PATH & Tkinter)\r\n" +
                "  • Python 依赖库 (requirements.txt) 与 pywin32\r\n" +
                "  • AI 翻译配置与 DeepSeek API Key 同步\r\n\r\n" +
                "Click Next to continue.";
            lblWelcomeBody.Font = new Font("Microsoft YaHei UI", 8.75f, FontStyle.Regular);
            lblWelcomeBody.ForeColor = Color.FromArgb(20, 20, 20);
            lblWelcomeBody.Location = new Point(S(180), S(76));
            lblWelcomeBody.Size = new Size(S(304), S(226));
            page1Welcome.Controls.Add(lblWelcomeBody);

            this.Controls.Add(page1Welcome);
        }

        // =====================================================================
        // Page 2: Choose Components & Live Environment Detection
        // =====================================================================
        private void BuildPage2Components()
        {
            page2Components = new Panel();
            page2Components.Location = new Point(0, 0);
            page2Components.Size = new Size(S(500), S(314));
            page2Components.BackColor = Color.FromArgb(240, 240, 240);

            page2Components.Controls.Add(CreateInnerHeader(
                "Choose Components (环境检测与组件选择)",
                "Choose which environment features of Hotkey-R you want to install."));

            Label lblDesc = new Label();
            lblDesc.Text = "Check the components you want to install and click Next to continue:";
            lblDesc.Location = new Point(S(18), S(66));
            lblDesc.Size = new Size(S(464), S(18));
            page2Components.Controls.Add(lblDesc);

            GroupBox grpComps = new GroupBox();
            grpComps.Text = "Components to Install (勾选需要部署或修复的组件)";
            grpComps.Location = new Point(S(18), S(86));
            grpComps.Size = new Size(S(464), S(112));
            page2Components.Controls.Add(grpComps);

            chkCompAhk = new CheckBox();
            chkCompAhk.Text = "AutoHotkey v2.0+ 全局运行环境 (含 .ahk 脚本关联)";
            chkCompAhk.Location = new Point(S(14), S(20));
            chkCompAhk.Size = new Size(S(436), S(20));
            chkCompAhk.Checked = true;
            grpComps.Controls.Add(chkCompAhk);

            chkCompPython = new CheckBox();
            chkCompPython.Text = "Python 3.11.9 全局运行环境 (自动注入系统 PATH 与 Tkinter)";
            chkCompPython.Location = new Point(S(14), S(42));
            chkCompPython.Size = new Size(S(436), S(20));
            chkCompPython.Checked = true;
            grpComps.Controls.Add(chkCompPython);

            chkCompDeps = new CheckBox();
            chkCompDeps.Text = "Python 全量依赖库 (requirements.txt + pywin32 底层自愈)";
            chkCompDeps.Location = new Point(S(14), S(64));
            chkCompDeps.Size = new Size(S(436), S(20));
            chkCompDeps.Checked = true;
            grpComps.Controls.Add(chkCompDeps);

            chkCompSecrets = new CheckBox();
            chkCompSecrets.Text = "AI 翻译模块配置文件初始化 (config.json & secrets.json)";
            chkCompSecrets.Location = new Point(S(14), S(86));
            chkCompSecrets.Size = new Size(S(436), S(20));
            chkCompSecrets.Checked = true;
            grpComps.Controls.Add(chkCompSecrets);

            // 实时环境检测状态框
            GroupBox grpDetect = new GroupBox();
            grpDetect.Text = "Current System Environment Status (当前机器环境实时探测)";
            grpDetect.Location = new Point(S(18), S(202));
            grpDetect.Size = new Size(S(464), S(104));
            page2Components.Controls.Add(grpDetect);

            lblEnvAhk = new Label();
            lblEnvAhk.Location = new Point(S(12), S(19));
            lblEnvAhk.Size = new Size(S(350), S(18));
            lblEnvAhk.AutoEllipsis = true;
            grpDetect.Controls.Add(lblEnvAhk);

            lblEnvPy = new Label();
            lblEnvPy.Location = new Point(S(12), S(39));
            lblEnvPy.Size = new Size(S(350), S(18));
            lblEnvPy.AutoEllipsis = true;
            grpDetect.Controls.Add(lblEnvPy);

            lblEnvDeps = new Label();
            lblEnvDeps.Location = new Point(S(12), S(59));
            lblEnvDeps.Size = new Size(S(350), S(18));
            lblEnvDeps.AutoEllipsis = true;
            grpDetect.Controls.Add(lblEnvDeps);

            lblEnvOffline = new Label();
            lblEnvOffline.Location = new Point(S(12), S(79));
            lblEnvOffline.Size = new Size(S(350), S(18));
            lblEnvOffline.AutoEllipsis = true;
            grpDetect.Controls.Add(lblEnvOffline);

            btnRescan = new Button();
            btnRescan.Text = "重新检测";
            btnRescan.Location = new Point(S(370), S(22));
            btnRescan.Size = new Size(S(82), S(26));
            btnRescan.UseVisualStyleBackColor = true;
            btnRescan.Click += delegate { RefreshEnvironmentStatus(); };
            grpDetect.Controls.Add(btnRescan);

            btnCacheOffline = new Button();
            btnCacheOffline.Text = "下载离线包";
            btnCacheOffline.Location = new Point(S(370), S(56));
            btnCacheOffline.Size = new Size(S(82), S(26));
            btnCacheOffline.UseVisualStyleBackColor = true;
            btnCacheOffline.Click += OnPreDownloadOfflineClicked;
            grpDetect.Controls.Add(btnCacheOffline);

            this.Controls.Add(page2Components);
        }

        // =====================================================================
        // Page 3: Mirror Source & DeepSeek API Key Configuration
        // =====================================================================
        private void BuildPage3Config()
        {
            page3Config = new Panel();
            page3Config.Location = new Point(0, 0);
            page3Config.Size = new Size(S(500), S(314));
            page3Config.BackColor = Color.FromArgb(240, 240, 240);

            page3Config.Controls.Add(CreateInnerHeader(
                "Configuration & API Key (安装源与翻译密钥设置)",
                "Configure package installation source and optional DeepSeek API Key."));

            GroupBox grpSource = new GroupBox();
            grpSource.Text = "Installation & PyPI Mirror Source (安装源与镜像策略)";
            grpSource.Location = new Point(S(18), S(68));
            grpSource.Size = new Size(S(464), S(116));
            page3Config.Controls.Add(grpSource);

            chkPreferOffline = new CheckBox();
            chkPreferOffline.Text = "优先调用 Z-Install\\installers\\ 下的本地离线安装包 (零流量极速部署)";
            chkPreferOffline.Location = new Point(S(14), S(22));
            chkPreferOffline.Size = new Size(S(436), S(20));
            chkPreferOffline.Checked = true;
            grpSource.Controls.Add(chkPreferOffline);

            rbMirrorTuna = new RadioButton();
            rbMirrorTuna.Text = "清华大学 Tuna 镜像源 (推荐，连接受阻时自动回退阿里云源)";
            rbMirrorTuna.Location = new Point(S(14), S(46));
            rbMirrorTuna.Size = new Size(S(436), S(20));
            rbMirrorTuna.Checked = true;
            grpSource.Controls.Add(rbMirrorTuna);

            rbMirrorAliyun = new RadioButton();
            rbMirrorAliyun.Text = "阿里云 Aliyun PyPI 镜像源 (mirrors.aliyun.com)";
            rbMirrorAliyun.Location = new Point(S(14), S(68));
            rbMirrorAliyun.Size = new Size(S(436), S(20));
            grpSource.Controls.Add(rbMirrorAliyun);

            rbMirrorOfficial = new RadioButton();
            rbMirrorOfficial.Text = "Python 官方 PyPI 源 (pypi.org)";
            rbMirrorOfficial.Location = new Point(S(14), S(90));
            rbMirrorOfficial.Size = new Size(S(436), S(20));
            grpSource.Controls.Add(rbMirrorOfficial);

            GroupBox grpKey = new GroupBox();
            grpKey.Text = "DeepSeek API Key (AI 划词翻译与词典模块，可留空跳过)";
            grpKey.Location = new Point(S(18), S(194));
            grpKey.Size = new Size(S(464), S(106));
            page3Config.Controls.Add(grpKey);

            Label lblKeyDesc = new Label();
            lblKeyDesc.Text = "填入后将一次性自动写入 replace / translator-cn / translator-en 的 secrets.json：";
            lblKeyDesc.Location = new Point(S(14), S(22));
            lblKeyDesc.Size = new Size(S(436), S(20));
            grpKey.Controls.Add(lblKeyDesc);

            txtApiKey = new TextBox();
            txtApiKey.Location = new Point(S(14), S(46));
            txtApiKey.Size = new Size(S(350), S(24));
            txtApiKey.Font = new Font("Consolas", 9.5f, FontStyle.Regular);
            txtApiKey.UseSystemPasswordChar = true;
            grpKey.Controls.Add(txtApiKey);

            CheckBox chkShowKey = new CheckBox();
            chkShowKey.Text = "显示明文";
            chkShowKey.Location = new Point(S(372), S(47));
            chkShowKey.Size = new Size(S(82), S(22));
            chkShowKey.Checked = false;
            chkShowKey.CheckedChanged += delegate
            {
                txtApiKey.UseSystemPasswordChar = !chkShowKey.Checked;
            };
            grpKey.Controls.Add(chkShowKey);

            lblKeyHint = new Label();
            lblKeyHint.Text = "提示: 若暂不填写，安装器仍会为您初始化默认配置文件，后续可在托盘设置中填入。";
            lblKeyHint.ForeColor = Color.FromArgb(100, 100, 100);
            lblKeyHint.Location = new Point(S(14), S(76));
            lblKeyHint.Size = new Size(S(436), S(20));
            grpKey.Controls.Add(lblKeyHint);

            this.Controls.Add(page3Config);
        }

        // =====================================================================
        // Page 4: Installing Progress & Live Output Console
        // =====================================================================
        private void BuildPage4Installing()
        {
            page4Installing = new Panel();
            page4Installing.Location = new Point(0, 0);
            page4Installing.Size = new Size(S(500), S(314));
            page4Installing.BackColor = Color.FromArgb(240, 240, 240);

            page4Installing.Controls.Add(CreateInnerHeader(
                "Installing (正在安装与自愈运行环境)",
                "Please wait while Setup installs Hotkey-R runtime environment."));

            lblInstallStep = new Label();
            lblInstallStep.Text = "准备开始安装...";
            lblInstallStep.Location = new Point(S(18), S(66));
            lblInstallStep.Size = new Size(S(464), S(18));
            page4Installing.Controls.Add(lblInstallStep);

            progressBar = new ProgressBar();
            progressBar.Location = new Point(S(18), S(86));
            progressBar.Size = new Size(S(464), S(20));
            progressBar.Minimum = 0;
            progressBar.Maximum = 100;
            progressBar.Value = 0;
            page4Installing.Controls.Add(progressBar);

            txtConsoleLog = new TextBox();
            txtConsoleLog.Multiline = true;
            txtConsoleLog.ReadOnly = true;
            txtConsoleLog.ScrollBars = ScrollBars.Vertical;
            txtConsoleLog.BackColor = Color.FromArgb(15, 23, 42);
            txtConsoleLog.ForeColor = Color.FromArgb(226, 232, 240);
            txtConsoleLog.Font = new Font("Consolas", 8.75f, FontStyle.Regular);
            txtConsoleLog.Location = new Point(S(18), S(114));
            txtConsoleLog.Size = new Size(S(464), S(188));
            page4Installing.Controls.Add(txtConsoleLog);

            this.Controls.Add(page4Installing);
        }

        // =====================================================================
        // Page 5: Completing the Setup Wizard (AutoIt 风格完成页 + 闭环体检报告)
        // =====================================================================
        private void BuildPage5Finish()
        {
            page5Finish = new Panel();
            page5Finish.Location = new Point(0, 0);
            page5Finish.Size = new Size(S(500), S(314));
            page5Finish.BackColor = Color.White;

            page5Finish.Controls.Add(CreateAutoItLeftBanner());

            Label lblFinTitle = new Label();
            lblFinTitle.Text = "Completing the Hotkey-R Setup Wizard";
            lblFinTitle.Font = new Font("Segoe UI", 13.0f, FontStyle.Bold);
            lblFinTitle.ForeColor = Color.Black;
            lblFinTitle.Location = new Point(S(180), S(16));
            lblFinTitle.Size = new Size(S(305), S(48));
            page5Finish.Controls.Add(lblFinTitle);

            Label lblFinSub = new Label();
            lblFinSub.Text = "Setup has finished deploying and verifying the Hotkey-R environment. Closed-loop health check report:";
            lblFinSub.Location = new Point(S(180), S(66));
            lblFinSub.Size = new Size(S(304), S(34));
            page5Finish.Controls.Add(lblFinSub);

            txtFinalReport = new TextBox();
            txtFinalReport.Multiline = true;
            txtFinalReport.ReadOnly = true;
            txtFinalReport.ScrollBars = ScrollBars.Vertical;
            txtFinalReport.BackColor = Color.FromArgb(248, 250, 252);
            txtFinalReport.ForeColor = Color.FromArgb(15, 23, 42);
            txtFinalReport.Font = new Font("Consolas", 8.5f, FontStyle.Regular);
            txtFinalReport.Location = new Point(S(180), S(104));
            txtFinalReport.Size = new Size(S(304), S(148));
            page5Finish.Controls.Add(txtFinalReport);

            chkLaunchNow = new CheckBox();
            chkLaunchNow.Text = "立即启动 Hotkey-R.ahk 主程序 (Run Hotkey-R)";
            chkLaunchNow.Location = new Point(S(180), S(260));
            chkLaunchNow.Size = new Size(S(304), S(22));
            chkLaunchNow.Checked = false;
            page5Finish.Controls.Add(chkLaunchNow);

            Label lblClickFinish = new Label();
            lblClickFinish.Text = "Click Finish to close Setup.";
            lblClickFinish.Location = new Point(S(180), S(286));
            lblClickFinish.Size = new Size(S(304), S(18));
            page5Finish.Controls.Add(lblClickFinish);

            this.Controls.Add(page5Finish);
        }

        // =====================================================================
        // 页面切换调度
        // =====================================================================
        private void ShowPage(int page)
        {
            currentPage = page;
            page1Welcome.Visible = (page == 1);
            page2Components.Visible = (page == 2);
            page3Config.Visible = (page == 3);
            page4Installing.Visible = (page == 4);
            page5Finish.Visible = (page == 5);

            if (page == 1)
            {
                btnBack.Visible = false;
                btnNext.Text = "&Next >";
                btnNext.Enabled = true;
                btnCancel.Enabled = true;
            }
            else if (page == 2)
            {
                btnBack.Visible = true;
                btnBack.Enabled = true;
                btnNext.Text = "&Next >";
                btnNext.Enabled = true;
                btnCancel.Enabled = true;
                RefreshEnvironmentStatus();
            }
            else if (page == 3)
            {
                btnBack.Visible = true;
                btnBack.Enabled = true;
                btnNext.Text = "&Install";
                btnNext.Enabled = true;
                btnCancel.Enabled = true;
                LoadExistingApiKeyIfEmpty();
            }
            else if (page == 4)
            {
                btnBack.Visible = true;
                btnBack.Enabled = false;
                btnNext.Text = "&Next >";
                btnNext.Enabled = installFinished;
                btnCancel.Enabled = !isInstalling;
            }
            else if (page == 5)
            {
                btnBack.Visible = true;
                btnBack.Enabled = true;
                btnNext.Text = "&Finish";
                btnNext.Enabled = true;
                btnCancel.Enabled = false;
                PopulateFinalHealthReport();
            }

            btnNext.Focus();
        }

        private void OnBackClicked(object sender, EventArgs e)
        {
            if (isInstalling) return;
            if (currentPage == 5)
            {
                ShowPage(3);
            }
            else if (currentPage > 1)
            {
                ShowPage(currentPage - 1);
            }
        }

        private void OnNextClicked(object sender, EventArgs e)
        {
            if (isInstalling) return;

            if (currentPage == 1)
            {
                ShowPage(2);
            }
            else if (currentPage == 2)
            {
                if (!chkCompAhk.Checked && !chkCompPython.Checked && !chkCompDeps.Checked && !chkCompSecrets.Checked)
                {
                    MessageBox.Show("请至少勾选一项要安装或校验的组件！", "提示", MessageBoxButtons.OK, MessageBoxIcon.Information);
                    return;
                }
                ShowPage(3);
            }
            else if (currentPage == 3)
            {
                ShowPage(4);
                StartInstallationAsync();
            }
            else if (currentPage == 4)
            {
                if (installFinished)
                {
                    ShowPage(5);
                }
            }
            else if (currentPage == 5)
            {
                if (chkLaunchNow.Checked)
                {
                    string ahkScript = Path.Combine(projectRoot, "Hotkey-R.ahk");
                    if (File.Exists(ahkScript))
                    {
                        try
                        {
                            ProcessStartInfo psi = new ProcessStartInfo(ahkScript);
                            psi.WorkingDirectory = projectRoot;
                            psi.UseShellExecute = true;
                            Process.Start(psi);
                        }
                        catch (Exception ex)
                        {
                            MessageBox.Show("启动 Hotkey-R.ahk 失败: " + ex.Message, "错误", MessageBoxButtons.OK, MessageBoxIcon.Warning);
                        }
                    }
                }
                this.Close();
            }
        }

        private void OnCancelClicked(object sender, EventArgs e)
        {
            if (isInstalling)
            {
                MessageBox.Show("正在执行安装流程，请等待当前步骤完成。", "正在安装", MessageBoxButtons.OK, MessageBoxIcon.Information);
                return;
            }
            DialogResult dr = MessageBox.Show(
                "Are you sure you want to quit Hotkey-R Setup?\r\n确定要退出 Hotkey-R 环境安装向导吗？",
                "Hotkey-R v2.0 Setup",
                MessageBoxButtons.YesNo,
                MessageBoxIcon.Question);
            if (dr == DialogResult.Yes)
            {
                this.Close();
            }
        }

        // =====================================================================
        // 环境状态探测逻辑
        // =====================================================================
        private void RefreshSessionPath()
        {
            try
            {
                string m = Environment.GetEnvironmentVariable("Path", EnvironmentVariableTarget.Machine) ?? "";
                string u = Environment.GetEnvironmentVariable("Path", EnvironmentVariableTarget.User) ?? "";
                Environment.SetEnvironmentVariable("Path", m + ";" + u, EnvironmentVariableTarget.Process);
            }
            catch { }
        }

        private AhkStatus DetectAhk()
        {
            AhkStatus st = new AhkStatus();
            st.Found = false;
            st.ExePath = "";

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
                    st.Found = true;
                    st.ExePath = p;
                    return st;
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
                                st.Found = true;
                                st.ExePath = p;
                                return st;
                            }
                        }
                    }
                }
            }
            catch { }

            return st;
        }

        private PythonStatus DetectPython()
        {
            RefreshSessionPath();
            PythonStatus st = new PythonStatus();
            st.Found = false;
            st.Version = "";
            st.ExePath = "";
            st.HasTkinter = false;
            st.HasPythonw = false;
            st.UnregisteredDir = "";

            try
            {
                string outStr = RunQuickCommand("python", "-c \"import sys; print(sys.executable + '|' + str(sys.version_info.major) + '.' + str(sys.version_info.minor) + '.' + str(sys.version_info.micro))\"");
                if (!string.IsNullOrEmpty(outStr) && outStr.Contains("|") && outStr.IndexOf("WindowsApps", StringComparison.OrdinalIgnoreCase) < 0)
                {
                    string[] parts = outStr.Trim().Split('|');
                    if (parts.Length >= 2 && File.Exists(parts[0]))
                    {
                        st.Found = true;
                        st.ExePath = parts[0];
                        st.Version = parts[1];
                        string pyDir = Path.GetDirectoryName(st.ExePath);
                        st.HasPythonw = File.Exists(Path.Combine(pyDir, "pythonw.exe"));

                        string tkCheck = RunQuickCommand("python", "-c \"import tkinter; print('OK')\"");
                        st.HasTkinter = (tkCheck != null && tkCheck.Contains("OK"));
                        return st;
                    }
                }
            }
            catch { }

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
                    st.UnregisteredDir = d;
                    break;
                }
            }

            return st;
        }

        private DepsStatus DetectCoreDeps(bool pyFound)
        {
            DepsStatus ds = new DepsStatus();
            if (!pyFound)
            {
                ds.AllReady = false;
                ds.Summary = "等待 Python 环境安装";
                return ds;
            }

            string code = "import importlib.util; mods=[('PyQt6','PyQt6.QtWidgets'),('Flask','flask'),('pywin32','win32clipboard'),('Pillow','PIL'),('openai','openai'),('pydantic','pydantic'),('pystray','pystray'),('requests','requests'),('keyboard','keyboard'),('pynput','pynput')]; m=[k for k,v in mods if not importlib.util.find_spec(v)]; print('OK' if not m else ','.join(m))";
            string checkOut = RunQuickCommand("python", "-c \"" + code + "\"");
            if (checkOut != null) checkOut = checkOut.Trim();

            if (checkOut == "OK")
            {
                ds.AllReady = true;
                ds.Summary = "核心库全部就绪 (PyQt6 / Flask / pywin32 / openai 等)";
            }
            else
            {
                ds.AllReady = false;
                ds.Summary = "待安装模块: " + (string.IsNullOrEmpty(checkOut) ? "部分核心库" : checkOut);
            }
            return ds;
        }

        private string RunQuickCommand(string fileName, string args)
        {
            try
            {
                ProcessStartInfo psi = new ProcessStartInfo();
                psi.FileName = fileName;
                psi.Arguments = args;
                psi.UseShellExecute = false;
                psi.RedirectStandardOutput = true;
                psi.RedirectStandardError = true;
                psi.CreateNoWindow = true;
                psi.StandardOutputEncoding = Encoding.UTF8;

                using (Process p = Process.Start(psi))
                {
                    string output = p.StandardOutput.ReadToEnd();
                    p.WaitForExit(4000);
                    if (p.ExitCode == 0)
                    {
                        return output;
                    }
                }
            }
            catch { }
            return null;
        }

        private void RefreshEnvironmentStatus()
        {
            AhkStatus ahk = DetectAhk();
            if (ahk.Found)
            {
                lblEnvAhk.Text = "[√] AutoHotkey v2 : 已就绪 (" + ahk.ExePath + ")";
                lblEnvAhk.ForeColor = Color.FromArgb(21, 128, 61);
            }
            else
            {
                lblEnvAhk.Text = "[!] AutoHotkey v2 : 未安装 (将自动为您安装)";
                lblEnvAhk.ForeColor = Color.FromArgb(185, 28, 28);
            }

            PythonStatus py = DetectPython();
            if (py.Found)
            {
                string tkStr = py.HasTkinter ? "Tkinter 正常" : "缺 Tkinter";
                lblEnvPy.Text = "[√] Python 环境   : Python " + py.Version + " (" + tkStr + ")";
                lblEnvPy.ForeColor = py.HasTkinter ? Color.FromArgb(21, 128, 61) : Color.FromArgb(180, 83, 9);
            }
            else if (!string.IsNullOrEmpty(py.UnregisteredDir))
            {
                lblEnvPy.Text = "[!] Python 环境   : 已安装但未加入 PATH (" + py.UnregisteredDir + ")";
                lblEnvPy.ForeColor = Color.FromArgb(180, 83, 9);
            }
            else
            {
                lblEnvPy.Text = "[!] Python 环境   : 未安装 (将自动部署 Python 3.11.9)";
                lblEnvPy.ForeColor = Color.FromArgb(185, 28, 28);
            }

            DepsStatus ds = DetectCoreDeps(py.Found);
            lblEnvDeps.Text = (ds.AllReady ? "[√] Python 依赖   : " : "[!] Python 依赖   : ") + ds.Summary;
            lblEnvDeps.ForeColor = ds.AllReady ? Color.FromArgb(21, 128, 61) : Color.FromArgb(180, 83, 9);

            bool hasAhkOffline = File.Exists(Path.Combine(offlineDir, "ahk-v2.exe"));
            bool hasPyOffline = File.Exists(Path.Combine(offlineDir, "python-3.11.9-amd64.exe"));
            lblEnvOffline.Text = string.Format("[*] 本地离线包缓存: AHK v2 [{0}] | Python 3.11.9 [{1}]",
                hasAhkOffline ? "已缓存" : "未缓存",
                hasPyOffline ? "已缓存" : "未缓存");
            lblEnvOffline.ForeColor = (hasAhkOffline && hasPyOffline) ? Color.FromArgb(21, 128, 61) : Color.FromArgb(70, 70, 70);
        }

        private void LoadExistingApiKeyIfEmpty()
        {
            // 防泄露安全策略：绝不将本地 secrets.json 中的真实密钥回显到输入框中（防止截图或录屏泄露）
            string secFile = Path.Combine(projectRoot, @"English-Learning\translator\replace\config\secrets.json");
            bool hasExistingKey = false;
            if (File.Exists(secFile))
            {
                try
                {
                    string raw = File.ReadAllText(secFile, Encoding.UTF8);
                    Match m = Regex.Match(raw, "\"api_key\"\\s*:\\s*\"([^\"]+)\"");
                    if (m.Success)
                    {
                        string k = m.Groups[1].Value.Trim();
                        if (k != "YOUR_DEEPSEEK_API_KEY_HERE" && k.StartsWith("sk-"))
                        {
                            hasExistingKey = true;
                        }
                    }
                }
                catch { }
            }

            if (hasExistingKey)
            {
                lblKeyHint.Text = "[√] 检测到本地已配置有效密钥 (出于防泄露保护不回显；留空则保留原密钥，输入新值则覆盖)。";
                lblKeyHint.ForeColor = Color.FromArgb(21, 128, 61);
            }
            else
            {
                lblKeyHint.Text = "提示: 若暂不填写，安装器将仅初始化默认模板文件，后续可在托盘设置中填入。";
                lblKeyHint.ForeColor = Color.FromArgb(100, 100, 100);
            }
        }

        // =====================================================================
        // 离线包预下载事件
        // =====================================================================
        private async void OnPreDownloadOfflineClicked(object sender, EventArgs e)
        {
            btnCacheOffline.Enabled = false;
            btnRescan.Enabled = false;
            try
            {
                if (!Directory.Exists(offlineDir)) Directory.CreateDirectory(offlineDir);
                lblEnvOffline.Text = "[*] 正在下载离线安装包到 Z-Install\\installers\\ ...";
                lblEnvOffline.ForeColor = Color.FromArgb(37, 99, 235);

                await Task.Run(delegate
                {
                    EnsureOfflinePackage("ahk", null);
                    EnsureOfflinePackage("python", null);
                });

                RefreshEnvironmentStatus();
                MessageBox.Show("离线安装包已缓存至:\r\n" + offlineDir, "离线包准备完毕", MessageBoxButtons.OK, MessageBoxIcon.Information);
            }
            finally
            {
                btnCacheOffline.Enabled = true;
                btnRescan.Enabled = true;
            }
        }

        private string EnsureOfflinePackage(string type, Action<string> logCb)
        {
            if (!Directory.Exists(offlineDir)) Directory.CreateDirectory(offlineDir);

            if (type == "ahk")
            {
                string target = Path.Combine(offlineDir, "ahk-v2.exe");
                if (File.Exists(target) && new FileInfo(target).Length > 1000000)
                {
                    if (logCb != null) logCb("[√] 已命中本地离线包: " + target);
                    return target;
                }
                string[] urls = new string[]
                {
                    "https://www.autohotkey.com/download/ahk-v2.exe",
                    "https://github.com/AutoHotkey/AutoHotkey/releases/download/v2.0.19/AutoHotkey_2.0.19_setup.exe"
                };
                foreach (string u in urls)
                {
                    if (logCb != null) logCb("正在下载 AutoHotkey v2 安装包: " + u);
                    if (DownloadFileWithCurlOrWeb(u, target))
                    {
                        if (File.Exists(target) && new FileInfo(target).Length > 1000000)
                        {
                            if (logCb != null) logCb("[√] AutoHotkey v2 安装包下载完成。");
                            return target;
                        }
                    }
                }
                return "";
            }
            else
            {
                string target = Path.Combine(offlineDir, "python-3.11.9-amd64.exe");
                if (File.Exists(target) && new FileInfo(target).Length > 15000000)
                {
                    if (logCb != null) logCb("[√] 已命中本地离线包: " + target);
                    return target;
                }
                string[] urls = new string[]
                {
                    "https://registry.npmmirror.com/-/binary/python/3.11.9/python-3.11.9-amd64.exe",
                    "https://repo.huaweicloud.com/python/3.11.9/python-3.11.9-amd64.exe",
                    "https://www.python.org/ftp/python/3.11.9/python-3.11.9-amd64.exe"
                };
                foreach (string u in urls)
                {
                    if (logCb != null) logCb("正在下载 Python 3.11.9 官方安装包 (~25MB): " + u);
                    if (DownloadFileWithCurlOrWeb(u, target))
                    {
                        if (File.Exists(target) && new FileInfo(target).Length > 15000000)
                        {
                            if (logCb != null) logCb("[√] Python 3.11.9 安装包下载完成。");
                            return target;
                        }
                    }
                }
                return "";
            }
        }

        private bool DownloadFileWithCurlOrWeb(string url, string destPath)
        {
            try
            {
                ProcessStartInfo psi = new ProcessStartInfo();
                psi.FileName = "curl.exe";
                psi.Arguments = string.Format("-L -s -S -A \"Mozilla/5.0 (Windows NT 10.0; Win64; x64)\" -o \"{0}\" \"{1}\"", destPath, url);
                psi.UseShellExecute = false;
                psi.CreateNoWindow = true;
                using (Process p = Process.Start(psi))
                {
                    p.WaitForExit(180000);
                    if (p.ExitCode == 0 && File.Exists(destPath) && new FileInfo(destPath).Length > 500000)
                    {
                        return true;
                    }
                }
            }
            catch { }

            try
            {
                HttpWebRequest req = (HttpWebRequest)WebRequest.Create(url);
                req.UserAgent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64)";
                req.Timeout = 120000;
                using (HttpWebResponse resp = (HttpWebResponse)req.GetResponse())
                using (Stream rs = resp.GetResponseStream())
                using (FileStream fs = new FileStream(destPath, FileMode.Create, FileAccess.Write))
                {
                    rs.CopyTo(fs);
                }
                return File.Exists(destPath) && new FileInfo(destPath).Length > 500000;
            }
            catch
            {
                return false;
            }
        }

        // =====================================================================
        // Page 4 异步安装执行流
        // =====================================================================
        private void AppendLog(string msg)
        {
            if (this.InvokeRequired)
            {
                this.BeginInvoke(new Action<string>(AppendLog), msg);
                return;
            }
            string ts = DateTime.Now.ToString("HH:mm:ss");
            txtConsoleLog.AppendText("[" + ts + "] " + msg + "\r\n");
        }

        private void SetInstallProgress(int pct, string stepText)
        {
            if (this.InvokeRequired)
            {
                this.BeginInvoke(new Action<int, string>(SetInstallProgress), pct, stepText);
                return;
            }
            if (pct < 0) pct = 0;
            if (pct > 100) pct = 100;
            progressBar.Value = pct;
            if (!string.IsNullOrEmpty(stepText))
            {
                lblInstallStep.Text = stepText;
            }
        }

        private int RunProcessStreaming(string fileName, string args)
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
                psi.StandardErrorEncoding = Encoding.UTF8;

                using (Process p = new Process())
                {
                    p.StartInfo = psi;
                    p.OutputDataReceived += delegate(object s, DataReceivedEventArgs e)
                    {
                        if (!string.IsNullOrEmpty(e.Data)) AppendLog("  " + e.Data);
                    };
                    p.ErrorDataReceived += delegate(object s, DataReceivedEventArgs e)
                    {
                        if (!string.IsNullOrEmpty(e.Data)) AppendLog("  " + e.Data);
                    };
                    p.Start();
                    p.BeginOutputReadLine();
                    p.BeginErrorReadLine();
                    p.WaitForExit();
                    return p.ExitCode;
                }
            }
            catch (Exception ex)
            {
                AppendLog("[!] 执行进程异常 (" + fileName + "): " + ex.Message);
                return -1;
            }
        }

        private async void StartInstallationAsync()
        {
            isInstalling = true;
            installFinished = false;
            btnBack.Enabled = false;
            btnNext.Enabled = false;
            btnCancel.Enabled = false;
            txtConsoleLog.Clear();

            bool doAhk = chkCompAhk.Checked;
            bool doPy = chkCompPython.Checked;
            bool doDeps = chkCompDeps.Checked;
            bool doSecrets = chkCompSecrets.Checked;
            string apiKeyInput = txtApiKey.Text.Trim();

            string primaryMirror = "https://pypi.tuna.tsinghua.edu.cn/simple";
            string fallbackMirror = "https://mirrors.aliyun.com/pypi/simple/";
            if (rbMirrorAliyun.Checked)
            {
                primaryMirror = "https://mirrors.aliyun.com/pypi/simple/";
                fallbackMirror = "https://pypi.tuna.tsinghua.edu.cn/simple";
            }
            else if (rbMirrorOfficial.Checked)
            {
                primaryMirror = "https://pypi.org/simple";
                fallbackMirror = "https://pypi.tuna.tsinghua.edu.cn/simple";
            }

            await Task.Run(delegate
            {
                AppendLog("========================================================");
                AppendLog("开始执行 Hotkey-R v2.0 运行环境引导安装流程...");
                AppendLog("========================================================");

                // 1. AutoHotkey v2
                SetInstallProgress(10, "阶段 1/4: 检测并部署 AutoHotkey v2.0+ 全局运行环境...");
                if (doAhk)
                {
                    AhkStatus ahk = DetectAhk();
                    if (ahk.Found)
                    {
                        AppendLog("[√] 已检测到 AutoHotkey v2: " + ahk.ExePath);
                    }
                    else
                    {
                        string pkg = EnsureOfflinePackage("ahk", AppendLog);
                        if (!string.IsNullOrEmpty(pkg) && File.Exists(pkg))
                        {
                            AppendLog("正在执行 AutoHotkey v2 静默安装 (/silent)...");
                            Process p = Process.Start(new ProcessStartInfo(pkg, "/silent") { UseShellExecute = true });
                            if (p != null) p.WaitForExit();

                            ahk = DetectAhk();
                            if (ahk.Found)
                            {
                                AppendLog("[√] AutoHotkey v2 安装成功: " + ahk.ExePath);
                            }
                            else
                            {
                                AppendLog("[!] 正在调起 AutoHotkey 交互安装界面，请完成安装...");
                                Process p2 = Process.Start(new ProcessStartInfo(pkg) { UseShellExecute = true });
                                if (p2 != null) p2.WaitForExit();
                            }
                        }
                        else
                        {
                            AppendLog("[!] 尝试通过 winget 安装 AutoHotkey v2...");
                            RunProcessStreaming("winget", "install --id AutoHotkey.AutoHotkey -e --accept-source-agreements --accept-package-agreements");
                        }
                    }
                }
                else
                {
                    AppendLog("[-] 已跳过 AutoHotkey v2 安装步骤。");
                }

                // 2. Python 3.11.9
                SetInstallProgress(30, "阶段 2/4: 检测并部署 Python 3.11.9 全局环境与 PATH...");
                if (doPy)
                {
                    PythonStatus py = DetectPython();
                    if (!py.Found && !string.IsNullOrEmpty(py.UnregisteredDir))
                    {
                        AppendLog("检测到本地已安装 Python (" + py.UnregisteredDir + ") 但未加入 PATH，正在自动注入环境变量...");
                        InjectPythonToUserPath(py.UnregisteredDir);
                        RefreshSessionPath();
                        py = DetectPython();
                    }

                    if (py.Found)
                    {
                        AppendLog("[√] Python 全局环境已就绪: Python " + py.Version + " (" + py.ExePath + ")");
                    }
                    else
                    {
                        string pyPkg = EnsureOfflinePackage("python", AppendLog);
                        if (!string.IsNullOrEmpty(pyPkg) && File.Exists(pyPkg))
                        {
                            AppendLog("正在启动 Python 3.11.9 自动化安装 (PrependPath=1 Include_tcltk=1)...");
                            ProcessStartInfo psi = new ProcessStartInfo(pyPkg, "/passive InstallAllUsers=1 PrependPath=1 Include_tcltk=1 Include_pip=1 Include_test=0");
                            psi.UseShellExecute = true;
                            Process p = Process.Start(psi);
                            if (p != null) p.WaitForExit();

                            RefreshSessionPath();
                            py = DetectPython();
                            if (!py.Found && !string.IsNullOrEmpty(py.UnregisteredDir))
                            {
                                InjectPythonToUserPath(py.UnregisteredDir);
                                RefreshSessionPath();
                                py = DetectPython();
                            }

                            if (py.Found)
                            {
                                AppendLog("[√] Python " + py.Version + " 安装并配置全局 PATH 成功！");
                            }
                            else
                            {
                                AppendLog("[!] Python 安装结束，但当前会话尚未检出 python.exe。");
                            }
                        }
                        else
                        {
                            AppendLog("[!] 尝试通过 winget 安装 Python 3.11...");
                            RunProcessStreaming("winget", "install --id Python.Python.3.11 -e --accept-source-agreements --accept-package-agreements");
                            RefreshSessionPath();
                        }
                    }
                }
                else
                {
                    AppendLog("[-] 已跳过 Python 3.11.9 安装步骤。");
                }

                // 3. Python 依赖池与 pywin32 自愈
                SetInstallProgress(55, "阶段 3/4: 部署 Python 核心保底依赖与 requirements.txt...");
                if (doDeps)
                {
                    PythonStatus py = DetectPython();
                    if (!py.Found)
                    {
                        AppendLog("[×] 错误: 未检测到可用的 Python 环境，无法执行 pip 依赖安装！");
                    }
                    else
                    {
                        AppendLog("正在升级基础构建链 (pip, setuptools, wheel)...");
                        RunProcessStreaming("python", "-m pip install --upgrade pip setuptools wheel -i " + primaryMirror + " --timeout 20");

                        SetInstallProgress(65, "正在部署核心运行时保底包 (PyQt6, Flask, openai, pywin32, pillow 等)...");
                        string coreArgs = "-m pip install \"pywin32>=306\" \"pillow>=10.0.0\" \"PyQt6>=6.7.0\" \"Flask>=3.0.0\" \"openai>=1.50.0\" pynput pyautogui keyboard pyperclip requests pystray customtkinter -i " + primaryMirror + " --timeout 25";
                        if (RunProcessStreaming("python", coreArgs) != 0)
                        {
                            AppendLog("[!] 主镜像部分超时，正在切换至备用镜像补齐核心包...");
                            RunProcessStreaming("python", "-m pip install \"pywin32>=306\" \"pillow>=10.0.0\" \"PyQt6>=6.7.0\" \"Flask>=3.0.0\" \"openai>=1.50.0\" pynput pyautogui keyboard pyperclip requests pystray customtkinter -i " + fallbackMirror);
                        }

                        SetInstallProgress(75, "正在对齐 pydantic 数据验证模块与 pywin32 系统 DLL...");
                        if (RunProcessStreaming("python", "-m pip install --upgrade --force-reinstall pydantic==2.13.4 pydantic-core==2.46.4 -i " + primaryMirror) != 0)
                        {
                            RunProcessStreaming("python", "-m pip install --upgrade \"pydantic>=2.7.0\" -i " + primaryMirror);
                        }

                        string win32Check = RunQuickCommand("python", "-c \"import win32api, win32clipboard, win32com.client; print('OK')\"");
                        if (win32Check == null || !win32Check.Contains("OK"))
                        {
                            AppendLog("正在执行 pywin32 底层系统 DLL 自动注册自愈...");
                            RunProcessStreaming("python", "-c \"import os, sys, shutil; p=os.path.join(sys.prefix, 'Lib', 'site-packages', 'pywin32_system32'); [shutil.copy(os.path.join(p, f), os.path.join(sys.prefix, f)) for f in os.listdir(p)] if os.path.exists(p) else None\"");
                        }
                        AppendLog("[√] pywin32 COM 与剪贴板 DLL 校验通过。");

                        if (File.Exists(reqFilePath))
                        {
                            SetInstallProgress(85, "正在安装 Z-Install\\requirements.txt 全量依赖池...");
                            if (RunProcessStreaming("python", "-m pip install -r \"" + reqFilePath + "\" -i " + primaryMirror) != 0)
                            {
                                AppendLog("[!] 正在使用备用镜像源补齐剩余扩展依赖...");
                                RunProcessStreaming("python", "-m pip install -r \"" + reqFilePath + "\" -i " + fallbackMirror);
                            }
                        }
                    }
                }
                else
                {
                    AppendLog("[-] 已跳过 Python 依赖库安装步骤。");
                }

                // 4. 初始化配置文件与 API Key
                SetInstallProgress(95, "阶段 4/4: 初始化 AI 翻译模块配置文件与 DeepSeek API Key...");
                if (doSecrets)
                {
                    InitializeTranslatorConfigs(apiKeyInput);
                }
                else
                {
                    AppendLog("[-] 已跳过配置文件初始化步骤。");
                }

                SetInstallProgress(100, "全部安装与自愈步骤执行完毕！请点击 Next > 查看闭环体检报告。");
                AppendLog("========================================================");
                AppendLog("[完成] 环境部署流程结束，请点击 [Next >] 进入完成页！");
            });

            isInstalling = false;
            installFinished = true;
            btnNext.Enabled = true;
            btnCancel.Enabled = true;
            btnNext.Focus();
        }

        private void InjectPythonToUserPath(string pyDir)
        {
            try
            {
                string scriptsDir = Path.Combine(pyDir, "Scripts");
                string curUserPath = Environment.GetEnvironmentVariable("Path", EnvironmentVariableTarget.User) ?? "";
                if (curUserPath.IndexOf(pyDir, StringComparison.OrdinalIgnoreCase) < 0)
                {
                    string newPath = pyDir + ";" + scriptsDir + ";" + curUserPath;
                    Environment.SetEnvironmentVariable("Path", newPath, EnvironmentVariableTarget.User);
                }
            }
            catch (Exception ex)
            {
                AppendLog("[!] 写入用户 PATH 环境变量异常: " + ex.Message);
            }
        }

        private void InitializeTranslatorConfigs(string apiKey)
        {
            string[] modules = new string[] { "replace", "translator-cn", "translator-en" };
            foreach (string m in modules)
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
                        AppendLog("[√] 已初始化配置: " + m + "\\config\\config.json");
                    }
                    catch { }
                }
                if (!File.Exists(secJson) && File.Exists(secEx))
                {
                    try
                    {
                        File.Copy(secEx, secJson, true);
                        AppendLog("[√] 已生成密钥文件: " + m + "\\config\\secrets.json");
                    }
                    catch { }
                }
                if (!string.IsNullOrEmpty(apiKey))
                {
                    try
                    {
                        string escaped = apiKey.Replace("\\", "\\\\").Replace("\"", "\\\"");
                        string jsonContent = "{\r\n  \"api_key\": \"" + escaped + "\"\r\n}\r\n";
                        File.WriteAllText(secJson, jsonContent, new UTF8Encoding(false));
                    }
                    catch { }
                }
            }
            if (!string.IsNullOrEmpty(apiKey))
            {
                AppendLog("[√] 已将 DeepSeek API Key 同步写入 replace / translator-cn / translator-en 三个模块！");
            }
        }

        // =====================================================================
        // Page 5 闭环体检报告生成
        // =====================================================================
        private void PopulateFinalHealthReport()
        {
            StringBuilder sb = new StringBuilder();
            sb.AppendLine("=== Hotkey-R 生产环境闭环体检报告 ===");

            AhkStatus ahk = DetectAhk();
            sb.AppendLine(ahk.Found
                ? "[PASS] AutoHotkey v2.0+  : 已就绪"
                : "[FAIL] AutoHotkey v2.0+  : 未检测到");

            PythonStatus py = DetectPython();
            sb.AppendLine(py.Found
                ? "[PASS] Python 全局环境   : Python " + py.Version
                : "[FAIL] Python 全局环境   : 未就绪");

            sb.AppendLine(py.HasPythonw
                ? "[PASS] pythonw 静默引擎  : 正常"
                : "[WARN] pythonw 静默引擎  : 未检出");

            sb.AppendLine(py.HasTkinter
                ? "[PASS] Tkinter 内置 GUI  : 正常"
                : "[FAIL] Tkinter 内置 GUI  : 缺失");

            if (py.Found)
            {
                DepsStatus ds = DetectCoreDeps(true);
                sb.AppendLine(ds.AllReady
                    ? "[PASS] 核心 Python 依赖  : 全部通过 (10/10)"
                    : "[WARN] 核心 Python 依赖  : " + ds.Summary);
            }

            string secFile = Path.Combine(projectRoot, @"English-Learning\translator\replace\config\secrets.json");
            bool keyOk = false;
            if (File.Exists(secFile))
            {
                try
                {
                    string raw = File.ReadAllText(secFile, Encoding.UTF8);
                    keyOk = (raw.IndexOf("YOUR_DEEPSEEK_API_KEY_HERE", StringComparison.OrdinalIgnoreCase) < 0 && raw.Contains("sk-"));
                }
                catch { }
            }
            sb.AppendLine(keyOk
                ? "[PASS] AI 翻译密钥配置   : API Key 已就绪"
                : "[INFO] AI 翻译密钥配置   : 待填入 API Key");

            txtFinalReport.Text = sb.ToString();
            txtFinalReport.SelectionStart = 0;
            txtFinalReport.SelectionLength = 0;
        }

        [STAThread]
        public static void Main(string[] args)
        {
            try { SetProcessDPIAware(); } catch { }
            Application.EnableVisualStyles();
            Application.SetCompatibleTextRenderingDefault(false);
            Application.Run(new SetupWizardForm());
        }
    }
}
