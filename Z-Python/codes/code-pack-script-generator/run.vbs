Option Explicit

Dim ws, fso, currentDir, folder, file
Dim pyFileCount, pyFiles(), targetPy
Dim promptText, userInput, chosenIdx
Dim pythonCmd, cmdStr

Set ws = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")

' 1. Get script directory
currentDir = fso.GetParentFolderName(WScript.ScriptFullName)
If currentDir = "" Or Not fso.FolderExists(currentDir) Then
    MsgBox "Cannot determine the current script folder!", vbCritical, "Launch Error"
    Call Cleanup()
    WScript.Quit 1
End If

' WshShell.CurrentDirectory fails on UNC paths (\\server\share)
If Left(currentDir, 2) <> "\\" Then
    ws.CurrentDirectory = currentDir
End If

' 2. Collect .py files in a single pass to avoid race conditions
Set folder = fso.GetFolder(currentDir)
pyFileCount = 0
ReDim pyFiles(0)

For Each file In folder.Files
    If LCase(fso.GetExtensionName(file.Name)) = "py" Then
        pyFileCount = pyFileCount + 1
        ReDim Preserve pyFiles(pyFileCount)
        pyFiles(pyFileCount) = file.Name
    End If
Next

' 3. Validate script count
If pyFileCount = 0 Then
    MsgBox "No Python (.py) scripts found in the current folder!", vbCritical, "Launch Error"
    Call Cleanup()
    WScript.Quit 1
End If

' 4. Detect an executable Python command (skip broken PATH / Store stub)
pythonCmd = DetectPythonCmd(ws)
If pythonCmd = "" Then
    MsgBox "Python not found! Please install Python or add it to PATH.", vbCritical, "Launch Error"
    Call Cleanup()
    WScript.Quit 1
End If

' 5. Select target script
If pyFileCount = 1 Then
    targetPy = pyFiles(1)
Else
    promptText = "Multiple Python scripts found. Enter the index to launch:" & vbCrLf & vbCrLf
    For chosenIdx = 1 To pyFileCount
        promptText = promptText & "[" & chosenIdx & "] " & pyFiles(chosenIdx) & vbCrLf
    Next

    Do
        userInput = InputBox(promptText, "Select Python Script", "1")
        userInput = Trim(userInput)
        If userInput = "" Then
            Call Cleanup()
            WScript.Quit 0
        End If

        If IsPositiveInt(userInput) Then
            If Len(userInput) <= 9 Then
                chosenIdx = CLng(userInput)
            Else
                chosenIdx = 0
            End If

            If chosenIdx >= 1 And chosenIdx <= pyFileCount Then
                targetPy = pyFiles(chosenIdx)
                Exit Do
            End If
        End If

        MsgBox "Invalid index! Please enter a whole number from 1 to " & pyFileCount & ".", vbExclamation, "Prompt"
    Loop
End If

If Not fso.FileExists(fso.BuildPath(currentDir, targetPy)) Then
    MsgBox "Selected script no longer exists: " & targetPy, vbCritical, "Launch Error"
    Call Cleanup()
    WScript.Quit 1
End If

' 6. Launch silently (discard stdout/stderr to nul, no log file)
ws.Environment("Process")("PYTHONIOENCODING") = "utf-8"

If Left(currentDir, 2) = "\\" Then
    cmdStr = "cmd.exe /d /v:off /s /c ""pushd """ & currentDir & """ && (" & pythonCmd & " """ & targetPy & """ > nul 2>&1 & popd)"""
Else
    cmdStr = "cmd.exe /d /v:off /s /c ""cd /d """ & currentDir & """ && " & pythonCmd & " """ & targetPy & """ > nul 2>&1"""
End If

On Error Resume Next
ws.Run cmdStr, 0, False
If Err.Number <> 0 Then
    MsgBox "Failed to launch script (" & Err.Number & "): " & Err.Description, vbCritical, "Launch Error"
End If
On Error GoTo 0

Call Cleanup()

Sub Cleanup()
    Set folder = Nothing
    Set fso = Nothing
    Set ws = Nothing
End Sub

Function IsPositiveInt(val)
    Dim k, code
    IsPositiveInt = False
    If Len(val) = 0 Then Exit Function
    For k = 1 To Len(val)
        code = AscW(Mid(val, k, 1))
        If code < 48 Or code > 57 Then Exit Function
    Next
    IsPositiveInt = True
End Function

Function DetectPythonCmd(shell)
    Dim rc
    On Error Resume Next

    Err.Clear
    rc = shell.Run("cmd.exe /d /v:off /s /c ""python --version > nul 2>&1""", 0, True)
    If Err.Number = 0 And rc = 0 Then
        DetectPythonCmd = "python"
        On Error GoTo 0
        Exit Function
    End If

    Err.Clear
    rc = shell.Run("cmd.exe /d /v:off /s /c ""py -3 --version > nul 2>&1""", 0, True)
    If Err.Number = 0 And rc = 0 Then
        DetectPythonCmd = "py -3"
        On Error GoTo 0
        Exit Function
    End If

    Err.Clear
    rc = shell.Run("cmd.exe /d /v:off /s /c ""py --version > nul 2>&1""", 0, True)
    If Err.Number = 0 And rc = 0 Then
        DetectPythonCmd = "py"
        On Error GoTo 0
        Exit Function
    End If

    DetectPythonCmd = ""
    On Error GoTo 0
End Function