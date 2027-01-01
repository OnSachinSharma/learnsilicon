"""python3 three_topics.py : figures for three articles of Jan 2027 (AI and VLSI engineers, CPU/GPU/TPU/NPU, VLSI vs embedded).
Uses the clean drawing class from memcmp.py (only its first part is run, so the memory figures are not redrawn)."""
import os, math
here = os.path.dirname(os.path.abspath(__file__)); __file__ = os.path.join(here, "memcmp.py")
exec(open(__file__).read().split("# ---------- 1 hierarchy")[0])

# ---------- saturating adder: where the wrong answers hide
f = F(430, "All 65,536 input pairs of an 8-bit adder. The draft is wrong in the half where a plus b is above 255.")
x0, y0, s = 120, 40, 310; p = lambda a, b: (x0+a/256*s, y0+s-b/256*s)
f.rect(x0, y0, s, s, "teal", "tealf")
f.line([p(256, 0), p(256, 256), p(0, 256)], "red", 1.6, "redf", close=True)
f.rect(*p(0, 101), 101/256*s, 101/256*s, "blu", "bluf", 2)
f.text(x0+61, y0+s-66, "Small test", 14, "ink", b=True); f.text(x0+61, y0+s-47, "10,201 pairs,\nall correct", 13)
f.text(x0+212, y0+88, "32,640 pairs", 16, "ink", b=True); f.text(x0+212, y0+110, "wrong answers", 14)
f.text(x0+s/2, y0+s+38, "first number, a", 14, "mut"); f.text(x0, y0+s+18, "0", 13, "mut"); f.text(x0+s, y0+s+18, "255", 13, "mut")
f.text(x0-10, y0+s-2, "0", 13, "mut", "end"); f.text(x0-10, y0+10, "255", 13, "mut", "end"); f.text(x0-16, y0+s/2, "second\nnumber, b", 14, "mut", "end")
f.text(280, 412, "Green and blue: correct. Red: the sum is above 255 and the draft fails.", 13.5, "mut")
f.save("ai-vlsi-adder-map.svg")

# ---------- who does what in the flow
f = F(470, "Five stages of chip design and how the work is shared between AI and engineers today")
f.text(30, 30, "Stage", 14, "mut", "start"); f.text(190, 30, "AI can draft", 14, "mut", "start"); f.text(375, 30, "An engineer must settle", 14, "mut", "start")
R = [("Specification", "a tidy document,\nquestions to ask", "what the chip is for,\nwhat it may cost"), ("RTL code", "small blocks,\nregister maps", "architecture, clocks,\ncorner cases"),
     ("Verification", "test code, log\nsummaries", "what “correct” means,\nwhen it is enough"), ("Physical design", "tool settings,\nscripts", "floorplan, trade-offs,\nlate fixes"), ("Sign-off", "checklists,\nreports", "“Yes, build it.”")]
for i, (a, b, c) in enumerate(R):
    y = 46+i*80; f.rect(20, y, 145, 62, "ink", "soft", 1.6, 5); f.text(92, y+36, a, 15, b=True)
    f.rect(180, y, 170, 62, "teal", "tealf", 1.6, 5); f.text(190, y+26, b, 14, a="start")
    f.rect(365, y, 180, 62, "org", "orgf", 1.6, 5); f.text(375, y+(37 if "\n" not in c else 26), c, 14, a="start")
    if i < 4: f.arrow(92, y+63, 92, y+78, "mut")
f.text(280, 460, "Our own sorting, from the sources below.", 13.5, "mut")
f.save("ai-vlsi-who-decides.svg")

# ---------- four chips
f = F(600, "Simplified plans of a CPU, a GPU, a TPU and a phone or laptop chip with an NPU")
def pan(i, t, sub):
    x, y = 20+(i % 2)*270, 20+(i//2)*290; f.text(x+125, y+12, t, 17, b=True); f.rect(x, y+24, 250, 190, "ink", "pap", 2, 6); f.text(x+125, y+234, sub, 13.5, "mut"); return x, y+24
x, y = pan(0, "CPU", "A few strong cores.\nMuch space for control and cache.")
for k in range(4):
    a, b = x+12+(k % 2)*58, y+12+(k//2)*84; f.rect(a, b, 50, 76, "teal", "tealf"); f.text(a+25, b+43, "core", 14)
f.rect(x+132, y+12, 106, 52, "org", "orgf"); f.text(x+185, y+43, "control", 14); f.rect(x+132, y+72, 106, 100, "blu", "bluf"); f.text(x+185, y+127, "cache", 14)
x, y = pan(1, "GPU", "Thousands of small workers.\nLess space for control.")
for r in range(8):
    for c in range(12): f.rect(x+12+c*19, y+34+r*16.5, 15, 12.5, "teal", "tealf", 1)
f.rect(x+12, y+10, 226, 16, "org", "orgf", 1.2); f.rect(x+12, y+168, 226, 14, "blu", "bluf", 1.2)
x, y = pan(2, "TPU", "One large grid of multipliers.\nVery little control.")
for r in range(12):
    for c in range(12): f.rect(x+12+c*11.6, y+12+r*13.8, 9.6, 11.8, "teal", "tealf", .9)
f.rect(x+160, y+12, 78, 138, "blu", "bluf"); f.text(x+199, y+78, "on-chip\nmemory", 14); f.rect(x+160, y+158, 78, 18, "org", "orgf", 1.2)
x, y = pan(3, "Phone or laptop chip with an NPU", "The NPU is one block\nbeside the CPU and GPU.")
f.rect(x+12, y+12, 108, 76, "ink", "soft"); f.text(x+66, y+55, "CPU", 15); f.rect(x+130, y+12, 108, 76, "ink", "soft"); f.text(x+184, y+55, "GPU", 15)
f.rect(x+12, y+98, 108, 80, "teal", "pap", 2)
for r in range(4):
    for c in range(6): f.rect(x+20+c*16, y+104+r*12, 12, 9, "teal", "tealf", .9)
f.text(x+66, y+171, "NPU", 15, b=True); f.rect(x+130, y+98, 108, 80, "ink", "soft"); f.text(x+184, y+134, "camera,\nmodem, …", 14)
f.text(280, 590, "Green: arithmetic.  Orange: control.  Blue: memory.  Not to scale.", 13.5, "mut")
f.save("xpu-four-plans.svg")

# ---------- same job, log time
f = F(470, "Time to multiply two 4096 by 4096 matrices, on a logarithmic scale")
M = 4096**3; J = [("Plain Python, 1 core", M/.0122e9, "about 94 min", "org"), ("Simple C, 1 core", M/1.64e9, "42 s", "org"), ("Math library, 1 core", 1.110, "1.1 s", "org"), ("Math library, 4 cores", .302, "0.30 s", "org"),
     ("Laptop NPU, 80 TOPS", 2*M/80e12, "1.7 ms", "teal"), ("TPU v1 (2015), 92 TOPS", 2*M/92e12, "1.5 ms", "teal"), ("H100 GPU, 8-bit", 2*M/1979e12, "0.07 ms", "teal"), ("Ironwood TPU, 8-bit", 2*M/4614e12, "0.03 ms", "teal")]
X = lambda t: 205+(math.log10(t)+5)/9*240
for e, l in [(-5, "10 µs"), (-3, "1 ms"), (0, "1 s"), (2, "100 s"), (4, "3 h")]: f.line([(X(10**e), 48), (X(10**e), 400)], "grid", 1); f.text(X(10**e), 420, l, 13, "mut")
for i, (n, t, l, c) in enumerate(J):
    y = 52+i*42+(12 if i > 3 else 0); f.text(195, y+19, n, 14, a="end"); f.rect(205, y, X(t)-205, 27, c, c+"f", 1.4); f.text(X(t)+7, y+19, l, 14, a="start", b=True); print(n, t)
f.text(280, 444, "Orange: one ordinary processor, measured, 32-bit. Green: data sheet peak, 8-bit.", 13.5, "mut"); f.text(280, 462, "Each long grid step is 100 or 1,000 times. Real chips run below their peak.", 13.5, "mut")
f.save("xpu-matrix-time.svg")

# ---------- which one
f = F(450, "Four questions that lead to a CPU, GPU, TPU or NPU")
Q = [("Is the work mostly decisions,\nfiles and small steps?", "CPU", "any program"), ("Must it run on a battery,\nwithout the internet?", "NPU", "if your model fits it"), ("Are you training or\ntrying new ideas?", "GPU", "widest software support"), ("Is it one big model, served to\nmany people in Google’s cloud?", "TPU", "or a GPU: test both")]
for i, (q, a, w) in enumerate(Q):
    y = 20+i*98; f.rect(20, y, 265, 62, "ink", "soft", 1.6, 6); f.text(152, y+27, q, 14); f.arrow(287, y+31, 362, y+31); f.text(322, y+22, "yes", 14, "mut")
    f.rect(366, y, 175, 62, "teal", "tealf", 1.8, 6); f.text(453, y+26, a, 17, b=True); f.text(453, y+47, w, 13.5)
    f.arrow(152, y+64, 152, y+(95 if i < 3 else 84)); f.text(166, y+84, "no", 14, "mut", "start")
f.text(152, 418, "Start with a GPU", 15, b=True); f.text(152, 438, "and measure.", 14, "mut"); f.save("xpu-which-one.svg")

# ---------- one product, two jobs
f = F(470, "The layers of a smart fan controller, with VLSI work at the bottom and embedded work above it")
L = [("The fan on your ceiling", "soft", "ink"), ("Application: “room is hot, go faster”", "tealf", "teal"), ("Drivers: read sensor, set motor speed", "tealf", "teal"), ("Circuit board: chip, sensor, power", "tealf", "teal"), ("Chip: processor, timers, memory", "orgf", "org"), ("Logic gates and circuits", "orgf", "org"), ("Transistors and wires, drawn as layout", "orgf", "org")]
for i, (t, a, c) in enumerate(L): y = 20+i*56; f.rect(20, y, 330, 46, c, a, 1.6, 5); f.text(185, y+29, t, 15)
def br(y1, y2, c, t, u): f.line([(362, y1), (374, y1), (374, y2), (362, y2)], c, 2); f.text(386, (y1+y2)/2-22, t, 16, c, "start", True); f.text(386, (y1+y2)/2, u, 14, a="start")
br(78, 232, "teal", "Embedded work", "Make a finished chip\ndo a useful job."); br(246, 400, "org", "VLSI work", "Make the chip itself.")
f.text(280, 440, "The line between them is the chip’s data sheet.", 15); f.text(280, 460, "VLSI teams write it. Embedded teams live by it.", 14, "mut"); f.save("ve-layers.svg")

# ---------- blink two ways
f = F(400, "Blinking one LED: as a program on a microcontroller and as a circuit")
for x, c, h, a, b, e in [(20, "teal", "Embedded: a program", "C code", "compiler", "162 bytes in the\nchip’s flash memory"), (290, "org", "VLSI: a circuit", "Verilog code", "synthesis", "24 flip-flops and\n78 logic gates")]:
    f.text(x+125, 30, h, 16, c, b=True)
    for k, (t, fl) in enumerate([(a, "pap"), (b, "soft"), (e, c+"f")]):
        y = 46+k*80; f.rect(x+15, y, 220, 56, c, fl, 1.6, 5); f.text(x+125, y+(33 if "\n" not in t else 24), t, 14.5)
        if k < 2: f.arrow(x+125, y+58, x+125, y+77, "mut")
f.text(145, 290, "One flip every", 14, "mut"); f.text(145, 312, "8,000,005 clock ticks", 16, b=True); f.text(145, 334, "5 ticks go on instructions", 14)
f.text(415, 290, "One flip every", 14, "mut"); f.text(415, 312, "8,000,000 clock ticks", 16, b=True); f.text(415, 334, "nothing else to do", 14)
f.line([(20, 356), (540, 356)], "grid"); f.text(280, 380, "Our own builds, both written for a 16 MHz clock.", 13.5, "mut"); f.save("ve-blink.svg")
