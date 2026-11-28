// ==========================================
// 🎯 图标位置配置区
// ==========================================
const ICON_OFFSET_X = 15; 
const ICON_OFFSET_Y = 15; 

let vocabMap = {};         
let formToBaseMap = {};    
let combinedRegex = null;  

let addIconElement = null; 
let hoverCardElement = null; 
let isCardLocked = false;  
let currentHoveredBaseWord = ""; 
let hideAddIconTimeout = null; 
let isExtensionEnabled = true;

// ==========================================
// 1. 初始化与数据加载
// ==========================================
function init() {
  checkListRules(() => {
    if (!isExtensionEnabled) return;
    buildUIElements();
    loadVocabulary(() => {
      requestIdleCallback(() => highlightDOM(document.body));
      observeDynamicContent(); 
    });
  });
}

function checkListRules(callback) {
  chrome.storage.local.get(['blacklists', 'whitelists', 'listMode'], (data) => {
    const currentDomain = window.location.hostname;
    const mode = data.listMode || 'blacklist';
    const blacklists = data.blacklists || [];
    const whitelists = data.whitelists || [];

    if (mode === 'blacklist') {
      isExtensionEnabled = !blacklists.some(domain => currentDomain.includes(domain));
    } else {
      isExtensionEnabled = whitelists.some(domain => currentDomain.includes(domain));
    }
    callback();
  });
}

function loadVocabulary(callback) {
  chrome.storage.local.get(['vocabulary'], (data) => {
    vocabMap = data.vocabulary || {};
    buildMapsAndRegex();
    if (callback) callback();
  });
}

function buildMapsAndRegex() {
  formToBaseMap = {};
  let allForms = [];
  
  for (const [baseWord, details] of Object.entries(vocabMap)) {
    const forms = details.forms || [baseWord];
    forms.forEach(form => {
      formToBaseMap[form.toLowerCase()] = baseWord;
      allForms.push(form.toLowerCase());
    });
  }

  if (allForms.length > 0) {
    allForms = [...new Set(allForms)].sort((a, b) => b.length - a.length);
    combinedRegex = new RegExp(`\\b(${allForms.join('|')})\\b`, 'gi');
  } else {
    combinedRegex = null;
  }
}

// ==========================================
// 2. DOM 高亮引擎 (TreeWalker)
// ==========================================
function highlightDOM(rootElement) {
  if (!combinedRegex || !rootElement) return 0; 

  const walker = document.createTreeWalker(rootElement, NodeFilter.SHOW_TEXT, {
    acceptNode: function(node) {
      if (!node.parentNode) return NodeFilter.FILTER_REJECT;
      const parentName = node.parentNode.nodeName.toUpperCase();
      if (['SCRIPT', 'STYLE', 'NOSCRIPT', 'TEXTAREA', 'INPUT', 'AHV-WORD'].includes(parentName)) {
        return NodeFilter.FILTER_REJECT;
      }
      return NodeFilter.FILTER_ACCEPT;
    }
  });

  const nodesToProcess = [];
  while (walker.nextNode()) nodesToProcess.push(walker.currentNode);

  nodesToProcess.forEach(node => {
    const text = node.nodeValue;
    if (!text || !text.trim()) return; 

    combinedRegex.lastIndex = 0; 
    let match;
    let lastIndex = 0;
    let hasMatch = false;
    
    const fragment = document.createDocumentFragment();

    while ((match = combinedRegex.exec(text)) !== null) {
      hasMatch = true;
      if (match.index > lastIndex) {
        fragment.appendChild(document.createTextNode(text.substring(lastIndex, match.index)));
      }
      const wordEl = document.createElement('ahv-word');
      const matchedWord = match[0];
      const baseWord = formToBaseMap[matchedWord.toLowerCase()] || matchedWord.toLowerCase();
      
      wordEl.textContent = matchedWord;
      wordEl.setAttribute('data-baseword', baseWord);
      fragment.appendChild(wordEl);
      lastIndex = combinedRegex.lastIndex;
    }

    if (hasMatch) {
      if (lastIndex < text.length) {
        fragment.appendChild(document.createTextNode(text.substring(lastIndex)));
      }
      if (node.parentNode) {
        node.parentNode.replaceChild(fragment, node);
      }
    }
  });
}

function unhighlightWord(baseWord) {
  const elements = document.querySelectorAll(`ahv-word[data-baseword="${baseWord}"]`);
  elements.forEach(el => {
    const textNode = document.createTextNode(el.textContent);
    if (el.parentNode) el.parentNode.replaceChild(textNode, el);
  });
}

// ==========================================
// 3. Markdown 渲染引擎
// ==========================================
function parseMarkdown(text) {
  if (!text) return "";
  let html = text.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  const lines = html.split('\n');
  let inUl = false, inOl = false, res = [];

  const closeLists = () => {
    if (inUl) { res.push("</ul>"); inUl = false; }
    if (inOl) { res.push("</ol>"); inOl = false; }
  };

  lines.forEach(line => {
    const trimmed = line.trim();
    if (/^(---|\*\*\*|___){1,}$/.test(trimmed)) { closeLists(); res.push("<hr>"); return; }
    if (/^#{1,6}\s*/.test(trimmed)) {
      closeLists();
      const level = Math.min(trimmed.match(/^#+/)[0].length, 4);
      res.push(`<h${level}>${trimmed.replace(/^#{1,6}\s*/, "")}</h${level}>`);
      return;
    }
    if (/^&gt;\s*(.*)/.test(trimmed)) { closeLists(); res.push(trimmed.replace(/^&gt;\s*(.*)/, "<blockquote>$1</blockquote>")); return; }
    if (/^[-*+]\s+(.*)/.test(trimmed)) {
      if (inOl) { res.push("</ol>"); inOl = false; }
      if (!inUl) { res.push("<ul>"); inUl = true; }
      res.push(trimmed.replace(/^[-*+]\s+(.*)/, "<li>$1</li>"));
      return;
    }
    if (/^\d+\.\s+(.*)/.test(trimmed)) {
      if (inUl) { res.push("</ul>"); inUl = false; }
      if (!inOl) { res.push("<ol>"); inOl = true; }
      res.push(trimmed.replace(/^\d+\.\s+(.*)/, "<li>$1</li>"));
      return;
    }
    closeLists(); res.push(line);
  });
  closeLists();
  html = res.join('\n');
  html = html.replace(/\*\*\*([^*]+)\*\*\*/g, "<strong><em>$1</em></strong>");
  html = html.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
  html = html.replace(/\*([^*]+)\*/g, "<em>$1</em>");
  html = html.replace(/~~([^~]+)~~/g, "<del>$1</del>");
  html = html.replace(/`([^`]+)`/g, "<code>$1</code>");
  html = html.replace(/\[([^\]]+)\]\(([^)]+)\)/g, '<a href="$2" target="_blank" style="color:#FF5E00;">$1</a>');
  html = html.replace(/\n(?=<\/?(h1|h2|h3|h4|ul|ol|li|blockquote|hr))/g, "");
  html = html.replace(/(<\/(h1|h2|h3|h4|ul|ol|li|blockquote|hr)>)\n/g, "$1");
  html = html.replace(/\n/g, "<br>");
  return html;
}

// ==========================================
// 4. 构建注入的 UI (包含右上角跳转按钮)
// ==========================================
function buildUIElements() {
  if (!document.body || document.getElementById('ahv-hover-card')) return;

  addIconElement = document.createElement('img');
  addIconElement.id = 'ahv-add-icon';
  addIconElement.src = chrome.runtime.getURL('add_icon.png'); 
  addIconElement.title = "添加到生词本";
  document.body.appendChild(addIconElement);

  hoverCardElement = document.createElement('div');
  hoverCardElement.id = 'ahv-hover-card';
  hoverCardElement.innerHTML = `
    <div class="ahv-header">
      <span class="ahv-word-title"></span>
      <div class="ahv-header-actions">
        <span class="ahv-btn-jump-url" title="跳转至原始网页 (Open Source URL)">🧭</span>
        <span class="ahv-btn-delete-word" title="删除该词 (Delete)">🗑️</span>
      </div>
    </div>
    <button id="ahv-btn-add-memo">➕ 新增备注卡片 (Ctrl+Enter保存)</button>
    <div id="ahv-memos-container"></div>
  `;
  document.body.appendChild(hoverCardElement);

  hoverCardElement.querySelector('.ahv-btn-delete-word').addEventListener('click', (e) => {
    e.stopPropagation();
    deleteWord(currentHoveredBaseWord);
  });
  
  // 🌟 绑定点击跳转至来源网页事件
  hoverCardElement.querySelector('.ahv-btn-jump-url').addEventListener('click', (e) => {
    e.stopPropagation();
    const wordData = vocabMap[currentHoveredBaseWord];
    if (wordData && wordData.sourceUrl && wordData.sourceUrl.includes('://')) {
      window.open(wordData.sourceUrl, '_blank');
    } else {
      alert("⚠️ 该词条没有记录来源网页（可能为旧版本录入或手动录入）。\n\n💡 提示：在页面中选中该词右键再次添加一次，系统会自动补录网址！");
    }
  });

  hoverCardElement.querySelector('#ahv-btn-add-memo').addEventListener('click', (e) => {
    e.stopPropagation();
    appendMemoEditBox("");
  });
  hoverCardElement.addEventListener('mouseleave', () => {
    if (!isCardLocked) hideHoverCard();
  });
}

function getCleanText(e) {
  let text = "";
  if (e && e.target && (e.target.tagName === 'TEXTAREA' || e.target.tagName === 'INPUT')) {
    try {
      const start = e.target.selectionStart;
      const end = e.target.selectionEnd;
      if (start !== undefined && end !== undefined && start !== end) {
        text = e.target.value.substring(start, end);
      }
    } catch (err) {} 
  }
  if (!text) {
    const selection = window.getSelection();
    text = selection.toString();
  }
  text = text.trim();
  text = text.replace(/^[^a-zA-Z]+|[^a-zA-Z]+$/g, '');
  return text;
}

document.addEventListener('mouseup', (e) => {
  if (!hoverCardElement || !addIconElement || !isExtensionEnabled) return; 
  if (e.target.closest('#ahv-hover-card') || e.target.closest('#ahv-add-icon') || e.target.closest('#ahv-backup-reminder')) return;

  setTimeout(() => {
    const text = getCleanText(e);
    if (text.length > 0 && /^[a-zA-Z\s\-']+$/.test(text) && text.split(/\s+/).length <= 10) {
      if (!formToBaseMap[text.toLowerCase()]) { showAddIcon(e, text); return; }
    }
    hideAddIcon();
  }, 10);
});

function showAddIcon(mouseEvent, word) {
  if (!addIconElement) return;
  clearTimeout(hideAddIconTimeout);
  addIconElement.style.left = `${mouseEvent.pageX + ICON_OFFSET_X}px`;
  addIconElement.style.top = `${mouseEvent.pageY + ICON_OFFSET_Y}px`;
  addIconElement.style.display = 'block';
  
  addIconElement.onclick = (e) => {
    e.stopPropagation(); window.getSelection().removeAllRanges(); 
    addWordToVocabulary(word); hideAddIcon();
  };
  hideAddIconTimeout = setTimeout(() => { hideAddIcon(); }, 5000);
}

function hideAddIcon() { if (addIconElement) addIconElement.style.display = 'none'; }

document.addEventListener('keydown', (e) => {
  if (!isExtensionEnabled) return;
  if (e.altKey && e.key.toLowerCase() === 'v') {
    const text = getCleanText(document.activeElement ? {target: document.activeElement} : null);
    if (text.length > 0 && /^[a-zA-Z\s\-']+$/.test(text) && text.split(/\s+/).length <= 10) {
      window.getSelection().removeAllRanges(); addWordToVocabulary(text); hideAddIcon();
    }
  }
});

document.addEventListener('mouseover', (e) => {
  if (isCardLocked || !isExtensionEnabled) return; 
  if (e.target.tagName && e.target.tagName.toLowerCase() === 'ahv-word') showHoverCard(e.target, e.target.getAttribute('data-baseword'), false);
});

document.addEventListener('mouseout', (e) => {
  if (isCardLocked || !hoverCardElement || !isExtensionEnabled) return;
  if (e.target.tagName && e.target.tagName.toLowerCase() === 'ahv-word') {
    setTimeout(() => {
      if (!hoverCardElement.matches(':hover') && !e.target.matches(':hover')) hideHoverCard();
    }, 100);
  }
});

document.addEventListener('click', (e) => {
  if (!isExtensionEnabled) return;
  if (isCardLocked && hoverCardElement && !e.target.closest('#ahv-hover-card')) { saveMemoAndClose(); return; }
  if (e.target.tagName && e.target.tagName.toLowerCase() === 'ahv-word') {
    e.stopPropagation(); showHoverCard(e.target, e.target.getAttribute('data-baseword'), true); 
  } else hideAddIcon(); 
});

function getWordMemos(wordData) {
  if (wordData.memos && Array.isArray(wordData.memos) && wordData.memos.length > 0) return wordData.memos;
  if (wordData.memo && wordData.memo.trim()) return [wordData.memo.trim()];
  return [];
}

function showHoverCard(targetElement, baseWord, lockForEdit) {
  if (!hoverCardElement) return;
  currentHoveredBaseWord = baseWord; isCardLocked = lockForEdit;
  const wordData = vocabMap[baseWord]; if (!wordData) return;

  const titleEl = hoverCardElement.querySelector('.ahv-word-title');
  const btnAddMemo = hoverCardElement.querySelector('#ahv-btn-add-memo');
  const btnJump = hoverCardElement.querySelector('.ahv-btn-jump-url');
  const container = hoverCardElement.querySelector('#ahv-memos-container');

  titleEl.textContent = baseWord; container.innerHTML = "";
  const memos = getWordMemos(wordData);
  
  // 根据 URL 是否有效来改变图标透明度
  if (wordData.sourceUrl && wordData.sourceUrl.includes('://')) {
    btnJump.style.opacity = '0.75';
    btnJump.title = '打开最初保存的网址: ' + wordData.sourceUrl;
  } else {
    btnJump.style.opacity = '0.25';
    btnJump.title = '无源网页记录';
  }

  if (lockForEdit) {
    btnAddMemo.style.display = 'block'; hoverCardElement.classList.add('locked');
    if (memos.length === 0) appendMemoEditBox(""); else memos.forEach(text => appendMemoEditBox(text));
  } else {
    btnAddMemo.style.display = 'none'; hoverCardElement.classList.remove('locked');
    if (memos.length === 0) {
      const emptyCard = document.createElement('div'); emptyCard.className = 'ahv-memo-card';
      emptyCard.style.color = '#888'; emptyCard.textContent = "暂无备注，点击单词添加...";
      container.appendChild(emptyCard);
    } else {
      memos.forEach(text => {
        const cardEl = document.createElement('div'); cardEl.className = 'ahv-memo-card';
        cardEl.innerHTML = parseMarkdown(text); container.appendChild(cardEl);
      });
    }
  }

  const rect = targetElement.getBoundingClientRect();
  hoverCardElement.style.display = 'block';
  
  let top = rect.bottom + window.scrollY + 8;
  if (rect.bottom + 220 > window.innerHeight) top = rect.top + window.scrollY - hoverCardElement.offsetHeight - 8;
  hoverCardElement.style.left = `${rect.left + window.scrollX}px`; hoverCardElement.style.top = `${top}px`;
}

function appendMemoEditBox(initialText = "") {
  const container = hoverCardElement.querySelector('#ahv-memos-container');
  const itemEl = document.createElement('div'); itemEl.className = 'ahv-memo-edit-item';
  itemEl.innerHTML = `
    <textarea placeholder="输入心得/备注 (Markdown语法，Ctrl+Enter保存)...">${initialText}</textarea>
    <span class="ahv-memo-item-delete" title="删除当前框">🗑️</span>
  `;
  itemEl.querySelector('.ahv-memo-item-delete').addEventListener('click', (e) => {
    e.stopPropagation(); itemEl.remove();
  });
  const textarea = itemEl.querySelector('textarea');
  textarea.addEventListener('keydown', (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') { e.preventDefault(); saveMemoAndClose(); }
  });
  container.appendChild(itemEl); setTimeout(() => textarea.focus(), 30);
}

function hideHoverCard() { if (hoverCardElement) { hoverCardElement.style.display = 'none'; isCardLocked = false; } }

// ==========================================
// 5. 数据操作 (附加当前网址记录 sourceUrl)
// ==========================================
function addWordToVocabulary(word) {
  if (!chrome.runtime?.id) return; 

  chrome.runtime.sendMessage({ 
    action: 'ADD_WORD', 
    word: word, 
    sourceUrl: window.location.href // 自动附加当前网址
  }, (response) => {
    if (chrome.runtime.lastError) return;
    if (response && response.success) {
      if (response.shouldRemind) showBackupReminderPopup();
    }
  });
}

function deleteWord(baseWord) {
  chrome.storage.local.get(['vocabulary'], (data) => {
    let vocab = data.vocabulary || {};
    delete vocab[baseWord];
    chrome.storage.local.set({ vocabulary: vocab }, () => { unhighlightWord(baseWord); hideHoverCard(); });
  });
}

function saveMemoAndClose() {
  if (!isCardLocked || !hoverCardElement) return;
  const textareas = hoverCardElement.querySelectorAll('.ahv-memo-edit-item textarea');
  const newMemos = Array.from(textareas).map(ta => ta.value.trim()).filter(val => val !== "");
  
  if (vocabMap[currentHoveredBaseWord]) {
    vocabMap[currentHoveredBaseWord].memos = newMemos;
    vocabMap[currentHoveredBaseWord].memo = newMemos.join("\n\n");
    vocabMap[currentHoveredBaseWord].updateTime = Date.now();
  }

  chrome.storage.local.get(['vocabulary'], (data) => {
    let vocab = data.vocabulary || {};
    if (vocab[currentHoveredBaseWord]) {
      vocab[currentHoveredBaseWord].memos = newMemos;
      vocab[currentHoveredBaseWord].memo = newMemos.join("\n\n");
      vocab[currentHoveredBaseWord].updateTime = Date.now();
      chrome.storage.local.set({ vocabulary: vocab });
    }
  });
  hideHoverCard();
}

chrome.storage.onChanged.addListener((changes, namespace) => {
  if (namespace === 'local') {
    if (changes.vocabulary) {
      const oldVocab = changes.vocabulary.oldValue || {};
      const newVocab = changes.vocabulary.newValue || {};
      vocabMap = newVocab;
      
      for (let word in oldVocab) { if (!newVocab[word]) unhighlightWord(word); }
      let hasNewWord = Object.keys(newVocab).length > Object.keys(oldVocab).length;
      if (hasNewWord && isExtensionEnabled) {
          buildMapsAndRegex();
          requestIdleCallback(() => highlightDOM(document.body));
      }
    }
    if (changes.blacklists || changes.whitelists || changes.listMode) {
       checkListRules(() => {
          if (isExtensionEnabled) {
             if(Object.keys(vocabMap).length === 0) {
                 loadVocabulary(() => requestIdleCallback(() => highlightDOM(document.body)));
             } else {
                 requestIdleCallback(() => highlightDOM(document.body));
             }
          }
       });
    }
  }
});

function observeDynamicContent() {
  const observer = new MutationObserver((mutations) => {
    if (!isExtensionEnabled) return;
    const addedNodes = [];
    mutations.forEach(mutation => {
      mutation.addedNodes.forEach(node => {
          if (node.nodeType === Node.ELEMENT_NODE || node.nodeType === Node.TEXT_NODE) {
              addedNodes.push(node);
          }
      });
    });

    if (addedNodes.length > 0) {
        requestIdleCallback(() => {
           addedNodes.forEach(node => {
               if(node.isConnected) highlightDOM(node);
           });
        });
    }
  });
  observer.observe(document.body, { childList: true, subtree: true });
}

chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
  if (request.action === 'SHOW_BACKUP_REMINDER' && isExtensionEnabled) showBackupReminderPopup();
});

function showBackupReminderPopup() {
  let el = document.getElementById('ahv-backup-reminder');
  if (!el) {
    el = document.createElement('div');
    el.id = 'ahv-backup-reminder';
    el.innerHTML = `
      <h3>📦 及时备份提醒</h3>
      <p>您近期积累了 15 个以上的新生词。为防止数据意外丢失，建议您立即进行一次完整的 JSON 备份！</p>
      <div class="ahv-reminder-btns">
        <button class="ahv-reminder-btn ahv-btn-confirm" id="ahv-rem-confirm">立即导出</button>
        <button class="ahv-reminder-btn ahv-btn-cancel" id="ahv-rem-cancel">明天再说</button>
      </div>
    `;
    document.body.appendChild(el);

    document.getElementById('ahv-rem-confirm').addEventListener('click', () => {
      chrome.runtime.sendMessage({ action: 'ACTION_EXPORT_JSON' });
      el.style.display = 'none';
    });
    document.getElementById('ahv-rem-cancel').addEventListener('click', () => {
      chrome.runtime.sendMessage({ action: 'ACTION_SNOOZE_BACKUP' });
      el.style.display = 'none';
    });
  }
  el.style.display = 'block';
}

init();