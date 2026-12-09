/* LearnSilicon power grid planner: calculation engine.
 *
 * Models the VDD net of a standard-cell core: a mesh of vertical and horizontal power stripes,
 * a core ring, supply pads on the ring and the metal-1 follow-pin rails under the stripes.
 * The VSS net is taken as a mirror image, so its ground bounce equals the VDD drop.
 *
 * Units throughout: lengths in um, resistance in ohm, current in A, voltage in V,
 * sheet resistance in ohm/sq, EM limits in mA per um of drawn width.
 *
 * This file is the source of truth. assets/js/power-grid-planner.js embeds a copy of it
 * (see _tools/power-grid-planner/README.md); test.js checks it against closed-form results.
 */
(function (root) {
  'use strict';

  /* ---------- Step 1: power and current ---------- */
  // Dynamic (switching) power  P = alpha * C * V^2 * f, leakage P = I_leak * V.
  function power(p) {
    var out = { vdd: p.vdd };
    if (p.mode === 'estimate') {
      var C = p.cells * p.capFF * 1e-15;                 // total switchable capacitance, F
      out.pDyn = p.alpha * C * p.vdd * p.vdd * p.fMHz * 1e6;
      out.pLeak = p.cells * p.leakNA * 1e-9 * p.vdd;
      out.pTotal = out.pDyn + out.pLeak;
    } else {
      out.pTotal = p.pmW * 1e-3;
    }
    out.iAvg = out.pTotal / p.vdd;                       // average supply current, A
    out.iPeak = out.iAvg * (p.peakRatio || 1);
    return out;
  }

  /* ---------- Closed-form checks ---------- */
  // Drop at the middle of a wire fed from both ends that carries a uniformly distributed load:
  // total load current I, end-to-end resistance R  ->  dV = I * R / 8.
  function midDropBothEnds(I, R) { return I * R / 8; }

  // Centre value of the Poisson problem  d2V/dx2 + d2V/dy2 = J  on an A x B rectangle with V = 0
  // on the edges (ideal ring). Double Fourier sine series; for A = B = a it gives 0.0737 * J * a^2,
  // the result used by Shakeri and Meindl for a ring-fed square grid.
  function poissonCentre(A, B, terms) {
    terms = terms || 201;
    var s = 0, pi2 = Math.PI * Math.PI;
    for (var m = 1; m <= terms; m += 2) {
      for (var n = 1; n <= terms; n += 2) {
        var sign = (((m + n) / 2 - 1) % 2 === 0) ? 1 : -1;
        var k2 = (m * Math.PI / A) * (m * Math.PI / A) + (n * Math.PI / B) * (n * Math.PI / B);
        s += sign * 16 / (pi2 * m * n * k2);
      }
    }
    return s;  // multiply by J * Rs to get volts
  }

  // Hand estimate of the mesh drop with an ideal (zero-resistance) ring.
  // Stripes smeared into an anisotropic sheet: Rs_x = Rs_h * pitch_h / w_h, Rs_y = Rs_v * pitch_v / w_v.
  // Rescaling x by sqrt(Rs_x) and y by sqrt(Rs_y) turns it into the isotropic problem above.
  function meshEstimate(p, I) {
    var nv = stripeCount(p.W, p.v.pitch), nh = stripeCount(p.H, p.h.pitch);
    var rsx = p.h.rs * (p.H / nh) / p.h.w;
    var rsy = p.v.rs * (p.W / nv) / p.v.w;
    var J = I / (p.W * p.H);
    var A = p.W * Math.sqrt(rsx), B = p.H * Math.sqrt(rsy);
    return { rsx: rsx, rsy: rsy, drop: J * poissonCentre(A, B) };
  }

  // Follow-pin rail drop between two vertical stripes. In flipped rows each VDD rail feeds
  // half of the row above and half of the row below, so it serves one row height of cells
  // on each side: current per um of rail = J * 2 * rowH. Segment length = stripe spacing s.
  function railDrop(J, rowH, s, rail) {
    var lambda = J * 2 * rowH;                 // A per um of rail
    var R = rail.rs * s / rail.w;              // ohm, one segment
    return { drop: midDropBothEnds(lambda * s, R), iMax: lambda * s / 2, lambda: lambda };
  }

  function stripeCount(len, pitch) { return Math.max(1, Math.round(len / pitch)); }

  /* ---------- The mesh solver ---------- */
  function solve(p, I) {
    var W = p.W, H = p.H;
    var nv = stripeCount(W, p.v.pitch), nh = stripeCount(H, p.h.pitch);
    var sx = W / nv, sy = H / nh;
    var xs = [], ys = [], i, j;
    for (i = 0; i < nv; i++) xs.push((i + 0.5) * sx);
    for (j = 0; j < nh; j++) ys.push((j + 0.5) * sy);

    // Hotspot: a block covering 9% of the core, drawing k times the average density.
    var hs = p.hotspot || 1;
    var hx0 = 0.55 * W, hx1 = 0.85 * W, hy0 = 0.50 * H, hy1 = 0.80 * H;
    var weights = new Float64Array(nv * nh), wsum = 0;
    for (j = 0; j < nh; j++) for (i = 0; i < nv; i++) {
      var inHot = xs[i] >= hx0 && xs[i] <= hx1 && ys[j] >= hy0 && ys[j] <= hy1;
      var w = inHot ? hs : 1;
      weights[j * nv + i] = w; wsum += w;
    }

    // Ring nodes, by perimeter coordinate s running counter-clockwise from the bottom-left corner.
    var P = 2 * (W + H);
    var ringS = [0, W, W + H, 2 * W + H];
    for (i = 0; i < nv; i++) { ringS.push(xs[i]); ringS.push(W + H + (W - xs[i])); }
    for (j = 0; j < nh; j++) { ringS.push(W + ys[j]); ringS.push(2 * W + H + (H - ys[j])); }
    var pads = [], n = Math.max(1, p.padsPerSide | 0), side, k;
    var sideStart = [0, W, W + H, 2 * W + H], sideLen = [W, H, W, H];
    for (side = 0; side < 4; side++) for (k = 0; k < n; k++) {
      var sp = sideStart[side] + (k + 0.5) / n * sideLen[side];
      pads.push(sp); ringS.push(sp);
    }
    ringS.sort(function (a, b) { return a - b; });
    var uniq = [];
    for (k = 0; k < ringS.length; k++) if (!uniq.length || ringS[k] - uniq[uniq.length - 1] > 1e-6) uniq.push(ringS[k]);
    if (P - uniq[uniq.length - 1] < 1e-6) uniq.pop();
    var nInt = nv * nh, nRing = uniq.length, N = nInt + nRing;
    function ringIndex(s) {
      s = ((s % P) + P) % P;
      var lo = 0, hi = nRing - 1;
      while (lo < hi) { var mid = (lo + hi) >> 1; if (uniq[mid] < s - 1e-6) lo = mid + 1; else hi = mid; }
      if (Math.abs(uniq[lo] - s) > 1e-5 && Math.abs(uniq[lo] - s - P) > 1e-5) throw new Error('ring node missing');
      return nInt + lo;
    }
    function ringXY(s) {
      if (s <= W) return [s, 0];
      if (s <= W + H) return [W, s - W];
      if (s <= 2 * W + H) return [W - (s - W - H), H];
      return [0, H - (s - 2 * W - H)];
    }

    // Edges. type: 0 vertical stripe, 1 horizontal stripe, 2 ring (vertical side), 3 ring (horizontal side)
    var ea = [], eb = [], eg = [], et = [], el = [];
    function edge(a, b, len, rs, w, type) {
      if (len <= 1e-9) return;
      ea.push(a); eb.push(b); eg.push(w / (rs * len)); et.push(type); el.push(len);
    }
    for (i = 0; i < nv; i++) {
      edge(ringIndex(xs[i]), i, ys[0], p.v.rs, p.v.w, 0);
      for (j = 0; j < nh - 1; j++) edge(j * nv + i, (j + 1) * nv + i, sy, p.v.rs, p.v.w, 0);
      edge((nh - 1) * nv + i, ringIndex(W + H + (W - xs[i])), H - ys[nh - 1], p.v.rs, p.v.w, 0);
    }
    for (j = 0; j < nh; j++) {
      edge(ringIndex(2 * W + H + (H - ys[j])), j * nv, xs[0], p.h.rs, p.h.w, 1);
      for (i = 0; i < nv - 1; i++) edge(j * nv + i, j * nv + i + 1, sx, p.h.rs, p.h.w, 1);
      edge(j * nv + nv - 1, ringIndex(W + ys[j]), W - xs[nv - 1], p.h.rs, p.h.w, 1);
    }
    for (k = 0; k < nRing; k++) {
      var s0 = uniq[k], s1 = (k + 1 < nRing) ? uniq[k + 1] : P;
      var midS = (s0 + s1) / 2;
      var horiz = (midS < W) || (midS > W + H && midS < 2 * W + H);
      // Horizontal ring sides sit on the horizontal stripe layer, vertical sides on the vertical one.
      edge(nInt + k, nInt + ((k + 1) % nRing), s1 - s0, horiz ? p.h.rs : p.v.rs, p.ring.w, horiz ? 3 : 2);
    }

    var fixed = new Uint8Array(N);
    var padIdx = pads.map(ringIndex);
    padIdx.forEach(function (q) { fixed[q] = 1; });

    var b = new Float64Array(N);
    for (k = 0; k < nInt; k++) b[k] = I * weights[k] / wsum;

    // Conjugate gradient with a Jacobi preconditioner on the free nodes. Unknown = IR drop below VDD.
    var E = ea.length, diag = new Float64Array(N);
    for (k = 0; k < E; k++) { diag[ea[k]] += eg[k]; diag[eb[k]] += eg[k]; }
    function matvec(x, y) {
      y.fill(0);
      for (var e = 0; e < E; e++) {
        var a = ea[e], c = eb[e], g = eg[e];
        var xa = fixed[a] ? 0 : x[a], xc = fixed[c] ? 0 : x[c];
        if (!fixed[a]) y[a] += g * (xa - xc);
        if (!fixed[c]) y[c] += g * (xc - xa);
      }
    }
    var x = new Float64Array(N), r = new Float64Array(N), z = new Float64Array(N), d = new Float64Array(N), q2 = new Float64Array(N);
    for (k = 0; k < N; k++) { r[k] = fixed[k] ? 0 : b[k]; z[k] = fixed[k] ? 0 : r[k] / diag[k]; d[k] = z[k]; }
    var rz = 0, bn = 0;
    for (k = 0; k < N; k++) { rz += r[k] * z[k]; bn += r[k] * r[k]; }
    bn = Math.sqrt(bn) || 1;
    var it, maxIt = 20000;
    for (it = 0; it < maxIt; it++) {
      matvec(d, q2);
      var dq = 0; for (k = 0; k < N; k++) dq += d[k] * q2[k];
      if (dq <= 0) break;
      var alpha = rz / dq, rn = 0;
      for (k = 0; k < N; k++) { x[k] += alpha * d[k]; r[k] -= alpha * q2[k]; rn += r[k] * r[k]; }
      if (Math.sqrt(rn) < 1e-11 * bn) break;
      var rz2 = 0;
      for (k = 0; k < N; k++) { z[k] = fixed[k] ? 0 : r[k] / diag[k]; rz2 += r[k] * z[k]; }
      var beta = rz2 / rz; rz = rz2;
      for (k = 0; k < N; k++) d[k] = z[k] + beta * d[k];
    }

    // Edge currents and EM use.
    var cur = new Float64Array(E), use = new Float64Array(E);
    var em = [p.v.em, p.h.em, p.v.em, p.h.em], wd = [p.v.w, p.h.w, p.ring.w, p.ring.w];
    var worstEM = [{ i: 0, u: 0 }, { i: 0, u: 0 }, { i: 0, u: 0 }, { i: 0, u: 0 }];
    for (k = 0; k < E; k++) {
      cur[k] = Math.abs(eg[k] * (x[ea[k]] - x[eb[k]]));
      var lim = em[et[k]] * wd[et[k]] * 1e-3;     // A
      use[k] = cur[k] / lim;
      if (use[k] > worstEM[et[k]].u) worstEM[et[k]] = { i: cur[k], u: use[k], lim: lim, e: k };
    }
    for (k = 0; k < 4; k++) if (worstEM[k].lim === undefined) worstEM[k].lim = em[k] * wd[k] * 1e-3;
    var padI = padIdx.map(function (q) {
      var s = 0;
      for (var e = 0; e < E; e++) { if (ea[e] === q) s += eg[e] * (x[eb[e]]); else if (eb[e] === q) s += eg[e] * (x[ea[e]]); }
      return s;
    });

    // Rails and the worst total drop.
    var tile = sx * sy, worst = { v: -1 };
    var rails = new Float64Array(nInt);
    var railWorst = { drop: 0, iMax: 0 };
    for (k = 0; k < nInt; k++) {
      var rd = railDrop(b[k] / tile, p.rowH, sx, p.rail);
      rails[k] = rd.drop;
      if (rd.drop > railWorst.drop) railWorst = rd;
      if (x[k] + rd.drop > worst.v) worst = { v: x[k] + rd.drop, mesh: x[k], rail: rd.drop, i: k % nv, j: Math.floor(k / nv) };
    }
    var meshMax = 0, ringMax = 0;
    for (k = 0; k < nInt; k++) meshMax = Math.max(meshMax, x[k]);
    for (k = nInt; k < N; k++) ringMax = Math.max(ringMax, x[k]);
    railWorst.lim = p.rail.em * p.rail.w * 1e-3;
    railWorst.u = railWorst.iMax / railWorst.lim;

    return {
      nv: nv, nh: nh, sx: sx, sy: sy, xs: xs, ys: ys, N: N, iterations: it,
      drop: x, rails: rails, ringS: uniq, ringIndex: ringIndex, ringXY: ringXY, nInt: nInt,
      pads: pads, padIdx: padIdx, padI: padI,
      edges: { a: ea, b: eb, g: eg, type: et, len: el, cur: cur, use: use },
      worst: worst, meshMax: meshMax, ringMax: ringMax, railWorst: railWorst, worstEM: worstEM,
      hot: hs > 1 ? [hx0, hy0, hx1, hy1] : null
    };
  }

  // Fraction of a layer's routing area taken by the VDD + VSS stripes.
  function layerUse(w, pitch) { return 2 * w / pitch; }

  /* ---------- A starting point: size the grid for the budget ---------- */
  // Not how a commercial tool does it; a transparent hand method a student can follow.
  //  1. rails get a quarter of the per-net budget; that, and rail EM, cap the vertical stripe pitch
  //     (the student's own pitch is kept if it is already tighter); horizontal stripes use the same pitch;
  //  2. stripe widths grow (keeping Rs/w equal on both layers) until mesh + ring + rails fit the budget;
  //     if even 20%-of-pitch stripes cannot do it, the ring is widened and the search repeats;
  //  3. the ring and the stripes are widened, if needed, to pass EM with a 20% margin.
  function suggest(p, I, budgetPerNet) {
    var q = JSON.parse(JSON.stringify(p));
    var J = I / (p.W * p.H) * Math.max(1, p.hotspot || 1);
    var lambda = J * 2 * p.rowH;
    var sIR = Math.sqrt(8 * 0.25 * budgetPerNet * p.rail.w / (lambda * p.rail.rs));
    var sEM = 2 * p.rail.em * 1e-3 * p.rail.w / lambda / 1.2;
    var pitch = Math.floor(Math.min(sIR, sEM, p.v.pitch, p.h.pitch, Math.min(p.W, p.H) / 2));
    pitch = Math.max(pitch, 5);
    q.v.pitch = pitch; q.h.pitch = pitch;
    var ratio = p.v.rs / p.h.rs;   // w_v = ratio * w_h keeps both directions equally strong
    var minH = Math.max(p.h.minW || 0.1, (p.v.minW || 0.1) / ratio);
    var maxH = Math.min(0.2 * pitch, 0.2 * pitch / ratio);
    q.ring.w = Math.max(q.ring.w, 1);
    function run(wh) { q.h.w = wh; q.v.w = wh * ratio; return solve(q, I); }
    var res, capped = false;
    for (var round = 0; round < 12; round++) {
      capped = false;
      var lo = minH, hi = maxH;
      res = run(lo);
      if (res.worst.v > budgetPerNet) {
        res = run(hi);
        if (res.worst.v > budgetPerNet) {
          capped = true;
          if (round < 11) { q.ring.w = Math.ceil(q.ring.w * 1.6); continue; }
        } else {
          for (var t = 0; t < 24; t++) { var mid = (lo + hi) / 2; if (run(mid).worst.v <= budgetPerNet) hi = mid; else lo = mid; }
          res = run(hi);
        }
      }
      var ringNeed = Math.max(res.worstEM[2].i / (p.v.em * 1e-3), res.worstEM[3].i / (p.h.em * 1e-3)) * 1.2;
      if (ringNeed <= q.ring.w * 1.001) break;
      q.ring.w = Math.ceil(ringNeed);
    }
    var needV = res.worstEM[0].i * 1.2 / (p.v.em * 1e-3), needH = res.worstEM[1].i * 1.2 / (p.h.em * 1e-3);
    q.v.w = Math.ceil(Math.max(q.v.w, needV) * 10) / 10;
    q.h.w = Math.ceil(Math.max(q.h.w, needH) * 10) / 10;
    return { p: q, capped: capped, railPitchIR: sIR, railPitchEM: sEM };
  }

  var api = { power: power, solve: solve, meshEstimate: meshEstimate, poissonCentre: poissonCentre,
              railDrop: railDrop, midDropBothEnds: midDropBothEnds, layerUse: layerUse, suggest: suggest,
              stripeCount: stripeCount };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.PGEngine = api;
})(this);
/* LearnSilicon power grid planner: page UI. Needs engine.js loaded first (window.PGEngine). */
(function () {
  'use strict';
  var E = window.PGEngine;
  var root = document.getElementById('pg-planner');
  if (!root || !E) return;

  // SKY130 routing layers, values from the sky130_fd_sc_hd technology LEF (nominal):
  // RESISTANCE RPERSQ, DCCURRENTDENSITY AVERAGE (Iavg_max at Tj = 90 C), minimum WIDTH.
  var LAYERS = {
    met1: { rs: 0.125, em: 2.8, minW: 0.14 },
    met2: { rs: 0.125, em: 2.8, minW: 0.14 },
    met3: { rs: 0.047, em: 6.8, minW: 0.30 },
    met4: { rs: 0.047, em: 6.8, minW: 0.30 },
    met5: { rs: 0.0285, em: 10.17, minW: 1.60 }
  };

  var DEFAULTS = {
    mode: 'estimate', cells: 500000, capFF: 10, alpha: 0.15, fMHz: 150, leakNA: 2, pmW: 366, vdd: 1.8, peakRatio: 2,
    W: 2000, H: 2000, rowH: 2.72, hotspot: 1,
    railLayer: 'met1', railW: 0.48, railRs: 0.125, railEm: 2.8,
    vLayer: 'met4', vRs: 0.047, vEm: 6.8, vW: 1.6, vPitch: 150,
    hLayer: 'met5', hRs: 0.0285, hEm: 10.17, hW: 1.6, hPitch: 150,
    ringW: 5, pads: 2, irPct: 5
  };
  var SCENARIOS = {
    base: {},
    hotspot: { hotspot: 3 },
    pads: { pads: 1 },
    sensor: { cells: 60000, capFF: 6, alpha: 0.1, fMHz: 32, leakNA: 1, W: 700, H: 700, vPitch: 100, hPitch: 100, ringW: 3, pads: 1 }
  };

  var $ = function (id) { return root.querySelector('#pg-' + id); };
  var fields = Object.keys(DEFAULTS);

  function set(vals) {
    fields.forEach(function (k) {
      var el = $(k); if (!el) return;
      if (k === 'mode') root.querySelectorAll('input[name=pg-mode]').forEach(function (r) { r.checked = r.value === vals.mode; });
      else el.value = vals[k];
    });
    syncMode();
  }
  function read() {
    var v = {};
    fields.forEach(function (k) {
      if (k === 'mode') { var c = root.querySelector('input[name=pg-mode]:checked'); v.mode = c ? c.value : 'estimate'; return; }
      var el = $(k); if (!el) return;
      v[k] = (el.tagName === 'SELECT' && isNaN(parseFloat(el.value))) ? el.value : parseFloat(el.value);
    });
    return v;
  }
  function syncMode() {
    var est = root.querySelector('input[name=pg-mode]:checked').value === 'estimate';
    root.querySelector('.pg-est').hidden = !est;
    root.querySelector('.pg-direct').hidden = est;
  }

  // Layer pickers fill sheet resistance and EM limit; typing your own value switches to "custom".
  ['rail', 'v', 'h'].forEach(function (pre) {
    $(pre + 'Layer').addEventListener('change', function () {
      var L = LAYERS[this.value]; if (!L) return;
      $(pre + 'Rs').value = L.rs; $(pre + 'Em').value = L.em;
    });
    [pre + 'Rs', pre + 'Em'].forEach(function (id) {
      $(id).addEventListener('input', function () { $(pre + 'Layer').value = 'custom'; });
    });
  });

  function params(v) {
    var minW = function (sel) { return LAYERS[sel] ? LAYERS[sel].minW : 0.1; };
    return {
      W: v.W, H: v.H, rowH: v.rowH, hotspot: v.hotspot, padsPerSide: Math.round(v.pads),
      rail: { rs: v.railRs, w: v.railW, em: v.railEm },
      v: { rs: v.vRs, w: v.vW, pitch: v.vPitch, em: v.vEm, minW: minW(v.vLayer) },
      h: { rs: v.hRs, w: v.hW, pitch: v.hPitch, em: v.hEm, minW: minW(v.hLayer) },
      ring: { w: v.ringW }
    };
  }

  function validate(v) {
    var bad = fields.filter(function (k) { return k !== 'mode' && k.indexOf('Layer') < 0 && !(v[k] > 0) && !(k === 'leakNA' && v[k] === 0); });
    if (bad.length) return 'Every value must be a positive number. Check: ' + bad.join(', ') + '.';
    var nv = E.stripeCount(v.W, v.vPitch), nh = E.stripeCount(v.H, v.hPitch);
    if (nv * nh > 90000) return 'That pitch gives ' + nv + ' x ' + nh + ' stripe crossings, more than this page will solve. Use a pitch of at least ' + Math.ceil(Math.max(v.W, v.H) / 300) + ' um.';
    if (v.vW >= v.vPitch / 2 || v.hW >= v.hPitch / 2) return 'A VDD stripe and its VSS partner must fit inside one pitch: keep each width under half the pitch.';
    return null;
  }

  /* ---------- formatting ---------- */
  function mV(x) { return x * 1e3 < 10 ? (x * 1e3).toFixed(2) : (x * 1e3).toFixed(1); }
  function mA(x) { x *= 1e3; return x < 1 ? x.toFixed(3) : x < 100 ? x.toFixed(2) : x.toFixed(0); }
  function num(x, d) { return Number(x).toLocaleString('en-IN', { maximumFractionDigits: d === undefined ? 2 : d }); }
  function pct(x) { return (x * 100).toFixed(x < 0.01 ? 2 : x < 0.1 ? 1 : 0) + '%'; }
  // u = used / allowed. Over 1 fails; 0.9 to 1 passes but is flagged as tight.
  function badge(u) {
    if (u > 1) return '<span class="pg-st is-bad">✕ Fail</span>';
    if (u > 0.9) return '<span class="pg-st is-warn">! Pass, tight</span>';
    return '<span class="pg-st is-ok">✓ Pass</span>';
  }

  var last = null;
  function run() {
    var v = read(), err = validate(v);
    var out = root.querySelector('.pg-results');
    if (err) { out.innerHTML = '<p class="pg-err">' + err + '</p>'; last = null; draw(); return; }
    var pw = E.power({ mode: v.mode, cells: v.cells, capFF: v.capFF, alpha: v.alpha, fMHz: v.fMHz, leakNA: v.leakNA, pmW: v.pmW, vdd: v.vdd, peakRatio: v.peakRatio });
    var p = params(v);
    var r = E.solve(p, pw.iAvg);
    var est = E.meshEstimate(p, pw.iAvg);
    var budget = v.irPct / 100 * v.vdd / 2;
    last = { v: v, p: p, pw: pw, r: r, est: est, budget: budget };
    report(last);
    draw();
  }

  function report(s) {
    var v = s.v, r = s.r, pw = s.pw, w = r.worst, budget = s.budget;
    var both = 2 * w.v;
    var em = [
      ['Vertical stripes (' + layerName(v.vLayer) + ')', r.worstEM[0]],
      ['Horizontal stripes (' + layerName(v.hLayer) + ')', r.worstEM[1]],
      ['Ring, left and right sides', r.worstEM[2]],
      ['Ring, top and bottom sides', r.worstEM[3]],
      ['Follow-pin rails (' + layerName(v.railLayer) + ')', r.railWorst]
    ];
    var emMax = Math.max.apply(null, em.map(function (e) { return e[1].u; }));
    var useV = E.layerUse(v.vW, r.sx), useH = E.layerUse(v.hW, r.sy);
    var padMax = Math.max.apply(null, r.padI);
    var h = '';
    h += '<div class="pg-tiles">';
    h += tile('Worst IR drop, VDD net', mV(w.v) + ' mV', pct(w.v / v.vdd) + ' of VDD · budget ' + mV(budget) + ' mV', w.v / budget);
    h += tile('VDD drop + VSS bounce', mV(both) + ' mV', pct(both / v.vdd) + ' of VDD · target ' + v.irPct + '%', w.v / budget);
    h += tile('Power stripes', r.nv + ' × ' + r.nh, 'vertical × horizontal VDD stripes, each with a VSS partner', null);
    h += tile('Worst EM use', pct(emMax), 'of the DC current limit, worst segment', emMax);
    h += '</div>';

    h += '<h3>Where the drop comes from</h3><table class="pg-tab"><tbody>';
    h += row('Total current, I = P / VDD', mA(pw.iAvg) + ' mA', 'from ' + num(pw.pTotal * 1e3, 1) + ' mW' + (pw.pDyn !== undefined ? ' (' + num(pw.pDyn * 1e3, 1) + ' mW switching + ' + num(pw.pLeak * 1e3, 2) + ' mW leakage)' : ''));
    h += row('Ring, worst point', mV(r.ringMax) + ' mV', 'drop along the ring between pads');
    h += row('Mesh, at the worst point', mV(w.mesh) + ' mV', 'ring + stripes, solved on the full ' + r.nv + ' × ' + r.nh + ' mesh');
    h += row('Rails, at the worst point', mV(w.rail) + ' mV', 'metal-1 rail between two vertical stripes ' + num(r.sx, 1) + ' µm apart');
    h += row('Hand estimate, mesh only', mV(s.est.drop) + ' mV', 'Poisson formula with an ideal ring; R<sub>s,x</sub> = ' + num(s.est.rsx, 2) + ' Ω/□, R<sub>s,y</sub> = ' + num(s.est.rsy, 2) + ' Ω/□');
    h += row('Drop at peak current, no decap', mV(w.v * v.peakRatio) + ' mV', pct(w.v * v.peakRatio / v.vdd) + ' of VDD. An upper bound for a short burst; decap and package inductance decide the real dynamic drop.');
    h += '</tbody></table>';

    h += '<h3>Electromigration check</h3><table class="pg-tab"><thead><tr><th>Element</th><th>Worst current</th><th>Limit</th><th>Use</th><th></th></tr></thead><tbody>';
    em.forEach(function (e) {
      h += '<tr><td>' + e[0] + '</td><td>' + mA(e[1].i || e[1].iMax || 0) + ' mA</td><td>' + mA(e[1].lim) + ' mA</td><td>' + pct(e[1].u) + '</td><td>' + badge(e[1].u) + '</td></tr>';
    });
    h += '<tr><td>Each supply pad</td><td>' + mA(padMax) + ' mA</td><td colspan="3">Check against the pad cell\'s rated current in the I/O library.</td></tr>';
    h += '</tbody></table>';

    h += '<h3>What it costs in routing</h3><table class="pg-tab"><tbody>';
    h += row(layerName(v.vLayer) + ' used by VDD + VSS', pct(useV), num(v.vW, 2) + ' µm stripes every ' + num(r.sx, 1) + ' µm, twice (one VDD, one VSS)');
    h += row(layerName(v.hLayer) + ' used by VDD + VSS', pct(useH), num(v.hW, 2) + ' µm stripes every ' + num(r.sy, 1) + ' µm, twice');
    h += '</tbody></table>';
    if (useV > 0.3 || useH > 0.3) h += '<p class="pg-warn">Over 30% of a layer goes to power. Signal routing on that layer will suffer; try a thicker layer or a wider ring and more pads before you widen the stripes further.</p>';
    if (r.nv > 0 && r.sx < 4 * v.vW) h += '<p class="pg-warn">The stripes are almost touching. Real grids leave room for signal tracks between them.</p>';

    h += '<details class="pg-tcl"><summary>The same grid as OpenROAD pdngen commands</summary><pre><code>' + tcl(v, r) + '</code></pre><p>Illustrative only: offsets, spacings and via rules come from your PDK and floorplan.</p></details>';
    root.querySelector('.pg-results').innerHTML = h;
  }
  function tile(label, val, sub, u) {
    var st = u === null ? '' : badge(u);
    return '<div class="pg-tile"><p class="pg-tl">' + label + '</p><p class="pg-tv">' + val + '</p><p class="pg-ts">' + sub + '</p>' + st + '</div>';
  }
  function row(a, b, c) { return '<tr><td>' + a + '</td><td class="pg-num">' + b + '</td><td>' + c + '</td></tr>'; }
  function layerName(x) { return x === 'custom' ? 'custom layer' : x; }
  function tcl(v, r) {
    var L = function (x, d) { return x === 'custom' ? d : x; };
    var vl = L(v.vLayer, 'met4'), hl = L(v.hLayer, 'met5'), rl = L(v.railLayer, 'met1');
    return [
      'set_voltage_domain -power VDD -ground VSS',
      'define_pdn_grid -name core',
      'add_pdn_ring   -grid core -layers {' + vl + ' ' + hl + '} -widths ' + v.ringW + ' -spacings 2 -core_offsets 4',
      'add_pdn_stripe -grid core -layer ' + rl + ' -followpins',
      'add_pdn_stripe -grid core -layer ' + vl + ' -width ' + v.vW + ' -pitch ' + num(r.sx, 2).replace(/,/g, '') + ' -offset ' + num(r.sx / 2, 2).replace(/,/g, '') + ' -extend_to_core_ring',
      'add_pdn_stripe -grid core -layer ' + hl + ' -width ' + v.hW + ' -pitch ' + num(r.sy, 2).replace(/,/g, '') + ' -offset ' + num(r.sy / 2, 2).replace(/,/g, '') + ' -extend_to_core_ring',
      'add_pdn_connect -grid core -layers {' + rl + ' ' + vl + '}',
      'add_pdn_connect -grid core -layers {' + vl + ' ' + hl + '}',
      'pdngen'
    ].join('\n');
  }

  /* ---------- the map ---------- */
  var canvas = root.querySelector('.pg-map canvas'), tip = root.querySelector('.pg-tip');
  var ctx = canvas.getContext('2d');
  var layerToggle = { heat: true, grid: true };
  var geom = null;
  var dark = window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)');
  // One-hue sequential ramp (orange), light to dark in light mode and the reverse in dark mode.
  var RAMP_L = [[253, 242, 232], [250, 205, 165], [240, 150, 90], [205, 95, 40], [140, 45, 10]];
  var RAMP_D = [[43, 30, 22], [105, 50, 22], [175, 80, 30], [235, 130, 70], [255, 196, 150]];
  function ramp(t) {
    var R = dark && dark.matches ? RAMP_D : RAMP_L;
    t = Math.max(0, Math.min(1, t)) * (R.length - 1);
    var i = Math.min(R.length - 2, Math.floor(t)), f = t - i, a = R[i], b = R[i + 1];
    return [a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, a[2] + (b[2] - a[2]) * f];
  }
  function css(name) { return getComputedStyle(root).getPropertyValue(name).trim() || '#888'; }

  // Rectilinear field: interior nodes plus ring nodes at the stripe ends and corners.
  function field(s) {
    var r = s.r, W = s.p.W, H = s.p.H;
    var gx = [0].concat(r.xs, [W]), gy = [0].concat(r.ys, [H]);
    var F = [];
    for (var j = 0; j < gy.length; j++) {
      var rowv = [];
      for (var i = 0; i < gx.length; i++) {
        var val;
        var bi = i === 0 || i === gx.length - 1, bj = j === 0 || j === gy.length - 1;
        if (!bi && !bj) { var k = (j - 1) * r.nv + (i - 1); val = r.drop[k] + r.rails[k]; }
        else {
          var x = gx[i], y = gy[j], sp;
          if (j === 0) sp = x; else if (i === gx.length - 1) sp = W + y; else if (j === gy.length - 1) sp = W + H + (W - x); else sp = 2 * W + H + (H - y);
          if (i === 0 && j === 0) sp = 0;
          val = r.drop[r.ringIndex(sp)];
        }
        rowv.push(val);
      }
      F.push(rowv);
    }
    return { gx: gx, gy: gy, F: F };
  }
  function seg(arr, x) { var lo = 0, hi = arr.length - 2; while (lo < hi) { var m = (lo + hi + 1) >> 1; if (arr[m] <= x) lo = m; else hi = m - 1; } return lo; }
  function sample(fd, x, y) {
    var i = seg(fd.gx, x), j = seg(fd.gy, y);
    var tx = (x - fd.gx[i]) / (fd.gx[i + 1] - fd.gx[i]), ty = (y - fd.gy[j]) / (fd.gy[j + 1] - fd.gy[j]);
    var F = fd.F;
    return (F[j][i] * (1 - tx) + F[j][i + 1] * tx) * (1 - ty) + (F[j + 1][i] * (1 - tx) + F[j + 1][i + 1] * tx) * ty;
  }

  function draw() {
    var box = canvas.parentNode.getBoundingClientRect();
    var dpr = window.devicePixelRatio || 1;
    var Wc = Math.max(280, box.width), s = last;
    var aspect = s ? s.p.H / s.p.W : 1;
    var pad = 30, coreW = Wc - 2 * pad, coreH = Math.min(coreW * aspect, 560), cw = coreH / aspect;
    if (cw < coreW) coreW = cw;
    var Hc = coreH + 2 * pad;
    canvas.style.height = Hc + 'px';
    canvas.width = Math.round(Wc * dpr); canvas.height = Math.round(Hc * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, Wc, Hc);
    var ox = (Wc - coreW) / 2, oy = pad;
    if (!s) { geom = null; legend(null); return; }
    var sc = coreW / s.p.W;
    // screen y grows downward; chip y grows upward
    var X = function (x) { return ox + x * sc; }, Y = function (y) { return oy + coreH - y * sc; };
    var fd = field(s), scaleMax = Math.max(s.budget, s.r.worst.v);
    geom = { X: X, Y: Y, sc: sc, ox: ox, oy: oy, coreW: coreW, coreH: coreH, fd: fd, s: s };

    if (layerToggle.heat) {
      var res = 2, iw = Math.ceil(coreW / res), ih = Math.ceil(coreH / res);
      var img = ctx.createImageData(iw, ih);
      for (var py = 0; py < ih; py++) for (var px = 0; px < iw; px++) {
        var cx = (px + 0.5) * res / sc, cy = s.p.H - (py + 0.5) * res / sc;
        var c = ramp(sample(fd, cx, cy) / scaleMax), o = (py * iw + px) * 4;
        img.data[o] = c[0]; img.data[o + 1] = c[1]; img.data[o + 2] = c[2]; img.data[o + 3] = 255;
      }
      var off = document.createElement('canvas'); off.width = iw; off.height = ih;
      off.getContext('2d').putImageData(img, 0, 0);
      ctx.imageSmoothingEnabled = true;
      ctx.drawImage(off, ox, oy, coreW, coreH);
    } else {
      ctx.fillStyle = css('--surface'); ctx.fillRect(ox, oy, coreW, coreH);
    }
    if (s.r.hot) {
      ctx.setLineDash([4, 4]); ctx.strokeStyle = css('--muted'); ctx.lineWidth = 1;
      ctx.strokeRect(X(s.r.hot[0]), Y(s.r.hot[3]), (s.r.hot[2] - s.r.hot[0]) * sc, (s.r.hot[3] - s.r.hot[1]) * sc);
      ctx.setLineDash([]); ctx.fillStyle = css('--muted'); ctx.font = '11px Inter, sans-serif';
      ctx.fillText('hotspot ×' + s.v.hotspot, X(s.r.hot[0]) + 4, Y(s.r.hot[3]) + 13);
    }
    var ink = dark && dark.matches ? 'rgba(230,232,234,0.75)' : 'rgba(28,31,35,0.7)';
    if (layerToggle.grid) {
      var E2 = s.r.edges, k;
      for (k = 0; k < E2.a.length; k++) {
        var t = E2.type[k]; if (t > 1) continue;
        var w = t === 0 ? s.v.vW : s.v.hW;
        line(k, Math.max(1, Math.min(6, w * sc)), ink);
      }
      ctx.lineWidth = Math.max(3, Math.min(14, s.v.ringW * sc));
      ctx.strokeStyle = ink;
      ctx.strokeRect(ox, oy, coreW, coreH);
      // EM violations: dashed red over a white casing
      for (k = 0; k < E2.a.length; k++) if (E2.use[k] > 1) {
        line(k, 5, '#ffffff'); ctx.setLineDash([6, 4]); line(k, 3, '#dc3c3d'); ctx.setLineDash([]);
      }
    }
    // pads
    ctx.fillStyle = css('--accent');
    s.r.pads.forEach(function (sp) {
      var p = s.r.ringXY(sp), x = X(p[0]), y = Y(p[1]), d = 9;
      var dx = p[0] <= 1e-6 ? -1 : p[0] >= s.p.W - 1e-6 ? 1 : 0, dy = p[1] <= 1e-6 ? 1 : p[1] >= s.p.H - 1e-6 ? -1 : 0;
      ctx.fillRect(x + dx * 16 - d / 2, y + dy * 16 - d / 2, d, d);
      ctx.fillRect(x + dx * 8 - 1, y + dy * 8 - 1, dx ? 16 * Math.abs(dx) - 8 : 2, dy ? 16 * Math.abs(dy) - 8 : 2);
    });
    // worst point
    var wx = X(s.r.xs[s.r.worst.i]), wy = Y(s.r.ys[s.r.worst.j]);
    ctx.lineWidth = 2; ctx.strokeStyle = '#ffffff'; ctx.beginPath(); ctx.arc(wx, wy, 8, 0, 7); ctx.stroke();
    ctx.strokeStyle = css('--text'); ctx.lineWidth = 1.5; ctx.beginPath(); ctx.arc(wx, wy, 8, 0, 7); ctx.stroke();
    legend(scaleMax);
    function line(k, lw, col) {
      var a = nodeXY(E2.a[k]), b = nodeXY(E2.b[k]);
      ctx.strokeStyle = col; ctx.lineWidth = lw; ctx.beginPath(); ctx.moveTo(X(a[0]), Y(a[1])); ctx.lineTo(X(b[0]), Y(b[1])); ctx.stroke();
    }
    function nodeXY(n) {
      if (n < s.r.nInt) return [s.r.xs[n % s.r.nv], s.r.ys[Math.floor(n / s.r.nv)]];
      return s.r.ringXY(s.r.ringS[n - s.r.nInt]);
    }
  }
  function legend(max) {
    var el = root.querySelector('.pg-legend');
    if (!max) { el.innerHTML = ''; return; }
    var stops = [0, 0.25, 0.5, 0.75, 1].map(function (t) { var c = ramp(t); return 'rgb(' + c.map(Math.round).join(',') + ') ' + (t * 100) + '%'; }).join(',');
    var b = last.budget / max * 100;
    el.innerHTML = '<span>0 mV</span><span class="pg-scale" style="background:linear-gradient(90deg,' + stops + ')"><i style="left:' + b + '%" title="budget"></i></span><span>' + mV(max) + ' mV</span>' +
      '<span class="pg-key">▏ budget ' + mV(last.budget) + ' mV · ○ worst point · <b class="pg-k-em">- -</b> over EM limit · <b class="pg-k-pad">■</b> VDD pad</span>';
  }

  canvas.addEventListener('mousemove', function (e) {
    if (!geom) return;
    var b = canvas.getBoundingClientRect(), mx = e.clientX - b.left, my = e.clientY - b.top;
    var x = (mx - geom.ox) / geom.sc, y = (geom.oy + geom.coreH - my) / geom.sc, s = geom.s;
    if (x < 0 || y < 0 || x > s.p.W || y > s.p.H) { tip.hidden = true; return; }
    var d = sample(geom.fd, x, y);
    tip.innerHTML = '<b>' + mV(d) + ' mV</b> (' + pct(d / s.v.vdd) + ' of VDD)<br>x ' + num(x, 0) + ' µm, y ' + num(y, 0) + ' µm';
    tip.hidden = false;
    tip.style.left = Math.min(mx + 14, b.width - 170) + 'px'; tip.style.top = (my + 14) + 'px';
  });
  canvas.addEventListener('mouseleave', function () { tip.hidden = true; });

  root.querySelectorAll('[data-layer]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var k = this.getAttribute('data-layer');
      layerToggle[k] = !layerToggle[k];
      this.setAttribute('aria-pressed', layerToggle[k]);
      draw();
    });
  });
  root.querySelectorAll('[data-scenario]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var sc = SCENARIOS[this.getAttribute('data-scenario')], v = {};
      Object.keys(DEFAULTS).forEach(function (k) { v[k] = DEFAULTS[k]; });
      Object.keys(sc).forEach(function (k) { v[k] = sc[k]; });
      set(v); run();
      root.querySelector('.pg-note').textContent = this.getAttribute('data-note') || '';
    });
  });
  root.querySelector('[data-act=suggest]').addEventListener('click', function () {
    var v = read(); if (validate(v)) { run(); return; }
    var pw = E.power({ mode: v.mode, cells: v.cells, capFF: v.capFF, alpha: v.alpha, fMHz: v.fMHz, leakNA: v.leakNA, pmW: v.pmW, vdd: v.vdd, peakRatio: v.peakRatio });
    var budget = v.irPct / 100 * v.vdd / 2;
    var g = E.suggest(params(v), pw.iAvg, budget);
    $('vPitch').value = g.p.v.pitch; $('hPitch').value = g.p.h.pitch;
    $('vW').value = g.p.v.w; $('hW').value = g.p.h.w; $('ringW').value = g.p.ring.w;
    var why = g.p.v.pitch < v.vPitch ? ' The pitch came down to ' + g.p.v.pitch + ' µm so the metal-1 rails between stripes stay within a quarter of the budget.' : ' Your pitch was kept; the rails were already fine at that spacing.';
    root.querySelector('.pg-note').textContent = (g.capped ? 'Even stripes 20% of the pitch wide could not meet the budget with this many pads: add pads, use thicker metal or relax the target. ' : 'Stripe widths and ring width were sized to meet the budget and pass EM with a 20% margin.') + why;
    run();
  });
  root.querySelector('[data-act=reset]').addEventListener('click', function () { set(DEFAULTS); root.querySelector('.pg-note').textContent = ''; run(); });
  root.querySelectorAll('input[name=pg-mode]').forEach(function (r) { r.addEventListener('change', function () { syncMode(); run(); }); });

  var timer;
  root.querySelector('.pg-form').addEventListener('input', function () { clearTimeout(timer); timer = setTimeout(run, 120); });
  root.querySelector('.pg-form').addEventListener('change', function () { clearTimeout(timer); timer = setTimeout(run, 50); });
  root.querySelector('.pg-form').addEventListener('submit', function (e) { e.preventDefault(); });
  window.addEventListener('resize', function () { clearTimeout(timer); timer = setTimeout(draw, 100); });
  if (dark && dark.addEventListener) dark.addEventListener('change', draw);
  root.classList.add('is-live');
  set(DEFAULTS); run();
})();
