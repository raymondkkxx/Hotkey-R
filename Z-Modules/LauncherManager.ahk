#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Modules\LauncherManager.ahk
; 说明: 程序与文件夹自定义快捷键动态挂载引擎 (支持动态路径占位符与环境变量展开)
; ==============================================================================

class LauncherManager {
    static registeredHotkeys := []

    ; --- 启动时初始化并挂载所有已启用的自定义快捷键 ---
    static Init() {
        global PATH_LauncherConfigs
        configs := this.LoadConfigs(PATH_LauncherConfigs)
        this.RegisterAll(configs)
    }

    ; --- 动态展开 ${PROJECT_ROOT} / ${DESKTOP} /${LOCALAPPDATA} 及 %ENV% 路径变量 ---
    static ExpandPathVars(rawPath) {
        res := Trim(String(rawPath), " `t`r`n")
        if (res == "")
            return ""

        tokens := Map(
            "${PROJECT_ROOT}",      A_ScriptDir,
            "${DESKTOP}",           A_Desktop,
            "${USERPROFILE}",       EnvGet("USERPROFILE"),
            "${LOCALAPPDATA}",      EnvGet("LOCALAPPDATA"),
            "${APPDATA}",           EnvGet("APPDATA"),
            "${PROGRAMDATA}",       EnvGet("ProgramData"),
            "${PROGRAMFILES}",      A_ProgramFiles,
            "${PROGRAMFILES(X86)}", EnvGet("ProgramFiles(x86)"),
            "${WINDIR}",            A_WinDir
        )

        for token, val in tokens {
            if (val != "" && InStr(res, token)) {
                res := StrReplace(res, token, val)
            }
        }

        ; 兼容标准 Windows %VAR% 环境变量写法
        pos := 1
        while RegExMatch(res, "%([A-Za-z0-9_()-]+)%", &m, pos) {
            envVal := EnvGet(m[1])
            if (envVal != "") {
                res := StrReplace(res, m[0], envVal)
                pos := 1
            } else {
                pos := m.Pos + m.Len
            }
        }

        return res
    }

    ; --- 读取并解析 launcher_configs.json ---
    static LoadConfigs(cfgPath) {
        configs := []
        if !FileExist(cfgPath)
            return configs

        content := ""
        try content := FileRead(cfgPath, "UTF-8")
        if (content == "")
            return configs

        ; 1. 优先使用 Windows htmlfile COM 原生 JSON.parse
        try {
            html := ComObject("htmlfile")
            html.write("<meta http-equiv='X-UA-Compatible' content='IE=edge'>")
            jsObj := html.parentWindow.JSON.parse(content)
            len := jsObj.length
            Loop len {
                item := jsObj[A_Index - 1]
                name := String(item.name)
                prefix := String(item.prefix)
                key := String(item.key)
                type := String(item.type)
                target := this.ExpandPathVars(String(item.target))
                enabled := (item.enabled == true)

                if (prefix != "" && key != "" && target != "") {
                    configs.Push({
                        name: name,
                        prefix: prefix,
                        key: key,
                        type: type,
                        target: target,
                        enabled: enabled
                    })
                }
            }
            if (configs.Length > 0)
                return configs
        }

        ; 2. 兜底回退：正则健壮容错解析器
        return this.ParseJsonFallback(content)
    }

    ; --- 正则容错解析 ---
    static ParseJsonFallback(content) {
        configs := []
        pos := 1
        while RegExMatch(content, 's)\{([^{}]+)\}', &blockMatch, pos) {
            block := blockMatch[1]
            pos := blockMatch.Pos + blockMatch.Len

            name := "", prefix := "", key := "", type := "folder", target := "", enabled := true
            if RegExMatch(block, '"name"\s*:\s*"([^"]+)"', &m)
                name := m[1]
            if RegExMatch(block, '"prefix"\s*:\s*"([^"]+)"', &m)
                prefix := StrReplace(m[1], "\\", "\")
            if RegExMatch(block, '"key"\s*:\s*"([^"]+)"', &m)
                key := m[1]
            if RegExMatch(block, '"type"\s*:\s*"([^"]+)"', &m)
                type := m[1]
            if RegExMatch(block, '"target"\s*:\s*"([^"]+)"', &m) {
                target := this.ExpandPathVars(StrReplace(m[1], "\\", "\"))
            }
            if RegExMatch(block, '"enabled"\s*:\s*(true|false)', &m)
                enabled := (StrLower(m[1]) == "true")

            if (prefix != "" && key != "" && target != "") {
                configs.Push({
                    name: name,
                    prefix: prefix,
                    key: key,
                    type: type,
                    target: target,
                    enabled: enabled
                })
            }
        }
        return configs
    }

    ; --- 批量动态注册热键 (严格限定 F2 / ` / \ 三种前缀) ---
    static RegisterAll(configs) {
        this.registeredHotkeys := []

        for item in configs {
            if (!item.enabled)
                continue

            prefix := item.prefix

            if (StrLower(prefix) == "f2") {
                prefix := "F2"
            } else if (prefix == "``" || prefix == "````") {
                prefix := "``"
            } else if (prefix == "\") {
                prefix := "\"
            } else {
                continue
            }

            hotkeyStr := prefix . " & " . item.key

            try {
                Hotkey(hotkeyStr, ((taskItem, *) => LauncherManager.LaunchItem(taskItem)).Bind(item), "On")
                this.registeredHotkeys.Push(hotkeyStr)
            } catch {
                ; 忽略单个按键注册异常，保障其它快捷键正常使用
            }
        }
    }

    ; --- 核心执行路由：区分文件夹资源管理器与程序调起 ---
    static LaunchItem(item) {
        target := this.ExpandPathVars(item.target)
        if (target == "")
            return

        isFolder := (StrLower(item.type) == "folder") || InStr(FileExist(target), "D")

        if (isFolder) {
            if !FileExist(target) {
                SysUtils.ShowTip("Folder does not exist:`n" . target, -2000)
                return
            }
            try {
                Run('explorer.exe "' . target . '"')
            } catch as err {
                SysUtils.ShowTip("Failed to open folder: " . err.Message, -2000)
            }
            return
        }

        SysUtils.SmartRun(target)
    }
}