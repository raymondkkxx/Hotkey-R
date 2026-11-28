// 扩展安装或更新时注册右键菜单
chrome.runtime.onInstalled.addListener(() => {
  chrome.contextMenus.create({
    id: "copy-current-page-url",
    title: "复制当前页面链接",
    contexts: ["all"]
  });
});

// 监听菜单点击事件
chrome.contextMenus.onClicked.addListener(async (info, tab) => {
  if (info.menuItemId !== "copy-current-page-url") return;

  // 优先获取 info.pageUrl，保底使用 tab.url
  const targetUrl = info.pageUrl || tab?.url;
  if (!targetUrl) return;

  let copySuccess = false;

  // 1. 通过 Offscreen Document 写入剪贴板
  try {
    await setupOffscreenDocument("offscreen.html");
    const response = await chrome.runtime.sendMessage({
      type: "copy-to-clipboard",
      text: targetUrl
    });
    copySuccess = !!response?.success;
  } catch (err) {
    console.error("剪贴板写入失败:", err);
  }

  // 2. 在当前页面顶部弹出 Toast 提示
  if (tab?.id) {
    chrome.scripting
      .executeScript({
        target: { tabId: tab.id },
        func: renderToast,
        args: [copySuccess ? "已复制当前页面链接" : "复制失败，请重试"]
      })
      .catch(() => {
        // 若处于受限页面（如 chrome:// 系列内部页），降级为图标角标提示
        showBadge(copySuccess ? "OK" : "ERR");
      });
  }

  // 3. 扩展图标徽标提示（双重状态反馈）
  showBadge(copySuccess ? "OK" : "ERR");
});

// 确保 Offscreen 实例存在
async function setupOffscreenDocument(path) {
  if (chrome.runtime.getContexts) {
    const contexts = await chrome.runtime.getContexts({
      contextTypes: ["OFFSCREEN_DOCUMENT"]
    });
    if (contexts.length > 0) return;
  }

  try {
    await chrome.offscreen.createDocument({
      url: path,
      reasons: ["CLIPBOARD"],
      justification: "写入剪贴板"
    });
  } catch (err) {
    if (!err.message?.includes("Only a single offscreen")) {
      throw err;
    }
  }
}

// 扩展图标 Badge 反馈
function showBadge(text) {
  if (!chrome.action) return;
  chrome.action.setBadgeText({ text });
  chrome.action.setBadgeBackgroundColor({
    color: text === "OK" ? "#1a73e8" : "#ea4335"
  });
  setTimeout(() => {
    chrome.action.setBadgeText({ text: "" });
  }, 1500);
}

// 页面内顶部居中 Toast 提示逻辑
function renderToast(message) {
  const toastId = "__copy_url_toast_container__";
  const existingToast = document.getElementById(toastId);
  if (existingToast) existingToast.remove();

  const toast = document.createElement("div");
  toast.id = toastId;
  toast.textContent = message;

  Object.assign(toast.style, {
    position: "fixed",
    top: "24px",
    left: "50%",
    transform: "translateX(-50%) translateY(-20px)",
    backgroundColor: "rgba(32, 33, 36, 0.95)",
    color: "#ffffff",
    padding: "10px 22px",
    borderRadius: "24px",
    fontSize: "14px",
    fontWeight: "500",
    lineHeight: "1.4",
    zIndex: "2147483647",
    boxShadow: "0 6px 20px rgba(0, 0, 0, 0.3)",
    pointerEvents: "none",
    opacity: "0",
    transition: "opacity 0.22s cubic-bezier(0.4, 0, 0.2, 1), transform 0.22s cubic-bezier(0.4, 0, 0.2, 1)",
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'PingFang SC', sans-serif"
  });

  document.documentElement.appendChild(toast);

  requestAnimationFrame(() => {
    toast.style.opacity = "1";
    toast.style.transform = "translateX(-50%) translateY(0)";
  });

  setTimeout(() => {
    toast.style.opacity = "0";
    toast.style.transform = "translateX(-50%) translateY(-10px)";
    setTimeout(() => toast.remove(), 250);
  }, 1800);
}