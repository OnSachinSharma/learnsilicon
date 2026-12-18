// node _tools/timing-calculator/test.js : checks the engine against OpenSTA results and the guide's problems
const { compute } = require("../../assets/js/timing-calculator-engine.js");
const base = { period: 2, launchLat: 0, captureLat: 0, tcqMax: 0, tcqMin: 0, logicMax: 0, logicMin: 0,
  setup: 0, hold: 0, uncSetup: 0, uncHold: 0, mcp: 1, holdBack: true };
let fail = 0;
function near(name, got, exp, tol = 0.0015) {
  const ok = Math.abs(got - exp) <= tol; if (!ok) fail++;
  console.log(`${ok ? "ok  " : "FAIL"} ${name}: ${got.toFixed(4)} (expected ${exp})`);
}
// OpenSTA, design top, 2 ns, ideal clocks: setup 1.488, hold 0.413
let r = compute({ ...base, tcqMax: 0.297, logicMax: 0.106, setup: 0.109, tcqMin: 0.297, logicMin: 0.083, hold: -0.033 });
near("top setup slack", r.setupSlack, 1.488); near("top hold slack", r.holdSlack, 0.413);
// OpenSTA, design top at 0.4 ns: setup -0.112; MCP -setup 2: +0.288, hold at 0.4 ns +0.013; with -hold 1: +0.413
const top = { ...base, tcqMax: 0.297, logicMax: 0.106, setup: 0.109, tcqMin: 0.297, logicMin: 0.083, hold: -0.033, period: 0.4 };
near("0.4 ns setup", compute(top).setupSlack, -0.112);
near("mcp2 setup", compute({ ...top, mcp: 2, holdBack: false }).setupSlack, 0.288);
near("mcp2 hold, no -hold", compute({ ...top, mcp: 2, holdBack: false }).holdSlack, 0.013);
near("mcp2 hold, -hold 1", compute({ ...top, mcp: 2, holdBack: true }).holdSlack, 0.413);
near("0.45 ns setup (P6)", compute({ ...top, period: 0.45 }).setupSlack, -0.062);
// OpenSTA, design top2 r3->r4: launch 0.167, capture 1.015, clk-q 0.317, hold -0.053: -0.478 (rounded inputs)
near("top2 hold", compute({ ...base, launchLat: 0.167, captureLat: 1.015, tcqMin: 0.317, hold: -0.053 }).holdSlack, -0.478, 0.002);
// guide problems
near("P1", compute({ ...base, period: 1.8, tcqMax: 0.30, logicMax: 1.20, setup: 0.10, uncSetup: 0.05 }).setupSlack, 0.15);
near("P2 fmax MHz", compute({ ...base, period: 1.8, tcqMax: 0.30, logicMax: 1.20, setup: 0.10, uncSetup: 0.05 }).fmaxMHz, 606.06, 0.01);
near("P3", compute({ ...base, captureLat: 0.30, tcqMin: 0.25, logicMin: 0.05, hold: 0.08, uncHold: 0.02 }).holdSlack, -0.10);
near("P4", compute({ ...base, launchLat: 0.30, tcqMin: 0.25, logicMin: 0.05, hold: 0.08, uncHold: 0.02 }).holdSlack, 0.50);
const p7 = { ...base, period: 1.0, mcp: 2, tcqMax: 0, logicMax: 1.5, setup: 0.1, tcqMin: 0, logicMin: 0.6, hold: 0.05 };
near("P7 setup", compute(p7).setupSlack, 0.4); near("P7 hold forgotten", compute({ ...p7, holdBack: false }).holdSlack, -0.45);
console.log(fail ? `${fail} FAILED` : "all passed"); process.exit(fail ? 1 : 0);
