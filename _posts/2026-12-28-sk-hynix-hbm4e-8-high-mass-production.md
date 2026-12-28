---
title: "Eight Dies Instead of Twelve: Why SK hynix's First HBM4E Is the Shorter Stack"
seo_title: "SK hynix HBM4E 8-High: Why the Shorter Stack"
description: "SK hynix has begun early mass production of HBM4E, and it chose the 32 GB, 8-high version over the 48 GB, 12-high one. We work out what a shorter stack gives up, what it gains in heat, yield and supply, and what 'mass production' means here."
categories: [industry]
tags: [hbm, hbm4e, dram, sk-hynix, samsung, advanced-packaging, thermal, ai-accelerators, india, careers]
math: true
---

For a decade, progress in high-bandwidth memory has been easy to picture: the stacks got taller. So the announcement SK hynix made on Sunday 27 December looks odd at first. Its [first HBM4E to enter mass production](https://news.skhynix.com/en/mass-production-hbm4e/) is not the 12-die, 48 GB part it has been sampling since June. It is an 8-die version holding 32 GB. The company says customers are moving that way. The reasons are mostly physics and arithmetic, and you can check them with a pencil.

<!--more-->

## What happened

HBM4E is the enhanced version of HBM4, the memory now going into the newest AI accelerators. SK hynix gives these details of the new part:

- eight 32 Gb DRAM dies, for 32 GB per stack
- more than 16 Gb/s on each data pin
- over 20 percent better power efficiency than its HBM4
- DRAM made on its 1c process, the sixth 10 nm-class generation, above a 12 nm base die
- assembly by Advanced MR-MUF, where the stack is soldered in one heating step and a liquid compound then fills the gaps

These are the company's own figures, not independent measurements.

"Mass production" also needs a careful reading. SK hynix says the early start lets it [supply production-grade units for customers to qualify](https://taipeitimes.com/News/biz/archives/2026/12/28/2003870184). It named no customer and gave no date for large shipments. The Korean trade publication The Elec [describes this stage](https://www.thelec.kr/news/articleView.html?idxno=67410) as making validation volumes, with large-scale supply following each customer's launch schedule. In July the company had placed HBM4E volume production in 2027.

Samsung took the other route. It [sampled a 12-high, 48 GB HBM4E in May](https://news.samsung.com/global/samsung-electronics-begins-shipment-of-industry-first-hbm4e-samples), using a 4 nm base die, and lists 8-high and 16-high versions as options for customers who want them.

## A shorter stack keeps its full speed

The key fact is that an HBM stack's bandwidth does not depend on how many dies it has. It depends on the width of the interface and the speed of each pin. [HBM4 uses 2,048 data pins](https://www.tomshardware.com/uk/pc-components/ram/jedec-finalizes-hbm4-memory-standard-with-major-bandwidth-and-efficiency-upgrades), whether the stack has 4 dies or 16. At 16 Gb/s:

$$
B = \frac{2048 \times 16\ \text{Gb/s}}{8\ \text{bits per byte}} = 4096\ \text{GB/s}
$$

SK hynix has not published a per-stack total, so this is our calculation. The method does match Samsung's data: 14 Gb/s per pin gives 3,584 GB/s, and Samsung quotes up to 3.6 TB/s.

Why do extra dies add no speed? They share the same wires. At the Hot Chips conference in August, SK hynix described a 16-high stack with the older 1,024-pin interface as [four ranks of four dies](https://www.servethehome.com/sk-hynix-hbm-packaging-at-hot-chips-2026/). A rank is a group that together serves the whole interface, and only one rank can drive a given set of wires at a time. If HBM4E is organised the same way, an 8-high stack has two ranks and a 12-high has three. The third adds capacity and more banks to schedule, but no peak bandwidth.

| At 16 Gb/s per pin | 8-high | 12-high |
|---|---|---|
| Capacity (32 Gb dies) | 32 GB | 48 GB |
| Peak bandwidth | 4,096 GB/s | 4,096 GB/s |
| Bandwidth per GB stored | 128 GB/s | 85 GB/s |
| Time to read the whole stack once | 7.8 ms | 11.7 ms |

<!--ad-->

## Heat has fewer layers to cross

In a typical accelerator package, the cooling plate sits on top. The base die, which holds the high-speed interface circuits, sits at the bottom. Its heat therefore has to climb through every DRAM die above it. Silicon conducts heat well. The thin layers of bumps and filler between the dies conduct it much less well.

Build a simple model. Let the stack have $$N$$ DRAM dies, and let each of the $$N$$ joints have thermal resistance $$R$$. The base die produces power $$P_b$$. The DRAM dies produce $$P_c$$ in total, shared equally. The lowest joint carries only the base die's heat, and each joint above carries one more die's share. Adding the temperature steps gives

$$
\Delta T = R\left[N P_b + \frac{P_c\,(N-1)}{2}\right]
$$

Now compare 8 dies with 12 at the same total power. The first term falls to 8/12, or 67 percent. The second falls to 7/11, or 64 percent. Either way, the temperature rise across the joints is about a third smaller.

This model leaves out hot spots, sideways heat flow and the silicon itself, so use the ratio and not the absolute numbers. Still, it points the same way as published work. A [2025 review of HBM thermal studies](https://mdpi.com/2079-9292/14/13/2682) finds that internal thermal resistance climbs sharply beyond 12 layers, and that better external cooling cannot fix it alone. Memory makers also attack $$R$$ directly: SK hynix claimed a [17 percent improvement in heat resistance](https://news.skhynix.com/en/sk-hynix-ships-samples-of-12-layer-next-gen-hbm4e-2/) over HBM4 for its 12-high samples.

## Yield and supply point the same way

Suppose every die placed in a stack has a 99 percent chance of being joined without a fault, and one bad joint ruins the stack. The expected yield is

$$
Y = 0.99^N
$$

That is 92 percent for 8 dies and 89 percent for 12. At 98 percent per step, the figures are 85 and 78 percent. These rates are illustrative, because manufacturers do not publish theirs. The trend is what counts: each extra die adds risk, and a late failure throws away all the good dies beneath it.

Supply is the third argument. Take 96 good DRAM dies. They make eight 12-high stacks or twelve 8-high ones. While DRAM is short, that is 50 percent more stacks from the same dies, each at full bandwidth. TrendForce [made this point in October](https://www.trendforce.com/news/2026/10/27/news-nvidias-memory-shake-up-rubin-ultra-rethinks-12-hi-hbm4e-for-8-hi-hbm4-rubin-gpu-bandwidth-cut-13/), expecting many GPU and custom-chip designers to evaluate 8-high memory in 2027. The gain is not free, since each stack still needs its own base die.

## What the accelerator loses

It loses capacity. An accelerator with eight stacks would hold 256 GB instead of 384 GB. A large language model needs room for its weights and for the running record of each conversation, called the KV cache. With less memory per chip, a model must be split across more chips, and that loads the links between them. Shorter stacks suit work limited by bandwidth. They suit very large models or long conversations less well, unless the network can make up the difference.

Korean reports link the change to Nvidia's next accelerator, Rubin Ultra, but treat that as unconfirmed. The October report, which came from ZDNet Korea, relied on unnamed sources, and SK hynix's statement does not mention Nvidia. Nor is the 12-high stack finished: SK hynix says it will offer both.

The market is just as unsettled. TrendForce [expects Samsung to take 40 percent of HBM revenue in 2027](https://www.trendforce.com/presscenter/news/20261224-13372.html), with SK hynix falling from 45 to 32 percent. Being early with the 8-high part is one way for SK hynix to defend its position.

## The India angle

We found no sign that HBM is being stacked in India today. Micron's plant in Sanand [assembles and tests DRAM and NAND](https://theprint.in/economy/micron-to-scale-up-assembly-and-testing-of-semiconductors-at-india-unit-multifold-next-year/3045170/) made from wafers produced elsewhere. HBM needs further steps, including through-silicon vias, wafer thinning and fine-pitch bonding. The skills beneath them, such as warpage control, underfill, thermal modelling and test, start in the kind of assembly plants India is now opening.

Export rules matter too. The US chip export bill, which [becomes law on 1 January without President Trump's signature](https://www.wsaz.com/2026/12/27/trump-says-he-wont-sign-chips-export-control-bill-it-can-become-law-without-him/), counts [memory bandwidth as well as computing power](/industry/us-chip-export-bill-thresholds-tpp-dram-bandwidth/). By our arithmetic, a data-centre chip with one HBM4E stack at 16 Gb/s would pass its 1,400 GB/s "covered" line, and two would pass the 6,500 GB/s "restricted" line. Using 8-high stacks changes neither result, because bandwidth is the same.

## What it means for students and engineers

1. **Separate capacity from bandwidth.** "More memory" can mean either one. Ask which of them limits your workload before you choose a part.
2. **Learn to draw a thermal resistance ladder.** It is Ohm's law with temperature in place of voltage and power in place of current, and it answers many packaging questions in minutes.
3. **Read "mass production" closely.** Sampling, qualification and volume shipment are separate stages, and they can be many months apart.

The next useful evidence will be named customers and shipment dates. Until then, the safest conclusion is a modest one: the tallest stack a factory can build is not always the one a system designer should buy.

## Sources

- [SK hynix: HBM4E development completed, mass production begins](https://news.skhynix.com/en/mass-production-hbm4e/) (27 Dec 2026)
- [Bloomberg via Taipei Times: SK hynix starts next-generation output](https://taipeitimes.com/News/biz/archives/2026/12/28/2003870184) (28 Dec 2026)
- [The Elec: SK hynix HBM4E 8-high, in Korean](https://www.thelec.kr/news/articleView.html?idxno=67410) (27 Dec 2026)
- [TrendForce: HBM revenue share forecast for 2027](https://www.trendforce.com/presscenter/news/20261224-13372.html) (24 Dec 2026)
- [TrendForce: reported Rubin Ultra memory changes](https://www.trendforce.com/news/2026/10/27/news-nvidias-memory-shake-up-rubin-ultra-rethinks-12-hi-hbm4e-for-8-hi-hbm4-rubin-gpu-bandwidth-cut-13/) (27 Oct 2026)
- [SK hynix: 12-layer HBM4E samples](https://news.skhynix.com/en/sk-hynix-ships-samples-of-12-layer-next-gen-hbm4e-2/) (18 Jun 2026)
- [Samsung: first HBM4E samples](https://news.samsung.com/global/samsung-electronics-begins-shipment-of-industry-first-hbm4e-samples) (May 2026)
- [ServeTheHome: SK hynix HBM packaging at Hot Chips 2026](https://www.servethehome.com/sk-hynix-hbm-packaging-at-hot-chips-2026/) (23 Aug 2026)
- [Lee et al., Electronics 14(13), 2682: thermal issues in 3D-stacked HBM](https://mdpi.com/2079-9292/14/13/2682) (2 Jul 2025)
- [Tom's Hardware: JEDEC finalises HBM4](https://www.tomshardware.com/uk/pc-components/ram/jedec-finalizes-hbm4-memory-standard-with-major-bandwidth-and-efficiency-upgrades) (17 Apr 2025)
- [PTI via ThePrint: Micron's Sanand plans](https://theprint.in/economy/micron-to-scale-up-assembly-and-testing-of-semiconductors-at-india-unit-multifold-next-year/3045170/) (17 Sep 2026)
- [Associated Press via WSAZ: chip export bill to become law](https://www.wsaz.com/2026/12/27/trump-says-he-wont-sign-chips-export-control-bill-it-can-become-law-without-him/) (27 Dec 2026)

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
