---
title: "Two 2nm Bets on One State: What Samsung's Taylor Expansion and TSMC's Texas Fab Mean"
seo_title: "Samsung Taylor and TSMC Texas 2nm Fabs Explained"
description: "On 17 December Samsung raised its Texas plan to $133 billion with three more 2nm-class fabs in Taylor, and TSMC confirmed a 2nm fab in Brazos County. We explain what the fabs will make, why HBM base dies now need a logic process, and what it means for India and for chip engineers."
categories: [industry]
tags: [samsung, tsmc, foundry, 2nm, gaa, hbm, hbm4, base-die, advanced-packaging, texas, usa, india, careers]
---

On 17 December, two of the world's three leading-edge foundries put new 2nm capacity in the same American state. Samsung said it will [raise its Texas investment to $133 billion](https://semiconductor.samsung.com/sas/local-news/samsung-electronics-to-expand-advanced-semiconductor-manufacturing-investment-in-texas-to-us133-billion/), up from a little over $37 billion, and add three fabs to its Taylor site. The same day, TSMC told the US Securities and Exchange Commission that it will [build a 2nm fab in Brazos County, Texas](https://www.sec.gov/Archives/edgar/data/1046179/000104617926000878/a20261217.htm), its third US manufacturing site. The headline numbers are large, but the more interesting detail is in Samsung's product list: the new Taylor fabs are meant to make not only processors but also the logic base dies that sit at the bottom of high-bandwidth memory (HBM) stacks. This article explains what was announced, why a memory product now needs a leading-edge logic fab, and what to watch from India.

<!--more-->

## What was announced

Samsung's statement, issued through its US subsidiary Samsung Austin Semiconductor, sets out the plan in two parts. About $75 billion goes to three additional fabs in Taylor that will produce logic at 2nm and below, "including base dies for advanced HBM" and chips for advanced packaging. The remainder funds infrastructure for projects already under way, including process upgrades at the older Austin site. With the three additions, Taylor would host five fabs. Samsung gave dates only for the first two: fab 1 is operating, with mass production targeted for 2027, and fab 2 is under construction with production targeted for 2030. It gave no construction or production dates for the three new ones.

The [Korea Times](https://www.koreatimes.co.kr/business/companies/20261217/samsung-to-add-3-more-fabs-in-texas-investment-increases-to-133-bil) notes that all five Taylor fabs are foundry (logic) fabs, not memory fabs. The only publicly named Taylor customer so far is Tesla, under a contract of about $16.5 billion signed in July 2025 that runs to 2033, [as Tom's Hardware summarises](https://www.tomshardware.com/tech-industry/semiconductors/samsung-expands-taylor-texas-site-to-five-fabs-in-up-to-usd133-billion-plan-adds-2nm-and-below-logic-hbm-base-dies-and-packaging-support). Samsung named no new customers for the added capacity. Korean press reports that GPU makers have already reserved fab 2's base-die output are unconfirmed, and we do not treat them as fact.

TSMC's filing is shorter. It describes a 2nm fab with estimated capital spending of about $22.6 billion and more than 2,000 professional jobs, and says TSMC has started buying land and has ordered custom equipment and long-lead facility parts. It does not give a production date. Earlier state filings reported by [Data Center Dynamics](https://datacenterdynamics.com/en/news/tsmc-files-application-for-proposed-2nm-chip-fab-in-brazos-county-texas) described a 3,232-acre parcel and at least one 2nm fab, but those were applications, not commitments.

## Why it matters

Three things stand out.

First, **Texas becomes a 2nm cluster.** If both companies meet their plans, the state will have leading-edge logic from two different foundries, near Samsung's existing Austin fab and the chip design centres around it. Clusters matter because fabs depend on a local supply of gases, chemicals, equipment service engineers and trained technicians. Samsung says some of its Korean suppliers are already moving operations to the US.

Second, **the memory boom is pulling logic capacity with it.** Demand for AI memory is extraordinary. Micron's results, released on the same day, showed [quarterly revenue of $63.61 billion](https://www.sec.gov/Archives/edgar/data/0000723125/000072312526000042/a2027q1ex991-pressrelease.htm), against $13.64 billion a year earlier. Samsung chose to answer US pressure with logic fabs rather than memory fabs, and the Korea Times reads this partly as a way to avoid adding to fears of memory oversupply. Yet by naming HBM base dies, Samsung ties the new logic capacity directly to memory demand.

Third, **policy timing.** The announcement came a day before a summit between the South Korean and US presidents, while Washington is pressing for tariffs on chip imports. The Korea Times also points out that the US advanced manufacturing investment tax credit for fab projects is due to expire at the end of this year, and that industry groups want it extended. These factors explain the timing; they do not change the engineering.

<!--ad-->

## Technical background: why an HBM base die needs a logic fab

An HBM stack is a tower of DRAM dies joined by through-silicon vias (TSVs), sitting on a **base die**, sometimes called the logic die. The DRAM dies store bits. The base die does everything else: it holds the physical-layer (PHY) circuits that talk to the processor across a silicon interposer, buffers and routes data between the processor and each DRAM layer, and carries test and repair logic.

For earlier generations, memory makers built the base die on their own DRAM processes. DRAM processes are tuned for dense capacitors and low leakage, not for fast, dense logic, but the base die's job was modest enough. HBM4 changed the load. The [JEDEC HBM4 standard (JESD270-4)](https://www.businesswire.com/news/home/20250416843598/en), published in April 2025, doubles the interface to 2,048 bits and 32 channels per stack, with up to 8 Gb/s per pin and up to 2 TB/s per stack. Twice as many high-speed lanes means much more PHY and control logic in the same footprint, and a tighter power budget for it. That pushes the base die towards a logic process. According to Tom's Hardware, Samsung makes its HBM4 and HBM4E base dies on its 4nm logic node today and expects a 2nm base die for HBM5.

A logic base die also opens a design door. Once the base die is made on a foundry logic process, a customer can ask for some of its own logic to be placed there, for example compression, near-memory processing or a custom interface. This is what the industry calls custom HBM, and it is why Samsung's statement stresses the "integration of logic and memory".

The 2nm node itself uses gate-all-around (GAA) transistors, where the gate wraps fully around stacked horizontal silicon nanosheets instead of covering three sides of a vertical fin as in a FinFET. Wrapping the channel on all sides gives the gate better control, which lowers leakage at short gate lengths and lets designers trade sheet width for drive current. Samsung was the first to put GAA into production, [starting 3nm output in June 2022](https://news.samsung.com/global/samsung-begins-chip-production-using-3nm-process-technology-with-gaa-architecture) with a nanosheet design it calls MBCFET. Being first has not yet translated into a large external customer base, which is why customer wins for Taylor are the number to watch.

## The India angle

India is not building at 2nm, and should not be judged by that yardstick. Its first commercial fab, Tata Electronics' 300 mm plant at Dholera with Taiwan's PSMC, is in advanced construction and is aimed at mature nodes; at SEMICON India this month Tata announced partnerships including a front-end collaboration to prepare for [making Nexperia MOSFETs there](https://newsable.asianetnews.com/india/tata-electronics-accelerates-dholera-semiconductor-fab-development-articleshow-tbem83i). India's assembly and test projects, such as Micron's Sanand plant, mostly handle legacy and flip-chip packages today, with 2.5D packaging, the kind HBM needs, [a goal for around 2030](https://www.eetimes.com/indias-osat-atmp-build-out-from-legacy-packages-to-2-5d/).

The lesson from Texas for India is about clustering rather than node. Samsung's statement lists suppliers relocating, a vocational training scheme for electricians, welders and pipefitters, and university programmes. Dholera's plans for a vendor park and a shared cleanroom follow the same logic. A fab succeeds when the ecosystem around it arrives on time.

## What it means for VLSI students and engineers

1. **Memory interfaces are logic design.** HBM base dies are now complex digital and mixed-signal chips: wide PHYs, TSV arrays, clocking, built-in self-test and repair. Skills in high-speed I/O, DFT and memory BIST map directly onto this work.
2. **Learn GAA-era physical design.** Nanosheet processes change standard-cell architectures and routing rules, and the nodes that follow add backside power delivery. Engineers who understand how the device changes the library will be in demand.
3. **Watch the co-design trend.** Custom HBM means system architects, memory designers and foundry engineers working on one product. Engineers who can speak across that boundary are rare.
4. **Treat timelines as plans.** Samsung's fab 2 date of 2030 and TSMC's missing production date are a reminder that fab announcements describe intent. Track equipment move-in and customer tape-outs, not the size of the headline number.

## Sources

- [Samsung Austin Semiconductor: Samsung to expand Texas investment to US$133 billion](https://semiconductor.samsung.com/sas/local-news/samsung-electronics-to-expand-advanced-semiconductor-manufacturing-investment-in-texas-to-us133-billion/) (17 Dec 2026)
- [TSMC: Form 6-K on new Texas fab](https://www.sec.gov/Archives/edgar/data/1046179/000104617926000878/a20261217.htm) (17 Dec 2026)
- [Korea Times: Samsung to add 3 more fabs in Texas](https://www.koreatimes.co.kr/business/companies/20261217/samsung-to-add-3-more-fabs-in-texas-investment-increases-to-133-bil) (17 Dec 2026)
- [Tom's Hardware: Samsung expands Taylor site to five fabs](https://www.tomshardware.com/tech-industry/semiconductors/samsung-expands-taylor-texas-site-to-five-fabs-in-up-to-usd133-billion-plan-adds-2nm-and-below-logic-hbm-base-dies-and-packaging-support) (17 Dec 2026)
- [Micron: Results for the first quarter of fiscal 2027 (Form 8-K)](https://www.sec.gov/Archives/edgar/data/0000723125/000072312526000042/a2027q1ex991-pressrelease.htm) (17 Dec 2026)
- [Data Center Dynamics: TSMC files application for proposed 2nm fab in Brazos County](https://datacenterdynamics.com/en/news/tsmc-files-application-for-proposed-2nm-chip-fab-in-brazos-county-texas) (24 Nov 2026)
- [JEDEC: JESD270-4 HBM4 standard released (Business Wire)](https://www.businesswire.com/news/home/20250416843598/en) (16 Apr 2025)
- [Samsung: Chip production begins on 3nm GAA process](https://news.samsung.com/global/samsung-begins-chip-production-using-3nm-process-technology-with-gaa-architecture) (30 Jun 2022)
- [Asianet Newsable (ANI): Tata Electronics accelerates Dholera fab development](https://newsable.asianetnews.com/india/tata-electronics-accelerates-dholera-semiconductor-fab-development-articleshow-tbem83i) (3 Dec 2026)
- [EE Times: India's OSAT build-out, from legacy packages to 2.5D](https://www.eetimes.com/indias-osat-atmp-build-out-from-legacy-packages-to-2-5d/) (2026)

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
