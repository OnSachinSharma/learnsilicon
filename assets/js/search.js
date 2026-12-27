/* Site search. Runs in the search panel (any page) and on /search/.
   The index (/search.json) is loaded once, the first time someone searches. */
(function () {
  'use strict';
  var INDEX_URL = document.currentScript.getAttribute('data-index');
  var MAX = 40;
  var HINT = 'Type a name or topic, such as “SRAM”, “DFT” or “inverter”.';
  // Study material comes before articles, and articles before news, when the match is equally good.
  var WEIGHT = { 'Free guide': 8, Course: 8, Questions: 7, Tool: 7, Lesson: 5, Exclusive: 4, Article: 2, News: 0 };
  var STOP = /^(a|an|the|of|for|in|on|to|and|or|with|is|how|what)$/;
  var loading = null;

  function norm(s) { return String(s || '').toLowerCase().replace(/[^a-z0-9₹]+/g, ' ').trim(); }

  // Hyphenated words in running text also count as one word: "lock-up" -> "lock up lockup"
  function normText(s) { return norm(String(s || '').replace(/(\w+)-(\w+)/g, '$1 $2 $1$2')); }

  // "Static Timing Analysis" -> "sta", "Design for Test" -> "dft", "Physical Design and STA" -> "pd"
  function initials(title) {
    var w = norm(title.split(':')[0]).split(' ');
    function join(list) { return list.map(function (x) { return x[0]; }).join(''); }
    var main = w.filter(function (x) { return !STOP.test(x); });
    return join(w) + ' ' + join(main) + ' ' + join(main.slice(0, 2));
  }

  function load() {
    if (!loading) {
      loading = fetch(INDEX_URL).then(function (r) {
        if (!r.ok) throw new Error(r.status);
        return r.json();
      }).then(function (list) {
        return list.filter(function (d) { return !d.skip; }).map(function (d) {
          var title = norm(d.title);
          return {
            d: d, title: title, words: title.split(' '),
            keys: norm(d.keys + ' ' + d.type) + ' ' + initials(d.title), desc: normText(d.desc), body: normText(d.body)
          };
        });
      }).catch(function (e) { loading = null; throw e; });
    }
    return loading;
  }

  function whole(text, w) { return (' ' + text + ' ').indexOf(' ' + w + ' ') > -1; }

  // Longer words match anywhere. Three letters must start a word, and one or two must be the
  // whole word, so "ai" does not match "chain" and "pd" does not match "pdf".
  function has(text, w) {
    if (w.length > 3) return text.indexOf(w) > -1;
    return w.length > 2 ? (' ' + text).indexOf(' ' + w) > -1 : whole(text, w);
  }

  // Title words typed without the spaces: "6tsram", "riscv"
  function joins(words, w) {
    return w.length > 3 && words.some(function (x, i) { return words.slice(i).join('').indexOf(w) === 0; });
  }

  // Number of single-letter edits between two words (Levenshtein).
  function edits(a, b) {
    var row = [], i, j, prev, keep;
    for (j = 0; j <= b.length; j++) row[j] = j;
    for (i = 1; i <= a.length; i++) {
      prev = row[0]; row[0] = i;
      for (j = 1; j <= b.length; j++) {
        keep = row[j];
        row[j] = Math.min(row[j] + 1, row[j - 1] + 1, prev + (a[i - 1] === b[j - 1] ? 0 : 1));
        prev = keep;
      }
    }
    return row[b.length];
  }
  function close(words, w) {
    if (w.length < 4) return false;
    var allow = w.length > 6 ? 2 : 1;
    return words.some(function (x) { return Math.abs(x.length - w.length) <= allow && edits(x, w) <= allow; });
  }

  function find(items, query, fuzzy) {
    var q = norm(query), words = q.split(' ').filter(function (w) { return w && !STOP.test(w); });
    if (!words.length) words = q ? q.split(' ') : [];
    if (!words.length) return [];
    var joined = words.join('');
    return items.map(function (it, n) {
      var s = 0, strong = false;
      for (var i = 0; i < words.length; i++) {
        var w = words[i], p = 0;
        if (has(it.title, w)) p += whole(it.title, w) ? 14 : 10;
        else if (joins(it.words, w)) p += 10;
        else if (fuzzy && close(it.words, w)) p += 8;
        if (has(it.keys, w)) p += whole(it.keys, w) ? 12 : 6;
        if (p) strong = true;
        if (has(it.desc, w)) p += 3;
        if (has(it.body, w)) p += 1;
        if (!p) { s = 0; strong = false; break; }
        s += p;
      }
      if (!s && joins(it.words, joined)) { s = 12; strong = true; }
      if (!s) return null;
      if (words.length > 1 && joins(it.words, joined)) s += 12;
      if (strong) s += WEIGHT[it.d.type] || 0;
      return { d: it.d, s: s, n: n };
    }).filter(Boolean).sort(function (a, b) { return b.s - a.s || a.n - b.n; });
  }

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text) e.textContent = text;
    return e;
  }
  function row(d) {
    var li = el('li'), a = el('a', 'sr'), top = el('span', 'sr-meta');
    a.href = d.url;
    if (d.type === 'News') { a.target = '_blank'; a.rel = 'noopener'; }
    top.appendChild(el('span', 'pill' + (d.type === 'News' || d.type === 'Exclusive' ? ' pill-news' : ''), d.type));
    top.appendChild(el('span', '', d.meta));
    a.appendChild(top);
    a.appendChild(el('span', 'sr-title', d.title + (d.type === 'News' ? ' ↗' : '')));
    a.appendChild(el('span', 'sr-desc', d.desc));
    li.appendChild(a);
    return li;
  }

  function mount(root) {
    var input = root.querySelector('input[type=search]'), out = root.querySelector('.search-results'),
        status = root.querySelector('.search-status'), keepUrl = root.hasAttribute('data-search-url');
    function run() {
      var typed = input.value.trim();
      if (keepUrl) history.replaceState(null, '', typed ? '?q=' + encodeURIComponent(typed) : location.pathname);
      if (!typed) { out.textContent = ''; status.textContent = HINT; return; }
      load().then(function (items) {
        if (input.value.trim() !== typed) return;   // an older keystroke
        var res = find(items, typed, false), fuzzy = false;
        if (!res.length) { res = find(items, typed, true); fuzzy = res.length > 0; }
        status.textContent = !res.length ? 'Nothing found for “' + typed + '”. Try a shorter or different word.'
          : fuzzy ? 'No exact match for “' + typed + '”. Closest results:'
          : res.length + (res.length === 1 ? ' result' : ' results') + ' for “' + typed + '”' + (res.length > MAX ? ', best ' + MAX + ' shown' : '');
        out.textContent = '';
        res.slice(0, MAX).forEach(function (r) { out.appendChild(row(r.d)); });
        if (out.parentNode.classList.contains('sp-body')) out.parentNode.scrollTop = 0;
      }).catch(function () {
        out.textContent = '';
        status.textContent = 'Search could not load. Check your connection and type again.';
      });
    }
    input.addEventListener('input', run);
    input.form.addEventListener('submit', function (e) {   // Enter: stay here, move to the first result
      e.preventDefault();
      var first = out.querySelector('a');
      if (first) first.focus(); else run();
    });
    return { input: input, run: run };
  }

  var page = document.querySelector('[data-search-url]');
  if (page) {
    var p = mount(page), start = new URLSearchParams(location.search).get('q');
    if (start) p.input.value = start;
    p.run();
  }

  var panel = document.getElementById('search-panel');
  if (!panel || !panel.showModal) return;   // very old browser: links still lead to /search/
  var s = mount(panel);
  function open(text) {
    if (typeof text === 'string') s.input.value = text;
    if (!panel.open) panel.showModal();
    s.input.focus();
    load().catch(function () {});
    s.run();
  }
  panel.querySelector('.sp-close').addEventListener('click', function () { panel.close(); });
  panel.addEventListener('click', function (e) { if (e.target === panel) panel.close(); });   // click outside

  var button = document.querySelector('.search-open');
  if (button) button.addEventListener('click', function (e) {
    if (e.metaKey || e.ctrlKey || e.shiftKey) return;
    e.preventDefault(); open();
  });
  var home = document.querySelector('.hero-search');
  if (home) {
    var box = home.querySelector('input');
    var fromHome = function () { var v = box.value; box.value = ''; open(v); };
    box.addEventListener('click', fromHome);
    box.addEventListener('input', fromHome);
    home.addEventListener('submit', function (e) { e.preventDefault(); fromHome(); });
  }
})();
