"""python3 korea_price_volume.py : Korea's chip export value as an area, width = volume, height = price (1 Jan 2027).
Bank of Korea indices for January to September 2026 on a year earlier, quoted by Aju News on 22 Dec 2026:
price +145.3%, volume +16.2%. Same clean drawing style as memcmp.py."""
import os
from xml.sax.saxutils import escape
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../assets/img/posts/korea-price-volume.svg")
CSS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "memcmp.py")).read().split('CSS = """')[1].split('"""')[0]
P, V, S, BASE = 2.453, 1.162, 120, 356
o = []
def rect(x, y, w, h, c, f): o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" style="fill:var(--{f});stroke:var(--{c});stroke-width:1.8"/>')
def text(x, y, t, size=15, c="ink", a="middle", b=False):
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{a}" style="fill:var(--{c})"' + (' font-weight="700"' if b else "") + f">{escape(t)}</text>")
x1, x2 = 70, 300
text(x1+S/2, 28, "2025", 17, b=True); text(x2+S*V/2, 28, "2026", 17, b=True)
rect(x1, BASE-S, S, S, "mut", "soft"); text(x1+S/2, BASE-S/2-2, "Value 1", 17, b=True)
rect(x2, BASE-S*P, S*V, S*P, "teal", "tealf"); rect(x2, BASE-S, S, S, "mut", "soft")
text(x2+S*V/2, BASE-S*(P+1)/2-2, "Value 2.85", 17, "teal", b=True); text(x2+S/2, BASE-S/2-2, "last year's 1", 14, "mut")
text(x1+S/2, BASE+24, "volume 1"); text(x2+S*V/2, BASE+24, "volume 1.16")
text(x1-8, BASE-S/2+5, "price 1", 15, a="end"); text(x2+S*V+10, BASE-S*P/2+5, "price 2.45", 15, a="start")
text(280, 410, "Area = volume × price. January to September, 2025 = 1.", 14, "mut")
open(OUT, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 428" width="560" height="428" role="img"><title>Korean chip export value drawn as volume times price, 2025 and 2026</title><style>{CSS}</style><rect width="560" height="428" rx="10" style="fill:var(--pap)"/>' + "".join(o) + "</svg>\n")
