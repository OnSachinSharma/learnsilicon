"""Diagrams for the DFT question bank.
Run: python3 _tools/question-banks/diagrams_dft.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from svglib import *

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "assets", "questions", "img", "dft")
os.makedirs(OUT, exist_ok=True)
P = lambda n: os.path.join(OUT, n)


def box(s, x, y, w, h, title, fill, stroke, size=12, sub=None):
    s.rect(x, y, w, h, fill, stroke, 1.6, 8)
    s.text(x + w / 2, y + (h / 2 + 4 if not sub else h / 2 - 3), title, size, INK, 700)
    if sub:
        s.text(x + w / 2, y + h / 2 + 12, sub, 9.5, MUTED, 600)


def scan_chain():
    s = SVG(760, 250, "Mux-D scan flops stitched into a chain")
    xs = [110, 330, 550]
    prev_q = None
    for i, x in enumerate(xs):
        m = s.mux(x, 40, 2, 80, labels=["D", "SI"], sel_label="")
        f = s.flop(x + 70, 46, f"scan flop {i + 1}", w=56, h=66)
        s.wire([m["y"], f["d"]])
        s.wire([(x - 40, m["in"][0][1]), m["in"][0]]); s.text(x - 44, m["in"][0][1] + 4, "func", 10, MUTED, 600, "end")
        if prev_q is None:
            s.wire([(30, m["in"][1][1]), m["in"][1]]); s.text(30, m["in"][1][1] - 8, "scan_in", 11, TEAL, 700, "start", mono=True)
        else:
            s.wire([prev_q, (prev_q[0] + 20, prev_q[1]), (prev_q[0] + 20, 150), (x - 20, 150), (x - 20, m["in"][1][1]), m["in"][1]], TEAL)
        sx, sy = m["s"]
        s.wire([(sx, sy), (sx, 184)], IND)
        s.wire([(f["clk"][0] - 10, f["clk"][1]), f["clk"]]); s.wire([(f["clk"][0] - 10, f["clk"][1]), (f["clk"][0] - 10, 200)])
        prev_q = f["q"]
    s.wire([(90, 184), (590, 184)], IND); s.text(86, 188, "SE", 11, IND, 700, "end", mono=True)
    s.wire([(150, 200), (710, 200)]); s.text(146, 204, "clk", 11, INK, 700, "end", mono=True)
    s.wire([prev_q, (740, prev_q[1])], TEAL, arrow=True); s.text(736, prev_q[1] - 10, "scan_out", 11, TEAL, 700, "end", mono=True)
    s.text(380, 236, "SE = 1: shift (each flop takes the previous flop's Q).  SE = 0: capture (functional D).", 11, MUTED, 600)
    s.save(P("scan-chain.svg"))


def los_loc():
    s = SVG(760, 270, "Launch-on-shift vs launch-on-capture")
    def clkrow(y, name, pulses, col):
        s.text(110, y + 13, name, 12, INK, 600, "end", mono=True)
        pts = [(120, y + 18)]
        for (a, b) in pulses:
            pts += [(a, y + 18), (a, y), (b, y), (b, y + 18)]
        pts.append((740, y + 18))
        s.poly(pts, col, 2)
    def serow(y, name, fall, col):
        s.text(110, y + 13, name, 12, INK, 600, "end", mono=True)
        s.poly([(120, y), (fall, y), (fall + 8, y + 18), (740, y + 18)], col, 2)
    s.text(20, 30, "Launch-on-shift (LOS)", 13, TEAL, 800, "start")
    clkrow(44, "clk", [(150, 175), (230, 255), (500, 520), (560, 580)], INK)
    serow(78, "SE", 530, IND)
    s.text(510, 40, "launch", 10.5, TEAL, 700); s.text(570, 40, "capture", 10.5, ROSE, 700)
    s.text(620, 92, "SE must fall at speed", 10.5, IND, 700, "start")
    s.text(20, 150, "Launch-on-capture (LOC, broadside)", 13, TEAL, 800, "start")
    clkrow(164, "clk", [(150, 175), (230, 255), (500, 520), (560, 580)], INK)
    serow(198, "SE", 330, IND)
    s.text(510, 160, "launch", 10.5, TEAL, 700); s.text(570, 160, "capture", 10.5, ROSE, 700)
    s.text(330, 236, "SE drops early, at slow speed", 10.5, IND, 700)
    s.text(380, 262, "shift pulses are slow; the launch-capture pair is at functional speed", 10.5, MUTED, 600)
    s.save(P("los-loc.svg"))


def lockup():
    s = SVG(760, 220, "Lock-up latch between clock domains in a scan chain")
    a = s.flop(80, 50, "domain A flop", w=60, h=70)
    l = s.latch(300, 50, "lock-up latch", w=60, h=70, en="EN")
    b = s.flop(520, 50, "domain B flop", w=60, h=70)
    s.wire([a["q"], l["d"]], TEAL, arrow=True); s.wire([l["q"], b["d"]], TEAL, arrow=True)
    s.wire([(40, a["clk"][1]), a["clk"]]); s.text(36, a["clk"][1] + 4, "clkA", 11, INK, 700, "end", mono=True)
    s.notg(240, l["en"][1] - 13, 26); s.wire([(210, l["en"][1]), (240, l["en"][1])]); s.wire([(274, l["en"][1]), l["en"]])
    s.wire([(60, a["clk"][1]), (60, 160), (210, 160), (210, l["en"][1])], dots=[(60, a["clk"][1])])
    s.wire([(480, b["clk"][1]), b["clk"]]); s.text(476, b["clk"][1] + 4, "clkB (later)", 11, INK, 700, "end", mono=True)
    s.text(380, 190, "The latch, transparent while clkA is low, holds A's data for an extra half cycle,", 11, MUTED, 600)
    s.text(380, 206, "so B can capture the old value even if clkB arrives late. This fixes shift hold.", 11, MUTED, 600)
    s.save(P("lockup-latch.svg"))


def tap():
    s = SVG(760, 420, "JTAG TAP controller state machine")
    def st(x, y, name, col=TEAL, fill=SOFT, w=128):
        s.rect(x - w / 2, y - 15, w, 30, fill, col, 1.6, 15); s.text(x, y + 4, name, 10.5, INK, 700)
    L, M, R = 110, 330, 560
    st(L, 34, "Test-Logic-Reset", ROSE, ROSES, 140); st(L, 94, "Run-Test/Idle")
    ys = [94, 144, 194, 244, 294, 344, 394]
    names = ["Select-DR", "Capture-DR", "Shift-DR", "Exit1-DR", "Pause-DR", "Exit2-DR", "Update-DR"]
    for y, n in zip(ys, names):
        st(M, y, n, IND, INDS)
    for y, n in zip(ys, [x.replace("DR", "IR") for x in names]):
        st(R, y, n, AMB, AMBS)
    def arr(x1, y1, x2, y2, lab=None, lx=None, ly=None):
        s.line(x1, y1, x2, y2, INK, 1.3, arrow=True)
        if lab is not None:
            s.text(lx if lx else (x1 + x2) / 2 + 6, ly if ly else (y1 + y2) / 2 + 4, lab, 10, MUTED, 700, "start")
    arr(L, 49, L, 79, "0"); arr(L + 64, 94, M - 66, 94, "1", None, 88)
    arr(M + 66, 94, R - 66, 94, "1", None, 88)
    for col_x in (M, R):
        arr(col_x, 109, col_x, 129, "0"); arr(col_x, 159, col_x, 179, "0"); arr(col_x, 209, col_x, 229, "1")
        arr(col_x, 259, col_x, 279, "0"); arr(col_x, 309, col_x, 329, "1"); arr(col_x, 359, col_x, 379, "1")
    s.text(560 + 70, 30, "Select-IR with 1 goes back", 10, MUTED, 600, "start"); s.text(560 + 70, 44, "to Test-Logic-Reset", 10, MUTED, 600, "start")
    s.path(f"M{R + 64} 88 C 720 70 700 34 {L + 74} 34", ROSE, 1.3, dash="4 3", arrow=True)
    s.path(f"M{M - 64} 394 L 30 394 L 30 94 L {L - 66} 94", INK, 1.2, dash="4 3", arrow=True)
    s.text(44, 372, "Update → Run-Test/Idle (0)", 10, MUTED, 600, "start")
    s.text(44, 386, "or → Select-DR (1)", 10, MUTED, 600, "start")
    s.text(L, 270, "Not drawn: Shift and Pause", 10, MUTED, 600); s.text(L, 284, "loop on 0, Exit1 → Update on 1,", 10, MUTED, 600); s.text(L, 298, "Exit2 → Shift on 0", 10, MUTED, 600)
    s.text(L, 140, "Shift: data moves", 10.5, TEAL, 700); s.text(L, 156, "TDI → register → TDO", 10.5, TEAL, 700)
    s.text(L, 200, "TMS = 1 for five TCK", 10.5, ROSE, 700); s.text(L, 216, "cycles reaches reset", 10.5, ROSE, 700); s.text(L, 232, "from any state", 10.5, ROSE, 700)
    s.save(P("jtag-tap.svg"))


def mbist():
    s = SVG(760, 240, "Memory BIST architecture")
    box(s, 30, 70, 150, 90, "MBIST controller", INDS, IND, 12.5, "March algorithm FSM")
    box(s, 250, 50, 150, 50, "address + data", SOFT, TEAL, 11.5, "generator")
    box(s, 250, 130, 150, 50, "comparator", ROSES, ROSE, 11.5, "pass/fail, fail log")
    box(s, 480, 70, 120, 90, "SRAM", AMBS, AMB, 14)
    s.rect(440, 70, 30, 90, "#fff", INK, 1.4, 4); s.text(455, 120, "mux", 9.5, MUTED, 700)
    s.line(180, 100, 250, 75, INK, 1.4, arrow=True); s.line(400, 75, 440, 90, INK, 1.4, arrow=True)
    s.line(470, 115, 480, 115, INK, 1.4, arrow=True)
    s.wire([(600, 115), (640, 115), (640, 200), (325, 200), (325, 180)], arrow=True)
    s.text(500, 214, "read data", 10.5, MUTED, 600)
    s.line(250, 155, 180, 140, INK, 1.4, arrow=True)
    s.text(455, 60, "functional / test", 10, MUTED, 600)
    box(s, 650, 70, 96, 90, "repair", PURS, PUR, 12, "BIRA + fuses")
    s.path("M400 172 L698 172 L698 162", PUR, 1.2, dash="4 3", arrow=True)
    s.text(380, 30, "March C−: ⇕(w0) ⇑(r0,w1) ⇑(r1,w0) ⇓(r0,w1) ⇓(r1,w0) ⇕(r0)  =  10N operations", 11.5, IND, 700, mono=True)
    s.save(P("mbist.svg"))


def compression():
    s = SVG(760, 250, "Scan compression")
    s.text(40, 30, "few tester channels", 11, MUTED, 700, "start")
    for i in range(3):
        s.line(30, 70 + i * 50, 120, 70 + i * 50, TEAL, 2, arrow=True)
    box(s, 120, 50, 110, 140, "decompressor", SOFT, TEAL, 11.5, "LFSR + phase shifter")
    for i in range(10):
        y = 46 + i * 15
        s.line(230, y + 4, 270, y + 4, INK, 1.2)
        s.rect(270, y, 260, 8, INDS, IND, 0.8, 3)
        s.line(530, y + 4, 570, y + 4, INK, 1.2)
    s.text(400, 210, "many short internal chains", 11, IND, 700)
    box(s, 570, 50, 100, 140, "compactor", AMBS, AMB, 11.5, "XOR tree + X-mask")
    for i in range(3):
        s.line(670, 70 + i * 50, 740, 70 + i * 50, TEAL, 2, arrow=True)
    s.text(380, 240, "Shift time falls with chain length; compression ratio ≈ internal chains ÷ scan channels", 11, MUTED, 600)
    s.save(P("compression.svg"))


if __name__ == "__main__":
    for f in (scan_chain, los_loc, lockup, tap, mbist, compression):
        f()
    print("ok", len(os.listdir(OUT)))
