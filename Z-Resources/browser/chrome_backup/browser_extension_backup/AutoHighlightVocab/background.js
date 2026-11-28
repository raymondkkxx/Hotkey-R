// ==========================================
// 1. 监听扩展图标点击，打开全屏大本营
// ==========================================
chrome.action.onClicked.addListener((tab) => {
  chrome.tabs.create({ url: chrome.runtime.getURL("manager.html") });
});

// ==========================================
// 2. 初始化与右键菜单注册
// ==========================================
chrome.runtime.onInstalled.addListener(() => {
  chrome.storage.local.get(['vocabulary', 'settings', 'unbackedCount', 'blacklists', 'whitelists', 'listMode'], (result) => {
    if (!result.vocabulary) chrome.storage.local.set({ vocabulary: {} });
    if (!result.settings) chrome.storage.local.set({ settings: { defaultView: 'week', uiOpacity: 0.85 } });
    
    // 初始化黑白名单设置
    if (!result.blacklists) chrome.storage.local.set({ blacklists: [] });
    if (!result.whitelists) chrome.storage.local.set({ whitelists: [] });
    if (!result.listMode) chrome.storage.local.set({ listMode: 'blacklist' }); 
    
    if (result.unbackedCount === undefined) {
      chrome.storage.local.set({ unbackedCount: 0, lastSnoozeTime: 0 });
    }
  });

  chrome.contextMenus.removeAll(() => {
    // 1. 仅在“选中文字”时展示 -> 当前场景唯一，直接露在最外层
    chrome.contextMenus.create({ 
      id: "ahv-add-to-vocab", 
      title: "➕ 加入生词大本营", 
      contexts: ["selection"] 
    });
    
    // 2. 仅在“点击网页背景/没有选文字”时展示 -> 当前场景唯一，直接露在最外层
    chrome.contextMenus.create({ 
      id: "ahv-open-manager", 
      title: "🚀 打开生词大本营", 
      contexts: ["page"] 
    });
  });
});
// ==========================================
// 3. 右键菜单与基础词形处理逻辑
// ==========================================
chrome.contextMenus.onClicked.addListener((info, tab) => {
  if (info.menuItemId === "ahv-add-to-vocab" && info.selectionText) {
    const rawWord = info.selectionText.trim();
    if (rawWord && /^[a-zA-Z\s\-']+$/.test(rawWord) && rawWord.split(/\s+/).length <= 10) {
      // 传递当前页面的 URL 作为来源网址
      addWordCoreLogic(rawWord, tab ? tab.id : null, null, tab ? tab.url : "");
    }
  }
  if (info.menuItemId === "ahv-open-manager") {
    chrome.tabs.create({ url: chrome.runtime.getURL("manager.html") });
  }
});

const irregularDict = {
  "be": ["am", "is", "are", "was", "were", "been", "being"], "go": ["goes", "went", "gone", "going"],
  "do": ["does", "did", "done", "doing"], "have": ["has", "had", "having"],
  "make": ["makes", "made", "making"], "take": ["takes", "took", "taken", "taking"],
  "see": ["sees", "saw", "seen", "seeing"], "come": ["comes", "came", "coming"],
  "get": ["gets", "got", "gotten", "getting"], "know": ["knows", "knew", "known", "knowing"],
  "give": ["gives", "gave", "given", "giving"], "find": ["finds", "found", "finding"],
  "think": ["thinks", "thought", "thinking"], "tell": ["tells", "told", "telling"],
  "become": ["becomes", "became", "becoming"], "show": ["shows", "showed", "shown", "showing"],
  "leave": ["leaves", "left", "leaving"], "feel": ["feels", "felt", "feeling"],
  "put": ["puts", "putting"], "bring": ["brings", "brought", "bringing"],
  "begin": ["begins", "began", "begun", "beginning"], "keep": ["keeps", "kept", "keeping"],
  "hold": ["holds", "held", "holding"], "write": ["writes", "wrote", "written", "writing"],
  "stand": ["stands", "stood", "standing"], "hear": ["hears", "heard", "hearing"],
  "let": ["lets", "letting"], "mean": ["means", "meant", "meaning"], "set": ["sets", "setting"],
  "meet": ["meets", "met", "meeting"], "run": ["runs", "ran", "running"],
  "pay": ["pays", "paid", "paying"], "sit": ["sits", "sat", "sitting"],
  "speak": ["speaks", "spoke", "spoken", "speaking"], "lie": ["lies", "lay", "lain", "lying"],
  "lead": ["leads", "led", "leading"], "read": ["reads", "reading"], 
  "grow": ["grows", "grew", "grown", "growing"], "lose": ["loses", "lost", "losing"],
  "fall": ["falls", "fell", "fallen", "falling"], "send": ["sends", "sent", "sending"],
  "build": ["builds", "built", "building"], "understand": ["understands", "understood", "understanding"],
  "draw": ["draws", "drew", "drawn", "drawing"], "break": ["breaks", "broke", "broken", "breaking"],
  "spend": ["spends", "spent", "spending"], "cut": ["cuts", "cutting"],
  "rise": ["rises", "rose", "risen", "rising"], "drive": ["drives", "drove", "driven", "driving"],
  "buy": ["buys", "bought", "buying"], "wear": ["wears", "wore", "worn", "wearing"],
  "choose": ["chooses", "chose", "chosen", "choosing"],
  "man": ["men"], "woman": ["women"], "child": ["children"], "tooth": ["teeth"], "foot": ["feet"], 
  "mouse": ["mice"], "person": ["people"], "leaf": ["leaves"], "half": ["halves"],
  "knife": ["knives"], "wife": ["wives"], "life": ["lives"], "potato": ["potatoes"], "tomato": ["tomatoes"]
};

function generateVariations(word) {
  word = word.toLowerCase().trim(); let variations = new Set([word]), baseWord = word;
  if (irregularDict[word]) irregularDict[word].forEach(v => variations.add(v));
  else {
    for (const [base, forms] of Object.entries(irregularDict)) {
      if (forms.includes(word)) { baseWord = base; variations.add(baseWord); forms.forEach(v => variations.add(v)); break; }
    }
  }
  let d = baseWord;
  if (d.length >= 2 && !d.includes(' ')) {
    variations.add(d + 's');
    if (d.match(/(s|sh|ch|x|o)$/)) variations.add(d + 'es');
    if (d.endsWith('y') && !/[aeiou]y$/.test(d)) { variations.add(d.slice(0, -1) + 'ies'); variations.add(d.slice(0, -1) + 'ied'); }
    else variations.add(d + 'ed');
    if (d.endsWith('e') && !d.endsWith('ee')) variations.add(d.slice(0, -1) + 'ing'); else variations.add(d + 'ing');
    if (/[bcdfghjklmnpqrstvwxyz]$/.test(d) && /[aeiou][bcdfghjklmnpqrstvwxyz]$/.test(d.slice(-2))) {
      variations.add(d + d.slice(-1) + 'ed'); variations.add(d + d.slice(-1) + 'ing');
    }
  }
  return { baseWord: baseWord, allForms: Array.from(variations) };
}

// 🌟 核心修改点：支持接收并保存 sourceUrl，同时自动给缺失 URL 的旧词条回填
function addWordCoreLogic(rawWord, senderTabId, sendResponseCallback = null, sourceUrl = "") {
  const { baseWord, allForms } = generateVariations(rawWord);
  chrome.storage.local.get(['vocabulary', 'unbackedCount', 'lastSnoozeTime'], (data) => {
    let vocab = data.vocabulary || {};
    let count = data.unbackedCount || 0; 
    let snoozeTime = data.lastSnoozeTime || 0;

    if (!vocab[baseWord]) {
      vocab[baseWord] = { 
        word: baseWord, 
        memo: "", 
        memos: [], 
        addTime: Date.now(), 
        updateTime: Date.now(), 
        forms: allForms,
        sourceUrl: sourceUrl || "" // 记录首次添加的网址
      };
      count += 1;

      chrome.storage.local.set({ vocabulary: vocab, unbackedCount: count }, () => {
        const now = Date.now();
        const shouldRemind = (count >= 15 && (now - snoozeTime > 24 * 60 * 60 * 1000));

        if (shouldRemind && !sendResponseCallback && senderTabId) {
           chrome.tabs.sendMessage(senderTabId, { action: 'SHOW_BACKUP_REMINDER' });
        }
        if (sendResponseCallback) {
           sendResponseCallback({ success: true, baseWord: baseWord, shouldRemind: shouldRemind });
        }
      });
    } else {
      // 🌟 回填机制：如果已存在的旧词没有 sourceUrl，且这次提供了有效网址，自动补全！
      if (!vocab[baseWord].sourceUrl && sourceUrl) {
        vocab[baseWord].sourceUrl = sourceUrl;
        chrome.storage.local.set({ vocabulary: vocab });
      }
      if (sendResponseCallback) sendResponseCallback({ success: false, message: 'exists', baseWord: baseWord });
    }
  });
}

// ==========================================
// 4. 后台消息通信接口
// ==========================================
chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
  if (request.action === 'ADD_WORD') {
    // 优先使用请求里的 sourceUrl，若无则从页面 tab 中读取
    const fromUrl = request.sourceUrl || (sender.tab ? sender.tab.url : "");
    addWordCoreLogic(request.word, sender.tab ? sender.tab.id : null, sendResponse, fromUrl);
    return true; 
  }
  
  if (request.action === 'ACTION_EXPORT_JSON') {
    chrome.storage.local.get(['vocabulary', 'settings', 'blacklists', 'whitelists', 'listMode'], (data) => {
      const jsonStr = JSON.stringify(data, null, 2);
      const base64Data = btoa(unescape(encodeURIComponent(jsonStr)));
      const dataUrl = `data:application/json;base64,${base64Data}`;
      const filename = `AHV_Backup_${new Date().toISOString().slice(0,10)}.json`;
      
      chrome.downloads.download({ url: dataUrl, filename: filename, saveAs: false }, () => {
        chrome.storage.local.set({ unbackedCount: 0, lastSnoozeTime: 0 });
      });
    });
    sendResponse({ success: true });
  }

  if (request.action === 'ACTION_SNOOZE_BACKUP') {
    chrome.storage.local.set({ lastSnoozeTime: Date.now() });
    sendResponse({ success: true });
  }
});