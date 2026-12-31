"""python3 memcmp.py : figures for the memory comparison article and its PDF (Dec 2026).
Clean technical drawings: straight lines, light and dark colours, system letters. 560 wide.
Every plotted value is listed next to its source in the article."""
import os, math
from xml.sax.saxutils import escape
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../assets/img/posts/")
CSS = """svg{--ink:#1c1f23;--mut:#5f6670;--pap:#ffffff;--teal:#0f766e;--tealf:#d5efeb;--org:#b45309;--orgf:#fdebcf;--red:#b91c1c;--redf:#fbdcdc;--blu:#1d4ed8;--bluf:#dbe6fd;--grid:#dfe2e6;--soft:#f4f6f7}
@media (prefers-color-scheme:dark){svg{--ink:#e6e8ea;--mut:#a5adb6;--pap:#171a1d;--teal:#5eead4;--tealf:#14403b;--org:#fbbf24;--orgf:#46340f;--red:#fca5a5;--redf:#4c1d1d;--blu:#93c5fd;--bluf:#1e3158;--grid:#33393f;--soft:#1f2327}}
text{font-family:"Helvetica Neue",Arial,"Liberation Sans",sans-serif}"""
v = lambda c: "none" if c == "none" else f"var(--{c})"
class F:
    def __init__(s, h, title, w=560): s.w, s.h, s.t, s.o = w, h, title, []
    def rect(s, x, y, w, h, c="ink", f="pap", sw=1.6, r=0, dash=None):
        s.o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" style="fill:{v(f)};stroke:{v(c)};stroke-width:{sw}"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
    def line(s, pts, c="ink", w=1.6, f="none", dash=None, close=False):
        d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ("Z" if close else "")
        s.o.append(f'<path d="{d}" style="fill:{v(f)};stroke:{v(c)};stroke-width:{w};stroke-linejoin:round;stroke-linecap:round"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
    def arrow(s, x1, y1, x2, y2, c="ink", w=1.6):
        s.line([(x1, y1), (x2, y2)], c, w); a = math.atan2(y2-y1, x2-x1)
        s.line([(x2, y2), (x2-9*math.cos(a-.4), y2-9*math.sin(a-.4)), (x2-9*math.cos(a+.4), y2-9*math.sin(a+.4))], c, 1, c, close=True)
    def dot(s, x, y, r=4, c="ink", f=None): s.o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" style="fill:{v(f or c)};stroke:{v(c)};stroke-width:1.8"/>')
    def text(s, x, y, t, size=14, c="ink", a="middle", b=False):
        for i, l in enumerate(t.split("\n")):
            s.o.append(f'<text x="{x:.1f}" y="{y+i*size*1.25:.1f}" font-size="{size}" text-anchor="{a}" style="fill:{v(c)}"' + (' font-weight="700"' if b else "") + f">{escape(l)}</text>")
    def save(s, n):
        open(OUT+n, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" width="{s.w}" height="{s.h}" role="img"><title>{escape(s.t)}</title><style>{CSS}</style><rect width="{s.w}" height="{s.h}" rx="10" style="fill:var(--pap)"/>' + "".join(s.o) + "</svg>\n")

# ---------- 1 hierarchy
f = F(372, "The memory ladder of a computer, with read time and a human time scale")
rows = [("SRAM", "on the processor chip", "about 1 ns", "1 second", 150, "teal"), ("DRAM and HBM", "beside the processor", "10 to 100 ns", "10 to 100 seconds", 225, "blu"), ("NAND flash", "the storage drive", "about 40 µs", "11 hours", 300, "org")]
f.text(160, 30, "Where the data sits", 14, "mut"); f.text(385, 30, "Time to read", 14, "mut"); f.text(494, 24, "If 1 ns\nwere 1 second", 13, "mut")
for i, (n, w, t, h, wd, c) in enumerate(rows):
    y = 56+i*96
    f.rect(160-wd/2, y, wd, 62, c, c+"f", 1.8, 5); f.text(160, y+26, n, 16, "ink", b=True); f.text(160, y+47, w, 13, "ink")
    f.text(385, y+37, t, 15, "ink", b=True); f.text(494, y+30, *(( "10 to 100\nseconds",) if i == 1 else (h,)), 15)
    if i < 2: f.arrow(160, y+64, 160, y+92, "mut")
f.line([(30, 330), (530, 330)], "grid"); f.text(280, 354, "Going down: far more room, far more waiting. Drawing is not to scale.", 13.5, "mut")
f.save("memory-ladder.svg")

# ---------- 2 eight cells
f = F(860, "How eight kinds of memory store one bit")
def fet(x, y, c="ink"):  # simple access transistor, vertical channel
    f.line([(x, y), (x, y+12), (x-9, y+12), (x-9, y+32), (x, y+32), (x, y+44)], c); f.line([(x-14, y+12), (x-14, y+32)], c, 2.4); f.line([(x-14, y+22), (x-26, y+22)], c)
def panel(i, name, what, tag):
    x, y = 12+(i % 2)*272, 12+(i//2)*210
    f.rect(x, y, 264, 200, "grid", "soft", 1.2, 8); f.text(x+14, y+26, name, 16, "ink", "start", True); f.text(x+250, y+25, tag, 12.5, "org" if tag.startswith("Forgets") else "teal", "end", True)
    f.text(x+132, y+170, what, 13); return x, y
FG, KP = "Forgets", "Keeps"
x, y = panel(0, "SRAM", "Two inverters hold each other.\nSix transistors for one bit.", FG)
def inv(cx, cy, d):
    f.line([(cx-16*d, cy-15), (cx-16*d, cy+15), (cx+12*d, cy)], "teal", 1.8, "tealf", close=True); f.dot(cx+16*d, cy, 3.5, "teal", "pap")
inv(x+132, y+70, 1); inv(x+132, y+120, -1)
f.line([(x+152, y+70), (x+190, y+70), (x+190, y+120), (x+148, y+120)]); f.line([(x+116, y+70), (x+74, y+70), (x+74, y+120), (x+112, y+120)])
f.text(x+212, y+100, "1", 20, "teal", b=True); f.text(x+52, y+100, "0", 20, "teal", b=True)
x, y = panel(1, "DRAM", "Charge in a tiny capacitor.\nIt leaks, so it needs refresh.", FG)
fet(x+118, y+44); f.line([(x+118, y+88), (x+118, y+98)]); f.line([(x+94, y+98), (x+142, y+98)], "blu", 3); f.line([(x+94, y+110), (x+142, y+110)], "blu", 3); f.line([(x+118, y+110), (x+118, y+126)]); f.line([(x+106, y+126), (x+130, y+126)])
for k in range(4): f.text(x+100+k*12, y+94, "+", 14, "blu", b=True)
f.arrow(x+146, y+104, x+178, y+122, "red"); f.text(x+214, y+128, "leaks", 13.5, "red"); f.text(x+72, y+70, "gate", 12.5, "mut", "end"); f.text(x+126, y+48, "bit line", 12.5, "mut", "start")
def flash(x, y, n):
    f.rect(x+72, y+42, 120, 22, "ink", "pap"); f.text(x+132, y+58, "gate", 12.5); f.rect(x+72, y+68, 120, 20, "org", "orgf")
    for k in range(6): f.text(x+84+k*19, y+83, "–", 15, "org", b=True)
    f.rect(x+48, y+94, 168, 34, "ink", "pap"); f.rect(x+48, y+94, 30, 16, "ink", "grid"); f.rect(x+186, y+94, 30, 16, "ink", "grid"); f.text(x+132, y+120, "silicon", 12.5, "mut")
    f.text(x+200, y+83, "trap", 12.5, "org", "start")
x, y = panel(2, "NAND flash", "Electrons in an insulated layer.\nCells in long strings, stacked high.", KP); flash(x, y, 0)
x, y = panel(3, "NOR flash", "Same idea, but each cell has its own\ncontact, so code can run from it.", KP); flash(x, y, 1)
x, y = panel(4, "MRAM", "Two magnets. Same direction: low\nresistance. Opposite: high.", KP)
for k, (yy, d, n) in enumerate([(42, -1, "free"), (100, 1, "fixed")]):
    f.rect(x+72, y+yy, 120, 28, "blu", "bluf"); f.arrow(x+132-38*d, y+yy+14, x+132+38*d, y+yy+14, "blu", 2.4); f.text(x+200, y+yy+19, n, 13, "mut", "start")
f.rect(x+72, y+74, 120, 22, "ink", "pap"); f.text(x+132, y+90, "thin barrier", 12.5, "mut")
x, y = panel(5, "RRAM", "A thin conducting path is made\nor broken inside an oxide.", KP)
for yy in (42, 116): f.rect(x+72, y+yy, 120, 14, "ink", "grid")
f.rect(x+72, y+56, 120, 60, "org", "orgf")
for a, b in [(132, 110), (126, 100), (135, 91), (129, 81), (134, 71), (130, 62)]: f.dot(x+a, y+b, 4.2, "red")
f.text(x+200, y+90, "oxide", 13, "mut", "start"); f.text(x+66, y+90, "path", 13, "red", "end")
x, y = panel(6, "PCM", "Heat turns a small spot from ordered\n(low resistance) to glassy (high).", KP)
f.rect(x+62, y+42, 140, 14, "ink", "grid"); f.rect(x+62, y+56, 140, 46, "blu", "bluf")
f.o.append(f'<path d="M{x+108} {y+102} A24 24 0 0 1 {x+156} {y+102}Z" style="fill:var(--redf);stroke:var(--red);stroke-width:1.8"/>'); f.rect(x+122, y+102, 20, 30, "red", "redf")
f.text(x+148, y+126, "heater", 13, "red", "start"); f.text(x+93, y+74, "ordered", 12.5, "blu"); f.text(x+132, y+97, "glassy", 11.5, "red")
x, y = panel(7, "FeRAM", "A crystal keeps its electric\npolarisation, up or down.", KP)
for yy in (42, 116): f.rect(x+72, y+yy, 120, 14, "ink", "grid")
f.rect(x+72, y+56, 120, 60, "teal", "tealf")
for k in range(4): f.arrow(x+90+k*28, y+106, x+90+k*28, y+66, "teal", 2.2)
f.save("memory-eight-cells.svg")

# ---------- log helper
def logax(f, x0, x1, lo, hi, y0, y1, ticks, step=1):
    X = lambda val: x0+(math.log10(val)-lo)/(hi-lo)*(x1-x0)
    for e, l in ticks: f.line([(X(10**e), y0), (X(10**e), y1)], "grid", 1); f.text(X(10**e), y1+20, l, 13, "mut")
    return X

# ---------- 3 write time
f = F(392, "Time to write, on a scale where each step is ten times longer")
X = logax(f, 96, 536, 0, 6, 44, 322, [(0, "1 ns"), (1, "10 ns"), (2, "100 ns"), (3, "1 µs"), (4, "10 µs"), (5, "100 µs"), (6, "1 ms")])
f.text(96, 28, "Time to write (each grid line is 10 times longer)", 14, "mut", "start")
D = [("SRAM", 1, 1, "teal"), ("DRAM", 10, 10, "teal"), ("FeRAM", 10, 10, "blu"), ("MRAM", 5, 50, "blu"), ("RRAM", 10, 100, "blu"), ("PCM", 50, 100, "blu"), ("NOR flash", 1e5, 1e6, "org"), ("NAND flash", 1e5, 1e6, "org")]
for i, (n, a, b, c) in enumerate(D):
    y = 62+i*34; f.text(86, y+5, n, 14, "ink", "end", True)
    if a == b: f.dot(X(a), y, 7, c)
    else: f.line([(X(a), y), (X(b), y)], c, 13)
f.text(316, 164, "The gap that new\nmemories try to fill", 14, "blu", "start", True); f.text(280, 374, "Teal: loses data without power. Blue: newer memories that keep it. Orange: flash.", 12.8, "mut")
f.save("memory-write-time.svg")

# ---------- 4 endurance
f = F(452, "Write endurance: best reported result against what products promise")
X = logax(f, 96, 536, 3, 16, 78, 352, [(3, "10³"), (5, "10⁵"), (7, "10⁷"), (9, "10⁹"), (11, "10¹¹"), (13, "10¹³"), (15, "10¹⁵")])
f.text(96, 28, "How many times one cell can be written", 14, "mut", "start")
f.dot(106, 52, 6, "org"); f.text(120, 57, "product or typical chip", 13.5, "ink", "start"); f.dot(300, 52, 6, "blu", "pap"); f.text(314, 57, "best reported by any company", 13.5, "ink", "start")
D = [("NAND flash", 3e3, 3e3, None), ("NOR flash", 1e5, 1e5, 1e6), ("RRAM", 1e4, 2.5e5, 1e12), ("MRAM", 1e6, 1e6, 1e16), ("PCM", None, None, 1e7), ("FeRAM", 1e13, 1e15, 1e15), ("DRAM", None, None, 1e16)]
for i, (n, a, b, l) in enumerate(D):
    y = 102+i*39; f.text(86, y+5, n, 14, "ink", "end", True)
    if a and l and l > b: f.line([(X(b), y), (X(l), y)], "mut", 1.4, dash="4 4")
    if l: f.dot(X(l), y, 7, "blu", "pap")
    if a and a != b: f.line([(X(a), y), (X(b), y)], "org", 12)
    elif a: f.dot(X(a), y, 7, "org")
f.text(X(1.2e10), 172, "gap: millions of times", 12.8, "mut"); f.text(X(1e11), 211, "ten billion times", 12.8, "mut")
f.line([(X(3.15e8), 78), (X(3.15e8), 352)], "red", 1.4, dash="6 4")
f.text(280, 402, "Red line: one write every second for ten years, about 315 million.\nMRAM's product value is for a flash-replacement chip.\nPCM and DRAM: we found no product figure to plot.", 12.8, "mut")
f.save("memory-endurance.svg")

# ---------- 5 energy
f = F(352, "Energy to do arithmetic and to fetch 64 bits, 7 nm class")
X = logax(f, 176, 520, -2, 4, 44, 282, [(-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10"), (2, "100"), (3, "1,000"), (4, "10,000")])
f.text(176, 28, "Energy in picojoules (each grid line is 10 times more)", 14, "mut", "start")
D = [("8-bit multiply + add", .077, .077, "teal", "0.077"), ("32-bit float multiply", 1.31, 1.31, "teal", "1.31"), ("Read small SRAM (8 KB)", 7.5, 7.5, "blu", "7.5"), ("Read larger SRAM (1 MB)", 14, 14, "blu", "14"), ("Move from HBM2", 250, 450, "org", "250 to 450"), ("Move from DDR DRAM", 1300, 1300, "org", "1,300")]
for i, (n, a, b, c, l) in enumerate(D):
    y = 52+i*38; f.text(168, y+17, n, 13.5, "ink", "end"); f.rect(176, y, X(b)-176, 24, c, c+"f", 1.4)
    if a != b: f.line([(X(a), y), (X(a), y+24)], c, 1.4, dash="3 3")
    f.text(X(b)+8, y+17, l, 13.5, "ink", "start", True)
f.text(280, 330, "Memory rows are for 64 bits. HBM2 and DDR count the input/output energy only.", 13, "mut")
f.save("memory-energy.svg")

# ---------- 6 DRAM cell shapes
f = F(330, "Three shapes for a DRAM cell")
T = [("Today: 6F²", "transistor lies flat,\ntall capacitor on top"), ("4F²", "transistor stands up,\nsmaller footprint"), ("3D DRAM", "cells lie on their side,\nstacked in tiers")]
for i, (a, b) in enumerate(T):
    x = 96+i*184; f.text(x, 28, a, 16, "ink", b=True); f.text(x, 258, b, 13.5)
    if i: f.line([(x-92, 16), (x-92, 280)], "grid")
f.rect(40, 190, 112, 34, "ink", "grid"); f.rect(78, 166, 36, 22, "teal", "tealf"); f.line([(128, 190), (128, 158)], "ink", 3); f.rect(112, 62, 32, 96, "blu", "bluf"); f.line([(56, 190), (56, 140)], "org", 3); f.text(56, 132, "bit line", 12.5, "org"); f.text(96, 210, "silicon", 12.5)
f.rect(236, 204, 88, 14, "org", "orgf"); f.text(280, 236, "bit line", 12.5, "org"); f.rect(268, 146, 24, 58, "ink", "grid"); f.rect(254, 160, 12, 30, "teal", "tealf"); f.rect(294, 160, 12, 30, "teal", "tealf"); f.rect(262, 50, 36, 96, "blu", "bluf")
f.rect(392, 52, 14, 170, "org", "orgf")
for k in range(5):
    y = 58+k*33; f.rect(406, y, 50, 20, "ink", "grid"); f.rect(422, y-5, 16, 30, "teal", "tealf"); f.rect(456, y, 74, 20, "blu", "bluf")
f.rect(98, 296, 14, 14, "teal", "tealf"); f.text(118, 308, "gate (word line)", 13, "ink", "start"); f.rect(250, 296, 14, 14, "blu", "bluf"); f.text(270, 308, "capacitor", 13, "ink", "start"); f.rect(364, 296, 14, 14, "org", "orgf"); f.text(384, 308, "bit line", 13, "ink", "start")
f.save("memory-dram-shapes.svg")

# ---------- 7 which memory
f = F(560, "A flow chart for choosing a memory")
def q(y, t):
    f.line([(170, y-36), (318, y), (170, y+36), (22, y)], "ink", 1.7, "soft", close=True); f.text(170, y-4, t, 13.5)
def ans(y, a, b, c="teal"):
    f.arrow(318, y, 362, y); f.text(339, y-7, "yes", 12.5, "mut"); f.rect(364, y-29, 184, 58, c, c+"f", 1.6, 5); f.text(456, y-6, a, 14.5, "ink", b=True); f.text(456, y+14, b, 12.5)
Q = [("Must it answer in\nabout a nanosecond?", "SRAM", "caches, registers", "teal"), ("Can it forget when\npower goes off?", "DRAM (HBM for speed)", "main memory, AI chips", "teal"), ("Do you need many\ngigabytes?", "NAND flash", "drives, phones, cards", "org"), ("Is it written nearly\nall the time?", "FeRAM or MRAM", "meters, event recorders", "blu"), ("Is it on a chip at\n28 nm or below?", "MRAM, RRAM or PCM", "program memory in MCUs", "blu")]
for i, (t, a, b, c) in enumerate(Q):
    y = 48+i*96; q(y, t); ans(y, a, b, c); f.arrow(170, y+36, 170, y+58); f.text(186, y+52, "no", 12.5, "mut", "start")
f.rect(62, 491, 216, 52, "org", "orgf", 1.6, 5); f.text(170, 513, "NOR flash", 14.5, "ink", b=True); f.text(170, 532, "boot code, older-node MCUs", 12.5)
f.save("memory-which-one.svg")

# ---------- 8 readiness
f = F(452, "How close each new memory idea is to a product, December 2026")
S = [("In products you can buy", "teal", ["HBM4 beside AI processors", "NAND with more than 300 layers", "MRAM, RRAM and PCM inside microcontrollers"]),
     ("Being qualified, sampled or specified", "blu", ["HBM4E: early mass production, customers testing", "332-layer NAND: samples", "High-bandwidth flash: first specification out"]),
     ("Working test chips", "org", ["176-layer ferroelectric NAND", "128 Mb fast MRAM on 16 nm", "Computing inside RRAM and PCM arrays"]),
     ("Research devices and small arrays", "red", ["16-tier 3D DRAM", "DRAM cell with no capacitor", "Oxide-transistor (IGZO) DRAM"])]
for i, (h, c, it) in enumerate(S):
    y = 14+i*108; f.rect(14+i*22, y, 532-i*22, 98, c, c+"f", 1.6, 6); f.text(30+i*22, y+24, h, 15, "ink", "start", True)
    for k, l in enumerate(it): f.dot(37+i*22, y+41+k*20, 2.4, c); f.text(48+i*22, y+46+k*20, l, 13.5, "ink", "start")
f.save("memory-readiness.svg")
