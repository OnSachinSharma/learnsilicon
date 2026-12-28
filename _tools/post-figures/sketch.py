"""Small hand-drawn style SVG kit for article figures.
Lines wobble slightly (seeded, so every run gives the same file). Colours follow
the reader's light or dark setting. Keep figures 560 wide so text stays readable on a phone."""
import random, math, base64, io, os
from fontTools import subset
from fontTools.ttLib import TTFont
from xml.sax.saxutils import escape

CSS = """
svg{--ink:#1c1f23;--mut:#5f6670;--pap:#ffffff;--teal:#0f766e;--tealf:#d5efeb;--org:#b45309;--orgf:#fdebcf;--red:#b91c1c;--redf:#fbdcdc;--grid:#e3e5e8}
@media (prefers-color-scheme:dark){svg{--ink:#e6e8ea;--mut:#a5adb6;--pap:#171a1d;--teal:#5eead4;--tealf:#14403b;--org:#fbbf24;--orgf:#46340f;--red:#fca5a5;--redf:#4c1d1d;--grid:#2c3136}}
text{font-family:Hand,"Trebuchet MS",sans-serif;fill:var(--ink)}
"""
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "patrick-hand.woff2")  # Patrick Hand, SIL OFL 1.1
def font_css(chars):
    """Embed only the letters a figure uses: an <img> SVG cannot load web fonts."""
    f = TTFont(FONT, recalcTimestamp=False); o = subset.Options(); o.flavor = "woff2"
    s = subset.Subsetter(o); s.populate(text=chars); s.subset(f)
    missing = [c for c in chars if ord(c) not in f.getBestCmap() and not c.isspace()]
    assert not missing, missing
    f.flavor = "woff2"; b = io.BytesIO(); f.save(b)
    return "@font-face{font-family:Hand;src:url(data:font/woff2;base64," + base64.b64encode(b.getvalue()).decode() + ")}"

C = lambda n: f"var(--{n})" if n != "none" else "none"

class Fig:
    def __init__(s, h, title, w=560, seed=7):
        s.w, s.h, s.title, s.o, s.r = w, h, title, [], random.Random(seed); s.chars = set()
    def j(s, a=1.1): return s.r.uniform(-a, a)
    def raw(s, x): s.o.append(x)
    def _seg(s, x1, y1, x2, y2, a=1.1):
        L = math.hypot(x2-x1, y2-y1); a = min(a, L/40+.25)
        mx, my = (x1+x2)/2+s.j(a), (y1+y2)/2+s.j(a)
        return f"Q{mx:.1f} {my:.1f} {x2:.1f} {y2:.1f}"
    def line(s, pts, c="ink", w=2, fill="none", close=False, dash=None, wob=1.1):
        if close: pts = list(pts)+[pts[0]]
        d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}" + "".join(s._seg(*a, *b, wob) for a, b in zip(pts, pts[1:]))
        s.o.append(f'<path d="{d}" fill="{C(fill)}" stroke="{C(c)}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
    def box(s, x, y, w, h, c="ink", fill="pap", sw=2, dash=None):
        s.line([(x, y), (x+w, y), (x+w, y+h), (x, y+h)], c, sw, fill, True, dash)
    def curve(s, pts, c="teal", w=3):
        s.o.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{C(c)}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')
    def arrow(s, x1, y1, x2, y2, c="ink", w=2, both=False, dash=None):
        s.line([(x1, y1), (x2, y2)], c, w, dash=dash)
        a = math.atan2(y2-y1, x2-x1)
        for (x, y, t) in [(x2, y2, a)] + ([(x1, y1, a+math.pi)] if both else []):
            s.line([(x-10*math.cos(t-.45), y-10*math.sin(t-.45)), (x, y), (x-10*math.cos(t+.45), y-10*math.sin(t+.45))], c, w, wob=.3)
    def text(s, x, y, t, size=17, c="ink", a="middle", b=False):
        size = round(size*1.14, 1); s.chars |= set(t)
        for i, l in enumerate(t.split("\n")):
            s.o.append(f'<text x="{x}" y="{y+i*size*1.12:.1f}" font-size="{size}" text-anchor="{a}" style="fill:{C(c)}"' + (f' stroke="{C(c)}" stroke-width=".5"' if b else "") + f">{escape(l)}</text>")
    def dot(s, x, y, r=4, c="ink"): s.o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" style="fill:{C(c)}"/>')
    def save(s, path):
        open(path, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" width="{s.w}" height="{s.h}" role="img"><title>{escape(s.title)}</title><style>{font_css("".join(sorted(s.chars)))}{CSS}</style><rect width="{s.w}" height="{s.h}" rx="12" style="fill:var(--pap)"/>' + "".join(s.o) + "</svg>\n")
