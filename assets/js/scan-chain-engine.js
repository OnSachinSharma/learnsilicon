/* Scan chain animator engine: the ISCAS-89 s27 circuit with a mux-D scan chain
   (si -> r0 -> r1 -> r2 -> so), one injectable stuck-at fault, and the step-by-step
   scan test protocol. Pure functions; used by the page and by _tools/scan-chain/test.js. */
(function (root) {
  // s27 (Brglez, Bryan and Kozminski, ISCAS 1989). Gates in topological order.
  var GATES = [
    ["G14", "NOT", ["G0"]], ["G12", "NOR", ["G1", "G7"]], ["G13", "NOR", ["G2", "G12"]],
    ["G8", "AND", ["G14", "G6"]], ["G15", "OR", ["G12", "G8"]], ["G16", "OR", ["G3", "G8"]],
    ["G9", "NAND", ["G16", "G15"]], ["G11", "NOR", ["G5", "G9"]], ["G10", "NOR", ["G14", "G11"]],
    ["G17", "NOT", ["G11"]]
  ];
  var INPUTS = ["G0", "G1", "G2", "G3"];
  var FLOPS = [["G5", "G10"], ["G6", "G11"], ["G7", "G13"]];   // [Q net, D net], chain order r0, r1, r2
  var OUTPUT = "G17";
  // 32 collapsed stuck-at faults: [net, branch, value]; branch = [gate, pin] for one gate input,
  // ["D", k] for the D input of flop rk, or null for the whole net (stem).
  var FAULTS = [["G1",null,0],["G10",null,0],["G10",null,1],["G11",["G10",1],0],["G11",["D",1],0],["G11",["D",1],1],
    ["G11",null,0],["G11",null,1],["G12",["G13",1],0],["G12",["G15",0],0],["G12",null,0],["G12",null,1],["G13",null,0],
    ["G13",null,1],["G14",["G10",0],0],["G14",["G8",0],1],["G14",null,0],["G14",null,1],["G15",null,1],["G16",null,1],
    ["G17",null,0],["G17",null,1],["G2",null,0],["G3",null,0],["G5",null,0],["G6",null,1],["G7",null,0],
    ["G8",["G15",1],0],["G8",["G16",1],0],["G8",null,0],["G8",null,1],["G9",null,0]];
  // Six ATPG tests (SAT-based, from our Design for Test guide): scan state [r0, r1, r2] and inputs [G0..G3].
  var PATTERNS = [
    { st: [0, 0, 0], pi: [0, 1, 1, 1] }, { st: [1, 0, 0], pi: [1, 0, 0, 1] }, { st: [0, 0, 0], pi: [1, 0, 0, 1] },
    { st: [0, 1, 0], pi: [0, 1, 0, 0] }, { st: [0, 1, 1], pi: [1, 0, 0, 1] }, { st: [0, 0, 0], pi: [0, 0, 0, 0] }];
  function op(t, a) {
    switch (t) {
      case "NOT": return 1 - a[0];
      case "AND": return a[0] & a[1];
      case "NAND": return 1 - (a[0] & a[1]);
      case "OR": return a[0] | a[1];
      case "NOR": return 1 - (a[0] | a[1]);
    }
    throw new Error(t);
  }
  // Evaluate the logic. pi: [G0..G3], st: [r0, r1, r2]. Returns {v: net values, d: [D0, D1, D2], out}.
  function evaluate(pi, st, f) {
    var v = {}, i;
    function stem(n, x) { return f && !f[1] && f[0] === n ? f[2] : x; }
    for (i = 0; i < 4; i++) v[INPUTS[i]] = stem(INPUTS[i], pi[i]);
    for (i = 0; i < 3; i++) v[FLOPS[i][0]] = stem(FLOPS[i][0], st[i]);
    GATES.forEach(function (g) {
      var a = g[2].map(function (n, k) { return f && f[1] && f[1][0] === g[0] && f[1][1] === k ? f[2] : v[n]; });
      v[g[0]] = stem(g[0], op(g[1], a));
    });
    var d = FLOPS.map(function (fl, k) { return f && f[1] && f[1][0] === "D" && f[1][1] === k ? f[2] : v[fl[1]]; });
    return { v: v, d: d, out: v[OUTPUT] };
  }
  // The scan test as a list of steps: for each pattern, 3 shifts (loading it while the previous
  // response leaves) then one capture; 3 final shifts unload the last response. (P + 1)·L + P steps.
  function schedule(pats) {
    var L = 3, s = [];
    for (var p = 0; p <= pats.length; p++) {
      for (var k = L - 1; k >= 0; k--) s.push({ kind: "shift", p: p, si: p < pats.length ? pats[p].st[k] : 0, outOf: p - 1, bit: k });
      if (p < pats.length) s.push({ kind: "capture", p: p, pi: pats[p].pi });
    }
    return s;
  }
  // Run the schedule on the good and the faulty circuit side by side. Returns one frame per step
  // (state after the step) with what was observed; frame 0 is the reset state.
  function run(pats, f) {
    var sch = schedule(pats), g = [0, 0, 0], b = [0, 0, 0], frames = [{ g: g.slice(), b: b.slice(), step: null }];
    var detectedAt = -1;
    sch.forEach(function (s, i) {
      var fr = { step: s };
      if (s.kind === "shift") {
        fr.soG = g[2]; fr.soB = b[2];             // so is r2 before the clock edge
        fr.observe = s.outOf >= 0;
        // in shift mode the flop Q stems still matter: a stuck flop output corrupts the chain
        var sg = [s.si, g[0], g[1]], sb = [s.si, sb0(b, f, 0), sb0(b, f, 1)];
        g = sg; b = sb;
        if (fr.observe && fr.soG !== obsSo(fr.soB, f)) { fr.mismatch = true; }
        fr.soB = obsSo(fr.soB, f);
      } else {
        var eg = evaluate(s.pi, g, null), eb = evaluate(s.pi, b, f);
        fr.outG = eg.out; fr.outB = eb.out; fr.evG = eg; fr.evB = eb; fr.observe = true;
        if (eg.out !== eb.out) fr.mismatch = true;
        g = eg.d.slice(); b = eb.d.slice();
      }
      fr.g = g.slice(); fr.b = b.slice();
      if (fr.mismatch && detectedAt < 0) detectedAt = i + 1;
      frames.push(fr);
    });
    return { frames: frames, detectedAt: detectedAt, steps: sch.length };
  }
  // A stuck flop output (Q stem) also feeds the next flop in the chain and scan-out.
  function sb0(b, f, k) { return f && !f[1] && f[0] === FLOPS[k][0] ? f[2] : b[k]; }
  function obsSo(x, f) { return f && !f[1] && f[0] === FLOPS[2][0] ? f[2] : x; }
  function faultName(f) {
    var w = f[1] ? (f[1][0] === "D" ? f[0] + " → D of r" + f[1][1] : f[0] + " → " + f[1][0] + " input " + (f[1][1] + 1)) : f[0];
    return w + " stuck-at-" + f[2];
  }
  var api = { GATES: GATES, INPUTS: INPUTS, FLOPS: FLOPS, OUTPUT: OUTPUT, FAULTS: FAULTS, PATTERNS: PATTERNS,
    evaluate: evaluate, schedule: schedule, run: run, faultName: faultName };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.ScanViz = api;
})(this);
