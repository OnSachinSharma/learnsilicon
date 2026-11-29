"""Diagrams for the RTL Design question bank.
Run: python3 _tools/question-banks/diagrams_rtl.py  (writes assets/questions/img/rtl-design/*.svg)
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from svglib import *

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "assets", "questions", "img", "rtl-design")
os.makedirs(OUT, exist_ok=True)
P = lambda n: os.path.join(OUT, n)


def mux_gates():
    s = SVG(760, 230, "AND, OR, NOT and XOR built from 2:1 muxes")
    items = [("NOT a", ["1", "0"], "a", "y = ~a"), ("a AND b", ["0", "b"], "a", "y = a & b"),
             ("a OR b", ["b", "1"], "a", "y = a | b"), ("a XOR b", ["b", "~b"], "a", "y = a ^ b")]
    for i, (title, ins, sel, eq) in enumerate(items):
        x = 40 + i * 185
        s.text(x + 60, 34, title, 14, TEAL, 700)
        m = s.mux(x + 50, 56, 2, 90, labels=["0", "1"], sel_label="")
        for (px, py), v in zip(m["in"], ins):
            s.line(px - 34, py, px, py)
            s.text(px - 40, py + 4, v, 13, INK, 700, "end", mono=True)
        yx, yy = m["y"]
        s.line(yx, yy, yx + 34, yy)
        s.text(yx + 40, yy + 4, "y", 13, INK, 700, "start", mono=True)
        sx, sy = m["s"]
        s.line(sx, sy, sx, sy + 34)
        s.text(sx, sy + 50, f"select = {sel}", 11.5, MUTED, 600)
        s.text(x + 70, 210, eq, 12.5, INK, 600, mono=True)
    s.save(P("mux-as-gates.svg"))


def mux10():
    s = SVG(640, 330, "10:1 mux from three 4:1 muxes")
    a = s.mux(150, 24, 4, 120, labels=["I0", "I1", "I2", "I3"], sel_label="s[1:0]")
    b = s.mux(150, 176, 4, 120, labels=["I4", "I5", "I6", "I7"], sel_label="s[1:0]")
    c = s.mux(400, 80, 4, 150, labels=["0", "1", "2", "3"], sel_label="")
    for m in (a, b):
        for px, py in m["in"]:
            s.line(px - 40, py, px, py)
    ins = c["in"]
    s.wire([a["y"], (330, a["y"][1]), (330, ins[0][1]), ins[0]])
    s.wire([b["y"], (350, b["y"][1]), (350, ins[1][1]), ins[1]])
    s.line(366, ins[2][1], ins[2][0], ins[2][1]); s.text(360, ins[2][1] + 4, "I8", 12, INK, 700, "end", mono=True)
    s.line(366, ins[3][1], ins[3][0], ins[3][1]); s.text(360, ins[3][1] + 4, "I9", 12, INK, 700, "end", mono=True)
    s.line(c["y"][0], c["y"][1], c["y"][0] + 50, c["y"][1], arrow=True)
    s.text(c["y"][0] + 58, c["y"][1] + 4, "y", 13, INK, 700, "start", mono=True)
    sx, sy = c["s"]
    s.line(sx, sy, sx, 268)
    s.text(sx, 288, "sel = s[3] ? {1, s[0]} : {0, s[2]}", 12, IND, 700, mono=True)
    s.text(sx, 308, "s = 0..7 picks a first-level mux, s = 8, 9 pick I8, I9", 11, MUTED, 500)
    s.save(P("mux10-from-mux4.svg"))


def cmos_nand():
    s = SVG(420, 330, "CMOS NAND2")
    s.line(110, 30, 310, 30, INK, 2.2); s.text(210, 22, "VDD", 12, INK, 700)
    s.line(110, 300, 310, 300, INK, 2.2); s.text(210, 320, "GND", 12, INK, 700)

    def pmos(x, ytop, g):
        s.line(x, ytop, x, ytop + 20); s.line(x, ytop + 20, x - 14, ytop + 20); s.line(x - 14, ytop + 12, x - 14, ytop + 48, INK, 2.4)
        s.line(x - 14, ytop + 40, x, ytop + 40); s.line(x, ytop + 40, x, ytop + 60)
        s.line(x - 22, ytop + 12, x - 22, ytop + 48, INK, 2); s.circle(x - 27, ytop + 30, 4)
        s.line(x - 31, ytop + 30, x - 52, ytop + 30); s.text(x - 58, ytop + 34, g, 12.5, INK, 700, "end", mono=True)

    def nmos(x, ytop, g):
        s.line(x, ytop, x, ytop + 20); s.line(x, ytop + 20, x - 14, ytop + 20); s.line(x - 14, ytop + 12, x - 14, ytop + 48, INK, 2.4)
        s.line(x - 14, ytop + 40, x, ytop + 40); s.line(x, ytop + 40, x, ytop + 60)
        s.line(x - 22, ytop + 12, x - 22, ytop + 48, INK, 2); s.line(x - 22, ytop + 30, x - 52, ytop + 30)
        s.text(x - 58, ytop + 34, g, 12.5, INK, 700, "end", mono=True)
    pmos(170, 30, "A"); pmos(290, 30, "B")
    s.line(170, 90, 290, 90); s.dot(230, 90)
    s.line(230, 90, 230, 130); s.dot(230, 130)
    s.line(230, 130, 330, 130, arrow=True); s.text(340, 134, "Y", 13, INK, 700, "start", mono=True)
    nmos(230, 130, "A"); nmos(230, 190, "B")
    s.line(230, 250, 230, 300)
    s.rect(16, 52, 86, 40, PURS, PUR, 1.2, 8); s.text(59, 68, "PMOS in", 10.5, PUR, 700); s.text(59, 83, "parallel", 10.5, PUR, 700)
    s.rect(16, 170, 86, 40, SKYS, SKY, 1.2, 8); s.text(59, 186, "NMOS in", 10.5, SKY, 700); s.text(59, 201, "series", 10.5, SKY, 700)
    s.save(P("cmos-nand2.svg"))


def seq10110():
    s = SVG(760, 320, "Mealy FSM for 10110 with overlap")
    st = [("S0", "idle"), ("S1", "1"), ("S2", "10"), ("S3", "101"), ("S4", "1011")]
    X = [80, 230, 380, 530, 680]; Y = 150; R = 34
    for (n, sub), x in zip(st, X):
        s.circle(x, Y, R, SOFT, TEAL, 2)
        s.text(x, Y - 2, n, 15, INK, 800); s.text(x, Y + 15, f'"{sub}"', 10.5, MUTED, 600, mono=True)
    # forward arcs
    fw = ["1/0", "0/0", "1/0", "1/0"]
    for i in range(4):
        s.line(X[i] + R, Y, X[i + 1] - R - 2, Y, TEAL, 1.8, arrow=True)
        s.text((X[i] + X[i + 1]) / 2, Y - 8, fw[i], 11.5, INK, 700, mono=True)
    # self loops
    def loop(x, lab, up=True):
        yy = Y - R if up else Y + R
        d = -1 if up else 1
        s.path(f"M{x - 14} {yy} C{x - 40} {yy + d * 50} {x + 40} {yy + d * 50} {x + 14} {yy + 2 * -d}", INK, 1.6, arrow=True)
        s.text(x, yy + d * 46, lab, 11.5, INK, 700, mono=True)
    loop(80, "0/0"); loop(230, "1/0")
    # back arcs (below)
    def back(i, j, lab, depth, col=INK):
        x1, x2 = X[i], X[j]
        s.path(f"M{x1 - 8} {Y + R} C{x1 - 20} {Y + R + depth} {x2 + 20} {Y + R + depth} {x2 + 8} {Y + R + 2}", col, 1.6, arrow=True)
        s.text((x1 + x2) / 2, Y + R + depth * 0.75 + 17, lab, 11.5, col, 700, mono=True)
    back(2, 0, "0/0", 60)
    back(3, 2, "0/0", 40)
    back(4, 2, "0/1", 95, ROSE)
    # S4 --1--> S1 (above)
    s.path(f"M{X[4] - 10} {Y - R} C{X[4] - 60} {Y - R - 90} {X[1] + 60} {Y - R - 90} {X[1] + 10} {Y - R - 2}", INK, 1.6, arrow=True)
    s.text((X[4] + X[1]) / 2, Y - R - 70, "1/0", 11.5, INK, 700, mono=True)
    s.text(380, 308, "label = input / output.  Red arc: pattern found, keep the overlap \"10\".", 11.5, MUTED, 600)
    s.save(P("seq-10110-mealy.svg"))


def div3():
    s = SVG(760, 250, "Divide by 3 with 50% duty cycle")
    st = 48
    rows = [("clk", "c" * 9, INK),
            ("cnt", "[2]=[0]=[1]=[2]=[0]=[1]=[2]=[0]=[1]=", SKY),
            ("a", "001111110000001111110000"[:0] + "", TEAL)]
    # build a and b by half-steps: use 0/1 per half period with step/2
    s.waves(20, 34, st, rows[:1], 80)
    # cnt bus: each period one value (2 half-steps -> one step of width st)
    x0 = 20 + 80
    vals = ["2", "0", "1", "2", "0", "1", "2", "0", "1"]
    for i, v in enumerate(vals):
        x = x0 + i * st
        s.path(f"M{x} {77} L{x + 4} {68} L{x + st - 4} {68} L{x + st} {77} L{x + st - 4} {86} L{x + 4} {86} Z", SKY, 1.4, "#fff")
        s.text(x + st / 2, 81, v, 10.5, INK, 600, mono=True)
    s.text(90, 81, "cnt", 12, INK, 600, "end", mono=True)
    half = st / 2

    def level_wave(y, name, bits, col):
        s.text(90, y + 13, name, 12, INK, 600, "end", mono=True)
        pts = []
        for i, b in enumerate(bits):
            lv = y if b == "1" else y + 18
            x = x0 + i * half
            if pts and pts[-1][1] != lv:
                pts.append((x, pts[-1][1]))
            pts.append((x, lv)); pts.append((x + half, lv))
        s.poly(pts, col, 2.2)
    # a: posedge flop, high for one period when cnt == 0 (a <= cnt==2)
    a = "00" + "11" + "0000" + "11" + "0000" + "11" + "00"
    b = "000" + "11" + "0000" + "11" + "0000" + "11" + "0"
    o = "00" + "111" + "000" + "111" + "000" + "111" + "0"
    level_wave(104, "a", a, TEAL)
    level_wave(140, "b", b, AMB)
    level_wave(182, "a|b", o, ROSE)
    for k in (1, 4, 7):
        X = x0 + k * st
        s.line(X, 28, X, 206, LINE, 1, "4 4")
    s.text(x0 + 1 * st + 1.5 * st / 2 * 1, 230, "", 1)
    X1 = x0 + st; X2 = x0 + 2.5 * st; X3 = x0 + 4 * st
    s.line(X1, 214, X2, 214, ROSE, 1.4); s.line(X2, 214, X3, 214, MUTED, 1.4)
    s.text((X1 + X2) / 2, 232, "1.5 T high", 11, ROSE, 700); s.text((X2 + X3) / 2, 232, "1.5 T low", 11, MUTED, 700)
    s.text(600, 120, "a: posedge flop", 11, TEAL, 700, "start")
    s.text(600, 156, "b: a on negedge", 11, AMB, 700, "start")
    s.text(600, 198, "out = a | b", 11, ROSE, 700, "start")
    s.save(P("div3-50.svg"))


def setup_hold():
    s = SVG(700, 210, "Setup and hold window")
    x0, y = 60, 40
    s.text(50, y + 40, "clk", 12, INK, 600, "end", mono=True)
    s.poly([(x0, y + 54), (330, y + 54), (330, y + 20), (560, y + 20), (560, y + 54), (640, y + 54)], INK, 2.2)
    s.rect(250, 100, 80, 46, AMBS, AMB, 1.2, 0)
    s.rect(330, 100, 50, 46, ROSES, ROSE, 1.2, 0)
    s.text(50, 128, "D", 12, INK, 600, "end", mono=True)
    s.path("M60 123 L80 105 L230 105 L240 123 L230 141 L80 141 Z", SKY, 1.6, "#fff")
    s.text(155, 127, "old / changing", 10.5, MUTED, 600)
    s.path("M240 123 L250 105 L630 105 M250 141 L630 141 M240 123 L250 141", SKY, 1.8)
    s.text(470, 127, "D must be stable here", 11.5, TEAL, 700)
    s.line(330, 30, 330, 170, INK, 1, "4 4")
    s.text(290, 166, "Tsetup", 11.5, AMB, 700); s.text(355, 166, "Thold", 11.5, ROSE, 700)
    s.text(330, 196, "Data changing inside the shaded window can make the flop metastable.", 11.5, MUTED, 600)
    s.save(P("setup-hold-window.svg"))


def timing_path():
    s = SVG(760, 290, "Register-to-register timing path")
    l = s.flop(80, 40, "launch FF1", fill=SOFT)
    c = s.cloud(250, 52, 200, 46, "combinational logic  Tcomb")
    r = s.flop(560, 40, "capture FF2", fill=SOFT)
    s.wire([l["q"], c["l"]], arrow=True); s.wire([c["r"], r["d"]], arrow=True)
    s.text(185, 52, "Tclk-q", 11, MUTED, 700)
    s.text(30, 174, "clk", 12, INK, 700, "start", mono=True)
    s.wire([(60, 170), (380, 170)])
    s.wire([(70, 170), (70, l["clk"][1]), l["clk"]], dots=[(70, 170)])
    s.notg(400, 157, 26); s.notg(450, 157, 26)
    s.wire([(380, 170), (400, 170)]); s.wire([(482, 170), (530, 170), (530, r["clk"][1]), r["clk"]])
    s.text(450, 204, "extra clock-tree delay to FF2: skew = t_capture − t_launch", 11.5, IND, 700)
    s.text(380, 244, "Setup: Tclk-q + Tcomb(max) + Tsetup ≤ Tclk + skew − uncertainty", 12, TEAL, 700, mono=True)
    s.text(380, 266, "Hold:  Tclk-q + Tcomb(min) ≥ Thold + skew + uncertainty", 12, ROSE, 700, mono=True)
    s.save(P("timing-path.svg"))


def two_flop():
    s = SVG(760, 230, "Two-flop synchronizer")
    s.rect(18, 22, 200, 186, SKYS, SKY, 1, 12, "6 5"); s.text(118, 42, "clk_a domain", 12, SKY, 700)
    s.rect(240, 22, 500, 186, SOFT, TEAL, 1, 12, "6 5"); s.text(490, 42, "clk_b domain", 12, TEAL, 700)
    a = s.flop(110, 70, "src", fill="#fff", stroke=SKY)
    f1 = s.flop(300, 70, "sync1", fill="#fff")
    f2 = s.flop(440, 70, "sync2", fill="#fff")
    s.wire([(60, a["d"][1]), a["d"]], arrow=True); s.text(56, a["d"][1] - 8, "data", 11, INK, 600, "start", mono=True)
    s.wire([a["q"], f1["d"]], arrow=True)
    s.wire([f1["q"], f2["d"]], arrow=True)
    s.wire([f2["q"], (640, f2["q"][1])], arrow=True); s.text(648, f2["q"][1] + 4, "safe to use", 11.5, TEAL, 700, "start")
    s.text(328, 166, "may go metastable", 10.5, ROSE, 700)
    s.wire([(40, 180), (90, 180), (90, a["clk"][1]), a["clk"]]); s.text(36, 184, "clk_a", 11, INK, 600, "end", mono=True)
    s.wire([(270, 180), (420, 180)], dots=[(280, 180)])
    s.wire([(280, 180), (280, f1["clk"][1]), f1["clk"]])
    s.wire([(420, 180), (420, f2["clk"][1]), f2["clk"]])
    s.text(262, 196, "clk_b", 11, INK, 600, "end", mono=True)
    s.text(560, 150, "sync1 gets one full clk_b", 11, MUTED, 600); s.text(560, 165, "period to settle", 11, MUTED, 600)
    s.save(P("two-flop-sync.svg"))


def toggle_sync():
    s = SVG(800, 240, "Toggle (pulse) synchronizer")
    s.rect(18, 22, 262, 196, SKYS, SKY, 1, 12, "6 5"); s.text(149, 42, "fast clk_a domain", 12, SKY, 700)
    s.rect(300, 22, 482, 196, SOFT, TEAL, 1, 12, "6 5"); s.text(541, 42, "slow clk_b domain", 12, TEAL, 700)
    x = s.org(90, 84, 36, xor=True)
    t = s.flop(170, 76, "toggle", fill="#fff", stroke=SKY)
    s.wire([(40, x["a"][1]), x["a"]]); s.text(40, x["a"][1] - 8, "pulse", 11, INK, 600, "start", mono=True)
    s.wire([x["y"], t["d"]])
    s.wire([t["q"], (250, t["q"][1]), (250, 170), (66, 170), (66, x["b"][1]), (x["b"][0] - 8, x["b"][1])], dots=[(250, t["q"][1])])
    f1 = s.flop(330, 76, "s1", fill="#fff"); f2 = s.flop(430, 76, "s2", fill="#fff"); f3 = s.flop(530, 76, "s3", fill="#fff")
    s.wire([t["q"], f1["d"]], arrow=True); s.wire([f1["q"], f2["d"]], arrow=True); s.wire([f2["q"], f3["d"]], arrow=True)
    g = s.org(660, 80, 36, xor=True)
    s.wire([f2["q"], (510, f2["q"][1]), (510, 64), (640, 64), (640, g["a"][1]), (g["a"][0] - 8, g["a"][1])], dots=[(510, f2["q"][1])])
    s.wire([f3["q"], (630, f3["q"][1]), (630, g["b"][1]), (g["b"][0] - 8, g["b"][1])])
    s.wire([g["y"], (770, g["y"][1])], arrow=True); s.text(766, g["y"][1] + 24, "pulse_b", 11, TEAL, 700, "end", mono=True)
    s.text(541, 202, "s2 XOR s3 gives one clk_b pulse for every toggle", 11.5, MUTED, 600)
    s.text(149, 202, "each input pulse flips a level", 11.5, MUTED, 600)
    s.save(P("toggle-sync.svg"))


def async_fifo():
    s = SVG(780, 330, "Asynchronous FIFO with Gray-code pointers")
    s.rect(18, 20, 230, 290, SKYS, SKY, 1, 12, "6 5"); s.text(133, 40, "write clock domain", 12, SKY, 700)
    s.rect(532, 20, 230, 290, SOFT, TEAL, 1, 12, "6 5"); s.text(647, 40, "read clock domain", 12, TEAL, 700)
    s.rect(300, 90, 180, 130, INDS, IND, 1.8, 10); s.text(390, 148, "dual-port RAM", 13, INK, 700); s.text(390, 166, "2^N entries", 11, MUTED, 600)
    s.rect(40, 70, 180, 64, "#fff", SKY, 1.6, 8); s.text(130, 96, "wptr (bin + Gray)", 12, INK, 700); s.text(130, 116, "N+1 bits", 10.5, MUTED, 600)
    s.rect(40, 200, 180, 50, "#fff", ROSE, 1.6, 8); s.text(130, 230, "full logic", 12, ROSE, 700)
    s.rect(560, 70, 180, 64, "#fff", TEAL, 1.6, 8); s.text(650, 96, "rptr (bin + Gray)", 12, INK, 700); s.text(650, 116, "N+1 bits", 10.5, MUTED, 600)
    s.rect(560, 200, 180, 50, "#fff", ROSE, 1.6, 8); s.text(650, 230, "empty logic", 12, ROSE, 700)
    s.line(220, 110, 300, 110, INK, 1.6, arrow=True); s.text(260, 102, "waddr", 10.5, MUTED, 600)
    s.line(560, 110, 480, 110, INK, 1.6, arrow=True); s.text(520, 102, "raddr", 10.5, MUTED, 600)
    s.line(60, 60, 300, 190, LINE, 0)
    s.text(300, 60, "wdata →", 11, INK, 600, "end"); s.text(480, 60, "→ rdata", 11, INK, 600, "start")
    # Gray crossings
    s.rect(330, 240, 120, 26, "#fff", AMB, 1.4, 6); s.text(390, 258, "2-FF sync", 11, AMB, 700)
    s.rect(330, 278, 120, 26, "#fff", AMB, 1.4, 6); s.text(390, 296, "2-FF sync", 11, AMB, 700)
    s.wire([(200, 134), (200, 160), (290, 160), (290, 253), (330, 253)]); s.wire([(450, 253), (610, 253), (610, 250)], arrow=True)
    s.text(530, 268, "wptr_gray", 10, MUTED, 700, mono=True)
    s.wire([(700, 134), (700, 170), (500, 170), (500, 291), (450, 291)]); s.wire([(330, 291), (160, 291), (160, 250)], arrow=True)
    s.text(250, 306, "rptr_gray", 10, MUTED, 700, mono=True)
    s.save(P("async-fifo.svg"))


def reset_sync():
    s = SVG(640, 220, "Reset synchronizer: asynchronous assert, synchronous de-assert")
    f1 = s.flop(200, 50, "rs1", fill="#fff", rst="CLR")
    f2 = s.flop(330, 50, "rs2", fill="#fff", rst="CLR")
    s.wire([(150, f1["d"][1]), f1["d"]]); s.text(144, f1["d"][1] + 4, "1'b1", 12, INK, 700, "end", mono=True)
    s.wire([f1["q"], f2["d"]], arrow=True)
    s.wire([f2["q"], (500, f2["q"][1])], arrow=True); s.text(508, f2["q"][1] + 4, "rst_n_sync", 12, TEAL, 700, "start", mono=True)
    s.wire([(110, 170), (358, 170)], dots=[(228, 170)]); s.text(104, 174, "arst_n", 12, ROSE, 700, "end", mono=True)
    s.wire([(228, 170), (228, f1["bot"][1])]); s.wire([(358, 170), (358, f2["bot"][1])])
    s.wire([(110, 196), (310, 196)], dots=[(180, 196)]); s.text(104, 200, "clk", 12, INK, 700, "end", mono=True)
    s.wire([(180, 196), (180, f1["clk"][1]), f1["clk"]]); s.wire([(310, 196), (310, f2["clk"][1]), f2["clk"]])
    s.text(440, 150, "assert: both flops clear at once", 11, ROSE, 700, "start")
    s.text(440, 168, "release: '1' walks through", 11, TEAL, 700, "start")
    s.text(440, 184, "two clock edges", 11, TEAL, 700, "start")
    s.save(P("reset-sync.svg"))


def icg():
    s = SVG(760, 260, "Latch-based integrated clock gating cell")
    l = s.latch(110, 40, "latch (transparent when clk low)", en="EN")
    g = s.andg(260, 46, 44)
    s.wire([(60, l["d"][1]), l["d"]]); s.text(54, l["d"][1] + 4, "en", 12, INK, 700, "end", mono=True)
    s.wire([l["q"], (230, l["q"][1]), (230, g["a"][1]), g["a"]])
    s.notg(66, l["en"][1] - 13, 26)
    s.wire([(40, 140), (40, l["en"][1]), (66, l["en"][1])])
    s.wire([(100, l["en"][1]), l["en"]])
    s.wire([(20, 140), (240, 140), (240, g["b"][1]), g["b"]], dots=[(40, 140)]); s.text(20, 156, "clk", 12, INK, 700, "start", mono=True)
    s.wire([g["y"], (360, g["y"][1])], arrow=True); s.text(366, g["y"][1] + 4, "gclk", 12, TEAL, 700, "start", mono=True)
    st = 44
    rows = [("clk", "c" * 7, INK), ("en", "00111000000000", AMB), ("gclk", "c" * 0, TEAL)]
    x0 = 420
    s.waves(x0 - 70, 36, st / 2, [("clk", "c" * 7, INK)], 74)
    def lw(y, name, bits, col):
        s.text(x0 - 6, y + 13, name, 12, INK, 600, "end", mono=True)
        pts = []
        for i, b in enumerate(bits):
            lv = y if b == "1" else y + 18
            x = x0 + 4 + i * st / 4
            if pts and pts[-1][1] != lv:
                pts.append((x, pts[-1][1]))
            pts.append((x, lv)); pts.append((x + st / 4, lv))
        s.poly(pts, col, 2.2)
    # clk is 'c' per step of st/2: high quarter... we draw en and gclk on quarter steps (st/4 = half clk period)
    en = "00111111100000"
    q, cur = "", "0"
    for i, b in enumerate(en):
        if i % 2 == 1:
            cur = b
        q += cur
    gk = "".join("1" if (i % 2 == 0 and q[i] == "1") else "0" for i in range(len(en)))
    lw(86, "en", en, AMB)
    lw(130, "latch q", q, PUR)
    lw(174, "gclk", gk, TEAL)
    s.text(560, 236, "en changes while clk is high, but the latch holds it until clk goes low,", 10.5, MUTED, 600)
    s.text(560, 250, "so gclk only gets full pulses: no glitch.", 10.5, MUTED, 600)
    s.save(P("icg.svg"))


if __name__ == "__main__":
    for f in (mux_gates, mux10, cmos_nand, seq10110, div3, setup_hold, timing_path, two_flop, toggle_sync, async_fifo, reset_sync, icg):
        f()
    print("ok", len(os.listdir(OUT)))
