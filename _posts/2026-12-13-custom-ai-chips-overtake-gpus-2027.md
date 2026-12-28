---
title: "Custom AI Chips Are About to Outship GPUs: What Broadcom's Results and IDC's Forecast Tell Engineers"
seo_title: "Custom AI Chips (XPUs) vs GPUs: The 2027 Forecast"
description: "IDC expects custom AI accelerators to outnumber GPUs in 2027 shipments, and Broadcom says its custom XPUs are taking share from merchant GPUs. We explain what an XPU is, why a fixed workload favours custom silicon, what still keeps GPUs ahead on revenue, and what the shift means for design engineers in India."
categories: [industry]
tags: [ai-accelerators, asic, xpu, gpu, broadcom, google-tpu, idc, hbm, cowos, systolic-array, india, careers]
math: true
---

For most of the AI boom, "AI chip" has meant a GPU bought from a merchant vendor. Two pieces of data published this week suggest that is changing. On 10 December, the market research firm IDC [forecast](https://www.idc.com/resource-center/press-releases/idc-2027-global-semiconductor-trends-2/) that custom AI accelerators, chips designed for one company's own workloads, will reach about 14.4 million units in 2027. That would be 59 percent of all AI accelerators shipped, and the first year that custom chips outnumber GPUs. A day earlier, Broadcom, which designs such chips for other companies, reported that its AI semiconductor revenue had [more than tripled](https://investors.broadcom.com/news-releases/news-release-details/broadcom-inc-announces-fourth-quarter-and-fiscal-year-2026) from a year earlier, and its chief executive told analysts that custom accelerators are "rapidly gaining share from merchant GPUs". This article explains what these chips are, why the economics are shifting, and why the GPU is far from finished.

<!--more-->

## What happened

Broadcom's fourth fiscal quarter ended on 1 November. The company reported [AI semiconductor revenue of $22.3 billion](https://investors.broadcom.com/news-releases/news-release-details/broadcom-inc-announces-fourth-quarter-and-fiscal-year-2026) for the quarter, up 245 percent year on year, and guided to $26.0 billion for the quarter ending in January. On the [earnings call](https://stockanalysis.com/stocks/avgo/transcripts/742996-q4-2026/), Hock Tan said custom accelerators, which Broadcom calls XPUs, made up about 75 percent of that AI revenue. The rest came from networking chips, such as the Tomahawk 6 Ethernet switch. He raised the company's target for AI revenue in fiscal 2027 to $125 billion, from $115 billion.

Tan also described how the customer base has grown. In fiscal 2024, Broadcom had one XPU in high-volume production for one customer. In fiscal 2026 it had three, for three customers. It expects four in 2027 and at least five next-generation designs for four customers in 2028. He said Broadcom is working with all five of the large "frontier" model builders. He named Anthropic in the context of financing support, but did not name the others.

IDC's [2027 outlook](https://www.idc.com/resource-center/press-releases/idc-2027-global-semiconductor-trends-2/), from senior research manager Galen Zeng, puts these numbers in context. IDC says custom chips (it calls them ASICs) will nearly double in volume and pass GPUs on unit shipments, with Google's TPU alone close to 60 percent of the ASIC total. GPUs will still take more than half of accelerator revenue, because each one is a larger and more valuable product, often sold as part of a complete rack. IDC also expects CoWoS-type advanced packaging capacity to grow 79 percent to about 2.6 million wafers in 2027, a reminder that both kinds of chip depend on the same scarce packaging.

These are a forecast and a company's guidance, not counts of shipped chips. Forecasts this far ahead are often revised, and IDC itself warns of a possible correction in 2028.

## What a custom AI chip is, from first principles

A GPU is a general-purpose parallel processor. It has thousands of small cores, a flexible memory system and a mature software stack that can run almost any model a researcher writes. That flexibility has a cost in silicon. Part of the die goes to scheduling, caches and features that a particular workload may never use.

A custom accelerator starts from the opposite end. If a company knows that most of its compute goes to one kind of operation, it can build hardware that does mostly that. In neural networks, that operation is matrix multiplication. Google's first TPU, described in a [2017 ISCA paper](https://arxiv.org/abs/1704.04760), was built around a matrix unit of 65,536 8-bit multiply-accumulate (MAC) cells arranged as a **systolic array**. In a systolic array, operands flow from one cell to its neighbour on every clock cycle, so each value fetched from memory is reused many times without going back to a register file or cache. The paper reported that the chip, deployed in Google's data centres from 2015, gave about 15 to 30 times the performance of the CPUs and GPUs of that time on Google's inference workloads, and 30 to 80 times better performance per watt. Those comparisons are against 2015-era hardware, but they show where the advantage comes from: less silicon spent on generality.

The trade-off is risk and fixed cost. A custom chip takes years to design, needs its own compiler and software, and is useful only if the workload it was built for stays important. That is why, until recently, only a few very large companies built one. A design partner like Broadcom or Marvell supplies much of what the customer lacks: proven SerDes and memory interfaces, physical design teams, packaging know-how and access to foundry capacity. The customer brings the architecture and the software.

## Why the balance is tipping now

Three things have changed.

**The workload has narrowed.** Most frontier AI today runs on transformer models, and serving those models (inference) now dominates compute in many fleets. When a company knows its workload well, it can tune the hardware to it. Tan gave examples on the call: dedicated sparse cores for mixture-of-experts models, and SRAM sized for the key-value cache that grows as a model generates text. Our article on [AWS's SRAM decode chip](/industry/aws-trainium3sr-sram-inference-chip/) shows the same idea from another company.

**Memory bandwidth is now the limit.** A useful way to see this is arithmetic intensity, the number of operations a chip must do for each byte it reads from memory to stay fully busy. For Google's current TPU, Ironwood, the [published specifications](https://docs.cloud.google.com/tpu/docs/tpu7x) give 4,614 teraFLOPS of peak FP8 compute and about 7.4 TB/s of HBM bandwidth per chip, so

$$
I_{\text{balance}} = \frac{4.614 \times 10^{15}\ \text{FLOP/s}}{7.38 \times 10^{12}\ \text{B/s}} \approx 625\ \text{FLOP per byte}
$$

Any kernel that does fewer than about 625 operations per byte read is limited by memory, not by compute. Generating tokens one at a time, with small batches, often falls far below that figure. So the biggest gains come from how data moves: on-chip SRAM, HBM stacks and the links between chips. Those are exactly the parts a custom design can shape for one workload. A GPU must serve every customer's mix of workloads.

**Scale changes the sums.** A custom chip's design cost is mostly fixed. Spread over a few thousand units, it is hard to justify. Spread over the millions of units that IDC now expects, it becomes small compared with the cost of power and data centre space. The largest model builders are now big enough to reach that scale.

## What keeps the GPU ahead

The forecast is about units, not value. GPUs remain the default for anyone who does not have a single dominant workload: cloud customers renting compute, research labs that change model structure every few months, and the many companies that cannot fund a chip program. The GPU software ecosystem is a large advantage that took over fifteen years to build. Merchant vendors also sell complete systems, with networking, cooling and software tested together, which is why IDC expects GPUs to keep the larger share of revenue.

Both camps also face the same constraints. Tan said that "wafers, memory, substrates" are all tight. Custom chips and GPUs use the same leading-edge nodes, the same HBM and the same 2.5D packaging. A shift in unit share does not create new capacity. It only changes who gets to use it.

<!--ad-->

## The India angle

India does not yet make leading-edge chips, but it is closely involved in designing them. Marvell, Broadcom's main rival in custom silicon, told [Business Standard](https://www.business-standard.com/companies/people/india-accounts-for-one-fourth-of-marvell-s-engineering-workforce-bishnoi-125120300697_1.html) in December 2025 that India accounts for about a quarter of its engineering workforce, with about 1,700 regular employees in Bengaluru and Hyderabad, and that Indian teams contribute to more than 90 percent of its product lines. Several other chip and EDA companies also run large design centres in the country. As custom programs multiply, so does work in architecture, RTL, verification, physical design and signoff, much of which can be done from India.

There is also a policy point. The government is working on ways to give Indian chip startups [assured markets](https://www.communicationstoday.co.in/meity-plans-assured-markets-for-startups-chips-outside-ism-2-0/), MeitY secretary S Krishnan said this month. The custom-silicon model, in which a customer commits to a chip designed around its needs, is one example of that kind of demand. Indian startups are unlikely to compete with frontier training chips, but domain-specific accelerators for edge devices, vision or telecom follow the same logic at a smaller scale.

## What it means for VLSI students and engineers

1. **Learn how accelerators are built.** Understand systolic arrays, dataflow (weight-stationary and output-stationary), and how numeric formats like FP8 and INT8 change area and power. These are now common interview topics for architecture and RTL roles.
2. **Think in bytes, not just FLOPs.** The roofline model, SRAM banking, HBM interfaces and chip-to-chip links decide real performance. Engineers who can estimate arithmetic intensity on paper are valuable from the first design review.
3. **Expect more ASIC-style work.** A custom accelerator goes through the full RTL-to-GDSII flow, often on the newest node, inside a large 2.5D package. Physical design, timing signoff, DFT and package co-design skills all transfer directly. Our free [Digital VLSI foundations path](/learning/) covers the basics.
4. **Read forecasts with care.** Unit share, revenue share and capacity are different measures. When you read a headline about "custom chips overtaking GPUs", check which measure it is using.

## Sources

- [IDC: 2027 global semiconductor trends (press release)](https://www.idc.com/resource-center/press-releases/idc-2027-global-semiconductor-trends-2/) (10 Dec 2026)
- [TelecomLead: Global semiconductor market to hit $2.9 trillion in 2027, IDC](https://telecomlead.com/semiconductor/global-semiconductor-market-forecast-2027-ai-chips-memory-tsmc-129095) (11 Dec 2026)
- [Broadcom: Fourth quarter and fiscal year 2026 financial results](https://investors.broadcom.com/news-releases/news-release-details/broadcom-inc-announces-fourth-quarter-and-fiscal-year-2026) (9 Dec 2026)
- [Broadcom Q4 FY2026 earnings call transcript (StockAnalysis)](https://stockanalysis.com/stocks/avgo/transcripts/742996-q4-2026/) (9 Dec 2026)
- [Constellation Research: Broadcom Q4 results](https://www.constellationr.com/insights/news/broadcom-q4-shines-chip-revenue-surges-254) (9 Dec 2026)
- [Google Cloud: TPU7x (Ironwood) documentation](https://docs.cloud.google.com/tpu/docs/tpu7x) (accessed 13 Dec 2026)
- [Jouppi et al., In-Datacenter Performance Analysis of a Tensor Processing Unit, ISCA 2017 (arXiv)](https://arxiv.org/abs/1704.04760) (16 Apr 2017)
- [Business Standard: India accounts for one-fourth of Marvell's engineering workforce](https://www.business-standard.com/companies/people/india-accounts-for-one-fourth-of-marvell-s-engineering-workforce-bishnoi-125120300697_1.html) (3 Dec 2025)
- [Communications Today (PTI): MeitY plans assured markets for startups' chips outside ISM 2.0](https://www.communicationstoday.co.in/meity-plans-assured-markets-for-startups-chips-outside-ism-2-0/) (4 Dec 2026)

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
