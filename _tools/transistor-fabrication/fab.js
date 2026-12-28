// LearnSilicon: "How a transistor is made" 3D animator.
// Bundled with esbuild into assets/js/transistor-fabrication.js (see README.md here).
// The whole model is a pure function of (step, progress), so it can be scrubbed both ways.
import * as THREE from 'three';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';

// ---------- the model's dimensions (drawing units, not to scale) ----------
// x: source to drain. y: up, 0 = original silicon surface. z: 0 = the cut face at the front, negative = back.
const X = 5, Z = 5;             // half width and depth of the block
const MX = 3, MZ = 3.2;         // active area: |x| < MX, -MZ < z < 0
const DEEP = 2.8, WELL = 1.9, TR = 1.1; // block depth, p-well depth, trench depth
const OX = 0.1, NIT = 0.45;     // top of the thin oxide, top of the nitride
const GX = 0.6, GZ = 4.3, GT = 1.5; // gate half length, gate back end, gate top
const SP = 0.5;                 // spacer width
const ILD = 2.4, IMD = 3.0;     // top of the first glass layer, top of the metal-1 glass layer
const FIELD = [[-X, -MX, -Z, 0], [MX, X, -Z, 0], [-MX, MX, -Z, -MZ]]; // everything outside the active area
const ACTIVE = [-MX, MX, -MZ, 0];
const ALL = [-X, X, -Z, 0];
const GATE = [-GX, GX, -GZ, 0];
const NOGATE = [[-X, -GX, -Z, 0], [GX, X, -Z, 0], [-GX, GX, -Z, -GZ]];
// contacts: [x0, x1, z0, z1, bottom]. The front pair is cut in half by the front face.
const CONTACTS = [
  [-2.4, -1.7, -0.35, 0, 0.06], [1.7, 2.4, -0.35, 0, 0.06],
  [-2.4, -1.7, -2.4, -1.7, 0.06], [1.7, 2.4, -2.4, -1.7, 0.06],
  [-0.3, 0.3, -4.1, -3.5, GT + 0.06],
];
const WIRES = [[-2.65, -1.45, -Z, 0], [1.45, 2.65, -Z, 0], [-0.45, 0.45, -Z, -3.35]];

// ---------- steps: id must match data-step in _includes/transistor-fabrication-guide.html ----------
const STEPS = [
  { id: 'wafer', dur: 2.5 }, { id: 'hardmask', dur: 5 }, { id: 'litho', dur: 9 }, { id: 'trench', dur: 6 },
  { id: 'sti', dur: 9 }, { id: 'well', dur: 5 }, { id: 'gateox', dur: 4 }, { id: 'poly', dur: 4 },
  { id: 'gate', dur: 10 }, { id: 'ldd', dur: 5 }, { id: 'spacer', dur: 8 }, { id: 'sd', dur: 8 },
  { id: 'silicide', dur: 8 }, { id: 'glass', dur: 7 }, { id: 'holes', dur: 5 }, { id: 'tungsten', dur: 7 },
  { id: 'metal', dur: 9 }, { id: 'on', dur: 5 },
];
const IDX = Object.fromEntries(STEPS.map((s, i) => [s.id, i]));

const COL = {
  silicon: 0x7d8796, well: 0x9a86b8, sti: 0xb4cfe4, nitride: 0x5f9e74, resist: 0xe0813f, exposed: 0xf2c49b,
  gox: 0x35c3e8, poly: 0xd14b4b, spacer: 0x4f8f66, ext: 0xe9cf62, sd: 0xe2a92f, nickel: 0xaeb4bd,
  silicide: 0x5d6f9e, glass: 0xbfdcea, tungsten: 0x7f858e, copper: 0xd07f4c, channel: 0x22e0c8, electron: 0x1d3fff,
};
// What each colour is, and the steps during which it is on screen: [from, to] step ids.
const LEGEND = [
  ['silicon', 'Silicon', 'wafer', 'on'], ['well', 'P-well', 'well', 'on'],
  ['nitride', 'Silicon nitride', 'hardmask', 'sti'], ['resist', 'Photoresist', 'litho', 'trench'], ['resist', 'Photoresist', 'gate', 'gate'],
  ['sti', 'Oxide (glass) in the trench', 'sti', 'on'], ['gox', 'Thin oxide', 'hardmask', 'sti'], ['gox', 'Gate oxide', 'gateox', 'on'],
  ['poly', 'Polysilicon gate', 'poly', 'on'], ['ext', 'Shallow extension (n-type)', 'ldd', 'on'], ['spacer', 'Nitride spacer', 'spacer', 'on'],
  ['sd', 'Source and drain (n-type)', 'sd', 'on'], ['nickel', 'Nickel', 'silicide', 'silicide'], ['silicide', 'Silicide', 'silicide', 'on'],
  ['glass', 'Insulating glass', 'glass', 'on'], ['tungsten', 'Tungsten', 'tungsten', 'on'], ['copper', 'Copper', 'metal', 'on'],
  ['channel', 'Channel', 'on', 'on'], ['electron', 'Moving electrons', 'on', 'on'],
];
// Floating labels: [text, x, y, z, show from progress, hide after progress]
const LABELS = {
  wafer: [['Silicon', -3, 0, -1.2, 0, 2]],
  hardmask: [['Thin oxide', 5, 0.05, -0.6, 0.35, 2], ['Silicon nitride', -3, NIT, -2, 0.7, 2]],
  litho: [['Photoresist', -1.4, 1.05, -1, 0.2, 2], ['Mask', -4, 3.3, -0.5, 0.33, 0.7], ['UV light', 4, 2.2, 0, 0.42, 0.64]],
  trench: [['Protected island', -0.8, 0.8, -1.2, 0, 2], ['Trench', 4, -TR, -1.2, 0.8, 2]],
  sti: [['Oxide', 4, 0.1, -1, 0.3, 2], ['Island for one transistor', -2.2, 0.1, -1.6, 0.96, 2]],
  well: [['Boron ions', -2, 4, -1, 0.08, 0.62], ['P-well', -4, -1.5, 0, 0.5, 2]],
  gateox: [['Gate oxide', -1.6, OX, -1, 0.5, 2]],
  poly: [['Polysilicon', -2.5, GT, -1.5, 0.6, 2]],
  gate: [['Mask', -4, 4.3, -0.5, 0.24, 0.42], ['Gate', 0, GT, -1, 0.92, 2]],
  ldd: [['Arsenic ions', -2.6, 4, -1, 0.08, 0.62], ['Extensions', 2, -0.2, 0, 0.5, 2]],
  spacer: [['Nitride film', -3.2, 0.6, -1, 0.35, 0.55], ['Spacers', 1.0, 0.6, 0, 0.92, 2]],
  sd: [['Source', -2.3, -0.4, 0, 0.45, 2], ['Drain', 2.1, -0.4, 0, 0.45, 2], ['Heat', 0, 2.4, -1, 0.64, 0.9]],
  silicide: [['Nickel film', -3.6, 0.24, -1, 0.25, 0.75], ['Silicide', 2.2, 0.06, -1, 0.95, 2]],
  glass: [['Insulating glass', -3.4, ILD, -1.6, 0.4, 2]],
  holes: [['Source hole', -2.05, ILD, -0.2, 0.9, 2], ['Gate hole', 0, ILD, -3.8, 0.9, 2], ['Drain hole', 2.05, ILD, -0.2, 0.9, 2]],
  tungsten: [['Tungsten plugs', 2.05, 1.4, 0, 0.92, 2]],
  metal: [['Source wire', -2.05, IMD, -0.8, 0.95, 2], ['Gate wire', 0, IMD, -4.2, 0.95, 2], ['Drain wire', 2.05, IMD, -0.8, 0.95, 2]],
  on: [['Source', -2.05, IMD, -0.8, 0, 2], ['Gate: voltage on', 0, IMD, -4.2, 0.1, 2], ['Drain', 2.05, IMD, -0.8, 0, 2], ['Channel, just under the gate', -0.6, -1.5, 0, 0.35, 2]],
};

const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const lerp = (a, b, t) => a + (b - a) * t;
const seg = (p, a, b) => { const t = clamp((p - a) / (b - a)); return t * t * (3 - 2 * t); };
const bump = (p, a, b, r = 0.12) => seg(p, a, a + (b - a) * r) * (1 - seg(p, b - (b - a) * r, b)); // up, stay, down
const lap = ([a, b, c, d]) => [a - 0.004, b + 0.004, c, d - 0.002]; // tiny overlap, so no seam shows between touching blocks
function rng(seed) { return () => ((seed = (seed * 16807) % 2147483647) - 1) / 2147483646; }

// ---------- mesh helpers ----------
const UNIT = new THREE.BoxGeometry(1, 1, 1);
function solid(color, extra) { return new THREE.MeshStandardMaterial({ color, roughness: 0.6, metalness: 0.05, ...extra }); }
function put(mesh, [x0, x1, z0, z1], y0, y1) { // place a unit box; hidden when it has no height
  mesh.visible = y1 - y0 > 1e-3; if (!mesh.visible) return;
  mesh.scale.set(x1 - x0, y1 - y0, z1 - z0); mesh.position.set((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2);
}
// A film drawn as a height field, with walls on the four outer sides.
class Film {
  constructor(xs, zs, material) {
    this.xs = xs; this.zs = zs; const nx = xs.length, nz = zs.length;
    this.pos = new Float32Array((nx * nz + 4 * (nx + nz)) * 3);
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(this.pos, 3));
    const id = []; const at = (i, j) => j * nx + i;
    for (let j = 0; j < nz - 1; j++) for (let i = 0; i < nx - 1; i++) id.push(at(i, j), at(i + 1, j), at(i, j + 1), at(i + 1, j), at(i + 1, j + 1), at(i, j + 1));
    let o = nx * nz; this.edges = [];
    const wall = (list, flip) => {
      this.edges.push([o, list]);
      for (let k = 0; k < list.length - 1; k++) { const a = o + 2 * k, q = [a, a + 1, a + 2, a + 1, a + 3, a + 2]; id.push(...(flip ? q.reverse() : q)); }
      o += list.length * 2;
    };
    const row = (j) => xs.map((_, i) => [i, j]), col = (i) => zs.map((_, j) => [i, j]);
    wall(row(0), false); wall(row(nz - 1), true); wall(col(0), true); wall(col(nx - 1), false);
    g.setIndex(id); this.full = id; this.mesh = new THREE.Mesh(g, material); this.mesh.frustumCulled = false; this.key = '';
  }
  set(key, bottom, top) { // rebuild only when the shape changes; top() returns null where the film is gone
    if (key === this.key) return; this.key = key;
    const { xs, zs, pos } = this, nx = xs.length, gone = new Set();
    zs.forEach((z, j) => xs.forEach((x, i) => { const k = (j * nx + i) * 3, t = top(x, z); if (t === null) gone.add(j * nx + i); pos[k] = x; pos[k + 1] = t || 0; pos[k + 2] = z; }));
    this.edges.forEach(([o, list]) => list.forEach(([i, j], k) => {
      const x = xs[i], z = zs[j], tt = top(x, z), t = tt || 0, b = Math.min(bottom(x, z), t), a = (o + 2 * k) * 3;
      if (tt === null) gone.add(o + 2 * k).add(o + 2 * k + 1);
      pos.set([x, t, z, x, b, z], a);
    }));
    const g = this.mesh.geometry;
    const keep = gone.size ? this.full.filter((_, n) => { const a = n - (n % 3); return !(gone.has(this.full[a]) || gone.has(this.full[a + 1]) || gone.has(this.full[a + 2])); }) : this.full;
    g.setIndex(keep); g.attributes.position.needsUpdate = true; g.computeVertexNormals();
  }
}
const E = 1e-4, fine = (a, b, n) => Array.from({ length: n + 1 }, (_, i) => a + ((b - a) * i) / n);
const half = [...fine(GX, GX + SP, 14), GX + SP + E, 1.4, 1.8, 2.3, MX - E, MX, 3.6, 4.3, X];
const XS = [...half.map((v) => -v).reverse(), -GX + E, GX - E, ...half];
const ZS = [0, -1, -2, -MZ + E, -MZ, -3.7, -GZ + E, ...fine(-GZ, -GZ - SP, 10), -GZ - SP - E, -Z]; // front to back
const gateDist = (x, z) => Math.hypot(Math.max(0, Math.abs(x) - GX + E / 2), Math.max(0, -z - GZ + E / 2));
const onActive = (x, z) => Math.abs(x) < MX - E / 2 && z > -MZ + E / 2;
const round = (d, w) => (d >= w ? 0 : Math.sqrt(1 - (d / w) ** 2)); // quarter-ellipse shoulder

// Doped region: a block with a rounded lower corner facing the channel.
function doped(material) {
  const mesh = new THREE.Mesh(new THREE.BufferGeometry(), material); let key = '';
  mesh.shape = (xin, depth, side, eps) => {
    mesh.visible = depth > 0.01; const k = `${xin.toFixed(3)}|${depth.toFixed(3)}`; if (!mesh.visible || k === key) return; key = k;
    const r = Math.min(depth * 0.9, 0.5), s = new THREE.Shape();
    s.moveTo(MX, 0); s.lineTo(MX, -depth); s.lineTo(xin + r, -depth);
    s.absellipse(xin + r, -depth + r, r, r, -Math.PI / 2, -Math.PI, true); s.lineTo(xin, 0); s.closePath();
    mesh.geometry.dispose(); const g = new THREE.ExtrudeGeometry(s, { depth: MZ + eps, bevelEnabled: false, curveSegments: 10 });
    if (side < 0) { // mirror for the source side, then restore the triangle winding
      g.scale(-1, 1, 1); const p = g.attributes.position.array, n = g.attributes.normal.array;
      for (let i = 0; i < p.length; i += 9) for (let j = 0; j < 3; j++) { [p[i + 3 + j], p[i + 6 + j]] = [p[i + 6 + j], p[i + 3 + j]]; [n[i + 3 + j], n[i + 6 + j]] = [n[i + 6 + j], n[i + 3 + j]]; }
    }
    mesh.geometry = g; mesh.position.set(0, eps, -MZ);
  };
  return mesh;
}

// ---------- the model ----------
function buildModel() {
  const root = new THREE.Group();
  const M = {}; Object.entries(COL).forEach(([k, c]) => { M[k] = solid(c); });
  M.wellZone = solid(COL.silicon); M.resistF = solid(COL.resist);
  [M.nickel, M.tungsten, M.copper].forEach((m) => { m.metalness = 0.75; m.roughness = 0.35; });
  M.silicide.metalness = 0.5; M.silicide.roughness = 0.4;
  M.spacer.flatShading = true; M.spacer.side = THREE.DoubleSide; M.nickel.flatShading = true; M.nickel.side = THREE.DoubleSide;
  const clear = (m, op) => { m.transparent = true; m.opacity = op; m.depthWrite = false; return m; };
  clear(M.glass, 0.3); M.glass.side = THREE.DoubleSide; M.glass.roughness = 0.15;
  M.glass2 = clear(solid(COL.glass, { roughness: 0.15 }), 0.3);
  const add = (m, order) => { root.add(m); if (order) m.renderOrder = order; return m; };
  const block = (m, order) => add(new THREE.Mesh(UNIT, m), order);
  const blocks = (n, m, order) => Array.from({ length: n }, () => block(m, order));

  const deep = block(M.silicon), well = block(M.wellZone), island = block(M.wellZone), fieldSi = blocks(3, M.wellZone);
  const pad = blocks(4, M.gox), nit = blocks(4, M.nitride), sti = blocks(3, M.sti), stiOver = block(M.sti);
  const res = blocks(4, M.resistF); res[0].material = M.resist;
  const goxKeep = block(M.gox), goxSide = blocks(2, M.gox);
  const gate = block(M.poly), polyOff = blocks(3, M.poly);
  const res2 = blocks(4, M.resistF); res2[0].material = M.resist;
  const ext = [-1, 1].map(() => add(doped(M.ext))), sd = [-1, 1].map(() => add(doped(M.sd)));
  const spacer = new Film(XS, ZS, M.spacer), nickel = new Film(XS, ZS, M.nickel), glass = new Film(XS, ZS, M.glass);
  add(spacer.mesh); add(nickel.mesh); add(glass.mesh, 3);
  const sili = blocks(3, M.silicide);
  const glassTop = block(M.glass2, 4);
  const holeMat = new THREE.MeshBasicMaterial({ color: 0x24313d, side: THREE.BackSide, transparent: true, opacity: 0.55, depthWrite: false });
  const holes = blocks(CONTACTS.length, holeMat, 2), slots = blocks(WIRES.length, holeMat, 2);
  const plugs = blocks(CONTACTS.length, M.tungsten), plugOver = block(M.tungsten);
  const wires = blocks(WIRES.length, M.copper), wireOver = block(M.copper);
  M.channel.emissive.setHex(COL.channel); M.channel.emissiveIntensity = 0.7;
  const channel = block(M.channel);

  // photomask, light, polishing pad
  const quartz = block(clear(solid(0xd8ecf5, { roughness: 0.1 }), 0.35), 6), chrome = block(solid(0x2b3037, { metalness: 0.6, roughness: 0.3 }));
  const lightMat = new THREE.MeshBasicMaterial({ color: 0x8b5cf6, transparent: true, opacity: 0, depthWrite: false });
  const beams = blocks(4, lightMat, 5);
  const padDisc = add(new THREE.Group());
  const padMat = clear(solid(0x59616d, { roughness: 0.9 }), 0.5), grooveMat = clear(solid(0x20252c), 0.5);
  const disc = new THREE.Mesh(new THREE.CylinderGeometry(3.4, 3.4, 0.3, 64), padMat); disc.position.y = 0.17; disc.renderOrder = 7; padDisc.add(disc);
  for (let i = 0; i < 6; i++) { const g = new THREE.Mesh(UNIT, grooveMat); g.scale.set(6.6, 0.02, 0.07); g.position.y = 0.335; g.rotation.y = (i * Math.PI) / 6; g.renderOrder = 8; padDisc.add(g); }

  // ions and electrons
  const N = 150, r = rng(5), ionSeed = Array.from({ length: N }, () => [lerp(-X + 0.1, X - 0.1, r()), -r() * (Z - 0.1) - 0.05, r()]);
  const ionMat = new THREE.MeshBasicMaterial({ color: 0xffffff });
  const ions = add(new THREE.InstancedMesh(UNIT, ionMat, N)); ions.frustumCulled = false;
  const NE = 34, elMat = new THREE.MeshBasicMaterial({ color: COL.electron, transparent: true });
  const els = add(new THREE.InstancedMesh(new THREE.SphereGeometry(0.075, 12, 8), elMat, NE), 9); els.frustumCulled = false;
  const path = new THREE.CurvePath(); const pts = [[-2.05, IMD], [-2.05, 0.02], [-1.3, -0.12], [-0.55, -0.05], [0.55, -0.05], [1.3, -0.12], [2.05, 0.02], [2.05, IMD]].map(([x, y]) => new THREE.Vector3(x, y, 0.08));
  for (let i = 0; i < pts.length - 1; i++) path.add(new THREE.LineCurve3(pts[i], pts[i + 1]));
  const o = new THREE.Object3D(), v = new THREE.Vector3(), cSi = new THREE.Color(COL.silicon), cWell = new THREE.Color(COL.well), cRes = new THREE.Color(COL.resist), cExp = new THREE.Color(COL.exposed);
  const hot = [M.silicon, M.wellZone, M.ext, M.sd, M.poly, M.sti, M.spacer, M.nickel, M.silicide];

  function rain(p, a, b, color, surface, stop) { // ions falling during [a, b] of a step
    ions.visible = p > a && p < b; if (!ions.visible) return; ionMat.color.setHex(color);
    const t = (p - a) / (b - a);
    ionSeed.forEach(([x, z, ph], i) => {
      const f = t * 5 + ph, k = Math.floor(f), live = k >= 1 && k <= 4; // let the first and last ions finish their fall
      const y0 = surface(x, z), y1 = stop(x, z) ? y0 : y0 - 0.2, y = lerp(6, y1, f - k);
      o.position.set(x, y, z); o.scale.set(0.035, live ? 0.3 : 0, 0.035); if (!live) o.scale.set(0, 0, 0);
      o.updateMatrix(); ions.setMatrixAt(i, o.matrix);
    }); ions.instanceMatrix.needsUpdate = true;
  }
  function polish(p, a, b, y, spin) { // pad comes down, turns, lifts
    const k = bump(p, a, b, 0.18); if (k <= 0.01) return;
    padDisc.visible = true; padMat.opacity = grooveMat.opacity = 0.5 * k; padDisc.rotation.y = spin * 14;
    padDisc.position.set(Math.sin(spin * 5) * 1.3, y + (1 - k) * 1.6, -Z / 2);
  }
  function expose(p, a, b, y, chromeRect, openRects, target) { // mask slides in, light, mask leaves
    const k = bump(p, a, b, 0.25); if (k <= 0.01) return 0;
    const my = y + (1 - k) * 2.5; put(quartz, ALL, my, my + 0.12); put(chrome, chromeRect, my - 0.05, my);
    quartz.material.opacity = 0.35 * k; chrome.visible = k > 0.35;
    const m = (a + b) / 2, w = (b - a) * 0.24, lit = bump(p, m - w, m + w, 0.2);
    lightMat.opacity = 0.32 * lit;
    if (lit > 0.01) { openRects.forEach((q, i) => put(beams[i], q, target, my - 0.05)); put(beams[3], ALL, my + 0.13, my + 1.2); }
    return seg(p, m - w, m + w);
  }

  const spacerTop = (x, z) => OX + (GT - OX) * round(gateDist(x, z), SP);
  const finished = (x, z) => { const d = gateDist(x, z); return d < SP ? spacerTop(x, z) : onActive(x, z) ? 0 : OX; };

  function update(step, prog, clock) {
    const P = (id) => (IDX[id] < step ? 1 : IDX[id] > step ? 0 : prog);
    [padDisc, quartz, chrome, ions, ...beams].forEach((m) => { m.visible = false; });

    // hard mask, first print, trench
    const h = P('hardmask'), l = P('litho'), t = P('trench'), s = P('sti');
    const padT = OX * seg(h, 0, 0.35), nitT = (NIT - OX) * seg(h, 0.45, 1);
    const nitF = nitT * (1 - seg(t, 0, 0.28)), padF = padT * (1 - seg(t, 0.28, 0.38));
    const strip = seg(s, 0.8, 0.95), padA = padT * (1 - seg(s, 0.95, 1));
    const cut = -TR * seg(t, 0.38, 0.84);
    put(deep, ALL, -DEEP, -WELL); put(well, ALL, -WELL, -TR); put(island, cut < 0 ? ACTIVE : ALL, -TR, 0);
    FIELD.forEach((q, i) => { put(fieldSi[i], lap(q), -TR, cut < 0 ? cut : -TR); put(pad[i + 1], q, 0, padF); put(nit[i + 1], q, padT, padT + nitF); });
    put(pad[0], ACTIVE, 0, padA); put(nit[0], ACTIVE, padT, padT + nitT * (1 - strip));
    const rT = 0.6 * seg(l, 0, 0.18), rA = rT * (1 - seg(t, 0.88, 1)), rF = rT * (1 - seg(l, 0.8, 1));
    put(res[0], ACTIVE, NIT, NIT + rA); FIELD.forEach((q, i) => put(res[i + 1], q, NIT, NIT + rF));

    // trench fill, polish, strip
    const over = 0.35, polishS = seg(s, 0.55, 0.74);
    const fill = lerp(-TR, NIT + over, seg(s, 0, 0.45)) - over * polishS - (NIT - OX) * strip;
    FIELD.forEach((q, i) => put(sti[i], q, -TR, s > 0 ? fill : -TR));
    put(stiOver, ACTIVE, NIT, NIT + over * seg(s, 0.33, 0.45) * (1 - polishS));
    polish(s, 0.47, 0.8, NIT + over * (1 - polishS), s);

    // p-well
    const w = P('well'); M.wellZone.color.lerpColors(cSi, cWell, seg(w, 0.15, 0.9));

    // gate stack
    const g = P('gateox'), q = P('poly'), e = P('gate'), sp = P('spacer');
    const gT = OX * seg(g, 0.05, 0.9), open = seg(sp, 0.86, 0.97);
    put(goxKeep, [-GX - SP, GX + SP, -MZ, 0], 0, gT);
    put(goxSide[0], [-MX, -GX - SP, -MZ, 0], 0, gT * (1 - open)); put(goxSide[1], [GX + SP, MX, -MZ, 0], 0, gT * (1 - open));
    const pT = (GT - OX) * seg(q, 0.05, 0.9);
    put(gate, GATE, OX, OX + pT); NOGATE.forEach((n, i) => put(polyOff[i], lap(n), OX, OX + pT * (1 - seg(e, 0.64, 0.88))));
    const r2 = 0.6 * seg(e, 0, 0.14), r2o = r2 * (1 - seg(e, 0.5, 0.62));
    put(res2[0], GATE, GT, GT + r2 * (1 - seg(e, 0.9, 1))); NOGATE.forEach((n, i) => put(res2[i + 1], n, GT, GT + r2o));
    const ex1 = expose(l, 0.2, 0.8, 3.2, ACTIVE, FIELD, NIT + 0.61), ex2 = expose(e, 0.15, 0.5, 4.2, GATE, NOGATE, GT + 0.61);
    M.resistF.color.lerpColors(cRes, cExp, step === IDX.litho ? (l > 0.7 ? 1 : ex1) : (e > 0.42 ? 1 : ex2));

    // implants
    const d = P('ldd'), a = P('sd'), extD = 0.3 * seg(d, 0.15, 0.65);
    const heat = bump(a, 0.6, 0.92, 0.35), anneal = seg(a, 0.62, 0.9), sdD = lerp(0, 0.72, seg(a, 0.08, 0.5)) + 0.1 * anneal;
    [-1, 1].forEach((sgn, i) => { ext[i].shape(lerp(GX, GX - 0.12, anneal), extD, sgn, 0.005); sd[i].shape(lerp(GX + SP, GX + SP - 0.12, anneal), sdD, sgn, 0.009); });
    const gateTop = (x, z) => (Math.abs(x) < GX && z > -GZ ? GT : OX), blocked = (x, z) => !onActive(x, z) || (Math.abs(x) < GX && z > -GZ);
    rain(w, 0.03, 0.72, 0xa855f7, () => 0.05, () => false);
    if (step === IDX.ldd) rain(d, 0.03, 0.72, 0xf59e0b, gateTop, blocked);
    if (step === IDX.sd) rain(a, 0.0, 0.56, 0xf59e0b, finished, (x, z) => blocked(x, z) || gateDist(x, z) < SP);

    // spacers
    const grow = seg(sp, 0, 0.4), back = seg(sp, 0.5, 0.88), flat = SP * grow * (1 - back), wid = Math.max(0.02, SP * grow);
    spacer.mesh.visible = sp > 0.01;
    if (spacer.mesh.visible) spacer.set(`${grow.toFixed(4)}|${back.toFixed(4)}`,
      (x, z) => (gateDist(x, z) === 0 ? GT : OX),
      (x, z) => { const dd = gateDist(x, z), bare = flat < 0.002; if (bare && (dd === 0 || dd > wid + E)) return null; return dd >= wid ? OX + flat : dd === 0 ? GT + flat : OX + flat + (GT - OX) * round(dd, wid); });

    // silicide
    const n = P('silicide'), film = 0.16 * seg(n, 0, 0.25) * (1 - seg(n, 0.75, 0.95)), re = seg(n, 0.4, 0.68);
    nickel.mesh.visible = film > 0.002;
    if (nickel.mesh.visible) nickel.set(film.toFixed(4), finished, (x, z) => finished(x, z) + film);
    const warm = bump(n, 0.36, 0.72, 0.35);
    put(sili[0], [-MX, -GX - SP, -MZ, 0.014], -0.14 * re, 0.06 * re); put(sili[1], [GX + SP, MX, -MZ, 0.014], -0.14 * re, 0.06 * re);
    put(sili[2], [-GX, GX, -GZ - 0.004, 0.014], GT - 0.18 * re, GT + 0.06 * re);
    const glow = Math.max(heat * 0.3, warm * 0.18);
    hot.forEach((m) => { m.emissive.setHex(0xff4a12); m.emissiveIntensity = glow; });

    // glass, contact holes, tungsten
    const c = P('glass'), ho = P('holes'), tu = P('tungsten'), me = P('metal'), on = P('on');
    const gf = 2.55 * seg(c, 0, 0.5), cap = lerp(4.4, ILD, seg(c, 0.6, 0.88));
    glass.mesh.visible = gf > 0.01;
    if (glass.mesh.visible) glass.set(`${gf.toFixed(4)}|${cap.toFixed(4)}`, (x, z) => finished(x, z),
      (x, z) => { const dd = gateDist(x, z), reach = 0.5 + 0.5 * gf, u = clamp(1 - dd / reach); return Math.min(cap, gf + Math.max(finished(x, z), 1.5 * u * u * (3 - 2 * u))); });
    polish(c, 0.53, 0.95, Math.max(ILD, Math.min(cap, 4.05)), c);
    CONTACTS.forEach((k, i) => {
      put(holes[i], [k[0], k[1], k[2], k[3]], lerp(ILD, k[4], seg(ho, 0.08, 0.92)), ILD + 0.005); if (!ho || tu > 0.4) holes[i].visible = false;
      put(plugs[i], [k[0], k[1], k[2], k[3] ? k[3] : 0.004], k[4], lerp(k[4], ILD + 0.004, seg(tu, 0, 0.4)));
    });
    const pT1 = seg(tu, 0.58, 0.85), ov = 0.25 * seg(tu, 0.36, 0.5) * (1 - pT1);
    put(plugOver, ALL, ILD + 0.004, ILD + 0.004 + ov); if (ov > 0) polish(tu, 0.5, 0.92, ILD + ov, tu); else polish(tu, 0.5, 0.92, ILD, tu);

    // metal 1, laid into slots in a second glass layer
    const gl = seg(me, 0, 0.2), sl = seg(me, 0.24, 0.42), cu = seg(me, 0.45, 0.62), pc = seg(me, 0.74, 0.92), cov = 0.22 * seg(me, 0.58, 0.68) * (1 - pc);
    put(glassTop, ALL, ILD + 0.006, lerp(ILD + 0.006, IMD, gl));
    WIRES.forEach((k, i) => {
      put(slots[i], k, lerp(IMD, ILD + 0.01, sl), IMD + 0.005); if (!sl || me > 0.62) slots[i].visible = false;
      put(wires[i], [k[0], k[1], k[2] - 0.004, k[3] ? k[3] : 0.004], ILD + 0.008, lerp(ILD + 0.008, IMD + 0.004, cu));
    });
    put(wireOver, ALL, IMD + 0.004, IMD + 0.004 + cov); polish(me, 0.68, 0.97, IMD + cov, me);

    // switched on
    const o1 = seg(on, 0, 0.2), o2 = seg(on, 0.18, 0.4);
    M.glass.opacity = lerp(0.3, 0.12, o1); M.glass2.opacity = lerp(0.3, 0.12, o1);
    if (o1 > 0) { M.poly.emissive.setHex(0xff3b3b); M.poly.emissiveIntensity = 0.5 * o1; }
    put(channel, [-GX + 0.1, GX - 0.1, -MZ, 0.02], -0.1 * o2, 0); 
    els.visible = on > 0.35; elMat.opacity = seg(on, 0.35, 0.5);
    if (els.visible) { for (let i = 0; i < NE; i++) { path.getPointAt((i / NE + clock * 0.09) % 1, v); o.position.copy(v); o.scale.set(1, 1, 1); o.updateMatrix(); els.setMatrixAt(i, o.matrix); } els.instanceMatrix.needsUpdate = true; }
  }
  return { root, update };
}

// ---------- viewer ----------
function mount(stage, capture) {
  const canvas = stage.querySelector('canvas'), labelsEl = stage.querySelector('.cx-labels');
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: capture });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2)); renderer.toneMapping = THREE.ACESFilmicToneMapping;
  const scene = new THREE.Scene(), pm = new THREE.PMREMGenerator(renderer);
  scene.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture; scene.environmentIntensity = 0.5;
  scene.add(new THREE.HemisphereLight(0xffffff, 0x667788, 0.45));
  const sun = new THREE.DirectionalLight(0xffffff, 1.25); sun.position.set(5, 11, 9); scene.add(sun);
  const camera = new THREE.PerspectiveCamera(32, 1, 0.1, 200), controls = new OrbitControls(camera, canvas);
  const target = new THREE.Vector3(0, 0.15, -Z / 2);
  controls.enableDamping = true; controls.dampingFactor = 0.08; controls.minDistance = 6; controls.maxDistance = 45; controls.autoRotateSpeed = 1.2; controls.enablePan = false;
  const model = buildModel(); scene.add(model.root);
  let step = 0, prog = 1, showLabels = true, dirty = true, labels = [], labelStep = -1;
  controls.addEventListener('change', () => { dirty = true; });

  function camTo(az, el) {
    const w = canvas.clientWidth || 800, h = canvas.clientHeight || 600, vf = THREE.MathUtils.degToRad(camera.fov) / 2, hf = Math.atan(Math.tan(vf) * (w / h));
    const d = Math.max(5.2 / Math.sin(vf), 6.3 / Math.sin(hf));
    camera.position.set(target.x + d * Math.cos(el) * Math.sin(az), target.y + d * Math.sin(el), target.z + d * Math.cos(el) * Math.cos(az));
    controls.target.copy(target); controls.update(); dirty = true;
  }
  function resize() {
    const w = canvas.clientWidth, h = canvas.clientHeight, pr = renderer.getPixelRatio();
    if (w && (canvas.width !== Math.floor(w * pr) || canvas.height !== Math.floor(h * pr))) { renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix(); dirty = true; return true; }
    return false;
  }
  const v = new THREE.Vector3();
  function drawLabels() {
    if (labelStep !== step) {
      labelStep = step; labelsEl.innerHTML = '';
      labels = LABELS[STEPS[step].id].map((l) => { const el = document.createElement('span'); el.className = 'fab-label'; el.textContent = l[0]; labelsEl.appendChild(el); return { el, l }; });
    }
    const w = canvas.clientWidth, h = canvas.clientHeight;
    labels.forEach(({ el, l }) => {
      const show = showLabels && prog >= l[4] && prog <= l[5]; el.style.display = show ? '' : 'none'; if (!show) return;
      v.set(l[1], l[2], l[3]).project(camera); el.style.transform = `translate(${((v.x + 1) / 2) * w}px, ${((1 - v.y) / 2) * h}px)`;
    });
  }
  function draw(clock) { model.update(step, prog, clock); drawLabels(); renderer.render(scene, camera); dirty = false; }
  const VIEW = [0.46, 0.42];
  resize(); camTo(...VIEW);
  return {
    set(s, p) { if (s !== step || p !== prog) { step = s; prog = p; dirty = true; } },
    frame(clock) { const r = resize(); controls.update(); if (dirty || r || (STEPS[step].id === 'on' && prog > 0.35)) draw(clock); },
    still(s, p, az = VIEW[0], el = VIEW[1], clock = 0) { step = s; prog = p; resize(); camTo(az, el); draw(clock); },
    reset() { camTo(...VIEW); }, rotate(on) { controls.autoRotate = on; dirty = true; }, labels(on) { showLabels = on; dirty = true; },
  };
}

// ---------- page controls ----------
function init() {
  const root = document.getElementById('fab'); if (!root) return;
  const t = document.createElement('canvas');
  if (!(t.getContext('webgl2'))) { root.classList.add('cx-nogl'); return; }
  const capture = new URLSearchParams(location.search).has('capture');
  let view; try { view = mount(root.querySelector('.cx-stage'), capture); } catch (err) { root.classList.add('cx-nogl'); return; }
  const $ = (s) => root.querySelector(s), last = STEPS.length - 1, HOLD = 2.8;
  const info = STEPS.map((s) => { const el = document.querySelector(`[data-step="${s.id}"]`); return { el, title: el.querySelector('h4').textContent, line: el.dataset.line, part: el.dataset.part }; });
  const still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  let step = last, prog = 1, playing = false, single = false, hold = 0, clock = 0, speed = 1, poster = true, shown = -2;

  // step list, grouped by the part of the process
  const list = $('.fab-list'); let part = '', ol;
  info.forEach((n, i) => {
    if (n.part !== part) { part = n.part; const h = document.createElement('p'); h.className = 'fab-part'; h.textContent = part; ol = document.createElement('ol'); ol.className = 'cx-list'; list.append(h, ol); }
    const li = document.createElement('li'), b = document.createElement('button'), d = document.createElement('span');
    b.type = 'button'; d.className = 'cx-dot'; d.textContent = i + 1; b.append(d, n.title); b.onclick = () => go(i, still ? 1 : 0, !still, true); li.append(b); ol.append(li); n.btn = b;
    const a = document.createElement('a'); a.href = '#fab'; a.className = 'fab-watch'; a.textContent = 'Watch this step'; a.onclick = (e) => { e.preventDefault(); go(i, still ? 1 : 0, !still, true); root.scrollIntoView({ behavior: still ? 'auto' : 'smooth' }); }; n.el.append(a);
  });

  function go(s, p, play, one) { poster = false; step = clamp(s, 0, last); prog = p; playing = play; single = !!one; hold = 0; paint(); }
  function paint() {
    view.set(step, prog); $('.fab-scrub').value = step + prog;
    $('.fab-scrub').setAttribute('aria-valuetext', `Step ${step + 1} of ${last + 1}: ${info[step].title}`);
    $('[data-act=play]').textContent = playing ? 'Pause' : poster || (step === last && prog >= 1) ? 'Play from the start' : 'Play';
    $('.fab-start').hidden = !poster; $('[data-act=back]').disabled = step === 0; $('[data-act=next]').disabled = !poster && step === last && prog >= 1;
    const key = poster ? -1 : step; if (key === shown) return; shown = key;
    const n = info[step];
    $('.fab-count').textContent = poster ? 'The finished transistor' : `Step ${step + 1} of ${last + 1}`;
    $('.fab-title').textContent = poster ? 'This is what we are going to build' : n.title;
    $('.fab-line').textContent = poster ? 'One transistor, cut open at the front so you can see inside. Press Play to build it from bare silicon.' : n.line;
    info.forEach((m, i) => { m.btn.classList.toggle('is-active', !poster && i === step); if (!poster && i === step) m.btn.setAttribute('aria-current', 'step'); else m.btn.removeAttribute('aria-current'); });
    if (!poster && list.scrollHeight > list.clientHeight) list.scrollTop = n.btn.offsetTop - list.offsetTop - list.clientHeight / 2;
    $('.fab-legend').innerHTML = LEGEND.filter((l) => IDX[l[2]] <= step && step <= IDX[l[3]]).map((l) => `<li><i style="background:#${COL[l[0]].toString(16).padStart(6, '0')}"></i>${l[1]}</li>`).join('');
  }
  const toggle = () => { if (playing) { playing = false; paint(); } else if (poster || (step === last && prog >= 1)) go(0, still ? 1 : 0, true); else { playing = true; single = false; if (prog >= 1) hold = HOLD; paint(); } };
  $('[data-act=play]').onclick = toggle; $('.fab-start').onclick = () => { toggle(); root.scrollIntoView({ behavior: still ? 'auto' : 'smooth' }); };
  $('[data-act=next]').onclick = () => { if (poster) go(0, 1, false); else if (step < last) go(step + 1, still ? 1 : 0, !still, true); else go(last, 1, false); };
  $('[data-act=back]').onclick = () => go(poster ? last - 1 : step - 1, 1, false);
  $('.fab-scrub').max = last + 1;
  $('.fab-scrub').oninput = (e) => { const x = +e.target.value, s = Math.min(last, Math.floor(x)); go(s, x - s, false); };
  $('.fab-speed').onchange = (e) => { speed = +e.target.value; };
  const press = (name, f) => { const b = $(`[data-act=${name}]`); b.onclick = () => { const on = b.getAttribute('aria-pressed') !== 'true'; b.setAttribute('aria-pressed', on); f(on); }; };
  press('rotate', view.rotate); press('labels', view.labels); $('[data-act=reset]').onclick = view.reset;

  window.fabAnimator = { steps: STEPS.map((s) => s.id), still: view.still, go, state: () => ({ step, prog, playing }) };
  const m = IDX[location.hash.replace('#step-', '')]; if (location.hash.startsWith('#step-') && m !== undefined) { poster = false; step = m; prog = 1; }
  paint(); if (capture) return;

  let seen = true, prev = performance.now();
  if ('IntersectionObserver' in window) new IntersectionObserver((e) => { seen = e[0].isIntersecting; }).observe($('.cx-stage'));
  (function tick(now) {
    const dt = clamp((now - prev) / 1000, 0, 0.1); prev = now;
    if (seen) {
      if (!still) clock += dt;
      if (playing) {
        if (prog < 1) { prog = Math.min(1, prog + (dt * speed) / STEPS[step].dur); if (prog >= 1 && (single || step === last)) playing = false; paint(); }
        else { hold += dt * speed; if (hold >= HOLD + (still ? 2 : 0)) { hold = 0; if (step < last) { step++; prog = still ? 1 : 0; } else playing = false; paint(); } }
      }
      view.frame(clock);
    }
    requestAnimationFrame(tick);
  })(prev);
}
if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
