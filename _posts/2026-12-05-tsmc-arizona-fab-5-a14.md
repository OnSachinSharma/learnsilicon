---
title: "TSMC Breaks Ground on Arizona Fab 5: What Was Actually Committed, and What a 1.4nm-Class Fab Takes"
description: "TSMC started work on its fifth Arizona fab and a 900-acre South Campus on 4 December, while the White House and TSMC quoted different investment totals. We separate the confirmed facts from the claims, explain what A14 means at the transistor level, and look at what it means for India's chip engineers."
categories: [industry]
tags: [tsmc, arizona, a14, foundry, advanced-packaging, gaa, india, careers]
math: true
---

On Friday in north Phoenix, TSMC broke ground on the fifth chip fab of its Arizona site and dedicated a new South Campus beside it. The ceremony drew the US President, the Commerce Secretary and the chief executives of AMD, Qualcomm and Broadcom, along with Apple's Tim Cook. It also produced two different headline numbers for how much TSMC is spending in the United States. For engineers, the money matters less than what the site will make: TSMC says Arizona will run its 4nm, 3nm and 2nm processes and, later, its 1.4nm-class A14 technology. This piece separates what TSMC confirmed from what was said on stage, and explains what building a leading-edge fab actually involves.

<!--more-->

## What happened on 4 December

TSMC's [own release](https://pr.tsmc.com/english/news/3358) states the confirmed facts. The company held a groundbreaking for "Phase 5" of its Arizona expansion and dedicated the master plan for a South Campus. The North and South Campuses together now cover about 2,000 acres. TSMC repeated that it will make chips on its N4, N3 and N2 processes in Arizona and that A14 is planned there too, with advanced packaging on site. Over the multi-year build it expects more than 40,000 construction jobs, more than 18,000 people working on site, and over 20,000 indirect jobs.

The release does not give a dollar figure. It calls the programme a multi-hundred-billion-dollar effort and the largest foreign direct investment in US history.

## Two numbers for one investment

This is where reports split, so it is worth being precise.

- **The figure TSMC has published is $265 billion.** It took shape in stages. In March 2025 TSMC added $100 billion to an earlier $65 billion plan, and on [16 July 2026](https://www.nist.gov/news-events/news/2026/07/trump-administration-secures-additional-100-billion-us-semiconductor) it announced a further $100 billion for four more fabs and more advanced packaging plants, bringing the total to $265 billion across 12 fab and packaging facilities.
- **On stage, a $365 billion figure was used.** C.C. Wei, TSMC's chairman and chief executive, said he was there to announce "another $100 billion". President Trump then described the total as $365 billion. [AZ Big Media](https://azbigmedia.com/business/tsmc-boosts-arizona-investment-to-365-billion-as-trump-visits/) reported the higher total as Wei's.
- **TSMC says the total has not changed.** A TSMC spokesperson [told KTAR News](https://ktar.com/arizona-politics-news/trump-tsmc-fab-5-groundbreaking) the figure remains $265 billion, and other [coverage of the event](https://usnewsamerica.com/trump-breaks-ground-on-tsmcs-fifth-arizona-chip-plant-as-the-company-holds-its-investment-at-265-billion/) reported that the company was not adding to the July commitment. Commerce Secretary Howard Lutnick also used $265 billion.

Our reading is that the $100 billion Wei mentioned is the July tranche, now being turned into construction. Until TSMC publishes a new number, $265 billion is the figure to cite. The South Campus is new land, though, and TSMC has said that how fast it builds depends on customer demand.

<!--ad-->

## Why it matters

A few years ago, the most advanced logic chips were made almost entirely in Taiwan. In April 2025 TSMC [said](https://www.tomshardware.com/tech-industry/tsmc-to-build-30-percent-of-its-2nm-and-more-advanced-chips-in-the-u-s-to-speed-up-fab-21-build-out) that once the build-out is finished, about 30% of its 2nm-and-beyond capacity would sit in Arizona. Taiwan would still make most of it, but a large share of the world's best transistors would come from a second region.

Progress so far, according to [TSMC's Arizona page](https://www.tsmc.com/static/abouttsmcaz/index.htm):

| Fab | Process | Status |
| --- | --- | --- |
| Fab 1 | N4 | High-volume production since Q4 2024 |
| Fab 2 | N3 | Structure complete; volume production targeted for 2H 2027 |
| Fab 3 | N2 and A16 | Ground broken April 2025; volume production targeted by end of decade |
| Fab 4 + first packaging plant | Not stated | Construction began early 2026 |
| Fab 5 | Not stated by TSMC | Ground broken 4 December 2026 |

Speaking at the event, President Trump said Fab 5 would make 1.4nm chips. TSMC's release says only that A14 is planned for Arizona, without naming a fab. The table also shows the real pace of this work. Fab 3 broke ground in April 2025 and is aimed at volume output "by the end of the decade". A groundbreaking is the start of a four-to-five-year process, not a production date.

Packaging may matter as much as the wafers. AI accelerators are now limited as much by advanced packaging, which joins logic dies and high-bandwidth memory on an interposer, as by wafer supply. If packaging is done in Arizona too, a US customer could, for the first time, go from bare wafer to finished accelerator without shipping parts back to Asia.

## The technical background: what "A14" means

Node names stopped describing physical sizes years ago. "1.4nm" does not mean any feature on the chip is 1.4 nanometres long. It is a label for a generation that packs more transistors into a given area and switches them more efficiently than the one before.

TSMC [introduced A14](https://pr.tsmc.com/english/news/3228) in April 2025 and gave these targets against N2:

- up to 15% higher speed at the same power, or
- up to 30% lower power at the same speed, and
- more than 20% higher logic density.

Production was planned for 2028. TSMC also said its NanoFlex standard-cell approach, which lets designers mix short and tall cells in one block, will become "NanoFlex Pro" on A14.

Where does a 30% power saving come from? For digital logic, switching power follows a simple relation:

$$
P_{dyn} = \alpha \, C \, V_{DD}^{2} \, f
$$

Here $$\alpha$$ is how often a node toggles, $$C$$ is the capacitance being charged, $$V_{DD}$$ is the supply voltage and $$f$$ is the clock frequency. A new node helps in two ways. Smaller devices and shorter wires reduce $$C$$. More importantly, a transistor with better gate control can reach the same speed at a lower $$V_{DD}$$, and because voltage is squared, small voltage drops matter a lot. Running at 90% of the old supply alone cuts switching power by about 19%.

Better gate control is the reason the industry moved to gate-all-around (GAA) nanosheet transistors at 2nm. In a FinFET the gate wraps three sides of a vertical fin. In a nanosheet device, thin horizontal silicon sheets are stacked and the gate surrounds each one completely, so it controls the channel better, leaks less when off, and can be tuned by changing the sheet width. A14 is a later generation of this approach, and A16, planned for Fab 3, adds backside power delivery, which moves the power network beneath the transistors so signal wiring on the front has more room.

None of this is cheap to make. Leading-edge fabs rely on EUV lithography, cleanrooms with very tight vibration and particle limits, and ultra-pure water and chemical supply. Tom's Hardware [estimated](https://www.tomshardware.com/tech-industry/tsmc-commits-another-100-billion-to-arizona-for-at-least-four-more-2nm-fabs) that one 2nm-class fab module of about 20,000 wafer starts per month costs $25-35 billion. That is the publication's estimate, not a TSMC figure, but it explains why $100 billion buys roughly four fabs rather than dozens.

## The India angle

India's first commercial fab sits at a very different point on this map, and that is deliberate. The Tata Electronics fab at Dholera, built with Taiwan's PSMC, was [approved in February 2024](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2010132) at ₹91,000 crore for 50,000 wafer starts per month, starting at 28nm and aimed at compute, power management and automotive chips. Mature nodes cover a large share of real demand, and they are where a new fab can learn yield, process control and supply-chain discipline before going further.

The leading edge still matters to India through design. Large global chip companies run big engineering centres in India, and their designs are built in fabs like TSMC's. In February the electronics minister [launched a 2nm chip](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2224990&reg=3&lang=1) at a Qualcomm event in Bengaluru, and the government says students at 315 universities now use industry EDA tools. A chip designed in Bengaluru and made in Phoenix will become more common, not less.

## What it means for VLSI students and engineers

1. **Learn how nodes really differ.** Know what changes from FinFET to nanosheet to backside power: cell heights, track counts, parasitics, and how they affect timing closure and IR drop. Interviewers increasingly ask about these.
2. **Expect designs to be built at more than one site.** As the same process runs in Taiwan and Arizona, foundries and customers will care about matching results between fabs, which puts more weight on design-for-manufacturability, test and silicon data analysis.
3. **Packaging is a growth area.** Interposers, chiplets, HBM interfaces and package-level signal and power integrity are where many AI hardware limits now sit.
4. **Fab skills travel.** Process integration, yield, metrology and equipment engineering learned on 28nm at Dholera are the same disciplines used at 2nm. They are scarce worldwide, and the US, Japan, Europe and India are all trying to hire for them.

We will follow up on our [News page](/news/) if TSMC publishes a new investment total or a production timeline for Fab 5.

## Sources

- [TSMC: TSMC Celebrates Continued U.S. Expansion](https://pr.tsmc.com/english/news/3358) (4 Dec 2026)
- [KTAR News: Trump overstates TSMC Arizona investment at Phoenix groundbreaking](https://ktar.com/arizona-politics-news/trump-tsmc-fab-5-groundbreaking) (4 Dec 2026)
- [AZ Big Media: TSMC boosts Arizona investment as Trump visits](https://azbigmedia.com/business/tsmc-boosts-arizona-investment-to-365-billion-as-trump-visits/) (4 Dec 2026)
- [US News America: Trump breaks ground on TSMC's fifth Arizona chip plant](https://usnewsamerica.com/trump-breaks-ground-on-tsmcs-fifth-arizona-chip-plant-as-the-company-holds-its-investment-at-265-billion/) (4 Dec 2026)
- [NIST: Additional $100 billion TSMC investment, total $265 billion](https://www.nist.gov/news-events/news/2026/07/trump-administration-secures-additional-100-billion-us-semiconductor) (16 Jul 2026)
- [Tom's Hardware: TSMC commits another $100 billion to Arizona](https://www.tomshardware.com/tech-industry/tsmc-commits-another-100-billion-to-arizona-for-at-least-four-more-2nm-fabs) (16 Jul 2026)
- [TSMC Arizona site overview](https://www.tsmc.com/static/abouttsmcaz/index.htm) (accessed 5 Dec 2026)
- [Tom's Hardware: TSMC to build 30% of its 2nm and more advanced chips in the US](https://www.tomshardware.com/tech-industry/tsmc-to-build-30-percent-of-its-2nm-and-more-advanced-chips-in-the-u-s-to-speed-up-fab-21-build-out) (17 Apr 2025)
- [TSMC: TSMC unveils next-generation A14 process](https://pr.tsmc.com/english/news/3228) (24 Apr 2025)
- [PIB: Cabinet approves Tata-PSMC fab at Dholera](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2010132) (29 Feb 2024)
- [PIB: Union Minister launches 2nm semiconductor chip at Qualcomm, Bengaluru](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2224990&reg=3&lang=1) (7 Feb 2026)

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
