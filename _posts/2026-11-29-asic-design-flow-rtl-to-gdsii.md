---
title: "The ASIC Design Flow, From RTL to GDSII: A Map for Beginners"
seo_title: "ASIC Design Flow: RTL to GDSII for Beginners"
description: "A step-by-step tour of how a digital chip goes from Verilog to a layout file the foundry can manufacture: specification, RTL, verification, synthesis, physical design and sign-off."
categories: [vlsi]
tags: [asic-flow, synthesis, physical-design, sta, sign-off]
---

Ask ten VLSI engineers what they do and you might get ten different answers: verification, synthesis, place and route, timing, DFT, physical verification. They all work on one pipeline, the **ASIC design flow**, which turns an idea into a file a foundry can manufacture. This article is a map of that pipeline. Each stage deserves its own deep dive, and we'll link to them as they're published.

<!--more-->

## 1. Specification and architecture

Everything starts with *what* the chip must do and *within which limits*: function, performance (clock frequency, throughput), power budget, area, interfaces, and the process technology (for example a 180 nm or 28 nm CMOS node).

Architects then split the system into blocks such as processor core, memory, bus, peripherals and clocking, and decide how they communicate. Mistakes made here are the most expensive to fix later.

## 2. RTL design

Designers describe each block at the **register-transfer level** in Verilog, SystemVerilog or VHDL: registers, and the combinational logic between them.

```verilog
// RTL: describe behaviour in terms of registers and logic
always @(posedge clk or negedge rst_n)
  if (!rst_n)      count <= 4'd0;
  else if (enable) count <= count + 4'd1;
```

Good RTL is written with synthesis in mind: clean clocking, no unintended latches, proper reset, and careful clock-domain crossings.

## 3. Functional verification

Before anything becomes hardware, the RTL is simulated against the specification. In industry this is often the largest part of the whole effort.

- **Testbenches** drive stimulus and check responses, increasingly built with **SystemVerilog and UVM** using constrained-random stimulus.
- **Coverage** (code and functional) measures what has actually been tested.
- **Assertions** and **formal verification** prove properties mathematically instead of by example.

<!--ad-->

## 4. Logic synthesis

A synthesis tool (for example Cadence Genus or Synopsys Design Compiler) converts RTL into a **gate-level netlist** made of cells from the foundry's **standard-cell library**: NAND, NOR, flip-flops, multiplexers and so on, each available in several drive strengths.

Synthesis is driven by **constraints**, usually written in SDC (Synopsys Design Constraints) format:

```tcl
create_clock -name clk -period 10.0 [get_ports clk]   ;# 100 MHz
set_input_delay  2.0 -clock clk [all_inputs]
set_output_delay 2.0 -clock clk [all_outputs]
```

The tool optimises for timing, area and power within those constraints. **Design for test (DFT)** is typically inserted around this stage: scan chains that let the manufactured chip be tested for defects.

## 5. Physical design (place and route)

Now the netlist gets a physical shape. Tools such as Cadence Innovus or Synopsys IC Compiler II carry out these steps:

1. **Floorplanning:** set the die size, place macros (memories, analog blocks) and I/O pads.
2. **Power planning:** build the power grid (rings and straps) so every cell gets a stable supply.
3. **Placement:** position the standard cells, minimising wire length and congestion.
4. **Clock tree synthesis (CTS):** build a buffered clock network that delivers the clock to every flop with controlled **skew**.
5. **Routing:** connect everything with metal wires across many layers, obeying the foundry's design rules.

After each step the design is re-optimised, because real wire delays now replace the estimates used in synthesis.

## 6. Sign-off

Before tape-out, the layout must pass a series of checks:

| Check | Question it answers |
|---|---|
| **Static timing analysis (STA)** | Do all paths meet setup and hold, across all process, voltage and temperature corners? |
| **Power and IR-drop analysis** | Does any region see too much voltage drop or current density (electromigration)? |
| **DRC (design rule check)** | Does the layout obey every manufacturing rule (widths, spacings, densities)? |
| **LVS (layout vs schematic)** | Does the layout implement exactly the netlist? |
| **Equivalence checking** | Is the final netlist logically identical to the RTL? |

Physical verification tools such as Siemens Calibre are the industry standard for DRC and LVS.

## 7. Tape-out and fabrication

The final layout is exported as a **GDSII** (or OASIS) file and sent to the foundry. The name "tape-out" dates from when designs were shipped on magnetic tape. The foundry makes masks, fabricates wafers, and the chips come back for packaging, testing and **post-silicon validation**.

## Where analog fits in

Analog and mixed-signal blocks (bandgap references, LDOs, ADCs, PLLs) follow a different, more hand-crafted **custom flow**: schematic design and simulation in tools like Cadence Virtuoso, manual layout, then the same DRC and LVS sign-off. They are integrated into the digital floorplan as hard macros.

## Key takeaways

- The flow runs spec → RTL → verification → synthesis → place and route → sign-off → GDSII.
- Constraints (SDC) connect the stages and define what "correct timing" means.
- Every stage has its own specialists and tools, which is why VLSI careers are so varied.
