---
title: "Same Tools, Taller Chips: What a Licence Deadline Means for Samsung and SK hynix in China"
seo_title: "Samsung, SK hynix China Fab Licences Explained"
description: "US licences that let Samsung and SK hynix bring American tools into their China memory plants run out on 31 December, with no renewal reported so far. We explain why the plants will keep running, and work out why a taller NAND chip needs more machines."
categories: [industry]
tags: [nand, memory, samsung, sk-hynix, export-controls, china, process-technology, semiconductor-manufacturing, india, careers]
math: true
---

Three of the world's big memory plants reach a deadline today. The US licences that let Samsung and SK hynix bring American chipmaking tools into their Chinese factories [expire on 31 December](https://www.etnews.com/20261230000306), and up to 30 December no renewal had been reported. The machines will not stop tomorrow. The harder question is what happens to a memory plant that can keep its tools but cannot add new ones. A little arithmetic gives a clear answer.

<!--more-->

## What happened

The three plants are:

| Plant | Owner | Makes | Planned change |
|---|---|---|---|
| Xi'an | Samsung | NAND flash (storage) | to 286 layers |
| Dalian | SK hynix | NAND flash (storage) | from 192 to 240 or more layers |
| Wuxi | SK hynix | DRAM (working memory) | not covered here |

The layer plans come from [a Reuters report in October](https://wkzo.com/2026/10/21/exclusive-samsung-sk-hynix-upgrading-china-plants-to-make-more-advanced-chips-people-say/), which cited people familiar with them. Both companies said they were installing equipment in consultation with Washington.

These plants matter. Korean industry estimates put them at [roughly 30 to 40 percent of each company's memory output](https://www.etnews.com/20261230000306). Estimates for single plants vary from one report to another, so treat them as approximate.

Without a renewal, restricted tools and parts would need [approval shipment by shipment](https://www.hankyung.com/article/2026123018601) from January. A late approval is still possible. Last year's came [on 30 December, one day before the cut-off](https://www.tomshardware.com/tech-industry/us-grants-samsung-and-sk-hynix-2026-licenses-for-chipmaking-tool-shipments-to-china).

## How the rules got here

Until the end of 2025, these plants had "validated end-user" status, a standing permission to receive approved US tools without a licence each time. The US Commerce Department [removed it from 31 December 2025](https://www.govinfo.gov/content/pkg/FR-2025-09-02/html/2025-16735.htm). It estimated the change would create about 1,000 extra licence applications a year. A yearly licence then took its place.

The department also stated its policy. It would [license the running of existing plants, but not more capacity or better technology](https://www.bis.gov/press-release/department-commerce-closes-export-controls-loophole-foreign-owned-semiconductor-fabs-china).

A second rule arrives at almost the same moment. The Export Controls Modernization Act [becomes law on 1 January](https://www.wsaz.com/2026/12/27/trump-says-he-wont-sign-chips-export-control-bill-it-can-become-law-without-him/). Its new countrywide limits on key chipmaking tools [leave out plants that already exist and stay owned and run by companies based outside countries of concern](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/html/BILLS-119s6088enr.htm). That wording appears to fit all three plants. It does not renew the yearly licences, though. The two are separate.

## Why nothing stops on 1 January

The licence covers what enters the plant. It does not cover the machines already bolted to the floor. They can keep making the chips they make today.

Time still works against the plant. Machines wear, and parts need replacing. The Korean trade paper ETNews expects the companies to [use parts they already hold](https://www.etnews.com/20261230000306) in the short term. So the first effect of a long delay would be a shrinking store room, and the second would be a stalled upgrade.

<!--ad-->

## A NAND chip is a tower

NAND flash stores data in cells stacked on top of one another. To build the stack, a machine lays down thin films in pairs, one insulating and one that later becomes a control wire. The pitch from one wire to the next is [about 40 nanometres](https://semiengineering.com/cryogenic-etch-a-key-enabler-of-3d-nand/).

Next, another machine drills narrow holes from top to bottom. A hole can be about 100 nm wide and up to 10 micrometres deep. Scale that up to a hole as wide as a drinking straw, say 6 mm, and it would be 60 cm deep. The hole may stray from its ideal shape by only about 10 nm.

More layers mean more data on the same piece of silicon. They also mean more hours in these two machines.

## The arithmetic of a fixed set of tools

Think of a bakery with one oven. If each loaf needs longer in the oven, fewer loaves come out each day. It does not matter how fast the mixing is.

A chip plant has the same limit. Its output is set by its busiest group of tools:

$$
\text{wafers per month} = \frac{\text{tool hours available}}{\text{tool hours per wafer}}
$$

Suppose the film machines are the busiest group. Their time per wafer grows in step with the number of layers, $$L$$. So with the same machines,

$$
\text{wafers} \propto \frac{1}{L}
$$

Now count the data. If only the layer count changes, the bits on each wafer grow in step with $$L$$. Multiply the two:

$$
\text{bits per month} \propto \frac{1}{L} \times L = \text{constant}
$$

The extra layers have gained nothing. The plant makes better wafers, but fewer of them, and the two effects cancel.

<figure class="fig">
<a href="/assets/img/posts/nand-same-tools.svg" title="Open the figure full size"><img src="/assets/img/posts/nand-same-tools.svg" width="560" height="400" alt="Three stacks compared. Today: 236 layers, 100 wafers, 100 bits. A 286-layer chip on the same tools: 83 wafers, 100 bits. A 286-layer chip with more tools: 100 wafers, 121 bits."></a>
<figcaption>Going from 236 to 286 layers. If the film tools are already full, extra layers alone add no data. Our own simplified model.</figcaption>
</figure>

## Real numbers

Samsung's Xi'an plant has [moved to 236 layers](https://www.trendforce.com/news/2026/03/30/news-samsung-reportedly-advances-xian-to-236-layer-nand-sk-hynix-eyes-dalian-upgrade-amid-tight-supply/), according to Korean press reports. The next step is 286 layers, which is 21 percent more. But Samsung says this newer generation holds [about 50 percent more data in the same area](https://news.samsung.com/global/samsung-electronics-begins-industrys-first-mass-production-of-9th-gen-v-nand). The rest of the gain comes from packing cells closer together, partly by removing holes that stored nothing.

Put both facts into the model, with today's output as 100:

| Case | Wafers | Bits |
|---|---|---|
| 236 layers, today's tools | 100 | 100 |
| 286 layers, same tools, film step is the limit | 83 | 124 |
| 286 layers, same tools, hole drilling is the limit and takes 30% longer | 77 | 115 |
| 286 layers, enough new tools to keep the wafer count | 100 | 150 |

The third row needs a note. Drilling tends to slow down as a hole gets deeper, because [fewer of the reactive gas particles reach the bottom](https://cpseg.eecs.umich.edu/pub/articles/JVSTA_35_05C301_2017.pdf). So 21 percent more depth can cost more than 21 percent more time. The 30 percent is our assumption, to show the direction.

This is a simple model. A real plant has hundreds of steps, some tools have spare time, and newer machines may work faster. Yet the pattern holds. **In this example, more than half of the gain depends on adding tools.** The plant gets 15 to 24 percent more data without them, and 50 percent with them.

## One word, two meanings

Now read Samsung's October statement again: the company said it was [not expanding production capacity](https://wkzo.com/2026/10/21/exclusive-samsung-sk-hynix-upgrading-china-plants-to-make-more-advanced-chips-people-say/) in Xi'an. Count wafers, and that can be exactly true. Count bits, and the same plant could ship up to half as much data again.

That is why "keep running, but do not upgrade" is hard to apply. A new film machine might replace an old one, protect the wafer count, or support a taller chip. The machine can be identical in all three cases. Reuters could not establish how many licences Washington had granted for this work, so we do not know where officials have drawn the line.

Timing matters too. Reuters reported a target of 5,000 wafers a month on the 286-layer process this December, rising to 40,000 by December 2027. That means adding nearly 3,000 every month for a year. A plan like that needs tools to arrive on schedule.

## The India angle

India does not make memory wafers yet. Its part today is assembly and test, where [Micron is producing commercially in Sanand](https://www.businesstoday.in/technology/story/indias-ai-report-card-2026-from-200-billion-in-pledges-to-homegrown-models-and-its-first-chip-575770-2026-12-27). The first large wafer plant, Tata's in Dholera, is now expected in 2028.

The lesson for that plant is practical. A fab is never finished on opening day. It needs parts, service and new machines for as long as it runs, and much of that will come from abroad. Long-term supply terms and a good stock of spares deserve as much attention as the building.

## What it means for students and engineers

1. **Find the bottleneck first.** Speeding up any other step adds nothing. This rule works for a fab, a processor pipeline and a verification schedule.
2. **Ask "capacity of what?"** Wafers, chips and bits can move in different directions in the same month.
3. **Etch and deposition are strong careers.** In 3D memory, these steps carry much of the load that lithography carries in logic chips.

Try it yourself: Dalian plans to go from 192 to 240 layers. With the film step as the limit and no new tools, how many wafers remain out of 100? You should get 80.

Next, watch for a late licence, whether it covers only upkeep, and what Samsung and SK hynix say about China when they report results in January.

## Sources

- [ETNews: licences for the China plants expire on 31 December](https://www.etnews.com/20261230000306) (in Korean, 30 Dec 2026)
- [Hankyung: approval likely to slip past the new year](https://www.hankyung.com/article/2026123018601) (in Korean, 30 Dec 2026)
- [Reuters via WKZO: Samsung and SK hynix upgrading China plants](https://wkzo.com/2026/10/21/exclusive-samsung-sk-hynix-upgrading-china-plants-to-make-more-advanced-chips-people-say/) (21 Oct 2026)
- [TrendForce: Xi'an moves to 236 layers](https://www.trendforce.com/news/2026/03/30/news-samsung-reportedly-advances-xian-to-236-layer-nand-sk-hynix-eyes-dalian-upgrade-amid-tight-supply/) (30 Mar 2026)
- [Tom's Hardware: licences granted for 2026](https://www.tomshardware.com/tech-industry/us-grants-samsung-and-sk-hynix-2026-licenses-for-chipmaking-tool-shipments-to-china) (30 Dec 2025)
- [US Commerce Department: statement on foreign-owned fabs in China](https://www.bis.gov/press-release/department-commerce-closes-export-controls-loophole-foreign-owned-semiconductor-fabs-china) (29 Aug 2025)
- [Federal Register: validated end-user removals](https://www.govinfo.gov/content/pkg/FR-2025-09-02/html/2025-16735.htm) (2 Sep 2025)
- [Export Controls Modernization Act, S. 6088, enrolled text, section 3](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/html/BILLS-119s6088enr.htm) (Dec 2026)
- [Associated Press via WSAZ: the Act becomes law without a signature](https://www.wsaz.com/2026/12/27/trump-says-he-wont-sign-chips-export-control-bill-it-can-become-law-without-him/) (27 Dec 2026)
- [Samsung: ninth-generation V-NAND](https://news.samsung.com/global/samsung-electronics-begins-industrys-first-mass-production-of-9th-gen-v-nand) (23 Apr 2024)
- [Semiconductor Engineering: cryogenic etch and 3D NAND](https://semiengineering.com/cryogenic-etch-a-key-enabler-of-3d-nand/) (5 Jan 2026)
- [Huard and others: why etching slows in deep, narrow features](https://cpseg.eecs.umich.edu/pub/articles/JVSTA_35_05C301_2017.pdf) (2017; simulations of silicon etching)
- [Business Today: India's year in chips](https://www.businesstoday.in/technology/story/indias-ai-report-card-2026-from-200-billion-in-pledges-to-homegrown-models-and-its-first-chip-575770-2026-12-27) (27 Dec 2026)

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
