Set objShell = CreateObject("WScript.Shell")
Set objFso = CreateObject("Scripting.FileSystemObject")
scriptDir = objFso.GetParentFolderName(WScript.ScriptFullName)
' 切换到脚本所在目录，确保脚本内部的相对路径和同级缓存文件正常读取
objShell.CurrentDirectory = scriptDir
' 参数 0 代表隐藏窗口运行，False 代表不等待脚本执行完毕就立刻返回
objShell.Run "python """ & scriptDir & "\quickopenURL.py""", 0, False
Set objFso = Nothing
Set objShell = Nothing