---
title: "Why a $45 Billion Flash Memory Fab in New York Fell Through"
seo_title: "Why Solidigm Dropped Its New York NAND Fab"
description: "SK hynix's Solidigm has dropped its planned NAND fabs at Marcy, New York, after US licences for tools bound for its Dalian plant in China did not arrive. We explain the link between the two sites, how 3D NAND is made, and what the episode teaches engineers about how fabs really get built."
categories: [industry]
tags: [nand, flash-memory, solidigm, sk-hynix, export-controls, fabs, memory, india, careers]
math: true
---

Plans for a new chip factory usually make the news when they are announced. This week one made the news when it was cancelled. Solidigm, the US-based flash memory company owned by South Korea's SK hynix, has dropped a plan to build two NAND flash fabs at Marcy in upstate New York, a project first sized at about $45 billion. The decision was [reported by Reuters on 4 December](https://www.koreatimes.co.kr/business/20261204/sk-hynix-drops-45-billion-plus-new-york-chip-factory-sources-say), citing people familiar with it, and a spokesperson for New York Governor Kathy Hochul confirmed it. The reason is unusual: the American fab depended on a licence to send American tools to a Chinese one. This piece explains how those two sites became linked, how a NAND fab works, and what the episode says about the forces that decide where chips get made.

<!--more-->

## What happened

According to the Reuters report, Solidigm had planned two plants at Marcy, with total spending that could have reached about $100 billion over time. The company had made the project conditional on Washington approving shipments of US-made chipmaking equipment to SK hynix's NAND plant in Dalian, China. Expanding Dalian was expected to help pay for the New York fabs. Reuters had reported that condition in October, and in November that the approval was delayed. On 4 December a source said the extra licences had still not been granted. One source also pointed to a slowing NAND market.

Solidigm's own statement was brief: it is "exploring options" for a NAND fab at possible sites around the world, and no decision on a specific course has been made. The governor's spokesperson said the state was disappointed, respected the decision, and blamed the federal administration for not clearing a path for the investment. The US Commerce Department did not immediately comment.

So the facts that are confirmed are narrow: the Marcy plan is off, and a global site search continues. The link to the Dalian licences comes from Reuters' sources, and it is consistent with what the company had been reported to want since October.

## How a Chinese fab ended up funding an American one

Dalian has an unusual history. It was Intel's NAND plant until SK hynix bought Intel's flash business in two stages: the SSD business and the Dalian fab [changed hands in 2021, and the NAND intellectual property and staff followed in March 2025](https://www.tomshardware.com/pc-components/ssds/intel-and-sk-hynix-close-nand-business-deal-intel-gets-usd1-9-billion-sk-hynix-gets-ip-and-employees). Solidigm is the company that came out of that deal.

Until the end of 2025, foreign-owned fabs in China such as Dalian could receive US-origin tools under a standing permission called Validated End-User (VEU) status. In a [Federal Register rule published on 2 September 2025](https://www.govinfo.gov/content/pkg/FR-2025-09-02/html/2025-16735.htm), the Commerce Department removed Intel Semiconductor (Dalian), Samsung China Semiconductor and SK hynix Semiconductor (China) from the VEU list, effective 31 December 2025. From then on, each shipment of controlled US equipment needed its own licence. The rule itself estimated it would generate about 1,000 extra licence applications a year.

That matters because Dalian was in the middle of growing. [Blocks and Files reported in August](https://www.blocksandfiles.com/flash/2026/08/12/sk-hynix-expanding-solidigm-dalian-nand-plant/5286679) that a second Dalian building, started in 2022 and paused during a memory downturn, was finished in the first half of 2026, with tool installation due to start in November and wafer output in the first half of 2027. At full scale it was to reach about 50,000 wafers a month, half of the first plant's roughly 100,000. SK hynix described the site as using mature floating-gate NAND in the 100-layer class, with its most advanced 375-layer charge-trap NAND kept in Cheongju, Korea.

A mature fab with paid-off cleanrooms is a cash machine, and filling an empty building is far cheaper than building a new one. That is why the Dalian expansion and the New York plan were tied together in the company's thinking.

<!--ad-->

## How 3D NAND works, from first principles

A NAND flash cell is a transistor with an extra layer that can hold electric charge. Charge stored there shifts the transistor's threshold voltage, $$V_T$$. To read the cell, the chip applies a reference voltage and checks whether the transistor conducts. To store more than one bit, the chip places $$V_T$$ in one of several narrow bands. With $$n$$ bits per cell, the number of bands is

$$
L = 2^{n}
$$

so single-level cells (SLC) need 2 levels, TLC needs 8 and QLC needs 16. The usable threshold window does not grow with $$n$$, so each extra bit squeezes the spacing between levels. For an illustrative window $$W$$, the spacing is about

$$
\Delta V_T \approx \frac{W}{2^{n}-1}
$$

Going from TLC to QLC therefore cuts the margin between levels from $$W/7$$ to $$W/15$$, roughly in half. That is why QLC needs slower, more careful programming (the chip applies small voltage steps and verifies after each one), stronger error correction, and closer attention to retention and endurance.

There are two ways to hold the charge. In a **floating-gate** cell, the charge sits on an isolated conductor, the approach Intel used for its 3D NAND and the one SK hynix says Dalian still runs. In a **charge-trap** cell, it sits in traps inside a silicon-nitride layer, the approach most of the industry has moved to.

**Why "3D"?** Once planar cells shrank to the point where only a handful of electrons separated one level from the next, makers stopped shrinking sideways and began stacking. A 3D NAND chip builds a tall pile of alternating layers, then etches deep, narrow holes straight down through all of them and lines each hole with the storage and channel films. Each hole becomes a vertical string of cells. Bits per chip area scale roughly as

$$
\text{bit density} \propto N_{\text{layers}} \times n_{\text{bits/cell}}
$$

for a given cell pitch. That is the whole race in one line: more layers, more bits per cell, or both.

This is also why a NAND fab is so tool-hungry. Depositing hundreds of film layers and etching holes many times deeper than they are wide is some of the hardest work in a fab, and much of the deposition and etch equipment comes from American suppliers. Without licences, a China-based NAND plant cannot add capacity with that equipment, which is exactly the lever export policy pulls.

## Why it matters

The case shows three forces that can stop a fab, acting together.

**Policy can cut both ways.** The United States wants more memory made at home and has been pressing Korean memory makers to build there. The same government also wants to limit advanced manufacturing in China. Here the second goal blocked the first, at least as Solidigm framed it.

**The memory cycle is ruthless.** In a [19 November outlook](https://www.trendforce.com/presscenter/news/20261119-13314.html), TrendForce said NAND supply and demand would swing into oversupply in 2027, with global bit supply growing 25 to 30 per cent as QLC and higher layer counts spread, while Chinese cloud providers cut enterprise SSD orders by more than US demand rose. A company facing that outlook has little reason to commit tens of billions to new cleanrooms in a hurry.

**Fabs need someone to pay for them.** A fab announcement is a plan, not a factory. Funding, licences, customers and the market all have to line up at the same time, and any one of them can undo it.

## The India angle

India does not yet make memory wafers, but memory is already its most advanced chip activity. Micron's assembly and test plant at Sanand is [shipping DRAM and NAND products](https://theblunttimes.in/gujarat-emerges-as-semiconductor-hub-four-chip-plants-begin-production/78535/), and a [PIB explainer updated on 6 December](https://www.pib.gov.in/PressNoteDetails.aspx?NoteId=160020&ModuleId=3&reg=19&lang=4) says five of the 12 approved manufacturing units are now in commercial production.

The Solidigm story carries two lessons for Indian planners. First, a supply chain that depends on one country's tools inherits that country's politics. India's Semicon 2.0 programme, with an outlay of ₹1,27,500 crore according to the same PIB note, lists machines and materials as one of its six pillars, which is the right instinct even if equipment self-reliance is a long road. Second, memory is the most cyclical part of the industry. Any future Indian memory fab would need patient funding that can ride out a downturn, because the market will not wait.

## What it means for VLSI students and engineers

1. **Memory is a deep and stable career track.** Device physics, cell reliability, peripheral circuits such as sense amplifiers and charge pumps, and NAND controller design are specialist skills, and the problems get harder with every added layer and every extra bit per cell.
2. **Error correction is part of the product.** QLC only works because of strong ECC, usually LDPC codes, running in the SSD controller. Digital designers who understand coding theory and can build it in hardware are valuable.
3. **Process and equipment knowledge travels.** High-aspect-ratio etch, thin-film deposition and metrology are the bottlenecks of 3D NAND, and the same skills apply to 3D DRAM and advanced logic.
4. **Learn to read policy.** Export rules now shape where fabs are built and which tools they receive. Engineers who can read a Federal Register notice and understand what it changes are better placed to judge which projects, and which jobs, are real.

We will follow Solidigm's site search, and the status of the Dalian licences, on our [News page](/news/).

## Sources

- [Reuters via The Korea Times: SK hynix drops $45 billion-plus New York chip factory, sources say](https://www.koreatimes.co.kr/business/20261204/sk-hynix-drops-45-billion-plus-new-york-chip-factory-sources-say) (4 Dec 2026)
- [Federal Register: Revocation of Validated End-User authorizations in the People's Republic of China](https://www.govinfo.gov/content/pkg/FR-2025-09-02/html/2025-16735.htm) (2 Sep 2025)
- [Tom's Hardware: Intel and SK hynix close NAND business deal](https://www.tomshardware.com/pc-components/ssds/intel-and-sk-hynix-close-nand-business-deal-intel-gets-usd1-9-billion-sk-hynix-gets-ip-and-employees) (28 Mar 2025)
- [Blocks and Files: SK hynix expanding Solidigm Dalian NAND plant](https://www.blocksandfiles.com/flash/2026/08/12/sk-hynix-expanding-solidigm-dalian-nand-plant/5286679) (12 Aug 2026)
- [TrendForce: NAND Flash prices set to decline in 2027 as Chinese CSP order cuts outweigh North American demand growth](https://www.trendforce.com/presscenter/news/20261119-13314.html) (19 Nov 2026)
- [The Blunt Times: Gujarat emerges as semiconductor hub, four chip plants begin production](https://theblunttimes.in/gujarat-emerges-as-semiconductor-hub-four-chip-plants-begin-production/78535/) (5 Dec 2026)
- [PIB: India Building Semiconductor Future](https://www.pib.gov.in/PressNoteDetails.aspx?NoteId=160020&ModuleId=3&reg=19&lang=4) (17 Sep 2026, updated 6 Dec 2026)

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
