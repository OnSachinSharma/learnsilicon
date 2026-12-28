---
layout: page
title: How we make and check our guides
permalink: /how-we-work/
description: How LearnSilicon researches, simulates and checks its VLSI guides, where AI tools help, and how to report a mistake.
---

You should not have to trust a number just because it is printed in a guide. This page explains where our numbers come from, what we use AI for, and what to do when you find a mistake.

![Five steps: read, build, check, explain, publish. A reader's correction goes back to the check step.]({{ '/assets/img/how-we-work.svg' | relative_url }})

## Where the numbers come from

Many of our topic guides are built around circuits we ran ourselves. We use open tools, so you can repeat the work without a paid licence:

- **Transistor circuits**, such as the inverter and the memory cells, are simulated in ngspice with the open SkyWater SKY130 models.
- **Verilog designs** are simulated in Icarus Verilog or Verilator, and turned into gates with Yosys.
- **Timing numbers** come from OpenSTA with open cell libraries.

These are simulations, not measurements on a finished chip. Some guides also show commands for paid tools such as Cadence. Treat those as a reference, because we have not run all of them.

## How we check

We try to reach an important result in two different ways. Three examples:

- The answers in our [timing calculator]({{ '/learning/timing-calculator/' | relative_url }}) are compared with OpenSTA reports.
- The processor in our [RISC-V guide]({{ '/learning/guides/computer-architecture-riscv/' | relative_url }}) runs random programs, and each result is compared with a separate software model.
- The fault counts in our [Design for Test guide]({{ '/learning/guides/design-for-test/' | relative_url }}) are compared with published figures for the same benchmark circuits.

When a fact comes from someone else's work, we link to it or list it as a source.

## Where AI helps

We use AI tools for research, drafting, code and figures. AI can sound sure and still be wrong, so for circuits the simulator decides, not the AI.

Lessons and guides are read by a person before they go live. Daily news articles are prepared with AI from the sources they link to, and are not always read by a person first. For anything important, please open the original source.

## Found a mistake?

Please tell us at [way2learnsilicon@gmail.com](mailto:way2learnsilicon@gmail.com). Send the page address and what looks wrong. We will check it and correct the page.
