---
title: "362 Designs for One Shuttle: What India's Open 1.2 and 0.8 Micron Process Kits Offer"
seo_title: "SCL Open PDK (1.2 and 0.8 µm) and MPW Shuttle, India"
description: "India's government chip lab released two open process design kits this year, and the first shared fabrication run drew 362 design submissions. We explain what a PDK contains, use one submitted chip to see what 1.2 µm really means, and look at what the kits still lack."
categories: [industry]
tags: [pdk, scl, mpw, open-source-eda, india, tape-out, cmos, careers]
math: true
---

Most people who study chip design never hold a chip they designed. The software is expensive, the foundry's files are confidential, and fabrication slots are scarce. In its [review of 2026, published on 22 December](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2353332&reg=48&lang=2), India's electronics ministry (MeitY) reports a test of what happens when those barriers drop. The Semiconductor Laboratory (SCL) in Mohali released open design kits for two of its older processes, 1.2 and 0.8 micron. Within three months, 362 designs had been submitted for the first shared fabrication run.

<!--more-->

## What happened

The 1.2 µm kit came first. MeitY Secretary S. Krishnan [inaugurated it](https://www.scl.gov.in/pdk.html), with flows for both analog and digital design, and in July the training institute NIELIT [agreed to distribute it](https://evertiq.com/news/2026-07-24-nielit-scl-collaborate-to-advance-chip-innovation-in-india) through its eChipHub platform. The 0.8 µm kit [followed in September](https://indianmasterminds.com/news/nielit-scl-mohali-0-8-micron-open-source-pdk-echiphub-235054/) at SEMICON India. MeitY counts 1,250 downloads by 750 users.

The kits feed a **multi-project wafer (MPW) shuttle**, in which many small designs share one set of masks and one batch of wafers. The [programme's rules](https://verify.echiphub.in/faq) are unusually broad. Students and individuals can apply alone, alongside colleges, startups and small firms. Fabrication, packaging and delivery carry no charge on the current run.

Submission is not selection, though. Every design has to pass a technical evaluation and fit the available capacity, and the review does not say how many of the 362 will be made.

## What a process design kit contains

A foundry does not need to know what your circuit does. It needs a drawing it can manufacture. The process design kit, or PDK, is the contract between the two sides, and it has four main parts:

- **Device models:** equations and fitted parameters that let a SPICE simulator predict how this foundry's transistors behave.
- **Design rules:** the minimum widths, spacings and overlaps that can be printed reliably, coded so that a tool can check them (DRC).
- **Connectivity rules:** a recipe for extracting a circuit from the drawing and comparing it with the schematic or netlist (LVS).
- **Cell libraries:** ready-made gates and pads, with their timing and their outlines for place and route.

Without these files, a layout is only a picture. That is why a PDK, rather than the design software, is often the harder thing for a student to obtain. Free tools such as Yosys, OpenROAD, KLayout and ngspice already exist, and eChipHub supplies virtual machines with open tools installed.

## What 1.2 µm means, seen through one design

Node names are abstract, so take a real submission. [RingTruth](https://github.com/juned-pinjari/ringtruth) is a test chip whose designer has published the work on GitHub. It carries eight ring oscillators, counters and a serial interface, and its purpose is to compare predicted gate delays with measured ones. As of mid-December it was waiting for shortlisting. Every number below is therefore a simulation result or a layout figure, not a measurement.

**Area.** The core holds 1,472 cells in a 3.3 × 3.3 mm block at 48 percent utilisation. The average cell therefore occupies about

$$
\frac{0.48 \times 3300^2}{1472} \approx 3550\ \mu\text{m}^2
$$

which is a square roughly 60 µm on each side. At this node, a few thousand gates fill a chip.

**Speed.** A ring of $$N$$ inverting stages oscillates with a period of $$2N$$ gate delays, because an edge must travel round the loop twice to complete one cycle. The design's 40-stage inverter ring is predicted to run at 35.9 MHz once wiring is included, so

$$
t_d = \frac{1}{2 N f} = \frac{1}{2 \times 40 \times 35.9\ \text{MHz}} \approx 0.35\ \text{ns}
$$

This slightly overstates the delay, since it ignores the gate that switches the ring on. Without the wiring, the same simulation gives 42.2 MHz, or about 0.30 ns per stage. In other words, wires add around 18 percent to the delay even in this simple circuit. Interconnect matters at every node, not just the newest.

**Power.** The process runs at 5 V. Switching energy follows $$CV^2$$, so charging the same capacitance takes nearly eight times the energy it would at the 1.8 V core supply of [SkyWater's 130 nm open process](https://raw.githubusercontent.com/google/skywater-pdk/main/README.rst).

**Wiring.** There are only two metal layers. In a typical digital layout one runs mostly horizontally and the other mostly vertically, and signals must share them with power and clock. The designer reports that the core could not be routed in a 3 × 3 mm die and had to move to 4 × 4 mm. SkyWater's process, by comparison, offers five metal layers plus a local interconnect.

<!--ad-->

## Why such an old process is a sensible place to start

Nobody will build a phone processor at 1.2 µm, and the programme does not claim otherwise. An old node suits teaching for three reasons.

First, the devices are easier to reason about. Long-channel transistors at 5 V stay fairly close to the textbook square law, so a hand calculation and a simulation should broadly agree. When they do not, a student can usually find out why.

Second, small circuits are enough. [Another designer's four submissions](https://github.com/MadhuFire/echiphub_MPWShuttle_ChipDesigns_2026) include a four-digit calculator, a flash memory programmer and an 8-bit serial-parallel converter. One person can understand each of these completely, from the Verilog to the bond pads.

Third, the full cycle is what teaches. Passing DRC and LVS, building a pad ring, documenting pins and then testing a packaged part are the same steps at any node. Coursework usually stops before all of them.

## What the kits still lack

The open description needs some qualification.

**Access is controlled.** Downloads go through [Aadhaar authentication](https://evertiq.com/news/2026-07-24-nielit-scl-collaborate-to-advance-chip-innovation-in-india), and both repositories above leave the kit itself out, because it has to be obtained from SCL under its own licence. SkyWater's kit, in contrast, is published under the Apache 2.0 licence, so anyone can copy, modify and share it. Open tools improve fastest when their developers can test against the PDK freely, so this difference has practical effects.

**The files are young.** RingTruth's designer reports that the 1.2 µm kit has no deck for extracting wiring resistance and capacitance, so wire loads had to be estimated from routed lengths, leaving out coupling between neighbouring nets. The designer also found that the "slow" corner simulates slightly faster than the typical one. That is one user's account and SCL may well correct it, but it shows why measured test chips matter. They are how models get fixed.

**Delivery is the real test.** SCL already makes student chips at 180 nm under the Chips to Startup programme. MeitY says it has delivered 105 of the 251 designs submitted, about 42 percent. The new shuttle adds to that queue. For a student on a two-year course, turnaround time decides whether the chip arrives before graduation.

There is a useful precedent. The [first Google-sponsored SkyWater shuttle](https://www.businesswire.com/news/home/20210406005366/en/First-Google-Sponsored-MPW-Shuttle-Launched-at-SkyWater-with-40-Open-Source-Community-Submitted-Designs), in 2021, filled its 40 slots, and about 60 percent of its designers came from software, FPGA or hardware development rather than chip design. Open access brought in new people. The Indian numbers suggest similar interest, although 362 submissions and 40 filled slots are not the same measure.

## Where this fits in India's chip programme

The same review gives the wider picture. Twelve projects in six states have been approved, with commitments above ₹1.64 lakh crore, and five units are in commercial production: Micron, Kaynes, CG Semi, CDIL and Suchi Semicon. Tata Electronics' 300 mm fab at Dholera is expected to be commissioned in 2028.

On the design side, Chips to Startup supports 400 institutions and reports 325 tape-outs. (The published split, 251 at SCL and 75 at foundries abroad, adds up to 326, so treat the total as approximate.) The commercial end is covered by the [design pillar of Semicon 2.0](/industry/semicon-2-chip-design-pillar-india/), which we looked at on 20 December.

Those plants and startups will need engineers who have already made mistakes on real silicon. A shuttle at 1.2 µm is a modest way to produce them, but it reaches people outside the well-funded institutes.

## What it means for students and engineers

1. **Start with something measurable.** A ring oscillator with a divider needs only a frequency counter to test, and it tells you directly how good your timing models were.
2. **Finish the unglamorous parts.** Clean LVS, a correct pad ring and a written test plan are what turn a design into a working chip. Our guide to the [RTL to GDSII flow](/learning/guides/rtl-to-gdsii/) covers the sequence.
3. **Do the hand calculation first.** Estimate the delay of an inverter driving another inverter, then simulate it. The [CMOS inverter guide](/learning/guides/cmos-inverter/) has the equations.
4. **Publish what you can.** The two public repositories above share results and reports while respecting the kit's licence. Few portfolio pieces are as convincing.

Three numbers will show whether the programme works: how many of the 362 designs are selected, how long they take to come back, and how closely the silicon matches the models. The last would be the most valuable, and it should be published.

## Sources

- [PIB / MeitY: Year End Review 2026](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2353332&reg=48&lang=2) (22 Dec 2026)
- [Semiconductor Laboratory: open source PDK page](https://www.scl.gov.in/pdk.html) (accessed 24 Dec 2026)
- [eChipHub: MPW Shuttle Programme FAQs](https://verify.echiphub.in/faq) (accessed 24 Dec 2026)
- [Evertiq: NIELIT and SCL collaborate on the 1.2 µm PDK](https://evertiq.com/news/2026-07-24-nielit-scl-collaborate-to-advance-chip-innovation-in-india) (24 Jul 2026)
- [Indian Masterminds: 0.8 micron PDK agreement](https://indianmasterminds.com/news/nielit-scl-mohali-0-8-micron-open-source-pdk-echiphub-235054/) (20 Sep 2026)
- [RingTruth test chip repository](https://github.com/juned-pinjari/ringtruth) (version of 16 Dec 2026)
- [Four designs for the eChipHub shuttle, repository](https://github.com/MadhuFire/echiphub_MPWShuttle_ChipDesigns_2026) (version of 12 Dec 2026)
- [SkyWater SKY130 PDK README](https://raw.githubusercontent.com/google/skywater-pdk/main/README.rst) (accessed 24 Dec 2026)
- [Business Wire: first Google-sponsored MPW shuttle at SkyWater](https://www.businesswire.com/news/home/20210406005366/en/First-Google-Sponsored-MPW-Shuttle-Launched-at-SkyWater-with-40-Open-Source-Community-Submitted-Designs) (6 Apr 2021)

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
