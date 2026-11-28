chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
  if (message.type === "copy-to-clipboard") {
    try {
      const textarea = document.getElementById("copy-buffer");
      textarea.value = message.text || "";
      textarea.select();
      // 在拥有 clipboardWrite 权限的 offscreen 环境中执行复制
      const success = document.execCommand("copy");
      textarea.value = "";
      sendResponse({ success: success });
    } catch (err) {
      sendResponse({ success: false, error: err.message });
    }
  }
  return true;
});