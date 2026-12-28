---
title: "Five Record Years in a Row: What SEMI's New Equipment Forecast Says About Where Fabs Are Spending"
seo_title: "SEMI Equipment Forecast 2026 to 2028 Explained"
description: "SEMI now expects chipmaking equipment sales of $182 billion in 2026 and $279 billion in 2028, well above its July outlook. We break down which tools are driving it (DRAM for HBM, gate-all-around logic, and test), why test is growing fastest, and what it means for India."
categories: [industry]
tags: [semi, semiconductor-equipment, wafer-fab-equipment, market-forecast, hbm, dram, test, gate-all-around, india, careers]
math: true
---

Chip sales figures tell you what the industry earned. Equipment spending tells you what it expects to earn, because a fab buys its tools two or three years before the chips they make are sold. That is why the forecast SEMI presented at SEMICON Japan in Tokyo this week deserves a close read. The industry association now expects worldwide sales of chipmaking equipment to reach [a record $182 billion in 2026](https://www.semi.org/en/semi-press-release/global-semiconductor-equipment-sales-projected-to-reach-a-record-of-279-billion-dollars-in-2028-semi-reports), up 35.1% on 2025, and to keep climbing to $240 billion in 2027 and $279 billion in 2028. If that holds, it will be five record years in a row. The more telling detail is not the headline number but where the money is going: memory fabs, the most advanced logic lines, and, growing fastest of all, the machines that test chips.

<!--more-->

## What SEMI forecast

SEMI's year-end forecast combines input from the largest toolmakers with its own shipment statistics and its database of fab projects. The figures cover new equipment sold by original manufacturers, split into wafer fab equipment (WFE, the tools that process wafers), test equipment, and assembly and packaging (A&P) tools.

| Segment | 2026 forecast | Growth on 2025 | 2028 forecast |
|---|---|---|---|
| Total equipment | $182.0B | +35.1% | $279.0B |
| Wafer fab equipment | $156.7B | +34.1% | $239.6B |
| of which foundry and logic | $80.4B | +22.6% | $123.4B |
| of which DRAM | $46.1B | +65.0% | $78.8B |
| of which NAND | $16.6B | +56.3% | $20.8B |
| Test | $17.7B | +50.8% | $27.9B |
| Assembly and packaging | $7.7B | +25.8% | $11.2B |

*Source: [SEMI, December 2026](https://www.semi.org/en/semi-press-release/global-semiconductor-equipment-sales-projected-to-reach-a-record-of-279-billion-dollars-in-2028-semi-reports).*

By region, SEMI expects China to remain the largest buyer through 2028, followed by Taiwan, where spending goes into leading-edge capacity for AI and high-performance computing, and Korea, where it goes into advanced memory including HBM. The release does not give dollar figures by region.

## How much the outlook has moved

The size of the revision is the real story. In [its mid-year forecast in July](https://www.semi.org/en/semi-press-release/global-semiconductor-equipment-sales-forecast-to-reach-a-record-229-billion-dollars-in-2028-semi-reports), SEMI expected $165.9 billion for 2026 and $229.5 billion for 2028. Five months later it has added about $16 billion to this year and almost $50 billion to 2028. Test equipment for 2026 went from $15.3 billion to $17.7 billion, and A&P from $6.7 billion to $7.7 billion, with A&P growth now put at 25.8% rather than 9.6%.

The quarterly data explain why. SEMI reported on 3 December that equipment billings reached [$48.84 billion in the third quarter](https://www.semi.org/en/semi-press-release/global-semiconductor-equipment-billings-increased-45-percent-year-over-year-in-q3-2026-semi-reports), up 45% on a year earlier and the third record quarter in a row. Spending has been running well ahead of the summer outlook.

## Why DRAM tools are growing fastest

Memory is where AI changes the arithmetic most directly. An AI accelerator is surrounded by stacks of high-bandwidth memory (HBM), and HBM is expensive in silicon terms. At Hot Chips in August, a Micron design fellow said HBM needs [about three times the wafer area of DDR5](https://www.tomshardware.com/tech-industry/semiconductors/micron-says-the-silicon-gap-between-hbm-and-ddr5-is-widening-with-every-generation) for the same capacity, and that the gap is not shrinking with newer generations.

The reason is in the die itself. HBM reaches its bandwidth by running many banks in parallel: an HBM4 die has 256 banks against 32 on a DDR5 die. Each bank needs its own data paths and power delivery, and the die also carries the through-silicon vias (TSVs) that connect it to the dies above and below. All of that takes area that stores no bits. So when memory makers shift output towards HBM, they need more wafers, and more wafer-processing tools, just to ship the same number of bits. That is why SEMI expects DRAM equipment to grow 65% this year, faster than any other part of the fab. We looked at the demand side of this in our piece on [the WSTS memory forecast](/industry/wsts-chip-market-forecast-memory-boom/).

<!--ad-->

## Why logic still takes the largest share

Foundry and logic tools remain the biggest category at $80.4 billion. SEMI ties this to migration to 2nm gate-all-around (GAA) transistors and progress towards 1.4nm.

A GAA transistor is not just a smaller FinFET. Instead of one vertical fin, the channel is a stack of thin horizontal silicon sheets with the gate wrapped around all four sides of each one. To build it, the fab grows alternating layers of silicon and silicon-germanium by epitaxy, patterns them, forms insulating inner spacers, and then selectively etches away the silicon-germanium to release the sheets before the gate metal fills the gaps. Each of those steps needs deposition, etch and metrology tools, and the tolerances are measured in fractions of a nanometre. More process steps per wafer means more tools per thousand wafers of capacity, even before a fab adds any capacity.

## Why test is the surprise

Test equipment is forecast to grow 50.8% this year, faster than WFE. That is unusual, and it has an engineering explanation.

Consider an HBM stack of $$n$$ DRAM dies. If each die is good with probability $$y$$, and the dies are stacked without being tested first, the chance that the whole stack works is

$$
Y_{stack} = y^{n}
$$

With $$y = 0.99$$ and a 12-high stack, $$Y_{stack} = 0.99^{12} \approx 0.886$$, so more than one stack in nine is scrap. Raise $$y$$ to 0.999 through better testing and screening and the stack yield rises to about 0.988. The same logic applies one level up: an accelerator package that combines a large logic die with several HBM stacks fails if any part fails, and it is far more costly to throw away than any single die. So manufacturers test more thoroughly at the wafer level to find known good die, test again after stacking, and add burn-in and system-level test for the largest AI chips. Each of those steps takes tester time, and large AI dies need long test programs. SEMI itself points to more complex AI packaging and reliability screening as drivers of back-end spending.

## Where the money is landing

The third-quarter billings show the regional shift behind the totals. China was still the largest market at $16.95 billion, but it grew only 16% from a year earlier. Korea rose 96% to $9.92 billion, North America 122% to $4.68 billion, and Europe 153% to $1.32 billion, [according to SEMI's figures](https://thestar.com.my/business/business-news/2026/12/04/global-semiconductor-equipment-billings-surge-45-to-record-us4884bil-in-3q). By our arithmetic from those numbers, China's share of global billings fell from roughly 43% in the third quarter of 2025 to about 35% this year. China is still buying heavily, but the rest of the world is now buying faster.

## A note of caution

Forecasts of this kind come largely from the toolmakers themselves, and they move with the cycle. This one was revised up by more than a fifth for 2028 in five months, and it could be revised down as quickly if AI spending slows or memory makers decide they have added enough capacity. Export rules are another variable: the US measures we discussed in [our piece on the MATCH Act](/industry/match-act-chipmaking-tool-servicing-ndaa/) could reshape how much equipment China can buy and service. The forecast is best read as a picture of current plans, not a guarantee.

## The India angle

India does not appear among the regions SEMI names, which is a reminder of how early its fab programme still is. But the forecast matters to India in three ways.

First, a supply squeeze. When toolmakers are building for five record years, delivery slots and installation engineers are in demand everywhere. India's first fab, Tata Electronics' project at Dholera, has to compete for both. That is part of why Electronics and IT Minister Ashwini Vaishnaw spent this week in Japan meeting suppliers. He [asked Dai Nippon Printing](https://www.socialnews.xyz/2026/12/10/ashwini-vaishnaw-urges-japanese-firms-to-explore-manufacturing-more-products-in-india/) to consider making photomasks in India and invited vacuum-equipment maker ULVAC to manufacture there, while [Screen Holdings and Tokyo Electron](https://www.socialnews.xyz/2026/12/08/indias-1st-semiconductor-fab-gets-backing-from-global-equipment-makers-ashwini-vaishnaw/) have said they are supporting the Dholera project.

Second, the back end. India's nearest-term strength is in assembly and test, and the fastest-growing equipment segment in SEMI's forecast is test. Indian OSAT plants are already adding specialised capacity; CG Semi, for example, is [adding power and analog test platforms](https://www.prnewswire.com/news-releases/cyient-semiconductors-and-cg-semi-take-made-in-india-silicon-global-302960637.html) at Sanand for Cyient Semiconductors' chips.

Third, the opportunity for local suppliers. Equipment is built from precision parts, vacuum components, gas-handling systems and software. A larger global tool market creates room for Indian firms that can meet the quality bar.

## What it means for VLSI students and engineers

1. **Design for test is a growth skill.** Scan, BIST, memory repair and test-time reduction all matter more when test equipment is the fastest-growing segment. If you are choosing between front-end specialisations, DFT deserves a serious look.
2. **Learn yield arithmetic.** The $$y^{n}$$ calculation above is the simplest version of how engineers think about chiplets and stacked memory. Interviewers for packaging, test and product engineering roles like to ask it.
3. **Understand GAA process flow.** Physical-design and device engineers at 2nm and below need to know how nanosheets are built, because it shows up in design rules, parasitics and variability.
4. **Equipment and process roles are expanding.** Toolmakers need applications, field-service and software engineers, and as Indian fabs come up these jobs will grow alongside design roles.

## Sources

- [SEMI: Global semiconductor equipment sales projected to reach a record of $279 billion in 2028](https://www.semi.org/en/semi-press-release/global-semiconductor-equipment-sales-projected-to-reach-a-record-of-279-billion-dollars-in-2028-semi-reports) (9 Dec 2026)
- [SEMI: Global semiconductor equipment sales forecast to reach a record $229 billion in 2028 (mid-year forecast)](https://www.semi.org/en/semi-press-release/global-semiconductor-equipment-sales-forecast-to-reach-a-record-229-billion-dollars-in-2028-semi-reports) (14 Jul 2026)
- [SEMI: Global semiconductor equipment billings increased 45% year over year in Q3 2026](https://www.semi.org/en/semi-press-release/global-semiconductor-equipment-billings-increased-45-percent-year-over-year-in-q3-2026-semi-reports) (3 Dec 2026)
- [The Star: Global semiconductor equipment billings surge 45% to record in 3Q (regional figures from SEMI)](https://thestar.com.my/business/business-news/2026/12/04/global-semiconductor-equipment-billings-surge-45-to-record-us4884bil-in-3q) (4 Dec 2026)
- [Tom's Hardware: Micron says the silicon gap between HBM and DDR5 is widening](https://www.tomshardware.com/tech-industry/semiconductors/micron-says-the-silicon-gap-between-hbm-and-ddr5-is-widening-with-every-generation) (25 Aug 2026)
- [IANS via Social News XYZ: Ashwini Vaishnaw urges Japanese firms to explore manufacturing more products in India](https://www.socialnews.xyz/2026/12/10/ashwini-vaishnaw-urges-japanese-firms-to-explore-manufacturing-more-products-in-india/) (10 Dec 2026)
- [IANS via Social News XYZ: India's first semiconductor fab gets backing from global equipment makers](https://www.socialnews.xyz/2026/12/08/indias-1st-semiconductor-fab-gets-backing-from-global-equipment-makers-ashwini-vaishnaw/) (8 Dec 2026)
- [PR Newswire: Cyient Semiconductors and CG Semi take made-in-India silicon global](https://www.prnewswire.com/news-releases/cyient-semiconductors-and-cg-semi-take-made-in-india-silicon-global-302960637.html) (8 Dec 2026)

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
