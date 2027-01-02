"""python3 yttria_wall.py : what fluorine does to three chamber wall materials (2 Jan 2027).
Boiling points from WebElements: SiF4 -86 C, AlF3 1275 C, YF3 2230 C. Same clean drawing style as memcmp.py."""
import os
from xml.sax.saxutils import escape
H = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(H, "../../assets/img/posts/yttria-chamber-wall.svg")
CSS = open(os.path.join(H, "memcmp.py")).read().split('CSS = """')[1].split('"""')[0]
o = []
def rect(x, y, w, h, c, f): o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" style="fill:var(--{f});stroke:var(--{c});stroke-width:1.8"/>')
def text(x, y, t, size=15, c="ink", b=False):
    o.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="middle" style="fill:var(--{c})"' + (' font-weight="700"' if b else "") + f">{escape(t)}</text>")
def arrow(x, y1, y2, c):
    d = 8 if y2 > y1 else -8
    o.append(f'<path d="M{x} {y1}V{y2}M{x-5} {y2-d}L{x} {y2}L{x+5} {y2-d}" style="fill:none;stroke:var(--{c});stroke-width:2"/>')
text(280, 30, "Fluorine plasma", 17, b=True)
o.append('<path d="M20 44H540" style="stroke:var(--grid);stroke-width:2"/>')
W = [("Quartz", "SiO₂", "SiF₄", "−86 °C", "Leaves as a gas", "red", 0), ("Alumina", "Al₂O₃", "AlF₃", "1,275 °C", "Stays, but is knocked", "org", 22), ("Yttria", "Y₂O₃", "YF₃", "2,230 °C", "Stays and shields", "teal", 22)]
for i, (n, f, p, bp, r, c, skin) in enumerate(W):
    x = 20 + i*178; m = x + 82
    for k in (30, 82, 134): arrow(x+k, 56, 92, "blu")
    top = 168
    if skin: rect(x, top-skin, 164, skin, c, c+"f"); text(m, top-6, p + " skin", 14, c, True)
    else:
        for k in (45, 119): arrow(x+k, 160, 122, c)
        text(m, 146, p, 15, c, True)
    rect(x, top, 164, 74, "mut", "soft"); text(m, top+32, n, 17, b=True); text(m, top+55, f, 15, "mut")
    text(m, 272, p + " boils at", 14, "mut"); text(m, 297, bp, 19, c, True); text(m, 324, r, 14)
text(20+178+82, 342, "off by ions fairly easily", 14)
text(20+356+82, 342, "the wall below", 14)
open(OUT, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 362" width="560" height="362" role="img"><title>What fluorine plasma does to quartz, alumina and yttria</title><style>{CSS}</style><rect width="560" height="362" rx="10" style="fill:var(--pap)"/>' + "".join(o) + "</svg>\n")
