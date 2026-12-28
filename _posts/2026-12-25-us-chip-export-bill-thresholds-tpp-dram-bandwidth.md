---
title: "21,000 TPP and 6,500 GB/s: Reading the Numbers in the US Chip Export Bill"
seo_title: "US Chip Export Bill: TPP and DRAM Bandwidth Limits"
description: "President Trump says he will sign the export control bill Congress passed this week. The final text fixes two performance lines for AI chips. We work out where the H200, MI325X, B200 and Rubin fall, and why memory bandwidth now counts as much as arithmetic."
categories: [industry]
tags: [export-controls, tpp, performance-density, hbm, hbm4, dram-bandwidth, ai-accelerators, cloud, india, careers]
math: true
---

On Thursday 24 December, President Trump [told NBC News](https://www.yahoo.com/news/articles/trump-sign-chip-export-controls-175733438.html) that he expects the chip export bill to "cause lots of problems" but will sign it anyway. When we [covered the Senate vote](/industry/senate-chip-export-controls-package/) on 21 December, the combined text was not yet public, so we could not say which chips it would catch. The [final version sent to the President](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/html/BILLS-119s6088enr.htm) is now available, and it contains actual numbers. For anyone who designs hardware, those numbers are the interesting part.

<!--more-->

## What happened

The Export Controls Modernization Act, S. 6088, passed the House 331-0 on 21 December, a day after the Senate. The President received it the same day and [has until 1 January](https://www.trendforce.com/news/2026/12/24/news-u-s-china-extend-trade-truce-to-july-2027-but-chip-export-bill-could-reignite-trade-tensions/) to act. He had criticised it earlier in the week, and as of the morning of 25 December in India we had found no report that he had signed.

China has promised countermeasures. Its Washington embassy [asked the US to stop the legislation](https://www.arabnews.com/world/trump-to-sign-bill-restricting-chinas-access-to-ai-chips-beijing-warns-of-countermeasures-3017718). Separately, the two governments extended their trade truce by six months, to July 2027, but a US official said the truce does not cover export controls.

## Two lines, three groups

The bill sorts data-centre chips into groups using quantities that an engineer can calculate.

**Restricted.** A chip is restricted if its total processing performance (TPP) is 21,000 or more, *or* its total DRAM bandwidth is 6,500 GB/s or more. Licences to entities in countries of concern must be refused.

**Covered.** A chip is covered if it meets any one of these tests:

- TPP of 4,800 or more
- TPP of 2,400 or more, with performance density of 1.6 or more
- TPP of 1,600 or more, with performance density of 3.2 or more
- DRAM bandwidth of 1,400 GB/s, interconnect bandwidth of 1,100 GB/s, or 1,700 GB/s for the two added together

Covered chips below the restricted line need a licence, and Congress must be told at least 15 days before one is approved. The applicant must also certify, among other things, that shipments to China and Macau stay within 50 percent of those to US users.

**Neither.** Chips below every line, along with CPUs and products not designed or marketed for data centres, fall outside these two definitions. Existing rules may still apply to them.

"Countries of concern" means those in the US arms-embargo list, [Country Group D:5](https://www.law.cornell.edu/cfr/text/15/appendix-Supplement_No_1_to_part_740), which includes China, Russia and Iran, plus Hong Kong and Macau.

## Where real chips land

TPP is the peak dense arithmetic rate multiplied by the operand width in bits, taking the best result across all supported precisions. If a datasheet gives dense teraFLOPS (which already count a multiply and an add as two operations), then

$$
\text{TPP} = \text{dense TFLOPS} \times \text{bit length}
$$

Nvidia's headline FP8 figures assume structured sparsity, which doubles them, so they must be halved first. Nvidia's [H200 SXM](https://www.nvidia.com/en-in/data-center/h200) lists 3,958 FP8 teraFLOPS with sparsity, or 1,979 dense, giving about 15,800. The [eight-GPU DGX B200](https://www.nvidia.com/en-us/data-center/dgx-b200.md) lists 72 petaFLOPS of sparse FP8. That is 4,500 dense teraFLOPS per GPU, and a TPP of 36,000. AMD's [MI325X](https://amd.com/en/products/accelerators/instinct/mi300.html) delivers 2,614.9 dense FP8 teraFLOPS, for a TPP of 20,919.

| Chip | TPP (our calculation) | DRAM bandwidth | Group |
|---|---|---|---|
| Nvidia H200 SXM | ~15,800 | 4,800 GB/s | Covered |
| AMD MI325X | ~20,900 | 6,000 GB/s | Covered |
| Nvidia B200 | ~36,000 | 8,000 GB/s | Restricted |
| Nvidia Rubin | not needed | 22,000 GB/s | Restricted |

The Rubin bandwidth is Nvidia's [preliminary figure](https://www.nvidia.com/en-au/data-center/hgx.html). These are our own classifications from public datasheets, not official rulings.

The MI325X sits less than half a percent below the TPP line. That is no surprise, because the numbers are inherited. In January the Commerce Department opened case-by-case review for chips under exactly these two limits, and its [rule](https://regulations.justia.com/regulations/fedreg/2026/01/15/2026-00789.html) gave the H200 and MI325X as examples. The bill moves a line drawn around existing products into statute.

<!--ad-->

## Why bandwidth has its own line

Older versions of the rule concentrated on arithmetic. The bandwidth test exists because arithmetic is often not the limit.

Consider a language model producing text for one user. To generate each token, the chip must read essentially all of the model's weights from memory. If the weights occupy $$S$$ bytes and memory delivers $$B$$ bytes per second, then the token rate cannot exceed

$$
R_{max} \approx \frac{B}{S}
$$

For a 70 GB model, an H200 at 4,800 GB/s is limited to about 69 tokens per second, however many multipliers it has. At 6,500 GB/s the ceiling is about 93. Serving many users in one batch shares each read of the weights and shifts the balance back towards arithmetic, but bandwidth remains a first-order limit.

Nvidia's H20 made the point in practice. It was built for China with reduced compute but [kept 4 TB/s of memory bandwidth](https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidia-writes-off-usd5-5-billion-in-gpus-as-us-govt-chokes-off-supply-of-h20s-to-china). In April 2025 Washington required licences for it, and for any chip matching its memory or interconnect bandwidth. The bill's covered definition includes bandwidth tests of the same kind.

## What the numbers mean for a design

Three consequences follow from simple arithmetic.

**HBM4 crosses the lines quickly.** The [JEDEC HBM4 standard](https://businesswire.com/news/home/20250416843598/en/JEDEC-and-Industry-Leaders-Collaborate-to-Release-JESD270-4-HBM4-Standard-Advancing-Bandwidth-Efficiency-and-Capacity-for-AI-and-HPC) defines a 2,048-bit interface at up to 8 Gb/s per pin:

$$
\frac{2048 \times 8\ \text{Gb/s}}{8\ \text{bits per byte}} = 2048\ \text{GB/s per stack}
$$

A data-centre chip with one stack at that speed is already covered. Three stacks give 6,144 GB/s, just under the restricted line, and a fourth takes the chip over it, whatever its logic does.

**Spreading out logic rarely helps.** Performance density is TPP divided by the [area of the logic dies](https://cset.georgetown.edu/article/bis-2023-update-explainer/) built on non-planar processes, not counting HBM. A chip with TPP of 2,400 needs more than 2,400 / 1.6 = 1,500 mm² of such logic to avoid the density test. A single lithography exposure field is at most 858 mm² (26 × 33 mm), so no conventional one-die chip can manage it.

**Links count as well.** The [January rule's definition](https://regulations.justia.com/regulations/fedreg/2026/01/15/2026-00789.html) of interconnect bandwidth adds both directions across all external inputs and outputs, but leaves out traffic between chips in the same package. A die-to-die link inside the package is therefore not counted, while a fast scale-up port is.

There is a wider difficulty with fixed lines. HBM bandwidth grows with each generation, so a limit set around 2024 products catches a larger share of new chips every year. The bill partly allows for this: 18 months after enactment, Commerce may change the parameters after giving congressional committees 30 days' notice.

## The India angle

India is not in Country Group D:5, so the refusal rule and the new licence requirement are not aimed at Indian buyers. Two other parts could still reach India.

The first is **remote access**. Within 60 days of enactment, Commerce must write rules requiring a licence when persons in countries of concern use covered chips over a network, above a compute level it will set. The standard extends to negligence. Depending on how the rules are drafted, an Indian cloud company renting out H200-class capacity may need to know who is behind each account.

The second is **diversion checks**. Within a year, exported data-centre chips must come with a way to show they have not been diverted. Site audits, attestations by a US-headquartered company, and ping-based location checks are all listed as acceptable. The text also says that it does not require kill switches, geofencing or physical hardware changes. Our article on [how a GPU can prove its location](/industry/can-a-gpu-prove-where-it-is/) explains the timing method.

Indian accelerator startups should note the covered line as well. Foreign-made chips can fall under US rules when they are produced with US technology, so an HBM-based data-centre product deserves export advice before its architecture is frozen.

## What it means for students and engineers

1. **Practise reading datasheets critically.** Sparse or dense, per GPU or per system, one direction or both: each can change a result by a factor of two or more.
2. **Compute balance, not just peak.** Dividing memory bandwidth by arithmetic rate tells you which workloads a chip can feed. This is also a common architecture interview topic.
3. **Treat classification as a specification.** TPP, density and bandwidth are set by the MAC array, the floorplan and the number of memory stacks, all early decisions that are costly to reverse.

The next dates run from the day of signature: 60 days for cloud rules, 150 for chipmaking-tool rules, and one year for diversion checks. The first will probably matter most to India, because it is where Commerce decides how much computing a remote customer may use before a licence is needed.

## Sources

- [US Government Publishing Office: S. 6088, enrolled text](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/html/BILLS-119s6088enr.htm) (Dec 2026)
- [Reuters via Yahoo News: Trump says he will sign](https://www.yahoo.com/news/articles/trump-sign-chip-export-controls-175733438.html) (24 Dec 2026)
- [Reuters via Arab News: Beijing warns of countermeasures](https://www.arabnews.com/world/trump-to-sign-bill-restricting-chinas-access-to-ai-chips-beijing-warns-of-countermeasures-3017718) (25 Dec 2026)
- [TrendForce: trade truce and bill timing](https://www.trendforce.com/news/2026/12/24/news-u-s-china-extend-trade-truce-to-july-2027-but-chip-export-bill-could-reignite-trade-tensions/) (24 Dec 2026)
- [Commerce Department rule on advanced computing licence review, via Justia](https://regulations.justia.com/regulations/fedreg/2026/01/15/2026-00789.html) (15 Jan 2026)
- [CSET, Georgetown University: explainer on TPP and performance density](https://cset.georgetown.edu/article/bis-2023-update-explainer/) (accessed 25 Dec 2026)
- [Country Groups, 15 CFR Part 740, via Cornell LII](https://www.law.cornell.edu/cfr/text/15/appendix-Supplement_No_1_to_part_740) (accessed 25 Dec 2026)
- Nvidia: [H200](https://www.nvidia.com/en-in/data-center/h200), [DGX B200](https://www.nvidia.com/en-us/data-center/dgx-b200.md) and [HGX platform](https://www.nvidia.com/en-au/data-center/hgx.html) specifications (accessed 25 Dec 2026)
- [AMD: Instinct MI300 series specifications](https://amd.com/en/products/accelerators/instinct/mi300.html) (accessed 25 Dec 2026)
- [JEDEC via Business Wire: HBM4 standard](https://businesswire.com/news/home/20250416843598/en/JEDEC-and-Industry-Leaders-Collaborate-to-Release-JESD270-4-HBM4-Standard-Advancing-Bandwidth-Efficiency-and-Capacity-for-AI-and-HPC) (16 Apr 2025)
- [Tom's Hardware: H20 licence requirement](https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidia-writes-off-usd5-5-billion-in-gpus-as-us-govt-chokes-off-supply-of-h20s-to-china) (Apr 2025)

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
