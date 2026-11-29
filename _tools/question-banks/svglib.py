"""Tiny SVG helpers for LearnSilicon question-bank diagrams.

Every diagram sits on a white rounded card so it reads well in both light and dark mode
and prints cleanly in the PDFs.
"""
import html

INK = "#1c1f23"; MUTED = "#5f6670"; LINE = "#c9ced4"
TEAL = "#0f766e"; SOFT = "#e6f4f2"; IND = "#4f46e5"; INDS = "#eef0fe"
AMB = "#d97706"; AMBS = "#fef3e2"; ROSE = "#e11d48"; ROSES = "#fde8ec"
SKY = "#0284c7"; SKYS = "#e3f2fb"; PUR = "#7c3aed"; PURS = "#f3e8ff"
FONT = "Inter,Segoe UI,Arial,sans-serif"
MONO = "JetBrains Mono,Consolas,monospace"


def esc(s):
    return html.escape(str(s), quote=True)


class SVG:
    def __init__(self, w, h, title=""):
        self.w, self.h, self.title, self.parts = w, h, title, []

    def add(self, s):
        self.parts.append(s)
        return self

    def text(self, x, y, s, size=13, color=INK, weight=500, anchor="middle", mono=False, italic=False):
        f = MONO if mono else FONT
        st = ' font-style="italic"' if italic else ""
        if mono:
            st += ' style="font-variant-ligatures:none"'
        return self.add(f'<text x="{x}" y="{y}" font-family="{f}" font-size="{size}" fill="{color}" '
                        f'font-weight="{weight}" text-anchor="{anchor}"{st}>{esc(s)}</text>')

    def line(self, x1, y1, x2, y2, color=INK, w=1.8, dash=None, arrow=False):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        m = ' marker-end="url(#ah)"' if arrow else ""
        return self.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{w}"{d}{m} stroke-linecap="round"/>')

    def path(self, d, color=INK, w=1.8, fill="none", dash=None, arrow=False):
        da = f' stroke-dasharray="{dash}"' if dash else ""
        m = ' marker-end="url(#ah)"' if arrow else ""
        return self.add(f'<path d="{d}" stroke="{color}" stroke-width="{w}" fill="{fill}"{da}{m} stroke-linejoin="round" stroke-linecap="round"/>')

    def poly(self, pts, color=INK, w=1.8, fill="none", arrow=False):
        d = "M" + " L".join(f"{x} {y}" for x, y in pts)
        return self.path(d, color, w, fill, arrow=arrow)

    def rect(self, x, y, w, h, fill="#fff", stroke=INK, sw=1.6, rx=6, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        return self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def circle(self, x, y, r, fill="#fff", stroke=INK, sw=1.6):
        return self.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    def dot(self, x, y, r=3.2, color=INK):
        return self.circle(x, y, r, color, color, 0)

    # ---------- building blocks ----------
    def flop(self, x, y, label="", w=56, h=74, fill=SOFT, stroke=TEAL, d="D", q="Q", clk=True, rst=None):
        """Flip-flop box. Returns dict of pin coordinates."""
        self.rect(x, y, w, h, fill, stroke, 1.8, 6)
        self.text(x + 10, y + 24, d, 11.5, INK, 600, "start")
        self.text(x + w - 10, y + 24, q, 11.5, INK, 600, "end")
        pins = {"d": (x, y + 20), "q": (x + w, y + 20), "clk": (x, y + h - 16), "top": (x + w / 2, y), "bot": (x + w / 2, y + h)}
        if clk:
            cy = y + h - 16
            self.poly([(x, cy - 6), (x + 8, cy), (x, cy + 6)], stroke, 1.6)
        if rst:
            self.text(x + w / 2, y + h - 6, rst, 9.5, MUTED, 600)
        if label:
            self.text(x + w / 2, y - 7, label, 11.5, stroke, 700)
        return pins

    def latch(self, x, y, label="", w=56, h=74, fill=AMBS, stroke=AMB, en="EN"):
        self.rect(x, y, w, h, fill, stroke, 1.8, 6)
        self.text(x + 10, y + 24, "D", 11.5, INK, 600, "start")
        self.text(x + w - 10, y + 24, "Q", 11.5, INK, 600, "end")
        self.text(x + 8, y + h - 12, en, 10, INK, 600, "start")
        if label:
            self.text(x + w / 2, y - 7, label, 11.5, stroke, 700)
        return {"d": (x, y + 20), "q": (x + w, y + 20), "en": (x, y + h - 16)}

    def andg(self, x, y, h=40, fill="#fff", stroke=INK, label=None, nand=False):
        """AND gate with left edge at x, top at y. Returns input/output pins."""
        w = h * 1.05
        r = h / 2
        self.path(f"M{x} {y} L{x + w - r} {y} A{r} {r} 0 0 1 {x + w - r} {y + h} L{x} {y + h} Z", stroke, 1.8, fill)
        ox = x + w
        if nand:
            self.circle(ox + 4, y + h / 2, 4, "#fff", stroke, 1.6)
            ox += 8
        if label:
            self.text(x + w / 2 - 4, y + h / 2 + 4, label, 10, MUTED, 600)
        return {"a": (x, y + h * 0.28), "b": (x, y + h * 0.72), "y": (ox, y + h / 2)}

    def org(self, x, y, h=40, fill="#fff", stroke=INK, xor=False):
        w = h * 1.1
        self.path(f"M{x} {y} Q{x + w * 0.55} {y} {x + w} {y + h / 2} Q{x + w * 0.55} {y + h} {x} {y + h} Q{x + h * 0.3} {y + h / 2} {x} {y} Z", stroke, 1.8, fill)
        if xor:
            self.path(f"M{x - 7} {y} Q{x - 7 + h * 0.3} {y + h / 2} {x - 7} {y + h}", stroke, 1.8)
        return {"a": (x + 6, y + h * 0.28), "b": (x + 6, y + h * 0.72), "y": (x + w, y + h / 2)}

    def notg(self, x, y, h=26, stroke=INK, fill="#fff"):
        w = h * 0.9
        self.path(f"M{x} {y} L{x + w} {y + h / 2} L{x} {y + h} Z", stroke, 1.8, fill)
        self.circle(x + w + 4, y + h / 2, 4, "#fff", stroke, 1.6)
        return {"a": (x, y + h / 2), "y": (x + w + 8, y + h / 2)}

    def mux(self, x, y, n=2, h=None, fill=INDS, stroke=IND, labels=None, sel_label="s"):
        """Mux trapezoid, inputs on the left, select at the bottom."""
        h = h or (34 + 22 * n)
        w = 40
        self.path(f"M{x} {y} L{x + w} {y + 12} L{x + w} {y + h - 12} L{x} {y + h} Z", stroke, 1.8, fill)
        ins = []
        for i in range(n):
            iy = y + (i + 1) * h / (n + 1)
            ins.append((x, iy))
            lab = labels[i] if labels else str(i)
            self.text(x + 8, iy + 4, lab, 10, INK, 600, "start")
        sx, sy = x + w / 2, y + h - 6
        self.text(x + w / 2, y + h + 18, sel_label, 10.5, MUTED, 600)
        return {"in": ins, "y": (x + w, y + h / 2), "s": (sx, sy)}

    def cloud(self, x, y, w, h, label="logic", fill=SKYS, stroke=SKY):
        self.rect(x, y, w, h, fill, stroke, 1.8, h / 2.4)
        self.text(x + w / 2, y + h / 2 + 4, label, 12, INK, 600)
        return {"l": (x, y + h / 2), "r": (x + w, y + h / 2)}

    def wire(self, pts, color=INK, w=1.8, arrow=False, dots=()):
        self.poly(pts, color, w, arrow=arrow)
        for p in dots:
            self.dot(*p, color=color)
        return self

    # ---------- waveforms ----------
    def waves(self, x0, y0, step, rows, label_w=74, row_h=34, amp=18, marks=None):
        """rows: list of (name, spec, color). spec chars:
        0/1 levels, '=' bus segment continuing, 'x' unknown, or a bus value token in
        brackets like '[A]' which starts a new bus segment.
        'c' = one clock period (high half then low half), 'C' = low then high.
        Each char (or token) is one step wide. For clocks use 'c' per period (2 steps)."""
        y = y0
        for name, spec, color in rows:
            self.text(x0 + label_w - 10, y + amp / 2 + 4, name, 12, INK, 600, "end", mono=True)
            x = x0 + label_w
            toks = []
            i = 0
            while i < len(spec):
                ch = spec[i]
                if ch == "[":
                    j = spec.index("]", i)
                    toks.append(("bus", spec[i + 1:j]))
                    i = j + 1
                else:
                    toks.append((ch, None))
                    i += 1
            prev = None
            hi, lo = y, y + amp
            busopen = None
            for t, val in toks:
                if t in "cC":
                    a, b = (hi, lo) if t == "c" else (lo, hi)
                    pts = []
                    if prev is not None and prev != a:
                        pts.append((x, prev))
                    pts += [(x, a), (x + step / 2, a), (x + step / 2, b), (x + step, b)]
                    self.poly(pts, color, 2)
                    prev = b
                    x += step
                elif t in "01":
                    lv = hi if t == "1" else lo
                    pts = []
                    if prev is not None and prev != lv:
                        pts.append((x, prev))
                    pts += [(x, lv), (x + step / 2, lv)]
                    self.poly(pts, color, 2)
                    x2 = x + step / 2
                    self.poly([(x2, lv), (x + step, lv)], color, 2)
                    prev = lv
                    x += step
                elif t == "h":  # half step level high/low continuation handled via '1','0' only
                    x += step
                elif t == "x":
                    self.rect(x, hi, step, amp, "#eceef0", LINE, 1, 0)
                    prev = None
                    x += step
                elif t == "bus":
                    self.path(f"M{x} {hi + amp / 2} L{x + 4} {hi} L{x + step - 4} {hi} L{x + step} {hi + amp / 2} L{x + step - 4} {lo} L{x + 4} {lo} Z", color, 1.6, "#fff")
                    self.text(x + step / 2, hi + amp / 2 + 4, val, 10.5, INK, 600, mono=True)
                    prev = None
                    x += step
                elif t == "=":
                    x += step
            y += row_h
        if marks:
            for mx, lab, col in marks:
                X = x0 + label_w + mx * step
                self.line(X, y0 - 10, X, y - row_h + amp + 6, col, 1.2, "4 4")
                if lab:
                    self.text(X, y0 - 14, lab, 10.5, col, 700)
        return y

    def save(self, path):
        defs = ('<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
                f'<path d="M0 0 L10 5 L0 10 z" fill="{INK}"/></marker></defs>')
        t = f"<title>{esc(self.title)}</title>" if self.title else ""
        s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" role="img">{t}{defs}'
             f'<rect x="0.5" y="0.5" width="{self.w - 1}" height="{self.h - 1}" rx="12" fill="#ffffff" stroke="#e3e5e8"/>'
             + "".join(self.parts) + "</svg>")
        open(path, "w").write(s)
