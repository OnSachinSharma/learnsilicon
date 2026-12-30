"""python3 checkpoint.py : what one failure costs a synchronous training job (30 Dec 2026)."""
import os
from sketch import Fig
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../assets/img/posts/")
f = Fig(330, "What one failure costs a training job that saves checkpoints")
Y, H = 90, 44
def seg(a, b, y, c, fl, t=""):
    f.box(a, y, b-a, H, c, fl, 1.8)
    if t: f.text((a+b)/2, y+28, t, 15, c)
f.text(20, 34, "The run as planned", 18, "ink", "start", True)
f.text(20, 56, "Work, save, work, save.", 15, "mut", "start")
x = 20
for i in range(4):
    seg(x, x+108, Y, "teal", "tealf", "work"); seg(x+108, x+130, Y, "ink", "grid"); x += 130
f.text(139, 156, "save", 14, "ink"); f.text(269, 156, "save", 14, "ink")
f.text(399, 156, "save", 14, "ink"); f.text(529, 156, "save", 14, "ink")
f.text(20, 200, "The run when one chip fails", 18, "ink", "start", True)
Y2 = 216
seg(20, 128, Y2, "teal", "tealf", "work"); seg(128, 150, Y2, "ink", "grid")
seg(150, 222, Y2, "org", "orgf", "lost")
seg(222, 310, Y2, "ink", "pap", "restart")
seg(310, 418, Y2, "teal", "tealf", "work again"); seg(418, 440, Y2, "ink", "grid")
seg(440, 540, Y2, "teal", "tealf", "work")
f.arrow(222, 304, 222, 264, "org"); f.text(222, 322, "a chip fails", 15, "org")
f.arrow(330, 282, 152, 282, "mut"); f.text(338, 287, "back to the last save", 15, "mut", "start")
f.save(OUT + "checkpoint-restart.svg")
