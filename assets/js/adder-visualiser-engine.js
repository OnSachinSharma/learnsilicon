/* Adder visualiser engine: builds the carry network of five adder architectures
   and evaluates it for given inputs. Pure functions; used by the page and by
   _tools/adder-visualiser/test.js. */
(function (root) {
  // Each node combines the (G, P) of span [lo, i] at bit i with the span ending at bit j = lo' - 1.
  // node = {bit, level, from, lo, kind}; after the node, bit i holds span [from's lo, i].
  function build(arch, n, block) {
    block = block || 4;
    var nodes = [], span = [], lvl = [];
    for (var i = 0; i < n; i++) { span[i] = i; lvl[i] = 0; }   // span[i] = lowest bit covered by bit i's (G,P)
    function comb(i, j, level, kind) {
      nodes.push({ bit: i, from: j, level: level, lo: span[j], kind: kind || "pg" });
      span[i] = span[j]; lvl[i] = level;
    }
    var L = Math.round(Math.log2(n)), l, i, k;
    if (arch === "ripple") {
      for (i = 1; i < n; i++) comb(i, i - 1, i);
    } else if (arch === "ks") {
      for (l = 0; l < L; l++) {
        var snap = span.slice(), d = 1 << l, ops = [];
        for (i = n - 1; i >= d; i--) ops.push(i);
        ops.forEach(function (i) { nodes.push({ bit: i, from: i - d, level: l + 1, lo: snap[i - d], kind: "pg" }); span[i] = snap[i - d]; lvl[i] = l + 1; });
      }
    } else if (arch === "bk") {
      var level = 0;
      for (l = 0; l < L; l++) { level++; for (i = 0; i < n; i++) if ((i + 1) % (1 << (l + 1)) === 0) comb(i, i - (1 << l), level); }
      for (l = L - 2; l >= 0; l--) { level++; for (i = 0; i < n; i++) if ((i + 1) % (1 << (l + 1)) === (1 << l) && i >= (1 << (l + 1))) comb(i, i - (1 << l), level); }
    } else if (arch === "cla") {
      // 4-bit lookahead groups: inside a group every carry is one wide gate (level 1 for group 0);
      // the group carry then steps one group per level.
      for (k = 0; k * block < n; k++) {
        var lo = k * block;
        for (i = lo + 1; i < Math.min(n, lo + block); i++) { span[i] = lo; }
        if (k === 0) { for (i = 1; i < Math.min(n, block); i++) { nodes.push({ bit: i, from: null, level: 1, lo: 0, kind: "group" }); lvl[i] = 1; } }
        else for (i = lo; i < Math.min(n, lo + block); i++) { nodes.push({ bit: i, from: lo - 1, level: k + 1, lo: 0, kind: "group" }); span[i] = 0; lvl[i] = k + 1; }
      }
    } else if (arch === "csel") {
      // blocks of `block` bits ripple locally (both carry-in cases at once), then a mux per block picks.
      for (k = 0; k * block < n; k++) {
        var lo2 = k * block;
        for (i = lo2 + 1; i < Math.min(n, lo2 + block); i++) { nodes.push({ bit: i, from: i - 1, level: i - lo2, lo: lo2, kind: "pg" }); span[i] = lo2; lvl[i] = i - lo2; }
      }
      for (k = 1; k * block < n; k++) {
        var lo3 = k * block;
        for (i = lo3; i < Math.min(n, lo3 + block); i++) { nodes.push({ bit: i, from: lo3 - 1, level: block - 1 + k, lo: 0, kind: "mux" }); span[i] = 0; lvl[i] = block - 1 + k; }
      }
    }
    var depth = 0; nodes.forEach(function (nd) { depth = Math.max(depth, nd.level); });
    return { arch: arch, n: n, nodes: nodes, depth: depth, carryLevel: lvl.slice() };
  }
  // (G, P) of bits lo..hi, with cin folded into bit 0's generate.
  function spanGP(a, b, cin, lo, hi) {
    var G = 0, P = 1;
    for (var i = lo; i <= hi; i++) {
      var ai = (a >>> i) & 1, bi = (b >>> i) & 1, g = ai & bi, p = ai ^ bi;
      if (i === 0) g = g | (p & cin);
      G = g | (p & G); P = P & p;
    }
    return { G: G, P: P };
  }
  function evaluate(net, a, b, cin) {
    // Evaluates the network itself, level by level: each node combines the (G, P) its two inputs held
    // at the end of the previous level. Carries come from the network, not from a + b.
    var n = net.n, mask = n >= 32 ? 0xFFFFFFFF : (1 << n) - 1;
    a = a & mask; b = b & mask; cin = cin & 1;
    var gp = [], i;
    for (i = 0; i < n; i++) {
      var ai = (a >>> i) & 1, bi = (b >>> i) & 1, g = ai & bi, p = ai ^ bi;
      if (i === 0) g = g | (p & cin);
      gp.push({ G: g, P: p });
    }
    var vals = new Array(net.nodes.length);
    for (var lv = 1; lv <= net.depth; lv++) {
      var snap = gp.map(function (x) { return { G: x.G, P: x.P }; });
      net.nodes.forEach(function (nd, k) {
        if (nd.level !== lv) return;
        var hi;
        if (nd.kind === "group") {            // one wide lookahead gate over the group's own bits
          var glo = nd.bit - (nd.bit % 4); hi = spanGP(a, b, cin, glo, nd.bit);
          if (nd.from !== null) hi = { G: hi.G | (hi.P & snap[nd.from].G), P: hi.P & snap[nd.from].P };
        } else {
          var x = snap[nd.bit], y = snap[nd.from];
          hi = { G: x.G | (x.P & y.G), P: x.P & y.P };
        }
        gp[nd.bit] = hi; vals[k] = hi;
      });
    }
    var carries = [cin], sum = 0, run = 0, longest = 0;
    for (i = 0; i < n; i++) {
      carries.push(gp[i].G);
      var pi = ((a >>> i) & 1) ^ ((b >>> i) & 1);
      sum |= (pi ^ carries[i]) << i;
      run = pi ? run + 1 : 0; if (run > longest) longest = run;
    }
    return { sum: sum >>> 0, cout: carries[n], carries: carries, vals: vals, longestPropagate: longest };
  }
  var api = { build: build, evaluate: evaluate, spanGP: spanGP };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.AdderViz = api;
})(this);
