Option Explicit
Dim ws, fso, currentDir, folder, file
Dim pyCount, pyExe, targetPy, psCmd

Set ws = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")

' 1. 获取当前脚本所在根目录并设定工作路径
currentDir = fso.GetParentFolderName(WScript.ScriptFullName)
ws.CurrentDirectory = currentDir

' 2. 优先锁定同级 Python 文件夹中的 python.exe
If fso.FileExists(currentDir & "\Python\python.exe") Then
    pyExe = currentDir & "\Python\python.exe"
ElseIf fso.FileExists(currentDir & "\python\python.exe") Then
    pyExe = currentDir & "\python\python.exe"
Else
    MsgBox "未在同级目录下找到 Python 文件夹或 python.exe！" & vbCrLf & "路径：" & currentDir & "\Python\python.exe", vbCritical, "环境缺失"
    WScript.Quit
End If

' 3. 注入便携离线缓存与音素引擎环境变量
ws.Environment("PROCESS")("HF_HOME") = currentDir & "\cache\huggingface"
ws.Environment("PROCESS")("TORCH_HOME") = currentDir & "\cache\torch"
ws.Environment("PROCESS")("PHONEMIZER_ESPEAK_PATH") = currentDir & "\espeak-ng"
ws.Environment("PROCESS")("PATH") = currentDir & "\espeak-ng;" & currentDir & "\Python;" & currentDir & "\Python\Scripts;" & currentDir & "\python;" & currentDir & "\python\Scripts;" & ws.Environment("PROCESS")("PATH")

' 4. 仅统计根目录下的 .py 文件（忽略 Python 子目录内的库文件）
Set folder = fso.GetFolder(currentDir)
pyCount = 0
For Each file In folder.Files
    If LCase(fso.GetExtensionName(file.Name)) = "py" Then
        pyCount = pyCount + 1
        targetPy = file.Name
    End If
Next

' 5. 分支判断与执行
If pyCount = 0 Then
    MsgBox "当前根目录下未找到任何 Python (.py) 脚本！", vbCritical, "启动失败"
    WScript.Quit
ElseIf pyCount = 1 Then
    ' 仅有 1 个脚本：后台静默执行（参数 0 隐藏黑框）
    ws.Run """" & pyExe & """ """ & currentDir & "\" & targetPy & """", 0, False
Else
    ' 存在 2 个或多个脚本：弹出 PowerShell 黑窗口供用户输入序号选择
    psCmd = "powershell.exe -NoProfile -ExecutionPolicy Bypass -Command """ & _
            "$files = Get-ChildItem -Path . -Filter '*.py' -File; " & _
            "Write-Host '========================================================' -ForegroundColor Cyan; " & _
            "Write-Host ('检测到根目录下存在 ' + $files.Count + ' 个 Python 脚本，请选择：') -ForegroundColor Yellow; " & _
            "Write-Host '========================================================' -ForegroundColor Cyan; " & _
            "for ($i=0; $i -lt $files.Count; $i++) { Write-Host ('  [' + ($i+1) + '] ' + $files[$i].Name) -ForegroundColor Green }; " & _
            "Write-Host '========================================================' -ForegroundColor Cyan; " & _
            "do { " & _
            "  $c = Read-Host ('请输入要运行的脚本序号 (1-' + $files.Count + ')'); " & _
            "  if ($c -match '^\d+$' -and [int]$c -ge 1 -and [int]$c -le $files.Count) { " & _
            "    $sel = $files[[int]$c - 1].FullName; break; " & _
            "  } else { Write-Host '输入序号无效，请重新输入！' -ForegroundColor Red; } " & _
            "} while ($true); " & _
            "Write-Host ''; Write-Host ('[运行中] 正在启动: ' + $sel) -ForegroundColor Cyan; " & _
            "& '" & pyExe & "' $sel; " & _
            "if ($LASTEXITCODE -ne 0) { Write-Host ''; Write-Host '[提示] 脚本运行异常终止。' -ForegroundColor Red; Pause; }"""

    ws.Run psCmd, 1, False
End If

Set folder = Nothing
Set fso = Nothing
Set ws = Nothing