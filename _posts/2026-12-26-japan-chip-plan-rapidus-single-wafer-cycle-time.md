---
title: "Japan's 39.4 Trillion Yen Chip Plan Rests on a Race Against Cycle Time"
seo_title: "Rapidus, Single-Wafer Cycle Time and Japan Chip Plan"
description: "Japan's Cabinet has approved a five-year growth plan with 39.4 trillion yen for semiconductors, about a tenth of it public money. We look at what the 2 nm goal demands, and work out why Rapidus wants to process every wafer alone, and what that costs."
categories: [industry]
tags: [japan, rapidus, 2nm, semiconductor-manufacturing, cycle-time, yield, hcltech, india, careers]
math: true
---

Between today and the end of March 2028, a conventional 2 nm production line has time for fewer than four complete passes in sequence: make wafers, measure them, change something, and make them again. That date matters because it closes Japan's fiscal 2027, the year in which Rapidus is meant to start volume production of 2 nm chips. On 25 December, Japan's Cabinet approved a growth plan that puts semiconductors at the front of a very large investment programme. Money is only one of the limits. The other is how fast a new fab can learn.

<!--more-->

## What Japan approved

The Japan Growth Strategy Execution Plan [covers 17 strategic fields](https://www.unite.ai/japans-cabinet-approves-five-year-ai-and-chip-investment-plan/) over the five fiscal years from 2027 to 2031. It foresees about 160 trillion yen of public and private investment. Chips take the largest share of the headline items:

| Item | Five-year estimate | State share |
| --- | --- | --- |
| Semiconductors | ¥39.4 trillion | at least ¥3.9 trillion |
| Cloud, data centres and batteries | ¥21.9 trillion | at least ¥0.64 trillion |
| Sector-specific ("vertical") AI | ¥7.7 trillion | at least ¥1.5 trillion |
| Physical AI, including robots | ¥4.6 trillion | at least ¥1.5 trillion |

The goal is to lift sales of chips made in Japan to 15 trillion yen in 2030, from about 5 trillion yen in 2020. Tripling in ten years works out at roughly 11.6 percent growth a year.

These figures need care. The 160 trillion yen is [an estimate based partly on interviews with companies and industry groups](https://thenextweb.com/news/japan-chip-plan-160-trillion-yen-ai-robots-rapidus), not a budget. For semiconductors, about nine yen in every ten would have to come from private investors. Part of the public money depends on a new special account that still needs a law, and parliament has yet to pass the fiscal 2027 budget. We could not open the Cabinet's own document, so the plan figures here come from press reports of it.

## Where Rapidus stands

The plan repeats the target of [starting 2 nm mass production in the second half of fiscal 2027](https://www.unite.ai/japans-cabinet-approves-five-year-ai-and-chip-investment-plan/), which runs from October 2027 to March 2028, with advanced packaging following in fiscal 2028. That is the schedule of Rapidus, the state-backed foundry founded in 2022, which builds on IBM's 2 nm technology in Chitose, Hokkaido.

The schedule already has an asterisk. On 3 December the company [moved some of its most demanding chips to the year ending March 2029 or later](https://www.communicationstoday.co.in/rapidus-delays-production-start-for-some-cutting-edge-chips/), saying that customers' requirements are rising with AI. Other 2 nm chips stay on the original date.

There is real progress behind the plan. A gate-all-around prototype [reached its expected electrical characteristics in July](https://www.tomshardware.com/tech-industry/semiconductors/rapidus-fab-roadmap-examined), and early customers have had a design kit since the first quarter of this year. However, as of October, more than 60 companies were in talks and none was known to have signed a volume order.

## The number that decides how fast a fab learns

A wafer passes through many hundreds of steps, and a new process does not work well the first time. Engineers find what is killing chips, change a recipe and check the result on finished wafers. The time from start to finish is the **cycle time**, and it sets how quickly that loop can turn.

At the Hot Chips conference in August 2025, Rapidus chief executive Atsuyoshi Koike [showed three figures](https://www.hc2025.hotchips.org/assets/program/conference/day2/k2_Rapidus_Koike.pdf): 120, 50 and 15 days. [Bits&Chips reports](https://bits-chips.com/article/rapidus-bets-on-ultra-fast-cycle-time-at-2nm/) them as a typical 2 nm line, Rapidus's line, and Rapidus's urgent "hot lots". These are the company's own research figures, not independently measured results.

Take the 461 days from today to 31 March 2028 and divide:

| Cycle time | Full passes, one after another |
| --- | --- |
| 120 days | 3.8 |
| 50 days | 9.2 |
| 15 days | 30.7 |

Real fabs do better than this simple count suggests. They run many experiments in parallel and use short loops that test only part of the flow. But some faults appear only when the whole chip is complete, and those must wait for a full pass.

<!--ad-->

## Why wafers wait

Most of a wafer's time in a fab is spent in queues. The [standard measure](https://www.semi.org/en/blogs/where-fab-cycle-time-really-goes-scheduling-around-the-bottleneck-tools-in-high-mix-wafer-fabs) is the X-factor, which is cycle time divided by pure processing time. In a simple queueing model it depends on how busy the tools are:

$$
X \approx \frac{1}{1-u}
$$

Here $$u$$ is utilisation. At 75 percent, $$X$$ is 4, so a wafer waits three hours for each hour of work. At 90 percent it is 10. A fab that runs its tools almost flat out spreads its costs well and learns slowly.

Batch tools add a second kind of waiting. Large fabs [handle patterning, plasma etch and atomic layer deposition one wafer at a time](https://www.tomshardware.com/tech-industry/semiconductors/japanese-chipmaker-rapidus-begins-test-production-of-2nm-circuits-company-commits-to-single-wafer-processing-ahead-of-2027-mass-production-target), but commonly group wafers for oxidation, annealing and cleaning. A furnace designed for 300 mm wafers [typically holds about 100 product wafers](https://sst.semiconductor-digest.com/issue/?id=18747), and older large furnaces ran for four to six hours per load.

Now consider who has to wait for that furnace to fill. Assume standard carriers of 25 wafers, arriving evenly, with one furnace step needing a full load of four carriers. The first carrier waits for three more to arrive:

| Fab size (wafer starts a month) | Time between carriers | First carrier's wait |
| --- | --- | --- |
| 6,000 | 3 hours | 9 hours |
| 25,000 | 43 minutes | 2.2 hours |
| 100,000 | 11 minutes | 32 minutes |

The first two rows are Rapidus's [reported starting and first-year capacities](https://www.tomshardware.com/tech-industry/semiconductors/rapidus-fab-roadmap-examined). The third is our stand-in for a very large fab. The arithmetic is simplified, since a real fab can run a furnace partly full, but the pattern holds: **waiting to fill a batch hurts a small fab far more than a large one**. That is a good reason for a newcomer to do without batches.

Rapidus plans to process wafers singly at every front-end step. It gives a second reason too. If 100 wafers share one furnace run, they share one set of conditions, so the run teaches you about one recipe. Process them separately, and each wafer can carry a different setting. The company wants to [feed that per-wafer data back quickly to tune the line](https://spectrum.ieee.org/rapidus-japan-semiconductor).

## What single-wafer processing costs

If this were free, everyone would do it. A [1998 simulation study](https://www.cambridge.org/core/product/3081A25D3896C4300B8221E41BEB8026) compared the approaches and found that single-wafer tools cut cycle time substantially but raised the cost of each wafer, while batch furnaces won on throughput and cost. Its authors thought the extra cost could be worth paying for custom chips and product development, which is close to the market Rapidus describes.

The study is old and tools have improved, but the logic has not changed. A step that takes minutes per wafer needs many chambers to match a furnace handling 100 at once. More chambers mean more capital, more floor space and more machines to keep matched. If too few are bought, queues return and the time advantage shrinks.

So the claim to watch is not whether single-wafer processing is faster. It is whether it stays fast at 25,000 wafers a month, at a cost customers accept. No public data answers that yet.

## The India angle

India has a direct part in this. On 26 October, HCLTech and Rapidus [opened two development centres](https://www.rapidus.inc/en/news_topics/news-info/20261026-2/), in Bengaluru and Hubli. Their work covers mask design, process design kit development, design technology co-optimisation and layout, and HCLTech will help to supply engineers for Rapidus in Japan. Infosys is among [17 design partners](https://thenextweb.com/news/rapidus-17-design-partners-2nm-customers) that Rapidus announced the same month.

This is work at the boundary between design and process, where Indian teams get close to a 2 nm technology without a 2 nm fab at home. It also carries a lesson for India's own new plants, which will start small as well. Early on, turnaround time and learning rate may deserve as much attention as nameplate capacity.

## What it means for VLSI students and engineers

1. **Learn the vocabulary of the fab.** Cycle time, work in progress, utilisation and yield decide when your chip comes back and what it costs.
2. **Know what turnaround changes.** At 120 days, a silicon bug costs a season. A shorter loop makes test chips more useful, though it never replaces verification.
3. **Look at PDK and DTCO roles.** Device models, design rules and standard cells are revised as the process matures, and people who understand both sides are needed.
4. **Data skills belong in process engineering.** Per-wafer records are only useful to someone who can separate a real effect from noise.

The next markers are concrete: parliament's vote on the budget and the special account, a named volume customer, and measured yield from Chitose.

## Sources

- [Unite.AI: Japan's Cabinet approves five-year AI and chip investment plan](https://www.unite.ai/japans-cabinet-approves-five-year-ai-and-chip-investment-plan/) (25 Dec 2026)
- [The Next Web: Japan's 160 trillion yen plan](https://thenextweb.com/news/japan-chip-plan-160-trillion-yen-ai-robots-rapidus) (25 Dec 2026)
- [Reuters via Communications Today: Rapidus delays some cutting-edge chips](https://www.communicationstoday.co.in/rapidus-delays-production-start-for-some-cutting-edge-chips/) (3 Dec 2026)
- [Tom's Hardware: Rapidus fab roadmap](https://www.tomshardware.com/tech-industry/semiconductors/rapidus-fab-roadmap-examined) (accessed 26 Dec 2026)
- [Rapidus: Hot Chips 2025 keynote slides](https://www.hc2025.hotchips.org/assets/program/conference/day2/k2_Rapidus_Koike.pdf) (Aug 2025)
- [Bits&Chips: Rapidus bets on ultra-fast cycle time at 2nm](https://bits-chips.com/article/rapidus-bets-on-ultra-fast-cycle-time-at-2nm/) (2 Sep 2025)
- [SEMI: Where fab cycle time really goes](https://www.semi.org/en/blogs/where-fab-cycle-time-really-goes-scheduling-around-the-bottleneck-tools-in-high-mix-wafer-fabs) (8 Dec 2026)
- [Tom's Hardware: Rapidus commits to single-wafer processing](https://www.tomshardware.com/tech-industry/semiconductors/japanese-chipmaker-rapidus-begins-test-production-of-2nm-circuits-company-commits-to-single-wafer-processing-ahead-of-2027-mass-production-target) (18 Jul 2025)
- [Solid State Technology: Status and future of batch, hot-wall furnaces](https://sst.semiconductor-digest.com/issue/?id=18747) (1 Nov 1999)
- [IEEE Spectrum: Rapidus starts path to advanced chipmaking in Japan](https://spectrum.ieee.org/rapidus-japan-semiconductor) (7 May 2025)
- [Claasen et al., MRS Proceedings vol. 525: single-wafer and batch systems compared](https://www.cambridge.org/core/product/3081A25D3896C4300B8221E41BEB8026) (1998)
- [Rapidus and HCLTech: partnership announcement](https://www.rapidus.inc/en/news_topics/news-info/20261026-2/) (26 Oct 2026)
- [The Next Web: Rapidus signs 17 design partners](https://thenextweb.com/news/rapidus-17-design-partners-2nm-customers) (7 Oct 2026)

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
