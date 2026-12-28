/* Power calculator engine. Same equations as the LearnSilicon Low-Power Design guide.
   Units in: fF, pA, V, MHz, fJ, nJ, µW. Units out: watts and seconds unless named otherwise. */
(function (root) {
  // SKY130 ring oscillator, ngspice 42, TT 27 °C: [supply V, energy per output switch fJ, gate delay ps]
  var SKY130 = [[0.3, 0.2996, 6286121.2], [0.35, 0.3401, 2195822.26], [0.4, 0.4139, 763942.02], [0.45, 0.5156, 265895.52],
    [0.5, 0.6377, 94698.19], [0.55, 0.779, 35791.99], [0.6, 0.9373, 14592.08], [0.7, 1.3236, 2903.79], [0.8, 1.793, 746.91],
    [0.9, 2.3428, 277.01], [1.0, 2.9661, 141.56], [1.2, 4.4283, 63.22], [1.4, 6.1576, 39.64], [1.6, 8.1377, 29.19], [1.8, 10.3779, 23.58]];

  // switching power of N nodes: alpha * C * V^2 * f
  function switching(N, Cff, alphaPct, V, fMHz) {
    return N * (alphaPct / 100) * Cff * 1e-15 * V * V * fMHz * 1e6;
  }
  function leakage(N, IpA, V) { return N * IpA * 1e-12 * V; }

  // clock power of flops, with and without clock gating. Energies are given at 1.8 V and scale with V^2.
  function clock(p) {
    var s = (p.V / 1.8) * (p.V / 1.8), f = p.fMHz * 1e6;
    var ungated = p.flops * p.EflopfJ * 1e-15 * s * f;
    var icgs = p.perIcg > 0 ? Math.ceil(p.flops / p.perIcg) : 0;
    var gatedFlops = p.flops * p.EflopfJ * 1e-15 * s * f * (p.loadPct / 100);
    var icgPower = icgs * p.EicgfJ * 1e-15 * s * f;
    var gated = gatedFlops + icgPower;
    return { ungated: ungated, gated: gated, icgs: icgs, gatedFlops: gatedFlops, icgPower: icgPower,
             saving: ungated > 0 ? 1 - gated / ungated : 0 };
  }

  // shortest sleep for which power gating saves energy
  function breakEven(EwakenJ, PonuW, PoffuW) {
    var saved = (PonuW - PoffuW) * 1e-6;
    return saved > 0 ? EwakenJ * 1e-9 / saved : Infinity;
  }

  // interpolate the SKY130 measurements at supply V (log-linear for delay)
  function sky130(V) {
    var T = SKY130, lo = T[0], hi = T[T.length - 1];
    if (V <= lo[0]) return { V: lo[0], EfJ: lo[1], tpps: lo[2], clamped: V < lo[0] };
    if (V >= hi[0]) return { V: hi[0], EfJ: hi[1], tpps: hi[2], clamped: V > hi[0] };
    for (var i = 1; i < T.length; i++) {
      if (V <= T[i][0]) {
        var a = T[i - 1], b = T[i], u = (V - a[0]) / (b[0] - a[0]);
        return { V: V, EfJ: a[1] + u * (b[1] - a[1]), tpps: Math.exp(Math.log(a[2]) + u * (Math.log(b[2]) - Math.log(a[2]))), clamped: false };
      }
    }
  }
  function scaling(V) {
    var r = sky130(V), ref = sky130(1.8);
    return { V: r.V, EfJ: r.EfJ, tpps: r.tpps, energyRatio: r.EfJ / ref.EfJ, idealRatio: (r.V / 1.8) * (r.V / 1.8),
             speedRatio: ref.tpps / r.tpps, powerAtFmaxRatio: (r.EfJ / ref.EfJ) * (ref.tpps / r.tpps), clamped: r.clamped };
  }

  function compute(p) {
    var sw = switching(p.N, p.Cff, p.alphaPct, p.V, p.fMHz);
    var lk = leakage(p.N, p.IpA, p.V);
    var ck = clock(p);
    return { switching: sw, leakage: lk, clock: ck, totalUngated: sw + lk + ck.ungated, totalGated: sw + lk + ck.gated };
  }
  var api = { compute: compute, switching: switching, leakage: leakage, clock: clock, breakEven: breakEven, scaling: scaling, SKY130: SKY130 };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.PowerCalc = api;
})(this);
