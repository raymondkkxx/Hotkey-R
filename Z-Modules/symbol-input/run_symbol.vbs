Set WshShell = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")

scriptDir = fso.GetParentFolderName(WScript.ScriptFullName)
pyScript = Chr(34) & scriptDir & "\symbol_input.py" & Chr(34)

pageArg = "0"
If WScript.Arguments.Count > 0 Then
    pageArg = WScript.Arguments(0)
End If

cmd = "pythonw.exe " & pyScript & " --page " & pageArg
WshShell.Run cmd, 0, False