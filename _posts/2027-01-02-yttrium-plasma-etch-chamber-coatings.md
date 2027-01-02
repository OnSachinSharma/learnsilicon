---
title: "Thinner Than a Sheet of Card: The Yttrium Coating That Chipmaking Leans On"
seo_title: "Yttrium in Chipmaking: Why Etch Chambers Need It"
description: "A new US chip export law is arriving, and China has promised to respond. One pressure point is already being felt: yttrium, the metal that protects plasma etch chambers. We explain the chemistry, work out how little of it a chamber needs, and show why it is so hard to replace."
categories: [industry]
tags: [plasma-etch, yttrium, rare-earths, export-controls, semiconductor-equipment, process-technology, semiconductor-manufacturing, china, india, careers]
math: true
---

A new US chip export law is due to take effect today, without the President's signature. China has promised to answer it. Chip plants have a quiet worry about what comes next. Inside the machines that carve circuits into silicon, the walls wear a thin white coat made from yttrium. China controls nearly all of the supply, and deliveries have been falling for months.

<!--more-->

## What happened

The Export Controls Modernization Act passed the US Senate and House without a single vote against it in December. President Trump said he would neither sign nor veto it. A US bill left unsigned for ten days, not counting Sundays, becomes law by itself. By [the account of one of its backers](https://www.forth.news/lists/ussen-warren/Cia9LQff6tz9fyhEFb4pC), that moment is midnight in Washington at the start of 2 January, or 10:30 am in India. Some reports give the date as 1 January.

We covered the law's [limits on AI chips](/industry/us-chip-export-bill-thresholds-tpp-dram-bandwidth/) and its [rules on servicing tools](/industry/match-act-chipmaking-tool-servicing-ndaa/) earlier. Today's question is what China might do next. Its foreign ministry has spoken of ["resolute countermeasures"](https://thecompanychronicle.com/story/us-chip-export-law-takes-effect-without-trump-signature-january-1-2027), but no specific step has been announced.

China already has two sets of rare earth controls:

| Chinese controls | What they cover | Status |
|---|---|---|
| April 2025 | Seven rare earths, including yttrium | [In force, never paused](https://www.thomsonreuters.com/en-us/help/onesource-global-trade/regulatory-insights/2026/november-9th/china-extends-rare-earth-export-controls-2027) |
| October 2025 | Five more rare earths, and some foreign goods containing Chinese rare earths | Paused to 10 January 2027 |

The two governments have [extended their wider trade truce to 10 July](https://www.spglobal.com/energy/en/news-research/latest-news/metals/122426-us-china-extend-their-trade-truce-by-six-months-suspending-rare-earth-restrictions). That suggests the October set will stay paused. However, a trade journal noted that [the formal notice had not yet appeared](https://rawmaterials.net/rare-earths-many-open-questions-heading-into-the-new-year/), and we have not found one either.

The October set matters to chipmakers because one clause names them. Requests linked to [logic chips at 14 nm or below, or memory with 256 or more layers](https://cset.georgetown.edu/wp-content/uploads/t0656_china_rare_earth_controls_2025_61_EN.pdf), would be judged case by case. But yttrium does not depend on that date. It is already controlled.

## First, what is plasma etching?

Building a chip means adding thin layers and then cutting patterns into them. The cutting step is called **etching**.

Modern etching uses a **plasma**, a gas with so much energy that its molecules break into reactive pieces and charged particles called ions. To cut silicon or glass-like silicon dioxide, engineers often choose a gas that contains fluorine, such as CF₄. Two things then happen together:

1. Fluorine atoms react with the silicon and form silicon tetrafluoride, SiF₄.
2. Ions strike the surface from above and help the reaction along.

SiF₄ [boils at −86 °C](https://winter.group.shef.ac.uk/webelements/compounds/silicon/silicon_tetrafluoride.html), so at any normal temperature it is a gas. It floats away and a pump removes it. That is the trick of etching: turn a solid into a gas, only where you want to.

There is one problem. The plasma cannot tell the wafer from the walls.

## Why the walls need a coat

If a chamber wall is made of quartz, which is also silicon dioxide, fluorine eats it just as it eats the wafer. If the wall is a ceramic such as alumina (aluminium oxide), the result is better, but not perfect. Fluorine turns its surface into aluminium fluoride. This stays solid, yet ions can knock it loose.

Loose material is a serious matter. A speck far too small to see can block a contact or short two wires, and that chip is lost.

Yttria, or yttrium oxide (Y₂O₃), behaves better. Its surface turns into a skin containing yttrium and fluorine that [does not evaporate and shields what lies below](https://www.nature.com/articles/s41598-024-57697-5.pdf).

<figure class="fig">
<a href="/assets/img/posts/yttria-chamber-wall.svg" title="Open the figure full size"><img src="/assets/img/posts/yttria-chamber-wall.svg" width="560" height="362" alt="Three wall materials under fluorine plasma. Quartz forms SiF4, which boils at minus 86 degrees C and leaves as gas. Alumina forms an AlF3 skin, boiling point 1,275 C, which ions knock off fairly easily. Yttria forms a YF3 skin, boiling point 2,230 C, which stays and shields the wall."></a>
<figcaption>What fluorine does to three wall materials. The real skin on yttria also contains oxygen. Our drawing, with boiling points from WebElements.</figcaption>
</figure>

A chamber wall never gets near 1,275 °C, so boiling points only give a feel. What counts is how tightly each skin holds on when ions hit it. One measure is the energy needed to turn the solid straight into vapour. It is [about 481 kJ/mol for yttrium fluoride and 301 for aluminium fluoride](https://mdpi.com/2079-4991/8/11/936/html). The yttrium skin is much harder to remove.

## How big is the difference?

A [2024 study led by Ho Jin Ma](https://pmc.ncbi.nlm.nih.gov/articles/PMC10961325) put samples in a harsh fluorine plasma for an hour. Sapphire, a pure crystal form of alumina, lost more than 1,000 nm. A ceramic made of 90 percent yttria and 10 percent of an yttrium-aluminium oxide lost only 96 to 138 nm, depending on the gas mix.

Now imagine a coating 100 µm thick, which is thinner than most business cards. Take 100 nm per hour as a round figure:

$$
t = \frac{100\ \mu\text{m}}{0.1\ \mu\text{m per hour}} = 1000\ \text{hours}
$$

At the sapphire rate, the same thickness would be gone in under 100 hours. Real chamber walls usually face gentler conditions than these test samples, so do not read either number as a service life. The ratio is the lesson: roughly ten times longer before the part wears through.

<!--ad-->

## A little goes a long way

How much yttria does one chamber need? Let us estimate. Suppose the coated parts add up to half a square metre, with the same 100 µm coat. Yttria weighs about 5 grams per cubic centimetre.

$$
0.5\ \text{m}^2 \times 100\ \mu\text{m} = 50\ \text{cm}^3
$$

$$
50\ \text{cm}^3 \times 5\ \text{g/cm}^3 = 250\ \text{g}
$$

That is about the weight of a large cup of tea. The area and thickness are our own assumptions, and spraying a coating wastes some powder, so the true figure will be higher. Still, one tonne could go into thousands of chambers.

The world uses [about 7,800 tonnes of yttrium oxide a year](https://www.spglobal.com/content/dam/spglobal/global-assets/en/special-reports/critical-mineral-market-reports/Market%20Report%20-%20Y%20-%20Oct26.pdf), mostly for things like exhaust sensors, glass and jet engine coatings. Chip tools are a small customer competing with larger ones. And the same report says China holds about 98 percent of the capacity to separate yttrium from other rare earths.

## The squeeze is already visible

Yttrium was hard to get well before this law:

- In the eight months before the April 2025 controls, China sent 333 tonnes of yttrium to the US. In the following eight months it sent [17 tonnes](https://csis.org/analysis/rare-earth-export-restrictions-one-year-later).
- In September 2026, China's yttrium oxide exports to Japan were [4 tonnes, against 51 tonnes](https://www.malaymail.com/news/world/2026/10/21/japan-says-rare-earth-yttrium-supplies-have-stalled-amid-china-export-controls/240086) a year earlier. An official at Japan's industry ministry described a supply crunch.
- Lam Research, a major maker of etch tools, [tells investors](https://www.sec.gov/Archives/edgar/data/0000707549/000070754926000037/lrcx-20260628.htm) that China is the main source of some rare earths it needs, and that controls could delay or block its suppliers. It does not single out yttrium in the passage we read.

We have found no report of a chip plant stopping for lack of yttria. Parts last for a while, and stocks help. The risk is slower: spare parts arrive late, and chambers wait.

## Why not use something else?

Three routes are open, and each has a catch.

**Yttrium fluoride.** In a [2017 comparison in production chambers](https://pmc.ncbi.nlm.nih.gov/articles/PMC5535249), yttrium oxide coatings cracked while yttrium fluoride stayed smooth and shed fewer particles. But it still needs yttrium.

**Mixtures.** The 2024 study found that a half-and-half blend of yttria with the yttrium-aluminium oxide resisted plasma better than pure yttria. It uses less yttrium, but not none.

**Older materials.** Alumina and quartz are easy to buy. They wear faster, which means more part changes and more risk of particles.

Any change also has to be proved. A chip plant must show that a new wall material does not alter the etch or add defects, and it must do so for each process.

## The India angle

India has a small foothold here. IREL's plant at Aluva in Kerala is [one of the few outside China](https://www.spglobal.com/content/dam/spglobal/global-assets/en/special-reports/critical-mineral-market-reports/Market%20Report%20-%20Y%20-%20Oct26.pdf) that can separate yttrium oxide. The harder part is ore. Xenotime, a mineral rich in yttrium, is found in river sands in Chhattisgarh and Jharkhand, but the government reported [a stockpile of only about 107 tonnes](https://cdnbbsr.s3waas.gov.in/s35b8e4fd39d9786228649a8a8bec4e008/uploads/2023/12/202312262139211219.pdf) of xenotime-bearing concentrate in 2023.

India's ₹7,280 crore rare earth scheme, which [picked four firms in November](https://www.businesstoday.in/india/story/govt-moves-to-curb-dependence-on-china-for-rare-earth-magnets-picks-four-firms-to-unearth-domestic-potential-568721-2026-11-20), is for magnets. Yttrium coatings are a different product. When the Dholera fab starts up, it will need coated spare parts for as long as it runs. Cleaning and recoating chamber parts is a business that could grow near Indian fabs, and it does not require a mine.

## What it means for students and engineers

1. **Learn etching as chemistry.** Ask one question of any material: is its fluoride or chloride a gas? If yes, it etches easily. If no, it can protect. This is why copper, whose chlorides do not evaporate easily, is patterned by filling trenches and polishing.
2. **Yield starts at the walls.** Defects often come from the machine and not from the design. Chamber condition is daily work for process engineers.
3. **Materials skills count.** Ceramics, coatings and surface analysis are real work in fabs and tool companies.

**Try it yourself.** A 150 µm coat wears at 0.05 µm per hour. How long until half of it is gone? Half is 75 µm, and 75 ÷ 0.05 gives 1,500 hours, or about nine weeks of non-stop use.

The next date to watch is 10 January. If China publishes a notice extending the pause, the October rules stay asleep. Yttrium will still need a licence either way.

## Sources

- [Senator Elizabeth Warren's office, via Forth: when the Act becomes law](https://www.forth.news/lists/ussen-warren/Cia9LQff6tz9fyhEFb4pC) (Jan 2027)
- [The Company Chronicle: the law and China's response](https://thecompanychronicle.com/story/us-chip-export-law-takes-effect-without-trump-signature-january-1-2027) (1 Jan 2027)
- [Thomson Reuters: China's paused and active rare earth controls](https://www.thomsonreuters.com/en-us/help/onesource-global-trade/regulatory-insights/2026/november-9th/china-extends-rare-earth-export-controls-2027) (9 Nov 2026)
- [S&P Global: trade truce extended to July](https://www.spglobal.com/energy/en/news-research/latest-news/metals/122426-us-china-extend-their-trade-truce-by-six-months-suspending-rare-earth-restrictions) (24 Dec 2026)
- [RawMaterials.net: open questions for the new year](https://rawmaterials.net/rare-earths-many-open-questions-heading-into-the-new-year/) (accessed 2 Jan 2027)
- [CSET, Georgetown University: translation of China's Notice 61 of 2025](https://cset.georgetown.edu/wp-content/uploads/t0656_china_rare_earth_controls_2025_61_EN.pdf) (9 Oct 2025)
- [Ma and others, Scientific Reports: plasma resistance of yttria composites](https://pmc.ncbi.nlm.nih.gov/articles/PMC10961325) (2024)
- [Wang, Lin and Xu, Nanomaterials: etching of yttrium fluoride films](https://mdpi.com/2079-4991/8/11/936/html) (14 Nov 2018)
- [Lin and others, Nanomaterials: Y₂O₃ and YF₃ coatings in production chambers](https://pmc.ncbi.nlm.nih.gov/articles/PMC5535249) (2017)
- WebElements: [SiF₄](https://winter.group.shef.ac.uk/webelements/compounds/silicon/silicon_tetrafluoride.html), [AlF₃](https://winter.group.shef.ac.uk/webelements/compounds/aluminium/aluminium_trifluoride.html) and [YF₃](https://winter.group.shef.ac.uk/webelements/compounds/yttrium/yttrium_trifluoride.html) boiling points (accessed 2 Jan 2027)
- [S&P Global: yttrium market report](https://www.spglobal.com/content/dam/spglobal/global-assets/en/special-reports/critical-mineral-market-reports/Market%20Report%20-%20Y%20-%20Oct26.pdf) (Oct 2026)
- [CSIS: rare earth restrictions one year later](https://csis.org/analysis/rare-earth-export-restrictions-one-year-later) (2026)
- [AFP via Malay Mail: yttrium supplies to Japan](https://www.malaymail.com/news/world/2026/10/21/japan-says-rare-earth-yttrium-supplies-have-stalled-amid-china-export-controls/240086) (21 Oct 2026)
- [Lam Research: annual report, Form 10-K](https://www.sec.gov/Archives/edgar/data/0000707549/000070754926000037/lrcx-20260628.htm) (fiscal year to 28 Jun 2026)
- [Department of Atomic Energy: Lok Sabha reply 1788](https://cdnbbsr.s3waas.gov.in/s35b8e4fd39d9786228649a8a8bec4e008/uploads/2023/12/202312262139211219.pdf) (13 Dec 2023)
- [Business Today: four firms picked for the magnet scheme](https://www.businesstoday.in/india/story/govt-moves-to-curb-dependence-on-china-for-rare-earth-magnets-picks-four-firms-to-unearth-domestic-potential-568721-2026-11-20) (20 Nov 2026)

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
