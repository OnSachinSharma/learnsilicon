// LearnSilicon 3D chip explorer. Bundled with esbuild into assets/js/chip-explorer.js.
import * as THREE from 'three';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';

// ---------- materials ----------
const BASE = {
  mold:    { color: 0x1d2024, roughness: 0.75, metalness: 0.0, transparent: true },
  silicon: { color: 0x3a4a63, roughness: 0.35, metalness: 0.35 },
  gold:    { color: 0xd9a845, roughness: 0.3, metalness: 1.0 },
  copper:  { color: 0xc8794a, roughness: 0.35, metalness: 1.0 },
  alu:     { color: 0xb8bec6, roughness: 0.35, metalness: 0.9 },
  attach:  { color: 0xa9adb3, roughness: 0.6, metalness: 0.4 },
  laminate:{ color: 0x2f5d3a, roughness: 0.7, metalness: 0.05 },
  solder:  { color: 0xc9ccd0, roughness: 0.25, metalness: 1.0 },
  seal:    { color: 0x8f98a3, roughness: 0.4, metalness: 0.8 },
  io:      { color: 0x6b5b95, roughness: 0.5, metalness: 0.2 },
  cell:    { color: 0x2a9d8f, roughness: 0.55, metalness: 0.1 },
  sram:    { color: 0x457b9d, roughness: 0.45, metalness: 0.2 },
  pll:     { color: 0xe76f51, roughness: 0.5, metalness: 0.1 },
  clock:   { color: 0xf4a261, roughness: 0.4, metalness: 0.3, emissive: 0x4a2a00 },
  power:   { color: 0xc8794a, roughness: 0.35, metalness: 0.8, transparent: true, opacity: 0.85 },
  psub:    { color: 0x6f7b8a, roughness: 0.8, metalness: 0.0 },
  nwell:   { color: 0x8aa6c1, roughness: 0.8, metalness: 0.0 },
  sti:     { color: 0xdfe7ee, roughness: 0.6, metalness: 0.0 },
  gate:    { color: 0xd94f4f, roughness: 0.5, metalness: 0.1 },
  sd:      { color: 0x5aa469, roughness: 0.6, metalness: 0.0 },
  tungsten:{ color: 0x9aa0a8, roughness: 0.4, metalness: 0.9 },
  passiv:  { color: 0xb9e3f0, roughness: 0.2, metalness: 0.0, transparent: true, opacity: 0.35 },
  leadframe:{ color: 0xc0c5cc, roughness: 0.3, metalness: 1.0 },
  bjt:     { color: 0x9b5de5, roughness: 0.5, metalness: 0.1 },
  devA:    { color: 0x14b8a6, roughness: 0.5, metalness: 0.1 },
  devB:    { color: 0xf59e0b, roughness: 0.5, metalness: 0.1 },
  dummy:   { color: 0x7c8591, roughness: 0.7, metalness: 0.0 },
  poly:    { color: 0xd94f4f, roughness: 0.55, metalness: 0.05 },
  mim:     { color: 0x7fb3d5, roughness: 0.3, metalness: 0.7 },
  guard:   { color: 0x2ec4b6, roughness: 0.4, metalness: 0.3, emissive: 0x05302c },
  pass:    { color: 0x3d5a80, roughness: 0.5, metalness: 0.2 },
  adc:     { color: 0x52b788, roughness: 0.5, metalness: 0.2 },
  logic:   { color: 0x9d8189, roughness: 0.55, metalness: 0.1 },
  fuse:    { color: 0xffd166, roughness: 0.4, metalness: 0.5 },
  activeA: { color: 0x0f766e, roughness: 0.7, metalness: 0.0 },
  m1:      { color: 0x5b8def, roughness: 0.4, metalness: 0.6 },
  m2:      { color: 0xc8794a, roughness: 0.35, metalness: 0.8 },
};
function mat(name, extra = {}) {
  const m = new THREE.MeshStandardMaterial({ ...BASE[name], ...extra });
  m.userData.baseOpacity = m.opacity;
  m.userData.baseTransparent = m.transparent;
  m.userData.baseEmissive = m.emissive.getHex();
  return m;
}

// ---------- geometry helpers ----------
function box(w, h, d, m, x = 0, y = 0, z = 0) {
  const mesh = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m);
  mesh.position.set(x, y + h / 2, z); // y is the bottom face
  return mesh;
}
function frame(w, d, t, h, m, y = 0) { // square ring, outer size w x d, wall t, height h
  const g = new THREE.Group();
  g.add(box(w, h, t, m, 0, y, -d / 2 + t / 2));
  g.add(box(w, h, t, m, 0, y, d / 2 - t / 2));
  g.add(box(t, h, d - 2 * t, m, -w / 2 + t / 2, y, 0));
  g.add(box(t, h, d - 2 * t, m, w / 2 - t / 2, y, 0));
  return g;
}
function instancedBoxes(list, m) { // list of [x,y,z,w,h,d], y = bottom
  const geo = new THREE.BoxGeometry(1, 1, 1);
  const im = new THREE.InstancedMesh(geo, m, list.length);
  const o = new THREE.Object3D();
  list.forEach((b, i) => {
    o.position.set(b[0], b[1] + b[4] / 2, b[2]);
    o.scale.set(b[3], b[4], b[5]);
    o.updateMatrix();
    im.setMatrixAt(i, o.matrix);
  });
  return im;
}
function wire(a, b, lift, r, m) {
  const p0 = new THREE.Vector3(...a), p3 = new THREE.Vector3(...b);
  const p1 = p0.clone().add(new THREE.Vector3(0, lift, 0));
  const p2 = p0.clone().lerp(p3, 0.55).add(new THREE.Vector3(0, lift * 0.75, 0));
  const curve = new THREE.CubicBezierCurve3(p0, p1, p2, p3);
  return new THREE.Mesh(new THREE.TubeGeometry(curve, 24, r, 6, false), m);
}
// Seeded random so every visitor (and every GIF frame) sees the same layout.
function rng(seed) { return () => ((seed = (seed * 16807) % 2147483647) - 1) / 2147483646; }

// ---------- canvas textures (die "photos" for the package views) ----------
function dieTexture(kind) {
  const c = document.createElement('canvas'); c.width = c.height = 512;
  const g = c.getContext('2d');
  g.fillStyle = '#34445c'; g.fillRect(0, 0, 512, 512);
  g.strokeStyle = '#9aa3ad'; g.lineWidth = 6; g.strokeRect(6, 6, 500, 500);
  g.fillStyle = '#c9ced4';
  for (let i = 0; i < 12; i++) {
    const p = 48 + i * 38;
    [[p, 22], [p, 474], [22, p], [474, p]].forEach(([x, y]) => g.fillRect(x - 7, y - 7, 16, 16));
  }
  const blk = (x, y, w, h, col) => { g.fillStyle = col; g.fillRect(x, y, w, h); };
  if (kind === 'digital') {
    const r = rng(7);
    for (let y = 70; y < 300; y += 7) for (let x = 70; x < 440;) { const w = 4 + r() * 14; blk(x, y, w, 5, r() > 0.1 ? '#2a9d8f' : '#21867a'); x += w + 1; }
    blk(70, 310, 170, 130, '#457b9d'); blk(250, 310, 120, 130, '#457b9d'); blk(380, 310, 60, 60, '#e76f51');
  } else {
    blk(300, 70, 140, 300, '#3d5a80'); blk(70, 70, 100, 90, '#9b5de5'); blk(180, 70, 100, 90, '#14b8a6');
    blk(70, 180, 210, 110, '#52b788'); blk(70, 300, 120, 140, '#7fb3d5'); blk(200, 300, 80, 140, '#9d8189');
    blk(300, 390, 140, 50, '#d94f4f');
  }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
  return t;
}

// ---------- text sprites ----------
function letter(ch, color, pos) {
  const c = document.createElement('canvas'); c.width = c.height = 64;
  const g = c.getContext('2d');
  g.fillStyle = '#ffffff'; g.beginPath(); g.arc(32, 32, 28, 0, Math.PI * 2); g.fill();
  g.fillStyle = color; g.font = 'bold 38px Inter, Arial, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(ch, 32, 34);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  const m = new THREE.SpriteMaterial({ map: t, transparent: true, depthTest: false });
  m.userData.baseOpacity = 1; m.userData.baseTransparent = true; m.emissive = new THREE.Color(); m.userData.baseEmissive = 0;
  const sp = new THREE.Sprite(m); sp.scale.set(0.42, 0.42, 1); sp.position.set(...pos); sp.renderOrder = 5;
  return sp;
}

// ---------- scene construction ----------
// Each builder returns { parts:[{id, obj, explode:[x,y,z], anchor:[x,y,z]}], cam:{pos,target} }
function P(id, obj, explode, anchor, sub) { return { id, obj, explode: explode || [0, 0, 0], anchor: anchor || [0, 0.5, 0], sub }; }

function buildDigitalPackage() {
  const parts = [];
  // balls
  const balls = new THREE.Group(); const bm = mat('solder');
  const sg = new THREE.SphereGeometry(0.26, 16, 12);
  for (let i = 0; i < 10; i++) for (let j = 0; j < 10; j++) {
    if (i > 2 && i < 7 && j > 2 && j < 7 && !(i > 3 && i < 6 && j > 3 && j < 6)) continue; // depopulated ring like real BGAs
    const s = new THREE.Mesh(sg, bm); s.position.set(-4.05 + i * 0.9, -0.18, -4.05 + j * 0.9); balls.add(s);
  }
  parts.push(P('d-balls', balls, [0, -1.6, 0], [-4.05, -0.2, 4.05]));
  // substrate with bond fingers
  const sub = new THREE.Group(); sub.add(box(10, 0.4, 10, mat('laminate')));
  const fm = mat('gold'); const fl = [];
  for (let i = 0; i < 12; i++) { const p = -3.3 + i * 0.6; fl.push([p, 0.4, -3.6, 0.22, 0.02, 0.5], [p, 0.4, 3.6, 0.22, 0.02, 0.5], [-3.6, 0.4, p, 0.5, 0.02, 0.22], [3.6, 0.4, p, 0.5, 0.02, 0.22]); }
  sub.add(instancedBoxes(fl, fm));
  parts.push(P('d-substrate', sub, [0, 0, 0], [4.6, 0.4, 4.6]));
  parts.push(P('d-attach', box(4.6, 0.06, 4.6, mat('attach'), 0, 0.4), [0, 0.9, 0], [2.3, 0.46, -2.3]));
  const die = new THREE.Group();
  const dm = [mat('silicon'), mat('silicon'), mat('silicon', { map: dieTexture('digital'), color: 0xffffff }), mat('silicon'), mat('silicon'), mat('silicon')];
  const dmesh = new THREE.Mesh(new THREE.BoxGeometry(4.5, 0.3, 4.5), dm); dmesh.position.y = 0.46 + 0.15; die.add(dmesh);
  parts.push(P('d-die', die, [0, 1.8, 0], [-2.25, 0.76, 2.25]));
  const wires = new THREE.Group(); const wm = mat('gold');
  for (let i = 0; i < 12; i++) {
    const dp = -1.91 + i * 0.347, fp = -3.3 + i * 0.6;
    wires.add(wire([dp, 0.77, -2.07], [fp, 0.41, -3.6], 0.7, 0.025, wm));
    wires.add(wire([dp, 0.77, 2.07], [fp, 0.41, 3.6], 0.7, 0.025, wm));
    wires.add(wire([-2.07, 0.77, dp], [-3.6, 0.41, fp], 0.7, 0.025, wm));
    wires.add(wire([2.07, 0.77, dp], [3.6, 0.41, fp], 0.7, 0.025, wm));
  }
  parts.push(P('d-wires', wires, [0, 3.0, 0], [-3.0, 0.75, -0.6]));
  const mold = box(8.2, 1.3, 8.2, mat('mold', { opacity: 0.9 }), 0, 0.4);
  mold.userData.fadeOnExplode = true;
  parts.push(P('d-mold', mold, [0, 5.0, 0], [-4.1, 1.7, -4.1]));
  return { parts, cam: { pos: [11, 9, 13], target: [0, 1.5, 0] } };
}

function buildDigitalDie() {
  const parts = [];
  const S = 12;
  const base = box(S, 0.3, S, mat('silicon'), 0, -0.3);
  const seal = frame(S, S, 0.18, 0.12, mat('seal'));
  parts.push(P('_base', base));
  parts.push(P('d-seal', seal, [0, 0, 0], [S / 2, 0.12, 2.5]));
  // I/O ring: cell bodies + pads
  const io = new THREE.Group(); const cells = [], pads = [];
  const n = 14, span = S - 1.6, step = span / n;
  for (let i = 0; i < n; i++) {
    const p = -span / 2 + step * (i + 0.5);
    cells.push([p, 0, -S / 2 + 0.95, step * 0.9, 0.14, 1.1], [p, 0, S / 2 - 0.95, step * 0.9, 0.14, 1.1], [-S / 2 + 0.95, 0, p, 1.1, 0.14, step * 0.9], [S / 2 - 0.95, 0, p, 1.1, 0.14, step * 0.9]);
    pads.push([p, 0.14, -S / 2 + 0.75, 0.5, 0.05, 0.5], [p, 0.14, S / 2 - 0.75, 0.5, 0.05, 0.5], [-S / 2 + 0.75, 0.14, p, 0.5, 0.05, 0.5], [S / 2 - 0.75, 0.14, p, 0.5, 0.05, 0.5]);
  }
  [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(([a, b]) => cells.push([a * (S / 2 - 0.95), 0, b * (S / 2 - 0.95), 1.1, 0.14, 1.1]));
  io.add(instancedBoxes(cells, mat('io')), instancedBoxes(pads, mat('alu')));
  parts.push(P('d-io', io, [0, 0, 0], [S / 2 - 0.9, 0.2, -1.2]));
  // standard-cell core: rows of random-width cells
  const r = rng(11), cl = [];
  const x0 = -4.2, x1 = 4.2, z0 = -4.2, z1 = 0.6;
  for (let z = z0; z < z1; z += 0.2) for (let x = x0; x < x1;) {
    const w = 0.06 + r() * 0.3; if (r() > 0.12) cl.push([x + w / 2, 0, z + 0.09, w - 0.02, 0.05 + r() * 0.05, 0.17]); x += w;
  }
  const core = new THREE.Group(); core.add(instancedBoxes(cl, mat('cell')));
  parts.push(P('d-core', core, [0, 0, 0], [-2.5, 0.15, -2]));
  const sram = new THREE.Group(); const sm = mat('sram');
  [[-2.9, 2.6], [0.1, 2.6]].forEach(([x, z]) => {
    sram.add(box(2.6, 0.2, 2.8, sm, x, 0, z));
    const bits = []; for (let i = 0; i < 10; i++) for (let j = 0; j < 8; j++) bits.push([x - 0.9 + i * 0.2, 0.2, z - 0.7 + j * 0.2, 0.13, 0.03, 0.13]);
    sram.add(instancedBoxes(bits, mat('alu')));
  });
  parts.push(P('d-sram', sram, [0, 0, 0], [-2.9, 0.3, 2.6]));
  const pll = new THREE.Group();
  pll.add(box(1.6, 0.18, 1.6, mat('pll'), 3.1, 0, 2.4));
  pll.add(frame(2.0, 2.0, 0.1, 0.1, mat('guard')).translateX(3.1).translateZ(2.4));
  parts.push(P('d-pll', pll, [0, 0, 0], [3.1, 0.25, 2.4]));
  // clock H-tree, lifted
  const cts = new THREE.Group(); const cm = mat('clock'); const ch = 0.04;
  const seg = (ax, az, bx, bz) => { const m = box(Math.abs(bx - ax) + ch, ch, Math.abs(bz - az) + ch, cm, (ax + bx) / 2, 0, (az + bz) / 2); return m; };
  function H(cx, cz, s, lvl) {
    if (!lvl) { const b = box(0.12, 0.1, 0.12, cm, cx, -0.03, cz); cts.add(b); return; }
    cts.add(seg(cx - s, cz, cx + s, cz), seg(cx - s, cz - s / 1.4, cx - s, cz + s / 1.4), seg(cx + s, cz - s / 1.4, cx + s, cz + s / 1.4));
    [[-s, -s / 1.4], [-s, s / 1.4], [s, -s / 1.4], [s, s / 1.4]].forEach(([dx, dz]) => H(cx + dx, cz + dz, s / 2, lvl - 1));
  }
  H(0, -1.8, 2.0, 3);
  cts.add(seg(3.1, 2.4, 3.1, 0.3), seg(3.1, 0.3, 0, 0.3), seg(0, 0.3, 0, -1.8)); // feed from PLL
  cts.position.y = 0.25;
  parts.push(P('d-cts', cts, [0, 2.6, 0], [0, 0.3, -1.8]));
  // power grid straps
  const pg = new THREE.Group(); const pm = mat('power'); const pl = [];
  for (let i = -4; i <= 4; i++) { pl.push([i * 1.15, 0, 0, 0.16, 0.06, S - 2.6], [0, 0.06, i * 1.15, S - 2.6, 0.06, 0.16]); }
  pg.add(instancedBoxes(pl, pm)); pg.position.y = 0.3;
  parts.push(P('d-pg', pg, [0, 1.3, 0], [4.6, 0.4, -4.6]));
  return { parts, cam: { pos: [10, 12, 13], target: [0, 0.6, 0], zoom: 0.75 } };
}

function buildDigitalStack() {
  const parts = [];
  const W = 8, D = 4;
  const sub = new THREE.Group();
  sub.add(box(W, 1.2, D, mat('psub'), 0, -1.2));
  sub.add(box(3.4, 0.606, D - 0.02, mat('nwell'), 2.0, -0.6));
  sub.add(instancedBoxes([[-3.7, -0.35, 0, 0.6, 0.362, D - 0.04], [0.1, -0.35, 0, 0.6, 0.362, D - 0.04], [3.7, -0.35, 0, 0.6, 0.362, D - 0.04]], mat('sti')));
  parts.push(P('d-sub', sub, [0, -1.0, 0], [-3, -0.6, D / 2]));
  const fet = new THREE.Group(); const sd = [], gt = [];
  [-2.6, -1.0, 1.2, 2.8].forEach((x) => {
    sd.push([x - 0.55, -0.12, 0, 0.5, 0.12, 2.2], [x + 0.55, -0.12, 0, 0.5, 0.12, 2.2]);
    gt.push([x, 0, 0, 0.32, 0.4, 2.6]);
  });
  fet.add(instancedBoxes(sd, mat('sd')), instancedBoxes(gt, mat('gate')));
  parts.push(P('d-fet', fet, [0, 0, 0], [-2.6, 0.45, 1.3]));
  const con = []; [-2.6, -1.0, 1.2, 2.8].forEach((x) => { con.push([x - 0.55, 0, -0.5, 0.18, 0.75, 0.18], [x + 0.55, 0, 0.5, 0.18, 0.75, 0.18]); });
  parts.push(P('d-contact', instancedBoxes(con, mat('tungsten')), [0, 0.4, 0], [2.8 + 0.55, 0.75, 0.5]));
  // metals and vias; y positions in the assembled stack
  const layers = [];
  const low = new THREE.Group(); const cu = mat('copper');
  const m1 = []; for (let i = -3; i <= 3; i++) m1.push([i * 1.0, 0.75, 0, 0.3, 0.2, D * 0.9]);
  const m2 = []; for (let i = -3; i <= 3; i++) m2.push([0, 1.2, i * 0.55, W * 0.9, 0.2, 0.25]);
  const m3 = []; for (let i = -3; i <= 3; i++) m3.push([i * 1.0 + 0.5, 1.65, 0, 0.3, 0.2, D * 0.9]);
  low.add(instancedBoxes([...m1, ...m2, ...m3], cu));
  parts.push(P('d-lowmetal', low, [0, 1.0, 0], [-3.5, 1.85, 1.8]));
  const vias = new THREE.Group(); const vm = mat('tungsten', { color: 0xe0b070 });
  const lvl = (list, ex) => { const im = instancedBoxes(list, vm); im.userData.ex = ex; vias.add(im); };
  const v1 = [], v2 = [];
  for (let i = -2; i <= 2; i++) { v1.push([i * 1.0, 0.95, (i % 2) * 0.55, 0.16, 0.25, 0.16]); v2.push([i * 1.0 + 0.5, 1.4, ((i + 1) % 2) * 0.55, 0.16, 0.25, 0.16]); }
  lvl(v1, 1.0); lvl(v2, 1.0);
  lvl([[-1.5, 1.85, 0, 0.16, 0.25, 0.16], [1.5, 1.85, 0, 0.16, 0.25, 0.16]], 1.5);
  lvl([[-1.5, 2.85, 0, 0.3, 0.45, 0.3], [1.5, 2.85, 0, 0.3, 0.45, 0.3]], 2.5);
  lvl([[-2, 4.6, 0, 0.5, 0.6, 0.5], [2, 4.6, 0, 0.5, 0.6, 0.5]], 3.5);
  parts.push(P('d-vias', vias, [0, 0, 0], [1.5, 2.1, 0], true));
  const mid = []; mid.push([0, 2.1, 0, W * 0.9, 0.35, 0.6], [0, 2.1, -1.3, W * 0.9, 0.35, 0.6], [0, 2.1, 1.3, W * 0.9, 0.35, 0.6]);
  for (let i = -2; i <= 2; i++) mid.push([i * 1.5, 2.45, 0, 0.6, 0.4, D * 0.9]);
  parts.push(P('d-midmetal', instancedBoxes(mid, mat('copper')), [0, 2.0, 0], [-3.2, 2.85, 1.6]));
  const top = []; top.push([-2, 3.3, 0, 2.6, 1.3, D * 0.9], [2, 3.3, 0, 2.6, 1.3, D * 0.9]);
  parts.push(P('d-topmetal', instancedBoxes(top, mat('copper')), [0, 3.0, 0], [-3.3, 4.6, 1.8]));
  const pas = new THREE.Group();
  pas.add(box(2.2, 0.2, 2.2, mat('alu'), 2, 5.2, 0));
  const pv = mat('passiv');
  // passivation with an opening over the pad (pad spans x 0.9..3.1, z -1.1..1.1)
  pas.add(box(4.9, 0.35, D, pv, -1.55, 5.2), box(0.9, 0.35, D, pv, 3.55, 5.2),
    box(2.2, 0.35, 0.9, pv, 2, 5.2, -1.55), box(2.2, 0.35, 0.9, pv, 2, 5.2, 1.55));
  parts.push(P('d-passiv', pas, [0, 4.0, 0], [2, 5.45, 0]));
  return { parts, cam: { pos: [9, 7, 12], target: [0, 2.5, 0] }, explodeMax: 1 };
}

function buildAnalogPackage() {
  const parts = [];
  const leads = new THREE.Group(); const lm = mat('leadframe'); const ll = [];
  for (let i = 0; i < 8; i++) { const p = -2.8 + i * 0.8; ll.push([p, 0, -3.3, 0.38, 0.2, 0.8], [p, 0, 3.3, 0.38, 0.2, 0.8], [-3.3, 0, p, 0.8, 0.2, 0.38], [3.3, 0, p, 0.8, 0.2, 0.38]); }
  leads.add(instancedBoxes(ll, lm));
  parts.push(P('a-leads', leads, [0, -0.4, 0], [3.3, 0.2, 2.8]));
  parts.push(P('a-epad', box(4.4, 0.2, 4.4, mat('leadframe', { color: 0xd8dce1 })), [0, -1.2, 0], [-2.2, 0.1, 2.2]));
  const die = new THREE.Group();
  const dm = [mat('silicon'), mat('silicon'), mat('silicon', { map: dieTexture('analog'), color: 0xffffff }), mat('silicon'), mat('silicon'), mat('silicon')];
  const dmesh = new THREE.Mesh(new THREE.BoxGeometry(3.6, 0.3, 3.6), dm); dmesh.position.y = 0.2 + 0.03 + 0.15; die.add(dmesh);
  parts.push(P('a-die', die, [0, 1.2, 0], [-1.8, 0.53, 1.8]));
  const wires = new THREE.Group(); const wm = mat('copper');
  const top = 0.54;
  for (let i = 0; i < 8; i++) {
    const p = -2.8 + i * 0.8, dp = -1.4 + i * 0.4;
    const dbl = (i === 6 || i === 7); // high-current pins get two wires
    const sides = [[[dp, top, -1.65], [p, 0.2, -3.0]], [[dp, top, 1.65], [p, 0.2, 3.0]], [[-1.65, top, dp], [-3.0, 0.2, p]], [[1.65, top, dp], [3.0, 0.2, p]]];
    sides.forEach(([a, b], s) => {
      wires.add(wire(a, b, 0.55, 0.022, wm));
      if (dbl && s === 3) { wires.add(wire([a[0], a[1], a[2] - 0.12], [b[0], b[1], b[2] - 0.12], 0.6, 0.022, wm)); }
    });
  }
  parts.push(P('a-wires', wires, [0, 2.2, 0], [2.2, 0.6, -2.2]));
  const mold = box(7.4, 0.9, 7.4, mat('mold', { opacity: 0.9 }), 0, 0.05);
  mold.userData.fadeOnExplode = true;
  parts.push(P('a-mold', mold, [0, 3.6, 0], [-3.7, 0.95, -3.7]));
  return { parts, cam: { pos: [8.5, 7.5, 10], target: [0, 1.0, 0] } };
}

function buildAnalogDie() {
  const parts = [];
  const S = 12;
  parts.push(P('_base', box(S, 0.3, S, mat('silicon'), 0, -0.3)));
  const seal = frame(S, S, 0.18, 0.12, mat('seal'));
  parts.push(P('a-seal', seal, [0, 0, 0], [S / 2, 0.12, 1.5]));
  // pads with ESD clamps
  const pads = new THREE.Group(); const pl = [], el = [];
  for (let i = 0; i < 9; i++) {
    const p = -4.6 + i * 1.15;
    [[p, -S / 2 + 0.75], [p, S / 2 - 0.75], [-S / 2 + 0.75, p], [S / 2 - 0.75, p]].forEach(([x, z]) => { pl.push([x, 0, z, 0.6, 0.08, 0.6]); });
    el.push([p, 0, -S / 2 + 1.35, 0.55, 0.12, 0.35], [p, 0, S / 2 - 1.35, 0.55, 0.12, 0.35], [-S / 2 + 1.35, 0, p, 0.35, 0.12, 0.55], [S / 2 - 1.35, 0, p, 0.35, 0.12, 0.55]);
  }
  pads.add(instancedBoxes(pl, mat('alu')), instancedBoxes(el, mat('io')));
  parts.push(P('a-pads', pads, [0, 0, 0], [-1.15, 0.1, S / 2 - 0.75]));
  // LDO pass device: big finger array (right side), near VIN/VOUT pads
  const ldo = new THREE.Group(); const fl = [];
  ldo.add(box(3.2, 0.06, 6.0, mat('activeA'), 3.0, 0, -1.0));
  for (let i = 0; i < 30; i++) fl.push([1.55 + i * 0.1, 0.06, -1.0, 0.04, 0.08, 5.7]);
  ldo.add(instancedBoxes(fl, mat('poly')));
  ldo.add(box(2.6, 0.08, 0.5, mat('pass'), 3.0, 0, 2.6)); // error amplifier of the regulator
  ldo.add(frame(3.6, 6.4, 0.12, 0.1, mat('guard')).translateX(3.0).translateZ(-1.0));
  parts.push(P('a-ldo', ldo, [0, 0, 0], [3.0, 0.25, -1.0]));
  // bandgap: 3x3 BJT array, centre = unit 1
  const bgr = new THREE.Group();
  bgr.add(box(2.4, 0.05, 2.4, mat('psub'), -3.4, 0, -3.2));
  const bl = []; const bc = [];
  for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++) (i || j ? bl : bc).push([-3.4 + i * 0.7, 0.05, -3.2 + j * 0.7, 0.5, 0.12, 0.5]);
  bgr.add(instancedBoxes(bl, mat('bjt')), instancedBoxes(bc, mat('devB')));
  parts.push(P('a-bgr', bgr, [0, 0, 0], [-4.4, 0.25, -3.9]));
  // guard rings around bandgap and op-amp
  const gr = new THREE.Group(); const gm = mat('guard');
  gr.add(frame(2.9, 2.9, 0.12, 0.14, gm).translateX(-3.4).translateZ(-3.2));
  gr.add(frame(2.6, 2.9, 0.12, 0.14, gm).translateX(-0.6).translateZ(-3.2));
  parts.push(P('a-gr', gr, [0, 0.9, 0], [-2.0, 0.2, -1.75]));
  // op-amp: diff pair ABBA + load
  const oa = new THREE.Group();
  oa.add(box(2.2, 0.05, 2.4, mat('psub'), -0.6, 0, -3.2));
  const al = [], blst = []; ['A', 'B', 'B', 'A'].forEach((t, i) => (t === 'A' ? al : blst).push([-1.35 + i * 0.5, 0.05, -3.7, 0.38, 0.12, 0.8]));
  ['B', 'A', 'A', 'B'].forEach((t, i) => (t === 'A' ? al : blst).push([-1.35 + i * 0.5, 0.05, -2.75, 0.38, 0.12, 0.8]));
  oa.add(instancedBoxes(al, mat('devA')), instancedBoxes(blst, mat('devB')));
  parts.push(P('a-opamp', oa, [0, 0, 0], [0.3, 0.25, -4.2]));
  // current mirrors
  const mir = []; for (let i = 0; i < 6; i++) mir.push([-4.2 + i * 0.32, 0, -1.3, 0.22, 0.12, 0.9]);
  parts.push(P('a-mirror', instancedBoxes(mir, mat('devA', { color: 0x0e9f8f })), [0, 0, 0], [-4.2, 0.2, -0.9]));
  // ADC: capacitor DAC grid + comparator + logic
  const adc = new THREE.Group(); const cl = [];
  for (let i = 0; i < 8; i++) for (let j = 0; j < 5; j++) cl.push([-2.0 + i * 0.32, 0, -0.1 + j * 0.32, 0.24, 0.1, 0.24]);
  adc.add(instancedBoxes(cl, mat('mim')));
  adc.add(box(0.8, 0.14, 0.8, mat('adc'), 0.9, 0, 0.5));
  parts.push(P('a-adc', adc, [0, 0, 0], [0.9, 0.2, 0.5]));
  // precision resistors: poly strips with dummies at the ends
  const res = new THREE.Group(); const rl = [], dl = [];
  for (let i = 0; i < 10; i++) (i === 0 || i === 9 ? dl : rl).push([-4.4 + i * 0.22, 0, 2.4, 0.12, 0.06, 1.8]);
  res.add(instancedBoxes(rl, mat('poly')), instancedBoxes(dl, mat('dummy')));
  parts.push(P('a-res', res, [0, 0, 0], [-3.4, 0.15, 2.4]));
  // MIM capacitors: two plates, the top one lifted slightly
  const cap = new THREE.Group();
  cap.add(box(1.8, 0.06, 1.8, mat('mim', { color: 0x5a8fb5 }), -1.3, 0, 2.6));
  cap.add(box(1.6, 0.06, 1.6, mat('mim'), -1.3, 0.12, 2.6));
  parts.push(P('a-cap', cap, [0, 0.6, 0], [-1.3, 0.25, 2.6]));
  // digital control on its own corner
  const dig = new THREE.Group(); const r = rng(3), dg = [];
  for (let z = 1.6; z < 3.6; z += 0.2) for (let x = 0.0; x < 1.4;) { const w = 0.06 + r() * 0.2; dg.push([x + w / 2, 0, z, w - 0.02, 0.06, 0.17]); x += w; }
  dig.add(instancedBoxes(dg, mat('logic')));
  parts.push(P('a-dig', dig, [0, 0, 0], [0.7, 0.15, 2.6]));
  // trim fuses
  const tl = []; for (let i = 0; i < 8; i++) tl.push([2.0 + i * 0.25, 0, 3.6, 0.08, 0.05, 0.6]);
  parts.push(P('a-trim', instancedBoxes(tl, mat('fuse')), [0, 0, 0], [2.9, 0.1, 3.6]));
  return { parts, cam: { pos: [9, 12, 13], target: [0, 0.3, 0], zoom: 0.72 } };
}

function buildMatchedPair() {
  const parts = [];
  parts.push(P('_base', box(9, 0.3, 6, mat('silicon'), 0, -0.3)));
  const base = new THREE.Group();
  // two rows: D A B B A D / D B A A B D
  const rows = [['D', 'A', 'B', 'B', 'A', 'D'], ['D', 'B', 'A', 'A', 'B', 'D']];
  const A = [], B = [], Dm = [], act = [];
  rows.forEach((row, r) => row.forEach((t, i) => {
    const x = -3.0 + i * 1.2, z = r ? 1.1 : -1.1;
    act.push([x, 0, z, 1.0, 0.06, 1.3]);
    const g = [x - 0.15, 0.06, z, 0.18, 0.22, 1.5]; const g2 = [x + 0.25, 0.06, z, 0.18, 0.22, 1.5];
    (t === 'A' ? A : t === 'B' ? B : Dm).push(g, g2);
  }));
  base.add(instancedBoxes(act, mat('activeA', { color: 0x1f3b37 })));
  const letters = { A: [], B: [], D: [] };
  rows.forEach((row, r) => row.forEach((t, i) => letters[t].push([-3.0 + i * 1.2 + 0.05, 1.05, r ? 1.1 : -1.1])));
  const cc = new THREE.Group(); cc.add(base, instancedBoxes(A, mat('devA')), instancedBoxes(B, mat('devB')));
  letters.A.forEach((q) => cc.add(letter('A', '#0f766e', q))); letters.B.forEach((q) => cc.add(letter('B', '#b45309', q)));
  const dumGroup = new THREE.Group(); dumGroup.add(instancedBoxes(Dm, mat('dummy'))); letters.D.forEach((q) => dumGroup.add(letter('D', '#4b5563', q)));
  parts.push(P('a-cc', cc, [0, 0, 0], [-0.6, 0.35, -1.0]));
  parts.push(P('a-dummy', dumGroup, [0, 0.8, 0], [-3.0, 0.3, 1.0]));
  // symmetric routing: A net (teal) and B net (amber) mirrored
  const route = new THREE.Group(); const ra = mat('m1', { color: 0x14b8a6 }), rb = mat('m1', { color: 0xf59e0b });
  route.add(box(7.4, 0.08, 0.18, ra, 0, 0.7, -2.15), box(7.4, 0.08, 0.18, rb, 0, 0.7, 2.15));
  route.add(box(7.4, 0.08, 0.14, rb, 0, 0.7, -0.12), box(7.4, 0.08, 0.14, ra, 0, 0.7, 0.12));
  const vl = []; [-1.8, -0.6, 0.6, 1.8].forEach((x) => { vl.push([x, 0.28, -1.75, 0.1, 0.42, 0.1], [x, 0.28, 1.75, 0.1, 0.42, 0.1]); });
  route.add(instancedBoxes(vl, mat('tungsten')));
  parts.push(P('a-route', route, [0, 1.8, 0], [3.7, 0.78, 2.15]));
  parts.push(P('a-gr2', frame(8.4, 5.4, 0.25, 0.16, mat('guard')), [0, 0, 0], [-4.2, 0.16, -2.7]));
  return { parts, cam: { pos: [6.5, 8.5, 9], target: [0, 0.4, 0], zoom: 0.8 } };
}

const CHIPS = {
  digital: { label: 'Digital chip', views: [
    { id: 'package', label: 'Package', build: buildDigitalPackage },
    { id: 'floorplan', label: 'Die floorplan', build: buildDigitalDie },
    { id: 'stack', label: 'Metal stack', build: buildDigitalStack } ] },
  analog: { label: 'Analog chip', views: [
    { id: 'package', label: 'Package', build: buildAnalogPackage },
    { id: 'floorplan', label: 'Die floorplan', build: buildAnalogDie },
    { id: 'match', label: 'Matched pair', build: buildMatchedPair } ] },
};

// ---------- viewer ----------
export function mount(root, opts = {}) {
  const canvas = root.querySelector('canvas');
  const labelsEl = root.querySelector('.cx-labels');
  const partInfo = {};
  document.querySelectorAll('.cx-part[data-part]').forEach((s) => {
    const h = s.querySelector('h4');
    partInfo[s.dataset.part] = { title: h ? h.textContent : s.dataset.part, short: s.dataset.short || '', html: s.innerHTML.replace(/<h4>[\s\S]*?<\/h4>/, '') };
  });

  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: !!opts.capture });
  renderer.setPixelRatio(opts.capture ? 1 : Math.min(window.devicePixelRatio, 2));
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  const scene = new THREE.Scene();
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
  scene.add(new THREE.HemisphereLight(0xffffff, 0x445566, 0.6));
  const sun = new THREE.DirectionalLight(0xffffff, 1.4); sun.position.set(6, 12, 8); scene.add(sun);
  const camera = new THREE.PerspectiveCamera(35, 1, 0.1, 200);
  const controls = new OrbitControls(camera, canvas);
  controls.enableDamping = true; controls.dampingFactor = 0.08; controls.minDistance = 4; controls.maxDistance = 45;
  controls.autoRotateSpeed = 0.8;

  let current = null, explode = 0, explodeTarget = 0, selected = null, showLabels = true;
  const ray = new THREE.Raycaster(), ptr = new THREE.Vector2();
  const listeners = { select: [], view: [] };

  function clear() {
    if (!current) return;
    scene.remove(current.group);
    current.group.traverse((o) => { if (o.geometry) o.geometry.dispose(); if (o.material) [].concat(o.material).forEach((m) => { if (m.map) m.map.dispose(); m.dispose(); }); });
    labelsEl.innerHTML = '';
  }
  function load(chip, viewId) {
    clear();
    const view = CHIPS[chip].views.find((v) => v.id === viewId) || CHIPS[chip].views[0];
    const built = view.build();
    const group = new THREE.Group();
    let num = 0;
    built.parts.forEach((p) => {
      p.base = p.obj.position.clone();
      p.obj.traverse((o) => { o.userData.partId = p.id; });
      group.add(p.obj);
      if (p.id[0] === '_') return;
      p.num = ++num;
      const el = document.createElement('button');
      el.type = 'button'; el.className = 'cx-label'; el.dataset.part = p.id;
      el.innerHTML = `<span class="cx-dot">${p.num}</span><span class="cx-ltext">${(partInfo[p.id] || {}).title || p.id}</span>`;
      el.addEventListener('click', (e) => { e.stopPropagation(); select(p.id); });
      labelsEl.appendChild(el); p.label = el;
    });
    scene.add(group);
    current = { chip, view: view.id, group, parts: built.parts, cam: built.cam };
    const e0 = explode; explode = 1; layout(true); group.updateMatrixWorld(true);
    const bb = new THREE.Box3().setFromObject(group); explode = 0; layout(true); group.updateMatrixWorld(true);
    bb.union(new THREE.Box3().setFromObject(group)); explode = e0;
    const sph = bb.getBoundingSphere(new THREE.Sphere());
    current.fit = { center: sph.center.clone(), r: sph.radius };
    resetCamera();
    selected = null; applyHighlight();
    listeners.view.forEach((f) => f(chip, view.id, built.parts.filter((p) => p.label).map((p) => ({ id: p.id, num: p.num, ...(partInfo[p.id] || {}) }))));
  }
  function fitDistance() {
    const w = canvas.clientWidth || 800, h = canvas.clientHeight || 600;
    const vf = THREE.MathUtils.degToRad(camera.fov) / 2, hf = Math.atan(Math.tan(vf) * (w / h));
    return (current.fit.r * (opts.zoom || current.cam.zoom || 0.92)) / Math.sin(Math.min(vf, hf));
  }
  function camPos(angle) {
    const c = current.fit.center, dir = new THREE.Vector3(...current.cam.pos).sub(new THREE.Vector3(...current.cam.target)).normalize();
    dir.applyAxisAngle(new THREE.Vector3(0, 1, 0), -angle);
    return c.clone().add(dir.multiplyScalar(fitDistance()));
  }
  function resetCamera() {
    resize(); camera.position.copy(camPos(0)); controls.target.copy(current.fit.center); controls.update();
  }
  function applyHighlight() {
    current.parts.forEach((p) => {
      const on = !selected || p.id === selected;
      p.obj.traverse((o) => {
        if (!o.material) return;
        [].concat(o.material).forEach((m) => {
          let op = m.userData.baseOpacity;
          if (o.userData.fadeOnExplode || p.obj.userData.fadeOnExplode) op = THREE.MathUtils.lerp(op, 0.5, Math.min(1, explode * 1.5));
          if (!on) op = Math.min(op, 0.16);
          const tr = m.userData.baseTransparent || op < 1; if (tr !== m.transparent) { m.transparent = tr; m.needsUpdate = true; } m.opacity = op; m.depthWrite = op > 0.5;
          m.emissive.setHex(selected && p.id === selected ? 0x0b5f57 : m.userData.baseEmissive);
        });
      });
      if (!p.label) return;
      p.label.classList.toggle('is-active', p.id === selected);
      p.label.classList.toggle('is-dim', !!selected && p.id !== selected);
    });
  }
  function select(id) {
    selected = selected === id ? null : id;
    applyHighlight();
    listeners.select.forEach((f) => f(selected, selected && partInfo[selected]));
  }
  canvas.addEventListener('pointerdown', (e) => { ptr.downX = e.clientX; ptr.downY = e.clientY; });
  canvas.addEventListener('pointerup', (e) => {
    if (Math.hypot(e.clientX - ptr.downX, e.clientY - ptr.downY) > 5) return; // it was a drag
    const r = canvas.getBoundingClientRect();
    ptr.set(((e.clientX - r.left) / r.width) * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1);
    ray.setFromCamera(ptr, camera);
    const hits = ray.intersectObjects(current.group.children, true).filter((h) => {
      const m = [].concat(h.object.material)[0]; return m.opacity > 0.3;
    });
    const hit = hits.find((h) => h.object.userData.partId[0] !== '_');
    select(hit ? hit.object.userData.partId : selected);
  });

  const v = new THREE.Vector3();
  function layout(posOnly) {
    current.parts.forEach((p) => {
      p.obj.position.set(p.base.x + p.explode[0] * explode, p.base.y + p.explode[1] * explode, p.base.z + p.explode[2] * explode);
      if (p.sub) p.obj.children.forEach((c) => { c.position.y = (c.userData.ex || 0) * explode; });
    });
    if (posOnly) return;
    const w = canvas.clientWidth, h = canvas.clientHeight;
    current.parts.forEach((p) => {
      if (!p.label) return;
      v.set(...p.anchor).add(p.obj.position).sub(p.base); if (p.sub) v.y += 1.5 * explode;
      v.project(camera);
      const vis = showLabels && v.z < 1;
      p.label.style.display = vis ? '' : 'none';
      if (vis) p.label.style.transform = `translate(${((v.x + 1) / 2) * w}px, ${((1 - v.y) / 2) * h}px)`;
    });
  }
  function resize() {
    const w = canvas.clientWidth, h = canvas.clientHeight;
    if (canvas.width !== Math.floor(w * renderer.getPixelRatio()) || canvas.height !== Math.floor(h * renderer.getPixelRatio())) {
      renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix();
    }
  }
  let last = performance.now(), wasExplode = -1;
  function tick(now) {
    const dt = Math.min(0.05, (now - last) / 1000); last = now;
    if (Math.abs(explodeTarget - explode) > 1e-3) explode += (explodeTarget - explode) * Math.min(1, dt * 5); else explode = explodeTarget;
    if (explode !== wasExplode) { applyHighlight(); wasExplode = explode; (listeners.explode || []).forEach((f) => f(explode)); }
    resize(); controls.update(); layout(); renderer.render(scene, camera);
    if (!opts.capture) requestAnimationFrame(tick);
  }

  const api = {
    chips: CHIPS, load, select, resetCamera,
    setExplode(t, instant) { explodeTarget = t; if (instant) explode = t; },
    getExplode: () => explodeTarget,
    setAutoRotate(on) { controls.autoRotate = on; },
    setLabels(on) { showLabels = on; },
    on(evt, f) { (listeners[evt] = listeners[evt] || []).push(f); },
    // capture mode: deterministic frame rendering for GIF/MP4 export
    frame(explodeT, angle, sel) {
      explode = explodeTarget = explodeT;
      if (sel !== undefined && sel !== selected) { selected = sel; }
      applyHighlight();
      resize(); camera.position.copy(camPos(angle)); controls.target.copy(current.fit.center); camera.lookAt(current.fit.center);
      const w = canvas.clientWidth, h = canvas.clientHeight; camera.setViewOffset(w, h, 0, h * (opts.shiftY || 0), w, h);
      layout(); renderer.render(scene, camera);
    },
    parts: () => current.parts.filter((p) => p.label).map((p) => ({ id: p.id, num: p.num, ...(partInfo[p.id] || {}) })),
  };
  if (!opts.capture) requestAnimationFrame(tick);
  return api;
}

// ---------- page UI ----------
function initPage() {
  const root = document.getElementById('chip-explorer');
  if (!root) return;
  const test = document.createElement('canvas');
  if (!(test.getContext('webgl2') || test.getContext('webgl'))) { root.classList.add('cx-nogl'); return; }
  const capture = new URLSearchParams(location.search).has('capture');
  const app = mount(root, capture ? { capture, zoom: 1.08, shiftY: 0.035 } : {});
  window.chipExplorer = app;
  if (capture) { root.classList.add('cx-capture'); return; }

  const tabs = root.querySelector('.cx-chips'), views = root.querySelector('.cx-views');
  const list = root.querySelector('.cx-list'), detail = root.querySelector('.cx-detail');
  const slider = root.querySelector('.cx-explode'), btnExplode = root.querySelector('[data-act=explode]');
  let chip = 'digital', view = 'package';

  function renderViews() {
    views.innerHTML = '';
    CHIPS[chip].views.forEach((v) => {
      const b = document.createElement('button'); b.type = 'button'; b.textContent = v.label;
      b.setAttribute('aria-pressed', v.id === view); b.onclick = () => go(chip, v.id); views.appendChild(b);
    });
    tabs.querySelectorAll('button').forEach((b) => b.setAttribute('aria-pressed', b.dataset.chip === chip));
  }
  function go(c, v, sel) {
    chip = c; view = v; renderViews(); app.load(c, v);
    app.setExplode(0, true); slider.value = 0;
    if (sel) app.select(sel);
    history.replaceState(null, '', `#${c}-${v}${sel ? '/' + sel : ''}`);
  }
  tabs.querySelectorAll('button').forEach((b) => (b.onclick = () => go(b.dataset.chip, CHIPS[b.dataset.chip].views[0].id)));

  app.on('view', (c, v, parts) => {
    list.innerHTML = '';
    parts.forEach((p) => {
      const li = document.createElement('li');
      li.innerHTML = `<button type="button" data-part="${p.id}"><span class="cx-dot">${p.num}</span>${p.title}</button>`;
      li.firstChild.onclick = () => app.select(p.id);
      list.appendChild(li);
    });
    showDetail(null);
  });
  function showDetail(id, info) {
    list.querySelectorAll('button').forEach((b) => b.classList.toggle('is-active', b.dataset.part === id));
    if (!id) { detail.innerHTML = '<p class="cx-tip">Click any part in the model, a numbered label, or a name above to read what it does. Drag to rotate, scroll or pinch to zoom, and use <b>Explode</b> to pull the layers apart.</p>'; return; }
    detail.innerHTML = `<h3>${info.title}</h3>${info.html}`;
    const panel = detail.parentElement; if (panel.scrollHeight > panel.clientHeight) panel.scrollTop = detail.offsetTop - panel.offsetTop - 8;
    history.replaceState(null, '', `#${chip}-${view}/${id}`);
  }
  app.on('select', showDetail);
  slider.oninput = () => app.setExplode(+slider.value);
  app.on('explode', (t) => { btnExplode.textContent = t > 0.5 ? 'Assemble' : 'Explode'; });
  btnExplode.onclick = () => { const t = app.getExplode() > 0.5 ? 0 : 1; app.setExplode(t); slider.value = t; };
  root.querySelector('[data-act=rotate]').onclick = (e) => { const on = e.currentTarget.getAttribute('aria-pressed') !== 'true'; e.currentTarget.setAttribute('aria-pressed', on); app.setAutoRotate(on); };
  root.querySelector('[data-act=labels]').onclick = (e) => { const on = e.currentTarget.getAttribute('aria-pressed') !== 'true'; e.currentTarget.setAttribute('aria-pressed', on); app.setLabels(on); };
  root.querySelector('[data-act=reset]').onclick = () => app.resetCamera();

  const m = location.hash.match(/^#(digital|analog)-(\w+)(?:\/([\w-]+))?/);
  if (m && CHIPS[m[1]].views.some((v) => v.id === m[2])) go(m[1], m[2], m[3]); else go('digital', 'package');
  // Links in the written guide open the matching part in the viewer.
  document.querySelectorAll('a[data-open]').forEach((a) => a.addEventListener('click', (e) => {
    e.preventDefault(); const [c, v, p] = a.dataset.open.split('/'); go(c, v, p); root.scrollIntoView({ behavior: 'smooth' });
  }));
}
if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', initPage); else initPage();
