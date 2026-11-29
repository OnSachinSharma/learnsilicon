"""Diagrams for the Design Verification question bank.
Run: python3 _tools/question-banks/diagrams_dv.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from svglib import *

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "assets", "questions", "img", "design-verification")
os.makedirs(OUT, exist_ok=True)
P = lambda n: os.path.join(OUT, n)


def box(s, x, y, w, h, title, fill, stroke, size=12.5, sub=None):
    s.rect(x, y, w, h, fill, stroke, 1.6, 8)
    s.text(x + w / 2, y + (h / 2 + 4 if not sub else h / 2 - 2), title, size, INK, 700)
    if sub:
        s.text(x + w / 2, y + h / 2 + 13, sub, 10, MUTED, 600)


def uvm_tb():
    s = SVG(760, 400, "UVM testbench architecture")
    s.rect(14, 14, 732, 372, "#fff", INK, 1.2, 12); s.text(36, 34, "uvm_test", 12.5, INK, 800, "start")
    s.rect(30, 46, 700, 232, SOFT, TEAL, 1.4, 12, "6 4"); s.text(50, 66, "uvm_env", 12.5, TEAL, 800, "start")
    s.rect(46, 78, 360, 186, INDS, IND, 1.4, 10); s.text(62, 96, "agent (active)", 12, IND, 800, "start")
    box(s, 62, 108, 120, 50, "sequencer", "#fff", IND)
    box(s, 62, 196, 120, 50, "driver", "#fff", IND)
    box(s, 260, 150, 130, 50, "monitor", "#fff", IND)
    s.line(122, 158, 122, 196, INK, 1.6, arrow=True); s.text(128, 182, "seq_item_port", 9.5, MUTED, 600, "start")
    box(s, 470, 84, 240, 64, "scoreboard", "#fff", TEAL, sub="reference model + compare")
    box(s, 470, 174, 240, 56, "coverage collector", "#fff", TEAL)
    s.wire([(390, 175), (440, 175), (440, 116), (470, 116)], arrow=True)
    s.wire([(440, 175), (440, 202), (470, 202)], arrow=True, dots=[(440, 175)])
    s.text(412, 168, "analysis", 9.5, MUTED, 600)
    box(s, 200, 300, 360, 40, "virtual interface  (from uvm_config_db)", AMBS, AMB, 11.5)
    s.wire([(122, 246), (122, 320), (200, 320)], arrow=True)
    s.wire([(325, 200), (325, 300)], arrow=True)
    box(s, 600, 296, 120, 54, "DUT", ROSES, ROSE, 14)
    s.line(560, 320, 600, 320, INK, 1.6, arrow=True)
    s.text(380, 368, "sequences run on the sequencer; the test picks which sequence and configures the env", 11, MUTED, 600)
    s.save(P("uvm-testbench.svg"))


def seq_driver():
    s = SVG(760, 330, "Sequence, sequencer and driver handshake")
    cols = [(110, "sequence", IND), (380, "sequencer", TEAL), (650, "driver", AMB)]
    for x, n, c in cols:
        s.rect(x - 70, 16, 140, 34, "#fff", c, 1.6, 8); s.text(x, 38, n, 12.5, c, 800)
        s.line(x, 50, x, 316, LINE, 1.4, "5 5")
    s.text(640, 80, "1. driver calls get_next_item() and waits", 11, INK, 600, "end")
    s.line(110, 116, 372, 116, INK, 1.6, arrow=True); s.text(245, 108, "2. start_item(req)", 11, INK, 600)
    s.text(392, 120, "waits for arbitration grant", 10.5, MUTED, 600, "start")
    s.text(122, 156, "3. randomize req (late randomization)", 11, INK, 600, "start")
    s.line(110, 196, 642, 196, INK, 1.6, arrow=True); s.text(380, 188, "4. finish_item(req): sequencer hands the item to the driver", 11, INK, 600)
    s.text(640, 232, "5. driver drives the pins through the virtual interface", 11, AMB, 700, "end")
    s.line(650, 266, 118, 266, INK, 1.6, arrow=True); s.text(380, 258, "6. item_done(): finish_item() returns, sequence continues", 11, INK, 600)
    s.text(380, 300, "Driver loop: forever { get_next_item(req); drive(req); item_done(); }", 11.5, TEAL, 700, mono=True)
    s.save(P("seq-driver-handshake.svg"))


def phases():
    s = SVG(760, 300, "UVM phases")
    fn = [("build", "top-down"), ("connect", "bottom-up"), ("end_of_elaboration", ""), ("start_of_simulation", "")]
    x = 20
    for n, d in fn:
        w = 150 if len(n) > 10 else 110
        box(s, x, 40, w, 50, n, SOFT, TEAL, 11.5, d or None)
        x += w + 12
    s.text(20, 26, "function phases (take no time)", 11.5, TEAL, 700, "start")
    s.rect(20, 118, 720, 70, INDS, IND, 1.6, 10)
    s.text(380, 140, "run_phase (task, consumes time, all components in parallel)", 12.5, IND, 800)
    subs = ["reset", "configure", "main", "shutdown"]
    for i, n in enumerate(subs):
        s.rect(90 + i * 150, 150, 130, 28, "#fff", IND, 1.2, 6); s.text(155 + i * 150, 169, f"pre_/{n}/post_", 10.5, INK, 600)
    s.text(380, 206, "optional run-time sub-phases run alongside run_phase", 10.5, MUTED, 600)
    x = 20
    for n in ["extract", "check", "report", "final"]:
        box(s, x, 224, 140, 44, n, AMBS, AMB, 12)
        x += 152
    s.text(640, 250, "cleanup phases", 11, AMB, 700, "start")
    s.text(380, 290, "build_phase creates children (top-down); connect_phase links TLM ports (bottom-up)", 11, MUTED, 600)
    s.save(P("uvm-phases.svg"))


def fork_join():
    s = SVG(760, 260, "fork-join, join_any and join_none")
    rows = [("fork ... join", "waits for ALL threads", 3), ("fork ... join_any", "waits for the FIRST thread", 1), ("fork ... join_none", "does not wait at all", 0)]
    for r, (name, desc, wait) in enumerate(rows):
        y = 30 + r * 76
        s.text(20, y + 26, name, 12.5, INK, 800, "start", mono=True)
        s.text(20, y + 44, desc, 11, MUTED, 600, "start")
        lens = [120, 240, 180]
        for k, L in enumerate(lens):
            s.rect(250, y + k * 18, L, 13, [SKYS, INDS, PURS][k], [SKY, IND, PUR][k], 1.2, 4)
        s.line(250, y - 4, 250, y + 56, INK, 1.6)
        t = {3: 250 + 240, 1: 250 + 120, 0: 250}[wait]
        s.line(t, y - 4, t, y + 56, ROSE, 2.2)
        s.text(t + 6, y + 64, "parent continues", 10.5, ROSE, 700, "start")
    s.save(P("fork-join.svg"))


def sva_impl():
    s = SVG(760, 230, "Overlapping and non-overlapping implication")
    st = 64
    s.waves(20, 40, st, [("clk", "cccccccc", INK)], 90)
    x0 = 20 + 90

    def lv(y, name, bits, col):
        s.text(x0 - 10, y + 13, name, 12, INK, 600, "end", mono=True)
        pts = []
        for i, b in enumerate(bits):
            L = y if b == "1" else y + 18
            x = x0 + i * st + st / 2  # change mid-period, sample at rising edges
            if pts and pts[-1][1] != L:
                pts.append((x, pts[-1][1]))
            pts.append((x, L)); pts.append((x + st, L))
        s.poly([(x0, pts[0][1])] + pts, col, 2.2)
    lv(84, "req", "01000000", IND)
    lv(124, "ack", "01100000", TEAL)
    for k in (2, 3):
        X = x0 + k * st
        s.line(X, 30, X, 150, LINE, 1, "4 4")
    s.text(x0 + 2 * st, 172, "edge 2: req sampled 1", 10.5, MUTED, 700)
    s.rect(30, 186, 340, 34, SOFT, TEAL, 1, 8); s.text(200, 208, "req |-> ack : ack checked at edge 2", 11.5, TEAL, 700, mono=True)
    s.rect(390, 186, 350, 34, INDS, IND, 1, 8); s.text(565, 208, "req |=> ack : ack checked at edge 3", 11.5, IND, 700, mono=True)
    s.save(P("sva-implication.svg"))


def axi():
    s = SVG(760, 300, "AXI channels")
    box(s, 30, 40, 150, 220, "Manager", INDS, IND, 15, "(master)")
    box(s, 580, 40, 150, 220, "Subordinate", SOFT, TEAL, 15, "(slave)")
    ch = [("AW  write address", True, IND), ("W   write data", True, IND), ("B   write response", False, TEAL),
          ("AR  read address", True, SKY), ("R   read data + response", False, SKY)]
    for i, (n, fwd, c) in enumerate(ch):
        y = 70 + i * 40
        if fwd:
            s.line(184, y, 574, y, c, 2.2, arrow=True)
        else:
            s.line(576, y, 186, y, c, 2.2, arrow=True)
        s.text(380, y - 7, n, 12, INK, 700, mono=True)
    s.text(380, 284, "Each channel has its own VALID (from the sender) and READY (from the receiver).", 11.5, MUTED, 600)
    s.save(P("axi-channels.svg"))


def apb():
    s = SVG(760, 300, "APB write transfer with one wait state")
    st = 70
    x0 = 20 + 96
    s.waves(20, 30, st, [("PCLK", "cccccccc", INK)], 96)

    def lv(y, name, bits, col):
        s.text(x0 - 10, y + 13, name, 12, INK, 600, "end", mono=True)
        pts = []
        for i, b in enumerate(bits):
            L = y if b == "1" else y + 18
            x = x0 + i * st + 8
            if pts and pts[-1][1] != L:
                pts.append((x, pts[-1][1]))
            pts.append((x, L)); pts.append((x + st, L))
        s.poly([(x0, pts[0][1])] + pts, col, 2.2)

    def bus(y, name, segs, col):
        s.text(x0 - 10, y + 13, name, 12, INK, 600, "end", mono=True)
        x = x0
        for n, val in segs:
            w = n * st
            xa = x + 8
            if val is None:
                s.line(xa, y + 9, xa + w, y + 9, LINE, 1.6)
            else:
                s.path(f"M{xa} {y + 9} L{xa + 5} {y} L{xa + w - 5} {y} L{xa + w} {y + 9} L{xa + w - 5} {y + 18} L{xa + 5} {y + 18} Z", col, 1.6, "#fff")
                s.text(xa + w / 2, y + 13, val, 10.5, INK, 700, mono=True)
            x += w
    lv(74, "PSEL", "01110000", IND)
    lv(108, "PENABLE", "00110000", IND)
    bus(142, "PADDR", [(1, None), (3, "addr"), (4, None)], IND)
    bus(176, "PWDATA", [(1, None), (3, "data"), (4, None)], IND)
    lv(210, "PREADY", "00010000", TEAL)
    for k, lab in [(1, "T1"), (2, "T2"), (3, "T3"), (4, "T4")]:
        X = x0 + k * st
        s.line(X, 24, X, 232, LINE, 1, "4 4"); s.text(X, 20, lab, 10, MUTED, 700)
    s.rect(x0 + st + 2, 244, st - 4, 22, AMBS, AMB, 0, 5); s.text(x0 + 1.5 * st, 259, "setup", 10.5, AMB, 700)
    s.rect(x0 + 2 * st + 2, 244, 2 * st - 4, 22, SOFT, TEAL, 0, 5); s.text(x0 + 3 * st, 259, "access (wait, then done)", 10.5, TEAL, 700)
    s.text(380, 290, "The transfer completes at the first edge where PSEL, PENABLE and PREADY are all high (T4).", 11, MUTED, 600)
    s.save(P("apb-write.svg"))


if __name__ == "__main__":
    for f in (uvm_tb, seq_driver, phases, fork_join, sva_impl, axi, apb):
        f()
    print("ok", len(os.listdir(OUT)))
