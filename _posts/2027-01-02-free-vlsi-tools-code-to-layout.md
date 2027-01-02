---
title: "Free VLSI Tools: Take a Counter to Gates and an Inverter to Layout at Home"
seo_title: "Free VLSI Tools: From Verilog Code to Layout"
description: "A hands-on walk with free, open-source VLSI tools: Icarus Verilog, GTKWave, Yosys, ngspice, Magic and Netgen. Real commands, the real results we got, and the traps that stopped us."
categories: [vlsi]
tags: [open-source-eda, eda, pdk, layout, verilog, synthesis, drc, lvs]
---

"I can't practise VLSI, because my college has no licence." This was a good excuse ten years ago. Today you can simulate, synthesise, draw a layout, check it against real factory rules and measure its speed, on an ordinary laptop, without paying anything.

We did all of it for this article. Below are the commands we used, the results we got, and the places where we got stuck.

<!--more-->

<div class="try" markdown="1">
**The tools**

| Job | Free tool |
|---|---|
| Simulate Verilog | Icarus Verilog |
| Look at waveforms | GTKWave |
| Turn Verilog into gates | Yosys |
| Simulate transistors | ngspice |
| Draw the layout, check rules, extract | Magic (KLayout is another good one) |
| Compare layout with circuit | Netgen |
| Do the whole digital route by itself | LibreLane, which uses OpenROAD |

On Ubuntu 24.04 (also inside Windows, with WSL):

```
sudo apt install iverilog gtkwave yosys ngspice klayout netgen-lvs
```

Magic needs a newer version than the one in Ubuntu. See "Trap 1" below.
</div>

<figure class="fig">
<a href="/assets/img/posts/free-tools-routes.svg" title="Open the figure full size"><img src="/assets/img/posts/free-tools-routes.svg" width="560" height="560" alt="Digital route: write Verilog, simulate with Icarus Verilog, view in GTKWave, synthesise with Yosys, place and route with LibreLane, get a layout file. Transistor route: describe the circuit, simulate in ngspice, draw in Magic, check rules, compare with Netgen, simulate the layout."></a>
<figcaption>Two routes. Start with the left one if you like code, and with the right one if you like circuits.</figcaption>
</figure>

## Route 1: from code to gates

We use the 4-bit counter from our article on [Verilog for basic circuits]({{ '/vlsi/verilog-code-basic-circuits/' | relative_url }}). Download [the code](/assets/code/verilog-basics.v) and [the test](/assets/code/verilog-basics-tb.v).

**Step 1. Simulate.**

```
iverilog -g2012 -o test verilog-basics.v verilog-basics-tb.v
vvp test
```

Result: `10881 checks, 0 errors`.

**Step 2. Look at the waves.** Add this block to the test bench, and run it again:

```verilog
initial begin $dumpfile("t.vcd"); $dumpvars(0, tb); end
```

Then open the file with `gtkwave t.vcd`, and drag `clk` and `count` into the window. Do this at least once, even when the test passes. Seeing the count change just *after* each clock edge teaches more than a page of text.

**Step 3. Turn it into gates.**

```
yosys -p "read_verilog verilog-basics.v; synth -top counter4; stat"
```

The last lines of the report list the cells. Our version of Yosys used four flip-flops and a handful of gates. Read the whole report. It tells you if you made a latch by accident or if part of your design was thrown away.

**Step 4. Place and route.** One program, [LibreLane](https://github.com/librelane/librelane), runs the remaining steps: floorplan, placement, clock tree, routing and checks. It is the successor of OpenLane. It is a large download, so its makers offer a ready-made environment with Nix or Docker. We did not run it here. Once steps 1 to 3 feel easy, run the example that comes with it.

<!--ad-->

## Route 2: from transistor to layout

Now the smallest useful circuit, an inverter, in a real technology.

### First, the PDK

A tool does not know any factory. The **process design kit**, or PDK, contains the factory's facts: layers, rules, transistor models. Most are secret. A few are open, among them SkyWater's SKY130 and GlobalFoundries' GF180MCU. We use GF180MCU, a 180 nm process.

The easiest way to get one is the small program [Ciel](https://github.com/fossi-foundation/ciel), which downloads ready-made kits. Choose a version from its list, then tell the tools where the kit is:

```
python3 -m pip install --user ciel
ciel ls-remote --pdk-family gf180mcu
ciel enable --pdk-family gf180mcu <version from the list>
export PDK_ROOT=$HOME/.ciel
export PDK=gf180mcuD
```

### Draw

You normally draw in Magic with the mouse. We wrote the rectangles as commands, so that you can repeat exactly what we did: [inverter-gf180.tcl](/assets/code/inverter-gf180.tcl). Each `p` line paints one rectangle, with corners in micrometres.

```
magic -dnull -noconsole \
  -rcfile $PDK_ROOT/gf180mcuD/libs.tech/magic/gf180mcuD.magicrc \
  inverter-gf180.tcl
```

<figure class="fig">
<a href="/assets/img/posts/free-tools-inverter.svg" title="Open the figure full size"><img src="/assets/img/posts/free-tools-inverter.svg" width="560" height="560" alt="Inverter layout. VDD rail on top, a 2 micron wide PMOS in the n-well, the input contact on the left, output metal on the right, a 1 micron wide NMOS below, and the VSS rail at the bottom."></a>
<figcaption>Our layout, drawn from the same numbers as the script.</figcaption>
</figure>

To see it yourself, start `magic` with the same `-rcfile` and type `load inv`.

### Check the rules (DRC)

**DRC** means design rule check. The factory promises to make your shapes only if they are wide enough and far enough apart.

Our first try had **26 errors**. That is normal. Magic explains each one. Here are two:

```
P-Diffusion overlap of contact < 0.065um (CO.4)
N-well overlap of P-Diffusion < 0.43um (DF.7)
```

In words: "the diffusion must reach a little further around the contact", and "the well must reach further beyond the PMOS". Each error says what to move, and by how much. After we enlarged seven shapes, the answer was `DRC count: 0`.

### Compare with the circuit (LVS)

Rules alone are not enough. A layout can obey every rule and be the wrong circuit. **LVS** means layout versus schematic. Magic reads the transistors out of your drawing, and Netgen compares them with the circuit you wanted, which is in [this small file](/assets/code/inverter-schematic.spice):

```
netgen-lvs -batch lvs "inv_lvs.spice inv" "inverter-schematic.spice inv" \
  $PDK_ROOT/gf180mcuD/libs.tech/netgen/gf180mcuD_setup.tcl report.out
```

Our result: `Circuits match uniquely.`

### Simulate the real thing

A drawing has unwanted capacitance: source and drain areas against the silicon below, metal over silicon, wire beside wire. Magic works out the areas and the wire capacitance and adds them to the circuit. Then ngspice can tell how much speed the layout costs. This is our [test file](/assets/code/inverter-gf180-tb.sp) with a 10 fF load:

| Delay of the output | Circuit only | With the layout's capacitance | Cost |
|---|---|---|---|
| Falling | 53.7 ps | 63.6 ps | +19% |
| Rising | 57.3 ps | 67.6 ps | +18% |

Nearly a fifth of the delay comes from the drawing. With a light load of 2 fF, the cost is more than a third. This is why chip companies never trust a simulation made before the layout.

## Four traps that stopped us

**Trap 1: an old Magic.** Ubuntu 24.04 offers Magic 8.3.105. The GF180MCU kit asks for 8.3.411 or newer. You will not always get a clear message. Get the source from [the Magic project](https://github.com/RTimothyEdwards/magic) and build it with `./configure`, `make` and `make install`. It took us about a minute.

**Trap 2: "match uniquely" does not mean "correct".** We gave Netgen a wrong circuit on purpose, with the PMOS 3 µm wide and not 2 µm. It still printed `Circuits match uniquely.` The next line said `Property errors were found.` The connections matched and the sizes did not. **Always read to the last line.**

**Trap 3: capacitors in the LVS file.** If you extract *with* capacitance and use that same file for LVS, Netgen reports a mismatch. It counted eight devices against two, since six capacitors were on the list. Write two files, as our script does: one plain for LVS, and one with capacitance for simulation.

**Trap 4: a number that was wrong by a hundred.** While we prepared the script, one version extracted the layout twice in the same session. The second time, the input had 73 fF to VDD in place of 0.2 fF, and the delay came out almost four times larger. No error message appeared. We noticed only because a wire of a few micrometres cannot have so much capacitance. **Estimate the size of an answer before you believe it.** A short metal wire has a few tenths of a femtofarad for each micrometre, or less.

## What free tools cannot do

To be fair:

- They are behind commercial tools for the newest processes, and those PDKs are not open anyway.
- Companies use Cadence, Synopsys and Siemens tools. You will have to learn their menus.
- Help comes from forums and documentation, and not from a support desk.

What carries over is the thinking: reading a DRC message, knowing why LVS failed, expecting the layout to slow the circuit. An interviewer can hear within a minute whether you have done it.

## A four-week plan

1. **Week 1:** simulate and synthesise three circuits. Explain every line of one Yosys report.
2. **Week 2:** simulate an inverter in ngspice. Change the PMOS width and watch the delays.
3. **Week 3:** draw the inverter in Magic by hand, until DRC and LVS are clean.
4. **Week 4:** draw a NAND gate without any help. Plan it first as a [stick diagram]({{ '/vlsi/stick-diagram-step-by-step/' | relative_url }}).

Keep the files and your notes. Together they are a small but honest project for your CV.

## Check yourself

<details markdown="1"><summary>DRC is clean and LVS fails. What does this tell you?</summary>

The factory could make your shapes, but they form a different circuit. Look for a missing contact, two wires that touch, or swapped names of the pins.
</details>

<details markdown="1"><summary>Why did the layout's share of the delay grow with a smaller load?</summary>

The layout's own capacitance stays the same. With a small load, it is a larger part of the total.
</details>

<details markdown="1"><summary>Simulation passes, but Yosys reports fewer flip-flops than you wrote. Should you worry?</summary>

Yes, until you know why. Perhaps an output is unused, or two registers always hold the same value and were merged. Sometimes this is harmless, and sometimes it reveals a mistake.
</details>

## What to remember

1. The digital route is code, simulation, gates, layout. The transistor route is circuit, layout, checks, simulation again.
2. The PDK brings the factory's rules to the tool.
3. DRC asks "can it be made?" LVS asks "is it the right circuit?" You need both.
4. Read the whole report, especially the last lines.

**Next step:** our free guide [VLSI tools: which tool for which job]({{ '/learning/guides/vlsi-tools/' | relative_url }}) matches each commercial tool with a free one. For the theory behind the drawing, read [layout basics]({{ '/learning/guides/layout-basics/' | relative_url }}).

<div class="sources" markdown="1">
## Sources and further reading

- [Icarus Verilog](https://steveicarus.github.io/iverilog/), [Yosys](https://yosyshq.net/yosys/), [ngspice](https://ngspice.sourceforge.io/), [KLayout](https://www.klayout.de/), and [Magic](https://github.com/RTimothyEdwards/magic): the projects' own pages.
- [LibreLane](https://github.com/librelane/librelane), the digital flow, with its installation notes.
- [GF180MCU open PDK](https://github.com/google/gf180mcu-pdk) and [SKY130 open PDK](https://github.com/google/skywater-pdk).
- Versions used: Icarus Verilog 12, Yosys 0.33, ngspice 42, Magic 8.3.573, Netgen 1.5.133. Typical transistor models, 3.3 V, 27 °C, input edges of 50 ps.
</div>

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
