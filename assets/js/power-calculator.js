(function () {
  var F = ["N", "Cff", "alphaPct", "IpA", "V", "fMHz", "flops", "EflopfJ", "loadPct", "perIcg", "EicgfJ", "EwakenJ", "offPct"];
  var ex = { N: 100000, Cff: 2, alphaPct: 10, IpA: 3, V: 1.8, fMHz: 200, flops: 0, EflopfJ: 40, loadPct: 10, perIcg: 16, EicgfJ: 27, EwakenJ: 0.0257, offPct: 3.8 };
  var P = {
    ex: [ex, "Section 1.1: 100,000 nodes of 2 fF at 1.8 V and 200 MHz, one in ten rising each cycle: about 13 mW. Try 0.9 V: it falls to about 3.2 mW."],
    rf: [{ N: 0, Cff: 3, alphaPct: 20, IpA: 0, V: 1.8, fMHz: 100, flops: 256, EflopfJ: 40.6, loadPct: 0.625, perIcg: 16, EicgfJ: 27.5, EwakenJ: 0.0257, offPct: 3.8 },
      "Chapter 2: 256 flops at 100 MHz, 10% of cycles write one of 16 words, so each word loads in 0.625% of cycles. Ungated flops: 1.04 mW, as OpenSTA measured. Only the flops are entered here."],
    p1: [{ N: 1000, Cff: 50, alphaPct: 15, IpA: 0, V: 0.9, fMHz: 500, flops: 0, EflopfJ: 0, loadPct: 0, perIcg: 16, EicgfJ: 0, EwakenJ: 1, offPct: 1 },
      "Problem P1: 50 pF in total (1,000 × 50 fF), α = 0.15, 0.9 V, 500 MHz: 3.04 mW. P2: set 0.72 V and 400 MHz."],
    sensor: [{ N: 10000, Cff: 2, alphaPct: 10, IpA: 7.3, V: 0.5, fMHz: 0.26, flops: 0, EflopfJ: 0, loadPct: 0, perIcg: 16, EicgfJ: 0, EwakenJ: 0.0257, offPct: 3.8 },
      "A slow block at 0.5 V and 0.26 MHz, with SKY130 leakage at 0.5 V: leakage is now a large share of the total, which is why there is a minimum-energy voltage (section 4.2)."]
  };
  function $(id) { return document.getElementById(id); }
  function W(x) {
    var a = Math.abs(x);
    if (a >= 1) return x.toFixed(3) + " W"; if (a >= 1e-3) return (x * 1e3).toFixed(3) + " mW";
    if (a >= 1e-6) return (x * 1e6).toFixed(3) + " µW"; if (a >= 1e-9) return (x * 1e9).toFixed(3) + " nW"; return (x * 1e12).toFixed(3) + " pW";
  }
  function T(s) {
    if (!isFinite(s)) return "never (nothing saved)";
    if (s >= 1) return s.toFixed(3) + " s"; if (s >= 1e-3) return (s * 1e3).toFixed(3) + " ms";
    if (s >= 1e-6) return (s * 1e6).toFixed(2) + " µs"; return (s * 1e9).toFixed(2) + " ns";
  }
  function read() { var p = {}; F.forEach(function (k) { p[k] = Math.max(0, parseFloat($(k).value) || 0); }); return p; }
  function set(p) { F.forEach(function (k) { $(k).value = p[k]; }); }
  function render() {
    var p = read(), r = PowerCalc.compute(p), ck = r.clock;
    var parts = [[r.switching, "#0f766e"], [ck.gatedFlops, "#e11d48"], [ck.icgPower, "#d97706"], [r.leakage, "#4f46e5"]];
    var tot = r.totalGated;
    $("total").textContent = W(tot) + (p.flops > 0 ? "  (with clock gating)" : "");
    $("bar").innerHTML = tot > 0 ? parts.map(function (x) { return '<div style="width:' + (100 * x[0] / tot).toFixed(2) + '%;background:' + x[1] + '"></div>'; }).join("") : "";
    $("steps").textContent =
      "switching = N × α × C × V² × f\n          = " + p.N + " × " + (p.alphaPct / 100) + " × " + p.Cff + " fF × " + p.V + "² × " + p.fMHz + " MHz = " + W(r.switching) + "\n" +
      "leakage   = N × I × V = " + p.N + " × " + p.IpA + " pA × " + p.V + " V = " + W(r.leakage) + "\n" +
      "clock     = " + (p.flops > 0 ? W(ck.gated) + " gated, " + W(ck.ungated) + " without gating" : "no flip-flops entered");
    $("cg").textContent = p.flops > 0
      ? "without gating = " + p.flops + " flops × " + p.EflopfJ + " fJ × (" + p.V + "/1.8)² × " + p.fMHz + " MHz = " + W(ck.ungated) + "\n" +
        "with gating    = flops × " + p.loadPct + "% of cycles + " + ck.icgs + " gates every cycle\n" +
        "               = " + W(ck.gatedFlops) + " + " + W(ck.icgPower) + " = " + W(ck.gated) + "\n" +
        "saving         = " + (ck.saving * 100).toFixed(1) + "%"
      : "Enter a number of flip-flops to see the clock power.";
    $("cgNote").textContent = p.flops > 0 && ck.saving < 0 ? "Gating costs more than it saves here: the registers load too often, or too few flops share each gate." : "";
    var vs = parseFloat($("vs").value), s = PowerCalc.scaling(vs);
    $("vsLabel").textContent = vs.toFixed(2) + " V";
    $("vsc").textContent =
      "energy per switch = " + s.EfJ.toFixed(2) + " fJ  (" + (s.energyRatio * 100).toFixed(1) + "% of 1.8 V; V² alone predicts " + (s.idealRatio * 100).toFixed(1) + "%)\n" +
      "gate delay        = " + (s.tpps >= 1000 ? (s.tpps / 1000).toFixed(2) + " ns" : s.tpps.toFixed(1) + " ps") + "  (" + (s.speedRatio >= 0.01 ? (s.speedRatio * 100).toFixed(1) + "%" : "1/" + Math.round(1 / s.speedRatio)) + " of the 1.8 V speed)\n" +
      "power at the highest clock it can run = " + (s.powerAtFmaxRatio * 100).toFixed(s.powerAtFmaxRatio < 0.01 ? 4 : 1) + "% of 1.8 V";
    $("vsNote").textContent = vs < 0.7 ? "Below about 0.7 V the gate slows down far faster than its energy falls: leakage per operation starts to matter." : "";
    var on = r.leakage * 1e6, off = on * p.offPct / 100, be = PowerCalc.breakEven(p.EwakenJ, on, off);
    $("pg").textContent = on > 0
      ? "leakage on  = " + W(r.leakage) + ", off = " + W(off * 1e-6) + "\n" +
        "break-even  = " + p.EwakenJ + " nJ / (" + W(r.leakage) + " − " + W(off * 1e-6) + ") = " + T(be)
      : "Enter a leakage per gate to see the break-even sleep time.";
  }
  function init() {
    if (!window.PowerCalc) return;
    set(P.ex[0]); $("pc-preset-note").textContent = P.ex[1];
    document.querySelectorAll("#pc input").forEach(function (i) { i.addEventListener("input", render); i.addEventListener("change", render); });
    document.querySelectorAll("[data-preset]").forEach(function (b) {
      b.addEventListener("click", function () { var x = P[b.dataset.preset]; set(x[0]); $("pc-preset-note").textContent = x[1]; render(); });
    });
    render();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
