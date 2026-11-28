#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Lib\HttpHelper.ahk
; 说明: 统一 HTTP 请求工具，将 WinHttp 与内存级 UTF-8 二进制 Array 深度封装
; ==============================================================================

class HttpHelper {
    ; --- 发送 POST 请求 (支持纯文本/二进制流与同步/异步) ---
    static Post(url, payload, contentType := "text/plain;charset=UTF-8", isAsync := false, timeoutMs := 5000) {
        try {
            http := ComObject("WinHttp.WinHttpRequest.5.1")
            http.Open("POST", url, isAsync)
            http.SetRequestHeader("Content-Type", contentType)
            if (!isAsync) {
                http.SetTimeouts(2000, 2000, timeoutMs, timeoutMs)
            }

            ; 内存 UTF-8 安全安全数组流转换 (彻底规避乱码与字符截断)
            utf8BytesLen := StrPut(payload, "UTF-8") - 1
            safeArray := ComObjArray(0x11, utf8BytesLen)
            buf := Buffer(utf8BytesLen + 1)
            StrPut(payload, buf, "UTF-8")
            Loop utf8BytesLen {
                safeArray[A_Index - 1] := NumGet(buf, A_Index - 1, "UChar")
            }

            http.Send(safeArray)
            return isAsync ? true : http.ResponseText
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