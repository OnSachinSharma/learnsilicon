"""Diagrams for the Physical Design and STA question bank.
Run: python3 _tools/question-banks/diagrams_pd.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from svglib import *

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "assets", "questions", "img", "physical-design")
os.makedirs(OUT, exist_ok=True)
P = lambda n: os.path.join(OUT, n)


def box(s, x, y, w, h, title, fill, stroke, size=12, sub=None):
    s.rect(x, y, w, h, fill, stroke, 1.6, 8)
    s.text(x + w / 2, y + (h / 2 + 4 if not sub else h / 2 - 3), title, size, INK, 700)
    if sub:
        s.text(x + w / 2, y + h / 2 + 12, sub, 9.5, MUTED, 600)


def flow():
    s = SVG(760, 250, "Physical design flow")
    steps = [("Netlist + SDC", "+ LEF, LIB, UPF", SKYS, SKY), ("Floorplan", "die, macros, pins", SOFT, TEAL),
             ("Power plan", "rings, straps, rails", SOFT, TEAL), ("Placement", "+ optimisation", SOFT, TEAL),
             ("CTS", "+ hold fixing", INDS, IND), ("Routing", "global, detail, SI", INDS, IND)]
    x = 14
    for i, (t, sub, f, c) in enumerate(steps):
        box(s, x, 40, 112, 58, t, f, c, 12, sub)
        if i < len(steps) - 1:
            s.line(x + 112, 69, x + 124, 69, INK, 1.6, arrow=True)
        x += 124
    s.line(690, 98, 690, 140, INK, 1.6, arrow=True)
    sign = [("STA", "all modes, corners"), ("DRC / LVS", "physical verification"), ("IR / EM", "power integrity"), ("LEC", "netlist vs netlist")]
    x = 690 - 4 * 150 + 14
    for t, sub in sign:
        box(s, x, 142, 136, 52, t, AMBS, AMB, 12, sub)
        x += 150
    s.text(380, 222, "Sign-off: every check must be clean before GDSII goes to the foundry (tape-out).", 11.5, MUTED, 600)
    s.text(70, 128, "ECO loop back if sign-off fails", 10.5, ROSE, 700, "start")
    s.path("M80 168 C 40 168 40 110 70 100", ROSE, 1.4, dash="4 3", arrow=True)
    s.save(P("pd-flow.svg"))


def power_grid():
    s = SVG(760, 330, "Power grid: rings, straps and rails")
    s.rect(40, 24, 420, 290, "#fff", INK, 1.4, 4)
    s.text(250, 18, "core", 11, MUTED, 700)
    # rings
    s.rect(52, 36, 396, 266, "none", ROSE, 6, 2); s.rect(66, 50, 368, 238, "none", SKY, 6, 2)
    # vertical straps
    for x in (140, 230, 320, 410):
        s.line(x, 36, x, 302, ROSE, 4); s.line(x + 10, 50, x + 10, 288, SKY, 4)
    # rails
    for k, y in enumerate(range(72, 290, 18)):
        s.line(70, y, 430, y, ROSE if k % 2 == 0 else SKY, 1.6)
    s.rect(160, 110, 50, 30, "#fef3c7", AMB, 1, 3); s.text(185, 129, "cells", 9.5, AMB, 700)
    s.text(500, 60, "Rings", 13, INK, 800, "start"); s.text(500, 78, "wide metal around the core, fed by", 11, MUTED, 600, "start"); s.text(500, 93, "the power pads", 11, MUTED, 600, "start")
    s.text(500, 130, "Straps (stripes)", 13, INK, 800, "start"); s.text(500, 148, "upper metal layers across the core,", 11, MUTED, 600, "start"); s.text(500, 163, "spaced to meet the IR-drop target", 11, MUTED, 600, "start")
    s.text(500, 200, "Rails (follow-pins)", 13, INK, 800, "start"); s.text(500, 218, "M1 lines along each standard-cell row;", 11, MUTED, 600, "start"); s.text(500, 233, "VDD and VSS alternate, rows flip", 11, MUTED, 600, "start")
    s.line(500, 270, 530, 270, ROSE, 4); s.text(538, 274, "VDD", 11, ROSE, 700, "start")
    s.line(590, 270, 620, 270, SKY, 4); s.text(628, 274, "VSS", 11, SKY, 700, "start")
    s.text(500, 300, "Vias stack down from straps to rails", 11, MUTED, 600, "start")
    s.save(P("power-grid.svg"))


def crpr():
    s = SVG(760, 260, "Clock reconvergence pessimism removal")
    s.text(30, 136, "clk", 12, INK, 700, "start", mono=True)
    s.line(60, 132, 110, 132)
    s.notg(110, 119, 26); s.notg(160, 119, 26)
    s.wire([(194, 132), (230, 132)]); s.dot(230, 132, 4, ROSE)
    s.text(238, 152, "common point", 10.5, ROSE, 700, "start")
    s.wire([(230, 132), (230, 70), (270, 70)]); s.notg(270, 57, 26); s.wire([(304, 70), (360, 70)])
    s.wire([(230, 132), (230, 200), (270, 200)]); s.notg(270, 187, 26); s.notg(320, 187, 26); s.wire([(354, 200), (420, 200)])
    l = s.flop(360, 40, "launch", w=50, h=60); c = s.flop(420, 170, "capture", w=50, h=60)
    s.rect(100, 100, 106, 64, "none", ROSE, 1.4, 8, "4 3")
    s.text(152, 96, "1.00 late / 0.90 early", 10.5, ROSE, 700)
    s.text(520, 60, "Launch clock uses LATE delay on the", 11, INK, 600, "start")
    s.text(520, 76, "common part: 1.00 ns", 11, INK, 600, "start")
    s.text(520, 104, "Capture clock uses EARLY delay on the", 11, INK, 600, "start")
    s.text(520, 120, "same wires: 0.90 ns", 11, INK, 600, "start")
    s.text(520, 156, "One physical path cannot be both slow", 11, TEAL, 700, "start")
    s.text(520, 172, "and fast at the same edge, so STA adds", 11, TEAL, 700, "start")
    s.text(520, 188, "back 1.00 − 0.90 = 0.10 ns (CRPR).", 11, TEAL, 700, "start")
    s.save(P("crpr.svg"))


def antenna():
    s = SVG(760, 250, "Antenna effect and fixes")
    def gate(x, y):
        s.rect(x, y, 40, 10, "#e5e7eb", INK, 1.2, 2); s.text(x + 20, y + 26, "gate", 9.5, MUTED, 600)
    # problem
    s.text(130, 26, "Problem", 13, ROSE, 800)
    gate(30, 180); s.line(50, 180, 50, 150, INK, 2); s.line(50, 150, 220, 150, AMB, 6)
    s.text(140, 140, "long M1 wire collects charge", 10.5, AMB, 700)
    s.line(220, 150, 220, 180, INK, 2); s.rect(210, 180, 20, 12, "#d1fae5", TEAL, 1, 2); s.text(220, 208, "driver", 9.5, MUTED, 600)
    s.text(130, 236, "plasma charge has no path to discharge", 10.5, MUTED, 600)
    # jumper
    s.text(380, 26, "Fix 1: jumper to a higher layer", 13, TEAL, 800)
    gate(300, 180); s.line(320, 180, 320, 150, INK, 2); s.line(320, 150, 370, 150, AMB, 6)
    s.line(370, 150, 370, 90, INK, 2); s.line(370, 90, 430, 90, IND, 6); s.line(430, 90, 430, 150, INK, 2)
    s.line(430, 150, 480, 150, AMB, 6); s.line(480, 150, 480, 180, INK, 2); s.rect(470, 180, 20, 12, "#d1fae5", TEAL, 1, 2)
    s.text(400, 80, "M3", 10.5, IND, 700); s.text(390, 236, "gate sees only a short M1 piece", 10.5, MUTED, 600)
    # diode
    s.text(630, 26, "Fix 2: antenna diode", 13, TEAL, 800)
    gate(560, 180); s.line(580, 180, 580, 150, INK, 2); s.line(580, 150, 730, 150, AMB, 6)
    s.line(600, 150, 600, 170, INK, 2); s.poly([(590, 170), (610, 170), (600, 184), (590, 170)], TEAL, 1.6, SOFT); s.line(590, 186, 610, 186, TEAL, 2)
    s.text(640, 182, "diode to substrate", 10.5, TEAL, 700, "start")
    s.text(650, 236, "charge drains safely during etch", 10.5, MUTED, 600)
    s.save(P("antenna.svg"))


def mcp():
    s = SVG(760, 230, "Multicycle path of 2: setup and hold edges")
    st = 100
    s.waves(20, 40, st, [("clk", "cccccc", INK)], 80)
    x0 = 100
    for k in range(6):
        s.text(x0 + k * st, 30, str(k), 10.5, MUTED, 700)
    s.line(x0 + st, 62, x0 + st, 150, IND, 1.6, "4 3"); s.text(x0 + st, 166, "launch", 10.5, IND, 700)
    s.line(x0 + 3 * st, 62, x0 + 3 * st, 150, TEAL, 1.6, "4 3"); s.text(x0 + 3 * st, 166, "setup capture (default 2 = edge 3)", 10.5, TEAL, 700)
    s.path(f"M{x0 + st} 100 C {x0 + 2 * st} 80 {x0 + 2 * st} 80 {x0 + 3 * st - 6} 100", TEAL, 1.6, arrow=True)
    s.path(f"M{x0 + st} 120 C {x0 + 1.6 * st} 136 {x0 + 2 * st} 136 {x0 + 2 * st + 4} 122", ROSE, 1.6, arrow=True)
    s.text(x0 + 3 * st + 12, 126, "default hold check moves to edge 2", 10.5, ROSE, 700, "start")
    s.text(380, 200, "set_multicycle_path 2 -setup -from A -to B", 11.5, TEAL, 700, mono=True)
    s.text(380, 220, "set_multicycle_path 1 -hold  -from A -to B   (brings hold back to edge 1)", 11.5, ROSE, 700, mono=True)
    s.save(P("mcp.svg"))


def crosstalk():
    s = SVG(760, 230, "Crosstalk: delta delay and glitch")
    s.line(40, 50, 330, 50, ROSE, 5); s.text(40, 40, "aggressor", 11, ROSE, 700, "start")
    s.line(40, 80, 330, 80, SKY, 5); s.text(40, 104, "victim", 11, SKY, 700, "start")
    for x in range(70, 320, 40):
        s.line(x, 54, x, 76, MUTED, 1, "2 2")
    s.text(185, 125, "coupling capacitance Cc", 11, MUTED, 700)
    # waveforms
    s.text(400, 30, "Delta delay", 13, INK, 800, "start")
    s.path("M400 110 L470 110 L500 60 L560 60", SKY, 2); s.path("M400 110 L480 110 L520 60 L560 60", ROSE, 2, dash="5 3")
    s.text(400, 130, "victim slows when the aggressor switches", 10.5, MUTED, 600, "start")
    s.text(400, 145, "the opposite way: setup risk", 10.5, MUTED, 600, "start")
    s.text(400, 175, "Glitch", 13, INK, 800, "start")
    s.path("M400 215 L470 215 L485 190 L500 215 L560 215", SKY, 2)
    s.text(570, 205, "a quiet victim gets a bump; if it is", 10.5, MUTED, 600, "start")
    s.text(570, 220, "latched or hits a clock, it is a bug", 10.5, MUTED, 600, "start")
    s.text(40, 170, "Fixes: spacing, shielding with VSS,", 11, TEAL, 700, "start")
    s.text(40, 186, "layer change, upsizing the victim driver,", 11, TEAL, 700, "start")
    s.text(40, 202, "downsizing the aggressor, buffering.", 11, TEAL, 700, "start")
    s.save(P("crosstalk.svg"))


def sta_path():
    s = SVG(760, 260, "STA numerical")
    s.text(24, 172, "clk", 12, INK, 700, "start", mono=True)
    s.wire([(54, 168), (90, 168)]); s.dot(90, 168)
    s.wire([(90, 168), (90, 110), (120, 110)]); s.notg(120, 97, 26); s.text(132, 88, "0.3", 10.5, IND, 700)
    s.wire([(154, 110), (170, 110)]); s.notg(170, 97, 26); s.text(182, 88, "0.2", 10.5, IND, 700)
    s.wire([(204, 110), (230, 110), (230, 74), (250, 74)])
    l = s.flop(250, 40, "FF1", w=52, h=50)
    s.wire([(90, 168), (90, 216), (380, 216)]); s.notg(380, 203, 26); s.text(392, 196, "0.3", 10.5, TEAL, 700)
    s.wire([(414, 216), (430, 216)]); s.notg(430, 203, 26); s.text(442, 196, "0.4", 10.5, TEAL, 700)
    s.wire([(464, 216), (500, 216), (500, 108), (520, 108)])
    c = s.flop(520, 40, "FF2", w=52, h=84)
    cl = s.cloud(330, 40, 150, 40, "logic 0.3 to 1.5")
    s.wire([l["q"], cl["l"]], arrow=True); s.wire([cl["r"], c["d"]], arrow=True)
    s.text(322, 30, "Tcq 0.2", 10.5, MUTED, 700)
    s.text(600, 60, "T = 2.0 ns", 11.5, INK, 700, "start", mono=True)
    s.text(600, 80, "Tsetup = 0.1", 11.5, INK, 700, "start", mono=True)
    s.text(600, 100, "Thold = 0.05", 11.5, INK, 700, "start", mono=True)
    s.text(600, 120, "uncertainty 0.05", 11.5, INK, 700, "start", mono=True)
    s.text(380, 250, "All delays in ns. Launch clock path 0.5, capture clock path 0.7.", 11, MUTED, 600)
    s.save(P("sta-numerical.svg"))


def htree():
    s = SVG(420, 300, "H-tree clock distribution")
    s.rect(30, 20, 360, 260, "#fff", LINE, 1, 6)
    def H(cx, cy, w, h, d, col):
        s.line(cx - w / 2, cy, cx + w / 2, cy, col, max(1.2, 4 - d))
        for x in (cx - w / 2, cx + w / 2):
            s.line(x, cy - h / 2, x, cy + h / 2, col, max(1.2, 4 - d))
            if d < 2:
                for y in (cy - h / 2, cy + h / 2):
                    H(x, y, w / 2, h / 2, d + 1, [IND, TEAL, AMB][d + 1])
            else:
                for y in (cy - h / 2, cy + h / 2):
                    s.dot(x, y, 3, ROSE)
    H(210, 150, 180, 130, 0, IND)
    s.dot(210, 150, 5, INK); s.text(210, 296, "Every sink is the same wire distance from the root", 10.5, MUTED, 600)
    s.save(P("h-tree.svg"))


if __name__ == "__main__":
    for f in (flow, power_grid, crpr, antenna, mcp, crosstalk, sta_path, htree):
        f()
    print("ok", len(os.listdir(OUT)))
