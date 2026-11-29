"""Diagrams for the Analog Layout question bank.
Run: python3 _tools/question-banks/diagrams_layout.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from svglib import *

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "assets", "questions", "img", "analog-layout")
os.makedirs(OUT, exist_ok=True)
P = lambda n: os.path.join(OUT, n)

NW = "#fff4d6"; NWS = "#d9a400"
ACT = "#c9ecd5"; ACTS = "#2f9e5b"
POLY = "#f6b3c0"; POLYS = "#d1335b"
M1 = "#bcd7f5"; M1S = "#2b6cb0"
M2 = "#e2d4fb"; M2S = "#7c3aed"


def box(s, x, y, w, h, fill, stroke, op=1.0, sw=1.4, dash=None, rx=2):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{sw}"{d}/>')


def ct(s, x, y, n=1, step=14):
    for i in range(n):
        s.add(f'<rect x="{x - 4}" y="{y - 4 + i * step}" width="8" height="8" fill="{INK}"/>')


def legend(s, x, y, items):
    for i, (name, f, st) in enumerate(items):
        box(s, x + i * 110, y, 18, 12, f, st)
        s.text(x + i * 110 + 24, y + 10, name, 10.5, MUTED, 700, "start")


def cross_section():
    s = SVG(720, 360, "CMOS inverter cross-section and the parasitic thyristor")
    box(s, 30, 120, 660, 190, "#f3f4f6", "#9aa1a9", 1, 1.2, rx=4)
    s.text(60, 300, "p-substrate", 11.5, MUTED, 700, "start")
    box(s, 380, 120, 280, 130, NW, NWS, 1, 1.4, rx=8)
    s.text(640, 240, "n-well", 11.5, "#8a6a00", 800, "end")
    # NMOS: p+ tap, n+ S, gate, n+ D
    for x, lab, f in [(60, "p+", ACT), (130, "n+", "#cfe3ff"), (250, "n+", "#cfe3ff")]:
        box(s, x, 120, 70, 22, f, INK, 1, 1.2, rx=2); s.text(x + 35, 136, lab, 11, INK, 800)
    box(s, 205, 104, 40, 14, POLY, POLYS); s.text(225, 96, "gate", 10, POLYS, 700)
    for x, lab, f in [(410, "p+", ACT), (530, "p+", ACT), (600, "n+", "#cfe3ff")]:
        box(s, x, 120, 55 if x == 600 else 70, 22, f, INK, 1, 1.2, rx=2); s.text(x + (27 if x == 600 else 35), 136, lab, 11, INK, 800)
    box(s, 485, 104, 40, 14, POLY, POLYS)
    s.text(95, 70, "GND", 11, INK, 800, mono=True); s.line(95, 76, 95, 120); s.line(165, 76, 165, 120); s.line(95, 76, 165, 76)
    s.text(285, 70, "OUT", 11, INK, 800, mono=True); s.line(285, 76, 285, 120); s.line(445, 76, 445, 120); s.line(285, 76, 445, 76)
    s.text(600, 70, "VDD", 11, INK, 800, mono=True); s.line(565, 76, 565, 120); s.line(627, 76, 627, 120); s.line(565, 76, 627, 76)
    # parasitic transistors
    s.circle(470, 200, 20, "#fff", ROSE, 2); s.text(470, 205, "PNP", 10, ROSE, 800)
    s.circle(300, 230, 20, "#fff", ROSE, 2); s.text(300, 235, "NPN", 10, ROSE, 800)
    s.line(450, 205, 320, 228, ROSE, 1.8, "5 3")
    s.text(385, 260, "Rwell", 11, ROSE, 700); s.text(200, 280, "Rsub", 11, ROSE, 700)
    s.line(490, 200, 600, 150, ROSE, 1.4, "3 3"); s.line(280, 238, 100, 150, ROSE, 1.4, "3 3")
    s.text(360, 336, "PNP (p+ / n-well / p-sub) and NPN (n+ / p-sub / n-well) form a PNPN path from VDD to GND.", 11, MUTED, 600)
    s.text(360, 352, "Taps close to the devices keep Rwell and Rsub small, so neither transistor can turn on.", 11, MUTED, 600)
    s.save(P("cmos-cross-section.svg"))


def inverter_layout():
    s = SVG(640, 400, "CMOS inverter layout, top view")
    box(s, 160, 40, 320, 140, NW, NWS, 1, 1.4, dash="6 4", rx=6); s.text(170, 172, "n-well", 10.5, "#8a6a00", 800, "start")
    box(s, 0 + 140, 20, 360, 22, M1, M1S, 0.85); s.text(320, 36, "VDD (metal 1)", 11, M1S, 800)
    box(s, 140, 352, 360, 22, M1, M1S, 0.85); s.text(320, 368, "GND (metal 1)", 11, M1S, 800)
    box(s, 230, 80, 180, 70, ACT, ACTS); s.text(400, 162, "p+ active", 10, ACTS, 700, "start")
    box(s, 230, 240, 180, 60, ACT, ACTS); s.text(400, 316, "n+ active", 10, ACTS, 700, "start")
    box(s, 310, 64, 22, 252, POLY, POLYS, 0.95); s.text(320, 205, "", 10)
    box(s, 260, 196, 72, 20, POLY, POLYS, 0.95)
    s.text(250, 210, "IN", 11, POLYS, 800, "end", mono=True)
    box(s, 250, 30, 30, 120, M1, M1S, 0.85); ct(s, 265, 95, 3)
    box(s, 250, 240, 30, 124, M1, M1S, 0.85); ct(s, 265, 255, 3)
    box(s, 362, 90, 30, 200, M1, M1S, 0.85); ct(s, 377, 95, 3); ct(s, 377, 255, 3)
    box(s, 392, 180, 80, 22, M1, M1S, 0.85); s.text(478, 196, "OUT", 11, M1S, 800, "start", mono=True)
    # taps
    box(s, 430, 50, 30, 22, "#cfe3ff", INK); ct(s, 445, 61); s.text(490, 66, "n+ well tap", 10, MUTED, 700, "start")
    box(s, 190, 322, 30, 22, ACT, INK); ct(s, 205, 333); s.text(184, 336, "p+ sub tap", 10, MUTED, 700, "end")
    s.text(560, 120, "PMOS", 12, INK, 800); s.text(560, 274, "NMOS", 12, INK, 800)
    legend(s, 60, 384, [("active", ACT, ACTS), ("poly", POLY, POLYS), ("metal 1", M1, M1S), ("n-well", NW, NWS)])
    s.save(P("inverter-layout.svg"))


def fingers():
    s = SVG(720, 300, "One wide transistor versus four fingers")
    s.text(160, 30, "1 finger, W = 40 µm", 12.5, INK, 800)
    box(s, 60, 60, 200, 60, ACT, ACTS); box(s, 150, 44, 20, 92, POLY, POLYS)
    s.text(105, 94, "S", 12, INK, 800); s.text(215, 94, "D", 12, INK, 800)
    s.text(160, 160, "long, thin device; full drain area;", 10.5, MUTED, 600); s.text(160, 176, "gate resistance from one long poly", 10.5, MUTED, 600)
    s.text(500, 30, "4 fingers, W = 4 × 10 µm, shared diffusions", 12.5, INK, 800)
    x0 = 340
    box(s, x0, 60, 320, 60, ACT, ACTS)
    labs = ["S", "D", "S", "D", "S"]
    for i in range(4):
        box(s, x0 + 50 + i * 64, 44, 18, 92, POLY, POLYS)
    for i, l in enumerate(labs):
        s.text(x0 + 25 + i * 64, 94, l, 12, ROSE if l == "D" else INK, 800)
    box(s, x0 + 50, 136, 18 + 3 * 64, 10, POLY, POLYS)
    s.text(500, 168, "drains shared between fingers: Cdb about halved;", 10.5, MUTED, 600)
    s.text(500, 184, "gate resistance about 16× lower", 10.5, MUTED, 600)
    s.text(360, 236, "Even finger count puts sources on both outer edges, so outer diffusions see the same surroundings.", 11, TEAL, 700)
    s.text(360, 256, "Matched pairs: use the same finger width, count and orientation for both devices.", 11, MUTED, 600)
    s.save(P("fingers.svg"))


def centroid():
    s = SVG(720, 330, "Interdigitated and common-centroid placement")
    s.text(180, 30, "1-D interdigitated: A B B A", 12.5, INK, 800)
    seq = ["d", "A", "B", "B", "A", "d"]
    for i, c in enumerate(seq):
        col = (SKYS, SKY) if c == "A" else (AMBS, AMB) if c == "B" else ("#eef0f2", "#9aa1a9")
        box(s, 40 + i * 48, 50, 40, 70, col[0], col[1], 1, 1.6, rx=4)
        s.text(60 + i * 48, 90, c, 14 if c != "d" else 11, col[1], 800)
    s.line(40, 140, 320, 140, ROSE, 1.8, arrow=True); s.text(180, 158, "linear gradient across the row", 10.5, ROSE, 700)
    s.text(180, 180, "Centroid of A = centroid of B, so a linear", 10.5, MUTED, 600)
    s.text(180, 196, "gradient shifts both equally. d = dummy.", 10.5, MUTED, 600)
    s.text(530, 30, "2-D common centroid (cross-coupled)", 12.5, INK, 800)
    grid = [["d", "d", "d", "d", "d", "d"], ["d", "A", "B", "A", "B", "d"], ["d", "B", "A", "B", "A", "d"], ["d", "d", "d", "d", "d", "d"]]
    for r, row in enumerate(grid):
        for c, v in enumerate(row):
            col = (SKYS, SKY) if v == "A" else (AMBS, AMB) if v == "B" else ("#eef0f2", "#9aa1a9")
            box(s, 400 + c * 44, 48 + r * 44, 38, 38, col[0], col[1], 1, 1.4, rx=4)
            s.text(419 + c * 44, 72 + r * 44, v, 13 if v != "d" else 10, col[1], 800)
    s.dot(532, 136, 5, ROSE); s.text(540, 238, "both centroids at the array centre (red dot)", 10.5, ROSE, 700)
    s.text(530, 256, "cancels gradients in x and y", 10.5, MUTED, 600)
    s.text(360, 300, "Rules: same orientation and current direction, dummies at the ends, identical routing and surroundings for A and B.", 11, TEAL, 700)
    s.save(P("common-centroid.svg"))


def guard_rings():
    s = SVG(720, 320, "Guard rings around NMOS and PMOS regions")
    # NMOS with p+ ring
    box(s, 50, 50, 260, 200, ACT, ACTS, 0.5, 1.4, rx=6); box(s, 72, 72, 216, 156, "#fff", ACTS, 1, 1.2, rx=4)
    s.text(180, 44, "p+ substrate ring to GND", 11, ACTS, 800)
    box(s, 110, 110, 140, 70, ACT, ACTS); box(s, 170, 96, 20, 98, POLY, POLYS); s.text(180, 212, "NMOS", 12, INK, 800)
    # PMOS in nwell with n+ ring and outer p+ ring
    box(s, 380, 40, 300, 220, ACT, ACTS, 0.5, 1.4, rx=8); box(s, 398, 58, 264, 184, "#fff", ACTS, 1, 1.2, rx=6)
    box(s, 412, 72, 236, 156, NW, NWS, 1, 1.4, rx=6)
    box(s, 428, 88, 204, 124, "#cfe3ff", "#2b6cb0", 0.8, 1.2, rx=4); box(s, 444, 104, 172, 92, NW, NWS, 1, 1.0, rx=4)
    box(s, 470, 120, 120, 60, ACT, ACTS); box(s, 520, 108, 20, 84, POLY, POLYS); s.text(530, 206, "PMOS", 12, INK, 800)
    s.text(530, 34, "outer p+ ring (GND)  ·  inner n+ ring (VDD)", 11, INK, 800)
    s.text(360, 284, "Rings collect minority carriers injected into the substrate or well, keep the local substrate potential fixed,", 10.5, MUTED, 600)
    s.text(360, 300, "and lower Rsub and Rwell, which prevents latch-up. A double ring (p+ and n+) is used near I/O and noisy blocks.", 10.5, MUTED, 600)
    s.save(P("guard-rings.svg"))


def wpe_lod():
    s = SVG(720, 300, "Layout-dependent effects: well proximity and diffusion length")
    box(s, 40, 50, 320, 190, NW, NWS, 1, 1.4, rx=4); s.text(52, 70, "n-well", 10.5, "#8a6a00", 800, "start")
    box(s, 80, 120, 90, 60, ACT, ACTS); box(s, 115, 108, 20, 84, POLY, POLYS)
    box(s, 230, 120, 90, 60, ACT, ACTS); box(s, 265, 108, 20, 84, POLY, POLYS)
    s.line(40, 150, 80, 150, ROSE, 1.6, arrow=True); s.text(60, 142, "d1", 10.5, ROSE, 800)
    s.line(320, 150, 360, 150, ROSE, 1.6, arrow=True); s.text(340, 142, "d2", 10.5, ROSE, 800)
    s.text(200, 266, "WPE: dopants scatter off the well-implant mask edge.", 10.5, MUTED, 600)
    s.text(200, 282, "Devices near the edge get a higher Vth. Keep d1 = d2, and large.", 10.5, MUTED, 600)
    box(s, 420, 110, 260, 70, ACT, ACTS)
    box(s, 480, 96, 20, 98, POLY, POLYS); box(s, 600, 96, 20, 98, POLY, POLYS)
    s.line(420, 210, 480, 210, IND, 1.6); s.line(420, 204, 420, 216, IND); s.line(480, 204, 480, 216, IND); s.text(450, 228, "SA", 10.5, IND, 800)
    s.line(500, 210, 680, 210, IND, 1.6); s.line(500, 204, 500, 216, IND); s.line(680, 204, 680, 216, IND); s.text(590, 228, "SB", 10.5, IND, 800)
    s.text(550, 60, "LOD / STI stress", 12.5, INK, 800)
    s.text(550, 78, "STI squeezes the active area; the stress depends on", 10.5, MUTED, 600)
    s.text(550, 92, "the gate-to-edge distances SA and SB", 10.5, MUTED, 600)
    s.text(550, 266, "Matched devices need equal SA and SB:", 10.5, MUTED, 600)
    s.text(550, 282, "add dummy gates, extend diffusion evenly.", 10.5, MUTED, 600)
    s.save(P("wpe-lod.svg"))


def resistor():
    s = SVG(720, 300, "Matched poly resistor array")
    names = ["d", "A", "B", "A", "B", "A", "B", "A", "B", "d"]
    for i, n in enumerate(names):
        x = 60 + i * 60
        col = (SKYS, SKY) if n == "A" else (AMBS, AMB) if n == "B" else ("#eef0f2", "#9aa1a9")
        box(s, x, 60, 34, 160, POLY, POLYS, 0.5, 1.2, rx=3)
        box(s, x - 2, 90, 38, 100, col[0], col[1], 0.9, 1.4, dash="5 3", rx=3)
        ct(s, x + 17, 70); ct(s, x + 17, 210)
        s.text(x + 17, 145, n, 13 if n != "d" else 10, col[1], 800)
    s.text(360, 44, "unit resistors, same width and length, all in one direction; silicide blocked over the body (dashed)", 11, INK, 700)
    s.text(360, 248, "A and B are interleaved (ABAB…) and dummies sit at both ends. Units are joined in series or parallel in metal.", 10.5, MUTED, 600)
    s.text(360, 264, "Use wider resistors for matching (edge variation matters less) and keep heads the same, with the same number of contacts.", 10.5, MUTED, 600)
    s.text(360, 280, "Avoid crossing them with metal and keep them away from heat sources; contact resistance is part of the value.", 10.5, MUTED, 600)
    s.save(P("resistor-array.svg"))


def cap_array():
    s = SVG(720, 340, "Common-centroid capacitor array for a 4-bit binary DAC")
    lay = [
        "dddddd",
        "d3231d",
        "d2303d",
        "d3t32d",
        "d1323d",
        "dddddd",
    ]
    cols = {"3": (INDS, IND), "2": (SKYS, SKY), "1": (AMBS, AMB), "0": (ROSES, ROSE), "t": (PURS, PUR), "d": ("#eef0f2", "#9aa1a9")}
    for r, row in enumerate(lay):
        for c, v in enumerate(row):
            f, st = cols[v]
            box(s, 60 + c * 42, 40 + r * 42, 34, 34, f, st, 1, 1.4, rx=4)
            s.text(77 + c * 42, 62 + r * 42, "d" if v == "d" else ("Ct" if v == "t" else "C" + v), 10.5, st, 800)
    s.text(400, 60, "Unit capacitors C (for example MOM fingers)", 12, INK, 800, "start")
    s.text(400, 86, "C3=8  C2=4  C1=2  C0=1  Ct=1 (units)", 11, INK, 700, "start", mono=True)
    s.text(400, 110, "Ct is the termination unit, so the total", 10.5, MUTED, 600, "start")
    s.text(400, 126, "is 16 units, 2⁴.", 10.5, MUTED, 600, "start")
    s.text(400, 160, "• Each bit is spread around the centre", 10.5, MUTED, 600, "start")
    s.text(400, 178, "  so gradients affect all bits equally.", 10.5, MUTED, 600, "start")
    s.text(400, 200, "• A ring of dummy units gives every unit", 10.5, MUTED, 600, "start")
    s.text(400, 218, "  the same neighbours (same fringe field).", 10.5, MUTED, 600, "start")
    s.text(400, 240, "• Top plates are routed shielded; the routing", 10.5, MUTED, 600, "start")
    s.text(400, 258, "  capacitance is counted as part of each bit.", 10.5, MUTED, 600, "start")
    s.text(360, 324, "Matching sets DAC linearity, so unit size is chosen from the mismatch target, not only from kT/C.", 11, TEAL, 700)
    s.save(P("cap-array.svg"))


def antenna():
    s = SVG(720, 300, "Antenna effect and the two common fixes")
    def gate(x):
        box(s, x, 200, 60, 20, ACT, ACTS); box(s, x + 22, 188, 16, 44, POLY, POLYS)
    s.text(120, 30, "Problem", 12.5, ROSE, 800)
    gate(60); box(s, 82, 150, 16, 40, M1, M1S, 0.9); box(s, 82, 150, 160, 16, M1, M1S, 0.9)
    s.text(106, 186, "long metal 1, only a gate on it", 10, MUTED, 600, "start")
    for i in range(6):
        s.line(110 + i * 22, 110, 110 + i * 22, 140, ROSE, 1.4, arrow=True)
    s.text(162, 100, "plasma charge during etch", 10, ROSE, 700)
    s.text(120, 260, "charge flows into the thin gate oxide", 10.5, MUTED, 600)
    s.text(120, 276, "and damages it (shifted Vth, leakage)", 10.5, MUTED, 600)
    s.text(360, 30, "Fix 1: jumper", 12.5, TEAL, 800)
    gate(300); box(s, 322, 150, 16, 40, M1, M1S, 0.9); box(s, 322, 150, 40, 16, M1, M1S, 0.9)
    box(s, 352, 146, 120, 24, M2, M2S, 0.9); box(s, 462, 150, 40, 16, M1, M1S, 0.9)
    ct(s, 357, 158); ct(s, 467, 158)
    s.text(412, 136, "metal 2 bridge (vias)", 10, M2S, 700)
    s.text(380, 260, "the gate sees only a short metal 1 piece; when", 10.5, MUTED, 600)
    s.text(380, 276, "metal 2 forms, the driver's diffusion drains it", 10.5, MUTED, 600)
    s.text(600, 30, "Fix 2: diode", 12.5, TEAL, 800)
    gate(540); box(s, 562, 150, 16, 40, M1, M1S, 0.9); box(s, 562, 150, 120, 16, M1, M1S, 0.9)
    box(s, 640, 166, 30, 26, "#cfe3ff", INK); s.text(655, 208, "n+ diode", 10, INK, 700)
    s.text(610, 260, "a small reverse diode drains", 10.5, MUTED, 600)
    s.text(610, 276, "the charge to the substrate", 10.5, MUTED, 600)
    s.save(P("antenna.svg"))


def diff_routing():
    s = SVG(720, 280, "Differential and sensitive signal routing")
    s.text(180, 30, "Good: symmetric, shielded pair", 12.5, TEAL, 800)
    for y, c, lab in [(70, M1S, "GND shield"), (100, IND, "INP"), (130, IND, "INN"), (160, M1S, "GND shield")]:
        box(s, 40, y, 280, 12, M1 if c == M1S else INDS, c, 1); s.text(330, y + 10, lab, 10.5, c, 700, "start")
    s.text(180, 200, "same length, same layer, same number of vias,", 10.5, MUTED, 600)
    s.text(180, 216, "same neighbours; shields tied to a quiet ground", 10.5, MUTED, 600)
    s.text(560, 30, "Bad: asymmetric pair next to a clock", 12.5, ROSE, 800)
    box(s, 420, 70, 260, 12, ROSES, ROSE); s.text(690, 80, "CLK", 10.5, ROSE, 700, "start")
    box(s, 420, 92, 260, 12, INDS, IND); s.text(690, 102, "INP", 10.5, IND, 700, "start")
    box(s, 420, 150, 160, 12, INDS, IND); box(s, 580, 150, 12, 30, INDS, IND); box(s, 580, 168, 100, 12, INDS, IND); s.text(690, 178, "INN", 10.5, IND, 700, "start")
    s.text(560, 216, "INP couples to CLK and INN does not:", 10.5, MUTED, 600)
    s.text(560, 232, "the coupled noise becomes a differential error", 10.5, MUTED, 600)
    s.text(360, 266, "Coupling that is equal on both lines is common mode and is rejected; any asymmetry turns it into signal.", 11, TEAL, 700)
    s.save(P("diff-routing.svg"))


if __name__ == "__main__":
    for f in [cross_section, inverter_layout, fingers, centroid, guard_rings, wpe_lod, resistor, cap_array, antenna, diff_routing]:
        f()
    print("ok", len(os.listdir(OUT)))
