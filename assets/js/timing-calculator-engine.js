/* Timing calculator engine: setup and hold slack for one register-to-register path.
   All times in ns. Same equations as the LearnSilicon STA guide, section 2.1. */
(function (root) {
  function compute(p) {
    var N = Math.max(1, Math.round(p.mcp || 1));
    var holdEdge = p.holdBack ? 0 : (N - 1) * p.period;
    var sArr = p.launchLat + p.tcqMax + p.logicMax;
    var sReq = N * p.period + p.captureLat - p.setup - p.uncSetup;
    var hArr = p.launchLat + p.tcqMin + p.logicMin;
    var hReq = holdEdge + p.captureLat + p.hold + p.uncHold;
    var tMin = (sArr - p.captureLat + p.setup + p.uncSetup) / N;
    return {
      N: N, holdEdge: holdEdge,
      setupArrival: sArr, setupRequired: sReq, setupSlack: sReq - sArr,
      holdArrival: hArr, holdRequired: hReq, holdSlack: hArr - hReq,
      skew: p.captureLat - p.launchLat,
      minPeriod: tMin, fmaxMHz: tMin > 0 ? 1000 / tMin : Infinity
    };
  }
  var api = { compute: compute };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.TimingCalc = api;
})(this);
