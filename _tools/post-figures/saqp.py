"""python3 saqp.py : quadruple patterning figure for the CXMT article (29 Dec 2026).
Units: L = one final line = 11.95 nm. Printed line 3L wide, pitch 8L; both sidewall layers are L thick."""
import os
from sketch import Fig
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../assets/img/posts/")
f = Fig(520, "Self-aligned quadruple patterning: one printed line becomes four lines")
U = 15.0; X = lambda l: 178 + l*U
def bars(y, items, h=46):
    f.line([(X(-3), y), (X(22), y)], "mut", 2, wob=.4)
    for a, b, c, fl in items:
        f.box(X(a), y-h, (b-a)*U, h, c, fl, 1.8)
M = [0, 8, 16]                       # left edge of each printed line
mand = [(m, m+3, "ink", "grid") for m in M]
s1 = [(a, a+1, "teal", "tealf") for m in M for a in (m-1, m+3)]
s2 = [(a+d, a+d+1, "org", "orgf") for (a, *_), in zip(s1) for d in (-1, 1)]
def label(y, n, t): f.text(14, y-30, n, 18, "teal", "start", True); f.text(14, y-10, t, 14, "ink", "start")
label(112, "1. Print", "with the scanner"); bars(112, mand)
f.arrow(X(0), 50, X(8), 50, "mut", both=True); f.text(X(4), 40, "95.6 nm, easy to print", 15, "mut")
label(204, "2. Coat", "the sides"); bars(204, mand + s1)
label(296, "3. Remove", "the first lines"); bars(296, s1)
label(388, "4. Coat again", "both sides"); bars(388, s1 + s2)
label(480, "5. Remove", "the middle"); bars(480, s2)
f.arrow(X(2), 496, X(4), 496, "org", both=True); f.text(X(5), 504, "23.9 nm: four lines for each printed one", 15, "org", "start")
f.save(OUT + "saqp-steps.svg")
