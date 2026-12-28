---
title: "How to Use Your Tools"
seo_title: "Linux, Git, Tcl, Python, SKILL and OCEAN for VLSI"
course: tools
kind: overview
level: "Beginner"
planned: 10
permalink: /learning/tools/
description: "Free, short lessons on the everyday tools of chip work: Linux, Git, Tcl, Python, SKILL, OCEAN, MATLAB, Origin, Inkscape and draw.io. Each one has exercises on real reports and data."
upcoming:
  - "ngspice and GTKWave"
  - "KLayout and Magic"
  - "LaTeX and Zotero"
  - "Cadence tools, one by one"
---

College teaches you circuits. The first week of a chip job, or of a research project, asks for something else as well: log in to a Linux machine, find the one error in a long log, change a Tcl script, and make a graph that a reviewer can read.

These ten lessons teach those skills. Each is short, starts from zero, and uses chip files, not toy examples.

![Flow from running tools with Linux and Tcl, to saving work with Git, automating circuits with SKILL and OCEAN, working out results with Python and MATLAB, and showing them with Origin, Inkscape and draw.io](/assets/tools/overview.svg)

## Where should you start?

| You are | Start with | Then |
|---|---|---|
| Aiming for RTL, verification, physical design or DFT | [Linux](/learning/tools/linux/) | Git, Tcl, Python |
| Aiming for analog or layout | [Linux](/learning/tools/linux/) | SKILL, OCEAN, MATLAB |
| Writing a thesis or a paper | [Inkscape](/learning/tools/inkscape/) | Origin or MATLAB, then draw.io |

## Get the practice pack

**[Download tool-practice.zip](/assets/tools/tool-practice.zip)** and unzip it. All ten lessons use this one folder:

- `rtl/`: a small 8-bit multiply-accumulate block, called `mac8`, in two versions, with a testbench.
- `logs/` and `reports/`: the synthesis log and timing report of each version. We made them with the open-source tools Yosys and OpenSTA and the open SKY130 cell library.
- `data/inv_vtc.csv`: simulated curves of a CMOS inverter for four PMOS widths, also in SKY130.
- `spice/`, `drawings/` and `solutions/`: a circuit you can simulate, editable figures, and finished scripts. Try each exercise before you open `solutions/`.

There is a small story inside. Version 1 of `mac8` misses timing at a 3.3 ns clock: 6 of its 57 reported paths fail. Version 2 fixes it. You will find the problem with Linux, save the fix with Git, and measure it with Tcl and Python.

## What you need

| Lessons | Free to use | Needs a licence |
|---|---|---|
| Linux, Git, Tcl, Python | Everything | |
| SKILL, OCEAN | A free ngspice version of the OCEAN exercise is included | Cadence Virtuoso, usually through your college or company |
| MATLAB | GNU Octave runs the same script | MATLAB |
| Origin | A 21-day trial | Origin |
| Inkscape, draw.io | Everything | |

On Windows, the simplest way to get Linux is WSL: open PowerShell as administrator and run `wsl --install` ([Microsoft's guide](https://learn.microsoft.com/en-us/windows/wsl/install)).

## How we checked these lessons

We ran the worked examples for Linux, Git, Tcl, Python, Octave and ngspice, and the export commands for Inkscape and draw.io. The output you see is what we got. We do not have a licensed Virtuoso, MATLAB or Origin in our test setup. Those lessons say so and tell you how to check the result yourself. The SKILL and OCEAN lessons use only public sources, and contain no foundry data or vendor manual text.

Want to know which tool does which job in the chip flow? Read the free guide [VLSI Tools: Which Tool for Which Job](/learning/guides/vlsi-tools/).
