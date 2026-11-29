import sys, re, html, yaml, math, subprocess
sys.path.insert(0, "/tmp/lp")
from common import LOGO, LOGOW, TEAL, SOFT, IND, INDS, AMB, AMBS, ROSE, ROSES, SKY, SKYS, INK, MUTED
PUR = "#7c3aed"; PURS = "#f3e8ff"; GOLD = "#b45309"; GOLDS = "#fef3e2"
PAL = [(TEAL, SOFT), (IND, INDS), (AMB, AMBS), (ROSE, ROSES), (SKY, SKYS), (PUR, PURS), (GOLD, GOLDS), ("#059669", "#e7f7f0")]

CSS = """
@page{size:A4;margin:16mm 14mm 16mm;
@top-left{content:"LearnSilicon";font:700 8pt Inter;color:#0f766e}
@top-right{content:"DOCTITLE";font:8pt Inter;color:#8a9099}
@bottom-left{content:"learnsilicon.com/learning  ·  Free to share with credit";font:8pt Inter;color:#8a9099}
@bottom-right{content:counter(page) " / " counter(pages);font:8pt Inter;color:#8a9099}}
@page:first{margin:0;@top-left{content:none}@top-right{content:none}@bottom-left{content:none}@bottom-right{content:none}}

*{box-sizing:border-box}
body{margin:0;font-family:Inter,sans-serif;color:#1c1f23;font-size:10pt;-webkit-print-color-adjust:exact;print-color-adjust:exact}
code{font-family:'JetBrains Mono',monospace;font-size:.88em;background:#f1f3f5;border-radius:4px;padding:0 3px;font-variant-ligatures:none;color:#0f4f4a}
.cover{width:210mm;height:297mm;position:relative;color:#fff;padding:20mm 18mm;background:linear-gradient(150deg,#0b3f3b 0%,#0f766e 55%,#14b8a6 100%);page-break-after:always;overflow:hidden}
.cover .brand{display:flex;align-items:center;gap:8px;font-weight:700;font-size:14pt}
.cover .brand b{color:#99f6e4}
.cover .kick{margin-top:30mm;font-size:11pt;letter-spacing:.18em;text-transform:uppercase;opacity:.85}
.cover h1{font-size:44pt;line-height:1.02;margin:6mm 0 4mm;letter-spacing:-.03em}
.cover .role{font-size:15pt;font-weight:600;opacity:.95}
.cover p{font-size:12.5pt;line-height:1.55;max-width:150mm;opacity:.92}
.cover .big{position:absolute;right:-8mm;bottom:22mm;font-size:190pt;font-weight:800;opacity:.12;letter-spacing:-.05em}
.cover .stats{position:absolute;left:18mm;bottom:22mm;display:flex;gap:6mm}
.cover .stat{background:rgba(255,255,255,.13);border:1px solid rgba(255,255,255,.35);border-radius:12px;padding:4mm 6mm}
.cover .stat b{display:block;font-size:22pt}
.cover .stat span{font-size:9.5pt;opacity:.9}
h2.map{font-size:20pt;margin:0 0 1mm;letter-spacing:-.02em}
.sub{color:#5f6670;font-size:10.5pt;margin:0 0 4mm;line-height:1.45}
.howto{display:grid;grid-template-columns:repeat(3,1fr);gap:4mm;margin-top:5mm}
.howto div{border-radius:10px;padding:4mm;font-size:9.6pt;line-height:1.45}
.howto b{display:block;font-size:11pt;margin-bottom:1mm}
.mapwrap{page-break-after:always}
.sec{display:flex;align-items:center;gap:4mm;border-radius:12px;padding:4mm 5mm;margin:0 0 4mm;page-break-after:avoid;break-after:avoid}
.sec .n{font-size:24pt;font-weight:800;color:#fff;width:14mm;height:14mm;border-radius:10px;display:flex;align-items:center;justify-content:center;flex:none}
.sec h3{margin:0;font-size:15pt}
.sec span{font-size:9.5pt;color:#5f6670}
.newsec{break-before:page;page-break-before:always}
.q{display:flex;gap:3.5mm;padding:3mm 0 3.2mm;border-bottom:1px solid #eceef0;break-inside:avoid;page-break-inside:avoid}
.q .num{flex:none;width:9mm;height:9mm;border-radius:50%;color:#fff;font-weight:800;font-size:9.5pt;display:flex;align-items:center;justify-content:center}
.q .qt{font-weight:700;font-size:10.6pt;line-height:1.4;margin:1.4mm 0 1.4mm}
.q .at{font-size:9.8pt;line-height:1.55;color:#374151;border-left:3px solid;padding-left:3mm}
.q .at::before{content:"Answer  ";font-weight:800;font-size:7.8pt;letter-spacing:.08em}
.end{break-before:page;page-break-before:always}
.exbox{border-radius:16px;padding:9mm;background:linear-gradient(135deg,#1c1917 0%,#3b2a12 55%,#b45309 100%);color:#fff}
.exbox h3{font-size:20pt;margin:2mm 0 3mm}
.exbox p{font-size:11pt;line-height:1.55;opacity:.95}
.exbox .tag{color:#fcd34d;font-weight:800;letter-spacing:.12em;font-size:9.5pt}
.tips{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin-top:6mm}
.tips div{border:1.4px solid #e3e5e8;border-radius:12px;padding:4.5mm;font-size:9.8pt;line-height:1.5}
.tips b{display:block;font-size:11.5pt;margin-bottom:1mm;color:#0f766e}
"""

def md(s):
    s = html.escape(str(s), quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?!\w)", r"<i>\1</i>", s)
    return s

def T(x, y, s, fs, c, w=600, a="middle"):
    return f'<text x="{x}" y="{y}" font-size="{fs}" fill="{c}" font-weight="{w}" text-anchor="{a}" font-family="Inter">{html.escape(s)}</text>'

def wrap(s, n):
    out, cur = [], ""
    for w in s.split():
        if len(cur) + len(w) + 1 > n and cur:
            out.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    out.append(cur)
    return out

def topic_map(title, sections):
    W, H = 700, 560
    cx, cy = W / 2, H / 2
    g = ""
    k = len(sections)
    for i, s in enumerate(sections):
        c, sf = PAL[i % len(PAL)]
        a = i * 2 * math.pi / k - math.pi / 2
        x, y = cx + 245 * math.cos(a), cy + 205 * math.sin(a)
        g += f'<path d="M{cx} {cy} Q {cx+120*math.cos(a+.25)} {cy+100*math.sin(a+.25)} {x} {y}" stroke="{c}" stroke-width="4" fill="none" stroke-linecap="round" opacity=".75"/>'
        lines = wrap(s["name"], 18)
        w, h = 170, 30 + 17 * len(lines)
        g += f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="14" fill="{sf}" stroke="{c}" stroke-width="1.8"/>'
        g += f'<circle cx="{x-w/2+4}" cy="{y-h/2+4}" r="15" fill="{c}"/>' + T(x - w / 2 + 4, y - h / 2 + 9, str(i + 1), 13, "#fff", 800)
        for j, l in enumerate(lines):
            g += T(x, y - h / 2 + 22 + j * 17, l, 13, INK, 700)
        g += T(x, y + h / 2 - 9, f'{len(s["qs"])} questions', 11, c, 700)
    g += f'<circle cx="{cx}" cy="{cy}" r="82" fill="#0f766e"/>'
    tl = wrap(title, 12)
    for j, l in enumerate(tl):
        g += T(cx, cy - 8 - (len(tl) - 1) * 10 + j * 20, l, 18, "#fff", 800)
    g += T(cx, cy + 22 + (len(tl) - 1) * 10, "100 questions", 12, "#ccfbf1", 600)
    return f'<svg viewBox="0 0 {W} {H}" width="100%" xmlns="http://www.w3.org/2000/svg">{g}</svg>'

def build(slug, src, outpdf):
    d = yaml.safe_load(open(src))
    secs = d["sections"]
    total = sum(len(s["qs"]) for s in secs)
    assert total == 100, total
    p = [f'''<section class="cover"><span class="brand">{LOGOW}<span>Learn<b>Silicon</b></span></span>
<div class="kick">Interview question bank &middot; Free edition</div>
<h1>{html.escape(d["title"])}<br>interview questions</h1>
<div class="role">For the role: {html.escape(d["role"])}</div>
<p>{md(d["description"])}</p>
<div class="big">100</div>
<div class="stats"><div class="stat"><b>100</b><span>questions</span></div><div class="stat"><b>{len(secs)}</b><span>topics</span></div><div class="stat"><b>Free</b><span>to share with credit</span></div></div></section>''']
    howto = "".join(f'<div style="background:{s}"><b style="color:{c}">{h}</b>{b}</div>' for (c, s), h, b in [
        ((TEAL, SOFT), "1. Cover the answer", "Read the question, say your answer out loud, then check it."),
        ((IND, INDS), "2. Mark the hard ones", "Circle the numbers you missed and repeat them after two days."),
        ((AMB, AMBS), "3. Explain, don't recite", "Interviewers want your reasoning. Draw a quick diagram when you can.")])
    p.append(f'<div class="mapwrap"><h2 class="map">The topic map</h2><p class="sub">The 100 questions are grouped into {len(secs)} topics. Start from topic 1, or jump to the topic you feel least sure about.</p>{topic_map(d["title"], secs)}<div class="howto">{howto}</div></div>')
    n = 0
    for i, s in enumerate(secs):
        c, sf = PAL[i % len(PAL)]
        p.append(f'<div class="{"newsec" if i else ""}"><div class="sec" style="background:{sf}"><div class="n" style="background:{c}">{i+1}</div><div><h3>{html.escape(s["name"])}</h3><span>Questions {n+1} to {n+len(s["qs"])}</span></div></div>')
        for q in s["qs"]:
            n += 1
            p.append(f'<div class="q"><div class="num" style="background:{c}">{n}</div><div><div class="qt">{md(q["q"])}</div><div class="at" style="border-color:{c}">{md(q["a"])}</div></div></div>')
        p.append('</div>')
    p.append(f'''<div class="end"><h2 class="map">You have finished all 100</h2><p class="sub">Here is how to turn this practice into offers.</p>
<div class="tips"><div><b>Revise in rounds</b>Do the bank again after a week, only the circled questions. Aim for 90 out of 100 answered with confidence.</div>
<div><b>Practise out loud</b>Ask a friend to read random questions to you. Timing yourself to 2 minutes per answer builds interview habits.</div>
<div><b>Back answers with projects</b>For every topic, link one thing you have built. "I hit this in my FIFO project" beats a textbook answer.</div>
<div><b>Read more free material</b>Learning paths, courses and articles at learnsilicon.com/learning are free and updated often.</div></div>
<div class="exbox" style="margin-top:8mm"><div class="tag">&#9733; EXCLUSIVE EDITION</div><h3>Go further than the first 100</h3><p>{md(d["exclusive"])}</p><p style="margin-bottom:0">Available at <b>learnsilicon.com/learning/questions/{slug}/</b></p></div>
<p style="margin-top:10mm;color:#8a9099;font-size:9pt">Questions or corrections: way2learnsilicon@gmail.com</p></div>''')
    html_doc = '<!doctype html><html><head><meta charset="utf-8"><style>' + CSS.replace('DOCTITLE', d['title'] + ' interview questions  ·  Free edition') + '</style></head><body>' + "".join(p) + '</body></html>'
    hp = f"/tmp/lp/qb-{slug}.html"
    open(hp, "w").write(html_doc)
    title = html.escape(d["title"])
    subprocess.run(["node", "/tmp/lp/render_flow.js", hp, outpdf, f"{title} interview questions &middot; Free edition"], check=True)

if __name__ == "__main__":
    for slug in sys.argv[1:]:
        build(slug, f"/home/user/learnsilicon/_data/qbank/{slug}.yml", f"/home/user/learnsilicon/assets/questions/{slug}-100-questions.pdf")
        print("built", slug)
