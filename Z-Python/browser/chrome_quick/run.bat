@echo off
chcp 65001 >nul
:: ====================================================================
:: 脚本功能：读取同目录下的 HTML 书签文件，自动递归查找名为 quick 的文件夹
:: 并通过 Chrome 在同一个【独立新窗口】中批量打开所有网址。
:: ====================================================================

powershell -NoProfile -ExecutionPolicy Bypass -Command "$scriptDir = '%~dp0'; & {
    Add-Type -AssemblyName PresentationCore, PresentationFramework

    # 1. 自动寻找同目录下的 .html 书签文件
    $htmlFiles = Get-ChildItem -Path $scriptDir -Filter '*.html'
    if ($htmlFiles.Count -eq 0) {
        [System.Windows.MessageBox]::Show('未在脚本同目录下找到任何 .html 书签文件，请将导出的书签 HTML 放在同级目录下！', '错误', 0, 'Error')
        exit
    }
    $htmlFile = $htmlFiles[0].FullName
    
    # 2. 逐行解析书签 HTML 结构，提取 quick 文件夹及其所有子文件夹下的网址
    $lines = Get-Content -Path $htmlFile -Encoding UTF8
    $urls = [System.Collections.Generic.List[string]]::new()
    
    $depth = 0
    $pendingName = ''
    $activeFolders = @{}

    foreach ($line in $lines) {
        # 检测子文件夹/容器的开启
        if ($line -match '(?i)<DL\b') {
            $depth++
            if ($pendingName -ne '') {
                $activeFolders[$depth] = $pendingName
                $pendingName = ''
            }
        }
        
        # 检测子文件夹/容器的关闭
        if ($line -match '(?i)</DL\b') {
            $keysToRemove = @($activeFolders.Keys | Where-Object { $_ -ge $depth })
            foreach ($k in $keysToRemove) {
                $activeFolders.Remove($k)
            }
            $depth--
            if ($depth -lt 0) { $depth = 0 }
        }
        
        # 检测文件夹标题 (H3)
        if ($line -match '(?i)<H3[^>]*>(.*?)</H3>') {
            $pendingName = $Matches[1].Trim()
        }
        
        # 检查当前层级的祖先目录中是否包含名为 quick 的文件夹
        $insideQuick = $false
        foreach ($k in $activeFolders.Keys) {
            if ($activeFolders[$k] -match '(?i)^\s*quick\s*$') {
                $insideQuick = $true
                break
            }
        }
        
        # 如果在 quick 文件夹内部（包括其子文件夹），则提取网址
        if ($insideQuick) {
            if ($line -match '(?i)<A\s+[^>]*HREF=\"([^\"]+)\"') {
                $href = $Matches[1]
                if ($href -and -not $href.StartsWith('javascript:', [System.StringComparison]::OrdinalIgnoreCase)) {
                    $urls.Add($href)
                }
            }
        }
    }

    if ($urls.Count -eq 0) {
        [System.Windows.MessageBox]::Show('未在 quick 文件夹（或其子文件夹）中找到任何有效网址！', '提示', 0, 'Information')
        exit
    }

    # 3. 自动匹配 Chrome 浏览器的安装路径
    $chromePaths = @(
        'C:\Program Files\Google\Chrome\Application\chrome.exe',
        'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe',
        \"$env:LocalAppData\Google\Chrome\Application\chrome.exe\"
    )
    $chromePath = $null
    foreach ($p in $chromePaths) {
        if (Test-Path $p) {
            $chromePath = $p
            break
        }
    }

    if (-not $chromePath) {
        [System.Windows.MessageBox]::Show('未找到 Chrome 浏览器安装路径！', '错误', 0, 'Error')
        exit
    }

    # 4. 通过命令行参数 --new-window 在一个独立新窗口中一次性全部打开
    $argsList = @('--new-window') + $urls
    Start-Process -FilePath $chromePath -ArgumentList $argsList
}"