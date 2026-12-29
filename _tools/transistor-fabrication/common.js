// Shared parts of the "how it is made" 3D animators: drawing helpers, viewer and page controls.
// Each device (mosfet.js, finfet.js) brings its steps, labels, colours and a buildModel().
// A model is a pure function of (step, progress), so it can be scrubbed both ways.
import * as THREE from 'three';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';

export const indexOf = (steps) => Object.fromEntries(steps.map((s, i) => [s.id, i]));
export const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
export const lerp = (a, b, t) => a + (b - a) * t;
export const seg = (p, a, b) => { const t = clamp((p - a) / (b - a)); return t * t * (3 - 2 * t); };
export const bump = (p, a, b, r = 0.12) => seg(p, a, a + (b - a) * r) * (1 - seg(p, b - (b - a) * r, b)); // up, stay, down
export const lap = ([a, b, c, d]) => [a - 0.004, b + 0.004, c, d - 0.002]; // tiny overlap, so no seam shows between touching blocks
export function rng(seed) { return () => ((seed = (seed * 16807) % 2147483647) - 1) / 2147483646; }

// ---------- mesh helpers ----------
export const UNIT = new THREE.BoxGeometry(1, 1, 1);
export function solid(color, extra) { return new THREE.MeshStandardMaterial({ color, roughness: 0.6, metalness: 0.05, ...extra }); }
export function put(mesh, [x0, x1, z0, z1], y0, y1) { // place a unit box; hidden when it has no height
  mesh.visible = y1 - y0 > 1e-3; if (!mesh.visible) return;
  mesh.scale.set(x1 - x0, y1 - y0, z1 - z0); mesh.position.set((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2);
}
export const clear = (m, op) => { m.transparent = true; m.opacity = op; m.depthWrite = false; return m; };
// A film drawn as a height field, with walls on the four outer sides.
export class Film {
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

// Things that only visit the wafer: photomask with its light, and the polishing pad.
export function visitors(root, X, Z) {
  const mesh = (m, order) => { const b = new THREE.Mesh(UNIT, m); if (order) b.renderOrder = order; root.add(b); return b; };
  const all = [-X, X, -Z, 0];
  const quartz = mesh(clear(solid(0xd8ecf5, { roughness: 0.1 }), 0.35), 6), chrome = mesh(solid(0x2b3037, { metalness: 0.6, roughness: 0.3 }));
  const lightMat = new THREE.MeshBasicMaterial({ color: 0x8b5cf6, transparent: true, opacity: 0, depthWrite: false });
  const beams = Array.from({ length: 4 }, () => mesh(lightMat, 5));
  const padDisc = new THREE.Group(); root.add(padDisc);
  const padMat = clear(solid(0x59616d, { roughness: 0.9 }), 0.5), grooveMat = clear(solid(0x20252c), 0.5);
  const disc = new THREE.Mesh(new THREE.CylinderGeometry(3.4, 3.4, 0.3, 64), padMat); disc.position.y = 0.17; disc.renderOrder = 7; padDisc.add(disc);
  for (let i = 0; i < 6; i++) { const g = new THREE.Mesh(UNIT, grooveMat); g.scale.set(6.6, 0.02, 0.07); g.position.y = 0.335; g.rotation.y = (i * Math.PI) / 6; g.renderOrder = 8; padDisc.add(g); }
  return {
    hide() { [padDisc, quartz, chrome, ...beams].forEach((m) => { m.visible = false; }); },
    polish(p, a, b, y, spin) { // pad comes down, turns, lifts
      const k = bump(p, a, b, 0.18); if (k <= 0.01) return;
      padDisc.visible = true; padMat.opacity = grooveMat.opacity = 0.5 * k; padDisc.rotation.y = spin * 14;
      padDisc.position.set(Math.sin(spin * 5) * 1.3, y + (1 - k) * 1.6, -Z / 2);
    },
    expose(p, a, b, y, chromeRect, openRects, target) { // mask slides in, light, mask leaves; returns how far the resist has changed
      const k = bump(p, a, b, 0.25); if (k <= 0.01) return 0;
      const my = y + (1 - k) * 2.5; put(quartz, all, my, my + 0.12); put(chrome, chromeRect, my - 0.05, my);
      quartz.material.opacity = 0.35 * k; chrome.visible = k > 0.35;
      const m = (a + b) / 2, w = (b - a) * 0.24, lit = bump(p, m - w, m + w, 0.2);
      lightMat.opacity = 0.32 * lit;
      if (lit > 0.01) { openRects.forEach((q, i) => put(beams[i], q, target, my - 0.05)); put(beams[3], all, my + 0.13, my + 1.2); }
      return seg(p, m - w, m + w);
    },
  };
}

// ---------- viewer ----------
function mount(stage, capture, device) {
  const { STEPS, LABELS } = device;
  const canvas = stage.querySelector('canvas'), labelsEl = stage.querySelector('.cx-labels');
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: capture });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2)); renderer.toneMapping = THREE.ACESFilmicToneMapping;
  const scene = new THREE.Scene(), pm = new THREE.PMREMGenerator(renderer);
  scene.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture; scene.environmentIntensity = 0.5;
  scene.add(new THREE.HemisphereLight(0xffffff, 0x667788, 0.45));
  const sun = new THREE.DirectionalLight(0xffffff, 1.25); sun.position.set(5, 11, 9); scene.add(sun);
  const camera = new THREE.PerspectiveCamera(32, 1, 0.1, 200), controls = new OrbitControls(camera, canvas);
  const target = new THREE.Vector3(...device.target);
  controls.enableDamping = true; controls.dampingFactor = 0.08; controls.minDistance = 6; controls.maxDistance = 45; controls.autoRotateSpeed = 1.2; controls.enablePan = false;
  const model = device.buildModel(); scene.add(model.root);
  let cut = 0, cutTo = 0, last = 0;
  let step = 0, prog = 1, showLabels = true, dirty = true, labels = [], labelStep = -1;
  controls.addEventListener('change', () => { dirty = true; });

  function camTo(az, el) {
    const w = canvas.clientWidth || 800, h = canvas.clientHeight || 600, vf = THREE.MathUtils.degToRad(camera.fov) / 2, hf = Math.atan(Math.tan(vf) * (w / h));
    const d = Math.max(device.fit[0] / Math.sin(vf), device.fit[1] / Math.sin(hf));
    camera.position.set(target.x + d * Math.cos(el) * Math.sin(az), target.y + d * Math.sin(el), target.z + d * Math.cos(el) * Math.cos(az));
    controls.target.copy(target); controls.update(); dirty = true;
  }
  function resize() {
    const w = canvas.clientWidth, h = canvas.clientHeight, pr = renderer.getPixelRatio();
    if (w && (canvas.width !== Math.floor(w * pr) || canvas.height !== Math.floor(h * pr))) { renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix(); dirty = true; return true; }
    return false;
  }
  const v = new THREE.Vector3();
  function drawLabels(front) {
    if (labelStep !== step) {
      labelStep = step; labelsEl.innerHTML = '';
      labels = LABELS[STEPS[step].id].map((l) => { const el = document.createElement('span'); el.className = 'fab-label'; el.textContent = l[0]; labelsEl.appendChild(el); return { el, l }; });
    }
    const w = canvas.clientWidth, h = canvas.clientHeight;
    labels.forEach(({ el, l }) => {
      const show = showLabels && prog >= l[4] && prog <= l[5] && l[3] <= front + 0.3; el.style.display = show ? '' : 'none'; if (!show) return;
      v.set(l[1], l[2], l[3]).add(model.root.position).project(camera); el.style.transform = `translate(${((v.x + 1) / 2) * w}px, ${((1 - v.y) / 2) * h}px)`;
    });
  }
  function draw(clock) {
    const front = model.update(step, prog, clock, cut) || 0;
    if (device.opened) { // when the block is cut open, bring the cut face forward and closer
      const k = front / device.opened.at; model.root.position.z = k * device.opened.shift; model.root.position.y = k * device.opened.lift;
      const zoom = 1 + k * device.opened.zoom; if (camera.zoom !== zoom) { camera.zoom = zoom; camera.updateProjectionMatrix(); }
    }
    drawLabels(front); 
    renderer.render(scene, camera); dirty = false;
  }
  const VIEW = device.view;
  resize(); camTo(...VIEW);
  return {
    set(s, p) { if (s !== step || p !== prog) { step = s; prog = p; dirty = true; } },
    frame(clock) {
      if (cut !== cutTo) { cut = Math.abs(cutTo - cut) < 0.01 ? cutTo : cut + (cutTo - cut) * 0.14; dirty = true; }
      const r = resize(); controls.update(); if (dirty || r || (STEPS[step].id === 'on' && prog > 0.35 && clock !== last)) { draw(clock); last = clock; } },
    still(s, p, az = VIEW[0], el = VIEW[1], clock = 0) { step = s; prog = p; resize(); camTo(az, el); draw(clock); },
    cut(on) { cutTo = on ? 1 : 0; dirty = true; }, reset() { camTo(...VIEW); }, rotate(on) { controls.autoRotate = on; dirty = true; }, labels(on) { showLabels = on; dirty = true; },
  };
}

// ---------- page controls ----------
export function init(devices) {
  const root = document.getElementById('fab'); if (!root) return;
  const device = devices[root.dataset.device], { STEPS, LEGEND, COL } = device, IDX = indexOf(STEPS);
  const t = document.createElement('canvas');
  if (!(t.getContext('webgl2'))) { root.classList.add('cx-nogl'); return; }
  const capture = new URLSearchParams(location.search).has('capture');
  let view; try { view = mount(root.querySelector('.cx-stage'), capture, device); } catch (err) { root.classList.add('cx-nogl'); return; }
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
  press('rotate', view.rotate); press('labels', view.labels); if ($('[data-act=cut]')) press('cut', view.cut); $('[data-act=reset]').onclick = view.reset;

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
