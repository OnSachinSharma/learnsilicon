TEAL="#0f766e"; TEAL2="#14b8a6"; SOFT="#e6f4f2"; IND="#4f46e5"; INDS="#eef0fe"; AMB="#d97706"; AMBS="#fef3e2"
ROSE="#e11d48"; ROSES="#fde8ec"; INK="#1c1f23"; MUTED="#5f6670"; LINE="#e3e5e8"; SKY="#0284c7"; SKYS="#e3f2fb"
CSS = """
@page{size:297mm 210mm;margin:0}
*{box-sizing:border-box}
body{margin:0;font-family:Inter,sans-serif;color:#1c1f23;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:297mm;height:210mm;padding:11mm 14mm 12mm;position:relative;page-break-after:always;overflow:hidden;background:#fff;display:flex;flex-direction:column}
.top{display:flex;justify-content:space-between;align-items:center;font-size:9.5pt;color:#5f6670;border-bottom:1px solid #e3e5e8;padding-bottom:3mm;margin-bottom:5mm}
.brand{display:flex;align-items:center;gap:6px;font-weight:700;color:#1c1f23}
.brand b{color:#0f766e}
.foot{position:absolute;bottom:5mm;left:14mm;right:14mm;display:flex;justify-content:space-between;font-size:8.5pt;color:#8a9099}
h2{font-size:22pt;margin:0 0 1mm;letter-spacing:-.02em}
.sub{color:#5f6670;font-size:11pt;margin:0 0 3mm;max-width:250mm;line-height:1.4}
.step{display:inline-block;background:#0f766e;color:#fff;border-radius:20px;font-size:9pt;font-weight:600;padding:2px 10px;margin-bottom:2mm;letter-spacing:.04em;align-self:flex-start}
.grow{flex:1;min-height:0;display:flex;align-items:center;justify-content:center}
.grow svg{width:100%;height:100%}
.note{font-size:10pt;line-height:1.45;color:#333}
.note b{color:#0f766e}
table{border-collapse:collapse;width:100%;font-size:9.6pt}
th,td{border-bottom:1px solid #e3e5e8;padding:1.8mm 3mm;text-align:left;vertical-align:top}
th{background:#e6f4f2;color:#0f766e;font-weight:600}
td code{font-family:'JetBrains Mono',monospace;font-weight:600;color:#0f766e}
.tg{display:grid;gap:4mm}
.tc{border-radius:10px;padding:4mm 5mm;border:1.4px solid #e3e5e8;background:#fff;font-size:10pt;line-height:1.4}
.tc h4{margin:0 0 1.2mm;font-size:12.5pt}
.tc .q{color:#5f6670;font-style:italic;margin:0 0 2mm}
.chips{display:flex;flex-wrap:wrap;gap:1.4mm;margin-top:1.4mm}
.chip{font-size:9.4pt;border-radius:20px;padding:.5mm 2.4mm;background:#f1f3f5;color:#374151;font-weight:600}
.chip.free{background:#e6f4f2;color:#0f766e}
.lbl{font-size:8pt;font-weight:700;letter-spacing:.06em;color:#8a9099;text-transform:uppercase;margin-top:2.2mm}
.mono{font-family:'JetBrains Mono',monospace}
.cover{background:linear-gradient(135deg,#0b3f3b 0%,#0f766e 55%,#14b8a6 100%);color:#fff;padding:18mm 18mm}
.cover h1{font-size:40pt;line-height:1.05;margin:8mm 0 4mm;letter-spacing:-.03em;max-width:140mm}
.cover .kick{font-size:11pt;letter-spacing:.18em;text-transform:uppercase;opacity:.85}
.cover p{font-size:13pt;max-width:125mm;opacity:.92;line-height:1.5}
.cover .meta{position:absolute;left:18mm;bottom:16mm;font-size:10.5pt;opacity:.9}
.cover .art{position:absolute;right:10mm;top:24mm;width:135mm;height:150mm}
.cover .brand{color:#fff;font-size:13pt}
.cover .brand b{color:#99f6e4}
"""
LOGO = '<svg width="20" height="20" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0f766e"/><circle cx="22" cy="17" r="6.5" fill="#fff"/><path d="M22 17V44H38" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><circle cx="44" cy="44" r="6.5" fill="#fff"/></svg>'
LOGOW = '<svg width="26" height="26" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#fff"/><circle cx="22" cy="17" r="6.5" fill="#0f766e"/><path d="M22 17V44H38" fill="none" stroke="#0f766e" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><circle cx="44" cy="44" r="6.5" fill="#0f766e"/></svg>'

def page(title_right, n, total, body):
    return f'''<section class="page"><div class="top"><span class="brand">{LOGO}<span>Learn<b>Silicon</b></span></span><span>{title_right}</span></div>{body}
<div class="foot"><span>learnsilicon.com/learning &middot; Free to share with credit</span><span>{n} / {total}</span></div></section>'''

def cover(kick, title, desc, meta, art):
    return f'''<section class="page cover"><span class="brand">{LOGOW}<span>Learn<b>Silicon</b></span></span>
<div class="kick" style="margin-top:22mm">{kick}</div><h1>{title}</h1><p>{desc}</p>
<div class="meta">{meta}</div><div class="art">{art}</div></section>'''

def doc(pages):
    return '<!doctype html><html><head><meta charset="utf-8"><style>'+CSS+'</style></head><body>'+''.join(pages)+'</body></html>'

COLS={"a":INK,"t":TEAL,"i":IND,"m":AMB,"g":"#9aa2ab","w":"#ffffff","r":ROSE,"s":SKY}
def defs(extra=""):
    out='<defs>'
    for name,c in COLS.items():
        out+=f'<marker id="ar{name}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>'
    return out+extra+'</defs>'

def arr(x1,y1,x2,y2,c="a",w=2,dash="",both=False):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    s=f' marker-start="url(#ar{c})"' if both else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{COLS[c]}" stroke-width="{w}" marker-end="url(#ar{c})"{s}{d}/>'

def path(d,c="a",w=2,dash="",end=True):
    dd=f' stroke-dasharray="{dash}"' if dash else ''
    m=f' marker-end="url(#ar{c})"' if end else ''
    return f'<path d="{d}" fill="none" stroke="{COLS[c]}" stroke-width="{w}"{m}{dd}/>'

def t(x,y,s,size=14,fill=INK,weight=400,anchor="start",mono=False,extra=""):
    fam="JetBrains Mono" if mono else "Inter"
    return f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}" {extra}>{s}</text>'

def tl(x,y,lines,size=13,fill=INK,weight=400,anchor="start",lh=1.35,mono=False):
    return ''.join(t(x,y+i*size*lh,s,size,fill,weight,anchor,mono) for i,s in enumerate(lines))

def box(x,y,w,h,fill,stroke="none",r=10,sw=1.5,extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'

def svg(vw,vh,inner):
    return f'<svg viewBox="0 0 {vw} {vh}" xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="xMidYMid meet">{defs()}{inner}</svg>'

def render(html, name, outdir):
    import subprocess
    hp=f"/tmp/lp/{name}.html"; open(hp,"w").write(html)
    subprocess.run(["node","/tmp/lp/render.js",hp,f"{outdir}/{name}.pdf",f"/tmp/lp/{name}.png"],check=True)

def wrap(s,n):
    words=s.split(); lines=[]; cur=""
    for wd in words:
        if cur and len(cur)+1+len(wd)>n: lines.append(cur); cur=wd
        else: cur=(cur+" "+wd).strip()
    if cur: lines.append(cur)
    return lines
