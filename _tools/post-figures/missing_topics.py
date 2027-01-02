"""python3 missing_topics.py : figures for the articles of 2 Jan 2027 that fill gaps in the site
(FinFET and nanosheet, HBM, stick diagrams, what is VLSI). Uses the drawing class from memcmp.py."""
import os, math
here = os.path.dirname(os.path.abspath(__file__)); __file__ = os.path.join(here, "memcmp.py")
exec(open(__file__).read().split("# ---------- 1 hierarchy")[0])

# ---------- FinFET 1: three shapes, cut across the channel
f = F(400, "Cross-sections of a planar MOSFET, a FinFET and a nanosheet transistor. The gate touches one side, three sides and all four sides of the channel.")
X = [95, 280, 465]
for x, t, s in zip(X, ("Planar MOSFET", "FinFET", "Nanosheet (GAAFET)"), ("gate on 1 side", "gate on 3 sides", "gate on 4 sides")):
    f.text(x, 28, t, 16, b=True); f.text(x, 340, s, 15)
x = X[0]
f.rect(x-78, 200, 156, 100, "ink", "soft"); f.rect(x-78, 200, 32, 44, "mut", "pap"); f.rect(x+46, 200, 32, 44, "mut", "pap")
f.rect(x-46, 200, 92, 14, "teal", "tealf"); f.rect(x-78, 194, 156, 6, "org", "org", .5); f.rect(x-78, 130, 156, 64, "blu", "bluf"); f.text(x, 167, "gate", 15)
f.line([(x-38, 234), (x+38, 234)], "red", 2.4, dash="5 4"); f.text(x, 258, "leak path", 14, "red")
x = X[1]
f.rect(x-78, 250, 156, 50, "ink", "soft"); f.rect(x-78, 70, 156, 160, "blu", "bluf")
f.rect(x-78, 230, 156, 20, "mut", "pap"); f.rect(x-17, 104, 34, 128, "org", "org", .5); f.rect(x-12, 110, 24, 140, "teal", "tealf", 1.6); f.text(x+48, 92, "gate", 15)
f.line([(x, 236), (x, 270)], "red", 2.4, dash="5 4"); f.text(x, 289, "small leak path", 14, "red")
x = X[2]
f.rect(x-78, 250, 156, 50, "ink", "soft"); f.rect(x-78, 70, 156, 160, "blu", "bluf"); f.rect(x-78, 230, 156, 20, "mut", "pap")
for y in (106, 150, 194): f.rect(x-54, y-5, 108, 24, "org", "org", .5, 3); f.rect(x-49, y, 98, 14, "teal", "tealf", 1.6)
f.text(x, 92, "gate", 15)
f.text(280, 378, "Green: silicon channel.  Orange: thin insulator.  Blue: gate.  Current flows into the page.", 13, "mut")
f.save("finfet-three-shapes.svg")

# ---------- FinFET 2: SKY130 simulation, drain voltage against leakage
import json  # log10 of current, gate 0 to 1 V in 0.05 V steps; S short, L long; 0 low drain, 1 high drain
D = json.load(open(os.path.join(here, "finfet_sky130.json")))
f = F(430, "Simulated drain current against gate voltage for a short and a long SKY130 NMOS transistor at low and high drain voltage")
def px(v, o): return o+v/1.0*195
def py(l): return 350-(l+14)/10*270
for o, k, t, r in ((65, "S", "Channel 0.15 µm", "off current ×10"), (340, "L", "Channel 1 µm", "off current ×1.7")):
    f.rect(o, 80, 195, 270, "mut", "pap", 1.2); f.text(o+97, 36, t, 16, b=True); f.text(o+97, 60, r, 15, "red" if k == "S" else "teal")
    for e in (-14, -12, -10, -8, -6, -4):
        f.line([(o, py(e)), (o+195, py(e))], "grid", 1)
        if k == "S": f.text(o-8, py(e)+5, {-14: "10 fA", -12: "1 pA", -10: "0.1 nA", -8: "10 nA", -6: "1 µA", -4: "0.1 mA"}[e], 13, "mut", "end")
    for v_, l in ((0, "0"), (.5, "0.5"), (1, "1 V")): f.text(px(v_, o), 370, l, 13, "mut")
    for d, c in ((0, "blu"), (1, "org")): f.line([(px(i*.05, o), py(y)) for i, y in enumerate(D[k+str(d)])], c, 2.4)
    f.text(o+97, 392, "gate voltage", 14, "mut")
f.line([(95, 415), (125, 415)], "blu", 2.4); f.text(132, 420, "drain at 0.05 V", 14, a="start"); f.line([(310, 415), (340, 415)], "org", 2.4); f.text(347, 420, "drain at 1.8 V", 14, a="start")
f.save("finfet-short-channel.svg")

# ---------- FinFET 3: steps of fins, slope of sheets
f = F(400, "Effective channel width. Fins add 106 nanometres at a time. Three stacked sheets give any width, and pass one fin when they are wider than 12.7 nanometres.")
qx = lambda w: 80+w/60*440; qy = lambda w: 330-w/400*280
for w in (0, 100, 200, 300, 400): f.line([(80, qy(w)), (520, qy(w))], "grid", 1); f.text(70, qy(w)+5, str(w), 13, "mut", "end")
for w in range(0, 61, 10): f.text(qx(w), 350, str(w), 13, "mut")
for n in (1, 2, 3): f.line([(80, qy(106*n)), (520, qy(106*n))], "org", 2, dash="6 4"); f.text(88, qy(106*n)-7, f"{n} fin{'s' if n > 1 else ''}: {106*n} nm", 14, "ink", "start")
f.line([(qx(5), qy(60)), (qx(60), qy(390))], "teal", 3); f.dot(qx(12.67), qy(106), 5, "teal"); f.text(qx(12.67)+12, qy(106)+22, "equal at 12.7 nm", 14, a="start")
f.text(qx(47), qy(165), "three sheets,\n5 nm thick", 15, "ink", b=True)
f.text(300, 374, "width of each sheet, in nm", 14, "mut"); f.text(20, 26, "channel width that carries current, in nm", 14, "mut", "start")
f.save("finfet-width-steps.svg")

# ---------- HBM 1: cross-section
f = F(440, "Side view of an HBM stack and a GPU on a silicon interposer")
f.rect(20, 360, 520, 34, "mut", "soft"); f.text(280, 382, "package board", 14)
for x in range(50, 530, 46): f.dot(x, 353, 6, "mut", "soft")
f.rect(40, 300, 480, 46, "ink", "soft"); f.text(405, 329, "silicon interposer", 14)
for i in range(4): f.line([(200, 312+i*7), (320, 312+i*7)], "red", 1.6)
f.line([(200, 288), (200, 333)], "red", 1.6); f.line([(320, 288), (320, 333)], "red", 1.6)
f.rect(290, 210, 210, 74, "ink", "bluf"); f.text(395, 252, "GPU or AI chip", 16, b=True)
for x in range(300, 495, 14): f.dot(x, 292, 3.2, "mut")
for x in range(72, 226, 11): f.dot(x, 292, 3.2, "mut")
f.rect(62, 250, 170, 34, "org", "orgf"); f.text(147, 272, "base die (logic)", 14)
for i in range(8):
    y = 226-i*24; f.rect(62, y, 170, 18, "teal", "tealf")
for x in (128, 138, 148, 158, 168): f.line([(x, 58), (x, 250)], "red", 1.8)
f.text(258, 76, "8 to 16 DRAM chips,\neach 30 to 50 µm thick", 14, a="start"); f.line([(236, 78), (252, 78)], "mut", 1.2)
f.text(258, 134, "vertical wires through\nthe silicon (TSVs)", 14, a="start"); f.line([(172, 136), (252, 136)], "mut", 1.2)
f.text(280, 424, "Red: signal wires. Not to scale; a real stack is under 1 mm tall.", 13.5, "mut")
f.save("hbm-side-view.svg")

# ---------- HBM 2: width x speed
f = F(390, "Data wires times speed per wire for a DDR5 module, a GDDR7 chip and an HBM4 stack")
R = [("DDR5-6400 module", 64, 6.4, 51.2, "blu", "bluf"), ("GDDR7 chip, top of the standard", 32, 48, 192, "org", "orgf"), ("HBM4 stack", 2048, 8, 2048, "teal", "tealf")]
for i, (n, w, s, b, c, cf) in enumerate(R):
    y = 30+i*112; f.text(20, y+4, n, 16, a="start", b=True); f.text(20, y+28, f"{w:,} wires × {s:g} Gb/s", 14, "mut", "start")
    L = b/2048*400; f.rect(20, y+40, L, 32, c, cf); f.text(20+L+10, y+62, f"{b:,g} GB/s", 15, a="start", b=True)
f.text(20, 368, "Bar length is the peak data rate: wires × speed ÷ 8.", 14, "mut", "start")
f.save("hbm-width-speed.svg")

# ---------- stick diagrams
def stick(f, x0, y0, gates, P, N, colw=60, h=230, lab=True, bp=(), bn=()):
    """gates: letters; P, N: net under each column between gates. bp, bn: gaps in the strip after that gate"""
    n = len(gates); W = n*colw; yv, yp, yn, yg = y0, y0+52, y0+h-52, y0+h
    f.line([(x0-22, yv), (x0+W+22, yv)], "blu", 7); f.line([(x0-22, yg), (x0+W+22, yg)], "blu", 7)
    for y, c, br in ((yp, "org", bp), (yn, "teal", bn)):
        a = x0-10
        for g in br: b = x0+(g+1)*colw; f.line([(a, y), (b-9, y)], c, 9); a = b+9
        f.line([(a, y), (x0+W+10, y)], c, 9)
    for i, g in enumerate(gates):
        x = x0+(i+.5)*colw; f.line([(x, y0+22), (x, yg-22)], "red", 5); f.text(x+9, (yp+yn)/2+5+(0), g, 15, "ink", "start", b=True)
    return yv, yp, yn, yg, lambda c: x0+c*colw
def con(f, x, y): f.rect(x-5, y-5, 10, 10, "ink", "ink", 1)
f = F(400, "Stick diagrams of an inverter and a two-input NAND gate")
f.text(140, 28, "Inverter", 16, b=True); f.text(400, 28, "NAND: Y = (AB)'", 16, b=True)
yv, yp, yn, yg, c = stick(f, 95, 60, "A", 0, 0, 84)
f.line([(c(0), yv), (c(0), yp)], "blu", 5); f.line([(c(0), yn), (c(0), yg)], "blu", 5); f.line([(c(1), yp), (c(1), yn)], "blu", 5)
for p in ((c(0), yp), (c(0), yn), (c(1), yp), (c(1), yn)): con(f, *p)
f.text(c(1)+14, (yp+yn)/2+5, "Y", 16, a="start", b=True)
yv, yp, yn, yg, c = stick(f, 320, 60, "AB", 0, 0, 84)
for k in (0, 2): f.line([(c(k), yv), (c(k), yp)], "blu", 5); con(f, c(k), yp)
f.line([(c(0), yn), (c(0), yg)], "blu", 5); con(f, c(0), yn)
f.line([(c(1), yp), (c(1), yp+34), (c(2)+0, yp+34), (c(2), yn)], "blu", 5); con(f, c(1), yp); con(f, c(2), yn); f.text(c(2)+14, (yp+yn)/2+5, "Y", 16, a="start", b=True)
for y, t in ((60, "VDD"), (290, "GND")): f.text(58, y+5, t, 14, a="end"); f.text(286, y+5, t, 14, a="end")
K = [("org", "p-diffusion"), ("teal", "n-diffusion"), ("red", "polysilicon (gate)"), ("blu", "metal")]
for (k, t), x in zip(K, (24, 148, 272, 436)): f.line([(x, 340), (x+22, 340)], k, 7); f.text(x+30, 345, t, 14, a="start")
f.rect(24, 365, 10, 10, "ink", "ink"); f.text(44, 375, "contact. A transistor appears wherever red crosses orange or green.", 14, a="start")
f.save("stick-inverter-nand.svg")

f = F(420, "The gate Y = (AB + CD)' drawn with gate order B A C D. Both strips are unbroken.")
f.text(280, 28, "Y = (AB + CD)', gate order B, A, C, D", 16, b=True)
yv, yp, yn, yg, c = stick(f, 90, 70, "BACD", 0, 0, 96, 260)
f.line([(c(1), yv), (c(1), yp)], "blu", 5); con(f, c(1), yp)
m = yp+30
f.line([(c(0), yp), (c(0), m), (c(4), m), (c(4), yp)], "blu", 5); f.line([(c(2), yp), (c(2), m)], "blu", 5)
for k in (0, 2, 4): con(f, c(k), yp)
q = yn-34
f.line([(c(2), yn), (c(2), q), (c(4)+34, q)], "blu", 5); con(f, c(2), yn)
f.line([(c(3), yp), (c(3), q)], "blu", 5, dash="2 9"); con(f, c(3), yp); con(f, c(3), q)
for k in (0, 4): f.line([(c(k), yn), (c(k), yg)], "blu", 5); con(f, c(k), yn)
f.text(c(4)+42, q+5, "Y", 16, a="start", b=True); f.text(52, 75, "VDD", 14, a="end"); f.text(52, 335, "GND", 14, a="end"); f.text(c(0)-16, m+5, "m", 15, a="end", b=True)
f.text(280, 378, "Orange and green never stop: one strip each, five columns wide.", 14, "mut"); f.text(280, 400, "The dotted link to Y runs in a second metal layer, above m.", 14, "mut")
f.save("stick-aoi22.svg")

f = F(300, "Gate order A C B D breaks both strips, order B A C D breaks neither")
for x, t, g, b in ((45, "Order A, C, B, D", "ACBD", (1,)), (325, "Order B, A, C, D", "BACD", ())):
    f.text(x+96, 30, t, 16, b=True)
    for y, c in ((90, "org"), (190, "teal")):
        W = 48; a = x-8
        for k in b: f.line([(a, y), (x+(k+1)*W-10, y)], c, 10); a = x+(k+1)*W+10
        f.line([(a, y), (x+4*W+8, y)], c, 10)
    for i, l in enumerate(g): xx = x+(i+.5)*48; f.line([(xx, 62), (xx, 218)], "red", 5); f.text(xx, 240, l, 15, b=True)
    f.text(x+96, 275, "2 breaks: wider, more wiring" if b else "no breaks", 14, "red" if b else "teal")
f.save("stick-breaks.svg")

# ---------- what is VLSI: the scale
f = F(430, "Number of transistors on a logarithmic scale, from one inverter to a modern AI chip")
R = [("Inverter", 2, "2", 0), ("1-bit full adder", 36, "36", 0), ("32-bit adder", 1140, "1,140", 0), ("Intel 4004, 1971", 2300, "2,300", 1), ("32-bit multiplier", 43492, "43,492", 0), ("Small RISC-V processor", 79000, "about 79,000", 0), ("Nvidia Blackwell, 2024", 208e9, "208 billion", 1)]
sx = lambda n: 195+math.log10(n)/11.5*275
for e, t in ((0, "1"), (3, "1 thousand"), (6, "1 million"), (9, "1 billion")): f.line([(sx(10**e), 20), (sx(10**e), 372)], "grid", 1.2); f.text(sx(10**e), 392, t, 13, "mut")
for i, (n, v_, l, k) in enumerate(R):
    y = 32+i*49; f.text(185, y+18, n, 14, a="end"); f.rect(195, y, sx(v_)-195, 26, "org" if k else "teal", "orgf" if k else "tealf"); f.text(sx(v_)+8, y+18, l, 14, a="start", b=True)
f.text(280, 418, "Green: our own designs, counted by a tool. Orange: published figures. Each line is ×1,000.", 13.5, "mut")
f.save("vlsi-scale.svg")

f = F(330, "How a VLSI chip is made: idea, design, manufacture, package and test, product")
R = [("Specification", "what the chip must do"), ("Design", "code, circuits, checks, layout"), ("Manufacture", "layers built on a silicon wafer"), ("Package and test", "cut, wired up, tried one by one"), ("Product", "phone, car, server, satellite")]
for i, (a, b) in enumerate(R):
    y = 16+i*62; c, cf = (("teal", "tealf") if i < 2 else ("org", "orgf") if i < 4 else ("ink", "soft")); f.rect(30, y, 190, 44, c, cf, 1.8, 5); f.text(125, y+28, a, 15, b=True); f.text(240, y+28, b, 14.5, a="start")
    if i < 4: f.arrow(125, y+45, 125, y+60, "mut")
f.save("vlsi-chain.svg")
