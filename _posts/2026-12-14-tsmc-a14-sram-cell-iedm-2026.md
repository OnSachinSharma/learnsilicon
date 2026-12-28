---
title: "TSMC's A14 Shrinks the SRAM Cell Again: Why the First Real Cut Since 5nm Matters"
seo_title: "TSMC A14 SRAM Bitcell: Why the Shrink Matters"
description: "At IEDM 2026 TSMC reports an A14 SRAM bitcell under 0.017 square microns, the first clear shrink after years stuck near 0.021. We explain why SRAM stopped scaling, how nanosheets helped restart it, and what it means for chip designers in India."
categories: [vlsi]
tags: [sram, tsmc, a14, iedm, nanosheet, gaa, dtco, memory-design, india, careers]
math: true
---

Every modern processor is, by area, partly a memory chip. Caches, register files and the large on-chip buffers in AI accelerators are built from SRAM, and for most of the last six years the basic SRAM cell at TSMC's leading nodes barely got smaller. On Monday, 14 December, TSMC is scheduled to present a paper at the IEEE International Electron Devices Meeting (IEDM) in San Francisco that changes that picture. According to the [conference programme](https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf), its 1.4nm-class A14 process has a high-density SRAM bitcell smaller than 0.017 square microns, which TSMC describes as the smallest SRAM cell and the highest SRAM macro density reported to date. Here is what was claimed, why SRAM scaling stalled, and what engineers should take from it.

<!--more-->

## What TSMC is presenting

The paper, number 3.2, is by Shien-Yang Wu and Chih-Hao Chang of TSMC. It sits in the platform and design-technology co-optimisation (DTCO) session on the conference's first technical day, and it was accepted as a late-news paper. The abstract in the [programme](https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf) makes four groups of claims:

- **SRAM:** a high-density bitcell below 0.017 µm², and the highest SRAM macro density reported so far.
- **Logic, against N2:** 10 to 15 percent higher speed at the same power, or 25 to 30 percent lower power at the same speed, and about 20 percent higher chip density.
- **Integration:** scaled through-silicon vias, high-performance metal-insulator-metal (MIM) capacitors in the back end, and a copper redistribution layer that allows a 4.5 µm bond pitch for TSMC's SoIC 3D stacking. The IEDM [tip sheet](https://ieee-iedm.org/wp-content/uploads/2026/11/IEDM-2026-Tipsheet-FINAL.pdf) lists the same features.
- **Schedule:** volume production remains on track for 2028.

The logic figures match the targets TSMC gave when it [announced A14](https://pr.tsmc.com/english/news/3228) in April 2025, and we covered those in our [piece on TSMC's Arizona expansion](/industry/tsmc-arizona-fab-5-a14/). The new element is the SRAM number. Twenty-five minutes later in the same session, TSMC has a second paper (3.4) on nanosheet SRAM DTCO at 2nm, which reports a gain of more than 100 mV in maximum operating voltage and a 7 percent increase in cell read current, and says that work is already in N2 mass production.

The figures here come from the published programme and tip sheet, not the full paper or the talk, so details such as exact macro density may become clearer once the paper is out.

## Why a few thousandths of a square micron is news

For a decade, each new node made both logic and SRAM smaller. That stopped around 5nm. TSMC's high-density cell was about 0.021 µm² on N5, and when its first 3nm process (N3) cut it to 0.0199 µm², the improvement was only about 5 percent; the more widely used N3E went back to 0.021 µm², according to figures from the [ISSCC 2025 programme reported by Tom's Hardware](https://www.tomshardware.com/tech-industry/tsmcs-n2-process-has-a-major-advantage-over-intels-18a-sram-density).

At N2, TSMC reported an SRAM macro density of about 38 Mb/mm², roughly 20 percent better than N3E. Reports [differ](https://www.tomshardware.com/tech-industry/sram-scaling-isnt-dead-after-all-tsmcs-2nm-process-tech-claims-major-improvements) on how much of that came from a smaller cell and how much from tighter peripheral circuits around the array. [Hardware Busters](https://hwbusters.com/news/tsmc-a14-sram-cell-drops-below-0-017-um2-the-first-real-shrink-since-n5/), for one, treats the N2 cell as unchanged at 0.021 µm². Either way, A14's sub-0.017 µm² cell is the first clear, published bitcell cut of around a fifth since N5.

A simple calculation shows what that means. One square millimetre is $$10^{6}$$ µm², so the raw density of a bare array of cells is

$$
D_{\text{raw}} = \frac{10^{6}\ \mu\text{m}^2/\text{mm}^2}{A_{\text{cell}}}
$$

For a 0.021 µm² cell this gives about 47.6 million bits per mm². For a 0.017 µm² cell it gives about 58.8 million, around 24 percent more. A real SRAM macro reaches less than this, because sense amplifiers, word-line drivers, decoders and redundancy take space. If N2's 38 Mb/mm² macro uses a 0.021 µm² cell, the array efficiency is about 80 percent. At the same efficiency, an A14 macro would land near 47 Mb/mm². Treat that as an estimate to compare with the paper, not a TSMC figure.

<!--ad-->

## The technical background: why SRAM stopped shrinking

A standard 6T SRAM cell has two cross-coupled inverters that hold one bit, and two access transistors that connect the cell to a pair of bit lines when the word line is high. Three conflicting needs decide its size:

1. **Read stability.** During a read, the access transistor and the pull-down transistor form a voltage divider on the node that stores a 0. If the access device is too strong relative to the pull-down, that node rises far enough to flip the cell. Designers keep the pull-down stronger, which is usually stated as a cell ratio (or beta ratio) above one.
2. **Writability.** To write, the access transistor must overpower the pull-up PMOS that is holding the old value. So the pull-up must be weak compared with the access device.
3. **Variability.** A cell has six small transistors, and a large cache has billions of cells. Random variation in threshold voltage means some cells will fail at low supply voltage. The lowest voltage at which the whole array still works, called $$V_{\min}$$, is often set by the weakest cells far out in the statistical tail.

In a planar transistor, designers met these needs by drawing each device at a slightly different width. FinFETs removed that freedom, because a transistor's width comes in whole fins. The densest FinFET cell uses one fin for every transistor, so the strength ratios have to come from threshold-voltage tuning and assist circuits instead of geometry. The cell is also set by the contacted gate pitch and the metal pitch, and those pitches have been shrinking more slowly than in the past, partly because wire resistance rises sharply at small dimensions. Logic could still gain density from smarter standard-cell layouts and fewer routing tracks. SRAM, which is already a tightly packed, regular structure, had far less room to gain.

**Nanosheets change part of this.** In a gate-all-around nanosheet transistor, the channel is a stack of thin horizontal sheets and the sheet width can be drawn at different values, so drive strength is no longer limited to whole fins. That gives back some of the tuning room planar devices had, and the gate's full wrap around the channel improves electrostatic control and, generally, variability. TSMC's companion N2 paper on SRAM DTCO, with its higher read current and wider voltage window, shows the kind of tuning nanosheets make possible. A14, TSMC's second nanosheet generation, builds on that with a more mature device and tighter layout rules.

## Why designers care

SRAM area matters most in the chips that are hardest to build. AI accelerators keep weights, activations and the key-value cache of large language models in on-chip SRAM wherever they can, because reading from HBM costs far more energy and time. Our article on [AWS's SRAM-heavy inference chip](/industry/aws-trainium3sr-sram-inference-chip/) shows how far that idea can go. When the cell does not shrink but wafer cost rises, each bit of on-chip memory becomes more expensive with each new node. That pressure is one reason designers moved cache onto separate dies and stacked them, as described in our [chiplets explainer](/industry/what-are-chiplets/). A14's 4.5 µm SoIC bond pitch is part of the same trend: a finer pitch means more vertical connections between a logic die and a memory die.

A smaller cell does not guarantee cheaper bits: cost also depends on wafer price and yield, and power on the assist circuits the cell needs and its $$V_{\min}$$, which the abstract does not give.

## The India angle

India's first commercial fab, the [Tata Electronics and PSMC project at Dholera](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2010132), was approved in February 2024 for 28 nm and more mature nodes, with capacity of 50,000 wafer starts a month. A14-class manufacturing is far from India's plans. The design side is different. SRAM compilers, bitcell characterisation, memory built-in self-test and the physical design of large memory-dominated blocks are all engineering work that global companies already do from Indian design centres, and every new node needs this work again. The India Semiconductor Mission's own [ISM 2.0 backgrounder](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2224839&reg=3&lang=1) puts design and Indian chip IP at the centre of the next phase, with targets for design companies and IP cores.

## What it means for VLSI students and engineers

1. **Know the 6T cell well.** Our [CMOS inverter guide](/electronics/cmos-inverter-switching-threshold/) is a good start. Be able to explain read stability, write margin, the butterfly curve for static noise margin, and why $$V_{\min}$$ is a statistical problem. These come up in memory, custom design and even physical design interviews.
2. **Understand DTCO.** Today's density gains come from changing the device, the layout rules and the circuit together. TSMC's two papers in one session show this clearly. Engineers who understand both sides are valuable.
3. **Learn assist circuits.** Word-line under-drive, negative bit-line write assist and supply collapse are standard parts of modern SRAM design, and they matter more when cells shrink.
4. **Read the numbers carefully.** Bitcell area, macro density and chip density are different measures. A headline about "the smallest SRAM" usually refers to the cell, and the gain you see in a real design will be smaller.

## Sources

- [IEEE IEDM 2026 technical programme (paper 3.2, TSMC A14; paper 3.4, N2 SRAM DTCO)](https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf) (November 2026, accessed 14 Dec 2026)
- [IEEE IEDM 2026 tip sheet](https://ieee-iedm.org/wp-content/uploads/2026/11/IEDM-2026-Tipsheet-FINAL.pdf) (November 2026)
- [TSMC: TSMC unveils next-generation A14 process](https://pr.tsmc.com/english/news/3228) (24 Apr 2025)
- [Hardware Busters: TSMC A14 SRAM cell drops below 0.017 µm²](https://hwbusters.com/news/tsmc-a14-sram-cell-drops-below-0-017-um2-the-first-real-shrink-since-n5/) (27 Oct 2026)
- [Tom's Hardware: TSMC's N2 process has a major advantage over Intel's 18A: SRAM density](https://www.tomshardware.com/tech-industry/tsmcs-n2-process-has-a-major-advantage-over-intels-18a-sram-density) (4 Dec 2024)
- [Tom's Hardware: SRAM scaling isn't dead after all](https://www.tomshardware.com/tech-industry/sram-scaling-isnt-dead-after-all-tsmcs-2nm-process-tech-claims-major-improvements) (31 Oct 2024)
- [PIB: Cabinet approves three more semiconductor units](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2010132) (29 Feb 2024)
- [PIB: India Semiconductor Mission 2.0 (backgrounder)](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2224839&reg=3&lang=1) (7 Feb 2026)

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
