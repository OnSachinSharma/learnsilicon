---
title: "Stacking Memory in America: Why Micron Is Spending $25 Billion on HBM Packaging in New York"
seo_title: "Micron HBM Packaging Plant in Marcy, New York"
description: "Micron will build its first US high-bandwidth memory packaging plant at Marcy, New York, with a pilot line in 2028 and volume output in 2031. We explain what HBM assembly involves, why packaging has become the bottleneck, and what it means for India's assembly and test plants."
categories: [industry]
tags: [micron, hbm, hbm4, advanced-packaging, tsv, hybrid-bonding, dram, wolfspeed, new-york, usa, india, osat, careers]
---

For most of the chip industry's history, packaging was the cheap, unglamorous step at the end of the line: cut the wafer, put each die in a plastic body, test it and ship it. High-bandwidth memory (HBM) has turned that around. On 17 December, Micron said it will spend [$25 billion on an advanced packaging plant in Marcy, New York](https://investors.micron.com/news/press-release/2026/Micron-to-Invest-25-Billion-in-Marcy-New-York-for-its-First-U-S--Advanced-Packaging-Site-for-High-Bandwidth-Memory/default.aspx), its first site in the United States built to assemble HBM. All of that money goes to the steps that come after the wafer is made. This article sets out what was announced, explains why stacking memory dies is now hard enough to justify that money, and looks at what it means for India, where Micron already runs a large assembly and test plant.

<!--more-->

## What Micron announced

The plant will sit on greenfield land at the Marcy Nanocenter in Oneida County, in New York's Mohawk Valley, with about 300,000 square feet of cleanroom for packaging research and high-volume manufacturing. Micron says HBM production there will start in 2031. To avoid waiting five years for a building, it will begin packaging R&D and a low-volume pilot line in 2028 inside cleanroom space it is leasing from Wolfspeed, the silicon carbide maker that already runs a fab at Marcy.

The Wolfspeed arrangement is wider than a lease. Micron will take a $200 million equity stake in Wolfspeed, and the two will jointly develop silicon carbide and gallium nitride materials and devices, in deals Micron values at $600 million in total.

The [New York governor's office](https://www.governor.ny.gov/news/micron-doubles-down-new-york-governor-hochul-announces-micron-establish-25-billion) says the state will provide up to $1.2 billion in performance-based Green CHIPS tax credits tied to 3,000 direct jobs, up to $200 million for local infrastructure, and half of a $150 million community fund. Micron also expects to claim the 35 percent federal advanced manufacturing investment credit. Marcy lies east of Clay, near Syracuse, where Micron plans a memory fab complex of up to $100 billion. Micron describes the pair as a cluster that takes in raw wafers and ships packaged products, all within 60 miles.

The release does not say which HBM generation Marcy will build, or which fabs will supply the DRAM wafers. Those details matter, and we come back to them below.

## Why it matters

**The plan has moved.** In mid-2025, Micron said its US HBM assembly would be added at its Manassas, Virginia plant, [as Tom's Hardware reported at the time](https://www.tomshardware.com/pc-components/dram/micron-details-new-u-s-fab-projects-idaho-fab-1-comes-online-in-2h-2027-new-york-fabs-come-later-hbm-assembly-in-the-u-s). Manassas now has a different job. A day before the Marcy news, Apple and Micron said Apple had committed about [$8.5 billion to buy LPDDR5X made at Manassas](https://www.apple.com/newsroom/2026/12/micron-and-apple-expand-partnership-with-american-made-memory/) from 2028, for use with Apple's own modems. Marcy's announcement lists Manassas simply as an "expanded and modernized fab". In short, Virginia becomes a low-power DRAM fab and HBM packaging gets a purpose-built home in New York.

**Marcy gets a second chance.** Earlier this month, SK hynix's flash arm Solidigm dropped its plan for NAND fabs at the same Marcy site, [Reuters reported](https://www.koreatimes.co.kr/business/20261204/sk-hynix-drops-45-billion-plus-new-york-chip-factory-sources-say). We [covered that decision](/industry/solidigm-new-york-nand-fab-dropped/) at the time. Micron's project fills part of the gap, though with packaging rather than wafer fabrication.

**Memory makers can afford it.** Micron's results for the quarter to 3 December showed [revenue of $63.61 billion](https://www.sec.gov/Archives/edgar/data/0000723125/000072312526000042/a2027q1ex991-pressrelease.htm), more than four and a half times the same quarter a year earlier, driven by data centre demand. Capacity decisions made in a boom are long bets, and 2031 is several product generations away. That is a reason to read the date as a plan, not a promise.

<!--ad-->

## Technical background: what "packaging" means for HBM

A conventional DRAM chip talks to a processor over a narrow bus that runs across a circuit board. HBM takes the opposite approach. It stacks many DRAM dies vertically, connects them with thousands of vertical copper wires called through-silicon vias (TSVs), and places the whole stack next to the processor on a silicon interposer, so that the interface can be very wide but very short. The [JEDEC HBM4 standard](https://www.businesswire.com/news/home/20250416843598/en) uses a 2,048-bit interface per stack. Micron's own HBM4, in volume production since March, is a 12-high, 36 GB stack that it rates at [more than 2.8 TB/s](https://micron.gcs-web.com/node/50236).

Building one of these stacks is a sequence of demanding steps, and each one is "packaging":

1. **TSV formation and thinning.** Holes are etched into each DRAM wafer and filled with copper. The wafer is then ground from the back until the vias are exposed. According to [Semiconductor Engineering](https://semiengineering.com/hbm4-sticks-with-microbumps-postponing-hybrid-bonding/), memory dies for stacking are now about 30 to 50 µm thick, thinner than a human hair.
2. **Bumping and bonding.** Tiny solder bumps, called microbumps, are formed on each die, and the dies are stacked and joined one on top of another. Two methods dominate: mass reflow with a moulded underfill, and thermocompression bonding with a non-conductive film. Both must align thousands of bumps on thin, fragile dies without warping them.
3. **The height budget.** JEDEC limits the stack to 775 µm, relaxed from 720 µm to make room for 16-high stacks. A quick check shows why that is tight. Sixteen dies at 40 µm already use 640 µm, before you add the base die, the bond layers between every die and the mould on top. Every extra layer forces thinner dies and thinner joints.
4. **Test.** One bad die can ruin a whole stack, so each die must be proven good before it is stacked, and the finished stack must be tested again. Probing pads that will later be bonded, without scratching them, is a hard problem in its own right.

The next step is **hybrid bonding**, which removes the solder bumps and joins copper pads directly to copper pads with an oxide layer between. It allows a much finer pitch and a thinner stack, but needs extremely flat, clean surfaces. Semiconductor Engineering reports that HBM4 has stayed with microbumps and that hybrid bonding is expected to become necessary around HBM5, at the end of the decade. Researchers are also trying to remove TSVs altogether, as in the [IntMOSAIC stacking work shown at IEDM](/vlsi/tsv-free-memory-stacking-intmosaic-iedm-2026/) this month. A plant opening in 2031 will very likely be designed around hybrid bonding. This is an inference from the industry's roadmap; Micron has not said so.

Together, these steps explain why packaging is a bottleneck. Packaging yield multiplies across every die in the stack, and a 12- or 16-high stack contains a dozen or more expensive DRAM dies, so a single bonding defect wastes far more silicon than it would in an ordinary package. The equipment is specialised, and output is limited by bonding throughput, not by wafer starts. That is why HBM packaging needs its own cleanrooms, and why Micron is already building an [HBM packaging plant in Singapore](https://www.edb.gov.sg/en/news-and-insights/press-release/micron-breaks-ground-on-7billion-hbm-facility-in-singapore), scheduled to begin operations in 2026.

## The India angle

India's link to this story runs through Sanand. Micron's assembly, test, marking and packaging plant in Gujarat [began commercial production in February](https://www.pmindia.gov.in/en/news_updates/pm-inaugurates-micron-technologys-semiconductor-assembly-test-and-packaging-atmp-facility-in-sanandgujarat/), making DRAM and NAND products for data centres and mobile devices. It is a conventional memory assembly plant, not an HBM line, and nothing in Micron's announcement changes that.

The lesson is about where value in packaging is heading. Micron's plants now form a spectrum: conventional assembly in Sanand, HBM in Singapore and, from 2031, in New York. For India, the practical next steps are 2.5D packaging and interposer assembly, which Indian assembly plants [aim to reach around 2030](https://www.eetimes.com/indias-osat-atmp-build-out-from-legacy-packages-to-2-5d/), and building the TSV, thinning and fine-pitch bonding skills that HBM needs. Indian engineers working at Sanand today on memory test and reliability are already doing part of the HBM job: known-good-die testing is test engineering at its most demanding.

## What it means for VLSI students and engineers

1. **Packaging is now a design discipline.** HBM forces co-design of the die, TSVs, thermal path and interposer. Courses in 3D integration, signal and power integrity, and thermal modelling are no longer niche.
2. **Test skills travel well.** Known-good-die strategy, built-in self-test and repair for memory arrays, and stack-level test are central to HBM yield. A DFT engineer who understands memory BIST and repair can move into this field quickly.
3. **Learn the bonding physics.** Warpage, thermal expansion mismatch and the trade-off between microbumps and hybrid bonding come up in packaging interviews. A basic grasp of materials goes a long way.
4. **Read timelines carefully.** Marcy's pilot line is two years out and volume output five. Watch the pilot line start in 2028, and whether the plant names an HBM generation, before treating 2031 as settled.

## Sources

- [Micron: Micron to invest $25 billion in Marcy, New York, for its first US advanced packaging site for high-bandwidth memory](https://investors.micron.com/news/press-release/2026/Micron-to-Invest-25-Billion-in-Marcy-New-York-for-its-First-U-S--Advanced-Packaging-Site-for-High-Bandwidth-Memory/default.aspx) (17 Dec 2026)
- [Office of the Governor of New York: Micron to establish $25 billion advanced packaging facility in Oneida County](https://www.governor.ny.gov/news/micron-doubles-down-new-york-governor-hochul-announces-micron-establish-25-billion) (17 Dec 2026)
- [Apple Newsroom: Micron and Apple expand partnership with American-made memory](https://www.apple.com/newsroom/2026/12/micron-and-apple-expand-partnership-with-american-made-memory/) (16 Dec 2026)
- [Micron: Results for the first quarter of fiscal 2027 (Form 8-K)](https://www.sec.gov/Archives/edgar/data/0000723125/000072312526000042/a2027q1ex991-pressrelease.htm) (17 Dec 2026)
- [Reuters via The Korea Times: SK hynix drops New York chip factory plan](https://www.koreatimes.co.kr/business/20261204/sk-hynix-drops-45-billion-plus-new-york-chip-factory-sources-say) (4 Dec 2026)
- [Micron: HBM4 in high-volume production for NVIDIA Vera Rubin](https://micron.gcs-web.com/node/50236) (16 Mar 2026)
- [PM India: PM inaugurates Micron's ATMP facility in Sanand, Gujarat](https://www.pmindia.gov.in/en/news_updates/pm-inaugurates-micron-technologys-semiconductor-assembly-test-and-packaging-atmp-facility-in-sanandgujarat/) (28 Feb 2026)
- [Semiconductor Engineering: HBM4 sticks with microbumps, postponing hybrid bonding](https://semiengineering.com/hbm4-sticks-with-microbumps-postponing-hybrid-bonding/) (13 Jan 2026)
- [Singapore EDB: Micron breaks ground on HBM facility in Singapore](https://www.edb.gov.sg/en/news-and-insights/press-release/micron-breaks-ground-on-7billion-hbm-facility-in-singapore) (8 Jan 2025)
- [Tom's Hardware: Micron details new US fab projects and HBM assembly in the US](https://www.tomshardware.com/pc-components/dram/micron-details-new-u-s-fab-projects-idaho-fab-1-comes-online-in-2h-2027-new-york-fabs-come-later-hbm-assembly-in-the-u-s) (1 Jul 2025)
- [JEDEC: JESD270-4 HBM4 standard released (Business Wire)](https://www.businesswire.com/news/home/20250416843598/en) (16 Apr 2025)
- [EE Times: India's OSAT build-out, from legacy packages to 2.5D](https://www.eetimes.com/indias-osat-atmp-build-out-from-legacy-packages-to-2-5d/) (2026)

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
