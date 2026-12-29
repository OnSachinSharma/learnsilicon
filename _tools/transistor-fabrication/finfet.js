// The FinFET (n-type, made on an ordinary wafer, gate made last). Words: _includes/finfet-fabrication-guide.html
import * as THREE from 'three';
import { indexOf, lerp, seg, UNIT, solid, put, clear, visitors } from './common.js';

// ---------- dimensions (drawing units, not to scale) ----------
// The fins run front to back (z). The gate runs left to right (x), across both fins.
// y: 0 = original silicon surface = top of the fins. z: 0 = front of the block, negative = back.
const X = 4, Z = 7;
const FINS = [[-1.4, -0.8], [0.8, 1.4]];
const DEEP = -3.6, TR = -2.4, RV = -1.3; // block bottom, trench bottom, oxide level once the fins are revealed
const HM = 0.25, CORE = 1.0;             // nitride thickness, height of the printed strip
const G0 = -4.1, G1 = -2.9, SP = 0.3;    // gate back and front, spacer thickness
const GT = 1.0, ILD = 1.9, IMD = 2.5;    // tops of the gate, contact glass and metal-1 glass
const MID = (G0 + G1) / 2;               // where the block is cut open
const ALL = [-X, X, -Z, 0], GATE = [-X, X, G0, G1];
const ZONES = { front: [G1, 0], gate: [G0, G1], back: [-Z, G0] };
const SDZ = [[G1 + SP, 0], [-Z, G0 - SP]]; // source and drain areas, outside the spacers
const EPI = 0.25;                        // top of the grown source and drain
const CONTACTS = [[-1.9, 1.9, -1.9, -0.9, EPI], [-1.9, 1.9, -6.1, -5.1, EPI], [2.5, 3.2, -3.85, -3.15, GT]];
const WIRES = [[-X, 2.0, -2.0, -0.8], [-X, 2.0, -6.2, -5.0], [2.4, X, -4.0, -3.0]];

const STEPS = [
  { id: 'wafer', dur: 2.5 }, { id: 'hardmask', dur: 3 }, { id: 'strip', dur: 8 }, { id: 'pair', dur: 9 },
  { id: 'fins', dur: 6 }, { id: 'sti', dur: 8 }, { id: 'reveal', dur: 5 }, { id: 'dummy', dur: 8 },
  { id: 'dgate', dur: 10 }, { id: 'spacer', dur: 8 }, { id: 'recess', dur: 4 }, { id: 'epi', dur: 6 },
  { id: 'glass', dur: 7 }, { id: 'pull', dur: 8 }, { id: 'hkmg', dur: 11 }, { id: 'contacts', dur: 11 },
  { id: 'metal', dur: 8 }, { id: 'on', dur: 6 },
];
const IDX = indexOf(STEPS);

const COL = {
  silicon: 0x7d8796, sti: 0xb4cfe4, nitride: 0x5f9e74, resist: 0xe0813f, exposed: 0xf2c49b, liner: 0x8d6fc0,
  gox: 0x35c3e8, poly: 0xd14b4b, spacer: 0x4f8f66, sd: 0xe2a92f, highk: 0x9a6be0, work: 0xf08bb4, gate: 0x4d5f9a,
  glass: 0xbfdcea, tungsten: 0x7f858e, copper: 0xd07f4c, channel: 0x22e0c8, electron: 0xffd21a,
};
const LEGEND = [
  ['silicon', 'Silicon (wafer and fins)', 'wafer', 'on'], ['nitride', 'Silicon nitride', 'hardmask', 'sti'],
  ['resist', 'Photoresist', 'strip', 'pair'], ['liner', 'Side-wall film', 'pair', 'fins'], ['resist', 'Photoresist', 'dgate', 'dgate'],
  ['sti', 'Oxide between the fins', 'sti', 'on'], ['gox', 'Thin oxide', 'dummy', 'pull'], ['poly', 'Polysilicon (stand-in gate)', 'dummy', 'pull'],
  ['spacer', 'Spacer', 'spacer', 'on'], ['sd', 'Source and drain (n-type)', 'epi', 'on'], ['glass', 'Insulating glass', 'glass', 'on'],
  ['highk', 'High-k insulator', 'hkmg', 'on'], ['work', 'Thin metal that sets the threshold', 'hkmg', 'on'], ['gate', 'Gate metal', 'hkmg', 'on'],
  ['tungsten', 'Tungsten', 'contacts', 'on'], ['copper', 'Copper', 'metal', 'on'], ['channel', 'Channel', 'on', 'on'], ['electron', 'Moving electrons', 'on', 'on'],
];
// Floating labels: [text, x, y, z, show from progress, hide after progress]
const LABELS = {
  wafer: [['Silicon', -1.5, 0, -2, 0, 2]],
  hardmask: [['Silicon nitride', -1.5, HM, -2, 0.6, 2]],
  strip: [['Photoresist', -0.6, HM + CORE, -2.5, 0.2, 2], ['Mask', -3, 3.05, -1, 0.33, 0.68], ['UV light', 2.8, 2, -0.3, 0.42, 0.62]],
  pair: [['Film', -3.2, 0.85, -1.5, 0.28, 0.45], ['Two thin lines', 1.1, HM + CORE, -2, 0.95, 2]],
  fins: [['Fin 1', -1.1, HM, -0.4, 0.85, 2], ['Fin 2', 1.1, HM, -0.4, 0.85, 2]],
  sti: [['Oxide', 2.8, 0, -1, 0.35, 2]],
  reveal: [['Fins', 1.1, 0, -1.5, 0.6, 2], ['Oxide, now lower', 2.3, RV, -0.8, 0.8, 2]],
  dummy: [['Polysilicon', -2.5, GT, -2, 0.62, 2], ['Thin oxide', 1.1, 0.06, -0.4, 0.16, 0.45]],
  dgate: [['Mask', -3, 4.1, -1, 0.24, 0.42], ['Stand-in gate', -2.4, GT, -3.4, 0.92, 2], ['Fin', 1.1, 0, -1.2, 0.92, 2]],
  spacer: [['Film', -2.8, GT + 0.3, -3.5, 0.3, 0.5], ['Spacer', 2.4, 0.4, G1 + SP, 0.92, 2]],
  recess: [['Fin cut down', 1.1, RV, -0.8, 0.8, 2]],
  epi: [['Drain', 1.1, EPI, -0.7, 0.6, 2], ['Source (behind the gate)', -1.0, EPI, -6, 0.6, 2]],
  glass: [['Insulating glass', -3.2, GT, -1.2, 0.4, 2], ['Top of the stand-in gate', -1.2, GT, -3.5, 0.96, 2]],
  pull: [['Cut open here', -3.6, 1.0, -4.3, 0.25, 0.4], ['Bare fins', 1.1, -0.1, MID, 0.92, 2], ['Empty space', -0.4, 0.5, MID, 0.92, 2]],
  hkmg: [['High-k insulator', 1.42, -0.85, MID, 0.18, 0.4], ['Thin metal', 1.55, -0.3, MID, 0.42, 0.55], ['Fin', -1.2, -0.9, MID, 0.94, 2], ['Gate metal', 2.4, -0.2, MID, 0.94, 2]],
  contacts: [['Drain contact', 0, ILD, -1.4, 0.95, 2], ['Source contact', -1.2, ILD, -5.6, 0.95, 2], ['Gate contact', 2.8, ILD, -3.5, 0.95, 2]],
  metal: [['Drain wire', -1.6, IMD, -1.4, 0.93, 2], ['Source wire', -1.6, IMD, -5.6, 0.93, 2], ['Gate wire', 3.1, IMD, -3.5, 0.93, 2]],
  on: [['Channel on three sides', 1.42, 0.3, MID, 0.45, 2], ['Gate: voltage on', 2.1, -0.95, MID, 0.3, 2], ['Source, at the back', -1.6, IMD, -5.6, 0.3, 2]],
};

// Columns left, between and right of the fins, keeping a clearance t from them.
const columns = (t) => [[-X, FINS[0][0] - t], [FINS[0][1] + t, FINS[1][0] - t], [FINS[1][1] + t, X]];

function buildModel() {
  const root = new THREE.Group();
  const M = {}; Object.entries(COL).forEach(([k, c]) => { M[k] = solid(c); });
  M.resistF = solid(COL.resist);
  [M.tungsten, M.copper, M.gate].forEach((m) => { m.metalness = 0.7; m.roughness = 0.38; }); M.gate.metalness = 0.35;
  clear(M.glass, 0.26); M.glass.roughness = 0.15;
  M.channel.emissive.setHex(COL.channel); M.channel.emissiveIntensity = 0.7;
  const block = (m, order) => { const b = new THREE.Mesh(UNIT, m); if (order) b.renderOrder = order; root.add(b); return b; };
  const blocks = (n, m, order) => Array.from({ length: n }, () => block(m, order));
  const { hide, polish, expose } = visitors(root, X, Z);

  let cut = 0; // front face of everything that belongs to the wafer; moves back to open the gate
  const cp = (mesh, [x0, x1, z0, z1], y0, y1, shy = 0) => { const f = Math.min(z1, cut - shy); if (f - z0 < 0.01) mesh.visible = false; else put(mesh, [x0, x1, z0, f], y0, y1); };

  // material that fills the space around the fins up to a level
  const body = (m) => { const p = blocks(5, m); return ([z0, z1], t, base, top) => {
    columns(t).forEach(([a, b], i) => cp(p[i], [a, b, z0, z1], base, top));
    FINS.forEach(([a, b], i) => cp(p[3 + i], [a - t - 0.004, b + t + 0.004, z0, z1], t, top, 0.002)); }; }; // tiny overlap hides the seams
  // a thin coat between clearances t0 and t1, on the fins and on the floor; sideTop lowers the coat on the fin walls
  const coat = (m) => { const p = blocks(9, m); return ([z0, z1], t0, t1, flat = t1 - t0, sideTop = t1) => {
    const on = t1 - t0 > 1e-3;
    columns(t1).forEach(([a, b], i) => cp(p[i], [a, b, z0, z1], RV + t0, on ? RV + t0 + flat : RV));
    FINS.forEach(([a, b], i) => {
      cp(p[3 + i * 3], [a - t1, a - t0, z0, z1], RV + t0, on ? sideTop : RV); cp(p[4 + i * 3], [b + t0, b + t1, z0, z1], RV + t0, on ? sideTop : RV);
      cp(p[5 + i * 3], [a - t0, b + t0, z0, z1], t0, on ? t0 + flat : 0);
    }); }; };

  const whole = block(M.silicon), base = block(M.silicon), gapSi = blocks(3, M.silicon), fin = blocks(6, M.silicon);
  const nitAll = block(M.nitride), nitGap = blocks(3, M.nitride), nitFin = blocks(2, M.nitride);
  const strip = block(M.resist), stripOut = blocks(2, M.resistF), film = blocks(5, M.liner);
  const sti = blocks(3, M.sti), stiOver = blocks(2, M.sti);
  const oxF = coat(M.gox), oxG = coat(M.gox), oxB = coat(M.gox), poF = body(M.poly), poG = body(M.poly), poB = body(M.poly);
  const res = block(M.resist), resOut = blocks(2, M.resistF);
  const spF = body(M.spacer), spB = body(M.spacer), spTop = block(M.spacer), coF = coat(M.spacer), coB = coat(M.spacer);
  const hk = coat(M.highk), wf = coat(M.work), metal = body(M.gate), metalOver = blocks(2, M.gate);
  // grown source and drain: a faceted block on each fin stump, front and back
  const shape = new THREE.Shape(); [[-0.3, 0], [0.3, 0], [0.74, 0.72], [0.74, 0.92], [0.36, EPI - RV], [-0.36, EPI - RV], [-0.74, 0.92], [-0.74, 0.72]].forEach(([x, y], i) => (i ? shape.lineTo(x, y) : shape.moveTo(x, y))); shape.closePath();
  const epiGeo = new THREE.ExtrudeGeometry(shape, { depth: 1, bevelEnabled: false });
  const epi = Array.from({ length: 4 }, () => { const m = new THREE.Mesh(epiGeo, M.sd); root.add(m); return m; });
  const ild = blocks(3, M.glass, 3), ild1 = block(M.glass, 3), imd = block(M.glass, 4);
  const holeMat = new THREE.MeshBasicMaterial({ color: 0x24313d, side: THREE.BackSide, transparent: true, opacity: 0.5, depthWrite: false });
  const holes = blocks(3, holeMat, 2), slots = blocks(3, holeMat, 2);
  const plugs = blocks(3, M.tungsten), plugOver = block(M.tungsten), wires = blocks(3, M.copper), wireOver = block(M.copper);
  const chan = blocks(6, M.channel);
  const NE = 42, elMat = new THREE.MeshBasicMaterial({ color: COL.electron, transparent: true });
  const els = new THREE.InstancedMesh(new THREE.SphereGeometry(0.065, 12, 8), elMat, NE); els.frustumCulled = false; root.add(els);
  const lanes = FINS.flatMap(([a, b]) => [[a + 0.04, -0.95], [a + 0.04, -0.4], [(a + b) / 2, -0.04], [b - 0.04, -0.4], [b - 0.04, -0.95]]);
  const o = new THREE.Object3D(), cRes = new THREE.Color(COL.resist), cExp = new THREE.Color(COL.exposed);

  return { root, update(step, prog, clock, userCut) {
    const P = (id) => (IDX[id] < step ? 1 : IDX[id] > step ? 0 : prog);
    hide();
    const hm = P('hardmask'), st = P('strip'), pa = P('pair'), fi = P('fins'), si = P('sti'), rv = P('reveal'), du = P('dummy'), dg = P('dgate'), sp = P('spacer');
    const rc = P('recess'), ep = P('epi'), gl = P('glass'), pu = P('pull'), hg = P('hkmg'), co = P('contacts'), me = P('metal'), on = P('on');
    const auto = Math.max(seg(pu, 0.02, 0.22) * (1 - seg(co, 0, 0.12)), seg(on, 0.02, 0.28));
    cut = MID * Math.max(auto, userCut);

    // silicon: one block until the fins are etched
    const etch = seg(fi, 0.22, 0.8), low = lerp(0, RV, seg(rc, 0.1, 0.85));
    cp(whole, ALL, DEEP, etch > 0 ? DEEP : 0); cp(base, ALL, DEEP, etch > 0 ? TR : DEEP);
    columns(0).forEach(([a, b], i) => cp(gapSi[i], [a, b, -Z, 0], TR, etch > 0 ? lerp(0, TR, etch) : TR));
    FINS.forEach(([a, b], i) => {
      const mid = low < 0 ? [a, b, G0 - SP, G1 + SP] : [a, b, -Z, 0];
      cp(fin[i], mid, TR, etch > 0 ? 0 : TR); SDZ.forEach((z, k) => cp(fin[2 + i * 2 + k], [a, b, ...z], TR, low < 0 ? low : TR));
    });

    // hard mask, printed strip, side-wall film
    const nT = HM * seg(hm, 0.1, 0.9), nOpen = seg(fi, 0, 0.2), nStrip = seg(si, 0.82, 0.95);
    cp(nitAll, ALL, 0, nOpen > 0 ? 0 : nT);
    columns(0).forEach(([a, b], i) => cp(nitGap[i], [a, b, -Z, 0], 0, nOpen > 0 ? HM * (1 - nOpen) : 0));
    FINS.forEach(([a, b], i) => cp(nitFin[i], [a, b, -Z, 0], 0, nOpen > 0 ? HM * (1 - nStrip) : 0));
    const inner = [FINS[0][1], FINS[1][0]], rT = CORE * seg(st, 0, 0.18);
    cp(strip, [...inner, -Z, 0], HM, HM + rT * (1 - seg(pa, 0.72, 0.95)));
    const outer = [[-X, inner[0], -Z, 0], [inner[1], X, -Z, 0]];
    outer.forEach((q, i) => cp(stripOut[i], q, HM, HM + rT * (1 - seg(st, 0.8, 1))));
    const e1 = expose(st, 0.2, 0.8, 3.0, [...inner, -Z, 0], outer, HM + CORE + 0.01);
    const f = 0.6 * seg(pa, 0, 0.32), back = seg(pa, 0.42, 0.66), gone = seg(fi, 0.86, 1), flat = HM + f * (1 - back), tall = f > 0 ? lerp(HM + CORE + f * (1 - back), HM, gone) : HM;
    cp(film[0], [-X, inner[0] - f, -Z, 0], HM, flat); cp(film[1], [inner[1] + f, X, -Z, 0], HM, flat);
    cp(film[2], [inner[0] - f, inner[0], -Z, 0], HM, f > 0.01 ? tall : HM); cp(film[3], [inner[1], inner[1] + f, -Z, 0], HM, f > 0.01 ? tall : HM);
    cp(film[4], [...inner, -Z, 0], HM + CORE, HM + CORE + f * (1 - back));

    // oxide between the fins: fill, polish, lower
    const over = 0.3, pol = seg(si, 0.55, 0.75), top = lerp(TR, HM + over, seg(si, 0, 0.45)) - over * pol - HM * nStrip;
    const sTop = si > 0 ? lerp(top, RV, seg(rv, 0.08, 0.9)) : TR;
    columns(0).forEach(([a, b], i) => cp(sti[i], [a, b, -Z, 0], TR, sTop));
    FINS.forEach(([a, b], i) => cp(stiOver[i], [a, b, -Z, 0], HM, HM + over * seg(si, 0.36, 0.45) * (1 - pol)));
    polish(si, 0.47, 0.82, HM + over * (1 - pol), si);

    // stand-in gate
    const t = 0.06, ox = t * seg(du, 0, 0.16), dP = seg(du, 0.7, 0.88), dTop = lerp(RV + t, GT + 0.3, seg(du, 0.2, 0.62)) - 0.3 * dP;
    const side = 1 - seg(dg, 0.64, 0.88), oxSide = dg > 0.93 ? 0 : ox, oxGate = ox * (1 - seg(pu, 0.8, 0.9));
    const polyT = du > 0.2 ? dTop : RV, polySide = lerp(RV + t, polyT, side), polyGate = pu > 0 ? lerp(polyT, RV, seg(pu, 0.32, 0.8)) : polyT;
    oxF(ZONES.front, 0, oxSide); oxB(ZONES.back, 0, oxSide); oxG(ZONES.gate, 0, oxGate);
    poF(ZONES.front, t, RV + t, du > 0.2 && side > 0 ? polySide : RV); poB(ZONES.back, t, RV + t, du > 0.2 && side > 0 ? polySide : RV); poG(ZONES.gate, t, RV + t, polyGate);
    polish(du, 0.62, 0.96, GT + 0.3 * (1 - dP), du);
    const r2 = 0.6 * seg(dg, 0, 0.14); cp(res, GATE, GT, GT + r2 * (1 - seg(dg, 0.9, 1)));
    const sides = [[-X, X, G1, 0], [-X, X, -Z, G0]]; sides.forEach((q, i) => cp(resOut[i], q, GT, GT + r2 * (1 - seg(dg, 0.5, 0.62))));
    const e2 = expose(dg, 0.15, 0.5, 4.0, GATE, sides, GT + 0.61);
    M.resistF.color.lerpColors(cRes, cExp, step === IDX.strip ? (st > 0.7 ? 1 : e1) : (dg > 0.42 ? 1 : e2));

    // spacers: coat everything, then etch straight down
    const s = SP * seg(sp, 0, 0.38), k1 = seg(sp, 0.46, 0.62), k2 = seg(sp, 0.52, 0.92), sf = s * (1 - k1), have = s > 0.005;
    spF([G1, G1 + s], 0, RV, have ? GT + sf : RV); spB([G0 - s, G0], 0, RV, have ? GT + sf : RV); cp(spTop, GATE, GT, GT + sf);
    const live = have && sp < 0.93; coF([G1 + s, 0], 0, live ? s : 0, sf, lerp(s, RV, k2)); coB([-Z, G0 - s], 0, live ? s : 0, sf, lerp(s, RV, k2));

    // source and drain crystals
    const g = seg(ep, 0.04, 0.95);
    FINS.forEach(([a, b], i) => SDZ.forEach(([z0, z1], k) => {
      const m = epi[i * 2 + k], front = Math.min(z1, cut); m.visible = g > 0.01 && front - z0 > 0.02; if (!m.visible) return;
      m.position.set((a + b) / 2, RV, z0); m.scale.set(lerp(0.9, 1, g), g, front - z0);
    }));

    // first glass, polished down to the gate
    const gP = seg(gl, 0.62, 0.85), gTop = lerp(RV, GT + 0.35, seg(gl, 0, 0.5)) - 0.35 * gP;
    SDZ.forEach((z, i) => cp(ild[i], [-X, X, ...z], RV, gl > 0 ? gTop : RV, 0.004)); cp(ild[2], [-X, X, G0 - SP, G1 + SP], GT, gl > 0 ? Math.max(GT, gTop) : GT, 0.004);
    polish(gl, 0.53, 0.94, Math.max(GT, gTop), gl);

    // the real gate: insulator, thin metal, thick metal
    const h1 = 0.1 * seg(hg, 0.02, 0.2), h2 = 0.1 * seg(hg, 0.24, 0.42), mP = seg(hg, 0.76, 0.92), mTop = lerp(RV + 0.2, GT + 0.25, seg(hg, 0.46, 0.7)) - 0.25 * mP;
    hk(ZONES.gate, 0, h1); wf(ZONES.gate, 0.1, h2 > 0 ? 0.1 + h2 : 0.1); metal(ZONES.gate, 0.2, RV + 0.2, hg > 0.46 ? mTop : RV);
    const mo = hg > 0.6 ? Math.max(GT, mTop) : GT; [[-X, X, G1, 0], [-X, X, -Z, G0]].forEach((q, i) => cp(metalOver[i], q, GT, mo));
    polish(hg, 0.7, 0.98, Math.max(GT, mTop), hg);

    // contacts and first wires
    const c1 = seg(co, 0.1, 0.26), c2 = seg(co, 0.3, 0.48), c3 = seg(co, 0.5, 0.66), cP = seg(co, 0.78, 0.92), cO = 0.22 * seg(co, 0.62, 0.7) * (1 - cP);
    cp(ild1, ALL, GT + 0.003, lerp(GT, ILD, c1), 0.004);
    CONTACTS.forEach((q, i) => {
      cp(holes[i], q, lerp(ILD, q[4], c2), c2 > 0 && co < 0.67 ? ILD + 0.005 : -9); cp(plugs[i], q, q[4], lerp(q[4], ILD + 0.004, c3));
    });
    cp(plugOver, ALL, ILD + 0.004, ILD + 0.004 + cO); polish(co, 0.72, 0.98, ILD + cO, co);
    const m1 = seg(me, 0, 0.2), m2 = seg(me, 0.24, 0.42), m3 = seg(me, 0.45, 0.62), m4 = seg(me, 0.74, 0.92), mO = 0.2 * seg(me, 0.58, 0.68) * (1 - m4);
    cp(imd, ALL, ILD + 0.006, lerp(ILD, IMD, m1), 0.004);
    WIRES.forEach((q, i) => { cp(slots[i], q, lerp(IMD, ILD + 0.01, m2), m2 > 0 && me < 0.63 ? IMD + 0.005 : -9); cp(wires[i], q, ILD + 0.008, lerp(ILD + 0.008, IMD + 0.004, m3)); });
    cp(wireOver, ALL, IMD + 0.004, IMD + 0.004 + mO); polish(me, 0.68, 0.97, IMD + mO, me);

    // switched on
    const o1 = seg(on, 0.25, 0.4), o2 = seg(on, 0.38, 0.55), w = 0.08 * o2;
    M.gate.emissive.setHex(0x4060ff); M.gate.emissiveIntensity = 0.12 * o1;
    FINS.forEach(([a, b], i) => { const z = [G0, cut + 0.012]; put(chan[i * 3], [a, a + w, ...z], RV, w > 0.005 ? 0 : RV); put(chan[i * 3 + 1], [b - w, b, ...z], RV, w > 0.005 ? 0 : RV); put(chan[i * 3 + 2], [a + w, b - w, ...z], -w, 0); });
    els.visible = on > 0.45; elMat.opacity = seg(on, 0.45, 0.6);
    if (els.visible) { // electrons come out of the cut face, where the drain was, and fade
      for (let i = 0; i < NE; i++) { const u = (i / NE + clock * 0.16 + (i % 10) * 0.37) % 1, [x, y] = lanes[i % 10], far = Math.min(1, (1 - u) * 3); o.position.set(x, y, lerp(MID - 0.1, MID + 1.7, u)); o.scale.setScalar(far); o.updateMatrix(); els.setMatrixAt(i, o.matrix); }
      els.instanceMatrix.needsUpdate = true;
    }
    return cut;
  } };
}

export default { STEPS, LABELS, LEGEND, COL, buildModel, target: [0, -0.75, -Z / 2], fit: [5.6, 6.3], view: [0.5, 0.42], opened: { at: MID, shift: 1.6, lift: 0.3, zoom: 0.2 } };
