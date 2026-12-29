---
title: "The ASIC Design Flow, From RTL to GDSII: A Map for Beginners"
seo_title: "ASIC Design Flow: RTL to GDSII for Beginners"
description: "Follow one tiny design, a 4-bit counter, through every step of making a chip: Verilog, simulation, gates, a real layout and the final checks, with simple figures."
categories: [vlsi]
tags: [asic-flow, synthesis, physical-design, sta, sign-off]
last_modified_at: 2026-12-29
---

Building a house takes many steps. You decide what you need, an architect draws it, someone checks the drawing, builders turn it into walls and wires, and an inspector checks the result before anyone moves in. You would not pour concrete before checking the drawing.

A digital chip is made in the same way. The steps together are called the **ASIC design flow**. (An ASIC is a chip designed for one particular job.) In this lesson we take one very small design through the whole flow, with free tools, and look at what comes out of each step.

<!--more-->

## The whole map

<figure class="fig">
<a href="/assets/img/posts/asic-flow-map.svg" title="Open the figure full size"><img src="/assets/img/posts/asic-flow-map.svg" width="560" height="610" alt="Seven steps from top to bottom: specification, RTL design, verification, synthesis, place and route, sign-off and tape-out. Each step hands a file to the next. Dashed arrows lead back from verification to RTL and from sign-off to place and route."></a>
<figcaption>Keep this picture in mind. The rest of the lesson walks down it, one box at a time.</figcaption>
</figure>

Three words to know first:

- **RTL** (register-transfer level): Verilog code that describes registers and the logic between them.
- **Standard cell:** a small ready-made gate, such as a NAND or a flip-flop. The factory's design kit contains hundreds of them.
- **Netlist:** a list of standard cells and how they are connected. It is a circuit diagram written as text.

## Step 1. Specification: what should it do?

Before any code, write down the job and the limits. For our example:

> Count from 0 to 15 and start again. Count only when `enable` is 1. Go to 0 on reset. Run at 100 MHz.

A real specification also covers power, size, connections to other blocks, and which manufacturing process to use. Mistakes here are the most expensive ones, because every later step will faithfully build the wrong thing.

## Step 2. RTL design: describe it in Verilog

```verilog
module count4 (
  input  wire       clk, rst_n, enable,
  output reg  [3:0] count
);
  always @(posedge clk or negedge rst_n)
    if (!rst_n)      count <= 4'd0;
    else if (enable) count <= count + 4'd1;
endmodule
```

The code says *what* happens at each clock edge. It says nothing about gates, sizes or positions. That comes later.

## Step 3. Verification: does the code do the job?

A **testbench** is a second piece of code that drives the design and checks its answers. Ours switched `enable` on and off at random for 1000 clock cycles and compared the count with the expected value each time. It found no errors.

For a 4-bit counter this takes seconds. For a real chip it is a huge task. In a 2026 industry survey, only 5% of the people asked said their chip worked on the first try, down from about 14% in 2024. So teams test as much as they can before spending money on manufacturing. They use random tests, measure how much has been covered, and sometimes prove properties with mathematics (**formal verification**).

## Step 4. Synthesis: turn code into gates

A **synthesis tool** reads the RTL and picks standard cells that do the same job. We used Yosys, a free tool, with the open SKY130 cell library.

<figure class="fig">
<a href="/assets/img/posts/asic-gates.svg" title="Open the figure full size"><img src="/assets/img/posts/asic-gates.svg" width="560" height="420" alt="Four rows, one for each bit of the counter. Bit 0 uses an XOR gate and a flip-flop. Bits 1, 2 and 3 use a NAND gate with 2, 3 and 4 inputs, an XNOR gate and a flip-flop."></a>
<figcaption>Our few lines of Verilog became 11 cells. The feedback wires, clock and reset are left out to keep the picture simple.</figcaption>
</figure>

You can see the counter's idea in the picture. A bit flips only when every lower bit is 1, just as 0999 becomes 1000 in ordinary counting.

The tool also needs to know how fast the circuit must run. You tell it with **constraints**, written in a format called SDC:

```tcl
create_clock -name clk -period 10.0 [get_ports clk]    ;# 10 ns = 100 MHz
set_input_delay  2.0 -clock clk [get_ports {rst_n enable}]
set_output_delay 2.0 -clock clk [all_outputs]
```

The last two lines keep 2 ns aside for the circuits outside our block. Around this step, larger chips also get **scan chains**, extra wiring that lets the factory test each finished chip.

<!--ad-->

## Step 5. Place and route: give every gate a home

This step is also called **physical design**. We ran it with OpenROAD, another free tool. This is our counter, drawn from the real output files:

<figure class="fig">
<a href="/assets/img/posts/asic-layout-steps.svg" title="Open the figure full size"><img src="/assets/img/posts/asic-layout-steps.svg" width="560" height="660" alt="Four views of the same small layout. First the outline with red and grey power lines and pins on the edges. Then the placed cells. Then the clock wires in red reaching the flip-flops. Finally all the signal wires."></a>
<figcaption>One real layout in four stages. The whole block is 23 by 24 microns, far smaller than the width of a hair.</figcaption>
</figure>

- **a. Floorplan and power.** Fix the outline, the pins and the power lines. Red lines carry the supply, grey lines carry ground.
- **b. Placement.** Put each cell in a row, close to the cells it talks to, so that wires stay short.
- **c. Clock tree.** The clock must reach all flip-flops at nearly the same moment. The tool added 3 clock buffers to do this.
- **d. Routing.** Connect everything else with metal wires on several layers.

The tool also added 6 buffers at the inputs and outputs. So the 11 cells became 20 working cells. Small filler cells close the gaps between them.

**Why does timing change on the way?** After synthesis, nobody knows how long the wires will be. After routing, we do. **Slack** is the time left over on the slowest path:

| After this step | Slack left, out of a 10 ns clock |
|---|---|
| Synthesis (no wires yet) | 7.62 ns |
| Placement | 7.46 ns |
| Clock tree | 7.25 ns |
| Routing (real wires) | 7.25 ns |

Our counter is far faster than it needs to be. In a fast chip, the same small losses can turn a pass into a fail. Then you go back and change the placement, the gates, or even the RTL.

## Step 6. Sign-off: check everything again

Mistakes are cheap to fix in a file and very costly to fix in silicon. So the finished layout must pass a set of independent checks.

<figure class="fig">
<a href="/assets/img/posts/asic-signoff.svg" title="Open the figure full size"><img src="/assets/img/posts/asic-signoff.svg" width="560" height="440" alt="Flow chart of five questions: fast enough, can the factory make it, does the layout match the netlist, do the gates match the RTL, is the supply strong enough. Any no means go back and fix. All yes means tape-out."></a>
<figcaption>All answers must be yes.</figcaption>
</figure>

Here is what our counter got:

| Check | Our result |
|---|---|
| Timing | Met, with 7.25 ns of setup slack and 0.49 ns of hold slack |
| DRC (design rule check) | 0 violations |
| LVS (layout versus schematic) | Netlists match |
| Equivalence with the RTL | Proven |
| Power | About 0.06 mW at 100 MHz (estimate) |

Zero problems should make you suspicious, so we also tested the checkers. We added one piece of metal that was too narrow, and DRC reported it. We moved one connection in the netlist, and LVS reported a mismatch. **A check is only useful if you have seen it fail.**

**What we skipped.** A real sign-off repeats the timing check for slow and fast transistors, high and low voltage, and hot and cold. We checked only one typical case, and we did not run an IR-drop check. If setup and hold are new to you, read [setup and hold time explained]({{ '/vlsi/setup-and-hold-time-explained/' | relative_url }}).

## Step 7. Tape-out: send it to the factory

The final layout is written to a **GDSII** file, which holds the shapes for every layer. The factory uses it to make masks, and then wafers. The name "tape-out" comes from the days when this file travelled on magnetic tape. Weeks or months later the chips come back, and engineers test them in the lab.

## Which tools do people use?

| Step | Common commercial tools | Free tools we used |
|---|---|---|
| Simulation | Cadence Xcelium, Synopsys VCS, Siemens Questa | Icarus Verilog |
| Synthesis | Cadence Genus, Synopsys Design Compiler | Yosys |
| Place and route | Cadence Innovus, Synopsys IC Compiler II | OpenROAD |
| Timing | Cadence Tempus, Synopsys PrimeTime | OpenSTA (inside OpenROAD) |
| DRC and LVS | Siemens Calibre, Cadence Pegasus | KLayout |

The tools differ, but the steps are the same. If you understand the map, you can learn any of them.

**And analog blocks?** Circuits such as [bandgap references]({{ '/electronics/how-bandgap-reference-works/' | relative_url }}) and [LDOs]({{ '/electronics/ldo-regulator-explained/' | relative_url }}) are mostly drawn and laid out by hand. They pass the same DRC and LVS checks, and are then placed in the digital chip as finished blocks.

## Check yourself

<details markdown="1"><summary>What goes into synthesis, and what comes out?</summary>

RTL, a cell library and constraints go in. A netlist of standard cells comes out.
</details>

<details markdown="1"><summary>DRC is clean but LVS fails. What does that mean?</summary>

The factory could make this layout, but it is not the circuit you designed. For example, a wire may be missing or two wires may touch.
</details>

<details markdown="1"><summary>Why can a design meet timing after synthesis and fail after routing?</summary>

Synthesis can only guess at the wires. After routing, the real wire lengths and clock buffers add delay.
</details>

<details markdown="1"><summary>You find a bug in the RTL after routing. How far back do you go?</summary>

Usually to step 2, and then through verification, synthesis and layout again. Teams sometimes patch a small bug directly in the netlist and layout. That is called an ECO (engineering change order), and it must be checked again too.
</details>

## What to remember

1. The flow is: specification, RTL, verification, synthesis, place and route, sign-off, tape-out.
2. Each step hands a file to the next, and each step can send you back.
3. Synthesis decides *which* gates. Place and route decides *where* they go.
4. Sign-off asks: fast enough, can be made, matches the design, enough power?

**Next step:** see [how a transistor is made]({{ '/learning/transistor-fabrication/' | relative_url }}) once the file reaches the factory, or learn to write the RTL yourself in the free [Verilog course]({{ '/learning/verilog-fundamentals/' | relative_url }}).

<div class="sources" markdown="1">
## Sources and further reading

- The OpenROAD Project: [flow tutorial](https://openroad-flow-scripts.readthedocs.io/en/latest/tutorials/FlowTutorial.html) (the steps from synthesis to GDSII, with the files each one writes).
- Siemens EDA: [The 2026 functional verification study](https://blogs.sw.siemens.com/verificationhorizons/2026/09/08/the-2026-functional-verification-study/), September 2026 (the 5% and 14% figures).
- SkyWater SKY130 [standard cells](https://github.com/google/skywater-pdk-libs-sky130_fd_sc_hd) (`sky130_fd_sc_hd`).
- Our run: Icarus Verilog 12, Yosys 0.33, OpenROAD 2.0-12381 and KLayout 0.28.16, with the SKY130 files and rule decks from OpenROAD-flow-scripts. Typical transistors, 1.8 V, 25 °C. Equivalence was proven with Yosys using simple models of the cells. Before LVS we marked the silicon under the block as one connected piece.
</div>

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
