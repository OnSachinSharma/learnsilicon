(function () {
  var ARCH = {
    ripple: ["Ripple carry", "Each carry waits for the one below: one level per bit."],
    cla: ["Carry lookahead", "4-bit groups: carries inside a group come from one wide gate, then the group carry steps one group per level."],
    csel: ["Carry select", "4-bit blocks ripple for both carry-in values at once; a multiplexer per block picks the right one when the real carry arrives."],
    bk: ["Brent-Kung", "A prefix tree up, then down: few nodes, 2·log₂N − 1 levels."],
    ks: ["Kogge-Stone", "Combine at distances 1, 2, 4, 8: the fewest levels (log₂N), the most nodes and wires."]
  };
  var st = { arch: "ripple", n: 8, a: 255, b: 1, cin: 0, step: 0 };
  var timer = null;
  function $(id) { return document.getElementById(id); }
  function parse(v) { v = String(v).trim().toLowerCase(); var x = v.indexOf("0x") === 0 ? parseInt(v.slice(2), 16) : v.indexOf("0b") === 0 ? parseInt(v.slice(2), 2) : parseInt(v, 10); return isNaN(x) ? 0 : x; }
  function bin(x, n) { var s = ""; for (var i = n - 1; i >= 0; i--) s += (x >>> i) & 1; return s; }
  function hex(x, n) { return "0x" + (x >>> 0).toString(16).toUpperCase().padStart(Math.ceil(n / 4), "0"); }
  function draw() {
    var n = st.n, net = AdderViz.build(st.arch, n), mask = (1 << n) - 1;
    var a = st.a & mask, b = st.b & mask, r = AdderViz.evaluate(net, a, b, st.cin);
    if (st.step > net.depth) st.step = net.depth;
    $("av-step").max = net.depth; $("av-step").value = st.step;
    $("av-steplab").textContent = "level " + st.step + " of " + net.depth;
    var dx = n === 8 ? 64 : 40, dy = n === 8 ? 44 : 30, x0 = 86, top = 96, H = top + (net.depth + 1) * dy + 110, W = x0 + n * dx + 20;
    var X = function (i) { return x0 + (n - 1 - i) * dx + dx / 2; }, Y = function (l) { return top + l * dy; };
    var o = '<svg viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="Carry network of the selected adder" style="width:100%;height:auto;font-family:Inter,system-ui,sans-serif">';
    var fs = n === 8 ? 14 : 11;
    o += '<text x="8" y="22" font-size="12" fill="#6b7280">bit</text><text x="8" y="44" font-size="12" fill="#6b7280">a</text><text x="8" y="64" font-size="12" fill="#6b7280">b</text><text x="8" y="84" font-size="12" fill="#6b7280">g / p</text>';
    for (var i = 0; i < n; i++) {
      var ai = (a >>> i) & 1, bi = (b >>> i) & 1, g = ai & bi, p = ai ^ bi, x = X(i);
      o += '<text x="' + x + '" y="22" text-anchor="middle" font-size="11" fill="#6b7280">' + i + '</text>';
      o += '<text x="' + x + '" y="44" text-anchor="middle" font-size="' + fs + '" font-weight="700" font-family="JetBrains Mono,monospace">' + ai + '</text>';
      o += '<text x="' + x + '" y="64" text-anchor="middle" font-size="' + fs + '" font-weight="700" font-family="JetBrains Mono,monospace">' + bi + '</text>';
      o += '<text x="' + x + '" y="84" text-anchor="middle" font-size="12" font-weight="800" fill="' + (g ? "#0f766e" : p ? "#4f46e5" : "#9ca3af") + '">' + (g ? "g" : p ? "p" : "k") + '</text>';
      o += '<line x1="' + x + '" y1="' + (top - 6) + '" x2="' + x + '" y2="' + Y(net.depth + 1) + '" stroke="#e5e7eb" stroke-width="1"/>';
    }
    net.nodes.forEach(function (nd, k) {
      var on = nd.level <= st.step, x = X(nd.bit), y = Y(nd.level), v = r.vals[k];
      var col = on ? (v.G ? "#0f766e" : "#fff") : "#f3f4f6", line = on ? "#4f46e5" : "#d1d5db";
      if (nd.from !== null) o += '<line x1="' + X(nd.from) + '" y1="' + (Y(nd.level - 1) + 2) + '" x2="' + x + '" y2="' + (y - 6) + '" stroke="' + line + '" stroke-width="1.6"/>';
      var rr = n === 8 ? 9 : 7;
      if (nd.kind === "group") o += '<rect x="' + (x - rr) + '" y="' + (y - rr) + '" width="' + 2 * rr + '" height="' + 2 * rr + '" rx="3" fill="' + col + '" stroke="' + (on ? "#0f766e" : "#d1d5db") + '" stroke-width="2"/>';
      else if (nd.kind === "mux") o += '<path d="M' + (x - rr) + ' ' + (y - rr) + ' L' + (x + rr) + ' ' + (y - rr * 0.5) + ' L' + (x + rr) + ' ' + (y + rr * 0.5) + ' L' + (x - rr) + ' ' + (y + rr) + ' Z" fill="' + col + '" stroke="' + (on ? "#0f766e" : "#d1d5db") + '" stroke-width="2"/>';
      else o += '<circle cx="' + x + '" cy="' + y + '" r="' + rr + '" fill="' + col + '" stroke="' + (on ? "#0f766e" : "#d1d5db") + '" stroke-width="2"/>';
    });
    var yc = Y(net.depth + 1) + 24, ys = yc + 28;
    o += '<text x="8" y="' + yc + '" font-size="12" fill="#6b7280">carry in</text><text x="8" y="' + ys + '" font-size="12" fill="#6b7280">sum</text>';
    var known = 0;
    for (i = 0; i < n; i++) {
      var ok = i === 0 || net.carryLevel[i - 1] <= st.step, x2 = X(i);
      if (ok) known++;
      o += '<text x="' + x2 + '" y="' + yc + '" text-anchor="middle" font-size="' + fs + '" font-weight="800" fill="' + (ok ? "#e11d48" : "#d1d5db") + '" font-family="JetBrains Mono,monospace">' + (ok ? r.carries[i] : "?") + '</text>';
      o += '<text x="' + x2 + '" y="' + ys + '" text-anchor="middle" font-size="' + fs + '" font-weight="800" fill="' + (ok ? "#0f766e" : "#d1d5db") + '" font-family="JetBrains Mono,monospace">' + (ok ? (r.sum >>> i) & 1 : "?") + '</text>';
    }
    var coutKnown = net.carryLevel[n - 1] <= st.step;
    o += '<text x="' + (X(n - 1) - dx * 0.62) + '" y="' + yc + '" text-anchor="middle" font-size="10.5" fill="#6b7280">cout</text>';
    o += '<text x="' + (X(n - 1) - dx * 0.62) + '" y="' + ys + '" text-anchor="middle" font-size="' + fs + '" font-weight="800" fill="' + (coutKnown ? "#e11d48" : "#d1d5db") + '" font-family="JetBrains Mono,monospace">' + (coutKnown ? r.cout : "?") + '</text>';
    o += '<text x="8" y="' + (H - 12) + '" font-size="11.5" fill="#6b7280">● (G, P) combine   ■ lookahead group   ◆ select mux   filled = this span generates a carry</text>';
    o += '</svg>';
    $("av-svg").innerHTML = o;
    $("av-title").textContent = ARCH[st.arch][0] + ", " + n + " bits";
    $("av-desc").textContent = ARCH[st.arch][1];
    $("av-sum").textContent = a + " + " + b + (st.cin ? " + 1" : "") + " = " + (a + b + st.cin) + "   (" + hex(a, n) + " + " + hex(b, n) + " → carry out " + r.cout + ", sum " + hex(r.sum, n) + ")";
    $("av-stats").textContent = net.depth + " levels · " + net.nodes.length + " carry nodes · " + known + " of " + n + " sum bits known at this level · longest run of propagate bits for these inputs: " + r.longestPropagate;
    document.querySelectorAll(".av-arch button").forEach(function (bt) { bt.setAttribute("aria-pressed", bt.dataset.arch === st.arch ? "true" : "false"); });
  }
  function readInputs() { st.a = parse($("av-a").value); st.b = parse($("av-b").value); st.cin = $("av-cin").checked ? 1 : 0; st.n = parseInt($("av-n").value, 10); draw(); }
  function play() {
    if (timer) { clearInterval(timer); timer = null; $("av-play").textContent = "Play"; return; }
    var net = AdderViz.build(st.arch, st.n); if (st.step >= net.depth) st.step = 0;
    $("av-play").textContent = "Pause"; draw();
    timer = setInterval(function () { if (st.step >= net.depth) { clearInterval(timer); timer = null; $("av-play").textContent = "Play"; return; } st.step++; draw(); }, 600);
  }
  function init() {
    document.querySelectorAll(".av-arch button").forEach(function (bt) { bt.addEventListener("click", function () { st.arch = bt.dataset.arch; st.step = 0; draw(); }); });
    ["av-a", "av-b"].forEach(function (id) { $(id).addEventListener("input", readInputs); });
    $("av-cin").addEventListener("change", readInputs); $("av-n").addEventListener("change", function () { st.step = 0; readInputs(); });
    $("av-step").addEventListener("input", function () { st.step = parseInt(this.value, 10); draw(); });
    $("av-play").addEventListener("click", play);
    document.querySelectorAll(".av-presets button").forEach(function (bt) { bt.addEventListener("click", function () {
      var m = (1 << st.n) - 1, k = bt.dataset.p;
      if (k === "long") { $("av-a").value = m; $("av-b").value = 1; $("av-cin").checked = false; }
      if (k === "none") { $("av-a").value = st.n === 8 ? "0x55" : "0x5555"; $("av-b").value = st.n === 8 ? "0xAA" : "0xAAAA"; $("av-cin").checked = false; }
      if (k === "rand") { $("av-a").value = Math.floor(Math.random() * (m + 1)); $("av-b").value = Math.floor(Math.random() * (m + 1)); }
      st.step = 0; readInputs(); }); });
    readInputs();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
