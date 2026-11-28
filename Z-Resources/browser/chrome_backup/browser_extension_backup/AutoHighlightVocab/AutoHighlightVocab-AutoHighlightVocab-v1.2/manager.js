// ==========================================
// 全局状态与变量定义
// ==========================================
let vocabMap = {};
let currentView = 'week'; 
let currentDateBase = new Date(); 
let isSearchMode = false;

let hoveredBaseWord = "";
let isCardLocked = false;
let hideCardTimeout = null;

// DOM 元素引用 
const elements = {
  title: document.getElementById('date-range-title'),
  weekBadge: document.getElementById('week-number-badge'),
  statTotal: document.getElementById('stat-total'),
  statPeriod: document.getElementById('stat-period'),
  statBackup: document.getElementById('stat-backup'),
  searchInput: document.getElementById('search-input'),
  btnMonth: document.getElementById('btn-month-view'),
  btnWeek: document.getElementById('btn-week-view'),
  btnPrev: document.getElementById('btn-prev'),
  btnNext: document.getElementById('btn-next'),
  timelineView: document.getElementById('timeline-view'),
  timelineHeader: document.getElementById('timeline-header'),
  timelineBody: document.getElementById('timeline-body'),
  searchView: document.getElementById('search-view'),
  azGrid: document.getElementById('az-grid'),
  searchEmpty: document.getElementById('search-empty'),
  
  card: document.getElementById('manager-hover-card'),
  cardTitle: document.getElementById('card-word-title'),
  cardJump: document.getElementById('card-btn-jump'),
  cardDelete: document.getElementById('card-btn-delete'),
  btnAddCardMemo: document.getElementById('btn-add-card-memo'),
  cardMemosContainer: document.getElementById('card-memos-container'),
  
  // 🌟 收纳在「🛠️ 更多」菜单内的元素
  opacitySlider: document.getElementById('opacity-slider'),
  btnExport: document.getElementById('btn-export'),
  btnImport: document.getElementById('btn-import'),
  importFile: document.getElementById('import-file'),
  btnUploadBg: document.getElementById('btn-upload-bg'),
  bgUploadInput: document.getElementById('bg-upload-input'),
  exportJson: document.getElementById('export-json'),
  exportCsv: document.getElementById('export-csv'),
  exportTxt: document.getElementById('export-txt'),
  btnClearAll: document.getElementById('btn-clear-all'),

  // 技巧指南弹窗
  btnTutorial: document.getElementById('btn-tutorial'),
  tutorialModal: document.getElementById('tutorial-modal'),
  btnCloseTutorial: document.getElementById('btn-close-tutorial'),

  // 手动添加弹窗
  btnManualAdd: document.getElementById('btn-manual-add'),
  manualModal: document.getElementById('manual-add-modal'),
  manualWordInput: document.getElementById('manual-word-input'),
  manualMemoInput: document.getElementById('manual-memo-input'),
  btnSaveManual: document.getElementById('btn-save-manual'),
  btnCancelManual: document.getElementById('btn-cancel-manual'),
  
  // 黑白名单配置
  btnSettings: document.getElementById('btn-settings'),
  settingsModal: document.getElementById('settings-modal'),
  listModeSelect: document.getElementById('list-mode-select'),
  blacklistContainer: document.getElementById('blacklist-container'),
  whitelistContainer: document.getElementById('whitelist-container'),
  blacklistInput: document.getElementById('blacklist-input'),
  whitelistInput: document.getElementById('whitelist-input'),
  btnSaveSettings: document.getElementById('btn-save-settings'),
  btnCancelSettings: document.getElementById('btn-cancel-settings'),

  mainContent: document.querySelector('.main-content')
};

// ==========================================
// 1. 初始化与数据加载
// ==========================================
function init() {
  loadData(() => {
    bindEvents();
    render();
    updateBackupUI(); 
  });
}

function loadData(callback) {
  chrome.storage.local.get(['vocabulary', 'settings', 'customBackground', 'blacklists', 'whitelists', 'listMode'], (data) => {
    vocabMap = data.vocabulary || {};
    
    if (data.settings) {
      if (data.settings.defaultView) currentView = data.settings.defaultView;
      if (data.settings.uiOpacity !== undefined) {
        document.body.style.setProperty('--ui-opacity', data.settings.uiOpacity);
        if (elements.opacitySlider) elements.opacitySlider.value = data.settings.uiOpacity;
      }
    }
    
    if (data.customBackground) {
      document.body.style.backgroundImage = `url(${data.customBackground})`;
    } else {
      document.body.style.backgroundImage = `url('background.png')`; 
    }

    if (elements.listModeSelect) {
      elements.listModeSelect.value = data.listMode || 'blacklist';
      updateListModeVisibility(data.listMode || 'blacklist');
    }
    if (elements.blacklistInput) {
      elements.blacklistInput.value = (data.blacklists || []).join('\n');
    }
    if (elements.whitelistInput) {
      elements.whitelistInput.value = (data.whitelists || []).join('\n');
    }

    callback();
  });
}

function updateListModeVisibility(mode) {
  if (mode === 'blacklist') {
    elements.blacklistContainer.style.display = 'block';
    elements.whitelistContainer.style.display = 'none';
  } else {
    elements.blacklistContainer.style.display = 'none';
    elements.whitelistContainer.style.display = 'block';
  }
}

function updateBackupUI() {
  chrome.storage.local.get(['unbackedCount'], (data) => {
    let count = data.unbackedCount || 0; 
    let left = Math.max(0, 15 - count);
    
    if (elements.statBackup) {
      if (left > 0) {
         elements.statBackup.textContent = `距自动备份: ${left}词`;
         elements.statBackup.style.backgroundColor = 'rgba(255, 245, 236, var(--ui-opacity))';
         elements.statBackup.style.color = '#FF5E00';
         elements.statBackup.style.borderColor = 'rgba(255, 94, 0, 0.3)';
      } else {
         elements.statBackup.textContent = `⚠️ 点击立即导出!`;
         elements.statBackup.style.backgroundColor = '#FFEBEE';
         elements.statBackup.style.color = '#D32F2F';
         elements.statBackup.style.borderColor = '#D32F2F';
      }
    }
  });
}

// ==========================================
// 2. Markdown 渲染引擎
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
// 3. 渲染视图控制器
// ==========================================
function render() {
  const query = elements.searchInput ? elements.searchInput.value.trim().toLowerCase() : "";
  isSearchMode = query.length > 0;

  if (isSearchMode) {
    if (elements.timelineView) elements.timelineView.classList.remove('active');
    if (elements.searchView) elements.searchView.classList.add('active');
    if (elements.title) elements.title.textContent = `搜索结果: "${query}"`;
    if (elements.weekBadge) elements.weekBadge.style.display = 'none';
    if (elements.statPeriod) elements.statPeriod.style.display = 'none'; 
    renderSearchAZ(query);
  } else {
    if (elements.searchView) elements.searchView.classList.remove('active');
    if (elements.timelineView) elements.timelineView.classList.add('active');
    if (elements.weekBadge) elements.weekBadge.style.display = 'inline-block';
    if (elements.statPeriod) elements.statPeriod.style.display = 'inline-block';
    if (currentView === 'week') {
      if (elements.btnWeek) elements.btnWeek.classList.add('active');
      if (elements.btnMonth) elements.btnMonth.classList.remove('active');
      renderWeekView();
    } else {
      if (elements.btnMonth) elements.btnMonth.classList.add('active');
      if (elements.btnWeek) elements.btnWeek.classList.remove('active');
      renderMonthView();
    }
  }
}

function renderWeekView() {
  if (!elements.timelineHeader || !elements.timelineBody) return;
  elements.timelineHeader.className = 'timeline-header';
  elements.timelineBody.className = 'timeline-body';
  elements.timelineHeader.innerHTML = '';
  elements.timelineBody.innerHTML = '';

  const dayOfWeek = currentDateBase.getDay() || 7; 
  const monday = new Date(currentDateBase);
  monday.setDate(monday.getDate() - dayOfWeek + 1);
  monday.setHours(0, 0, 0, 0);

  const sunday = new Date(monday);
  sunday.setDate(monday.getDate() + 6);
  sunday.setHours(23, 59, 59, 999);

  if (elements.title) elements.title.textContent = `${monday.getFullYear()}年${monday.getMonth() + 1}月${monday.getDate()}日 - ${sunday.getDate()}日`;
  if (elements.weekBadge) elements.weekBadge.textContent = `第 ${getWeekNumber(monday)} 周`;

  const totalWords = Object.keys(vocabMap).length;
  let periodWords = 0;
  const startMs = monday.getTime();
  const endMs = sunday.getTime();
  
  Object.values(vocabMap).forEach(v => {
    if (v.addTime >= startMs && v.addTime <= endMs) periodWords++;
  });
  
  if (elements.statTotal) elements.statTotal.textContent = `至今总数: ${totalWords}`;
  if (elements.statPeriod) elements.statPeriod.textContent = `本周新增: ${periodWords}`;

  const todayString = new Date().toDateString();
  for (let i = 0; i < 7; i++) {
    const currentDay = new Date(monday);
    currentDay.setDate(monday.getDate() + i);
    const isToday = currentDay.toDateString() === todayString;

    const headEl = document.createElement('div');
    headEl.className = `day-head ${isToday ? 'is-today' : ''}`;
    headEl.textContent = isToday ? 'Today!' : `${currentDay.getMonth() + 1}/${currentDay.getDate()}`;
    elements.timelineHeader.appendChild(headEl);

    const colEl = document.createElement('div');
    colEl.className = `day-col ${isToday ? 'is-today' : ''}`;
    
    const wrapper = document.createElement('div');
    wrapper.className = 'words-wrapper';
    appendWordsToContainer(currentDay, wrapper);
    colEl.appendChild(wrapper);
    elements.timelineBody.appendChild(colEl);
  }
}

function renderMonthView() {
  if (!elements.timelineHeader || !elements.timelineBody) return;
  elements.timelineHeader.className = 'timeline-header month-mode';
  elements.timelineBody.className = 'timeline-body month-mode';
  elements.timelineHeader.innerHTML = '';
  elements.timelineBody.innerHTML = '';

  const year = currentDateBase.getFullYear();
  const month = currentDateBase.getMonth();

  if (elements.title) elements.title.textContent = `${year}年 ${month + 1}月`;
  if (elements.weekBadge) elements.weekBadge.style.display = 'none';

  const totalWords = Object.keys(vocabMap).length;
  let periodWords = 0;
  const startMs = new Date(year, month, 1).getTime();
  const endMs = new Date(year, month + 1, 0, 23, 59, 59, 999).getTime();
  
  Object.values(vocabMap).forEach(v => {
    if (v.addTime >= startMs && v.addTime <= endMs) periodWords++;
  });
  
  if (elements.statTotal) elements.statTotal.textContent = `至今总数: ${totalWords}`;
  if (elements.statPeriod) elements.statPeriod.textContent = `本月新增: ${periodWords}`;

  const weekdays = ['周一', '周二', '周三', '周四', '周五', '周六', '周日'];
  weekdays.forEach(day => {
    const headEl = document.createElement('div');
    headEl.className = 'day-head';
    headEl.textContent = day;
    elements.timelineHeader.appendChild(headEl);
  });

  const firstDayOfMonth = new Date(year, month, 1);
  let startingDayOfWeek = firstDayOfMonth.getDay() || 7; 
  
  const startDate = new Date(firstDayOfMonth);
  startDate.setDate(startDate.getDate() - (startingDayOfWeek - 1));

  const todayString = new Date().toDateString();

  for (let i = 0; i < 42; i++) {
    const currentDay = new Date(startDate);
    currentDay.setDate(startDate.getDate() + i);
    const isToday = currentDay.toDateString() === todayString;
    const isCurrentMonth = currentDay.getMonth() === month;

    const cellEl = document.createElement('div');
    cellEl.className = `day-cell ${isToday ? 'is-today' : ''} ${!isCurrentMonth ? 'other-month' : ''}`;
    
    const dateNum = document.createElement('div');
    dateNum.className = 'date-num';
    dateNum.textContent = `${currentDay.getDate()}日`;
    cellEl.appendChild(dateNum);

    const wrapper = document.createElement('div');
    wrapper.className = 'words-wrapper';
    appendWordsToContainer(currentDay, wrapper);
    cellEl.appendChild(wrapper);
    elements.timelineBody.appendChild(cellEl);
  }
}

// 🌟 生成列表卡片：左边指南针小图标独立跳转，右边单词文字独立打开心得卡片
function appendWordsToContainer(targetDate, containerElement) {
  const wordsForDay = Object.values(vocabMap).filter(item => {
    const addDate = new Date(item.addTime);
    return addDate.getFullYear() === targetDate.getFullYear() && 
           addDate.getMonth() === targetDate.getMonth() && 
           addDate.getDate() === targetDate.getDate();
  });

  wordsForDay.forEach(item => {
    const wordEl = document.createElement('div');
    wordEl.className = 'word-item';
    wordEl.setAttribute('data-word', item.word);
    
    // 左侧小指南针图标
    const jumpIcon = document.createElement('span');
    jumpIcon.className = 'word-jump-icon';
    jumpIcon.textContent = '🧭';
    if (item.sourceUrl && item.sourceUrl.includes('://')) {
      jumpIcon.title = `点击新窗口打开来源网页:\n${item.sourceUrl}`;
      jumpIcon.style.opacity = '0.75';
    } else {
      jumpIcon.title = '该词暂无网址来源记录';
      jumpIcon.style.opacity = '0.25';
    }

    jumpIcon.addEventListener('click', (e) => {
      e.stopPropagation(); 
      jumpToSourceUrl(item);
    });

    // 右侧单词主体文字
    const wordText = document.createElement('span');
    wordText.className = 'word-text';
    wordText.textContent = item.word;

    wordEl.appendChild(jumpIcon);
    wordEl.appendChild(wordText);
    containerElement.appendChild(wordEl);
  });
}

function renderSearchAZ(query) {
  if (!elements.azGrid) return;
  elements.azGrid.innerHTML = '';
  const results = Object.values(vocabMap)
    .filter(item => item.word.toLowerCase().includes(query))
    .sort((a, b) => a.word.localeCompare(b.word));

  if (elements.statTotal) elements.statTotal.textContent = `匹配结果: ${results.length} 词`;

  if (results.length === 0) {
    if (elements.searchEmpty) elements.searchEmpty.style.display = 'block';
  } else {
    if (elements.searchEmpty) elements.searchEmpty.style.display = 'none';
    results.forEach(item => {
      const wordEl = document.createElement('div');
      wordEl.className = 'word-item';
      wordEl.setAttribute('data-word', item.word);
      
      const jumpIcon = document.createElement('span');
      jumpIcon.className = 'word-jump-icon';
      jumpIcon.textContent = '🧭';
      if (item.sourceUrl && item.sourceUrl.includes('://')) {
        jumpIcon.title = `点击打开来源网页:\n${item.sourceUrl}`;
        jumpIcon.style.opacity = '0.75';
      } else {
        jumpIcon.title = '该词暂无网址来源记录';
        jumpIcon.style.opacity = '0.25';
      }

      jumpIcon.addEventListener('click', (e) => {
        e.stopPropagation();
        jumpToSourceUrl(item);
      });

      const wordText = document.createElement('span');
      wordText.className = 'word-text';
      wordText.textContent = item.word;

      wordEl.appendChild(jumpIcon);
      wordEl.appendChild(wordText);
      elements.azGrid.appendChild(wordEl);
    });
  }
}

// 统一的来源跳转执行器（带旧词条容错与引导）
function jumpToSourceUrl(itemData) {
  if (itemData && itemData.sourceUrl && itemData.sourceUrl.includes('://')) {
    window.open(itemData.sourceUrl, '_blank');
  } else {
    alert("⚠️ 该生词暂无来源网址记录（可能是早期录入或手动添加）。\n\n💡 技巧提示：在原网页中重新选中该词「右键加入生词大本营」一次，系统会自动为你补完来源 URL！");
  }
}

// ==========================================
// 4. 事件绑定与功能逻辑
// ==========================================
function bindEventSafely(element, event, handler) {
  if (element) element.addEventListener(event, handler);
}

function bindEvents() {
  bindEventSafely(elements.title, 'click', () => { currentDateBase = new Date(); render(); });

  bindEventSafely(elements.opacitySlider, 'input', (e) => {
    document.body.style.setProperty('--ui-opacity', e.target.value);
  });
  
  bindEventSafely(elements.opacitySlider, 'change', (e) => {
    chrome.storage.local.get(['settings'], (data) => {
      const settings = data.settings || {};
      settings.uiOpacity = e.target.value;
      chrome.storage.local.set({ settings });
    });
  });

  bindEventSafely(elements.searchInput, 'input', () => render());

  bindEventSafely(elements.btnWeek, 'click', () => {
    currentView = 'week';
    chrome.storage.local.get(['settings'], (data) => {
      const settings = data.settings || {}; settings.defaultView = 'week';
      chrome.storage.local.set({ settings });
    });
    render();
  });

  bindEventSafely(elements.btnMonth, 'click', () => {
    currentView = 'month';
    chrome.storage.local.get(['settings'], (data) => {
      const settings = data.settings || {}; settings.defaultView = 'month';
      chrome.storage.local.set({ settings });
    });
    render();
  });

  bindEventSafely(elements.btnPrev, 'click', () => {
    if (currentView === 'week') currentDateBase.setDate(currentDateBase.getDate() - 7);
    else currentDateBase.setMonth(currentDateBase.getMonth() - 1);
    render();
  });

  bindEventSafely(elements.btnNext, 'click', () => {
    if (currentView === 'week') currentDateBase.setDate(currentDateBase.getDate() + 7);
    else currentDateBase.setMonth(currentDateBase.getMonth() + 1);
    render();
  });

  // 技巧指南弹窗
  bindEventSafely(elements.btnTutorial, 'click', () => {
    if (elements.tutorialModal) elements.tutorialModal.style.display = 'flex';
  });
  bindEventSafely(elements.btnCloseTutorial, 'click', () => {
    if (elements.tutorialModal) elements.tutorialModal.style.display = 'none';
  });
  bindEventSafely(elements.tutorialModal, 'click', (e) => {
    if (e.target === elements.tutorialModal) {
      elements.tutorialModal.style.display = 'none';
    }
  });

  // 自定义背景事件（已收纳进菜单）
  bindEventSafely(elements.btnUploadBg, 'click', (e) => {
    e.preventDefault();
    chrome.storage.local.get(['customBackground'], (result) => {
      if (result.customBackground) {
        if (confirm("当前已有自定义背景，点击【确定】清除背景恢复默认图，点击【取消】重新上传。")) {
          chrome.storage.local.remove('customBackground', () => { document.body.style.backgroundImage = `url('background.png')`; });
          return;
        }
      }
      if (elements.bgUploadInput) elements.bgUploadInput.click();
    });
  });

  bindEventSafely(elements.bgUploadInput, 'change', (e) => {
    const file = e.target.files[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = (event) => {
      const img = new Image();
      img.onload = () => {
        const canvas = document.createElement('canvas');
        let width = img.width, height = img.height;
        const MAX_WIDTH = 1920, MAX_HEIGHT = 1080;
        if (width > MAX_WIDTH || height > MAX_HEIGHT) {
          const ratio = Math.min(MAX_WIDTH / width, MAX_HEIGHT / height);
          width = Math.round(width * ratio); height = Math.round(height * ratio);
        }
        canvas.width = width; canvas.height = height;
        const ctx = canvas.getContext('2d');
        ctx.drawImage(img, 0, 0, width, height);
        const compressedBase64 = canvas.toDataURL('image/jpeg', 0.85);
        chrome.storage.local.set({ customBackground: compressedBase64 }, () => {
          document.body.style.backgroundImage = `url(${compressedBase64})`;
        });
      };
      img.src = event.target.result;
    };
    reader.readAsDataURL(file); e.target.value = ''; 
  });

  // 手动添加生词
  bindEventSafely(elements.btnManualAdd, 'click', () => {
    if (elements.manualModal) elements.manualModal.style.display = 'flex';
    if (elements.manualWordInput) elements.manualWordInput.focus();
  });
  
  bindEventSafely(elements.btnCancelManual, 'click', () => {
    if (elements.manualModal) elements.manualModal.style.display = 'none';
    if (elements.manualWordInput) elements.manualWordInput.value = '';
    if (elements.manualMemoInput) elements.manualMemoInput.value = '';
  });

  bindEventSafely(elements.btnSaveManual, 'click', () => {
    const word = elements.manualWordInput ? elements.manualWordInput.value.trim() : "";
    const memo = elements.manualMemoInput ? elements.manualMemoInput.value.trim() : "";
    
    if (!word || !/^[a-zA-Z\s\-']+$/.test(word) || word.split(/\s+/).length > 10) {
      alert("⚠️ 请输入纯英文的合法单词或短语（最多10个词）！"); return;
    }
    
    chrome.runtime.sendMessage({ 
      action: 'ADD_WORD', 
      word: word,
      sourceUrl: "" 
    }, (response) => {
      if (response && response.success) {
        if (memo) {
          chrome.storage.local.get(['vocabulary'], (data) => {
            let vocab = data.vocabulary || {};
            if (vocab[response.baseWord]) {
              vocab[response.baseWord].memos = [memo];
              vocab[response.baseWord].memo = memo;
              chrome.storage.local.set({ vocabulary: vocab });
            }
          });
        }
        if (elements.manualModal) elements.manualModal.style.display = 'none';
        if (elements.manualWordInput) elements.manualWordInput.value = '';
        if (elements.manualMemoInput) elements.manualMemoInput.value = '';

        if (response.shouldRemind) setTimeout(() => triggerManagerReminder(), 300);
      } else {
        alert(`提示：生词本中似乎已经存在原型为 "${response.baseWord}" 的记录啦！`);
      }
    });
  });

  // 黑白名单设置
  bindEventSafely(elements.btnSettings, 'click', () => {
    if (elements.settingsModal) elements.settingsModal.style.display = 'flex';
  });

  bindEventSafely(elements.btnCancelSettings, 'click', () => {
    if (elements.settingsModal) elements.settingsModal.style.display = 'none';
    loadData(() => {}); 
  });

  bindEventSafely(elements.listModeSelect, 'change', (e) => {
    updateListModeVisibility(e.target.value);
  });

  bindEventSafely(elements.btnSaveSettings, 'click', () => {
    const mode = elements.listModeSelect.value;
    const blacklists = elements.blacklistInput.value.split('\n').map(d => d.trim()).filter(d => d);
    const whitelists = elements.whitelistInput.value.split('\n').map(d => d.trim()).filter(d => d);

    chrome.storage.local.set({
      listMode: mode,
      blacklists: blacklists,
      whitelists: whitelists
    }, () => {
      if (elements.settingsModal) elements.settingsModal.style.display = 'none';
      alert('黑白名单配置已保存！');
    });
  });

  bindEventSafely(elements.statBackup, 'click', () => {
    chrome.storage.local.get(['unbackedCount'], (data) => {
       let count = data.unbackedCount || 0;
       if (count >= 15) {
          triggerManagerReminder();
       } else {
          alert(`📦 备份助手提示：\n\n自上次备份以来，您新增了 ${count} 个生词。\n当累计达到 15 个时，系统会自动提醒导出。\n\n如需现在主动导出，请点击「🛠️ 更多」菜单里的【导出 JSON】按钮。`);
       }
    });
  });

  // 导入备份（已收纳进菜单）
  bindEventSafely(elements.btnImport, 'click', (e) => {
    e.preventDefault();
    if (elements.importFile) elements.importFile.click(); 
  });

  bindEventSafely(elements.importFile, 'change', (e) => {
    const file = e.target.files[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = (event) => {
      const text = event.target.result;
      const extension = file.name.split('.').pop().toLowerCase();

      if (extension === 'json') {
        try {
          const parsedData = JSON.parse(text);
          chrome.storage.local.get(['vocabulary', 'settings'], (localData) => {
            let newVocab = localData.vocabulary || {};
            let newSettings = localData.settings || {};

            if (parsedData.settings) newSettings = { ...newSettings, ...parsedData.settings };
            if (parsedData.vocabulary) {
              for (let key in parsedData.vocabulary) newVocab[key] = parsedData.vocabulary[key]; 
            }

            chrome.storage.local.set({ 
              vocabulary: newVocab, 
              settings: newSettings, 
              unbackedCount: 0,
              lastSnoozeTime: 0
            }, () => {
              alert("🎉 JSON 备份导入成功！本地数据和设置已被完美合并更新。");
              document.body.style.setProperty('--ui-opacity', newSettings.uiOpacity || 0.85);
              if (elements.opacitySlider) elements.opacitySlider.value = newSettings.uiOpacity || 0.85;
              render(); 
            });
          });
        } catch (err) { alert("⚠️ JSON 文件解析失败，请检查文件格式是否正确。"); }
        if (elements.importFile) elements.importFile.value = '';
        return; 
      }

      let parsedItems = [];
      if (extension === 'csv') parsedItems = parseCSVData(text);
      else if (extension === 'txt') parsedItems = parseTXTData(text);

      if (parsedItems.length > 0) {
        chrome.storage.local.get(['vocabulary', 'unbackedCount'], (data) => {
          let vocab = data.vocabulary || {};
          let count = data.unbackedCount || 0;
          let importedCount = 0;
          parsedItems.forEach(item => {
            const { baseWord, allForms } = localGenerateVariations(item.word);
            if (!vocab[baseWord]) {
              vocab[baseWord] = { 
                word: baseWord, 
                memo: item.memo || "", 
                memos: item.memo ? [item.memo] : [], 
                addTime: item.addTime, 
                updateTime: Date.now(), 
                forms: allForms,
                sourceUrl: item.sourceUrl || ""
              };
              importedCount++;
              count++;
            }
          });
          
          chrome.storage.local.set({ 
            vocabulary: vocab, 
            unbackedCount: count
          }, () => {
            alert(`🎉 导入成功！共导入 ${importedCount} 个生词。`);
            render(); 
          });
        });
      } else {
        alert('⚠️ 未识别到有效生词数据，请确认文件格式。');
      }
      if (elements.importFile) elements.importFile.value = ''; 
    };
    reader.readAsText(file);
  });

  // 支持对单词卡片区域右键也可以直接一键跳转 URL
  bindEventSafely(elements.mainContent, 'contextmenu', (e) => {
    const cardItem = e.target.closest('.word-item');
    if (cardItem) {
      e.preventDefault();
      const word = cardItem.getAttribute('data-word');
      const item = vocabMap[word];
      jumpToSourceUrl(item);
    }
  });

  bindEventSafely(elements.mainContent, 'mouseover', (e) => {
    if (isCardLocked) return;
    const cardItem = e.target.closest('.word-item');
    if (cardItem) showCard(cardItem, cardItem.getAttribute('data-word'), false);
  });
  bindEventSafely(elements.mainContent, 'mouseout', (e) => {
    if (isCardLocked) return;
    const cardItem = e.target.closest('.word-item');
    if (cardItem) {
      clearTimeout(hideCardTimeout);
      hideCardTimeout = setTimeout(() => hideCard(), 100);
    }
  });
  bindEventSafely(elements.card, 'mouseenter', () => clearTimeout(hideCardTimeout));
  bindEventSafely(elements.card, 'mouseleave', () => { if (!isCardLocked) hideCard(); });
  
  // 点击右侧文字主体，打开心得备注卡片
  bindEventSafely(elements.mainContent, 'click', (e) => {
    const cardItem = e.target.closest('.word-item');
    if (cardItem) {
      e.stopPropagation();
      showCard(cardItem, cardItem.getAttribute('data-word'), true);
    }
  });
  document.addEventListener('click', (e) => {
    if (isCardLocked && elements.card && !elements.card.contains(e.target)) saveCardAndClose();
  });

  // 悬停卡片内顶部的 🧭 跳转图标事件
  bindEventSafely(elements.cardJump, 'click', (e) => {
    e.stopPropagation();
    const item = vocabMap[hoveredBaseWord];
    jumpToSourceUrl(item);
  });

  bindEventSafely(elements.cardDelete, 'click', (e) => {
    e.stopPropagation(); deleteWord(hoveredBaseWord); hideCard();
  });
  bindEventSafely(elements.btnAddCardMemo, 'click', (e) => {
    e.stopPropagation(); appendCardMemoEditBox("");
  });
  
  // 导出选项（已收纳进菜单）
  bindEventSafely(elements.exportJson, 'click', (e) => { e.preventDefault(); exportData('json'); });
  bindEventSafely(elements.exportCsv, 'click', (e) => { e.preventDefault(); exportData('csv'); });
  bindEventSafely(elements.exportTxt, 'click', (e) => { e.preventDefault(); exportData('txt'); });
  
  // 一键清空（已收纳进菜单）
  bindEventSafely(elements.btnClearAll, 'click', (e) => {
    e.preventDefault();
    if (confirm("⚠️ 警告：确定要清空所有生词吗？此操作不可逆转！")) {
      chrome.storage.local.set({ vocabulary: {} }); hideCard();
    }
  });
}

// ==========================================
// 5. 悬停与多卡片心得编辑显示
// ==========================================
function getWordMemos(wordData) {
  if (wordData.memos && Array.isArray(wordData.memos) && wordData.memos.length > 0) return wordData.memos;
  if (wordData.memo && wordData.memo.trim()) return [wordData.memo.trim()];
  return [];
}

function showCard(targetEl, word, lock) {
  if (!elements.card) return;
  hoveredBaseWord = word; isCardLocked = lock;
  const wordData = vocabMap[word]; if (!wordData) return;

  if (elements.cardTitle) elements.cardTitle.textContent = wordData.word;
  
  if (elements.cardJump) {
    if (wordData.sourceUrl && wordData.sourceUrl.includes('://')) {
      elements.cardJump.style.opacity = '0.75';
      elements.cardJump.title = '打开最初添加时的网页:\n' + wordData.sourceUrl;
    } else {
      elements.cardJump.style.opacity = '0.25';
      elements.cardJump.title = '该词暂无来源网址记录';
    }
  }

  const memos = getWordMemos(wordData);
  elements.cardMemosContainer.innerHTML = "";

  if (lock) {
    elements.btnAddCardMemo.style.display = 'block'; elements.card.classList.add('locked');
    if (memos.length === 0) appendCardMemoEditBox("");
    else memos.forEach(text => appendCardMemoEditBox(text));
  } else {
    elements.btnAddCardMemo.style.display = 'none'; elements.card.classList.remove('locked');
    if (memos.length === 0) {
      const emptyCard = document.createElement('div'); emptyCard.className = 'card-memo-item';
      emptyCard.style.color = '#888'; emptyCard.textContent = "暂无备注，点击添加...";
      elements.cardMemosContainer.appendChild(emptyCard);
    } else {
      memos.forEach(text => {
        const cardEl = document.createElement('div'); cardEl.className = 'card-memo-item';
        cardEl.innerHTML = parseMarkdown(text); elements.cardMemosContainer.appendChild(cardEl);
      });
    }
  }

  const rect = targetEl.getBoundingClientRect(); elements.card.style.display = 'block';
  let left = rect.left + window.scrollX + rect.width + 10;
  let top = rect.top + window.scrollY;
  if (left + 280 > window.innerWidth) left = rect.left + window.scrollX - 290;
  elements.card.style.left = `${left}px`; elements.card.style.top = `${top}px`;
}

function appendCardMemoEditBox(initialText = "") {
  const itemEl = document.createElement('div');
  itemEl.className = 'card-memo-edit-item';
  itemEl.innerHTML = `
    <textarea placeholder="输入心得/备注 (Markdown语法，Ctrl+Enter保存)...">${initialText}</textarea>
    <span class="card-memo-item-delete" title="删除当前心得框">🗑️</span>
  `;
  itemEl.querySelector('.card-memo-item-delete').addEventListener('click', (e) => {
    e.stopPropagation(); itemEl.remove();
  });
  const textarea = itemEl.querySelector('textarea');
  textarea.addEventListener('keydown', (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') { e.preventDefault(); saveCardAndClose(); }
  });
  elements.cardMemosContainer.appendChild(itemEl);
  setTimeout(() => textarea.focus(), 30);
}

function hideCard() { if (elements.card) elements.card.style.display = 'none'; isCardLocked = false; }

function saveCardAndClose() {
  if (!isCardLocked || !elements.card) return;
  const textareas = elements.card.querySelectorAll('.card-memo-edit-item textarea');
  const newMemos = Array.from(textareas).map(ta => ta.value.trim()).filter(val => val !== "");
  
  if (vocabMap[hoveredBaseWord]) {
    vocabMap[hoveredBaseWord].memos = newMemos;
    vocabMap[hoveredBaseWord].memo = newMemos.join("\n\n");
    vocabMap[hoveredBaseWord].updateTime = Date.now();
    chrome.storage.local.set({ vocabulary: vocabMap });
  }
  hideCard();
}

function deleteWord(word) {
  delete vocabMap[word]; chrome.storage.local.set({ vocabulary: vocabMap });
}

chrome.storage.onChanged.addListener((changes, namespace) => {
  if (namespace === 'local') {
    if (changes.vocabulary) {
      vocabMap = changes.vocabulary.newValue || {};
      render(); 
    }
    if (changes.unbackedCount !== undefined) {
      updateBackupUI();
    }
  }
});

function exportData(format) {
  let content = ''; let mimeType = 'text/plain'; let fileExtension = format;
  const words = Object.values(vocabMap).sort((a, b) => a.addTime - b.addTime);

  if (format === 'json') {
    chrome.storage.local.get(['settings', 'blacklists', 'whitelists', 'listMode'], (data) => {
      content = JSON.stringify({ 
        vocabulary: vocabMap, 
        settings: data.settings || {},
        blacklists: data.blacklists || [],
        whitelists: data.whitelists || [],
        listMode: data.listMode || 'blacklist'
      }, null, 2);
      downloadBlob(content, 'application/json', 'json');
    });
    return; 
  } 
  else if (format === 'csv') {
    content = '\uFEFFWord,Memo,Add Date,Source URL\n';
    words.forEach(w => {
      const memoStr = getWordMemos(w).join(" || ").replace(/"/g, '""');
      const sourceStr = (w.sourceUrl || "").replace(/"/g, '""');
      content += `"${w.word}","${memoStr}","${new Date(w.addTime).toLocaleString()}","${sourceStr}"\n`;
    });
    downloadBlob(content, 'text/csv', 'csv');
  } 
  else if (format === 'txt') {
    words.forEach(w => {
      const memos = getWordMemos(w);
      content += `[${w.word}] - ${new Date(w.addTime).toLocaleString()}\n`;
      content += `来源: ${w.sourceUrl || "无"}\n`;
      content += `备注:\n${memos.length > 0 ? memos.join("\n---\n") : "无"}\n========================\n`;
    });
    downloadBlob(content, 'text/plain', 'txt');
  }
}

function downloadBlob(content, mimeType, fileExtension) {
  const blob = new Blob([content], { type: mimeType });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url; a.download = `生词本备份_${new Date().toISOString().slice(0,10)}.${fileExtension}`;
  document.body.appendChild(a); a.click(); document.body.removeChild(a); URL.revokeObjectURL(url);
  
  chrome.storage.local.set({ unbackedCount: 0, lastSnoozeTime: 0 });
}

function getWeekNumber(d) {
  const date = new Date(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()));
  date.setUTCDate(date.getUTCDate() + 4 - (date.getUTCDay()||7));
  return Math.ceil((((date - new Date(Date.UTC(date.getUTCFullYear(),0,1))) / 86400000) + 1)/7);
}

function safeParseDate(dateStr) {
  let time = Date.parse(dateStr); if (!isNaN(time)) return time;
  time = Date.parse(dateStr.replace(/[年月日]/g, '/').replace(/(上午|下午|AM|PM)/gi, '').trim());
  return isNaN(time) ? Date.now() : time;
}

function parseCSVData(text) {
  const items = [];
  if (text.charCodeAt(0) === 0xFEFF) text = text.slice(1);
  const rows = []; let currentRow = [], currentCell = '', inQuotes = false;
  for (let i = 0; i < text.length; i++) {
    const char = text[i], nextChar = text[i + 1];
    if (char === '"') {
      if (inQuotes && nextChar === '"') { currentCell += '"'; i++; } else inQuotes = !inQuotes;
    } else if (char === ',' && !inQuotes) { currentRow.push(currentCell); currentCell = ''; } 
    else if ((char === '\n' || char === '\r') && !inQuotes) {
      if (char === '\r' && nextChar === '\n') i++;
      currentRow.push(currentCell); rows.push(currentRow); currentRow = []; currentCell = '';
    } else currentCell += char;
  }
  if (currentCell || currentRow.length > 0) { currentRow.push(currentCell); rows.push(currentRow); }
  for (let i = 1; i < rows.length; i++) {
    if (rows[i].length >= 3 && rows[i][0] && rows[i][0].trim()) {
      items.push({ 
        word: rows[i][0].trim(), 
        memo: rows[i][1] || '', 
        addTime: safeParseDate(rows[i][2]),
        sourceUrl: rows[i][3] || ''
      });
    }
  }
  return items;
}

function parseTXTData(text) {
  const items = [];
  text.split('========================').forEach(block => {
    const wordMatch = block.match(/\[(.*?)\]\s*-\s*(.*)/), memoMatch = block.match(/备注:\s*([\s\S]*)$/);
    if (wordMatch && wordMatch[1].trim()) {
      let memo = memoMatch ? memoMatch[1].trim() : '';
      items.push({ word: wordMatch[1].trim(), memo: memo === '无' ? '' : memo, addTime: safeParseDate(wordMatch[2].trim()) });
    }
  });
  return items;
}

function localGenerateVariations(word) {
  if(!word) return { baseWord: "", allForms: [] };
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
  word = word.toLowerCase().trim(); let variations = new Set([word]), baseWord = word;
  if (irregularDict[word]) irregularDict[word].forEach(v => variations.add(v));
  else {
    for (const [base, forms] of Object.entries(irregularDict)) {
      if (forms.includes(word)) { baseWord = base; variations.add(baseWord); forms.forEach(v => variations.add(v)); break; }
    }
  }
  let d = baseWord;
  if (d.length >= 2) {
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

function triggerManagerReminder() {
  if (confirm("📦 备份提醒：\n\n您近期新增了 15 个生词尚未备份。\n为防止数据丢失，建议立即导出完整的 JSON 备份！\n\n[确定] - 立即导出\n[取消] - 明天再说")) {
    exportData('json');
  } else {
    chrome.runtime.sendMessage({ action: 'ACTION_SNOOZE_BACKUP' });
  }
}

chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
  if (request.action === 'SHOW_BACKUP_REMINDER') setTimeout(() => triggerManagerReminder(), 300);
});

init();