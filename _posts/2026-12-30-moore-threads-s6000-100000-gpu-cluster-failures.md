---
title: "100,000 GPUs, One Job: The Reliability Test Behind Moore Threads' New Cluster"
seo_title: "Moore Threads S6000: The 100,000-GPU Problem"
description: "China's Moore Threads has unveiled its S6000 AI chip and a design for a 100,000-GPU cluster. We check the numbers it published, then work out why keeping that many chips running together may be harder than building them."
categories: [industry]
tags: [ai-chips, ai-accelerators, gpu, china, reliability, data-centre, india, careers]
math: true
---

On Tuesday 29 December, the Beijing chip designer Moore Threads showed its next flagship AI processor, the MTT S6000, and a plan to join 100,000 of them into one machine. The size makes the headline. For an engineer, the more interesting number is a smaller one that the company also gave: it [predicts cluster stability of at least 95 percent](https://k.sina.cn/article_5044281310_12ca99fde02002mnw3.html). This article explains why that may be the harder promise to keep.

<!--more-->

## What happened

Moore Threads made the announcement at its developer conference. The parts fit together like this:

| Level | What it is |
|---|---|
| MTT S6000 | One GPU, for training and running large AI models |
| SGX6000H | A server holding 16 of them |
| C256 | A liquid-cooled "supernode" linking 256 of them |
| KUAE cluster | Many supernodes joined by a network, up to 100,000 GPUs |

The company claims [three times the AI compute of its current S5000](https://k.sina.cn/article_5044281310_12ca99fde02002mnw3.html), and 240 EFLOPS for the full cluster. One EFLOPS is a billion billion calculations each second. The target is training models with [ten trillion parameters](https://www.tokenpost.com/news/technology/83577), the adjustable numbers a model learns.

Now the caution, which comes from the company itself. Its [stock exchange filing](https://static.cninfo.com.cn/finalpage/2026-12-29/1225752532.PDF) says the new products have earned no sales revenue, that talks with customers are continuing, and that the 100,000-GPU design still has to be proven commercially. The largest delivery it has reported so far is [a cluster of 20,000 S5000 chips](https://wccftech.com/china-moore-threads-delivers-20000-mtt-s5000-gpus-single-ai-cluster/), disclosed in early December.

## A quick check of the numbers

Divide 240 EFLOPS by 100,000 GPUs and you get 2.4 PFLOPS for each GPU. (One PFLOPS is a thousandth of an EFLOPS.)

The S5000 is rated at [up to 1 PFLOPS in FP8](https://wccftech.com/china-moore-threads-delivers-20000-mtt-s5000-gpus-single-ai-cluster/), a compact 8-bit number format. Three times that would be 3 PFLOPS, or 300 EFLOPS for the cluster. The two claims do not match on that reading.

There may be a simple reason. The figures could use different number formats, or the cluster total could allow for some loss. The coverage we read does not say. Until a full data sheet appears, treat both as company claims. The same goes for its statement that a C256 trains one model at 106 percent of the speed of a leading foreign rack, because [the test was the company's own](http://news.10jqka.com.cn/20261229/c683399301.shtml).

## Why one failure stops everyone

Think of 100,000 people solving one giant sum together. After every step, all of them must share results before anyone can start the next. If one person faints, everybody waits.

Large AI training often works this way. The GPUs move in step, so one dead chip can halt the whole job. The answer is a **checkpoint**: from time to time, the system saves a full copy of its progress. After a failure, it goes back to the last copy and repeats the work done since then.

<figure class="fig">
<a href="/assets/img/posts/checkpoint-restart.svg" title="Open the figure full size"><img src="/assets/img/posts/checkpoint-restart.svg" width="560" height="330" alt="Two timelines. In the first, blocks of work alternate with short saves. In the second, a chip fails partway through a block. That work is lost, the system restarts from the last save and does the block again."></a>
<figcaption>One failure costs three things: the lost work, the restart, and the time spent saving. Block lengths are not to scale.</figcaption>
</figure>

## How often will something fail?

We need real data, and Meta has published some. While training its Llama 3 model on up to 16,384 Nvidia H100 GPUs, it logged [419 unexpected interruptions in 54 days](https://arxiv.org/pdf/2407.21783). That is one about every 3.1 hours. Meta put about 78 percent of them down to confirmed or suspected hardware faults.

Turn it around and look at a single GPU. One interruption every 3.1 hours, shared among 16,384 GPUs, means each GPU and its share of the system causes trouble about once in 5.8 years. That is a respectable record for one part.

Now use 100,000 of them. The time between failures shrinks as the count grows:

$$
\mu_{cluster} = \frac{\mu_{one}}{N}
$$

Here $$\mu$$ is the average time between failures and $$N$$ is the number of GPUs. With Meta's figure, the cluster would be interrupted **about every 30 minutes**. The parts are just as good as before. There are simply more of them.

<!--ad-->

## How often should you save?

Save too rarely, and each failure destroys a lot of work. Save too often, and you spend the day saving. A classic result, [the Young/Daly formula](https://netlib3.cs.utk.edu/files/publications/2022/icl-utk-1569-2022.pdf), gives the best balance:

$$
W = \sqrt{2\,\mu\,C}
$$

$$W$$ is the working time between saves and $$C$$ is the time one save takes. At this setting, the share of time lost is roughly

$$
\text{loss} \approx \sqrt{\frac{2C}{\mu}} + \frac{R}{\mu}
$$

where $$R$$ is the time to restart. We put two cases through it. The save and restart times are our own round numbers, chosen to show the trend.

| Cluster | Time between failures | Slow recovery (save 1 min, restart 5 min) | Fast recovery (save 5 s, restart 1 min) |
|---|---|---|---|
| 16,384 GPUs | 3.1 hours | about 13% lost | about 4% lost |
| 100,000 GPUs | 30 minutes | about 42% lost | about 11% lost |

The bottom row is the point of this article. With slow recovery, roughly 42,000 of the 100,000 GPUs' worth of work would be wasted. Even fast recovery misses 95 percent.

To lose only 5 percent with fast recovery, failures must come no more often than every 103 minutes. That needs each GPU, with its share of cables, power and cooling, to be about 3.4 times more dependable than in Meta's run. The formula is an estimate, and it grows rougher as losses rise. Moore Threads also has not said exactly how it measures "stability". Still, the direction is clear.

## What helps

**Save to nearby memory.** A ten-trillion-parameter model is big. If each parameter needs 12 bytes (a common case: the value plus two running averages used in training, four bytes each), one checkpoint is 120 TB. Writing that to central storage in 5 seconds needs 24 TB every second. Split across 100,000 GPUs, though, it is only 1.2 GB each. That is why designers keep quick copies in the memory of neighbouring servers. The KUAE plan lists 25 PB of system memory, along with automatic fault detection and restart from checkpoints.

**Make failures smaller.** Spare servers can replace a broken one without rebuilding the whole job. In Meta's run, people had to step in only three times during those 54 days, because software handled the rest.

**Make better parts.** This is where chip designers come in. In Meta's log, faults in the GPUs' stacked memory (HBM3) alone caused 72 of the 419 interruptions.

## Why it matters beyond one company

US rules limit which AI chips China can buy, so Chinese firms are trying to make up the gap with larger numbers of home-grown chips. Moore Threads' chief executive put that gap at [about seven times in total AI computing capacity](https://trendforce.com/news/2026/12/29/news-moore-threads-unveils-s6000-eyes-100k-gpu-clusters-as-ceo-highlights-7x-u-s-china-ai-compute-gap).

Our calculation shows the hidden cost of that route. If each chip does less, you need more of them. More chips mean more failures, and more of the machine's time goes into recovery. A faster chip therefore helps twice: it does more work, and it keeps the count down.

## The India angle

The IndiaAI Mission has [brought in more than 38,000 GPUs](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2245069&reg=3&lang=1) for start-ups and universities. That is a shared pool. Many small jobs on separate GPUs do not all stop when one chip fails, so its failure problem is gentler than the one above.

This changes as single machines grow. The government's [year-end review](https://www.pib.gov.in/PressReleseDetailm.aspx?PRID=2353332&reg=48&lang=2) lists a planned 15 EFLOPS AI data centre in Pune, and a 5 nm chiplet processor from C-DAC, called AUM, due for tape-out in January 2027. For projects like these, monitoring, spares and quick recovery deserve a place in the plan from the first day.

## What it means for students and engineers

1. **Reliability is a design specification.** Error-correcting memory, spare links, on-chip sensors and self-test circuits decide how much of a cluster does useful work. This is DFT and verification territory.
2. **Always multiply by N.** A fault that appears once in six years on your bench appears every half hour in a cluster of 100,000.
3. **Ask for useful compute.** Peak FLOPS tells you what a machine could do. Multiply it by the share of time it really works before comparing.

Try it yourself: put 20,000 GPUs into the first formula. You should get a failure about every two and a half hours.

Three things are worth watching: a full S6000 data sheet with number formats stated, a test run by someone other than the company, and a published failure log from a real cluster of this size.

## Sources

- [Moore Threads: voluntary disclosure on new products, No. 2026-048](https://static.cninfo.com.cn/finalpage/2026-12-29/1225752532.PDF) (in Chinese, 29 Dec 2026)
- [Sina: S6000, C256 and KUAE cluster figures](https://k.sina.cn/article_5044281310_12ca99fde02002mnw3.html) (in Chinese, 29 Dec 2026)
- [10jqka: S6000 launch and how the tests were done](http://news.10jqka.com.cn/20261229/c683399301.shtml) (in Chinese, 29 Dec 2026)
- [TrendForce: Moore Threads unveils the S6000](https://trendforce.com/news/2026/12/29/news-moore-threads-unveils-s6000-eyes-100k-gpu-clusters-as-ceo-highlights-7x-u-s-china-ai-compute-gap) (29 Dec 2026)
- [TokenPost: S6000 and the ten-trillion-parameter target](https://www.tokenpost.com/news/technology/83577) (29 Dec 2026)
- [Wccftech: the 20,000-GPU S5000 cluster and S5000 ratings](https://wccftech.com/china-moore-threads-delivers-20000-mtt-s5000-gpus-single-ai-cluster/) (6 Dec 2026)
- [Meta: The Llama 3 Herd of Models, section 3.3.4](https://arxiv.org/pdf/2407.21783) (2024)
- [Data Center Dynamics: interruptions in the Llama 3 run](https://datacenterdynamics.com/en/news/meta-report-details-hundreds-of-gpu-and-hbm3-related-interruptions-to-llama-3-training-run) (2024)
- [Benoit and others: Checkpointing à la Young/Daly, an overview](https://netlib3.cs.utk.edu/files/publications/2022/icl-utk-1569-2022.pdf) (Aug 2022)
- [PIB: IndiaAI Mission compute](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2245069&reg=3&lang=1) (2026)
- [PIB: MeitY year-end review 2026](https://www.pib.gov.in/PressReleseDetailm.aspx?PRID=2353332&reg=48&lang=2) (22 Dec 2026)

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
