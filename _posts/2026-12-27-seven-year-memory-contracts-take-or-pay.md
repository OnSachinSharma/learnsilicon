---
title: "Memory Booked to 2033: How a Seven-Year Chip Contract Works, and Why Buyers Want One"
seo_title: "Seven-Year Memory Contracts: Take-or-Pay Explained"
description: "Micron's latest filing stretches its committed memory sales across seven years, and Samsung and SK hynix are reported to be offering the same term. We read the contract terms, work out why HBM shrinks the total supply of DRAM bits, and ask what is left for everyone without a contract."
categories: [industry]
tags: [dram, hbm, memory, micron, samsung, sk-hynix, supply-chain, india, careers]
math: true
---

Until recently, memory was bought like onions: by the quarter, at whatever the market asked. That habit is breaking. Micron's [quarterly report for the period to 3 December](https://www.sec.gov/Archives/edgar/data/723125/000072312526000044/mu-20261203.htm) shows $172 billion of committed sales that it expects to deliver within seven years. On 23 December, Korean industry sources said [Samsung and SK hynix had also moved from five-year terms to seven](https://en.sedaily.com/business/2026/12/24/samsung-sk-hynix-extend-memory-supply-deals-to-seven-years), which would tie up supply as far out as 2033. By then, buyers will probably want memory that is still in development today. So what exactly is being promised?

<!--more-->

## What is confirmed, and what is reported

The three large DRAM makers have disclosed different amounts, and it helps to keep them apart.

| Company | What the company itself has said | Seven-year term |
| --- | --- | --- |
| Micron | [29 strategic customer agreements](https://www.fool.com/earnings/call-transcripts/2026/12/18/micron-mu-q1-2027-earnings-call-transcript/), up from 19 a quarter earlier; about half of fiscal 2028 volume contracted | In its SEC filing |
| SK hynix | [14 customers](https://www.fool.com/earnings/call-transcripts/2026/10/28/sk-hynix-skhy-q3-2026-earnings-call-transcript/); more than half of 2027 and 2028 capacity; terms typically five years | Reported, not announced |
| Samsung | [10 customers signed, 10 more in talks](https://biz.heraldcorp.com/article/10918965); aims for 60 to 70 percent of capacity under multi-year contracts by 2030 | Reported, not announced |

One detail is easy to misread. Some reports say Samsung has already sold about 70 percent of its output through 2030. On its October earnings call, the company described 60 to 70 percent as a target that was becoming more achievable.

The speed of the change is clearest at Micron. Its remaining performance obligations, the accounting name for contracted sales not yet delivered, were [about $5 billion at the end of May](https://s25.q4cdn.com/621799436/files/doc_financials/2026/q3/0000723125-26-000015.pdf). Six months later they were $172 billion.

## Inside a take-or-pay contract

These agreements are more than forecasts. Micron describes its agreements as take-or-pay: the customer commits to specific, enforceable volumes, and owes money if it does not buy them. Three mechanisms make that work.

**A price band.** Most of Micron's agreements let the price move, but only between a minimum and a maximum. If $$p_m$$ is the market price, the customer pays

$$
p = \min\bigl(\max(p_m,\ p_{floor}),\ p_{cap}\bigr)
$$

The cap protects the buyer in a shortage, and the floor protects the maker in a glut. Each side gives up its best case to remove its worst one.

**A deposit.** Micron held $26.69 billion of customer contract liabilities, mostly deposits, on 3 December, against $12.91 billion three months before. A customer that meets its minimum purchases gets the deposit back, and nearly all of it is due to be repaid between 2028 and 2033. A customer that falls short can lose some or all of it. Micron can also draw on $6.65 billion in letters of credit if a customer defaults.

**A minimum that can be counted.** The $172 billion is worked out from committed volumes at *minimum* prices, so it is closer to a floor than a forecast.

The filing also shows how the commitment is spread. About a quarter, or $43 billion, is expected within twelve months. That leaves $129 billion. If it were spread evenly over the following six years, it would come to $21.5 billion a year, half the first year's rate. The real schedule is not disclosed, but the shape is a strong start with a long tail. "Seven years" is the outer edge of these commitments, not their typical length.

<!--ad-->

## Why buyers would sign: the bits are being squeezed

A long contract makes sense only if you believe supply will stay short. The best argument for that comes from geometry.

High-bandwidth memory (HBM) uses more wafer area per bit than ordinary DRAM. Its dies carry many more banks and wide data paths, along with the through-silicon vias that connect the stack, and a stack is lost if one die in it fails. The industry calls the penalty the **trade ratio**: the number of wafers HBM needs to supply the bits that one wafer of standard DRAM would. Micron's chief executive, Sanjay Mehrotra, [put it at about 3 for HBM3E, close to 4 for HBM4E and above 5 for HBM5](https://www.fool.com/earnings/call-transcripts/2026/12/18/micron-mu-q1-2027-earnings-call-transcript/).

Let a fraction $$f$$ of the world's DRAM wafers go to HBM, with trade ratio $$r$$. Compared with using every wafer for standard DRAM, the total bits produced are

$$
\frac{B}{B_0} = (1 - f) + \frac{f}{r}
$$

Samsung has indicated that HBM's share of DRAM wafers would rise [from about 20 percent to nearly 30 percent in 2027](https://www.businessworld.in/article/memory-chip-crunch-set-to-pressure-india-s-electronics-industry-in-2027-638291). Putting that together with Micron's ratios gives a rough estimate:

- With $$f = 0.2$$ and $$r = 3$$, $$B/B_0 = 0.8 + 0.067 = 0.867$$.
- With $$f = 0.3$$ and $$r = 4$$, $$B/B_0 = 0.7 + 0.075 = 0.775$$.

The same number of wafers yields about 11 percent fewer bits. This is our simplification, since the 2027 mix will still include HBM3E and HBM4, but the direction is clear. New process nodes and new fabs must first make up that loss before total supply can grow. Micron still expects industry DRAM bit shipments to rise by a low-20s percentage in both 2027 and 2028, and says demand will exceed that.

## Why makers would sign: a fab is a slow bet

The seller's reason is time. On its [December call](https://www.fool.com/earnings/call-transcripts/2026/12/18/micron-mu-q1-2027-earnings-call-transcript/), Micron said the first tools had moved into its new Idaho fab during the quarter, and that it expects first wafers in mid-2027. The clean room of its second Idaho fab should be ready in late 2028, with several more quarters to ramp. Its New York fab is due to produce first wafers in 2030.

A maker that decides to build today is therefore guessing demand three or four years ahead. If all the makers guess high together, the new capacity arrives together and prices collapse. That lag is what has driven memory's boom and bust cycles. A contract that lasts longer than the construction schedule moves part of that risk to the customer.

It also creates an engineering puzzle. Seven years covers several product generations. Micron plans to ramp its next DRAM node, 1-delta, in the second half of 2027 and to build HBM5 on it. A buyer signing today cannot know which part it will need in 2033, so these contracts must have some way of moving committed volume to newer products. The filings do not explain how.

## Reasons for caution

The shortage is real, but contracts do not prove how long it will last. Micron's own report warns that customers have at times overstated their needs, possibly to secure more supply. In the spot market, where a small share of DRAM is traded, [DDR5 quotes fell through December](https://www.trendforce.com/news/2026/12/23/insights-memory-spot-price-update-dram-selling-pressure-mounts-as-ddr5-2gx8-prices-slide-16-since-early-december) as sellers cleared stock before the year end.

The bigger test comes in a downturn. A customer facing a floor well above the market price has every reason to renegotiate, and a supplier may hesitate to take its largest buyer to court. Deposits make walking away expensive. They do not make it impossible.

## The India angle

India's electronics makers sit mostly on the other side of this wall. When the largest customers reserve around half of the output for the next two years, phone, laptop and appliance brands compete for what remains. Gartner analyst Shrish Pant [told BW Businessworld](https://www.businessworld.in/article/memory-chip-crunch-set-to-pressure-india-s-electronics-industry-in-2027-638291) that the pressure will probably last through 2027, and that manufacturers may respond by putting less memory in their products.

Micron's plant at Sanand in Gujarat does not change that directly. It [assembles and tests DRAM and NAND wafers](https://s25.q4cdn.com/621799436/files/doc_news/2026/02/Micron-Celebrates-Opening-of-India-s-First-Semiconductor-Assembly-and-Test-Facility.pdf) made elsewhere in Micron's network. The skills and jobs are local, but the supply decision is made when a wafer is started, not where it is packaged. For Indian buyers, pooled purchasing or longer commitments of their own may matter more than the distance to a packaging line.

## What it means for VLSI students and engineers

1. **Treat memory as a budget.** Storing a model's weights in 8 bits instead of 16 halves the DRAM they need. Compression, quantisation and buffer sizing are now supply decisions as well as performance ones.
2. **Design for more than one memory.** A controller and PHY that can train with parts from several vendors, or support two DRAM types, gives a product a way out when one part is unavailable. That flexibility has to be planned at the architecture stage and verified for each option.
3. **Learn what sets bits per wafer.** Cell area, array efficiency, TSV overhead and stack yield all sit inside that one trade ratio. Our article on [capacitor-less DRAM cells](/vlsi/capacitorless-dram-4f2-iedm-2026/) covers one attempt to improve it.
4. **Read the filings.** The notes to a quarterly report often explain an industry better than the headlines about it.

The next evidence comes in January, when Samsung and SK hynix report their fourth quarters. Watch whether either confirms the seven-year term, and how much customers have paid in advance.

## Sources

- [Micron: Form 10-Q for the quarter ended 3 December 2026](https://www.sec.gov/Archives/edgar/data/723125/000072312526000044/mu-20261203.htm) (Dec 2026)
- [Micron: Form 10-Q for the quarter ended 28 May 2026](https://s25.q4cdn.com/621799436/files/doc_financials/2026/q3/0000723125-26-000015.pdf) (25 Jun 2026)
- [Micron earnings call transcript, first quarter of fiscal 2027, The Motley Fool](https://www.fool.com/earnings/call-transcripts/2026/12/18/micron-mu-q1-2027-earnings-call-transcript/) (18 Dec 2026)
- [Seoul Economic Daily: Samsung and SK hynix extend supply deals](https://en.sedaily.com/business/2026/12/24/samsung-sk-hynix-extend-memory-supply-deals-to-seven-years) (24 Dec 2026)
- [SK hynix earnings call transcript, third quarter of 2026, The Motley Fool](https://www.fool.com/earnings/call-transcripts/2026/10/28/sk-hynix-skhy-q3-2026-earnings-call-transcript/) (28 Oct 2026)
- [The Herald Business: Samsung on long-term memory contracts](https://biz.heraldcorp.com/article/10918965) (29 Oct 2026)
- [TrendForce: memory spot market update](https://www.trendforce.com/news/2026/12/23/insights-memory-spot-price-update-dram-selling-pressure-mounts-as-ddr5-2gx8-prices-slide-16-since-early-december) (23 Dec 2026)
- [BW Businessworld: the memory crunch and India's electronics industry](https://www.businessworld.in/article/memory-chip-crunch-set-to-pressure-india-s-electronics-industry-in-2027-638291) (15 Dec 2026)
- [Micron: opening of the Sanand assembly and test facility](https://s25.q4cdn.com/621799436/files/doc_news/2026/02/Micron-Celebrates-Opening-of-India-s-First-Semiconductor-Assembly-and-Test-Facility.pdf) (28 Feb 2026)

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
