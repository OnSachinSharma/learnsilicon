// Checks the engine against closed-form results. Run: node test.js
const E = require('./engine.js');
let fails = 0;
function check(name, got, want, tol) {
  const err = Math.abs(got - want) / Math.abs(want);
  const ok = err <= tol;
  if (!ok) fails++;
  console.log((ok ? 'PASS ' : 'FAIL ') + name + ': got ' + got.toPrecision(5) + ', want ' + want.toPrecision(5) + ' (' + (err * 100).toFixed(2) + '%)');
}
// 1. Poisson centre coefficient for a square (Shakeri & Meindl give 0.0736-0.0737)
check('square Poisson coefficient', E.poissonCentre(1, 1), 0.07367, 0.002);
// 2. Long thin strip tends to the 1-D result J*b^2/8
check('thin strip -> 1/8', E.poissonCentre(20, 1), 0.125, 0.001);
// 3. Mesh solver with an ideal ring matches the continuum estimate
const base = { W: 1000, H: 1000, rowH: 2.72, hotspot: 1, padsPerSide: 50,
  rail: { rs: 0.125, w: 0.48, em: 2.8 },
  v: { rs: 0.047, w: 2, pitch: 10, em: 6.8 }, h: { rs: 0.047, w: 2, pitch: 10, em: 6.8 },
  ring: { w: 1e6 } };
const I = 0.1;
const r = E.solve(base, I), est = E.meshEstimate(base, I);
check('mesh solver vs 0.0737*Rs*I (ideal ring, 100x100 mesh)', r.meshMax, est.drop, 0.02);
check('...and vs the textbook number', r.meshMax, 0.0737 * (0.047 * 10 / 2) * I, 0.02);
// 4. Anisotropic, rectangular core
const b2 = JSON.parse(JSON.stringify(base));
Object.assign(b2, { W: 2000, H: 800 }); b2.v = { rs: 0.047, w: 1.6, pitch: 20, em: 6.8 }; b2.h = { rs: 0.0285, w: 3, pitch: 16, em: 10.17 };
const r2 = E.solve(b2, 0.3), e2 = E.meshEstimate(b2, 0.3);
check('anisotropic rectangle: solver vs series', r2.meshMax, e2.drop, 0.03);
// 5. Current conservation: pads deliver all the current
const b3 = JSON.parse(JSON.stringify(base)); b3.ring.w = 5; b3.padsPerSide = 2; b3.hotspot = 3;
const r3 = E.solve(b3, 0.2);
check('sum of pad currents = load current', r3.padI.reduce((a, c) => a + c, 0), 0.2, 1e-6);
// 6. Rail drop formula against a discretised wire fed from both ends
(function () {
  const n = 2000, L = 150, rs = 0.125, w = 0.48, lam = 1e-7; // A/um
  const g = w / (rs * L / n);
  // nodes 1..n-1 free, 0 and n fixed; uniform current lam*L/n per interior node -> Thomas solve
  const N = n - 1, a = new Float64Array(N).fill(-g), bb = new Float64Array(N).fill(2 * g), c = new Float64Array(N).fill(-g), d = new Float64Array(N).fill(lam * L / n);
  for (let i = 1; i < N; i++) { const m = a[i] / bb[i - 1]; bb[i] -= m * c[i - 1]; d[i] -= m * d[i - 1]; }
  const x = new Float64Array(N); x[N - 1] = d[N - 1] / bb[N - 1];
  for (let i = N - 2; i >= 0; i--) x[i] = (d[i] - c[i] * x[i + 1]) / bb[i];
  const rd = E.railDrop(lam / (2 * 1), 1, L, { rs, w }); // J*2*rowH = lam
  check('rail I*R/8 vs discretised wire', rd.drop, Math.max(...x), 0.002);
})();
// 7. Power: alpha*C*V^2*f
const pw = E.power({ mode: 'estimate', cells: 500000, capFF: 10, alpha: 0.15, fMHz: 150, leakNA: 2, vdd: 1.8 });
check('dynamic power', pw.pDyn, 0.15 * 500000 * 10e-15 * 1.8 * 1.8 * 150e6, 1e-9);
console.log(fails ? fails + ' check(s) failed' : 'all checks passed');
process.exit(fails ? 1 : 0);
