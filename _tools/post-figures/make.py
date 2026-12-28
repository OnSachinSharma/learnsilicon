"""python3 make.py : rewrites the figures for the three basics articles."""
import json, os
from sketch import Fig
here = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(here, "../../assets/img/posts/")
D = json.load(open(os.path.join(here, "data.json")))

# ---------- setup and hold ----------
f = Fig(300, "Data must be still from the setup time before the clock edge to the hold time after it")
f.raw('<rect x="190" y="42" width="150" height="196" style="fill:var(--orgf)"/>')
f.text(22, 92, "clock", 17, a="start", b=True)
f.line([(90, 110), (280, 110)], w=2.5); f.line([(280, 110), (280, 62)], "teal", 4, wob=.2); f.line([(280, 62), (540, 62)], w=2.5)
f.text(22, 192, "data", 17, a="start", b=True)
for y0, y1 in ((165, 210), (210, 165)):
    f.line([(90, y0), (128, y0), (152, y1), (385, y1), (409, y0), (540, y0)], w=2.5)
f.text(265, 193, "must not change", 17, "org", b=True)
f.line([(190, 42), (190, 238)], "org", 2, dash="5 5"); f.line([(340, 42), (340, 238)], "org", 2, dash="5 5"); f.line([(280, 114), (280, 238)], "teal", 2, dash="5 5")
f.arrow(192, 254, 278, 254, "org", both=True); f.arrow(282, 254, 338, 254, "org", both=True)
f.text(235, 278, "setup", 17, "org", b=True); f.text(312, 278, "hold", 17, "org", b=True)
f.text(280, 30, "clock edge: the flop samples here", 16, "teal")
f.text(120, 238, "free to\nchange", 15, "mut"); f.text(470, 238, "free to\nchange", 15, "mut")
f.save(OUT + "setup-hold-window.svg")

f = Fig(400, "Measured clock-to-Q delay of a SKY130 flip-flop rises sharply as data arrives close to the clock edge")
X = lambda t: 520 + t*2.1; Y = lambda d: 320 - (d-180)*2.0
f.raw(f'<rect x="{X(-91):.0f}" y="52" width="{520-X(-91):.0f}" height="268" style="fill:var(--redf)"/>')
for d in (200, 225, 250, 275, 300):
    f.raw(f'<line x1="80" x2="520" y1="{Y(d)}" y2="{Y(d)}" style="stroke:var(--grid)"/>'); f.text(72, Y(d)+5, str(d), 15, "mut", "end")
f.line([(80, 52), (80, 320), (520, 320)], wob=.5)
for t in (-200, -150, -100, -50, 0): f.text(X(t), 341, str(-t), 15, "mut")
pts = [(X(a), Y(c)) for a, b, c in D["ff"]["setup_f"] if b and -205 <= a]
f.curve(pts); [f.dot(x, y, 4.5, "teal") for x, y in pts]
f.line([(X(-109), 320), (X(-109), Y(209.9))], "org", 2.5, dash="6 5"); f.dot(X(-109), Y(209.9), 6, "org")
f.text(X(-113)-4, Y(209.9)-42, "10% slower here:\nsetup time = 109 ps", 16, "org", "end", True)
f.text(424, 150, "too late:\nold value\nstays", 17, "red", b=True)
f.text(140, Y(190)-14, "early: normal", 15, "teal", "start")
f.text(300, 366, "how early the data arrives before the clock edge (ps)", 16)
f.text(80, 32, "delay from clock edge to output (ps)", 16, a="start")
f.text(300, 389, "simulated: SKY130 dfxtp_1, data falling, 1.8 V, 27 °C", 13, "mut")
f.save(OUT + "setup-time-measured.svg")

f = Fig(250, "Launch flip-flop, logic, capture flip-flop, sharing one clock")
def flop(x, n, who):
    f.box(x, 62, 84, 92, "teal", "tealf"); f.text(x+42, 104, n, 20, b=True); f.text(x+42, 48, who, 16, "teal")
    f.line([(x+32, 154), (x+42, 140), (x+52, 154)], wob=.3)
    f.line([(x+42, 154), (x+42, 200)])
flop(46, "FF1", "launches"); flop(430, "FF2", "captures")
f.line([(218, 108), (232, 78), (262, 70), (292, 62), (322, 76), (344, 100), (338, 130), (306, 148), (270, 146), (234, 140), (218, 108)], "org", 2.2, "orgf")
f.text(281, 104, "logic", 18, b=True); f.text(281, 126, "(an adder)", 15, "mut")
f.arrow(130, 108, 214, 108); f.arrow(346, 108, 428, 108); f.arrow(8, 108, 44, 108); f.arrow(514, 108, 552, 108)
f.line([(20, 200), (472, 200)]); f.text(280, 192, "same clock", 16, "mut")
f.text(280, 232, "data starts at one edge and must be ready for the next", 16)
f.save(OUT + "setup-hold-path.svg")

f = Fig(330, "Setup compares a long path with the next edge, hold compares a short path with the same edge")
x0, s = 34, 0.44; P = lambda t: x0 + t*s
f.text(20, 28, "Setup check: is the slowest data in time?", 17, "teal", "start", True)
for a, b, c, t in ((0, 80, "tealf", "80"), (80, 700, "orgf", "slowest logic 620"), (700, 750, "redf", "50")):
    f.box(P(a), 48, (b-a)*s, 42, fill=c); f.text(P((a+b)/2), 75, t, 15)
f.line([(P(1020), 40), (P(1020), 116)], "teal", 3)
f.arrow(P(756), 69, P(1012), 69, "teal", both=True); f.text(P(884), 60, "270 spare", 16, "teal", b=True)
f.text(P(1020)+4, 136, "limit: next edge + skew = 1020", 15, "teal", "end")
f.text(P(0), 111, "clock-to-Q", 14, "mut", "start"); f.text(P(735), 111, "setup", 14, "mut")
h = 2.6; H = lambda t: x0 + t*h
f.text(20, 190, "Hold check: is the fastest data slow enough?", 17, "teal", "start", True)
f.box(H(0), 208, 80*h, 42, fill="tealf"); f.text(H(40), 235, "clock-to-Q 80", 15)
f.box(H(80), 208, 40*h, 42, fill="orgf"); f.text(H(100), 235, "logic 40", 15)
f.box(H(0), 262, 50*h, 32, "red", "redf"); f.text(H(25), 284, "hold 30 + skew 20", 13)
f.arrow(H(52), 278, H(119), 278, "teal", both=True); f.text(H(86), 306, "70 spare", 16, "teal", b=True)
f.line([(H(120), 204), (H(120), 292)], "teal", 2, dash="5 5")
f.text(H(124), 235, "new data arrives", 14, "mut", "start")
f.text(280, 325, "all times in picoseconds; the two bars use different scales", 13, "mut")
f.save(OUT + "setup-hold-budget.svg")

f = Fig(420, "Flow chart for fixing setup and hold violations")
f.box(150, 16, 260, 44, "ink", "pap"); f.text(280, 44, "Which check failed?", 18, b=True)
f.arrow(215, 62, 140, 98); f.arrow(345, 62, 420, 98)
f.box(16, 102, 254, 50, "org", "orgf"); f.text(143, 133, "Setup: data too slow", 18, b=True)
f.box(290, 102, 254, 50, "red", "redf"); f.text(417, 133, "Hold: data too fast", 18, b=True)
for x, c, L in ((16, "org", ("Use faster or bigger cells", "Simplify the logic", "Add a pipeline register", "Give it a later capture clock")),
             (290, "red", ("Add delay cells on\nthe short path", "Reduce the clock skew", "Re-check setup, since\nadded delay can hurt it"))):
    y = 184
    for i, t in enumerate(L):
        f.text(x+6, y, f"{i+1}.", 16, c, "start", True); f.text(x+28, y, t, 16, a="start"); y += 30 + 20*t.count("\n")
f.line([(280, 170), (280, 318)], "mut", 1.5, dash="4 6")
f.box(16, 328, 254, 74, "teal", "tealf"); f.text(143, 358, "Chip already made?\nA slower clock can save it", 16)
f.box(290, 328, 254, 74, "red", "pap"); f.text(417, 358, "Chip already made?\nA slower clock does nothing", 16)
f.save(OUT + "setup-hold-fix-flow.svg")

# ---------- inverter ----------
f = Fig(320, "A CMOS inverter: the PMOS pulls the output up and the NMOS pulls it down")
f.line([(190, 40), (270, 40)], w=3); f.text(230, 28, "supply, 1.8 V", 16)
f.line([(230, 40), (230, 78)]); f.line([(230, 122), (230, 198)]); f.line([(230, 242), (230, 276)])
for y in (78, 198):
    f.line([(230, y), (206, y)]); f.line([(230, y+44), (206, y+44)]); f.line([(206, y-4), (206, y+48)], w=3); f.line([(196, y), (196, y+44)], w=2.5)
f.raw('<circle cx="188" cy="100" r="6" style="fill:var(--pap);stroke:var(--ink);stroke-width:2"/>')
f.line([(182, 100), (130, 100), (130, 220), (196, 220)]); f.line([(130, 160), (74, 160)]); f.text(66, 166, "in", 18, a="end", b=True)
f.line([(230, 160), (300, 160)]); f.dot(230, 160); f.dot(130, 160); f.text(310, 166, "out", 18, a="start", b=True)
f.line([(208, 276), (252, 276)], w=3); f.line([(216, 284), (244, 284)], w=2.5); f.line([(224, 292), (236, 292)]); f.text(230, 314, "ground, 0 V", 16)
f.arrow(385, 142, 385, 66, "teal", 4); f.text(402, 88, "PMOS\npulls up", 18, "teal", "start", True)
f.arrow(385, 180, 385, 256, "org", 4); f.text(402, 222, "NMOS\npulls down", 18, "org", "start", True)
f.text(402, 158, "balanced at", 16, "mut", "start"); f.text(402, 178, "in = out", 16, "ink", "start", True)
f.save(OUT + "inverter-tug-of-war.svg")

f = Fig(430, "Simulated transfer curves for three PMOS widths, crossing the line where output equals input")
X = lambda v: 80 + v*245; Y = lambda v: 350 - v*165
for v in (0, .6, 1.2, 1.8):
    f.raw(f'<line x1="80" x2="{X(1.8)}" y1="{Y(v)}" y2="{Y(v)}" style="stroke:var(--grid)"/>'); f.text(70, Y(v)+5, str(v), 15, "mut", "end"); f.text(X(v), 372, str(v), 15, "mut")
f.line([(80, 48), (80, 350), (525, 350)], wob=.5)
f.line([(X(0), Y(0)), (X(1.8), Y(1.8))], "mut", 2, dash="6 6"); f.text(X(1.5), Y(1.6)-10, "out = in", 16, "mut", "end")
for k, c, w in (("0.5", "red", 2.5), ("2", "teal", 3.5), ("8", "org", 2.5)):
    vm, x, y = D["inv"][k]; f.curve([(X(a), Y(b)) for a, b in zip(x, y)], c, w); f.dot(X(vm), Y(vm), 6, c)
f.text(X(1.04), Y(.60), "PMOS width / NMOS width", 15, "mut", "start")
for i, (k, c) in enumerate((("0.5", "red"), ("2", "teal"), ("8", "org"))):
    f.dot(X(1.08), Y(.47)+i*22-5, 6, c); f.text(X(1.12), Y(.47)+i*22, f"{k}:  switches at {D['inv'][k][0]:.2f} V", 16, a="start")
f.text(302, 398, "input voltage (V)", 16); f.text(80, 30, "output voltage (V)", 16, a="start")
f.text(302, 420, "simulated: SKY130, NMOS 1 micron wide, 1.8 V, 27 °C", 13, "mut")
f.save(OUT + "inverter-vtc.svg")

f = Fig(400, "Switching threshold against width ratio: sixteen times more width moves it only 0.15 V")
X = lambda r: 84 + r*54; Y = lambda v: 320 - (v-.7)*800
for v in (.7, .8, .9, 1.0):
    f.raw(f'<line x1="84" x2="525" y1="{Y(v)}" y2="{Y(v)}" style="stroke:var(--grid)"/>'); f.text(74, Y(v)+5, f"{v:.1f}", 15, "mut", "end")
f.line([(84, 52), (84, 320), (525, 320)], wob=.5)
f.line([(84, Y(.9)), (525, Y(.9))], "org", 2, dash="6 5"); f.text(100, Y(.9)-9, "half the supply = 0.9 V", 15, "org", "start")
for r in (1, 2, 3, 4, 5, 6, 8): f.text(X(r), 341, str(r), 15, "mut")
pts = [(X(float(k)), Y(v[0])) for k, v in D["inv"].items()]; f.curve(pts); [f.dot(x, y, 5, "teal") for x, y in pts]
f.text(X(2)+8, Y(.8698)+26, "ratio 2: 0.87 V", 16, "teal", "start", True); f.text(X(8), Y(.9447)-14, "0.94 V", 16, "teal", "end", True); f.text(X(.5)+12, Y(.7953)+8, "0.80 V", 16, "teal", "start", True)
f.text(300, 366, "PMOS width divided by NMOS width", 16); f.text(84, 32, "switching threshold (V)", 16, a="start")
f.text(300, 389, "simulated: SKY130, NMOS 1 micron wide, 1.8 V, 27 °C", 13, "mut")
f.save(OUT + "inverter-vm-vs-ratio.svg")

# ---------- chiplets ----------
f = Fig(370, "The same defects ruin three of four big dies but only three of sixteen small ones")
bad = [(0, 1), (1, 3), (3, 0)]; S = 56
for ox, big in ((22, True), (314, False)):
    f.text(ox+112, 32, "4 big dies" if big else "16 small dies", 19, b=True)
    n, q = (2, 2*S) if big else (4, S)
    for i in range(n):
        for j in range(n):
            hit = any((a//2, b//2) == (i, j) if big else (a, b) == (i, j) for a, b in bad)
            g = 3 if not big else 4
            f.box(ox+i*q+g, 48+j*q+g, q-2*g, q-2*g, "red" if hit else "teal", "redf" if hit else "tealf")
    for a, b in bad:
        x, y = ox+a*S+30, 48+b*S+26
        f.line([(x-6, y-6), (x+6, y+6)], "red", 3.5, wob=.2); f.line([(x+6, y-6), (x-6, y+6)], "red", 3.5, wob=.2)
f.text(134, 302, "1 of 4 works", 19, "red", b=True); f.text(426, 302, "13 of 16 work", 19, "teal", b=True)
f.text(280, 162, "same\n3 specks", 14, "mut")
f.text(280, 338, "Same silicon, same three defects (red crosses).", 16); f.text(280, 359, "A defect costs you the whole die it lands on.", 16)
f.save(OUT + "chiplet-yield.svg")

f = Fig(520, "Three ways to join chiplets: on a normal package, through a silicon bridge or interposer, and stacked")
def die(x, y, w, t, c="tealf", h=40): f.box(x, y, w, h, "teal", c); f.text(x+w/2, y+h/2+6, t, 16)
def bumps(x, y, w, n, r): [f.dot(x+w*(i+.5)/n, y, r, "mut") for i in range(n)]
f.text(20, 30, "1. Side by side on a normal package", 18, "teal", "start", True)
die(60, 48, 180, "chiplet A"); die(320, 48, 180, "chiplet B"); bumps(60, 95, 180, 9, 5); bumps(320, 95, 180, 9, 5)
f.box(30, 102, 500, 30, "org", "orgf"); f.text(440, 123, "package substrate", 15)
f.line([(222, 108), (338, 108)], "red", 3.5)
f.text(30, 156, "Cheapest. Bumps 100 to 130 microns apart, links up to 25 mm.", 15, "mut", "start")
f.text(20, 200, "2. Side by side on a slice of silicon", 18, "teal", "start", True)
die(60, 218, 212, "chiplet A"); die(288, 218, 212, "chiplet B"); bumps(60, 263, 212, 20, 3); bumps(288, 263, 212, 20, 3)
f.box(46, 268, 468, 24, "ink", "grid"); f.text(280, 286, "silicon interposer (or a small bridge)", 15); bumps(46, 298, 468, 20, 5)
f.box(30, 304, 500, 26, "org", "orgf"); f.text(280, 323, "package substrate", 15)
f.text(30, 354, "Denser. Bumps 25 to 55 microns apart, links up to 2 mm.", 15, "mut", "start")
f.text(20, 398, "3. Stacked", 18, "teal", "start", True)
die(180, 390, 200, "chiplet B", h=32); f.line([(180, 424), (380, 424)], "red", 3, dash="2 4", wob=.1); die(180, 426, 200, "chiplet A", h=32); bumps(180, 464, 200, 10, 5)
f.box(130, 470, 300, 22, "org", "orgf"); f.text(280, 487, "package substrate", 14)
f.text(30, 512, "Densest: contacts under 25 microns apart. Heat is harder to remove.", 15, "mut", "start")
f.save(OUT + "chiplet-joining.svg")

f = Fig(500, "Flow chart: should this chip be split into chiplets")
def q(y, t, ans):
    f.box(20, y, 300, 62, "ink", "pap"); f.text(170, y+26, t, 16)
    f.arrow(322, y+31, 378, y+31, "teal"); f.text(349, y+22, "yes", 15, "teal", b=True)
    f.box(382, y, 164, 62, "teal", "tealf"); f.text(464, y+26, ans, 15)
q(20, "Is it bigger than one exposure\nallows (about 858 mm²)?", "You have\nto split it")
q(128, "Is it large and on a new,\ncostly process?", "Splitting often\npays")
q(236, "Can some blocks stay on an\nolder process, or be reused?", "Splitting may\npay: do the sums")
for y in (84, 192, 300): f.arrow(170, y, 170, y+42); f.text(184, y+26, "no", 15, "mut", "start", True)
f.box(20, 346, 300, 56, "org", "orgf"); f.text(170, 380, "Keep it as one die", 18, b=True)
f.text(280, 440, "Every \"yes\" still has to beat the added cost of\npackaging, die-to-die links and extra testing.", 16)
f.save(OUT + "chiplet-decision.svg")
