// Renders the still pictures of the page. Serve the built site on :8765 first, then:
//   node stills.js <mosfet | finfet> <output folder>
const puppeteer = require('puppeteer-core');
const [device, out] = process.argv.slice(2);
const { page, title, list } = {
  mosfet: { page: 'transistor-fabrication', title: 'How a transistor is made', list: ['wafer', 'sti', 'gate', 'sd', 'tungsten', 'metal'] },
  finfet: { page: 'finfet-fabrication', title: 'How a FinFET is made', list: ['pair', 'reveal', 'dgate', 'epi', 'hkmg', 'metal'] },
}[device];
(async () => {
  const b = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage();
  await p.setViewport({ width: 480, height: 360, deviceScaleFactor: 2 });
  await p.goto(`http://localhost:8765/learning/${page}/?capture=1`, { waitUntil: 'load' });
  await p.evaluate(() => {
    const s = document.querySelector('#fab .cx-stage'); document.body.append(s);
    s.style.cssText = 'position:fixed;inset:0;width:100vw;height:100vh;min-height:0;z-index:9999;border:0;border-radius:0;background:#f4f6f5';
    s.querySelector('.fab-start').remove(); s.querySelector('.cx-labels').style.display = 'none';
  });
  const shot = async (name, id, type = 'jpeg') => {
    await p.evaluate((i) => { const f = window.fabAnimator; f.still(f.steps.indexOf(i), 1, undefined, undefined, 1); }, id);
    await p.screenshot({ path: `${out}/${name}`, type, ...(type === 'jpeg' ? { quality: 82 } : {}) });
  };
  for (let i = 0; i < list.length; i++) await shot(`s${i + 1}.jpg`, list[i]);
  await p.setViewport({ width: 640, height: 640 }); await shot('teaser.jpg', 'on');
  // share picture: words on the left, model on the right
  await p.setViewport({ width: 1200, height: 630 });
  await p.evaluate((title) => {
    const s = document.querySelector('.cx-stage'); s.style.left = '500px'; s.style.width = '700px';
    s.insertAdjacentHTML('beforebegin', `<div style="position:fixed;inset:0;z-index:9998;background:#f4f6f5;color:#1c1f24;font-family:Inter,sans-serif;padding:120px 0 0 64px;box-sizing:border-box;border-left:14px solid #0f766e">
      <div style="font-weight:700;font-size:24px;letter-spacing:.06em;color:#0f766e">FREE 3D ANIMATION</div>
      <div style="font-weight:700;font-size:66px;line-height:1.1;margin:18px 0 22px;width:460px">${title}</div>
      <div style="font-size:28px;line-height:1.4;color:#5b6470;width:430px">18 steps, from bare silicon to copper wires</div>
      <div style="position:absolute;bottom:48px;font-weight:600;font-size:26px">learnsilicon.com</div></div>`);
  }, title);
  await shot('og.png', 'on', 'png');
  await b.close();
})();
