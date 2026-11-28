// 定义菜单 ID 常量，避免拼写错误
const MENU_ID = "open-in-browser-menu";

// 1. 插件安装或更新时的初始化逻辑
chrome.runtime.onInstalled.addListener(() => {
  // 防御性操作：先清空当前扩展创建的所有右键菜单，防止 ID 冲突报错
  chrome.contextMenus.removeAll(() => {
    // 检查清空操作是否报错
    if (chrome.runtime.lastError) {
      console.error("清空菜单失败:", chrome.runtime.lastError.message);
      return;
    }

    // 创建新的右键菜单
    chrome.contextMenus.create({
      id: MENU_ID,
      title: "Open this webpage in the browser",
      contexts: ["page"] // 仅在网页空白处显示
    }, () => {
      // 检查创建操作是否报错
      if (chrome.runtime.lastError) {
        console.error("创建菜单失败:", chrome.runtime.lastError.message);
      } else {
        console.log("右键菜单创建成功！");
      }
    });
  });
});

// 2. 监听右键菜单点击事件
chrome.contextMenus.onClicked.addListener((info, tab) => {
  if (info.menuItemId === MENU_ID) {
    const currentUrl = info.pageUrl;

    // 校验 1：确保 URL 存在
    if (!currentUrl) {
      console.warn("无法获取当前页面的 URL。");
      return;
    }

    // 校验 2：过滤掉不应处理的受限页面（可选，视具体业务逻辑而定）
    if (currentUrl.startsWith("chrome://") || currentUrl.startsWith("edge://")) {
      console.warn("当前页面是浏览器内部页面，可能无法正常操作。");
      // 依然可以尝试打开，但建议记录 warning
    }

    // 执行核心操作：在新标签页中打开该网页
    chrome.tabs.create({ 
      url: currentUrl,
      active: true // 确保新打开的标签页处于激活（前台）状态
    }, (newTab) => {
      // 检查标签页创建是否成功
      if (chrome.runtime.lastError) {
        console.error("打开新标签页失败:", chrome.runtime.lastError.message);
      } else {
        console.log(`成功在新标签页(ID: ${newTab.id})中打开: ${currentUrl}`);
      }
    });
  }
});