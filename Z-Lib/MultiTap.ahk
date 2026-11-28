#Requires AutoHotkey v2.0
; ==============================================================================
; 文件: Lib\MultiTap.ahk
; 说明: 键盘与鼠标按键多击判定引擎、长按判定与硬件连发拦截状态锁
; ==============================================================================

class MultiTap {
    static stateMap := Map()

    static Register(key, targetCount, callback, maxInterval := 280, maxHoldTime := 200, holdCallback := "", holdTriggerTime := 400) {
        this.stateMap[key] := { count: 0, lastTime: 0, triggered: false }

        Hotkey("~" . key, (*) => this.ProcessTap(key, targetCount, callback, maxInterval, maxHoldTime, holdCallback, holdTriggerTime))
    }

    static ProcessTap(k, target, cb, maxIntervalMs, maxHoldMs, holdCb, holdTriggerMs) {
        global g_SuppressD
        st := this.stateMap[k]
        pressTime := A_TickCount
        cleanKey := RegExReplace(k, "^[~$*!^+#]+")

        isReleased := KeyWait(cleanKey, "T" . (maxHoldMs / 1000))
        if (!isReleased) {
            st.count := 0          
            st.lastTime := 0       
            st.triggered := false

            if (holdCb != "") {
                if (cleanKey = "d") {
                    g_SuppressD := true
                }
                
                remainingWait := (holdTriggerMs > maxHoldMs) ? (holdTriggerMs - maxHoldMs) : 0
                isHoldConfirmed := !KeyWait(cleanKey, "T" . (remainingWait / 1000))
                
                if (isHoldConfirmed) {
                    if (Type(holdCb) == "String")
                        %holdCb%()
                    else
                        holdCb()
                }
                
                KeyWait(cleanKey)  
                Sleep(50)
                if (cleanKey = "d") {
                    g_SuppressD := false
                }
            } else {
                KeyWait(cleanKey)  
            }
            return
        }

        diff := (st.lastTime == 0) ? 0 : (pressTime - st.lastTime)
        if (st.lastTime == 0 || diff > maxIntervalMs || st.triggered) {
            st.count := 1
            st.triggered := false
        } else {
            st.count++
        }
        st.lastTime := pressTime

        if (st.count >= target) {
            st.triggered := true
            st.count := 0
            st.lastTime := 0
            
            if (cb != "") {
                if (Type(cb) == "String")
                    %cb%()
                else
                    cb()
            }
        }
    }
}

; --- d 键长按清空剪贴板期间的硬件连发拦截守卫 ---
#HotIf g_SuppressD
*d::return
#HotIf

; 全局别名
RegisterMultiTap(key, targetCount, callback, maxInterval := 280, maxHoldTime := 200, holdCallback := "", holdTriggerTime := 400) {
    MultiTap.Register(key, targetCount, callback, maxInterval, maxHoldTime, holdCallback, holdTriggerTime)
}