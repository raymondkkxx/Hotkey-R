' ==============================================================================
' Google Lens Local Service Silent Launcher (VBScript)
' 文件位置: all_for_ahk\google_lens_batch\run.vbs
' 说明: 静默后台启动 lens_server.py，无黑框闪烁，自动定位当前目录与 Python 解释器
' ==============================================================================

Dim ws, fso, scriptDir, pywExe, parentDir, rootDir
Set ws = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")

' 获取当前脚本所在绝对目录
scriptDir = fso.GetParentFolderName(WScript.ScriptFullName)
parentDir = fso.GetParentFolderName(scriptDir)          ' all_for_ahk
rootDir   = fso.GetParentFolderName(parentDir)          ' Hotkey-R 根目录

ws.CurrentDirectory = scriptDir

' 智能探测 Python 解释器 (优先使用虚拟环境 venv 中的 pythonw.exe，没有则回退到系统 pythonw)
If fso.FileExists(scriptDir & "\venv\Scripts\pythonw.exe") Then
    pywExe = """" & scriptDir & "\venv\Scripts\pythonw.exe"""
ElseIf fso.FileExists(rootDir & "\venv\Scripts\pythonw.exe") Then
    pywExe = """" & rootDir & "\venv\Scripts\pythonw.exe"""
ElseIf fso.FileExists(rootDir & "\.venv\Scripts\pythonw.exe") Then
    pywExe = """" & rootDir & "\.venv\Scripts\pythonw.exe"""
Else
    pywExe = "pythonw.exe"
End If

' 运行参数说明: 0 = 隐藏窗口完全静默运行，False = 异步启动无需等待程序退出
ws.Run pywExe & " """ & scriptDir & "\lens_server.py""", 0, False