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

# ---------- blocking vs non-blocking ----------
f = Fig(400, "One clock edge: with blocking assignment the 1 reaches all three registers, with non-blocking it moves one place")
def row(y, label, vals, c, note):
    f.text(20, y-14, label, 17, c, "start", True)
    f.text(30, y+35, "d = 1", 17, a="start")
    f.arrow(80, y+29, 112, y+29)
    for i, v in enumerate(vals):
        x = 116+i*110; f.box(x, y, 74, 58, "teal" if v else "ink", "tealf" if v else "pap")
        f.text(x+37, y+22, f"q{i+1}", 14, "mut"); f.text(x+37, y+47, str(v), 22, b=True)
        if i < 2: f.arrow(x+76, y+29, x+106, y+29)
    f.text(428, y+24, note, 16, c, "start", True)
row(46, "Before the clock edge", (0, 0, 0), "mut", "all empty")
row(172, "After one edge, written with  =", (1, 1, 1), "red", "wrong: ran\nstraight through")
row(298, "After one edge, written with  <=", (1, 0, 0), "teal", "right: moved\none place")
f.save(OUT + "nba-shift-register.svg")

f = Fig(400, "Inside one time step the simulator first reads and does blocking updates, then does all non-blocking updates")
f.text(280, 30, "What the simulator does at one clock edge", 18, b=True)
f.box(40, 50, 480, 118, "org", "orgf"); f.text(60, 78, "Phase 1: read and compute", 18, "org", "start", True)
f.text(60, 106, "=   works out the value and stores it now", 17, a="start")
f.text(60, 132, "<=  works out the value and keeps it on a list", 17, a="start")
f.text(60, 156, "Blocks may run in any order here.", 15, "mut", "start")
f.arrow(280, 172, 280, 208); f.text(294, 196, "only when phase 1 is completely done", 15, "mut", "start")
f.box(40, 214, 480, 88, "teal", "tealf"); f.text(60, 242, "Phase 2: update together", 18, "teal", "start", True)
f.text(60, 270, "<=  every value on the list is stored", 17, a="start"); f.text(60, 292, "Order no longer matters: all reading is over.", 15, "mut", "start")
f.arrow(280, 306, 280, 340); f.box(150, 346, 260, 38); f.text(280, 371, "time moves on", 17)
f.save(OUT + "nba-two-phases.svg")

f = Fig(330, "Two clocked blocks run in either order: blocking gives two different answers, non-blocking gives one")
f.text(280, 28, "Start: d = 1, q1 = 0, q2 = 0. What is q2 after one edge?", 17, b=True)
for x, t, c in ((250, "written with  =", "red"), (430, "written with  <=", "teal")): f.text(x, 66, t, 17, c, b=True)
for y, t, a, b in ((82, "q1 block\nruns first", 0, 0), (172, "q2 block\nruns first", 0, 0)):
    f.text(24, y+34, t, 17, a="start")
r = D["race"]
for y, k in ((82, "q1_first"), (172, "q2_first")):
    f.box(180, y, 140, 72, "red", "redf"); f.text(250, y+46, f"q2 = {r['blocking'][k]}", 22, b=True)
    f.box(360, y, 140, 72, "teal", "tealf"); f.text(430, y+46, f"q2 = {r['nonblocking'][k]}", 22, b=True)
f.text(250, 276, "depends on luck", 17, "red", b=True); f.text(430, 276, "always the same", 17, "teal", b=True)
f.text(280, 312, "results from Icarus Verilog, same code with the two blocks swapped", 14, "mut")
f.save(OUT + "nba-race.svg")

f = Fig(300, "Flow chart: clocked block uses non-blocking, combinational block uses blocking")
f.box(130, 16, 300, 56); f.text(280, 40, "Does the always block wait for\na clock edge (posedge)?", 16)
f.arrow(210, 74, 140, 112); f.arrow(350, 74, 420, 112); f.text(146, 94, "yes", 16, "teal", b=True); f.text(414, 94, "no", 16, "org", b=True)
f.box(20, 116, 240, 84, "teal", "tealf"); f.text(140, 146, "Use  <=  everywhere in it", 18, b=True); f.text(140, 176, "it builds flip-flops", 16)
f.box(300, 116, 240, 84, "org", "orgf"); f.text(420, 146, "Use  =  everywhere in it", 18, b=True); f.text(420, 176, "it builds plain logic", 16)
f.text(280, 240, "In both cases: never mix the two in one block,", 16); f.text(280, 262, "and set each signal from one block only.", 16)
f.save(OUT + "nba-which-one.svg")

# ---------- clock domain crossing ----------
f = Fig(290, "A ball balanced on a hill between two valleys marked 0 and 1")
import math
pts = [(60+i*4.4, 190-95*math.exp(-((i-50)/13)**2)-0.018*(i-50)**2) for i in range(101)]
f.curve(pts, "ink", 3); f.raw(f'<circle cx="280" cy="80" r="14" style="fill:var(--orgf);stroke:var(--org);stroke-width:2.5"/>')
f.arrow(258, 86, 200, 140, "org", dash="5 5"); f.arrow(302, 86, 360, 140, "org", dash="5 5")
f.text(280, 48, "balanced: neither 0 nor 1 yet", 17, "org", b=True)
f.text(150, 216, "settles to 0", 18, "teal", b=True); f.text(410, 216, "settles to 1", 18, "teal", b=True)
f.text(280, 250, "It always falls in the end. You cannot know which side,", 16); f.text(280, 272, "or exactly how long it will take.", 16)
f.save(OUT + "cdc-ball-on-hill.svg")

f = Fig(400, "Measured: output delay grows steadily each time data lands ten times closer to the tipping point")
X = lambda d: 90 + (1.3-math.log10(d))*150; Y = lambda v: 320-(v-150)*.72
for v in (200, 300, 400, 500):
    f.raw(f'<line x1="84" x2="525" y1="{Y(v)}" y2="{Y(v)}" style="stroke:var(--grid)"/>'); f.text(76, Y(v)+5, str(v), 15, "mut", "end")
f.line([(84, 52), (84, 320), (525, 320)], wob=.5)
for d, t in ((10, "10"), (1, "1"), (.1, "0.1")): f.text(X(d), 341, t, 15, "mut")
f.line([(84, Y(191)), (525, Y(191))], "mut", 2, dash="6 5"); f.text(520, Y(191)+22, "normal delay, 191 ps", 15, "mut", "end")
pts = [(X(d), Y(v)) for d, v in D["tau"]]; f.curve(pts); [f.dot(x, y, 5, "teal") for x, y in pts]
f.text(X(.7)-26, Y(425), "each step closer\ncosts more time", 17, "teal", b=True)
f.text(84, 32, "delay from clock edge to output (ps)", 16, a="start")
f.text(304, 366, "distance from the tipping point (ps), closer to the right", 16)
f.text(304, 389, "simulated: SKY130 dfxtp_1, data falling, 1.8 V, 27 °C", 13, "mut")
f.save(OUT + "cdc-settling-time.svg")

f = Fig(300, "Two-flop synchronizer: a flop in clock domain A feeds two flops in series in clock domain B")
f.raw('<rect x="14" y="44" width="168" height="196" rx="10" style="fill:var(--orgf)"/><rect x="196" y="44" width="350" height="196" rx="10" style="fill:var(--tealf)"/>')
f.text(98, 68, "clock A", 17, "org", b=True); f.text(371, 68, "clock B", 17, "teal", b=True)
for x, n, c in ((64, "FF", "org"), (232, "FF1", "teal"), (400, "FF2", "teal")):
    f.box(x, 92, 74, 80, c); f.text(x+37, 130, n, 18, b=True); f.line([(x+28, 172), (x+37, 160), (x+46, 172)], wob=.3); f.line([(x+37, 172), (x+37, 208)])
f.line([(40, 208), (101, 208)], "org"); f.line([(214, 208), (437, 208)], "teal")
f.arrow(26, 132, 62, 132); f.arrow(140, 132, 230, 132); f.arrow(308, 132, 398, 132, "org", 3); f.arrow(476, 132, 536, 132)
f.text(269, 232, "may wobble", 15, "org", b=True); f.text(353, 102, "one clock\nto settle", 15, "org", b=True); f.text(437, 232, "safe to use", 15, "teal", b=True)
f.text(280, 270, "The crossing wire comes straight from a flop,", 16); f.text(280, 291, "with no logic on it.", 16)
f.save(OUT + "cdc-two-flop.svg")

f = Fig(350, "Counting from 7 to 8 changes four binary bits, so a wrong mix can be captured. Gray code changes one bit")
f.text(20, 32, "Counting from 7 to 8 in binary: four bits change", 17, "red", "start", True)
def bits(x, y, s, old, c0="ink"):
    for i, b in enumerate(s):
        ch = b != old[i]; f.box(x+i*32, y, 28, 34, "org" if ch else c0, "orgf" if ch else "pap", 1.8); f.text(x+14+i*32, y+24, b, 18, b=True)
bits(24, 50, "0111", "0111"); f.arrow(158, 67, 196, 67); bits(204, 50, "1000", "0111")
f.text(20, 112, "Sampled mid-change, each bit may be old or new:", 16, a="start")
for i, (s, n) in enumerate((("0000", "0"), ("1111", "15"), ("1010", "10"))):
    x = 24+i*178; f.box(x-6, 124, 138, 66, "red", "redf"); bits(x, 130, s, s); f.text(x+62, 184, f"reads {n}", 14, "red")
f.line([(20, 212), (540, 212)], "mut", 1.3, dash="4 6")
f.text(20, 244, "The same step in Gray code: one bit changes", 17, "teal", "start", True)
bits(24, 262, "0100", "0100"); f.arrow(158, 279, 196, 279); bits(204, 262, "1100", "0100")
f.text(352, 274, "reads 7 or 8,", 17, "teal", "start", True); f.text(352, 296, "never anything else", 17, "teal", "start", True)
f.text(280, 334, "orange = the bits that change", 14, "mut")
f.save(OUT + "cdc-gray-code.svg")

f = Fig(440, "Flow chart for choosing a clock domain crossing method")
f.box(130, 14, 300, 44); f.text(280, 42, "What are you sending across?", 18, b=True)
R = (("One slow control bit", "Two-flop\nsynchronizer"), ("One short pulse", "Turn it into a level that\nflips, then synchronize it"), ("A counter value\n(goes up by one)", "Gray code, then a\nsynchronizer on every bit"),
     ("A whole word,\nnow and then", "Handshake: hold the word,\nsynchronize only \"ready\""), ("A steady stream\nof words", "Asynchronous FIFO"))
f.line([(30, 36), (130, 36)]); f.line([(30, 36), (30, 396)])
for i, (a, b) in enumerate(R):
    y = 74+i*72; f.arrow(30, y+28, 54, y+28); f.box(58, y, 186, 56, "org", "orgf"); f.arrow(248, y+28, 288, y+28, "teal"); f.box(292, y, 254, 56, "teal", "tealf")
    for x, t in ((151, a), (419, b)): f.text(x, y+(25 if "\n" in t else 34), t, 16)
f.save(OUT + "cdc-which-method.svg")

# ---------- bandgap ----------
def axes(f, x0, x1, y0, y1, X, Y, xt, yt, xl, yl, foot, fx=str, fy=str):
    for v in yt:
        f.raw(f'<line x1="{x0}" x2="{x1}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" style="stroke:var(--grid)"/>'); f.text(x0-10, Y(v)+5, fy(v), 15, "mut", "end")
    f.line([(x0, y0), (x0, y1), (x1, y1)], wob=.5)
    for v in xt: f.text(X(v), y1+21, fx(v), 15, "mut")
    f.text((x0+x1)/2, y1+46, xl, 16); f.text(x0, y0-20, yl, 16, a="start"); f.text((x0+x1)/2, y1+69, foot, 13, "mut")
f = Fig(410, "One voltage falls with temperature, a second rises, and their sum stays almost flat")
X = lambda t: 84+(t+40)*2.67; Y = lambda v: 330-v*195
axes(f, 84, 525, 52, 330, X, Y, (-40, 0, 40, 80, 125), (0, .4, .8, 1.2), "temperature (°C)", "voltage (V)", "simulated: SKY130 bipolar transistors, ideal amplifier")
f.curve([(X(t), Y(a)) for t, a, b in D["bgparts"]], "org"); f.curve([(X(t), Y(9.75*b)) for t, a, b in D["bgparts"]], "red"); f.curve([(X(t), Y(v)) for t, v in D["bg"]["9.75"]], "teal", 4)
f.text(X(45), Y(1.22)-14, "the sum: about 1.23 V, nearly flat", 18, "teal", b=True)
f.text(X(-32), Y(.80)-16, "base-emitter voltage: falls", 16, "org", "start", True); f.text(X(-32), Y(.40)+26, "small difference x 9.75: rises", 16, "red", "start", True)
f.save(OUT + "bandgap-sum.svg")

f = Fig(400, "Bandgap core: an amplifier drives two equal resistors, one feeding a single transistor and one feeding a resistor and eight transistors")
f.line([(130, 300), (130, 60), (400, 60)]); f.line([(290, 60), (290, 100)]); f.dot(290, 60)
f.dot(130, 60); f.arrow(400, 60, 490, 60); f.dot(400, 60, 4); f.text(496, 50, "output", 17, "teal", b=True); f.text(496, 84, "1.23 V", 17, "teal", b=True)
for x in (130, 290): f.box(x-13, 92, 26, 60, "ink", "pap")
f.text(104, 128, "R2", 17, a="end"); f.text(264, 128, "R2", 17, a="end")
f.line([(290, 152), (290, 212)]); f.box(277, 212, 26, 46, "red", "redf"); f.text(264, 240, "R1", 17, "red", "end", True); f.line([(290, 258), (290, 300)])
for x, t in ((130, "1"), (290, "8")):
    f.box(x-30, 300, 60, 40, "org", "orgf"); f.text(x, 326, f"Q x {t}", 17, b=True); f.line([(x, 340), (x, 358)]); f.line([(x-20, 358), (x+20, 358)], w=3)
f.dot(130, 180); f.dot(290, 180); f.line([(400, 60), (400, 142)]); f.line([(370, 210), (430, 210), (400, 142), (370, 210)], "teal", 2.5, "tealf")
f.line([(130, 180), (238, 180), (238, 278), (386, 278), (386, 212)], "mut"); f.line([(290, 180), (340, 180), (340, 250), (414, 250), (414, 212)], "mut")
f.text(400, 200, "amp", 14); f.text(440, 160, "keeps the two\ndots equal", 16, "teal", "start", True)
f.text(340, 322, "R1 carries the\nsmall difference", 16, "red", "start", True)
f.text(30, 384, "Q x 8 means eight equal transistors side by side", 15, "mut", "start")
f.save(OUT + "bandgap-circuit.svg")

f = Fig(410, "Output against temperature for three resistor ratios: too small falls, too large rises, right one is a shallow arch")
X = lambda t: 92+(t+40)*2.62; Y = lambda v: 330-(v-1.12)*1300
axes(f, 92, 525, 52, 330, X, Y, (-40, 0, 40, 80, 125), (1.15, 1.2, 1.25, 1.3), "temperature (°C)", "output voltage (V), zoomed in", "simulated: SKY130 bipolar transistors, ideal amplifier", fy=lambda v: f"{v:.2f}")
for k, c, w, t, x, dy in (("8.5", "org", 2.5, "ratio 8.5: too small", 10, -12), ("9.75", "teal", 4, "ratio 9.75: just right", 60, -14), ("11", "red", 2.5, "ratio 11: too large", 20, -14)):
    P_ = D["bg"][k]; f.curve([(X(a), Y(b)) for a, b in P_], c, w)
f.text(X(20), Y(1.30)-22, "ratio 11: too large", 16, "red", b=True); f.text(X(82), Y(1.2275)+22, "ratio 9.75: just right", 16, "teal", b=True); f.text(X(0), Y(1.163)+34, "ratio 8.5: too small", 16, "org", b=True)
f.save(OUT + "bandgap-ratio.svg")

f = Fig(380, "Flow chart for a bandgap output that is wrong")
f.box(130, 14, 300, 44); f.text(280, 42, "The output looks wrong. How?", 18, b=True)
f.line([(30, 36), (130, 36)]); f.line([(30, 36), (30, 338)])
for i, (a, b) in enumerate((("Stuck near 0 V", "It never started: check\nthe start-up circuit"), ("Falls as it gets hotter", "Ratio R2/R1 is too small"), ("Rises as it gets hotter", "Ratio R2/R1 is too large"), ("Flat, but tens of\nmillivolts off", "Amplifier offset, or\nmismatched parts"))):
    y = 78+i*76; f.arrow(30, y+29, 54, y+29); f.box(58, y, 190, 58, "org", "orgf"); f.arrow(252, y+29, 292, y+29, "teal"); f.box(296, y, 250, 58, "teal", "tealf")
    for x, t in ((153, a), (421, b)): f.text(x, y+(26 if "\n" in t else 35), t, 16)
f.save(OUT + "bandgap-debug-flow.svg")

# ---------- LDO ----------
f = Fig(350, "LDO: a pass transistor between input and output, controlled by an amplifier that compares a fraction of the output with a reference")
f.arrow(20, 80, 196, 80, w=3); f.text(24, 62, "input, 1.8 V", 17, a="start")
f.box(200, 52, 120, 56, "teal", "tealf"); f.text(260, 76, "pass transistor", 16, b=True); f.text(260, 97, "(the valve)", 14, "mut")
f.arrow(324, 80, 540, 80, w=3); f.text(536, 62, "output, 1.2 V", 17, a="end")
f.line([(400, 80), (400, 118)]); f.dot(400, 80); f.box(387, 118, 26, 50); f.text(424, 148, "R1", 17, a="start"); f.line([(400, 168), (400, 214)]); f.box(387, 214, 26, 50); f.text(424, 244, "R2", 17, a="start"); f.line([(400, 264), (400, 284)]); f.line([(380, 284), (420, 284)], w=3)
f.dot(400, 191); f.line([(300, 156), (300, 226), (220, 191), (300, 156)], "org", 2.5, "orgf"); f.text(274, 196, "amp", 15)
f.line([(400, 191), (340, 191), (340, 174), (302, 174)]); f.arrow(220, 191, 220, 112, "org"); f.text(208, 156, "opens or\ncloses", 15, "org", "end")
f.line([(302, 210), (330, 210), (330, 268)]); f.text(300, 288, "reference 0.6 V", 16, "teal", b=True)
f.line([(480, 80), (480, 150)]); f.dot(480, 80); f.line([(462, 150), (498, 150)], w=3); f.line([(462, 160), (498, 160)], w=3); f.line([(480, 160), (480, 196)]); f.line([(464, 196), (496, 196)], w=3); f.text(506, 160, "Cout", 16, a="start")
f.text(280, 330, "The amplifier keeps the middle of R1 and R2 at 0.6 V.", 16)
f.save(OUT + "ldo-loop.svg")

f = Fig(330, "The control loop: load takes more, output dips, amplifier notices, valve opens, output recovers")
S5 = ((20, 40, "1. The chip suddenly\nneeds more current"), (300, 40, "2. The output\ndips a little"), (300, 200, "3. The amplifier sees\nthe dip"), (20, 200, "4. It opens the valve\nand current rises"))
for i, (x, y, t) in enumerate(S5): f.box(x, y, 240, 76, "org" if i < 2 else "teal", "orgf" if i < 2 else "tealf"); f.text(x+120, y+34, t, 17)
f.arrow(264, 78, 296, 78); f.arrow(420, 120, 420, 196); f.arrow(296, 238, 264, 238); f.arrow(140, 196, 140, 120, "teal")
f.text(152, 162, "5. the output recovers", 16, "teal", "start", True)
f.text(280, 312, "All of this takes a few microseconds or less.", 15, "mut")
f.save(OUT + "ldo-loop-steps.svg")

f = Fig(410, "Output against input voltage: flat at 1.2 V until the input gets too close, then it falls with the input, sooner at heavy load")
X = lambda v: 84+(v-1.1)*1100; Y = lambda v: 330-(v-1.0)*1080
axes(f, 84, 525, 52, 330, X, Y, (1.1, 1.2, 1.3, 1.4, 1.5), (1.0, 1.1, 1.2), "input voltage (V)", "output voltage (V)", "simulated: SKY130 PMOS pass transistor, 4 mm wide in total")
f.line([(X(1.1), Y(1.1)), (X(1.22), Y(1.22))], "mut", 2, dash="6 5"); f.text(X(1.212), Y(1.228), "output = input", 14, "mut", "end")
for k, c in (("1", "teal"), ("40", "org")): f.curve([(X(a), Y(b)) for a, b in D["drop"][k] if b >= 1.0 and a >= 1.1], c, 3.2)
f.text(X(1.4), Y(1.2)-14, "regulating: steady 1.2 V", 17, "teal", b=True)
f.text(X(1.235), Y(1.125), "dropout: the valve is fully open", 17, "org", "start", True); f.text(X(1.235), Y(1.095), "and cannot open any further", 15, "mut", "start")
f.text(X(1.235), Y(1.055), "teal: 1 mA load", 16, "teal", "start"); f.text(X(1.235), Y(1.03), "orange: 40 mA load", 16, "org", "start")
f.save(OUT + "ldo-dropout.svg")

f = Fig(410, "Output after a sudden load step: a slow gate driver rings, a fast one settles smoothly")
X = lambda t: 96+(t-18)*30.6; Y = lambda v: 300-(v-1196)*28
axes(f, 96, 525, 52, 330, X, Y, (18, 20, 25, 30), (1196, 1198, 1200, 1202, 1204), "time (microseconds)", "output voltage (mV), zoomed in", "simulated: load jumps from 0.1 mA to 20 mA at 20 µs, 1 µF".replace("µs", "microseconds").replace("1 µF", "1 microfarad"))
f.curve([(X(t), Y(1000*v)) for t, v in D["step"]["100000"]], "red", 2.2); f.curve([(X(t), Y(1000*v)) for t, v in D["step"]["5000"]], "teal", 3.4)
f.text(X(26.7), Y(1203), "red: slow gate driver, rings", 17, "red", b=True); f.text(X(26.7), Y(1197), "teal: fast gate driver, settles", 17, "teal", b=True)
f.save(OUT + "ldo-ringing.svg")

f = Fig(330, "Flow chart: LDO or switching regulator")
f.box(90, 14, 380, 60); f.text(280, 38, "Is the output close to the input,\nor is the current small?", 17)
f.arrow(190, 76, 140, 112); f.arrow(370, 76, 420, 112); f.text(146, 96, "yes", 16, "teal", b=True); f.text(414, 96, "no", 16, "org", b=True)
f.box(20, 116, 240, 86, "teal", "tealf"); f.text(140, 146, "Use an LDO", 19, b=True); f.text(140, 172, "quiet, small, few parts", 16)
f.box(300, 116, 240, 86, "org", "orgf"); f.text(420, 146, "Use a switching regulator", 18, b=True); f.text(420, 172, "wastes less power as heat", 16)
f.arrow(420, 204, 420, 240); f.box(300, 244, 240, 66, "teal", "tealf"); f.text(420, 270, "Is the load sensitive to noise?\nAdd an LDO after it", 16)
f.save(OUT + "ldo-or-switcher.svg")

# ---------- ASIC flow ----------
f = Fig(610, "The ASIC flow: specification, RTL, simulation, synthesis, place and route, sign-off, tape-out, with the file each step hands over")
ST = (("1. Specification", "decide what the chip must do", "a written plan", "org"), ("2. RTL design", "describe it in Verilog", "count4.v", "org"), ("3. Verification", "simulate: does it do the job?", "tested RTL", "org"),
      ("4. Synthesis", "turn the code into gates", "netlist (list of gates)", "teal"), ("5. Place and route", "give every gate a place, add wires", "layout", "teal"), ("6. Sign-off", "check everything again", "clean reports", "red"), ("7. Tape-out", "send it to the factory", "GDSII file", "red"))
for i, (a, b, c, col) in enumerate(ST):
    y = 46+i*78; f.box(66, y, 262, 56, col, col+"f"); f.text(197, y+23, a, 18, b=True); f.text(197, y+45, b, 15)
    f.arrow(332, y+28, 372, y+28, "mut"); f.text(380, y+34, c, 16, "ink", "start")
    if i < 6: f.arrow(197, y+58, 197, y+76)
f.text(197, 30, "what you do", 16, "mut"); f.text(380, 30, "what you hand over", 16, "mut", "start")
f.line([(62, 230), (30, 230), (30, 152)], "red", 2, dash="6 5"); f.arrow(30, 152, 62, 152, "red"); f.line([(62, 464), (14, 464), (14, 386)], "red", 2, dash="6 5"); f.arrow(14, 386, 62, 386, "red")
f.text(280, 600, "dashed red: a problem was found, so go back and fix it", 15, "red")
f.save(OUT + "asic-flow-map.svg")

f = Fig(420, "Synthesis turns the counter into 7 logic gates and 4 flip-flops, one row for each bit")
f.text(150, 28, "7 logic gates", 17, "org", b=True); f.text(420, 28, "4 flip-flops", 17, "teal", b=True)
RW = (("bit 0", None, "XOR"), ("bit 1", "NAND, 2 inputs", "XNOR"), ("bit 2", "NAND, 3 inputs", "XNOR"), ("bit 3", "NAND, 4 inputs", "XNOR"))
for i, (b, n, x) in enumerate(RW):
    y = 48+i*76; f.text(16, y+31, b, 17, a="start", b=True)
    if n: f.box(70, y, 132, 50, "org", "orgf"); f.text(136, y+31, n, 16); f.arrow(204, y+25, 234, y+25)
    f.box(238, y, 82, 50, "org", "orgf"); f.text(279, y+31, x, 17); f.arrow(322, y+25, 366, y+25)
    f.box(370, y, 100, 50, "teal", "tealf"); f.text(420, y+31, "flip-flop", 17); f.arrow(472, y+25, 500, y+25); f.text(504, y+31, f"count[{i}]", 14, a="start")
f.text(280, 372, "NAND: are all the lower bits 1, and is enable 1?", 16); f.text(280, 397, "XOR and XNOR: if so, flip this bit.", 16)
f.save(OUT + "asic-gates.svg")

G = D["count4"]; f = Fig(660, "The real layout of the counter in four steps: floorplan with power lines, placed cells, clock tree, and routed wires")
S = 10.3; KIND = lambda n: "teal" if n.startswith("dfrtp") else ("red" if n == "clkbuf_4" else ("org" if n[:4] in ("nand", "xnor", "xor2") else ("mut" if n.startswith("clkbuf") else None)))
def panel(ox, oy, t, lay):
    X = lambda v: ox+v*S; Y = lambda v: oy+(24.48-v)*S
    R = lambda r, st: f.raw(f'<rect x="{X(r[0]):.1f}" y="{Y(r[3]):.1f}" width="{(r[2]-r[0])*S:.1f}" height="{(r[3]-r[1])*S:.1f}" style="{st}"/>')
    f.text(ox+121, oy-12, t, 17, b=True); f.box(ox, oy, 23.46*S, 24.48*S, "ink", "pap")
    if "cells" in lay:
        for n, k, x, y, w in G["cells"]:
            c = KIND(k)
            if c == "red" and "clk" not in lay: continue
            if c: R((x, y, x+w, y+2.72), f"fill:var(--{c}f);stroke:var(--{c});stroke-width:1.2" if c != "mut" else "fill:var(--grid);stroke:var(--mut);stroke-width:1.2")
    if "power" in lay:
        for k in ("m1", "m4"):
            for r in G[k]:
                if r[0] in ("VDD", "VSS"): R(r[1:], f"fill:var(--{'red' if r[0]=='VDD' else 'mut'});opacity:.75")
    for k, c in (("m1", "teal"), ("m2", "org"), ("m3", "red")):
        for r in G[k]:
            clk = r[0].startswith("clk")
            if r[0] in ("VDD", "VSS") or not ("wires" in lay or ("clk" in lay and clk)): continue
            R(r[1:], f"fill:var(--{'red' if 'wires' not in lay else c})")
    if "pins" in lay:
        for n, x, y in G["pins"]: R((x-.4, y-.35, x+.4, y+.35), "fill:var(--ink)")
panel(24, 44, "a. Floorplan and power", ("power", "pins")); panel(300, 44, "b. Placement", ("cells", "pins"))
panel(24, 348, "c. Clock tree", ("cells", "clk", "pins")); panel(300, 348, "d. Routing", ("cells", "wires", "clk", "pins"))
f.text(280, 626, "teal: flip-flops, orange: logic, grey: buffers, red: clock", 15); f.text(280, 648, "real result, SKY130, 23 x 24 microns", 14, "mut")
f.save(OUT + "asic-layout-steps.svg")

f = Fig(440, "Sign-off flow chart: five questions, all must be yes before tape-out")
f.text(280, 28, "Five questions before the file is sent", 18, b=True)
for i, (a, b) in enumerate((("Is it fast enough?", "timing (STA)"), ("Can the factory make it?", "design rules (DRC)"), ("Does the layout match the netlist?", "LVS"), ("Do the gates still match the RTL?", "equivalence check"), ("Is the supply strong enough?", "power and IR drop"))):
    y = 46+i*62; f.box(24, y, 270, 44, "teal", "tealf"); f.text(159, y+28, a, 16); f.text(306, y+28, b, 15, "mut", "start")
    f.line([(456, y+22), (482, y+22)], "red", 2, dash="6 5"); f.arrow(159, y+46, 159, y+60, "teal")
f.line([(482, 68), (482, 316)], "red", 2, dash="6 5"); f.text(494, 180, "any \"no\":", 16, "red", "start", True); f.text(494, 202, "go back", 15, "red", "start"); f.text(494, 222, "and fix", 15, "red", "start")
f.box(24, 358, 270, 52, "org", "orgf"); f.text(159, 390, "All yes: tape-out", 18, b=True)
f.save(OUT + "asic-signoff.svg")

# ---------- finite state machines ----------
import math
def state(x, y, n, out=None, c="teal", r=38):
    f.raw(f'<circle cx="{x}" cy="{y}" r="{r}" style="fill:var(--{c}f);stroke:var(--{c});stroke-width:2.4"/>')
    f.text(x, y+(6 if out is None else -2), n, 18, b=True)
    if out is not None: f.text(x, y+20, out, 15)
def hop(x1, x2, y, bend, t, c="ink", ty=0, r=38):
    """Curved arrow between two states on one line; bend < 0 goes above."""
    s = 1 if x2 > x1 else -1; a, b, k = x1+s*r*.72, x2-s*r*.72, y+(-1 if bend < 0 else 1)*r*.72; cx, cy = (a+b)/2, k+bend
    f.raw(f'<path d="M{a:.0f} {k:.0f}Q{cx:.0f} {cy:.0f} {b:.0f} {k:.0f}" style="fill:none;stroke:var(--{c});stroke-width:2.2"/>'); an = math.atan2(k-cy, b-cx)
    f.line([(b-10*math.cos(an-.45), k-10*math.sin(an-.45)), (b, k), (b-10*math.cos(an+.45), k-10*math.sin(an+.45))], c, 2.2, wob=.3)
    f.text(cx, (k+cy)/2+(-8 if bend < 0 else 22)+ty, t, 16, c, b=True)
def loop(x, y, t, c="ink", r=38):
    f.raw(f'<path d="M{x-14} {y-r+3}C{x-34} {y-r-44} {x+34} {y-r-44} {x+14} {y-r+3}" style="fill:none;stroke:var(--{c});stroke-width:2.2"/>'); f.line([(x+13, y-r-9), (x+14, y-r+3), (x+25, y-r-4)], c, 2.2, wob=.3); f.text(x, y-r-40, t, 16, c, b=True)

f = Fig(300, "A turnstile has two states: a coin unlocks it, a push locks it again")
state(150, 150, "Locked", r=52); state(410, 150, "Open", c="org", r=52)
hop(150, 410, 150, -60, "coin", "org", r=52); hop(410, 150, 150, 60, "push (you walk through)", "teal", r=52)
loop(150, 150, "push", r=52); loop(410, 150, "coin", r=52)
f.text(280, 284, "A circle is where we are now. An arrow is what makes us move.", 15, "mut")
f.save(OUT + "fsm-turnstile.svg")

f = Fig(330, "Three parts of a state machine: next-state logic, state register, output logic. In a Mealy machine the input also goes directly to the output logic")
f.box(76, 90, 128, 80, "org", "orgf"); f.text(140, 118, "next-state", 17, b=True); f.text(140, 138, "logic", 17, b=True); f.text(140, 159, "where to go?", 14, "mut")
f.box(248, 90, 112, 80, "teal", "tealf"); f.text(304, 118, "state", 17, b=True); f.text(304, 138, "register", 17, b=True); f.text(304, 159, "where are we?", 14, "mut")
f.box(404, 90, 100, 80, "org", "orgf"); f.text(454, 118, "output", 17, b=True); f.text(454, 138, "logic", 17, b=True); f.text(454, 159, "what to say?", 14, "mut")
f.arrow(206, 130, 246, 130); f.arrow(362, 130, 402, 130); f.arrow(506, 130, 546, 130); f.text(528, 118, "y", 18, b=True)
f.arrow(16, 118, 74, 118); f.text(24, 108, "x", 18, b=True); f.dot(46, 118)
f.line([(382, 130), (382, 216), (56, 216), (56, 148)]); f.dot(382, 130); f.arrow(56, 148, 74, 148); f.text(220, 206, "current state", 15, "mut")
f.line([(46, 118), (46, 42), (454, 42)], "red", 2.2, dash="7 5"); f.arrow(454, 42, 454, 86, "red"); f.text(250, 32, "only in a Mealy machine", 17, "red", b=True)
f.line([(304, 172), (304, 252)]); f.text(304, 270, "clock", 16)
f.text(280, 312, "teal: memory (flip-flops), orange: logic gates", 15, "mut")
f.save(OUT + "fsm-blocks.svg")

XS = (62, 208, 354, 500)
f = Fig(350, "Moore state diagram for the 101 detector with four states")
for x, n, o in zip(XS, ("S0", "S1", "S10", "S101"), ("y = 0", "y = 0", "y = 0", "y = 1")): state(x, 160, n, o, "org" if n == "S101" else "teal")
hop(62, 208, 160, -26, "1"); hop(208, 354, 160, -26, "0"); hop(354, 500, 160, -26, "1"); loop(62, 160, "0"); loop(208, 160, "1")
hop(500, 354, 160, 26, "0"); hop(354, 62, 160, 70, "0"); hop(500, 208, 160, 170, "1")
f.text(280, 336, "the number on an arrow is the next bit, x", 15, "mut")
f.save(OUT + "fsm-moore.svg")

f = Fig(320, "Mealy state diagram for the 101 detector with three states; the output is written on the arrows")
XM = (90, 280, 470)
for x, n in zip(XM, ("S0", "S1", "S10")): state(x, 160, n)
hop(90, 280, 160, -26, "1 / 0"); hop(280, 470, 160, -26, "0 / 0"); loop(90, 160, "0 / 0"); loop(280, 160, "1 / 0")
hop(470, 280, 160, 26, "1 / 1", "org", ty=-32); hop(470, 90, 160, 130, "0 / 0")
f.text(280, 306, "on each arrow: next bit x / output y", 15, "mut")
f.save(OUT + "fsm-mealy.svg")

f = Fig(400, "Waveforms for input 1 0 1 0 1: the Mealy output rises in the same cycle as the last 1, the Moore output one cycle later")
X0, W = 104, 73
def wave(y, vals, c, w=3):
    p = []
    for i, v in enumerate(vals): p += [(X0+i*W, y-(26 if v else 0)), (X0+(i+1)*W, y-(26 if v else 0))]
    f.curve(p, c, w)
for i in range(7): f.raw(f'<line x1="{X0+i*W}" x2="{X0+i*W}" y1="40" y2="350" style="stroke:var(--grid);stroke-width:1.5"/>')
for i in range(6): f.text(X0+(i+.5)*W, 30, f"cycle {i+1}", 14, "mut")
for y, n in ((86, "x"), (156, "Mealy y"), (256, "Moore y")): f.text(12, y-6, n, 17, a="start", b=True)
wave(86, (1, 0, 1, 0, 1, 0), "ink"); wave(156, (0, 0, 1, 0, 1, 0), "red"); wave(256, (0, 0, 0, 1, 0, 1), "teal")
for y, st, c in ((184, ("S0", "S1", "S10", "S1", "S10", "S1"), "red"), (284, ("S0", "S1", "S10", "S101", "S10", "S101"), "teal")):
    f.text(12, y, "state", 14, "mut", "start")
    for i, s in enumerate(st): f.text(X0+(i+.5)*W, y, s, 14, c)
f.arrow(X0+2.5*W, 300, X0+3.4*W, 300, "org"); f.text(X0+2.95*W, 324, "one cycle later", 16, "org", b=True)
f.text(280, 382, "vertical lines are the clock edges", 15, "mut")
f.save(OUT + "fsm-timing.svg")

f = Fig(300, "If the input wobbles in the middle of a cycle, the Mealy output wobbles too, but the Moore output does not")
f.raw('<rect x="110" y="34" width="300" height="220" style="fill:var(--orgf);opacity:.55"/>')
for y, n in ((86, "x"), (156, "Mealy y"), (226, "Moore y")): f.text(12, y-6, n, 17, a="start", b=True)
for x in (110, 410): f.line([(x, 34), (x, 254)], "mut", 2, dash="5 5")
f.curve([(110, 86), (200, 86), (200, 60), (232, 60), (232, 86), (270, 86), (270, 60), (296, 60), (296, 86), (540, 86)], "ink")
f.curve([(110, 156), (206, 156), (206, 130), (238, 130), (238, 156), (276, 156), (276, 130), (302, 130), (302, 156), (540, 156)], "red")
f.curve([(110, 226), (540, 226)], "teal"); f.text(328, 74, "x wobbles", 15, "ink", "start"); f.text(328, 144, "so does y", 15, "red", "start"); f.text(328, 214, "steady", 15, "teal", "start")
f.text(260, 280, "one clock cycle, in state S10", 16, "org", b=True)
f.save(OUT + "fsm-glitch.svg")

f = Fig(400, "How to design any state machine in five steps")
for i, (a, b) in enumerate((("1. Write down the job in one sentence", "\"Say yes when the last three bits are 1, 0, 1\""), ("2. Ask: what must I remember?", "each different answer is one state"), ("3. Draw an arrow for every input", "2 input values: 2 arrows leave each state"), ("4. Try an example on paper", "follow the arrows with 1 0 1 0 1"), ("5. Copy the drawing into code", "one case line for each state"))):
    y = 16+i*74; f.box(60, y, 440, 56, "org" if i < 4 else "teal", "orgf" if i < 4 else "tealf"); f.text(280, y+24, a, 18, b=True); f.text(280, y+46, b, 15)
    if i < 4: f.arrow(280, y+58, 280, y+72)
f.save(OUT + "fsm-steps.svg")

# ---------- current buffer ----------
f = Fig(270, "A current buffer takes the signal current in easily and sends the same current out firmly")
f.box(20, 78, 124, 84, "mut", "grid"); f.text(82, 114, "weak source", 17, b=True); f.text(82, 137, "sensor, diode", 14, "mut")
f.box(206, 58, 148, 124, "teal", "tealf"); f.text(280, 112, "current", 20, b=True); f.text(280, 136, "buffer", 20, b=True)
f.box(416, 78, 124, 84, "mut", "grid"); f.text(478, 114, "load", 17, b=True); f.text(478, 137, "resistor, stage", 14, "mut")
f.arrow(148, 120, 202, 120, "org", 3.5); f.arrow(358, 120, 412, 120, "org", 3.5); f.text(175, 106, "current", 14, "org"); f.text(385, 106, "same", 14, "org")
f.text(206, 212, "way in: easy", 17, "org", b=True); f.text(206, 234, "low resistance", 15, "mut"); f.text(374, 212, "way out: firm", 17, "teal", b=True); f.text(374, 234, "high resistance", 15, "mut")
f.text(280, 34, "same current, very different resistances", 17, b=True)
f.save(OUT + "current-buffer-idea.svg")

def gnd(x, y): f.line([(x-14, y), (x+14, y)], w=3); f.line([(x-8, y+6), (x+8, y+6)], w=2); f.line([(x-3, y+12), (x+3, y+12)], w=2)
def diode(x, y0, y1):
    m = (y0+y1)/2; f.line([(x, y0), (x, m-13)]); f.line([(x-13, m+11), (x+13, m+11), (x, m-11), (x-13, m+11)], "org", 2.2, "orgf"); f.line([(x-13, m-12), (x+13, m-12)], "org", 2.6); f.line([(x, m+11), (x, y1)]); gnd(x, y1)
    f.arrow(x-46, m-22, x-22, m-8, "org"); f.arrow(x-50, m-6, x-26, m+8, "org"); f.text(x-52, m-24, "light", 15, "org")
def cap(x, y0, y1, t):
    m = (y0+y1)/2; f.line([(x, y0), (x, m-5)]); f.line([(x-13, m-5), (x+13, m-5)], w=3); f.line([(x-13, m+5), (x+13, m+5)], w=3); f.line([(x, m+5), (x, y1)]); gnd(x, y1); f.text(x+19, m+6, t, 15, a="start")
def nmos(x, y, n="M1"):
    """Drain on top at (x, y-34), source at (x, y+34), gate to the left at (x-40, y)."""
    f.line([(x, y-34), (x, y-16), (x-16, y-16)], "teal", 2.6); f.line([(x, y+34), (x, y+16), (x-16, y+16)], "teal", 2.6); f.line([(x-16, y-22), (x-16, y+22)], "teal", 3.4); f.line([(x-24, y-18), (x-24, y+18)], "teal", 3); f.line([(x-24, y), (x-40, y)], "teal", 2.4)
    f.text(x+12, y+6, n, 17, "teal", "start", True)
f = Fig(420, "Two ways to read a photodiode: straight into a resistor, or through a common-gate transistor first")
f.text(132, 28, "A. Resistor only", 18, "red", b=True); f.text(418, 28, "B. With a current buffer", 18, "teal", b=True); f.line([(268, 40), (268, 372)], "grid", 2)
for x in (110, 420): f.line([(x-22, 52), (x+22, 52)], w=3); f.line([(x, 52), (x, 68)]); f.box(x-11, 68, 22, 50); f.text(x+20, 98, "10 kohm", 15, a="start")
f.line([(110, 118), (110, 250)]); f.dot(110, 150); f.arrow(110, 150, 206, 150); f.text(212, 156, "out", 16, a="start", b=True); f.dot(110, 250)
diode(110, 250, 344); f.line([(110, 250), (196, 250)]); cap(196, 250, 344, "1 pF")
f.line([(420, 118), (420, 156)]); f.dot(420, 138); f.arrow(420, 138, 500, 138); f.text(506, 144, "out", 16, a="start", b=True)
nmos(420, 190); f.text(374, 184, "fixed", 15, "mut", "end"); f.text(374, 203, "voltage", 15, "mut", "end"); f.line([(420, 224), (420, 250)]); f.dot(420, 250)
f.line([(360, 250), (486, 250)]); diode(360, 250, 344); cap(486, 250, 344, "1 pF")
f.arrow(420, 254, 420, 306, w=2.2); f.line([(420, 306), (420, 344)]); gnd(420, 344); f.text(430, 300, "bias", 14, "mut", "start")
f.text(280, 402, "the 1 pF is part of the diode: you cannot remove it", 15, "mut")
f.save(OUT + "current-buffer-circuit.svg")

f = Fig(410, "Response to a pulse of light: resistor alone rises slowly, with the current buffer it rises almost at once")
X = lambda t: 84+(t-10)*3.15; Y = lambda v: 330-v*2.4
axes(f, 84, 525, 52, 330, X, Y, (20, 50, 80, 110, 140), (0, 25, 50, 75, 100), "time (ns)", "change of the output (mV)", "simulated: SKY130 NMOS, 10 microamp pulse of 60 ns, 10 kilohm, 1 pF")
f.curve([(X(a), Y(b)) for a, b in D["cb"]["direct"]], "red", 3); f.curve([(X(a), Y(b)) for a, b in D["cb"]["cg"]], "teal", 3.6)
f.text(X(27), Y(100)-10, "B: with the buffer", 17, "teal", "start", True); f.text(X(37), Y(56), "A: resistor only", 17, "red", "start", True)
f.save(OUT + "current-buffer-speed.svg")

f = Fig(410, "Input resistance of the common-gate stage stays near 600 ohm for small loads and climbs when the load is much larger")
lg = math.log10; X = lambda r: 92+(lg(r)-2)*105; Y = lambda v: 330-(lg(v)-2.5)*160
axes(f, 92, 525, 52, 330, X, Y, (100, 1e3, 1e4, 1e5, 1e6), (500, 1000, 3000, 10000), "load on the drain (ohm)", "input resistance (ohm)", "simulated: SKY130 NMOS at 100 microamp; both scales are logarithmic", fx=lambda v: {1e2: "100", 1e3: "1k", 1e4: "10k", 1e5: "100k", 1e6: "1M"}[v], fy=lambda v: {500: "500", 1000: "1k", 3000: "3k", 10000: "10k"}[v])
pts = [(X(a), Y(b)) for a, b in D["cb"]["rin"]]; f.curve(pts, "teal", 3.4); [f.dot(x, y, 4.5, "teal") for x, y in pts]
f.text(X(900), Y(640)-26, "good: way in is easy", 17, "teal", b=True); f.text(X(9e4), Y(5600), "trap: load too large,\nway in is no longer easy", 16, "red", "end", True)
f.save(OUT + "current-buffer-trap.svg")

f = Fig(410, "Current against output voltage: a single transistor slopes, a cascode is flat but needs more voltage")
X = lambda v: 84+v*245; Y = lambda v: 330-v*1.85
axes(f, 84, 525, 52, 330, X, Y, (0, .5, 1, 1.5), (0, 50, 100, 150), "voltage at the output (V)", "current (microamp)", "simulated: SKY130 NMOS, the same lower transistor in both")
f.curve([(X(a), Y(b)) for a, b in D["cb"]["single"] if b >= 0], "org", 3); f.curve([(X(a), Y(b)) for a, b in D["cb"]["casc"] if b >= 0], "teal", 3.6)
f.text(X(1.2), Y(146), "one transistor: current drifts", 16, "org", b=True); f.text(X(1.2), Y(111)+26, "cascode: nearly flat", 17, "teal", b=True)
f.save(OUT + "current-buffer-cascode.svg")

f = Fig(390, "Which problem do you have? Four problems and the current buffer circuit that solves each")
f.box(130, 14, 300, 42); f.text(280, 41, "What is your problem?", 18, b=True); f.line([(30, 35), (130, 35)]); f.line([(30, 35), (30, 340)])
for i, (a, b) in enumerate((("The sensor has a large\ncapacitance", "Common-gate input stage"), ("One transistor gives\ntoo little gain", "Cascode"), ("The input must match\n50 ohm", "Common-gate amplifier\nwith 1/gm = 50 ohm"), ("The op-amp capacitor\nleaks signal forward", "Current buffer in series\nwith the capacitor"))):
    y = 76+i*78; f.arrow(30, y+30, 54, y+30); f.box(58, y, 206, 60, "org", "orgf"); f.arrow(268, y+30, 304, y+30, "teal"); f.box(308, y, 236, 60, "teal", "tealf")
    for x, t in ((161, a), (426, b)): f.text(x, y+(27 if "\n" in t else 36), t, 16)
f.save(OUT + "current-buffer-uses.svg")

# ---------- careers and AI ----------
def hbars(f, x0, x1, y0, rows, top, h=40, gap=18, unit="%"):
    """Horizontal bars with a label above each one."""
    for i, (t, v, c) in enumerate(rows):
        y = y0+i*(h+gap+20); f.text(x0, y-7, t, 16, a="start"); f.box(x0, y, max(2, (x1-x0)*v/top), h, c, c+"f"); f.text(x0+(x1-x0)*v/top+10, y+h/2+7, f"{v:g}{unit}", 18, c, "start", True)
def steps(f, rows, x=60, w=440, y0=16, h=56, pitch=74, last="teal"):
    for i, (a, b) in enumerate(rows):
        y = y0+i*pitch; c = last if i == len(rows)-1 else "org"; f.box(x, y, w, h, c, c+"f"); f.text(x+w/2, y+24, a, 18, b=True); f.text(x+w/2, y+46, b, 15)
        if i < len(rows)-1: f.arrow(x+w/2, y+h+2, x+w/2, y+pitch-2)

f = Fig(330, "A language model gives a chance to each possible next word and picks a likely one")
f.box(30, 24, 500, 50, "teal", "tealf"); f.text(280, 56, "\"The clock signal goes to every ...\"", 19, b=True); f.arrow(280, 76, 280, 98)
f.text(280, 118, "the model gives every possible next word a chance", 15, "mut")
for i, (t, v, c) in enumerate((("flip-flop", 70, "teal"), ("block", 20, "org"), ("morning", 1, "mut"))):
    y = 138+i*50; f.text(150, y+24, t, 18, a="end"); f.box(162, y, v*4, 34, c, c+"f" if c != "mut" else "grid"); f.text(172+v*4, y+24, ("likely", "possible", "very unlikely")[i], 16, c, "start")
f.text(280, 314, "bar lengths are only to show the idea", 14, "mut")
f.save(OUT + "ai-next-word.svg")

f = Fig(300, "Developers expected to be 24 percent faster with AI, felt 20 percent faster, but were measured 19 percent slower")
f.line([(280, 44), (280, 232)], "ink", 2.4); f.text(268, 30, "slower", 16, "red", "end", True); f.text(292, 30, "faster", 16, "teal", "start", True)
for i, (t, v, c) in enumerate((("Before: they expected", 24, "teal"), ("After: they felt", 20, "teal"), ("Measured with a clock", -19, "red"))):
    y = 50+i*62; w = abs(v)*7; f.box(280 if v > 0 else 280-w, y, w, 42, c, c+"f")
    f.text(268 if v > 0 else 292, y+27, t, 16, a="end" if v > 0 else "start"); f.text(280+v*7/2, y+28, f"{abs(v)}%", 19, c, b=True)
f.text(280, 262, "16 experienced programmers, 246 real tasks, early 2025", 15, "mut"); f.text(280, 284, "source: METR", 14, "mut")
f.save(OUT + "ai-felt-measured.svg")

f = Fig(470, "Flow chart: can I use this AI answer? Check for secrets, check whether you can test the answer, check whether a mistake would hurt")
def q(y, t): f.box(40, y, 300, 60, "org", "orgf"); [f.text(190, y+(27 if "\n" in t else 37)+i*20, l, 17) for i, l in enumerate(t.split("\n"))]
def out(y, t, c): f.box(396, y, 150, 60, c, c+"f"); [f.text(471, y+27+i*20, l, 16) for i, l in enumerate(t.split("\n"))]
q(20, "Would I share secret\nor private data?"); q(130, "Can I check the answer\nmyself?"); q(240, "Would a mistake hurt\nsomeone or cost money?")
f.arrow(342, 50, 392, 50, "red"); f.text(366, 40, "yes", 15, "red"); out(20, "Stop: do not\npaste it", "red"); f.arrow(190, 82, 190, 126); f.text(202, 109, "no", 15, a="start")
f.arrow(342, 160, 392, 160, "teal"); f.text(366, 150, "yes", 15, "teal"); out(130, "Use it,\nthen check it", "teal"); f.arrow(190, 192, 190, 236); f.text(202, 219, "no", 15, a="start")
f.arrow(342, 270, 392, 270, "red"); f.text(366, 260, "yes", 15, "red"); out(240, "Ask a person\nwho knows", "red"); f.arrow(190, 302, 190, 346); f.text(202, 329, "no", 15, a="start")
f.box(40, 350, 300, 60, "teal", "tealf"); f.text(190, 377, "Fine for ideas.", 17, b=True); f.text(190, 398, "Do not call it a fact.", 16)
f.text(280, 446, "start at the top, every time", 15, "mut")
f.save(OUT + "ai-safe-use.svg")

f = Fig(400, "A job is a bundle of tasks: some AI can draft, some it helps with, some stay with a person")
f.text(280, 28, "One job: checking a chip design (verification)", 18, b=True)
COL = (("AI can draft", "teal", ("simple test code", "summary of a log", "first report")), ("AI helps, you lead", "org", ("finding a bug", "test plan", "reading a spec")), ("You", "red", ("is it safe to\nbuild the chip?", "asking the\ndesigner why", "taking the\nblame")))
for i, (t, c, L) in enumerate(COL):
    x = 18+i*180; f.text(x+82, 62, t, 17, c, b=True)
    for k, s in enumerate(L):
        y = 78+k*86; f.box(x, y, 164, 70, c, c+"f"); [f.text(x+82, y+(41 if "\n" not in s else 31)+m*20, l, 16) for m, l in enumerate(s.split("\n"))]
f.text(280, 364, "Losing the first column changes the job.", 17); f.text(280, 388, "It does not remove it.", 17)
f.save(OUT + "ai-job-tasks.svg")

f = Fig(320, "Young workers in the United States: employment fell 11 percent in the jobs most exposed to AI and grew 10 percent in the least exposed")
f.line([(280, 52), (280, 218)], "ink", 2.4); f.text(268, 38, "fewer jobs", 16, "red", "end", True); f.text(292, 38, "more jobs", 16, "teal", "start", True)
f.box(280-11*18, 64, 11*18, 56, "red", "redf"); f.text(280-99, 99, "about 11% down", 18, "red", b=True); f.text(292, 90, "work most exposed to AI", 16, a="start"); f.text(292, 110, "(such as simple coding)", 14, "mut", "start")
f.box(280, 146, 10*18, 56, "teal", "tealf"); f.text(370, 181, "about 10% up", 18, "teal", b=True); f.text(268, 172, "work least exposed", 16, a="end"); f.text(268, 192, "to AI", 16, a="end")
f.text(280, 252, "workers aged 22 to 25, November 2022 to June 2026, USA", 15, "mut"); f.text(280, 276, "a pattern, not proof that AI is the cause", 16, "org", b=True); f.text(280, 302, "source: Stanford Digital Economy Lab", 14, "mut")
f.save(OUT + "ai-young-workers.svg")

f = Fig(300, "Three questions to ask about each task you do, and what to do next")
for i, (a, b) in enumerate((("Same steps every time?", "Let AI or a script do it.\nLearn to check the result."), ("Needs judgement or\nknowledge of your field?", "Practise this most.\nIt is your value."), ("Needs trust, people\nor responsibility?", "Volunteer for it early.\nIt is hard to automate."))):
    y = 20+i*88; f.box(20, y, 226, 68, "org", "orgf"); f.arrow(250, y+34, 296, y+34, "teal"); f.text(273, y+24, "yes", 14, "teal"); f.box(300, y, 240, 68, "teal", "tealf")
    [f.text(133, y+(40 if "\n" not in a else 30)+k*20, l, 16) for k, l in enumerate(a.split("\n"))]; [f.text(420, y+30+k*20, l, 16) for k, l in enumerate(b.split("\n"))]
f.save(OUT + "ai-task-sort.svg")

f = Fig(420, "Unemployment in India in November 2026: 4.7 percent overall, 6.3 in cities, 14 for ages 15 to 29, 16.9 for young people in cities")
f.text(30, 30, "Out of 100 people who want work, how many have none?", 17, a="start", b=True)
hbars(f, 30, 470, 72, (("Everyone, 15 and older", 4.7, "teal"), ("Everyone in cities", 6.3, "teal"), ("Ages 15 to 29", 14, "org"), ("Ages 15 to 29 in cities", 16.9, "red")), 18)
f.text(280, 398, "source: MoSPI, PLFS monthly bulletin, November 2026", 14, "mut")
f.save(OUT + "india-unemployment.svg")

f = Fig(370, "Of every 100 workers in India, about 56 are self-employed, 24 have a regular salary and 20 do casual work")
for i in range(100):
    c = "org" if i < 56 else ("teal" if i < 80 else "mut"); x, y = 34+(i % 10)*25, 40+(i//10)*25
    f.raw(f'<circle cx="{x}" cy="{y}" r="9.5" style="fill:var(--{c if c!="mut" else "grid"}{"f" if c!="mut" else ""});stroke:var(--{c});stroke-width:2"/>')
for y, n, t, s, c in ((62, "56", "work for themselves", "farm, shop, own trade", "org"), (156, "24", "have a regular salary", "the jobs most graduates want", "teal"), (250, "20", "do casual work", "paid by the day", "mut")):
    f.text(302, y+12, n, 34, c, "start", True); f.text(354, y, t, 17, a="start", b=True); f.text(354, y+21, s, 14, "mut", "start")
f.text(280, 322, "each circle is 1 of every 100 workers in India", 15, "mut"); f.text(280, 346, "source: MoSPI, PLFS annual report 2025", 14, "mut")
f.save(OUT + "india-work-types.svg")

f = Fig(470, "A job search loop: pick a role, read 20 job adverts, count the skills, build one project, apply and ask for feedback, then go round again")
steps(f, (("1. Pick one role", "one, not five"), ("2. Read 20 real job adverts for it", "write down every skill they ask for"), ("3. Count", "the 5 skills that appear most are your syllabus"), ("4. Build one project that uses them", "small, finished, and explained in writing"), ("5. Apply, and note every question you miss", "each miss tells you what to learn next")), x=40, w=420, h=60, pitch=80)
f.line([(462, 366), (520, 366), (520, 206)], "red", 2, dash="6 5"); f.arrow(520, 206, 464, 206, "red"); f.text(500, 194, "again", 15, "red", b=True); f.text(260, 440, "one round takes a few weeks", 15, "mut")
f.save(OUT + "india-job-loop.svg")

f = Fig(500, "Which job does what on the way from an idea to a tested chip")
f.text(140, 28, "the chip's journey", 16, "mut"); f.text(400, 28, "who works here", 16, "mut")
for i, (a, b, s, c) in enumerate((("Write the logic", "RTL design", "Verilog, state machines", "teal"), ("Prove it is right", "Design verification", "SystemVerilog, UVM", "teal"), ("Make it testable", "DFT", "scan chains, fault models", "teal"), ("Give it a shape", "Physical design and STA", "placement, wiring, timing", "teal"), ("Handle real-world signals", "Analog and mixed-signal", "amplifiers, references, layout", "org"), ("Try it on real hardware", "FPGA and lab validation", "boards, scripts, instruments", "org"))):
    y = 44+i*74; f.box(20, y, 240, 54, "mut", "grid"); f.text(140, y+33, a, 17, b=True); f.line([(262, y+27), (286, y+27)], "mut"); f.box(290, y, 250, 54, c, c+"f"); f.text(415, y+23, b, 17, b=True); f.text(415, y+44, s, 14, "mut")
    if i < 3: f.arrow(140, y+56, 140, y+72)
f.text(280, 492, "teal: the digital path     orange: work beside it".replace("     ", ", "), 14, "mut")
f.save(OUT + "vlsi-role-map.svg")

f = Fig(400, "Which role suits you: match what you enjoy to a role")
f.text(140, 28, "I enjoy ...", 18, b=True); f.text(420, 28, "Try first", 18, b=True)
for i, (a, b) in enumerate((("building things from logic", "RTL design"), ("finding mistakes, puzzles", "Design verification"), ("maps, space, tidy layouts", "Physical design"), ("circuits, maths, physics", "Analog design"), ("asking \"how do we test it?\"", "DFT"))):
    y = 44+i*66; f.box(20, y, 256, 48, "org", "orgf"); f.text(148, y+30, a, 16); f.arrow(280, y+24, 318, y+24); f.box(322, y, 218, 48, "teal", "tealf"); f.text(431, y+30, b, 17, b=True)
f.text(280, 388, "not sure? do one small project in two of them", 15, "mut")
f.save(OUT + "vlsi-which-role.svg")

f = Fig(420, "Share of core VLSI job openings: verification 28 percent, front-end design 26, physical verification 18, physical design 14")
f.text(30, 30, "Out of 100 open chip-design jobs", 17, a="start", b=True)
hbars(f, 30, 470, 72, (("Verification", 28, "teal"), ("Front-end design (RTL)", 26, "teal"), ("Physical verification (DRC, LVS)", 18, "org"), ("Physical design", 14, "org")), 30)
f.text(280, 382, "50 largest chip-design centres of global companies in India,", 14, "mut"); f.text(280, 402, "last quarter of 2025. Source: Careernet, reported by HRKatha", 14, "mut")
f.save(OUT + "vlsi-openings.svg")

f = Fig(400, "A six-month plan: basics, Verilog, pick a role, project, interview practice")
steps(f, (("Months 1 and 2: basics", "digital logic, CMOS, a little Linux and Python"), ("Month 2: write Verilog every day", "start before you feel ready"), ("Month 3: try two roles, choose one", "one small project in each"), ("Months 4 and 5: one real project", "finish it, test it, write it up"), ("Month 6: practise explaining it", "and apply every week")))
f.save(OUT + "vlsi-six-months.svg")
