(function () {
  var E = window.ScanViz, P = E.PATTERNS, NP = P.length;
  var st = { f: -1, i: 0 }, timer = null, R = null;
  function $(id) { return document.getElementById(id); }
  // schematic positions: sources on the left, gates by logic level, flop D inputs and the output on the right
  var SRC = { G0: [70, 60], G1: [70, 140], G2: [70, 205], G3: [70, 285], G5: [70, 345], G6: [70, 395], G7: [70, 445] };
  var SRCLAB = { G0: "G0", G1: "G1", G2: "G2", G3: "G3", G5: "r0 · G5", G6: "r1 · G6", G7: "r2 · G7" };
  var POS = { G14: [190, 44], G12: [190, 150], G13: [330, 195], G8: [330, 330], G15: [470, 160], G16: [470, 280],
    G9: [610, 220], G11: [750, 300], G10: [880, 120], G17: [880, 380] };
  var GW = 78, GH = 40;
  var SINK = { D0: [1030, 140, "D of r0"], D1: [1030, 320, "D of r1"], D2: [1030, 215, "D of r2"], OUT: [1030, 400, "out G17"] };
  function outPt(n) { return SRC[n] ? [SRC[n][0] + 8, SRC[n][1]] : [POS[n][0] + GW, POS[n][1] + GH / 2]; }
  function inPt(g, k, nin) { var p = POS[g]; return [p[0], p[1] + (nin === 1 ? GH / 2 : (k === 0 ? 11 : GH - 11))]; }
  function val(fr, n, side) { var ev = side === "g" ? fr.evG : fr.evB; return ev ? ev.v[n] : null; }
  function lab(g, b) { if (g === null || g === undefined) return ""; return g === b ? String(g) : g + "/" + b; }
  function col(g, b) { return g === null || g === undefined ? "#9aa2ab" : g !== b ? "#e11d48" : g ? "#0f766e" : "#5f6670"; }
  function wire(a, b, c, w, off) {
    var mx = b[0] - 16 - (off || 0);
    return '<path d="M' + a[0] + ' ' + a[1] + ' H' + mx + ' V' + b[1] + ' H' + b[0] + '" fill="none" stroke="' + c + '" stroke-width="' + w + '"/>';
  }
  function xmark(x, y) { return '<g transform="translate(' + x + ' ' + y + ')"><line x1="-7" y1="-7" x2="7" y2="7" stroke="#e11d48" stroke-width="3"/><line x1="-7" y1="7" x2="7" y2="-7" stroke="#e11d48" stroke-width="3"/></g>'; }
  function draw() {
    var f = st.f >= 0 ? E.FAULTS[st.f] : null, fr = R.frames[st.i], s = fr.step, cap = s && s.kind === "capture";
    var o = '<svg viewBox="0 0 1130 660" role="img" aria-label="s27 with its scan chain" style="width:100%;height:auto;font-family:Inter,system-ui,sans-serif"><g transform="translate(0 168)">';
    o += '<rect x="20" y="16" width="1090" height="470" rx="14" fill="' + (cap ? "#f0fdfa" : "#f6f7f9") + '" stroke="#e3e5e8"/>';
    o += '<text x="36" y="38" font-size="13" font-weight="700" fill="' + (cap ? "#0f766e" : "#9aa2ab") + '">' + (cap ? "Capture: se = 0, the flops take their D inputs from this logic" : "Shift: se = 1, the flops ignore this logic and pass bits along the chain") + '</text>';
    // wires
    E.GATES.forEach(function (g) {
      g[2].forEach(function (n, k) {
        var gv = cap ? val(fr, n, "g") : null, bv = cap ? val(fr, n, "b") : null;
        if (cap && f && f[1] && f[1][0] === g[0] && f[1][1] === k) bv = f[2];
        o += wire(outPt(n), inPt(g[0], k, g[2].length), cap ? col(gv, bv) : "#c5cad1", cap && gv !== bv ? 2.6 : 1.4, k * 6);
        if (f && f[1] && f[1][0] === g[0] && f[1][1] === k) { var q = inPt(g[0], k, g[2].length); o += xmark(q[0] - 9, q[1]); }
      });
    });
    var sinks = [["D0", "G10", 0], ["D1", "G11", 1], ["D2", "G13", 2], ["OUT", "G17", -1]];
    sinks.forEach(function (sk) {
      var p = SINK[sk[0]], gv = cap ? val(fr, sk[1], "g") : null, bv = cap ? val(fr, sk[1], "b") : null;
      if (cap && sk[2] >= 0) bv = fr.evB.d[sk[2]];
      o += wire(outPt(sk[1]), [p[0], p[1]], cap ? col(gv, bv) : "#c5cad1", cap && gv !== bv ? 2.6 : 1.4, 0);
      o += '<text x="' + (p[0] + 6) + '" y="' + (p[1] + 4) + '" font-size="12" fill="#5f6670">' + p[2] + '</text>';
      if (cap) o += '<text x="' + (p[0] - 22) + '" y="' + (p[1] - 6) + '" font-size="13" font-weight="800" font-family="JetBrains Mono,monospace" fill="' + col(gv, bv) + '">' + lab(gv, bv) + '</text>';
      if (f && f[1] && f[1][0] === "D" && f[1][1] === sk[2]) o += xmark(p[0] - 30, p[1]);
    });
    // sources
    Object.keys(SRC).forEach(function (n) {
      var p = SRC[n], gv = cap ? val(fr, n, "g") : null, bv = cap ? val(fr, n, "b") : null;
      o += '<text x="' + (p[0] - 6) + '" y="' + (p[1] + 4) + '" text-anchor="end" font-size="12.5" fill="#1c1f23">' + SRCLAB[n] + '</text>';
      o += '<circle cx="' + (p[0] + 4) + '" cy="' + p[1] + '" r="4" fill="' + col(gv, bv) + '"/>';
      if (cap) o += '<text x="' + (p[0] + 14) + '" y="' + (p[1] - 7) + '" font-size="13" font-weight="800" font-family="JetBrains Mono,monospace" fill="' + col(gv, bv) + '">' + lab(gv, bv) + '</text>';
      if (f && !f[1] && f[0] === n) o += xmark(p[0] + 30, p[1]);
    });
    // gates
    E.GATES.forEach(function (g) {
      var p = POS[g[0]], gv = cap ? val(fr, g[0], "g") : null, bv = cap ? val(fr, g[0], "b") : null;
      o += '<rect x="' + p[0] + '" y="' + p[1] + '" width="' + GW + '" height="' + GH + '" rx="8" fill="#fff" stroke="' + (cap ? col(gv, bv) : "#c5cad1") + '" stroke-width="1.8"/>';
      o += '<text x="' + (p[0] + GW / 2) + '" y="' + (p[1] + 17) + '" text-anchor="middle" font-size="12" font-weight="800" fill="#1c1f23">' + g[1] + '</text>';
      o += '<text x="' + (p[0] + GW / 2) + '" y="' + (p[1] + 32) + '" text-anchor="middle" font-size="11" fill="#5f6670">' + g[0] + '</text>';
      if (cap) o += '<text x="' + (p[0] + GW + 6) + '" y="' + (p[1] + GH / 2 - 6) + '" font-size="13" font-weight="800" font-family="JetBrains Mono,monospace" fill="' + col(gv, bv) + '">' + lab(gv, bv) + '</text>';
      if (f && !f[1] && f[0] === g[0]) o += xmark(p[0] + GW + 12, p[1] + GH / 2 + 10);
    });
    o += '</g>';
    // scan chain row (top)
    var y = 58, xs = [300, 520, 740];
    o += '<text x="36" y="' + (y - 38) + '" font-size="13" font-weight="700" fill="#1c1f23">Scan chain</text>';
    o += '<path d="M150 ' + y + ' H' + (xs[0] - 4) + '" stroke="#d97706" stroke-width="3.5" fill="none"/>';
    for (var k = 0; k < 3; k++) {
      var gx = fr.g[k], bx = fr.b[k], c = col(gx, bx), xk = xs[k];
      o += '<rect x="' + xk + '" y="' + (y - 34) + '" width="96" height="68" rx="10" fill="#fff" stroke="' + c + '" stroke-width="2.4"/>';
      o += '<text x="' + (xk + 48) + '" y="' + (y - 12) + '" text-anchor="middle" font-size="12" fill="#5f6670">r' + k + ' (G' + (5 + k) + ')</text>';
      o += '<text x="' + (xk + 48) + '" y="' + (y + 20) + '" text-anchor="middle" font-size="22" font-weight="800" font-family="JetBrains Mono,monospace" fill="' + c + '">' + lab(gx, bx) + '</text>';
      if (f && !f[1] && f[0] === E.FLOPS[k][0]) o += xmark(xk + 108, y - 14);
      if (k < 2) o += '<path d="M' + (xk + 96) + ' ' + y + ' H' + (xs[k + 1] - 4) + '" stroke="#d97706" stroke-width="3.5" fill="none"/>';
    }
    o += '<path d="M' + (xs[2] + 96) + ' ' + y + ' H' + (xs[2] + 150) + '" stroke="#d97706" stroke-width="3.5" fill="none"/>';
    o += '<text x="140" y="' + (y + 5) + '" text-anchor="end" font-size="14" font-weight="800" fill="#d97706">si</text>';
    o += '<text x="' + (xs[2] + 158) + '" y="' + (y + 5) + '" font-size="14" font-weight="800" fill="#d97706">so</text>';
    // bits waiting to go in, and bits that came out
    var upto = st.i, ins = [], outs = [];
    R.frames.slice(1).forEach(function (q, j) {
      if (q.step.kind !== "shift") return;
      if (j >= upto && q.step.p < NP) ins.push(q.step.si);
      if (j < upto && q.observe) outs.push(q);
    });
    var nextIn = ins.slice(0, 6);
    o += '<text x="36" y="' + (y + 60) + '" font-size="12" fill="#5f6670">next into si:</text><text x="130" y="' + (y + 60) + '" font-size="14" font-weight="700" font-family="JetBrains Mono,monospace" fill="#d97706">' + (nextIn.join(" ") || "—") + (ins.length > 6 ? " …" : "") + '</text>';
    var ot = outs.slice(-12).map(function (q) { return '<tspan fill="' + (q.mismatch ? "#e11d48" : "#0f766e") + '">' + lab(q.soG, q.soB) + '</tspan>'; }).join(" ");
    o += '<text x="560" y="' + (y + 60) + '" font-size="12" fill="#5f6670">out of so (good/faulty):</text><text x="720" y="' + (y + 60) + '" font-size="14" font-weight="700" font-family="JetBrains Mono,monospace">' + (ot || "—") + '</text>';
    if (cap) o += '<text x="36" y="' + (y + 88) + '" font-size="13" fill="#1c1f23">inputs G0..G3 = ' + s.pi.join(" ") + ' · out G17 = <tspan font-weight="800" fill="' + col(fr.outG, fr.outB) + '">' + lab(fr.outG, fr.outB) + '</tspan> (observed on a pin)</text>';
    o += '</svg>';
    $("sc-svg").innerHTML = o;
    // text
    var t;
    if (!s) t = "Reset. The chain holds 0 0 0. Press Step or Play to start shifting in the first test.";
    else if (s.kind === "shift") {
      var n = 3 - s.bit;
      t = (s.p < NP ? "Shift " + n + " of 3: bit " + s.si + " enters si for test " + (s.p + 1) + ". " : "Final shift " + n + " of 3. ") +
        (s.outOf >= 0 ? "The bit leaving so belongs to the response of test " + (s.outOf + 1) + "." : "Nothing useful leaves so yet.");
    } else t = "Capture for test " + (s.p + 1) + ": inputs applied, se = 0 for one clock, and each flop loads the value on its D input. The output pin is compared now.";
    $("sc-text").textContent = t;
    $("sc-steplab").textContent = "step " + st.i + " of " + R.steps;
    $("sc-step").value = st.i;
    var d = R.detectedAt;
    $("sc-det").innerHTML = !f ? "No fault injected: every observed bit matches the good circuit." :
      d < 0 ? "Not detected by these tests." :
      st.i >= d ? '<b style="color:#e11d48">Detected</b> at step ' + d + ': the faulty chip gave a different bit there, so the tester would reject it.' :
      "Watch for a red value at the output pin or at so. (It first differs at step " + d + ".)";
  }
  function set(i) { st.i = Math.max(0, Math.min(R.steps, i)); draw(); }
  function stop() { if (timer) { clearInterval(timer); timer = null; $("sc-play").textContent = "Play"; } }
  function init() {
    var sel = $("sc-fault"), o = '<option value="-1">No fault</option>';
    E.FAULTS.forEach(function (f, k) { o += '<option value="' + k + '">' + E.faultName(f) + '</option>'; });
    sel.innerHTML = o;
    sel.addEventListener("change", function () { st.f = +sel.value; R = E.run(P, st.f >= 0 ? E.FAULTS[st.f] : null); draw(); });
    R = E.run(P, null); $("sc-step").max = R.steps;
    $("sc-step").addEventListener("input", function (e) { stop(); set(+e.target.value); });
    $("sc-next").addEventListener("click", function () { stop(); set(st.i + 1); });
    $("sc-prev").addEventListener("click", function () { stop(); set(st.i - 1); });
    $("sc-reset").addEventListener("click", function () { stop(); set(0); });
    $("sc-rand").addEventListener("click", function () { stop(); var k = Math.floor(Math.random() * E.FAULTS.length); sel.value = k; st.f = k; R = E.run(P, E.FAULTS[k]); set(0); });
    $("sc-play").addEventListener("click", function () {
      if (timer) return stop();
      if (st.i >= R.steps) set(0);
      $("sc-play").textContent = "Pause";
      timer = setInterval(function () { if (st.i >= R.steps) return stop(); set(st.i + 1); }, 900);
    });
    var pt = "";
    P.forEach(function (p, k) { pt += "<tr><td>" + (k + 1) + "</td><td>" + p.st.join(" ") + "</td><td>" + p.pi.join(" ") + "</td></tr>"; });
    $("sc-pats").innerHTML = pt;
    draw();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
