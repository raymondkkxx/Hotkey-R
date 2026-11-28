Set fso = CreateObject("Scripting.FileSystemObject")
curDir = fso.GetParentFolderName(WScript.ScriptFullName)
Set WshShell = CreateObject("WScript.Shell")
WshShell.CurrentDirectory = curDir
WshShell.Run "pythonw.exe """ & curDir & "\xiaohongshu_prompt_manager.py""", 0, False