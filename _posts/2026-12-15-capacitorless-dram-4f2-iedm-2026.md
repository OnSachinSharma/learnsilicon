---
title: "DRAM Without the Capacitor: SK hynix and Samsung Show Two Ways Past the 6F² Wall at IEDM"
seo_title: "Capacitor-Less 4F² DRAM: SK hynix, Samsung at IEDM"
description: "At IEDM 2026 SK hynix reports a capacitor-less 4F² DRAM cell that holds data for 170 seconds at 85 °C, while Samsung shows a 16-tier stacked DRAM. We explain why the storage capacitor has become DRAM's hardest part and what each approach changes."
categories: [vlsi]
tags: [dram, memory, sk-hynix, samsung, iedm, 4f2, 3d-dram, floating-body, hbm, careers]
math: true
---

For fifty years a DRAM bit has been one transistor and one capacitor. The transistor has shrunk with every node; the capacitor, which must hold enough charge to be read reliably, has turned into a tall, narrow cylinder that is now the hardest structure in the chip to make. On Tuesday morning, 15 December, in the NAND and DRAM session of the IEEE International Electron Devices Meeting (IEDM) in San Francisco, the two largest DRAM makers are scheduled to present back-to-back papers that attack this problem from opposite directions. SK hynix will show a [4F² vertical-gate DRAM cell with no capacitor at all](https://www.vlsi.kr/en/skhynix-capacitorless-dram-en/), and Samsung will describe a [vertically stacked DRAM built in 16 tiers](https://www.vlsi.kr/en/samsung-vs-dram-en/). Here is what each company claims, the device physics behind it, and what it means for memory engineers.

<!--more-->

## What is being presented

Session 11 runs from 9:00 am to 12:50 pm Pacific time on 15 December (10:30 pm in India), according to the [IEDM 2026 programme](https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf). The two DRAM papers open it.

**Paper 11-1, SK hynix, 9:05 am.** Titled "Demonstration of 4F² Vertical Gate Capacitor-less DRAM with 170-s Retention Time at 85 °C", it describes a floating-body cell built in SK hynix's 4F² vertical-gate pillar. Based on the programme abstract, as reported by [vlsi.kr](https://www.vlsi.kr/en/skhynix-capacitorless-dram-en/) and [Newsfarm](https://newsfarm101.co.kr/en/archives/4550), the cell retains data for 170 seconds at 85 °C and 8,000 seconds at 25 °C, which the authors call record values. Three features are credited: an asymmetric double-gate structure, a thinner back-gate oxide, and an underlap junction designed to suppress gate-induced drain leakage (GIDL). The abstract also says the flow is fully compatible with SK hynix's conventional 1T-1C vertical-gate process, minus the step that forms the capacitor.

**Paper 11-2, Samsung, 9:30 am.** "Design Strategies for Vertically Stacked DRAM Toward the Next DRAM Generation" covers a fabricated 16-tier vertically stacked DRAM (VS-DRAM). It discusses three areas: the cell array (capacitor structure, word-line pads and a bit-line layout with shielding to cut coupling noise), a gate-all-around access transistor with a floating body, and "peri-on-cell" bonding, where the peripheral circuits are built on a separate wafer and bonded on top. Samsung says its fixes improve all four of the retention failure modes it studied, but the abstract gives no retention numbers.

These figures come from conference abstracts, not the full papers. Array-level data, yield and the test conditions behind "170 seconds" will only be clear once the talks are given and the papers are published.

## Why the capacitor became the problem

A DRAM cell stores a bit as charge on a capacitor $$C_s$$. To read it, the access transistor connects the capacitor to a bit line that has been precharged to half the supply, and the two share charge. The signal the sense amplifier sees is roughly

$$
\Delta V_{BL} = \frac{C_s}{C_s + C_{BL}} \left( V_{cell} - \frac{V_{DD}}{2} \right)
$$

where $$C_{BL}$$ is the bit-line capacitance, which is usually several times larger than $$C_s$$. If $$C_s$$ falls too far, $$\Delta V_{BL}$$ drops below what the sense amplifier can resolve against noise and offset. So $$C_s$$ cannot shrink in step with the cell footprint. Makers have kept it roughly constant by building capacitors that are very tall and thin, with high-k dielectrics. Micron's technology chief argued in October that DRAM density is now set mainly by how closely these capacitors can be packed, not by the cell layout around them, as [TrendForce reported](https://www.trendforce.com/news/2026/10/22/news-micron-reportedly-rules-out-4f%C2%B2-dram-scaling-backs-6f%C2%B2-and-3d-dram-in-next-gen-memory-roadmap/).

The charge also leaks away, through junction leakage, GIDL and subthreshold conduction in the access transistor. That is why DRAM must be refreshed. The common DDR timing guarantees data for 64 ms at normal temperature, served by a refresh command roughly every 7.8 µs, and server and low-power parts often use 32 ms ([Chang et al., HPCA 2014](https://arxiv.org/pdf/1712.07754)). Refresh costs energy and blocks banks from serving reads; the same study measured average slowdowns of 8.2 percent at 8 Gb rising to about 20 percent at 32 Gb for memory-heavy workloads.

## From 6F² to 4F²

Cell area is quoted in units of $$F^2$$, where $$F$$ is the minimum feature size. Today's DRAM uses a 6F² cell (3F by 2F), with a buried-channel transistor lying in the plane. A 4F² cell (2F by 2F) is possible only if the transistor stands up vertically, with the channel in a pillar and the gate wrapped around it. At the same $$F$$, the gain in cells per area is $$6/4 = 1.5$$.

SK hynix said at the [VLSI Symposium in June 2025](https://news.skhynix.com/en/sk-hynix-presents-future-dram-technology-roadmap-at-ieee-vlsi-2025/) that it would apply its 4F² vertical-gate platform at the 10 nm level and below, with wafer bonding to put the peripheral circuits under the cell array, and that 3D DRAM would be its other main pillar. Not everyone agrees: Micron says 4F² is not on its roadmap and it will extend 6F² before moving to 3D DRAM, according to the same [TrendForce report](https://www.trendforce.com/news/2026/10/22/news-micron-reportedly-rules-out-4f%C2%B2-dram-scaling-backs-6f%C2%B2-and-3d-dram-in-next-gen-memory-roadmap/).

<!--ad-->

## How a floating-body cell stores a bit

Removing the capacitor means storing the bit somewhere else. In a floating-body cell, the transistor's body is electrically isolated. Writing a "1" injects excess holes into the body of an n-channel device, for example by impact ionisation or band-to-band tunnelling near the drain. The extra positive charge forward-biases the body slightly and lowers the threshold voltage through the body effect, so a "1" cell conducts more current than a "0" cell at the same read bias. Reading is a current comparison, and it is non-destructive, unlike the charge sharing of a 1T-1C cell.

The idea is not new. Floating-body DRAM was studied heavily in the 2000s on silicon-on-insulator wafers, but it struggled with short retention, read and write disturb, and the high voltages needed to write quickly. The excess holes leak out mainly through the junctions, and GIDL is a major path, which is why SK hynix's underlap junction and asymmetric double gate matter: the back gate holds the stored holes in place, and the underlap moves the high-field region away from where they sit.

A retention time of 170 seconds at 85 °C is more than 2,000 times the 64 ms refresh window. The caution is that a product is limited by its weakest cells, deep in the statistical tail of millions of bits, not by a typical device. Write speed, write energy, disturb from neighbouring rows and endurance are the questions the full paper must answer.

## Samsung's route: stack the cells

Samsung's paper takes the other path: keep a capacitor, but turn the array on its side and stack it. In the layouts usually proposed for stacked DRAM, each tier holds a row of cells lying on their side, and a bit line runs vertically through the tiers, much as 3D NAND stacks word lines. The difficulty is that the access transistor in each tier has a floating body, exactly the feature SK hynix exploits, yet here it must behave as a clean switch with DRAM-grade leakage. That is why Samsung lists low threshold voltage, GIDL and floating-body effects as its retention constraints. Bonding the periphery on top keeps fast logic transistors out of the harsh thermal steps used for the memory array. Samsung already showed a 16 Gb 4F² chip with hybrid bonding at ISSCC in February, per a summary by [SemiHub](https://semihub.io/en/blog/cxmt-4f2-dram.html), so its IEDM paper is one step on a longer roadmap.

## Why it matters for AI hardware

High-bandwidth memory stacks are built from DRAM dies, so every gain in DRAM density and refresh energy flows into AI accelerators. In the same morning's system session, SK hynix and Georgia Tech's [paper 14-1](https://iedm26.mapyourshow.com/8_0/sessions/session-details.cfm?scheduleid=215) models oxide-semiconductor 3D DRAM in a 16-high HBM stack and reports up to 22 percent lower memory energy for small-batch LLM serving. That is a simulation, but it shows where the industry expects these cells to land. Our explainer on the [memory-led chip market](/industry/wsts-chip-market-forecast-memory-boom/) covers the demand side.

## The India angle

India does not make DRAM wafers. Micron's Sanand plant assembles and tests memory, and memory design, test and characterisation are significant activities in Indian engineering centres of global companies. New cell types bring new test algorithms, new failure models for retention and disturb, and new sense-amplifier and refresh-controller design. That work is done by design and product engineers, not in the fab.

## What it means for VLSI students and engineers

1. **Learn DRAM from the cell up.** Be able to derive the charge-sharing equation, explain why bit-line capacitance matters, and say why refresh exists. These are common memory-design interview questions.
2. **Understand leakage mechanisms.** Junction leakage, GIDL and subthreshold leakage decide retention in both 1T-1C and floating-body cells, and the same physics appears in SRAM standby power.
3. **Read retention claims carefully.** A cell's typical retention and an array's worst-case retention are different numbers, and temperature changes both sharply.
4. **Watch packaging.** Wafer bonding of periphery and array is common to both roadmaps, so knowledge of hybrid bonding and 3D integration is becoming part of memory design.

## Sources

- [IEEE IEDM 2026 technical programme (Session 11 schedule)](https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf) (November 2026, accessed 15 Dec 2026)
- [vlsi.kr: Capacitor-less 4F² DRAM at IEDM 2026, SK hynix's 170-s retention](https://www.vlsi.kr/en/skhynix-capacitorless-dram-en/) (26 Nov 2026)
- [vlsi.kr: Samsung vertically stacked DRAM design at IEDM 2026](https://www.vlsi.kr/en/samsung-vs-dram-en/) (accessed 15 Dec 2026)
- [Newsfarm: Samsung stacks 16 layers, SK hynix drops the capacitor](https://newsfarm101.co.kr/en/archives/4550) (14 Dec 2026)
- [IEDM 2026 session listing, paper 14-1 (SK hynix and Georgia Tech HBM STCO)](https://iedm26.mapyourshow.com/8_0/sessions/session-details.cfm?scheduleid=215) (accessed 15 Dec 2026)
- [SK hynix: Future DRAM technology roadmap at IEEE VLSI 2025](https://news.skhynix.com/en/sk-hynix-presents-future-dram-technology-roadmap-at-ieee-vlsi-2025/) (10 Jun 2025)
- [TrendForce: Micron reportedly rules out 4F² DRAM scaling](https://www.trendforce.com/news/2026/10/22/news-micron-reportedly-rules-out-4f%C2%B2-dram-scaling-backs-6f%C2%B2-and-3d-dram-in-next-gen-memory-roadmap/) (22 Oct 2026)
- [SemiHub: What 4F² is and how far Samsung and SK hynix have gone](https://semihub.io/en/blog/cxmt-4f2-dram.html) (accessed 15 Dec 2026)
- [Chang et al., Improving DRAM Performance by Parallelizing Refreshes with Accesses, HPCA 2014](https://arxiv.org/pdf/1712.07754)

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
