// node _tools/scan-chain/test.js : the s27 engine matches our Python reference, the scan protocol
// takes (P + 1)·L + P steps, and the six patterns detect all 32 collapsed faults through the chain.
const E = require("../../assets/js/scan-chain-engine.js");
const ref = require("./s27_ref.json");
let fail = 0;
function eq(name, got, exp) { const ok = JSON.stringify(got) === JSON.stringify(exp); if (!ok) fail++; console.log(`${ok ? "ok  " : "FAIL"} ${name}: ${JSON.stringify(got)}${ok ? "" : " (expected " + JSON.stringify(exp) + ")"}`); }
// 1. logic: all 128 combinations of 4 inputs and 3 flop values against Python (dftlib.simulate)
let bad = 0;
for (const r of ref.rows) {
  const e = E.evaluate(r.slice(0, 4), r.slice(4, 7), null);
  if (JSON.stringify([e.out, ...e.d]) !== JSON.stringify(r.slice(7))) bad++;
}
eq("good-circuit rows that differ from Python (of 128)", bad, 0);
// 2. the fault list is the Python collapsed list (PPOk = D of rk)
const conv = ref.faults.map(([n, br, v]) => [n, br ? (br[0].startsWith("PPO") ? ["D", +br[0].slice(3)] : br) : null, v]);
eq("fault list identical to Python's collapsed list", JSON.stringify(conv.map(String).sort()) === JSON.stringify(E.FAULTS.map(String).sort()), true);
// 3. protocol length and shifting: a pattern shifted in lands in the right flops
const P = E.PATTERNS.length;
eq("steps for 6 patterns, L = 3", E.schedule(E.PATTERNS).length, (P + 1) * 3 + P);
const r0 = E.run(E.PATTERNS, null);
eq("fault-free run never mismatches", r0.detectedAt, -1);
eq("state after first 3 shifts = pattern 0", r0.frames[3].g, E.PATTERNS[0].st);
eq("state after capture + 3 more shifts = pattern 1", r0.frames[7].g, E.PATTERNS[1].st);
// 4. every fault detected (Python fault simulation of the same tests detects all 32)
let det = 0, worst = 0;
for (const f of E.FAULTS) { const r = E.run(E.PATTERNS, f); if (r.detectedAt > 0) { det++; worst = Math.max(worst, r.detectedAt); } else console.log("  missed", E.faultName(f)); }
eq("faults detected (of 32)", det, 32);
console.log("  latest first detection at step", worst, "of", r0.steps);
// 5. a broken engine must fail: swap NOR for OR in G11 and count wrong rows
const saved = E.GATES[7][1]; E.GATES[7][1] = "OR"; let bad2 = 0;
for (const r of ref.rows) { const e = E.evaluate(r.slice(0, 4), r.slice(4, 7), null); if (JSON.stringify([e.out, ...e.d]) !== JSON.stringify(r.slice(7))) bad2++; }
E.GATES[7][1] = saved; eq("a planted gate bug is caught", bad2 > 0, true);
console.log(fail ? `${fail} FAILED` : "all passed"); process.exit(fail ? 1 : 0);
