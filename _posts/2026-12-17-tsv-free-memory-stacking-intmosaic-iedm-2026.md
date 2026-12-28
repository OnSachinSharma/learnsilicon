---
title: "Memory on Its Edge: Tokyo's TSV-Free Way to Stack 48 Dies Beside a GPU"
seo_title: "IntMOSAIC: TSV-Free Memory Stacking Explained"
description: "University of Tokyo researchers stood 48 dies upright on an organic interposer, with no through-silicon vias, and ran 6.4 Gb/s links at 1.1 pJ per bit. We explain how it differs from HBM, check the headline numbers, and list what is still unproven."
categories: [vlsi]
tags: [hbm, memory, advanced-packaging, interposer, tsv, 3d-integration, ai-hardware, iedm, careers]
math: true
---

Every AI accelerator sold today leans on the same piece of packaging: high-bandwidth memory (HBM), a tower of DRAM dies stacked flat on top of each other, wired vertically with thousands of through-silicon vias (TSVs) and placed millimetres from the GPU. The tower has served the industry well, but each new generation adds dies, and every added die makes the stack harder to build, harder to cool and harder to yield. At the IEEE International Electron Devices Meeting (IEDM) in San Francisco this week, a University of Tokyo group proposed turning the tower on its side. In [paper 11.4](https://ieee-iedm.org/wp-content/uploads/2026/11/IEDM-2026-Tipsheet-FINAL.pdf), Yuki Mitarai, Atsutake Kosuge and colleagues show a 48-die stack in which every die stands upright on an organic interposer, with no TSVs and no hybrid bonding. Here is what they built, how it compares with HBM, and which claims are measured rather than projected.

<!--more-->

## What the Tokyo team showed

The work, presented on 15 December, is called IntMOSAIC, short for interposer-based massive orthogonal stacking assembly of ICs. The [University of Tokyo's release](https://www.eurekalert.org/news-releases/1149560) (14 December) and the [IEDM tip sheet](https://ieee-iedm.org/wp-content/uploads/2026/11/IEDM-2026-Tipsheet-FINAL.pdf) give the following:

- **Structure.** Memory dies stand on their edges, "like books on a bookshelf" in Kosuge's words, and the complex wiring moves into an organic interposer, essentially a fine-pitch circuit board, rather than through the silicon.
- **No special die processing.** The dies need only ordinary surface contact pads. There are no TSVs, no die-to-die hybrid bonds and no sidewall metal.
- **Prototype.** A 48-die stack at 130 µm bump pitch, with full connectivity on all test paths. The dies are dummy silicon test chips, not working DRAM.
- **Measured links.** Up to 6.4 Gb/s per connection at 1.1 pJ per bit.
- **Projected system.** With real memory, the team's analysis gives an 84 GB stack delivering 3.1 TB/s through 1,536 parallel I/Os, at an access energy of 1.10 pJ/bit and a peak temperature of 85 °C in a GPU-integrated system. The release says this would use less than half the energy of comparable devices.

The [inelectronics summary](https://www.inelectronics.co.uk/tokyo-researchers-demonstrate-tsv-free-memory-stacking/) (15 December) is blunt about the gap between the two lists: the capacity and bandwidth figures come from analysis, and the hardware so far proves the mechanical assembly and the electrical links, not a working memory system.

## How HBM is built today, and why that is getting hard

To see why anyone would stand a die on its edge, start with how HBM works. The JEDEC [HBM4 standard](https://businesswire.com/news/home/20250416843598/en/JEDEC-and-Industry-Leaders-Collaborate-to-Release-JESD270-4-HBM4-Standard-Advancing-Bandwidth-Efficiency-and-Capacity-for-AI-and-HPC) (April 2025) defines a stack with a 2048-bit interface running at up to 8 Gb/s per pin, 32 channels, and stacks of 4, 8, 12 or 16 DRAM dies. With 32 Gb dies in a 16-high stack, one cube holds 64 GB.

The wide, slow interface is the whole trick. Instead of a few very fast serial lanes, HBM uses thousands of short, modest-speed wires, which keeps energy per bit low. Those wires have to run vertically through every die, so each DRAM die is thinned and drilled with TSVs, and the dies are bonded on top of a base logic die. Three problems grow with the stack height:

1. **Yield compounds.** If one die or one bond layer in a 16-high stack is bad, the whole stack is usually lost. Testing dies before stacking helps but does not remove the risk.
2. **Heat has to climb.** The base die and the lower DRAM dies sit nearest the hot GPU, and their heat must pass up through every die and bond layer above. DRAM retention gets worse as temperature rises, which forces more frequent refresh.
3. **Bonding gets tighter.** Adding dies within a fixed package height means thinner dies and finer bonds, which is why the industry is moving towards hybrid copper bonding, a more demanding and costly process.

<!--ad-->

## The physics of standing a die upright

IntMOSAIC changes the geometry rather than the memory. A die that stands on its edge has two useful properties.

**Each die has its own path to the processor.** In a flat stack, every die shares the same vertical TSV bus, so more dies means more devices on the same wires. In an upright stack, each die lands its own pads on the interposer, and the interposer carries its signals sideways to the GPU. Adding a die adds wires rather than loading existing ones. That is why the team can describe bandwidth as growing with die count.

**Each die has its own short heat path.** A flat die sends its heat through its neighbours. An upright die is a thin fin whose edge touches the substrate and whose faces can be reached by a heat spreader. Heat travels along the die rather than through a pile of bond layers. The release makes this point qualitatively; the 85 °C peak figure is the only number given, and the paper's thermal model and boundary conditions will matter when comparing it with HBM.

### A quick check on the numbers

Aggregate bandwidth is simply lanes times per-lane rate. For the projected stack:

$$
\text{per-lane rate} = \frac{3.1\ \text{TB/s} \times 8\ \text{bit/B}}{1536} \approx 16\ \text{Gb/s}
$$

That is about two and a half times the 6.4 Gb/s measured on the prototype, so the 3.1 TB/s projection assumes faster links than those demonstrated so far. At 6.4 Gb/s, the same 1,536 lanes would carry about 1.2 TB/s. Neither figure is wrong; they describe different things, and the full paper should say what link speed the projection assumes. For comparison, a full HBM4 stack at its top rate gives:

$$
2048 \times 8\ \text{Gb/s} = 16.4\ \text{Tb/s} \approx 2.0\ \text{TB/s}
$$

Energy per bit converts directly into power. At 1.1 pJ/bit and 3.1 TB/s:

$$
P = 1.1\ \text{pJ/bit} \times 24.8\ \text{Tb/s} \approx 27\ \text{W}
$$

That is the interface power alone, before the DRAM arrays themselves. It shows why energy per bit, not just bandwidth, is the number memory designers fight over: at terabytes per second, every picojoule is tens of watts across a package.

## What is still unproven

The demonstration is honest about its limits, and readers should be too:

- **No working memory yet.** The dies are dummies. Real DRAM brings its own power delivery, refresh, test access and timing that the prototype does not exercise.
- **Projection versus measurement.** Capacity, aggregate bandwidth and the energy comparison come from analysis. The per-lane speed assumed is well above what was measured.
- **Organic materials and reliability.** Organic interposers expand and contract with temperature far more than silicon. Thermal cycling of tall upright dies on fine-pitch bumps is an obvious reliability question, and no data on it has been published.
- **Manufacturing.** Placing and holding 48 thin dies vertically at 130 µm pitch, at volume and at acceptable yield, is a packaging problem the industry has not solved before. Cost and throughput are not discussed.
- **Ecosystem.** HBM is a JEDEC standard with a mature test flow. An alternative needs a matching memory die, protocol and controller, not just a package.

Kosuge himself says much remains to be proven, including tests with real memory chips and real workloads. No commercial timeline has been announced.

## Why it matters

Memory, not compute, is now the tightest constraint on AI hardware, both in bandwidth per watt and in how many HBM stacks can be built. Most answers so far have been incremental: more dies per stack, hybrid bonding, custom base dies. IntMOSAIC questions the stack itself. If a standard memory die with ordinary pads can be attached densely without TSVs, the costliest, lowest-yielding steps of HBM manufacturing could be avoided. That is a large "if", and this is a first demonstration, not a product. It fits a wider shift at this year's IEDM, where memory makers also showed [vertically stacked and capacitor-less DRAM](/vlsi/capacitorless-dram-4f2-iedm-2026/): the industry is rethinking memory geometry from the cell up to the package.

## The India angle

India's semiconductor work in memory is so far in the back end. Micron's assembly, test, marking and packaging plant at Sanand, [inaugurated on 28 February 2026](https://www.pmindia.gov.in/en/news_updates/pm-inaugurates-micron-technologys-semiconductor-assembly-test-and-packaging-atmp-facility-in-sanandgujarat/), packages DRAM and NAND for data-centre, AI and mobile products, and several OSAT units approved under the India Semiconductor Mission are now running. Packaging research like IntMOSAIC is a reminder that the back end is no longer a commodity step. Interposer design, die attach, thermal modelling and package-level signal integrity are where much of the next decade's memory innovation will happen, and they are skills that India's packaging plants, its design centres and its university labs can build on directly.

## What it means for VLSI students and engineers

1. **Learn the bandwidth equation.** Lanes times per-lane rate, divided by eight, is the first check on any memory claim. It is also a standard interview question.
2. **Think in picojoules per bit.** Multiply energy per bit by bit rate to get watts. This one conversion explains most of the design choices in HBM, chiplet links and co-packaged optics.
3. **Understand TSVs and their limits.** Know how a TSV is formed, what it costs in area and stress, and why yield falls with stack height.
4. **Study package-level design.** Interposer routing, bump pitch, signal integrity and thermal paths are increasingly part of a chip designer's job, not only a packaging engineer's.
5. **Read device papers critically.** Separate measured results from projections, and check that the numbers agree with each other, as we did above.

## Sources

- [University of Tokyo via EurekAlert: Memory stands so AI can run](https://www.eurekalert.org/news-releases/1149560) (14 Dec 2026)
- [IEEE IEDM 2026 tip sheet, paper 11.4 (University of Tokyo)](https://ieee-iedm.org/wp-content/uploads/2026/11/IEDM-2026-Tipsheet-FINAL.pdf) (November 2026, accessed 17 Dec 2026)
- [inelectronics: Tokyo researchers demonstrate TSV-free memory stacking](https://www.inelectronics.co.uk/tokyo-researchers-demonstrate-tsv-free-memory-stacking/) (15 Dec 2026)
- [SemiWiki: IEDM 2026 highlights in advanced logic, memory and 3D integration](https://semiwiki.com/events/377500-iedm-2026-highlights-in-advanced-logic-memory-and-3d-integration/) (16 Dec 2026)
- [JEDEC: JESD270-4 HBM4 standard released (Business Wire)](https://businesswire.com/news/home/20250416843598/en/JEDEC-and-Industry-Leaders-Collaborate-to-Release-JESD270-4-HBM4-Standard-Advancing-Bandwidth-Efficiency-and-Capacity-for-AI-and-HPC) (16 Apr 2025)
- [PM India: PM inaugurates Micron's ATMP facility in Sanand, Gujarat](https://www.pmindia.gov.in/en/news_updates/pm-inaugurates-micron-technologys-semiconductor-assembly-test-and-packaging-atmp-facility-in-sanandgujarat/) (28 Feb 2026)

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
