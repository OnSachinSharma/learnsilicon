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
