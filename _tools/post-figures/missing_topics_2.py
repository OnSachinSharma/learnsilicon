"""python3 missing_topics_2.py : figures for the second set of articles of 2 Jan 2027
(quantum chips, Verilog basics, free tool flow, AI in chip design, VLSI as a career, in-memory computing)."""
import os, math, json
here = os.path.dirname(os.path.abspath(__file__)); __file__ = os.path.join(here, "memcmp.py")
exec(open(__file__).read().split("# ---------- 1 hierarchy")[0])
L10 = math.log10

# ---------- quantum 1: heat against one qubit step
f = F(300, "Random heat energy compared with the energy step of a 5 GHz qubit: 1,250 times larger at room temperature, 17 times larger at 4 kelvin, 12 times smaller at 20 millikelvin")
x = lambda r: 320+L10(r)*50
f.line([(x(1), 30), (x(1), 232)], "red", 2, dash="6 4"); f.text(x(1), 254, "energy of one qubit step", 14, "red")
for i, (t, r, l) in enumerate((("Room, 300 K", 1250, "×1,250"), ("Liquid helium, 4 K", 16.7, "×17"), ("Fridge, 0.02 K", 1/12, "÷12"))):
    y = 44+i*64; a, b = sorted((x(1), x(r))); f.rect(a, y, b-a, 36, "org" if r > 1 else "teal", "orgf" if r > 1 else "tealf"); f.text(168, y+23, t, 15, a="end")
    f.text(x(r)+(8 if r > 1 else -8), y+24, l, 15, a="start" if r > 1 else "end", b=True)
f.text(280, 286, "Each bar: random heat against the qubit's energy step (log scale).", 13.5, "mut")
f.save("quantum-heat.svg")

# ---------- quantum 2: the fridge
f = F(450, "A quantum computer with superconducting or silicon qubits: ordinary electronics at room temperature, control chips at 3 to 4 kelvin, qubit chip at about 20 millikelvin")
R = [(20, "Room temperature, 300 K", "ordinary computers, signal generators", "ink", "soft"), (165, "About 3 to 4 K", "cryo-CMOS control chips (the new idea)", "org", "orgf"), (310, "About 0.02 K", "the qubit chip", "teal", "tealf")]
for y, a, b, c, cf in R: f.rect(20, y, 370, 82, c, cf, 1.8, 6); f.text(40, y+34, a, 17, a="start", b=True); f.text(40, y+60, b, 14.5, a="start")
for i in range(12): f.line([(60+i*26, 103), (60+i*26, 164)], "red" if i in (3, 8) else "grid", 2 if i in (3, 8) else 1.4)
for i in range(12): f.line([(60+i*26, 248), (60+i*26, 309)], "red", 1.8)
f.text(408, 125, "few wires,\nif control moves\ninto the fridge", 14, a="start"); f.text(408, 270, "many short\nwires", 14, a="start"); f.text(408, 60, "plenty of power", 14, "mut", "start"); f.text(408, 210, "some cooling", 14, "mut", "start"); f.text(408, 350, "almost no cooling:\nabout 1 mW\nat 0.1 K", 14, "mut", "start")
f.text(280, 428, "Grey lines: the wires that would be needed without the middle layer.", 13.5, "mut")
f.save("quantum-fridge.svg")

# ---------- quantum 3: copies help only below a threshold
P = {.01: [.01, 2.98e-4, 9.85e-6, 3.42e-7, 1.22e-8], .1: [.1, .028, .00856, .00273, 8.91e-4], .3: [.3, .216, .163, .126, .0988], .6: [.6, .648, .683, .71, .733]}
f = F(410, "Chance that a majority vote is wrong against number of copies. It falls fast if each copy fails 1 percent of the time, and rises if each fails 60 percent of the time.")
px = lambda n: 90+(n-1)/8*330; py = lambda p: 30-L10(p)*36
for e in (0, -2, -4, -6, -8): f.line([(90, py(10**e)), (420, py(10**e))], "grid", 1); f.text(82, py(10**e)+5, {0: "always", -2: "1 in 100", -4: "1 in 10⁴", -6: "1 in 10⁶", -8: "1 in 10⁸"}[e], 13, "mut", "end")
for p, c, t in ((.01, "teal", "each copy fails\n1% of the time"), (.1, "blu", "10%"), (.3, "org", "30%"), (.6, "red", "60%: worse\nwith more copies")):
    f.line([(px(n), py(v_)) for n, v_ in zip((1, 3, 5, 7, 9), P[p])], c, 2.6)
    for n, v_ in zip((1, 3, 5, 7, 9), P[p]): f.dot(px(n), py(v_), 3.5, c)
    f.text(430, py(P[p][-1])+(5 if p != .6 else -6) + (8 if p == .3 else 0)+(-12 if p == .01 else 0), t, 13.5, c, "start")
for n in (1, 3, 5, 7, 9): f.text(px(n), 345, str(n), 14, "mut")
f.text(255, 370, "number of copies", 14, "mut"); f.text(280, 398, "Chance that the majority vote is wrong. Our calculation.", 13.5, "mut")
f.save("quantum-copies.svg")

# ---------- Verilog 1: sizes
f = F(520, "Estimated transistors for each basic circuit, without the flip-flops")
R = [("Half adder", 16, 0), ("Six gates together", 20, 0), ("Priority encoder, 4 to 2", 24, 0), ("Decoder, 2 to 4", 28, 0), ("Multiplexer, 4 to 1", 34, 0), ("Full adder", 36, 0), ("Full subtractor", 38, 0), ("Comparator, 4-bit", 126, 0), ("Adder, 4-bit", 152, 0), ("D flip-flop", 0, 1), ("T flip-flop", 2, 1), ("JK flip-flop", 14, 1), ("Shift register, 4-bit", 0, 4), ("Counter, 4-bit", 46, 4)]
for i, (n, t, q) in enumerate(R):
    y = 14+i*33; f.text(190, y+17, n, 14, a="end"); w = t*1.35; wq = q*24*1.35
    if t: f.rect(200, y, w, 24, "teal", "tealf")
    if q: f.rect(200+w, y, wq, 24, "org", "orgf")
    f.text(208+w+wq, y+17, str(t+24*q), 14, a="start", b=True)
f.text(280, 500, "Green: logic, counted by Yosys. Orange: flip-flops, at 24 transistors each.", 13.5, "mut")
f.save("verilog-basics-size.svg")

# ---------- Verilog 2: latch against multiplexer
f = F(260, "With an else branch the tool builds a multiplexer. Without it the tool builds a latch that remembers.")
for o, t, c, n, l in ((20, "if … else …", "teal", "multiplexer", "no memory"), (295, "if … (else forgotten)", "red", "latch", "remembers the old value")):
    f.text(o+122, 28, t, 16, b=True); f.rect(o+72, 60, 100, 110, c, c+"f", 2, 4); f.text(o+122, 120, n, 15, b=True)
    f.arrow(o+20, 90, o+70, 90); f.text(o+14, 95, "a", 15, a="end"); f.arrow(o+173, 115, o+225, 115); f.text(o+234, 120, "y", 15)
    if o < 100: f.arrow(o+20, 140, o+70, 140); f.text(o+14, 145, "b", 15, a="end")
    f.arrow(o+122, 205, o+122, 173); f.text(o+122, 223, "sel", 15); f.text(o+122, 248, l, 14, c)
f.save("verilog-latch.svg")

# ---------- tools 1: two routes
f = F(560, "Two routes with free tools. Digital: write Verilog, simulate with Icarus, view with GTKWave, synthesise with Yosys, place and route with LibreLane. Analog: draw the circuit, simulate with ngspice, draw the layout in Magic, check rules, compare with Netgen, simulate again.")
A = [("Write Verilog", "any text editor"), ("Simulate", "Icarus Verilog"), ("Look at waves", "GTKWave"), ("Turn into gates", "Yosys"), ("Place and route", "LibreLane, OpenROAD")]
B = [("Describe the circuit", "text file, or Xschem"), ("Simulate", "ngspice"), ("Draw the layout", "Magic or KLayout"), ("Check the rules (DRC)", "Magic"), ("Compare (LVS)", "Netgen"), ("Simulate the layout", "ngspice")]
f.text(145, 30, "Digital route", 17, b=True); f.text(415, 30, "Transistor route", 17, b=True)
for o, S, c in ((30, A, "teal"), (300, B, "org")):
    for i, (a, b) in enumerate(S):
        y = 48+i*78; f.rect(o, y, 230, 56, c, c+"f", 1.8, 5); f.text(o+115, y+24, a, 15, b=True); f.text(o+115, y+44, b, 14)
        if i < len(S)-1: f.arrow(o+115, y+57, o+115, y+76, "mut")
f.rect(30, 438, 230, 56, "ink", "soft", 1.8, 5); f.text(145, 471, "Layout file (GDS)", 15, b=True); f.arrow(145, 417, 145, 436, "mut")
f.text(280, 540, "In this article we run every step except place and route.", 13.5, "mut")
f.save("free-tools-routes.svg")

# ---------- tools 2: the inverter as drawn in Magic (same numbers as inv.tcl)
f = F(560, "Layout of the inverter: PMOS in the n-well on top, NMOS below, one vertical gate, metal rails for VDD and VSS")
S = 62; X = lambda a: 205+a*S; Y = lambda b: 400-b*S
def r(x1, y1, x2, y2, c, cf, sw=1.4, dash=None): f.rect(X(x1), Y(y2), (x2-x1)*S, (y2-y1)*S, c, cf, sw, 0, dash)
r(-1.15, 1.95, 1.43, 5.75, "mut", "soft", 1.6, "7 4")
r(-1.1, 5.0, 1.38, 5.6, "blu", "bluf"); r(-1.1, -1.1, 1.38, -.5, "blu", "bluf")
r(-.7, 0, .98, 1, "teal", "tealf", 2); r(-.7, 2.6, .98, 4.6, "org", "orgf", 2)
r(0, -.3, .28, 4.9, "red", "redf", 1.8); r(-.6, 1.48, 0, 2.02, "red", "redf", 1.8)
for q in ((-.6, -.5, -.24, .96), (-.6, 2.64, -.24, 5.0), (.52, .04, .88, 4.56), (-.5, 1.45, -.14, 2.05)): r(*q, "blu", "bluf", 1.4)
def cts(x, y1, y2, n):
    for i in range(n): yy = y1+(i+.5)*(y2-y1)/n; f.rect(X(x)-5, Y(yy)-5, 10, 10, "ink", "ink", .5)
cts(-.42, .1, .9, 2); cts(.7, .1, .9, 2); cts(-.42, 2.7, 4.5, 5); cts(.7, 2.7, 4.5, 5); cts(-.32, 1.5, 2.0, 1)
for a in (-.3, .15, .6):
    for b in (-.8, 5.3): f.rect(X(a)-5, Y(b)-5, 10, 10, "ink", "ink", .5)
T = [(5.3, "VDD rail, tied to the n-well"), (3.6, "PMOS, 2 µm wide"), (2.35, "n-well (dashed)"), (1.5, "output Y (metal)"), (.5, "NMOS, 1 µm wide"), (-.8, "VSS rail, tied to the substrate")]
for b, t in T: f.line([(X(1.5) if "rail" in t or "n-well (" in t else X(.95), Y(b)), (322, Y(b))], "mut", 1.1); f.text(328, Y(b)+5, t, 14, a="start")
f.text(X(-.7), Y(1.75)+5, "input A", 14, a="end"); f.text(X(.14), Y(-.34)+15 , "", 13)
f.text(280, 505, "Red: polysilicon gate, 0.28 µm long. Blue: metal. Small squares: contacts.", 14, "mut"); f.text(280, 530, "The whole cell is 2.6 µm wide and 7.1 µm tall.", 14, "mut")
f.save("free-tools-inverter.svg")

# ---------- AI 1: map
f = F(560, "Where AI helps in chip design: searching settings, predicting slow results, sorting data, and drafting text and code")
R = [("Specification and RTL", "draft text and code", "draft", "read and test every line"), ("Verification", "pick tests, group failures", "sort", "run the regression in full"), ("Synthesis", "try many tool settings", "search", "the tool's own report"), ("Placement and routing", "search, predict congestion", "search", "timing and rule checks"), ("Sign-off", "predict the slow checks", "predict", "the trusted tool, always"), ("Mask making", "predict the mask shape", "predict", "a physical simulation"), ("Factory and test", "spot patterns in wafer maps", "sort", "engineers find the cause")]
C = {"draft": ("red", "redf"), "sort": ("blu", "bluf"), "search": ("teal", "tealf"), "predict": ("org", "orgf")}
f.text(95, 28, "Step", 14, "mut"); f.text(280, 28, "What AI does", 14, "mut"); f.text(465, 28, "What proves it right", 14, "mut")
for i, (a, b, k, d) in enumerate(R):
    y = 42+i*66; c, cf = C[k]; f.rect(12, y, 166, 50, "ink", "soft", 1.4, 5); f.text(95, y+30, a, 13.5, b=True); f.rect(186, y, 188, 50, c, cf, 1.8, 5); f.text(280, y+30, b, 13.5); f.rect(382, y, 168, 50, "ink", "pap", 1.4, 5); f.text(466, y+30, d, 13)
for i, (k, t) in enumerate((("draft", "drafting"), ("sort", "sorting"), ("search", "searching"), ("predict", "predicting"))): f.rect(60+i*120, 520, 16, 16, *C[k]); f.text(82+i*120, 533, t, 14, a="start")
f.save("ai-eda-map.svg")

# ---------- AI 2: search experiment
W = json.load(open(os.path.join(here, "abc_recipes.json"))); base = 21242; B = {}
for k, n in W.items(): b = math.floor((int(k)/base-1)*100); B[b] = B.get(b, 0)+n
f = F(400, "Results of 720 random recipes against the standard recipe. Most are within one percent of it. The best random one is 4.8 percent better, and the best evolved one 5.0 percent better.")
bx = lambda p: 60+(p+6)/17*460
m = max(B.values())
for b, n in sorted(B.items()): f.rect(bx(b), 300-n/m*210, 460/17, n/m*210, "teal" if b < 0 else "org", "tealf" if b < 0 else "orgf", 1.3); f.text(bx(b)+13.5, 292-n/m*210, str(n), 13)
f.line([(50, 300), (530, 300)], "ink", 1.4); f.line([(bx(0), 62), (bx(0), 300)], "red", 2, dash="6 4"); f.text(bx(0)+8, 62, "standard recipe", 14, "red", "start")
for p in (-5, 0, 5, 10): f.text(bx(p), 320, f"{p:+d}%" if p else "0", 13.5, "mut")
f.arrow(bx(-5), 200, bx(-5), 268, "ink"); f.text(bx(-5)-22, 172, "best evolved\n−5.0%", 14, a="start")
f.text(290, 346, "size × depth of the circuit, against the standard recipe", 14, "mut"); f.text(290, 378, "Numbers on the bars: how many of the 720 random recipes.", 13.5, "mut")
f.save("ai-eda-search.svg")

# ---------- career: pay bands
f = F(330, "C-DAC contract pay bands in lakh rupees per year: project associate 3.60 to 5.04, project engineer 4.49 to 7.11, senior project engineer 8.49 to 14, project manager 12.63 to 22.90")
R = [("Project associate", "fresher", 3.6, 5.04), ("Project engineer", "0 to 4 years", 4.49, 7.11), ("Senior project engineer", "about 4 to 7 years", 8.49, 14), ("Project manager", "about 9 to 15 years", 12.63, 22.9)]
cx = lambda v_: 200+v_/25*330
for v_ in (0, 5, 10, 15, 20, 25): f.line([(cx(v_), 20), (cx(v_), 262)], "grid", 1); f.text(cx(v_), 282, str(v_), 13, "mut")
for i, (a, b, lo, hi) in enumerate(R):
    y = 30+i*60; f.text(188, y+14, a, 14, a="end", b=True); f.text(188, y+33, b, 13.5, "mut", "end"); f.rect(cx(lo), y+4, cx(hi)-cx(lo), 26, "teal", "tealf"); f.text((cx(hi)+8) if i < 3 else cx(lo)-8, y+22, f"{lo:.2f} to {hi:.2f}", 13.5, a="start" if i < 3 else "end")
f.text(365, 312, "lakh rupees per year", 14, "mut")
f.save("vlsi-career-pay-bands.svg")

# ---------- in-memory 1: crossbar
f = F(430, "A memory array that multiplies. Input voltages enter on rows, each cell's conductance is a weight, and currents add up on the columns.")
for i in range(3): y = 90+i*80; f.line([(90, y), (440, y)], "blu", 3); f.text(78, y+5, f"V{i+1}", 16, "blu", "end", b=True)
for j in range(3): x_ = 160+j*110; f.line([(x_, 60), (x_, 320)], "org", 3); f.arrow(x_, 320, x_, 345, "org", 3); f.text(x_, 370, f"I{j+1}", 16, "org", b=True)
for i in range(3):
    for j in range(3):
        a, b = 160+j*110, 90+i*80; f.line([(a-34, b), (a, b+34)], "teal", 2); f.rect(a-30, b+6, 24, 20, "teal", "tealf"); f.dot(a-36, b, 3, "blu"); f.dot(a, b+36, 3, "org"); f.text(a+8, b+28, f"G{i+1}{j+1}", 13, "mut", "start")
f.text(456, 95, "inputs\nas voltages", 14, "blu", "start"); f.text(456, 185, "weights as\nconductance", 14, "teal", "start"); f.text(456, 345, "answers\nas currents", 14, "org", "start")
f.text(280, 40, "I1 = V1×G11 + V2×G21 + V3×G31", 16, b=True); f.text(280, 412, "All nine multiplications and the additions happen at the same moment.", 13.5, "mut")
f.save("cim-crossbar.svg")

# ---------- in-memory 2: accuracy
f = F(400, "Accuracy of a small digit reader against random error in its weights. 97.1 percent with no error, 95.4 at 5 percent, 89.7 at 10 percent, 66 at 20 percent and 41.9 at 30 percent.")
V = [(0, 97.1, 97.1), (2, 96.8, 95.8), (5, 95.4, 91.8), (10, 89.7, 80.7), (15, 78.9, 52.7), (20, 66, 40.5), (30, 41.9, 16.3)]
ax = lambda s: 80+s/30*420; ay = lambda a: 320-a/100*280
for a in (0, 25, 50, 75, 100): f.line([(80, ay(a)), (500, ay(a))], "grid", 1); f.text(72, ay(a)+5, f"{a}%", 13, "mut", "end")
for s in (0, 5, 10, 15, 20, 30): f.text(ax(s), 340, f"{s}%", 13, "mut")
f.line([(ax(s), ay(a)) for s, a, b in V], "teal", 3); f.line([(ax(s), ay(b)) for s, a, b in V], "red", 2, dash="6 4")
for s, a, b in V: f.dot(ax(s), ay(a), 4, "teal")
f.text(ax(16.5), ay(84), "average of 40 chips", 14, "teal", "start"); f.text(ax(5), ay(45), "worst of 40 chips", 14, "red", "start")
f.text(290, 364, "random error of each stored weight", 14, "mut"); f.text(280, 390, "Digits read correctly, out of 719 test pictures. Our simulation.", 13.5, "mut")
f.save("cim-accuracy.svg")

# ---------- neuromorphic: spiking neuron
f = F(330, "A leaky neuron. Its level rises with each input, leaks away in between, and sends a spike when it reaches the limit.")
v_ = 0; pts = []; sp = []; lev = lambda u: 190-u*120
inp = [3, 7, 9, 11, 22, 30, 32, 34, 35, 46]
for t in range(56):
    v_ *= .9; 
    if t in inp: v_ += .38
    pts.append((80+t*8, lev(v_)))
    if v_ >= 1: sp.append(t); pts.append((80+t*8, lev(0))); v_ = 0
f.line([(80, lev(1)), (528, lev(1))], "red", 1.6, dash="6 4"); f.text(76, lev(1)+5, "limit", 14, "red", "end"); f.line(pts, "teal", 2.4); f.text(76, lev(.3), "level", 14, "teal", "end")
for t in inp: f.line([(80+t*8, 238), (80+t*8, 214)], "blu", 3)
f.text(76, 232, "in", 14, "blu", "end"); f.text(76, 282, "out", 14, "org", "end")
for t in sp: f.line([(80+t*8, 290), (80+t*8, 258)], "org", 4)
f.text(280, 320, "Inputs close together make it fire. Lonely inputs leak away.", 13.5, "mut"); f.text(300, 34, "time →", 14, "mut")
f.save("neuron-spikes.svg")
print("spikes", sp)

# ---------- career: openings over two years
f = F(330, "Open roles at the 50 largest chip design centres in India: 3,760 in May 2024, 3,040 in January 2025, 3,181 in March 2025, about 2,874 in spring 2025, 2,426 in January 2026, 3,549 in March 2026")
O = [(4, 3760, "3,760"), (12, 3040, "3,040"), (14, 3181, "3,181"), (16, 2874, "2,874"), (24, 2426, "2,426"), (25, 3077, "3,077"), (26, 3549, "3,549")]
ox = lambda m: 70+(m-3)/24*440; oy = lambda n: 265-n/4000*225
for n in (0, 1000, 2000, 3000, 4000): f.line([(70, oy(n)), (520, oy(n))], "grid", 1); f.text(62, oy(n)+5, f"{n:,}", 13, "mut", "end")
f.line([(ox(m), oy(n)) for m, n, l in O], "teal", 2.6)
for (m, n, l), (dx, dy) in zip(O, ((0, -12), (-4, 24), (4, -12), (4, 24), (-6, 24), (-28, 0), (-2, -12))): f.dot(ox(m), oy(n), 4, "teal"); f.text(ox(m)+dx, oy(n)+dy, l, 13.5, b=True)
for m, t in ((4, "May 2024"), (13, "early 2025"), (25, "early 2026")): f.text(ox(m), 288, t, 13.5, "mut")
f.text(280, 318, "Open roles at the 50 largest design centres. Data: Careernet reports.", 13.5, "mut")
f.save("vlsi-career-openings.svg")
