#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Z-Lib\HttpHelper.ahk
; 说明: 统一 HTTP 请求工具，将 WinHttp、短超时对齐、异步保活与内存级 UTF-8 拷贝深度封装
; ==============================================================================

class HttpHelper {
    static asyncKeepAlive := []
    static asyncCleanFn   := ""

    ; --- 保留异步 WinHttp 实例直至请求发出完成，避免局部变量析构提前中止回环请求 ---
    static RetainAsyncRequest(http) {
        this.asyncKeepAlive.Push(http)
        if (this.asyncKeepAlive.Length > 16)
            this.asyncKeepAlive.RemoveAt(1)
        if (this.asyncCleanFn == "")
            this.asyncCleanFn := () => HttpHelper.ClearAsyncRequests()
        SetTimer(this.asyncCleanFn, -2000)
    }

    static ClearAsyncRequests() {
        this.asyncKeepAlive := []
    }

    ; --- 发送 POST 请求 (支持纯文本/二进制流与同步/异步) ---
    static Post(url, payload, contentType := "text/plain;charset=UTF-8", isAsync := false, timeoutMs := 5000) {
        try {
            tMs := Max(20, Round(Number(timeoutMs)))
            resolveMs := Min(tMs, 2000)
            connectMs := Min(tMs, 2000)

            http := ComObject("WinHttp.WinHttpRequest.5.1")
            http.Open("POST", url, isAsync)
            http.SetRequestHeader("Content-Type", contentType)
            http.SetTimeouts(resolveMs, connectMs, tMs, tMs)

            ; 内存 UTF-8 安全数组流转换 (优先 RtlMoveMemory 整块拷贝，失败回退逐字节写入)
            utf8BytesLen := Max(0, StrPut(payload, "UTF-8") - 1)
            safeArray := ComObjArray(0x11, utf8BytesLen)
            if (utf8BytesLen > 0) {
                buf := Buffer(utf8BytesLen + 1)
                StrPut(payload, buf, "UTF-8")
                psa := ComObjValue(safeArray)
                pvData := 0
                if (DllCall("OleAut32\SafeArrayAccessData", "Ptr", psa, "Ptr*", &pvData) == 0 && pvData) {
                    try {
                        DllCall("Kernel32\RtlMoveMemory", "Ptr", pvData, "Ptr", buf.Ptr, "UPtr", utf8BytesLen)
                    } finally {
                        DllCall("OleAut32\SafeArrayUnaccessData", "Ptr", psa)
                    }
                } else {
                    Loop utf8BytesLen {
                        safeArray[A_Index - 1] := NumGet(buf, A_Index - 1, "UChar")
                    }
                }
            }

            http.Send(safeArray)
            if (isAsync) {
                this.RetainAsyncRequest(http)
                return true
            }
            return http.ResponseText
        } catch {
            return ""
        }
    }

    ; --- 发送 JSON POST 请求 ---
    static PostJson(url, jsonString, isAsync := false, timeoutMs := 15000) {
        return this.Post(url, jsonString, "application/json; charset=utf-8", isAsync, timeoutMs)
    }

    ; --- 字符串安全 JSON 转义 ---
    static EscapeJson(text) {
        safeText := StrReplace(text, "\", "\\")
        safeText := StrReplace(safeText, '"', '\"')
        safeText := StrReplace(safeText, "`n", "\n")
        safeText := StrReplace(safeText, "`r", "\r")
        safeText := StrReplace(safeText, "`t", "\t")
        safeText := StrReplace(safeText, Chr(8), "\b")
        safeText := StrReplace(safeText, Chr(12), "\f")
        return RegExReplace(safeText, "[\x00-\x07\x0B\x0E-\x1F]", "")
    }

    ; --- JSON 返回解析 (优先 htmlfile，失败时正则回退容错) ---
    static ParseJsonResult(jsonStr) {
        try {
            html := ComObject("htmlfile")
            html.write("<meta http-equiv='X-UA-Compatible' content='IE=edge'>")
            return html.parentWindow.JSON.parse(jsonStr).result
        } catch {
            if RegExMatch(jsonStr, 's)"result"\s*:\s*"(.*?)(?<!\\)"', &m) {
                res := m[1]
                res := StrReplace(res, "\n", "`n")
                res := StrReplace(res, "\r", "`r")
                res := StrReplace(res, "\t", "`t")
                res := StrReplace(res, '\"', '"')
                res := StrReplace(res, "\\", "\")
                return res
            }
            return ""
        }
    }
}