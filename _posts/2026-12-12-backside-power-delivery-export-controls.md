---
title: "Backside Power Goes on the Export List: What Washington's New Licence Rule Covers, and Why It Picked This Technology"
seo_title: "Backside Power Delivery and the New US Export Rule"
description: "From 15 December, the US will require a licence worldwide to export the design software and process know-how for chips that deliver power from the back of the wafer. We explain what backside power delivery is, why it makes the list, what the rule leaves out, and what it means for engineers in India."
categories: [industry]
tags: [export-controls, bis, backside-power-delivery, powervia, tsmc-a16, intel-18a, ir-drop, eda, quantum, india, careers]
math: true
---

Most export controls on chips aim at a product, such as a GPU above a performance threshold, or at a machine, such as a lithography scanner. The rule the US Commerce Department filed on 11 December aims at an idea about where the wires go. Its Bureau of Industry and Security (BIS) will require a licence, for every destination in the world, to export the [design software and the technology used to build chips with backside power delivery](https://www.federalregister.gov/d/2026-25447) (BSPD). The same interim final rule adds three quantum-related items: very large helium refrigerators, design software for chips that work at cryogenic temperatures, and ultra-stable optical cavities. BSPD is the one that touches mainstream chip design, because it is the next big change in how leading-edge logic chips are built. Intel and TSMC have both put it on their roadmaps, and it is close to volume production.

<!--more-->

## What the rule does

The rule, titled "Implementation of Certain Controls on Critical Quantum and Semiconductor Technologies", runs to 50 pages. It went on public inspection on 11 December and is [scheduled for publication on 15 December](https://www.federalregister.gov/d/2026-25447), when it takes effect. BIS issued it without first asking for comments, and comments are open for 60 days after publication. It creates four new export control classification numbers (ECCNs) and amends several existing ones.

| Item | New ECCN | What is controlled |
|---|---|---|
| BSPD design software | 3D007 | ECAD software specially designed to develop ICs with backside power delivery structures |
| BSPD technology | 3E005 | Technology, including process recipes, to develop or produce ICs or devices using BSPD |
| Helium refrigeration | 3A004 | Closed-loop systems giving at least 1,500 W of cooling at 4.5 K, and their specially designed parts |
| Cryogenic ECAD | 3D008 | ECAD software specially designed for CMOS ICs that operate at 4.5 K or colder |

The optical cavities are covered by amendments to existing laser and optical-material entries in Category 6.

A few details matter for chip companies. The [rule text](https://public-inspection.federalregister.gov/2026-25447.pdf) defines BSPD broadly, as architectures and techniques that move power delivery away from the front-side logic and signal wiring. The technology entry leaves out tool qualification and maintenance. Chips that have already been made with BSPD are not newly controlled, although exporters still have to classify them. Licence applications will be reviewed case by case. The only licence exceptions are for US government use and License Exception STA, which is limited to Country Group A:5, the closest US allies and partners. Sharing the technology with a foreign national inside a company counts as an export (a "deemed export"), but the rule exempts this unless the person's most recent citizenship or permanent residency is in Country Groups D:1 or D:5, which include China.

## What backside power delivery is, from first principles

Every transistor on a chip needs two things: signals, which carry information, and power, which keeps it switching. On a conventional chip, both arrive from the same side. The transistors sit at the bottom of the wafer's front surface, and above them sits a stack of ten to twenty metal layers. The thin lower layers carry local signals. The thick upper layers carry power down from the package bumps and also carry long signal routes.

That arrangement has two costs. The first is **IR drop**. Power has to come down through every layer of the stack, and each layer and via adds resistance. By Ohm's law, the voltage lost on the way is

$$
V_{drop} = I \cdot R_{grid}
$$

Suppose a busy block draws 1 A through a local grid resistance of 20 mΩ. It loses 20 mV. At a supply of 0.7 V that is nearly 3% of the voltage, and a transistor with less voltage switches more slowly. Designers have to cover that loss with a timing margin or a higher supply, and either choice costs performance or power. As wires shrink, their resistance rises, so the problem gets worse at every node. (Our [power grid planner](/learning/power-grid-planner/) lets you try this arithmetic on a real grid.)

The second cost is **congestion**. Power rails and the vias that feed them use up routing tracks in the lowest metal layers, where space is most valuable. Standard cells cannot be packed as tightly as they could be, because signal wires have to route around the power network.

BSPD separates the two. After the transistors and the front-side signal layers are built, the wafer is bonded face-down to a carrier wafer and the original silicon is thinned from the back until less than a micron is left, almost down to the transistors. A power network is then built on this new back surface and connected to the transistors through very small vias. Power arrives from below over short, thick wires; signals have the front-side stack to themselves.

There are two main ways to make the final connection. Intel's **PowerVia** brings backside vias up to the transistor level. In a 2023 test chip called Blue Sky Creek, Intel [reported](https://www.intel.com/content/www/us/en/newsroom/news/powervia-test-shows-industry-leading-performance.html) standard-cell utilisation above 90% across large parts of the die, more than 30% less platform voltage droop, and a 6% frequency gain. PowerVia is part of Intel's 18A process. TSMC's **Super Power Rail** on its A16 node goes further, contacting the transistor source and drain directly from the back. TSMC [targets](https://www.tsmc.com/english/dedicatedfoundry/technology/platform_HPC_tech_advancedTech) 8 to 10% more speed or 15 to 20% less power than N2P, and up to 1.10 times the density. At the 2026 VLSI Symposium, TSMC presented A16 as [qualified and heading for mass production in the fourth quarter of 2026](https://semiwiki.com/semiconductor-manufacturers/tsmc/370949-tsmc-a16-backside-power-at-vlsi-2026/).

<!--ad-->

## Why Washington picked this technology

The rule explains the choice in terms of capability. It says BSPD gives military and defence advantages through lower power loss, higher logic density and better transistor performance.

The rule does not explain the strategy behind the choice, so what follows is our reading. Earlier controls tried to keep China away from advanced chips and the tools to make them. BSPD is at an earlier stage: only a few companies have announced production processes, and the hard part is not one machine but a sequence of bonding, thinning, alignment and contact steps, plus design tools that understand the new structure. Controlling the know-how before it spreads is cheaper than trying to recall it later. The rule targets the software (3D007) and the process technology (3E005), not the chips, so it limits who can learn to design and build with BSPD without stopping the trade in finished products.

The rule is also unilateral. It applies worldwide and does not say it is based on an agreement with other countries. That fits the pattern of recent months. A [November rule pushed foundries to check who their customers are](/industry/tsmc-china-orders-16nm-foundry-rule/) for 16nm and below, and the [MATCH Act in the defence bill drafts](/industry/match-act-chipmaking-tool-servicing-ndaa/) would require a licence to service chipmaking tools in China.

## What the rule leaves open

There are three open questions. The first is how broad "specially designed" turns out to be. Mainstream place-and-route and extraction tools will need BSPD support to work with A16 or 18A at all. If a general EDA release includes BSPD features, its vendor will have to decide which parts fall under 3D007. The second is how the case-by-case licensing works in practice for multinational design teams that already share data across many countries. The third is whether allies such as Japan, South Korea and the Netherlands follow. Comments filed before the deadline in February 2027 may change the final text.

## The India angle

India has been in Country Group A:5 [since August 2018](https://eximguru.com/export-import-news/export-news/india-third-asian-nation-to-103557.aspx), so License Exception STA can be used for some transfers to India. But STA comes with conditions and paperwork, and it does not remove the licence requirement. Many of the world's leading-edge design teams have large groups in Bengaluru, Hyderabad and Noida. Some of them will soon work on blocks for A16 or 18A. Their compliance teams will now need to classify BSPD design flows and process data, and track who sees them, in the same way they already do for advanced computing items.

For India's own semiconductor plans, the short-term effect is small. The first Indian fab will work at mature nodes, where BSPD is not used. In the long term, the rule is a reminder that the most advanced process know-how is increasingly treated as a strategic asset.

## What it means for VLSI students and engineers

1. **Learn power integrity properly.** IR drop, electromigration and decoupling were once checked at the end of the flow. With backside power, the power network is designed alongside the cells, so engineers who understand PDN analysis will be in demand.
2. **Understand what changes in physical design.** With BSPD, standard cells can have different rail structures and pin access, and signal routing gets more room. This changes how placement and timing closure work, and interviewers for advanced-node roles have started asking about it.
3. **Read export rules as an engineer.** Knowing what ECCN 3D007 or 3E005 covers, and what "technology" means in export law, is now part of working at the leading edge. Engineers who can explain a rule to a compliance team are valuable.

## Sources

- [Federal Register: Implementation of Certain Controls on Critical Quantum and Semiconductor Technologies (document 2026-25447, public inspection)](https://www.federalregister.gov/d/2026-25447) (filed 11 Dec 2026, scheduled for publication 15 Dec 2026)
- [Rule text, public inspection PDF](https://public-inspection.federalregister.gov/2026-25447.pdf) (11 Dec 2026)
- [Reuters via WKZO: US to impose export licensing requirement on some quantum, semiconductor technology](https://wkzo.com/2026/12/11/us-to-impose-export-licensing-requirement-on-some-quantum-semiconductor-technology/) (11 Dec 2026)
- [Converge Digest: U.S. imposes worldwide export controls on four quantum and chip bottlenecks](https://convergedigest.com/us-imposes-worldwide-export-controls-quantum-semiconductor-bottlenecks/) (11 Dec 2026)
- [Intel: PowerVia test shows industry-leading performance](https://www.intel.com/content/www/us/en/newsroom/news/powervia-test-shows-industry-leading-performance.html) (5 Jun 2023)
- [TSMC: Advanced technology for HPC and mobile (A16 and Super Power Rail)](https://www.tsmc.com/english/dedicatedfoundry/technology/platform_HPC_tech_advancedTech) (accessed 12 Dec 2026)
- [SemiWiki: TSMC A16 backside power at VLSI 2026](https://semiwiki.com/semiconductor-manufacturers/tsmc/370949-tsmc-a16-backside-power-at-vlsi-2026/) (10 Jul 2026)
- [Eximguru: India becomes third Asian nation to get STA-1 status](https://eximguru.com/export-import-news/export-news/india-third-asian-nation-to-103557.aspx) (4 Aug 2018)

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
