(function () {
  var F = ["period","launchLat","captureLat","uncSetup","uncHold","tcqMax","logicMax","tcqMin","logicMin","setup","hold","mcp"];
  var top = {period:2,launchLat:0,captureLat:0,uncSetup:0,uncHold:0,tcqMax:0.297,logicMax:0.106,tcqMin:0.297,logicMin:0.083,setup:0.109,hold:-0.033,mcp:1,holdBack:true};
  var P = {
    top: [top, "OpenSTA on SKY130: setup slack 1.488 ns, hold slack 0.413 ns. The calculator matches both."],
    fast: [Object.assign({}, top, {period:0.4}), "At 0.4 ns the path fails setup by 0.112 ns, as OpenSTA reports. Hold does not change."],
    mcp: [Object.assign({}, top, {period:0.4, mcp:2, holdBack:false}), "A 2-cycle multicycle path passes setup (+0.288 ns). Without -hold 1 the hold check moves to 0.4 ns: tick the box to move it back."],
    skew: [{period:2,launchLat:0.167,captureLat:1.015,uncSetup:0,uncHold:0,tcqMax:0.317,logicMax:0,tcqMin:0.317,logicMin:0,setup:0.112,hold:-0.053,mcp:1,holdBack:true}, "Two flops with no logic and a capture clock 0.848 ns late. OpenSTA: hold slack −0.478 ns. Try a 10 ns period: hold does not move."]
  };
  function $(id) { return document.getElementById(id); }
  function f(x) { return (Math.abs(x) < 5e-7 ? 0 : x).toFixed(3); }
  function sg(x, minus) { x = Math.abs(x) < 5e-7 ? 0 : x; return ((x < 0) !== !!minus ? " − " : " + ") + Math.abs(x).toFixed(3); }
  function read() { var p = {}; F.forEach(function (k) { p[k] = parseFloat($(k).value) || 0; }); p.holdBack = $("holdBack").checked; return p; }
  function set(p) { F.forEach(function (k) { $(k).value = p[k]; }); $("holdBack").checked = !!p.holdBack; }
  function verdict(el, s) { el.textContent = (s >= 0 ? "+" : "") + f(s) + " ns  " + (s >= 0 ? "MET" : "VIOLATED"); el.className = "tc-big " + (s >= 0 ? "tc-pass" : "tc-fail"); }
  function render() {
    var p = read(), r = TimingCalc.compute(p);
    verdict($("setupSlack"), r.setupSlack); verdict($("holdSlack"), r.holdSlack);
    $("setupSteps").textContent =
      "arrival  = " + f(p.launchLat) + sg(p.tcqMax) + sg(p.logicMax) + " = " + f(r.setupArrival) + "\n" +
      "required = " + r.N + " × " + f(p.period) + sg(p.captureLat) + sg(p.setup, true) + sg(p.uncSetup, true) + " = " + f(r.setupRequired) + "\n" +
      "slack    = " + f(r.setupRequired) + " − " + f(r.setupArrival) + " = " + f(r.setupSlack);
    $("holdSteps").textContent =
      "arrival  = " + f(p.launchLat) + sg(p.tcqMin) + sg(p.logicMin) + " = " + f(r.holdArrival) + "\n" +
      "required = " + f(r.holdEdge) + sg(p.captureLat) + sg(p.hold) + sg(p.uncHold) + " = " + f(r.holdRequired) + "\n" +
      "slack    = " + f(r.holdArrival) + " − " + f(r.holdRequired) + " = " + f(r.holdSlack);
    $("holdNote").textContent = r.holdSlack < 0
      ? "Add at least " + f(-r.holdSlack) + " ns of delay on the fastest path (more for margin), or reduce the skew. Changing the period will not help."
        + (r.holdEdge > 0 ? " The hold check has moved to " + f(r.holdEdge) + " ns because of the multicycle path: tick the -hold box." : "")
      : "";
    $("freq").textContent =
      "skew (capture − launch) = " + f(r.skew) + " ns\n" +
      "minimum period          = " + (r.minPeriod > 0 ? f(r.minPeriod) + " ns" + (r.N > 1 ? " (with N = " + r.N + ")" : "") : "none: the late capture clock covers the whole path") + "\n" +
      "maximum frequency       = " + (isFinite(r.fmaxMHz) && r.fmaxMHz > 0 ? r.fmaxMHz.toFixed(0) + " MHz" : "not limited by this path");
  }
  function init() {
    if (!window.TimingCalc) return;
    set(P.top[0]); $("tc-preset-note").textContent = P.top[1];
    document.querySelectorAll("#tc input").forEach(function (i) { i.addEventListener("input", render); i.addEventListener("change", render); });
    document.querySelectorAll("[data-preset]").forEach(function (b) {
      b.addEventListener("click", function () { var x = P[b.dataset.preset]; set(x[0]); $("tc-preset-note").textContent = x[1]; render(); });
    });
    render();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
