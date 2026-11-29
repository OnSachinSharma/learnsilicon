"""Diagrams for the Analog Design question bank.
Run: python3 _tools/question-banks/diagrams_analog.py
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from svglib import *

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "assets", "questions", "img", "analog-design")
os.makedirs(OUT, exist_ok=True)
P = lambda n: os.path.join(OUT, n)


def nmos(s, x, y, g="", d=True, label=None, col=INK, gate_left=True):
    """NMOS with drain at (x, y), source at (x, y+60), gate at left (x-40, y+30)."""
    s.line(x, y, x, y + 18, col); s.line(x, y + 18, x - 14, y + 18, col); s.line(x - 14, y + 10, x - 14, y + 50, col, 2.6)
    s.line(x - 14, y + 42, x, y + 42, col); s.line(x, y + 42, x, y + 60, col)
    s.line(x - 22, y + 12, x - 22, y + 48, col, 2.2); s.line(x - 22, y + 30, x - 44, y + 30, col)
    s.poly([(x - 6, y + 38), (x, y + 42), (x - 6, y + 46)], col, 1.4)
    if g:
        s.text(x - 48, y + 34, g, 11.5, INK, 700, "end", mono=True)
    if label:
        s.text(x + 8, y + 34, label, 11, MUTED, 700, "start")
    return {"d": (x, y), "s": (x, y + 60), "g": (x - 44, y + 30)}


def pmos(s, x, y, g="", label=None, col=INK):
    """PMOS with source at (x, y), drain at (x, y+60)."""
    s.line(x, y, x, y + 18, col); s.line(x, y + 18, x - 14, y + 18, col); s.line(x - 14, y + 10, x - 14, y + 50, col, 2.6)
    s.line(x - 14, y + 42, x, y + 42, col); s.line(x, y + 42, x, y + 60, col)
    s.line(x - 22, y + 12, x - 22, y + 48, col, 2.2); s.circle(x - 27, y + 30, 4, "#fff", col, 1.6); s.line(x - 31, y + 30, x - 48, y + 30, col)
    s.poly([(x - 8, y + 14), (x - 2, y + 18), (x - 8, y + 22)], col, 1.4)
    if g:
        s.text(x - 52, y + 34, g, 11.5, INK, 700, "end", mono=True)
    if label:
        s.text(x + 8, y + 34, label, 11, MUTED, 700, "start")
    return {"s": (x, y), "d": (x, y + 60), "g": (x - 48, y + 30)}


def gnd(s, x, y):
    s.line(x, y, x, y + 8); s.line(x - 12, y + 8, x + 12, y + 8, INK, 2); s.line(x - 7, y + 13, x + 7, y + 13, INK, 1.6); s.line(x - 3, y + 18, x + 3, y + 18, INK, 1.4)


def vdd(s, x, y, lab="VDD"):
    s.line(x - 14, y, x + 14, y, INK, 2); s.text(x, y - 6, lab, 10.5, INK, 700)


def isrc(s, x, y, lab=""):
    """current source from (x, y) down to (x, y+60), arrow down."""
    s.line(x, y, x, y + 12); s.circle(x, y + 30, 16, "#fff", INK, 1.6); s.line(x, y + 21, x, y + 39, INK, 1.6, arrow=True); s.line(x, y + 46, x, y + 60)
    if lab:
        s.text(x + 22, y + 34, lab, 11, INK, 700, "start", mono=True)


def res(s, x, y, h=60, lab=""):
    pts = [(x, y), (x, y + 10)]
    n = 6
    for i in range(n):
        pts.append((x + (8 if i % 2 == 0 else -8), y + 10 + (i + 0.5) * (h - 20) / n))
    pts += [(x, y + h - 10), (x, y + h)]
    s.poly(pts, INK, 1.6)
    if lab:
        s.text(x + 14, y + h / 2 + 4, lab, 11, INK, 700, "start", mono=True)


def id_vds():
    s = SVG(700, 300, "MOSFET output characteristics")
    x0, y0, W, H = 70, 250, 560, 210
    s.line(x0, y0, x0 + W, y0, INK, 1.6, arrow=True); s.line(x0, y0, x0, y0 - H, INK, 1.6, arrow=True)
    s.text(x0 + W, y0 + 22, "VDS", 12, INK, 700, "end", mono=True); s.text(x0 - 10, y0 - H + 4, "ID", 12, INK, 700, "end", mono=True)
    k = 1.0; lam = 0.06
    for i, vov in enumerate([0.6, 0.9, 1.2, 1.5]):
        pts = []
        for j in range(0, 101):
            v = j / 100 * 3.2
            if v < vov:
                idd = k * (vov * v - v * v / 2)
            else:
                idd = k * vov * vov / 2 * (1 + lam * (v - vov))
            pts.append((x0 + v / 3.2 * W, y0 - idd / 1.25 * H))
        s.poly(pts, [SKY, IND, TEAL, ROSE][i], 2.2)
        s.text(pts[-1][0] - 4, pts[-1][1] - 8, f"VOV={vov}", 10, [SKY, IND, TEAL, ROSE][i], 700, "end")
    sat = [(x0 + v / 3.2 * W, y0 - (k * v * v / 2) / 1.25 * H) for v in [j / 50 * 1.55 for j in range(51)]]
    s.path("M" + " L".join(f"{a} {b}" for a, b in sat), MUTED, 1.4, dash="5 4")
    s.text(150, 70, "triode", 12, AMB, 800); s.text(150, 86, "VDS < VGS − VTH", 10.5, AMB, 700, mono=True)
    s.text(460, 70, "saturation", 12, TEAL, 800); s.text(460, 86, "VDS ≥ VGS − VTH", 10.5, TEAL, 700, mono=True)
    s.text(460, 104, "slope = λ·ID → finite ro", 10.5, MUTED, 600)
    s.text(350, 290, "ID = ½ µnCox (W/L) (VGS − VTH)² (1 + λVDS) in saturation", 11.5, INK, 700, mono=True)
    s.save(P("id-vds.svg"))


def cs_amp():
    s = SVG(720, 300, "Common-source amplifier and its small-signal model")
    vdd(s, 130, 30); res(s, 130, 30, 70, "RD")
    m = nmos(s, 130, 120, "vin")
    gnd(s, 130, 180)
    s.dot(130, 110); s.line(130, 110, 200, 110, INK, 1.6, arrow=True); s.text(206, 114, "vout", 11.5, INK, 700, "start", mono=True)
    s.line(130, 100, 130, 120)
    s.text(130, 240, "Av = −gm (RD ∥ ro)", 13, TEAL, 800, mono=True)
    # small signal
    s.rect(300, 40, 400, 210, "#fff", LINE, 1, 10)
    s.text(500, 62, "small-signal model", 12, MUTED, 700)
    s.circle(340, 150, 6, "#fff", INK); s.text(340, 175, "vgs = vin", 10.5, INK, 700, mono=True)
    s.line(420, 90, 620, 90); s.line(420, 210, 620, 210)
    s.circle(450, 150, 18, "#fff", INK, 1.6); s.line(450, 160, 450, 140, INK, 1.4, arrow=True); s.line(450, 90, 450, 132); s.line(450, 168, 450, 210)
    s.text(476, 154, "gm·vgs", 11, INK, 700, "start", mono=True)
    res(s, 540, 90, 120, "ro"); res(s, 610, 90, 120, "RD")
    s.dot(540, 90); s.dot(610, 90)
    s.line(620, 90, 660, 90, INK, 1.6, arrow=True); s.text(664, 94, "vout", 11, INK, 700, "start", mono=True)
    s.text(500, 236, "output node sees gm·vgs flowing into ro ∥ RD", 10.5, MUTED, 600)
    s.save(P("cs-amp.svg"))


def diff_pair():
    s = SVG(640, 360, "Differential pair with current-mirror load")
    vdd(s, 320, 26)
    s.line(200, 26, 440, 26, INK, 2)
    pmos(s, 220, 26, ""); pmos(s, 420, 26, "")
    s.line(220, 86, 220, 110); s.line(420, 86, 420, 110)
    s.wire([(172, 56), (172, 98), (372, 98), (372, 56)], dots=[(220, 98)])
    s.text(300, 92, "mirror", 10.5, IND, 700)
    nmos(s, 220, 110, "vin+"); nmos(s, 420, 110, "vin−")
    s.line(220, 170, 220, 194); s.line(420, 170, 420, 194); s.line(220, 194, 420, 194); s.dot(320, 194)
    isrc(s, 320, 194, "ISS"); gnd(s, 320, 254)
    s.dot(420, 104); s.line(420, 104, 500, 104, INK, 1.6, arrow=True); s.text(506, 108, "vout", 11.5, INK, 700, "start", mono=True)
    s.text(320, 304, "Av = gmN (roN ∥ roP)   (single-ended output)", 12.5, TEAL, 800, mono=True)
    s.text(320, 326, "The mirror turns the differential current into a single-ended output", 10.5, MUTED, 600)
    s.text(320, 342, "with the full differential gain, not half of it.", 10.5, MUTED, 600)
    s.save(P("diff-pair.svg"))


def mirror_cascode():
    s = SVG(720, 300, "Simple and cascode current mirrors")
    s.text(160, 26, "Simple mirror", 13, INK, 800)
    vdd(s, 100, 48); vdd(s, 230, 48)
    isrc(s, 100, 48, "IREF")
    m1 = nmos(s, 100, 120, ""); m2 = nmos(s, 230, 120, "")
    s.line(56, 150, 186, 150); s.line(56, 150, 56, 130); s.line(56, 130, 100, 130); s.dot(100, 130)
    s.line(230, 48, 230, 120); s.text(240, 90, "IOUT", 11, INK, 700, "start", mono=True)
    gnd(s, 100, 180); gnd(s, 230, 180)
    s.text(160, 236, "IOUT = IREF · (W/L)2 / (W/L)1", 11, TEAL, 700, mono=True)
    s.text(160, 254, "Rout = ro2", 11, TEAL, 700, mono=True)
    s.text(530, 26, "Cascode mirror", 13, INK, 800)
    vdd(s, 460, 40); vdd(s, 600, 40)
    isrc(s, 460, 40, "IREF")
    c1 = nmos(s, 460, 100, ""); c2 = nmos(s, 600, 100, "")
    m1 = nmos(s, 460, 160, ""); m2 = nmos(s, 600, 160, "")
    s.line(416, 130, 556, 130); s.line(416, 130, 416, 106); s.line(416, 106, 460, 106); s.dot(460, 106)
    s.line(416, 190, 556, 190); s.line(416, 190, 416, 166); s.line(416, 166, 460, 166); s.dot(460, 166)
    s.line(600, 40, 600, 100); s.text(610, 70, "IOUT", 11, INK, 700, "start", mono=True)
    gnd(s, 460, 220); gnd(s, 600, 220)
    s.text(530, 266, "Rout ≈ gm·ro·ro: much higher", 11, TEAL, 700, mono=True)
    s.text(530, 284, "costs one extra VDS of headroom", 11, MUTED, 600)
    s.save(P("current-mirrors.svg"))


def bode():
    s = SVG(720, 340, "Open-loop Bode plot and phase margin")
    x0, W = 90, 580
    A, P1, P2 = 80.0, 1.0, 5.3
    def X(f):
        return x0 + f / 6.5 * W
    y0 = 40; H = 130
    def Y(db):
        return y0 + H * (A - db) / (A + 20)
    s.line(x0, y0 + H, x0 + W, y0 + H, INK, 1.2); s.line(x0, y0, x0, y0 + H, INK, 1.2)
    s.text(x0 - 8, y0 + 8, "dB", 11, INK, 700, "end")
    def mag(f):
        return A - 20 * max(0, f - P1) - 20 * max(0, f - P2)
    s.line(x0, Y(0), x0 + W, Y(0), LINE, 1, "4 4"); s.text(x0 + 4, Y(0) - 6, "0 dB", 10, MUTED, 700, "start")
    pts = [(X(f / 100), min(y0 + H, Y(mag(f / 100)))) for f in range(0, 651)]
    s.poly(pts, IND, 2.2)
    y1 = 200; H2 = 110
    s.line(x0, y1, x0, y1 + H2, INK, 1.2); s.line(x0, y1 + H2, x0 + W, y1 + H2, INK, 1.2)
    s.text(x0 - 8, y1 + 8, "0°", 10, INK, 700, "end"); s.text(x0 - 8, y1 + H2 * 0.5 + 4, "−90°", 10, INK, 700, "end"); s.text(x0 - 8, y1 + H2 + 4, "−180°", 10, INK, 700, "end")
    def ph(f):
        return -(math.degrees(math.atan(10 ** (f - P1))) + math.degrees(math.atan(10 ** (f - P2))))
    s.poly([(X(f / 100), y1 + H2 * (-ph(f / 100)) / 180) for f in range(0, 651)], TEAL, 2.2)
    fu = P1 + A / 20
    s.line(X(fu), y0, X(fu), y1 + H2, ROSE, 1.4, "4 3")
    s.text(X(fu) - 6, Y(0) + 16, "fu (0 dB)", 10.5, ROSE, 700, "end")
    pm_y = y1 + H2 * (-ph(fu)) / 180
    s.line(X(fu) - 8, y1 + H2, X(fu) - 8, pm_y, AMB, 2.4)
    s.text(X(fu) - 14, y1 + H2 - 8, f"PM ≈ {180 + ph(fu):.0f}°", 11.5, AMB, 800, "end")
    s.text(X(P1), Y(A) - 8, "p1 (dominant pole)", 10.5, IND, 700, "start")
    s.text(X(P2) + 14, Y(mag(P2)) - 4, "p2", 10.5, IND, 700, "start")
    s.text(380, 334, "Phase margin = 180° + phase at the frequency where the loop gain is 0 dB", 11, MUTED, 600)
    s.save(P("bode-pm.svg"))


def two_stage():
    s = SVG(740, 300, "Two-stage Miller-compensated op-amp (block view)")
    s.rect(40, 90, 180, 100, INDS, IND, 1.6, 10); s.text(130, 132, "stage 1", 13, INK, 800); s.text(130, 152, "diff pair + mirror", 10.5, MUTED, 600); s.text(130, 170, "gain gm1·R1", 10.5, MUTED, 600, mono=True)
    s.rect(380, 90, 180, 100, SOFT, TEAL, 1.6, 10); s.text(470, 132, "stage 2", 13, INK, 800); s.text(470, 152, "common source", 10.5, MUTED, 600); s.text(470, 170, "gain gm6·R2", 10.5, MUTED, 600, mono=True)
    s.line(10, 120, 40, 120, INK, 1.6, arrow=True); s.line(10, 160, 40, 160, INK, 1.6, arrow=True)
    s.text(8, 112, "vin+", 10, INK, 700, "start", mono=True); s.text(8, 180, "vin−", 10, INK, 700, "start", mono=True)
    s.line(220, 140, 380, 140, INK, 1.6, arrow=True); s.dot(270, 140); s.text(270, 128, "node 1", 10, MUTED, 700)
    s.line(560, 140, 700, 140, INK, 1.6, arrow=True); s.dot(640, 140); s.text(704, 144, "vout", 11, INK, 700, "start", mono=True)
    s.line(270, 140, 270, 60); s.line(270, 60, 380, 60)
    s.line(380, 50, 380, 70, INK, 2.4); s.line(392, 50, 392, 70, INK, 2.4); s.text(386, 42, "Cc", 11, ROSE, 800)
    s.line(392, 60, 440, 60); res(s, 440, 60, 0) if False else None
    s.poly([(440, 60), (450, 52), (460, 68), (470, 52), (480, 68), (490, 60)], INK, 1.6); s.text(465, 44, "Rz", 11, ROSE, 800)
    s.line(490, 60, 640, 60); s.line(640, 60, 640, 140)
    s.line(640, 140, 640, 200); s.line(628, 200, 652, 200, INK, 2.4); s.line(628, 210, 652, 210, INK, 2.4); s.line(640, 210, 640, 226); gnd(s, 640, 226)
    s.text(660, 210, "CL", 11, INK, 700, "start")
    s.text(370, 262, "Cc splits the poles: p1 ≈ 1/(gm6·R2·R1·Cc) moves down, p2 ≈ gm6/CL moves up", 11, TEAL, 700, mono=True)
    s.text(370, 282, "GBW ≈ gm1/Cc.  RHP zero at gm6/Cc, cancelled or pushed away with Rz ≥ 1/gm6", 11, ROSE, 700, mono=True)
    s.save(P("two-stage-opamp.svg"))


def bandgap():
    s = SVG(700, 280, "Bandgap reference principle")
    x0, y0, W, H = 70, 230, 380, 180
    s.line(x0, y0, x0 + W, y0, INK, 1.4, arrow=True); s.line(x0, y0, x0, y0 - H, INK, 1.4, arrow=True)
    s.text(x0 + W, y0 + 20, "temperature", 11, INK, 700, "end"); s.text(x0 - 8, y0 - H + 6, "V", 11, INK, 700, "end")
    s.line(x0, y0 - 140, x0 + W - 20, y0 - 50, ROSE, 2.4); s.text(x0 + W - 16, y0 - 46, "VBE (CTAT, ≈ −2 mV/K)", 11, ROSE, 700, "start")
    s.line(x0, y0 - 20, x0 + W - 20, y0 - 110, SKY, 2.4); s.text(x0 + W - 16, y0 - 112, "K·ΔVBE (PTAT)", 11, SKY, 700, "start")
    s.path(f"M{x0} {y0 - 158} Q {x0 + W / 2} {y0 - 166} {x0 + W - 20} {y0 - 158}", TEAL, 2.6); s.text(x0 + W - 16, y0 - 160, "VBG ≈ 1.2 V (sum)", 11.5, TEAL, 800, "start")
    s.text(350, 262, "ΔVBE = VT·ln(N) for two BJTs at a current-density ratio N; choose K so the slopes cancel", 11, MUTED, 600)
    s.save(P("bandgap.svg"))


def ldo():
    s = SVG(640, 300, "LDO regulator")
    vdd(s, 380, 30, "VIN")
    p = pmos(s, 380, 30, "")
    s.line(380, 90, 380, 120); s.dot(380, 120); s.line(380, 120, 560, 120, INK, 1.6, arrow=True); s.text(566, 124, "VOUT", 11.5, INK, 700, "start", mono=True)
    res(s, 470, 120, 60, "R1"); res(s, 470, 180, 60, "R2"); gnd(s, 470, 240)
    s.dot(470, 180)
    s.poly([(200, 30), (200, 110), (270, 70), (200, 30)], INK, 1.8, INDS)
    s.text(212, 54, "−", 14, INK, 800, "start"); s.text(212, 98, "+", 14, INK, 800, "start")
    s.line(270, 70, 300, 70); s.line(300, 70, 300, 60); s.line(300, 60, 332, 60)
    s.line(130, 50, 200, 50); s.text(124, 54, "VREF", 11, INK, 700, "end", mono=True)
    s.wire([(470, 180), (420, 180), (420, 230), (170, 230), (170, 90), (200, 90)])
    s.text(300, 210, "feedback: VOUT = VREF (1 + R1/R2)", 11, TEAL, 700, mono=True)
    s.line(560, 120, 560, 200); s.line(548, 200, 572, 200, INK, 2.4); s.line(548, 210, 572, 210, INK, 2.4); s.line(560, 210, 560, 226); gnd(s, 560, 226)
    s.text(580, 210, "COUT", 10.5, INK, 700, "start")
    s.text(320, 290, "Dropout = smallest VIN − VOUT at which the pass device still regulates", 10.5, MUTED, 600)
    s.save(P("ldo.svg"))


def sar():
    s = SVG(720, 220, "SAR ADC")
    s.rect(30, 80, 110, 60, SKYS, SKY, 1.6, 8); s.text(85, 114, "S/H", 13, INK, 800)
    s.line(0, 110, 30, 110, INK, 1.6, arrow=True)
    s.poly([(200, 70), (200, 150), (260, 110), (200, 70)], INK, 1.8, INDS); s.text(220, 114, "cmp", 10, INK, 700, "start")
    s.line(140, 96, 200, 96, INK, 1.6, arrow=True)
    s.rect(320, 80, 150, 60, SOFT, TEAL, 1.6, 8); s.text(395, 108, "SAR logic", 13, INK, 800); s.text(395, 126, "binary search", 10, MUTED, 600)
    s.line(260, 110, 320, 110, INK, 1.6, arrow=True)
    s.rect(320, 170, 150, 40, AMBS, AMB, 1.6, 8); s.text(395, 195, "DAC (cap array)", 11.5, INK, 700)
    s.wire([(395, 140), (395, 170)], arrow=True)
    s.wire([(320, 190), (170, 190), (170, 124), (200, 124)], arrow=True)
    s.line(470, 110, 540, 110, INK, 1.6, arrow=True); s.text(546, 114, "N-bit code", 11, INK, 700, "start")
    s.text(360, 40, "N cycles: try MSB = 1, compare with input, keep or clear; repeat for each bit", 11.5, TEAL, 700)
    s.save(P("sar-adc.svg"))


if __name__ == "__main__":
    for f in (id_vds, cs_amp, diff_pair, mirror_cascode, bode, two_stage, bandgap, ldo, sar):
        f()
    print("ok", len(os.listdir(OUT)))
