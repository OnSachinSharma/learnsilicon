// node _tools/power-calculator/test.js : checks the engine against the Low-Power Design guide's measurements and problems
const E = require("../../assets/js/power-calculator-engine.js");
const fs = require("fs"), path = require("path");
let fail = 0;
function near(name, got, exp, rel = 0.01) {
  const ok = Math.abs(got - exp) <= Math.abs(exp) * rel; if (!ok) fail++;
  console.log(`${ok ? "ok  " : "FAIL"} ${name}: ${Number(got.toPrecision(5))} (expected ${exp})`);
}
// guide 1.1 worked example: 100,000 nodes, 2 fF, 1.8 V, 200 MHz, alpha 0.1 -> about 13 mW; half the supply -> about 3.2 mW
near("1.1 example W", E.switching(100000, 2, 10, 1.8, 200), 0.01296);
near("1.1 at 0.9 V", E.switching(100000, 2, 10, 0.9, 200), 0.00324);
// P1 and P2: 50 pF total, alpha 0.15
near("P1 W", E.switching(1, 50000, 15, 0.9, 500), 0.0030375);
near("P2 W", E.switching(1, 50000, 15, 0.72, 400), 0.0015552);
// P3: 32 flops, 8 fJ, loads 5% of cycles, one ICG of 20 fJ; at 1 MHz, W = fJ per cycle x 1e-9
const p3 = E.clock({ flops: 32, EflopfJ: 8, V: 1.8, fMHz: 1, loadPct: 5, perIcg: 32, EicgfJ: 20 });
near("P3 ungated fJ/cycle", p3.ungated * 1e9, 256); near("P3 gated fJ/cycle", p3.gated * 1e9, 32.8);
// chapter 2 register file: OpenSTA flops 1.04 mW for 256 flops at 100 MHz -> 40.6 fJ per flop per cycle
near("register file ungated W", E.clock({ flops: 256, EflopfJ: 40.625, V: 1.8, fMHz: 100, loadPct: 0, perIcg: 16, EicgfJ: 0 }).ungated, 0.00104);
// P9 and the chapter 5 block
near("P9 break-even s", E.breakEven(1, 2, 0.02), 505.05e-6);
const pg = JSON.parse(fs.readFileSync(path.join(__dirname, "pg_ref.json")));
near("5.2 break-even s", E.breakEven(pg.wake_nJ, pg.on_uW, pg.off_uW), 45.6e-6, 0.02);
// SKY130 scaling table must match the ring oscillator results exactly at the measured points
const ring = JSON.parse(fs.readFileSync(path.join(__dirname, "ring_ref.json")));
ring.forEach(r => { const s = E.scaling(r.vdd); near(`E at ${r.vdd} V`, s.EfJ, r.E_per_stage_transition_fJ, 0.001); near(`tp at ${r.vdd} V`, s.tpps, r.tp_ps, 0.001); });
near("energy ratio 0.9 V", E.scaling(0.9).energyRatio, 0.2258, 0.002);
near("power at fmax 0.9 V (1/52)", 1 / E.scaling(0.9).powerAtFmaxRatio, 52.0, 0.01);
// interpolation sits between its neighbours, and clamps outside the table
const m = E.scaling(0.85); if (!(m.EfJ > 1.793 && m.EfJ < 2.3428 && m.tpps < 746.91 && m.tpps > 277.01)) { fail++; console.log("FAIL interpolation 0.85 V"); } else console.log("ok   interpolation 0.85 V");
if (!E.scaling(2.5).clamped || !E.scaling(0.1).clamped) { fail++; console.log("FAIL clamp"); } else console.log("ok   clamp outside 0.3-1.8 V");
console.log(fail ? `${fail} FAILED` : "all passed"); process.exit(fail ? 1 : 0);
