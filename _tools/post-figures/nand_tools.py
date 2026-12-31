"""python3 nand_tools.py : what a taller NAND stack does to output when the tools stay the same (31 Dec 2026).
Layer-only model: wafers = tool hours / (hours per layer x layers); bits = wafers x layers."""
import os
from sketch import Fig
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../assets/img/posts/")
f = Fig(400, "Wafers and bits from a memory line before and after a move from 236 to 286 layers")
OLD, NEW = 236, 286
cases = [("Today", OLD, 1.0, "mut", "grid"),
         ("Taller chip,\nsame tools", NEW, OLD/NEW, "org", "orgf"),
         ("Taller chip,\nmore tools", NEW, 1.0, "teal", "tealf")]
BASE = 210
for i, (name, layers, wafers, c, fl) in enumerate(cases):
    x = 118 + i*172
    if "\n" in name: f.text(x, 30, name, 17, c if c != "mut" else "ink", b=True)
    else: f.text(x, 40, name, 17, "ink", b=True)
    h = layers*0.42
    f.box(x-44, BASE-h, 88, h, c, fl)
    for k in range(1, round(layers/22)): f.line([(x-42, BASE-k*h/round(layers/22)), (x+42, BASE-k*h/round(layers/22))], c, 1)
    f.text(x, BASE+24, f"{layers} layers", 15)
    f.text(x, 282, f"{round(100*wafers)}", 24, c if c != "mut" else "ink", b=True)
    f.text(x, 346, f"{round(100*wafers*layers/OLD)}", 24, c if c != "mut" else "ink", b=True)
f.line([(20, 250), (540, 250)], "grid", 1.5); f.line([(20, 312), (540, 312)], "grid", 1.5)
f.text(18, 280, "Wafers", 15, "mut", "start"); f.text(18, 344, "Bits", 15, "mut", "start")
f.text(280, 384, "Today = 100. Counts the extra layers only, not smaller cells.", 14, "mut")
f.save(OUT + "nand-same-tools.svg")
