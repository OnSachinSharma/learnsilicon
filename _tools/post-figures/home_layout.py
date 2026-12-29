"""Home page figure: the placed and routed 4-bit counter from the ASIC flow article.
Every rectangle is a real shape from the OpenROAD run stored in data.json ("count4").
Run: python3 home_layout.py  -> ../../_includes/home-layout.svg.html"""
import json, os
here = os.path.dirname(os.path.abspath(__file__))
G = json.load(open(os.path.join(here, "data.json")))["count4"]
S, (W, H) = 10, G["die"]
def rect(x0, y0, x1, y1): return f"M{x0*S:.0f} {(H-y1)*S:.0f}h{max((x1-x0)*S,1):.0f}v{max((y1-y0)*S,1):.0f}h-{max((x1-x0)*S,1):.0f}z"
def path(cls, rs): return f'<path class="{cls}" d="{"".join(rs)}"/>'
cells = [rect(x, y, x+w, y+2.72) for _, k, x, y, w in G["cells"] if not k.startswith("fill")]
sig = lambda k: [rect(*r[1:]) for r in G[k] if r[0] not in ("VDD", "VSS")]
pwr = [rect(*r[1:]) for k in ("m1", "m4") for r in G[k] if r[0] in ("VDD", "VSS")]
svg = (f'<svg class="chip-layout" viewBox="0 0 {W*S:.0f} {H*S:.0f}" role="img" aria-label="Real layout of a 4-bit counter: standard cells, power rails and three layers of signal wiring">'
       + path("cl-cell", cells) + path("cl-pwr", pwr) + path("cl-m1", sig("m1")) + path("cl-m2", sig("m2")) + path("cl-m3", sig("m3")) + "</svg>\n")
open(os.path.join(here, "../../_includes/home-layout.svg.html"), "w").write(svg)
