// Renders GIF/MP4 frames of each view. usage: node capture.js <chip> <view> <size> <fps> <outdir>
const puppeteer = require('puppeteer-core');
const [chip, view, size, fps, out] = process.argv.slice(2);
const TITLES = { digital: 'Inside a digital chip', analog: 'Inside an analog chip' };
(async () => {
  const b = await puppeteer.launch({executablePath:'/usr/bin/google-chrome', args:['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--force-color-profile=srgb']});
  const p = await b.newPage(); const S = +size;
  await p.setViewport({width:S,height:S});
  p.on('pageerror',e=>console.error(String(e)));
  await p.goto('http://localhost:8765/?capture=1', {waitUntil:'load'});
  await new Promise(r=>setTimeout(r,800));
  const info = await p.evaluate((chip, view, S, TITLES) => {
    const root = document.getElementById('chip-explorer');
    root.remove(); document.body.innerHTML = ''; document.body.appendChild(root);
    document.body.style.margin = 0; document.body.style.background = '#f4f6f5';
    const stage = root.querySelector('.cx-stage');
    Object.assign(root.style, {margin:0}); Object.assign(stage.style, {width:S+'px', height:S+'px', border:0, borderRadius:0, minHeight:0});
    root.querySelector('.cx-main').style.display = 'block';
    const style = document.createElement('style'); style.textContent = `
      .cx-capture .cx-label{font-size:${Math.round(S/58)}px;line-height:${Math.round(S/36)}px}
      .cx-capture .cx-dot{min-width:${Math.round(S/36)}px;height:${Math.round(S/36)}px;font-size:${Math.round(S/62)}px}
      .cx-capture .cx-ltext{display:inline!important}.cx-capture .cx-label{padding:0 10px 0 0!important}
      .cx-capture.only-active .cx-label:not(.is-active){display:none!important}
      .cx-capture.no-labels .cx-label{display:none!important}
      .cap-top{position:absolute;left:0;right:0;top:0;padding:${S*0.035}px ${S*0.045}px;font-family:Inter,Arial,sans-serif;pointer-events:none}
      .cap-top .t1{font-size:${S*0.022}px;letter-spacing:.12em;text-transform:uppercase;color:#0f766e;font-weight:700}
      .cap-top .t2{font-size:${S*0.042}px;font-weight:700;color:#1c1f23;margin-top:4px}
      .cap-bot{position:absolute;left:${S*0.045}px;right:${S*0.045}px;bottom:${S*0.045}px;background:rgba(255,255,255,.94);border-radius:${S*0.018}px;padding:${S*0.022}px ${S*0.028}px;font-family:Inter,Arial,sans-serif;box-shadow:0 2px 12px rgba(0,0,0,.12);transition:none}
      .cap-bot .n{display:inline-grid;place-items:center;width:${S*0.04}px;height:${S*0.04}px;border-radius:99px;background:#0f766e;color:#fff;font-weight:700;font-size:${S*0.022}px;margin-right:10px;vertical-align:middle}
      .cap-bot .h{font-size:${S*0.03}px;font-weight:700;color:#1c1f23;vertical-align:middle}
      .cap-bot .s{font-size:${S*0.024}px;color:#374151;margin-top:6px;line-height:1.35}
      .cap-brand{position:absolute;right:${S*0.045}px;top:${S*0.04}px;font:700 ${S*0.022}px Inter,Arial,sans-serif;color:#0f766e}`;
    document.head.appendChild(style);
    stage.insertAdjacentHTML('beforeend', `<div class="cap-top"><div class="t1">${view}</div><div class="t2">${TITLES[chip]}</div></div><div class="cap-brand">learnsilicon.com</div><div class="cap-bot"><span class="n"></span><span class="h"></span><div class="s"></div></div>`);
    window.chipExplorer.load(chip, view);
    const v = window.chipExplorer.chips[chip].views.find(x=>x.id===view);
    stage.querySelector('.cap-top .t1').textContent = v.label;
    return window.chipExplorer.parts();
  }, chip, view, S, TITLES);
  const n = info.length, F = +fps;
  const T_intro = 1.5, T_exp = 1.5, T_part = 2.0, T_out = 1.5;
  const T = T_intro + T_exp + n * T_part + T_out;
  const frames = Math.round(T * F);
  const ease = (x) => x < 0 ? 0 : x > 1 ? 1 : x * x * (3 - 2 * x);
  for (let f = 0; f < frames; f++) {
    const t = f / F;
    let ex = 0, sel = null, mode = 'no-labels';
    if (t < T_intro) ex = 0;
    else if (t < T_intro + T_exp) ex = ease((t - T_intro) / T_exp);
    else if (t < T_intro + T_exp + n * T_part) { ex = 1; const i = Math.floor((t - T_intro - T_exp) / T_part); sel = info[i].id; mode = 'only-active'; }
    else ex = 1 - ease((t - (T - T_out)) / T_out);
    const angle = 0.45 * Math.sin(2 * Math.PI * t / T);
    await p.evaluate((ex, angle, sel, mode, P) => {
      const root = document.getElementById('chip-explorer');
      root.classList.remove('no-labels', 'only-active'); root.classList.add(mode);
      window.chipExplorer.frame(ex, angle, sel);
      const bot = root.querySelector('.cap-bot');
      const part = P.find(p => p.id === sel);
      if (part) { bot.style.visibility='visible'; bot.querySelector('.n').textContent = part.num; bot.querySelector('.h').textContent = part.title; bot.querySelector('.s').textContent = part.short; }
      else { bot.style.visibility='visible'; bot.querySelector('.n').textContent = 'i'; bot.querySelector('.h').textContent = ex > 0.01 && ex < 0.99 ? 'Pulling the layers apart' : 'Rotate, explode and click every part'; bot.querySelector('.s').textContent = 'Interactive 3D version: learnsilicon.com/learning/chip-explorer'; }
    }, ex, angle, sel, mode, info);
    await p.screenshot({path: `${out}/f${String(f).padStart(4,'0')}.png`});
  }
  console.log(chip, view, frames, 'frames');
  await b.close();
})();
