---
title: "MOSFET vs FinFET vs GAAFET: Why the Transistor Stood Up, Then Lay Down Again"
seo_title: "FinFET vs MOSFET vs GAAFET: Simple Comparison"
description: "A planar MOSFET, a FinFET and a gate-all-around transistor do the same job in three shapes. See why the shape had to change, with a simulation of a leaking short transistor and a width calculation you can repeat."
categories: [vlsi]
tags: [finfet, gaa, mosfet, device-physics, process-technology]
math: true
---

Hold a soft garden hose and press it from above with one finger. Some water still gets past underneath. Pinch it from both sides and the top, and it slows to a drip. Wrap your whole hand around it, and it stops.

The finger is a planar MOSFET. The pinch is a FinFET. The closed hand is a gate-all-around transistor, or GAAFET. That is the heart of the subject. The rest of this article explains why a bigger grip became necessary, and what it costs.

<!--more-->

<div class="try" markdown="1">
**The short answer**

| | Planar MOSFET | FinFET | GAAFET (nanosheet) |
|---|---|---|---|
| Shape of the channel | flat surface | tall, thin fin | stack of thin sheets |
| Gate touches | 1 side | 3 sides | all 4 sides |
| Leakage in very short channels | high | low | lowest |
| How you get more current | draw it wider | add whole fins | make the sheets wider |
| First in mass production | 1960s | [2011, Intel 22 nm](https://spectrum.ieee.org/the-nanosheet-transistor-is-the-next-and-maybe-last-step-in-moores-law) | [2022, Samsung 3 nm](https://www.tomshardware.com/tech-industry/semiconductors/leading-edge-foundry-roadmaps-for-tsmc-intel-and-samsung-outlining-the-path-to-1-4nm-nodes-and-beyond) |

One point of language: FinFETs and GAAFETs *are* MOSFETs. When people write "FinFET vs MOSFET", they mean "FinFET vs *planar* MOSFET".
</div>

## Four words first

- **Channel:** the strip of silicon that carries the current.
- **Source and drain:** the two ends of the channel. Current enters at one and leaves at the other.
- **Gate:** the electrode that turns the channel on and off. A thin insulator separates the two.
- **Leakage:** current that still flows when the transistor should be off.

## Why flat stopped working

The gate is supposed to be the only thing that controls the channel. But the drain also has a voltage, and its electric field reaches into the channel from the side.

In a long channel the drain is far away and hardly matters. In a short channel it is close, and it starts to open the channel by itself. Engineers call this **drain-induced barrier lowering**, or DIBL. The drain lowers the barrier that should hold the current back.

You can see it without a modern factory. We took the open SKY130 process, a planar 130 nm technology, and simulated two transistors of the same width. One has the shortest channel allowed, 0.15 µm. The other is 1 µm long.

<figure class="fig">
<a href="/assets/img/posts/finfet-short-channel.svg" title="Open the figure full size"><img src="/assets/img/posts/finfet-short-channel.svg" width="560" height="430" alt="Two plots of current against gate voltage. For the 0.15 micron channel, raising the drain from 0.05 to 1.8 volts multiplies the off current by ten. For the 1 micron channel it multiplies it by 1.7."></a>
<figcaption>Our ngspice simulation with the typical SKY130 model at 27 °C. Each step on the left scale is ×100. Look at the far left, where the gate is at 0 V.</figcaption>
</figure>

| Simulated | 0.15 µm channel | 1 µm channel |
|---|---|---|
| Off current when the drain goes from 0.05 V to 1.8 V | ×10 | ×1.7 |
| DIBL (shift of the turn-on voltage per volt on the drain) | 54 mV/V | 15 mV/V |
| Gate voltage for 10 times less current | 91 mV | 82 mV |

The long transistor obeys its gate. The short one listens to its drain as well. At 130 nm this can be managed. At 20 nm, on a flat surface, it becomes a serious problem: [charge leaks under the gate and the transistor is never fully off](https://spectrum.ieee.org/the-nanosheet-transistor-is-the-next-and-maybe-last-step-in-moores-law).

## The fix: hold the channel from more sides

<figure class="fig">
<a href="/assets/img/posts/finfet-three-shapes.svg" title="Open the figure full size"><img src="/assets/img/posts/finfet-three-shapes.svg" width="560" height="400" alt="Cross-sections. Planar: gate on top only, with a leak path below. FinFET: gate over three sides of an upright fin, with a small leak path at its foot. Nanosheet: gate around all four sides of three stacked sheets."></a>
<figcaption>Simplified, not to scale. Each drawing is a cut across the channel.</figcaption>
</figure>

**FinFET.** The channel stands up as a thin fin, and the gate covers its two sides and its top. No part of the silicon is far from the gate. Intel's first version had fins [8 nm wide and 34 nm tall](https://docs.ampnuts.ru/eevblog.docs/_Metrology/auth2012.pdf). One weak place remains: the foot of the fin is still joined to the silicon below.

**GAAFET.** The fin is laid on its side, cut into sheets, and lifted off the ground. Now the gate goes all the way round. The sheets are stacked, so the current still has plenty of room. Samsung calls its version MBCFET and Intel calls its own RibbonFET. "Nanosheet" is the common name.

### How much does each extra side help?

There is a well-known rule of thumb. It uses a **natural length**, written λ (lambda), which tells you how far the drain's influence reaches:

\[ \lambda = \sqrt{\frac{\varepsilon_{Si}}{N \, \varepsilon_{ox}} \; t_{Si} \; t_{ox}} \]

Here *N* is the number of gated sides, *t*<sub>Si</sub> is the thickness of the silicon and *t*<sub>ox</sub> is the thickness of the insulator. The gate should be [at least about 6 λ long](https://arxiv.org/pdf/2310.17724).

Put in 1 nm of oxide and the usual material ratio of 3:

| Structure | N | Silicon thickness | λ | Shortest sensible gate (6 λ) |
|---|---|---|---|---|
| Flat, very thin layer | 1 | 8 nm | 4.9 nm | 29 nm |
| Fin | 3 | 8 nm | 2.8 nm | 17 nm |
| Sheet | 4 | 8 nm | 2.4 nm | 15 nm |
| Thinner sheet | 4 | 5 nm | 1.9 nm | 12 nm |

Two things follow. More sides help, but only by a square root, so going from three sides to four is a modest step. And thinner silicon helps just as much. A real chip has details that this formula leaves out, so use it to understand the direction and not to design a product.

## The leakage numbers in plain terms

The best a normal transistor can do at room temperature is to cut its current ten times for every 60 mV taken off the gate. This figure is the **subthreshold swing**, and smaller is better.

Intel's 22 nm FinFET reached [about 70 mV](https://docs.ampnuts.ru/eevblog.docs/_Metrology/auth2012.pdf). Our short planar transistor needs 91 mV. Suppose the gate has 300 mV to go from "just on" to "off":

- at 91 mV per step, the current falls about 2,000 times;
- at 70 mV per step, it falls about 19,000 times.

That is nine times less leakage from a small change in shape. Or keep the same leakage and lower the supply voltage, which saves power on every switch. Intel reported [over 50% less active power at the same speed](https://www.intel.com/content/dam/www/public/us/en/documents/presentation/revolutionary-22nm-transistor-technology-presentation.pdf) against its 32 nm planar process.

<!--ad-->

## So why leave the FinFET?

Leakage is half the answer. The other half is *width*.

A transistor's current grows with the width of its channel. In a FinFET, the current flows along both sides and the top, so the useful width of one fin is

**2 × height + thickness.**

For a fin 50 nm tall and 6 nm thick, that is 106 nm. If you need more, you add another fin and get 212 nm. You cannot have one and a half fins.

A sheet is used all the way round, so three sheets give

**3 × 2 × (width + thickness).**

The designer chooses the sheet width freely. IBM's three-sheet stacks ranged [from 8 to 50 nm](https://spectrum.ieee.org/the-nanosheet-transistor-is-the-next-and-maybe-last-step-in-moores-law).

<figure class="fig">
<a href="/assets/img/posts/finfet-width-steps.svg" title="Open the figure full size"><img src="/assets/img/posts/finfet-width-steps.svg" width="560" height="400" alt="Fins give 106, 212 or 318 nanometres of channel width. Three sheets give a straight line that crosses one fin at a sheet width of 12.7 nanometres."></a>
<figcaption>Our calculation for one example: fins 50 nm tall and 6 nm thick, against three sheets 5 nm thick.</figcaption>
</figure>

Look at the left end of the green line. **A narrow sheet is worse than a fin.** In our example the sheets win only when they are wider than about 12.7 nm. A detailed published study reached [a similar limit of about 12 nm for 5 nm sheets](https://pmc.ncbi.nlm.nih.gov/articles/PMC9146649/). So "gate-all-around is better" is true only if the sheets are wide enough.

This freedom is now a design tool. TSMC lets different cells on one chip [use different sheet widths](https://spectrum.ieee.org/tsmc-n2): narrow where saving power matters, wide where speed matters.

## What it costs

- **Harder to make.** The sheets start as layers of silicon and silicon-germanium. The silicon-germanium is etched away, and insulator and metal must then fill gaps [only about 7 to 8 nm high](https://pmc.ncbi.nlm.nih.gov/articles/PMC9146649/).
- **Extra capacitance.** Metal between the sheets stores charge that has to be moved on every switch. That takes back some of the speed.
- **Slow learning.** Samsung's first gate-all-around process had [low yields and few customers](https://www.tomshardware.com/tech-industry/semiconductors/leading-edge-foundry-roadmaps-for-tsmc-intel-and-samsung-outlining-the-path-to-1-4nm-nodes-and-beyond). Yield is the share of chips that work.

The gain is real but not magic. For its first nanosheet process, N2, TSMC promised [up to 15% more speed, or up to 30% better energy efficiency, than N3](https://spectrum.ieee.org/tsmc-n2), its last FinFET generation.

## Where each one is used today

- **Planar** is not dead. Microcontrollers, sensors, power chips and much analog work use older planar processes. They are cheap and well understood.
- **FinFET** covers the nodes from 22 nm at Intel, and about 16 nm elsewhere, down to 3 nm at TSMC.
- **GAAFET** is at the leading edge. TSMC's N2 entered volume production [in December 2025](https://www.tomshardware.com/tech-industry/semiconductors/leading-edge-foundry-roadmaps-for-tsmc-intel-and-samsung-outlining-the-path-to-1-4nm-nodes-and-beyond), and Intel's 18A and Samsung's SF2 also use it.

**For a student:** learn the planar MOSFET first. Threshold voltage, saturation and the small-signal model carry over to the other two. What changes is that "W" comes in steps for FinFETs, and that layout rules become much stricter.

## Check yourself

<details markdown="1"><summary>A cell needs 250 nm of channel width. What do you do with the fins above? And with three 5 nm sheets?</summary>

Two fins give 212 nm, which is too little. Three give 318 nm, which is more than you need and wastes power. With sheets, solve 6 × (*w* + 5) = 250. That gives a sheet width of about 37 nm.
</details>

<details markdown="1"><summary>Why does a thinner fin leak less?</summary>

The part of the silicon that is hardest to control is the part farthest from any gate. In a thin fin, nothing is far away. In the formula, a smaller *t*<sub>Si</sub> gives a smaller λ.
</details>

<details markdown="1"><summary>Is a "3 nm" transistor 3 nm long?</summary>

No. Node names stopped matching any real length long ago. One study puts the shortest gates of the "5 nm" generation at [about 8 to 12 nm](https://pmc.ncbi.nlm.nih.gov/articles/PMC9146649/).
</details>

## What to remember

1. The shape changed so that the gate, and not the drain, controls the channel.
2. One side, three sides, four sides: each step allows a shorter gate with the same leakage.
3. Fins come in whole numbers. Sheets can be any width, and they win only when they are wide enough.
4. The price is a harder process and more capacitance.

**Next step:** watch the fins being built in [How a FinFET is made]({{ '/learning/finfet-fabrication/' | relative_url }}), or start from the flat version in [How a transistor is made]({{ '/learning/transistor-fabrication/' | relative_url }}).

<div class="sources" markdown="1">
## Sources and further reading

- IEEE Spectrum: [The nanosheet transistor is the next (and maybe last) step in Moore's law](https://spectrum.ieee.org/the-nanosheet-transistor-is-the-next-and-maybe-last-step-in-moores-law), 2019.
- IEEE Spectrum: [TSMC lifts the curtain on nanosheet transistors](https://spectrum.ieee.org/tsmc-n2), 12 December 2024.
- C. Auth and others: [A 22 nm high performance and low-power CMOS technology featuring fully-depleted tri-gate transistors](https://docs.ampnuts.ru/eevblog.docs/_Metrology/auth2012.pdf), Symposium on VLSI Technology, 2012.
- Intel: [Revolutionary 22 nm transistor technology](https://www.intel.com/content/dam/www/public/us/en/documents/presentation/revolutionary-22nm-transistor-technology-presentation.pdf), presentation, 2011.
- [Field-effect transistors based on 2-D materials: a modeling perspective](https://arxiv.org/pdf/2310.17724), arXiv, 2023 (natural length and the 6 λ rule).
- H. Wong, K. Kakushima: [On the vertically stacked gate-all-around nanosheet and nanowire transistor scaling beyond the 5 nm technology node](https://pmc.ncbi.nlm.nih.gov/articles/PMC9146649/), *Nanomaterials*, 2022 (sheet width limits, spacing, capacitance).
- I. Ferain, C. Colinge, J.-P. Colinge: [Multigate transistors as the future of classical MOSFETs](https://www.nature.com/articles/nature10676), *Nature*, 2011.
- Tom's Hardware: [Leading-edge foundry roadmaps](https://www.tomshardware.com/tech-industry/semiconductors/leading-edge-foundry-roadmaps-for-tsmc-intel-and-samsung-outlining-the-path-to-1-4nm-nodes-and-beyond), May 2026.
- Simulations: ngspice 42 with the [open SKY130 transistor models](https://github.com/google/skywater-pdk-libs-sky130_fd_pr), typical corner, W = 1 µm, 27 °C.
</div>

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
