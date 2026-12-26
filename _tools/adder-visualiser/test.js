// node _tools/adder-visualiser/test.js : every architecture adds correctly; node and level counts match theory
const { build, evaluate } = require("../../assets/js/adder-visualiser-engine.js");
let fail = 0;
function eq(name, got, exp) { const ok = got === exp; if (!ok) fail++; console.log(`${ok ? "ok  " : "FAIL"} ${name}: ${got} (expected ${exp})`); }
for (const arch of ["ripple", "cla", "csel", "ks", "bk"]) {
  for (const n of [8, 16]) {
    const net = build(arch, n); let bad = 0;
    const lim = n === 8 ? 256 : 0;
    const pairs = [];
    if (lim) { for (let a = 0; a < 256; a++) for (let b = 0; b < 256; b++) pairs.push([a, b]); }
    else { let s = 12345; const r = () => (s = (s * 1103515245 + 12345) >>> 0) & 0xFFFF; for (let k = 0; k < 20000; k++) pairs.push([r(), r()]); pairs.push([0xFFFF, 1]); }
    for (const [a, b] of pairs) for (const cin of [0, 1]) {
      const r = evaluate(net, a, b, cin), e = a + b + cin;
      if (r.sum !== (e & ((1 << n) - 1)) || r.cout !== (e >> n)) bad++;
      // each node's G must equal the true carry out of its span: checked indirectly by the final carries
    }
    eq(`${arch} n=${n} wrong sums (${pairs.length * 2} cases)`, bad, 0);
  }
}
// theory: Kogge-Stone n log n - n + 1 nodes, log n levels; Brent-Kung 2n - 2 - log n nodes, 2 log n - 1 levels
for (const n of [8, 16, 32]) {
  const L = Math.log2(n), ks = build("ks", n), bk = build("bk", n), rc = build("ripple", n);
  eq(`KS n=${n} nodes`, ks.nodes.length, n * L - n + 1); eq(`KS n=${n} levels`, ks.depth, L);
  eq(`BK n=${n} nodes`, bk.nodes.length, 2 * n - 2 - L); eq(`BK n=${n} levels`, bk.depth, 2 * L - 1);
  eq(`ripple n=${n} levels`, rc.depth, n - 1);
}
// final carry of every node must cover span [0, bit]: the network really computes all carries
for (const arch of ["ripple", "cla", "csel", "ks", "bk"]) {
  const net = build(arch, 16); eq(`${arch}: every bit covers [0, i]`, net.carryLevel.length, 16);
  const cover = {}; net.nodes.forEach(nd => { if (nd.lo === 0) cover[nd.bit] = true; });
  let missing = 0; for (let i = 1; i < 16; i++) if (!cover[i]) missing++; eq(`${arch}: bits without a full-span node`, missing, 0);
}
console.log(fail ? `${fail} FAILED` : "all passed"); process.exit(fail ? 1 : 0);
