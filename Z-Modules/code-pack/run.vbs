Option Explicit
Dim ws, fso, currentDir, folder, file
Dim pyFileCount, pyFiles(), i, targetPy
Dim promptText, userInput, chosenIdx
Dim argStr, argIdx, rawArg, customPy, customPyName, cmdLine

Set ws = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")

' 1. 获取当前脚本所在绝对目录
currentDir = fso.GetParentFolderName(WScript.ScriptFullName)
ws.CurrentDirectory = currentDir

' 2. 统计当前目录下的 .py 文件数量
Set folder = fso.GetFolder(currentDir)
pyFileCount = 0

For Each file In folder.Files
    If LCase(fso.GetExtensionName(file.Name)) = "py" Then
        pyFileCount = pyFileCount + 1
    End If
Next

' 3. 校验并选择入口脚本
If pyFileCount = 0 Then
    MsgBox "No Python (.py) scripts found in the current folder!", vbCritical, "Launch Error"
    WScript.Quit
ElseIf pyFileCount = 1 Then
    ' 唯一脚本直接运行
    For Each file In folder.Files
        If LCase(fso.GetExtensionName(file.Name)) = "py" Then
            targetPy = file.Name
            Exit For
        End If
    Next
Else
    ' 多个脚本弹窗询问序号
    ReDim pyFiles(pyFileCount)
    promptText = "Multiple Python scripts found. Enter the index to launch:" & vbCrLf & vbCrLf
    
    i = 1
    For Each file In folder.Files
        If LCase(fso.GetExtensionName(file.Name)) = "py" Then
            pyFiles(i) = file.Name
            promptText = promptText & "[" & i & "] " & file.Name & vbCrLf
            i = i + 1
        End If
    Next

    Do
        userInput = InputBox(promptText, "Select Python Script", "1")
        If userInput = "" Then WScript.Quit
        
        If IsNumeric(userInput) Then
            chosenIdx = CInt(userInput)
            If chosenIdx >= 1 And chosenIdx <= pyFileCount Then
                targetPy = pyFiles(chosenIdx)
                Exit Do
            End If
        End If
        MsgBox "Invalid index! Please enter a valid number.", vbExclamation, "Prompt"
    Loop
End If

' 4. 解析并转发命令行参数：
'    - 提取 AHK 传入的 --ahk-py=<路径>（不传给 codes_pack.py，兼容降权后无法继承进程环境变量的场景）
'    - 其余参数（如资源管理器当前目录、--import 等）按原顺序安全转义并转发
argStr = ""
customPy = ""
For argIdx = 0 To WScript.Arguments.Count - 1
    rawArg = CStr(WScript.Arguments(argIdx))
    If LCase(Left(rawArg, 9)) = "--ahk-py=" Then
        customPy = Trim(Mid(rawArg, 10))
        If Len(customPy) >= 2 And Left(customPy, 1) = """" And Right(customPy, 1) = """" Then
            customPy = Mid(customPy, 2, Len(customPy) - 2)
        End If
    Else
        argStr = argStr & " " & QuoteWinArg(rawArg)
    End If
Next

' 若命令行未指定，回退读取进程环境变量（兼容外部脚本直接通过环境变量指定）
If customPy = "" Then
    customPy = Trim(ws.Environment("Process")("HOTKEYR_CODEPACK_PYTHON"))
End If

' 5. 优先使用有效 pythonw/pyw 直启（无 cmd 闪窗、规避 PATH 中精简版 Python 劫持）
'    独立双击 run.vbs 运行时自动回退至默认 python 静默执行，绝不生成 log 文件
If customPy <> "" And fso.FileExists(customPy) Then
    customPyName = LCase(fso.GetFileName(customPy))
    If InStr(customPyName, "pythonw") > 0 Or InStr(customPyName, "pyw") > 0 Then
        cmdLine = QuoteWinArg(customPy) & " " & QuoteWinArg(targetPy) & argStr
        ws.Run cmdLine, 0, False
    Else
        cmdLine = "cmd /c """ & QuoteWinArg(customPy) & " " & QuoteWinArg(targetPy) & argStr & " > nul 2>&1"""
        ws.Run cmdLine, 0, False
    End If
Else
    cmdLine = "cmd /c python " & QuoteWinArg(targetPy) & argStr & " > nul 2>&1"
    ws.Run cmdLine, 0, False
End If

Set folder = Nothing
Set fso = Nothing
Set ws = Nothing

' 按 Windows CommandLineToArgvW 规则转义反斜杠与双引号，避免 "C:\" 吞掉闭合引号
Function QuoteWinArg(val)
    Dim s, outStr, backslashes, idx, ch
    s = CStr(val)
    outStr = ""
    backslashes = 0
    For idx = 1 To Len(s)
        ch = Mid(s, idx, 1)
        If ch = "\" Then
            backslashes = backslashes + 1
        ElseIf ch = """" Then
            outStr = outStr & String(backslashes * 2 + 1, "\") & """"
            backslashes = 0
        Else
            If backslashes > 0 Then
                outStr = outStr & String(backslashes, "\")
                backslashes = 0
            End If
            outStr = outStr & ch
        End If
    Next
    If backslashes > 0 Then
        outStr = outStr & String(backslashes * 2, "\")
    End If
    QuoteWinArg = """" & outStr & """"
End Function