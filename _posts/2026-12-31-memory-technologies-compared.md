---
title: "Eight Memories Compared: How They Work, Where They Are Used, and What Comes Next"
seo_title: "SRAM, DRAM, Flash, MRAM, RRAM, PCM Compared"
description: "SRAM, DRAM, NAND, NOR, MRAM, RRAM, PCM and FeRAM side by side: how each stores a bit, how fast and how long it lasts, where it is used, and which future memory ideas are close to a product. Checked against papers, data sheets and the December 2026 IEDM results."
categories: [vlsi]
tags: [memory, sram, dram, nand, hbm, mram, rram, memory-design, careers]
---

Your laptop holds at least four kinds of memory. One lives inside the processor and answers in about a billionth of a second. One forgets everything when the power goes off. One keeps your photos for years but wears out a little each time it is written. A fourth, on a small chip you never see, holds the first instructions the laptop runs when you press the power button.

Why not build one memory that does all four jobs? People have tried for decades. This article explains why it has not happened, compares the eight memories that matter today, and looks at what the industry is really working on for the future, as of December 2026.

<!--more-->

<div class="try" markdown="1">
**The short answer**

- **No memory is best at everything.** Speed, size, lifetime and keeping data without power pull against each other.
- **Moving data now costs more than calculating with it.** That is why memory, not arithmetic, limits many AI chips.
- **The new memories are not replacing DRAM or NAND.** They are winning a smaller job first: replacing the flash inside microcontrollers.
- **The most active work is on shape.** Memory makers are standing cells up, stacking them, and moving them closer to the processor.
</div>

**Prefer to read it on paper?** The [free PDF version](/assets/learning-paths/memory-technologies-compared.pdf) has the same article plus extra worked numbers, practice questions with answers, and numbered references.

## Five words you need first

- **Volatile** memory forgets when power goes off. **Non-volatile** memory remembers.
- **Latency** is how long you wait for the first piece of data. Think of the time for a tap to start running.
- **Bandwidth** is how much data arrives each second once it starts. Think of the width of the pipe.
- **Endurance** is how many times a cell can be written before it becomes unreliable.
- **Retention** is how long a cell holds its data without being rewritten.

One more, on units: a nanosecond (ns) is a billionth of a second, a microsecond (µs) is a thousand of those, and a picojoule (pJ) is a very small amount of energy, a millionth of a millionth of a joule.

## Why a computer needs more than one memory

A fast memory cell needs strong transistors, and strong transistors take space. A dense memory cell is tiny, so its signal is weak and takes time to read. You cannot have both in one cell, so a computer uses a ladder: a little fast memory close to the processor, and a lot of slow memory further away.

<figure class="fig">
<a href="/assets/img/posts/memory-ladder.svg" title="Open the figure full size"><img src="/assets/img/posts/memory-ladder.svg" width="560" height="372" alt="SRAM on the chip answers in about 1 nanosecond, DRAM beside it in 10 to 100, NAND flash in about 40 microseconds. If one nanosecond were a second, NAND would take 11 hours."></a>
<figcaption>The memory ladder. SRAM time: Hellenbrand et al. DRAM range: Ma and Patterson. NAND: a 2023 Kioxia and Western Digital chip. The human time scale is our arithmetic.</figcaption>
</figure>

The third column makes the gap easy to feel. If an SRAM read took one second, a [NAND flash read of 40 µs](https://www.tomshardware.com/news/kioxia-and-wd-present-details-on-3d-nand-with-300-layers) would take about 11 hours.

The ladder works because programs reuse data. The items you need now are usually the ones you needed a moment ago, so a small fast memory catches most requests. Trouble starts when a program needs far more data than the fast memory can hold. That is exactly what large AI models do.

## Eight ways to hold a bit

Every memory needs something physical with two states that you can tell apart. The eight memories below differ in what that something is, and nearly all their strengths and weaknesses follow from it.

<figure class="fig">
<a href="/assets/img/posts/memory-eight-cells.svg" title="Open the figure full size"><img src="/assets/img/posts/memory-eight-cells.svg" width="560" height="860" alt="Simplified drawings of SRAM, DRAM, NAND flash, NOR flash, MRAM, RRAM, PCM and FeRAM cells."></a>
<figcaption>How each memory stores one bit. Simplified drawings, not to scale.</figcaption>
</figure>

### The four in almost every device

**SRAM** uses two inverters in a loop, each holding the other in place. Nothing has to be charged up or worn out, so it is very fast. The price is size: six transistors for one bit. It also shrinks slowly. TSMC's main cell stayed at [about 0.021 µm² from its 5 nm to its 3 nm generation](https://www.tomshardware.com/tech-industry/tsmcs-n2-process-has-a-major-advantage-over-intels-18a-sram-density). For its future A14 process, due in 2028, it reports a cell [below 0.017 µm²](https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf).

**DRAM** stores charge on a tiny capacitor behind one transistor. That makes it small and cheap, but the charge leaks away. Every row must be read and rewritten, usually [every 64 ms, or every 32 ms in servers](https://doi.org/10.1109/HPCA.2014.6835946), for as long as the machine is on. High-bandwidth memory (HBM) is the same cell. Its chips are stacked and joined to the processor by a very wide bus.

**NAND flash** pushes electrons into an insulated layer, where they stay for years. Cells sit in long strings, now stacked [more than 300 layers high](https://www.prnewswire.com/news-releases/sk-hynix-begins-mass-production-of-321-layer-qlc-nand-flash-302537234.html). This gives the lowest cost for each bit, but you must read a whole page and erase a whole block, and each erase does a little damage. One detailed study put dense planar flash of 15 to 19 nm at [about 3,000 write and erase cycles](https://doi.org/10.1109/JPROC.2017.2713127), against 150,000 for older chips that stored a single bit in each cell.

**NOR flash** uses the same physics with a separate contact for each cell. That costs area, but a processor can jump to any address and run code directly from it. A typical part promises [100,000 cycles and 20 years](https://www.renesas.com/en/document/dst/at25sf0641cat25qf0641c-datasheet).

### The four newer ones

**MRAM** stores a bit as the direction of a tiny magnet. If two magnetic layers point the same way, current passes easily; if they are opposite, it does not.

**RRAM** (also written ReRAM) makes and breaks a thin conducting path inside an oxide layer.

**PCM** heats a small spot of a special glass. Cooled quickly, it freezes in disorder and resists current. Cooled slowly, it forms crystals and conducts.

**FeRAM** uses a crystal whose built-in electric direction can be flipped and stays put. It has been sold [since the 1990s](https://doi.org/10.1126/science.abj9979), in small sizes.

All four keep their data without power and can be written far faster than flash. The last point is the reason people care about them.

<figure class="fig">
<a href="/assets/img/posts/memory-write-time.svg" title="Open the figure full size"><img src="/assets/img/posts/memory-write-time.svg" width="560" height="392" alt="Write times on a log scale. SRAM about 1 nanosecond, DRAM and FeRAM about 10, MRAM 5 to 50, RRAM 10 to 100, PCM 50 to 100, and both kinds of flash 100 microseconds to 1 millisecond."></a>
<figcaption>Time to write. Values from review papers: Hellenbrand et al. (SRAM, DRAM, NOR), Lanza et al. (FeRAM, RRAM, PCM), Wang et al. (MRAM, NAND). These are cell or page times. A finished chip is slower.</figcaption>
</figure>

## The comparison

| Memory | Keeps data without power? | Time to write | Endurance to plan with | Main strength | Main weakness |
|---|---|---|---|---|---|
| SRAM | No | about 1 ns | no practical limit | speed | large cell |
| DRAM, HBM | No | about 10 ns | no practical limit | size with good speed | must be refreshed |
| NAND flash | Yes | 0.1 to 1 ms | about 3,000 | lowest cost per bit | slow, wears out |
| NOR flash | Yes | 0.1 to 1 ms | 100,000 | runs code in place | hard to shrink below 28 nm |
| MRAM | Yes | 5 to 50 ns | 1 million or more | fast and long-lasting | small signal, many thin layers to make |
| RRAM | Yes | 10 to 100 ns | 10,000 to 250,000 | simple, few extra steps | varies from cell to cell |
| PCM | Yes | 50 to 100 ns | about 10 million (typical) | works hot, proven in cars | high write energy, value drifts |
| FeRAM | Yes | about 10 ns | 10 trillion or more | tiny write energy | small capacity |

*Eight memories side by side. Sources: [Hellenbrand et al.](https://doi.org/10.1557/s43579-024-00660-2), [Lanza et al.](https://doi.org/10.1126/science.abj9979), [Wang et al.](https://doi.org/10.3390/nano16130816), and product pages from [Infineon](https://infineon.com/cms/en/product/memories/f-ram-ferroelectric-ram/excelon-f-ram), [NXP](https://www.nxp.com/company/about-nxp/newsroom/NW-NXP-AND-TSMC-DELIVER-FIRST16NM-FINFET-MRAM) and [Renesas](https://www.renesas.com/en/document/dst/at25sf0641cat25qf0641c-datasheet). The RRAM range joins a review's figure for commercial chips with [Infineon's figure for its car chips](https://semiengineering.com/new-nonvolatile-memory-winners-emerge/).*


### Records are not promises

This is the point we most want students to remember. A paper may report that an RRAM cell survived a trillion writes. A car maker buying RRAM today is offered about 250,000. Both numbers are honest. They answer different questions.

<figure class="fig">
<a href="/assets/img/posts/memory-endurance.svg" title="Open the figure full size"><img src="/assets/img/posts/memory-endurance.svg" width="560" height="452" alt="Endurance in products against best reported results. RRAM products reach 10 thousand to 250 thousand against a record of a trillion. MRAM flash-replacement products promise one million against a record of ten thousand trillion."></a>
<figcaption>Endurance, product against record. Records are from Table II of Hellenbrand et al., who note that they come from different devices. Product and typical values: Cai et al. (NAND), Renesas (NOR), Lanza et al. and Infineon (RRAM), NXP (MRAM), Infineon (FeRAM).</figcaption>
</figure>

A record is usually the best cell, at room temperature, under pulses chosen for long life. A product promise must hold for the worst of millions of cells, hot, after years in the field. The maker also trades one for the other: NXP's MRAM promises only a million updates, but it [holds data for 20 years at 150 °C](https://www.nxp.com/company/about-nxp/newsroom/NW-NXP-AND-TSMC-DELIVER-FIRST16NM-FINFET-MRAM). Everspin sells MRAM tuned the other way, with [unlimited writes and at least 10 years of retention](https://www.mouser.com/datasheet/2/144/EMxxLX_Datasheet_v3_2-3474557.pdf).

**Try it yourself.** A meter saves one reading every second, always to the same address. How long does each memory last?

| Memory | Writes it can take | Time until worn out |
|---|---|---|
| NOR flash | 100,000 | 28 hours |
| RRAM (car-grade) | 250,000 | 2.9 days |
| MRAM (flash replacement) | 1 million | 11.6 days |
| FeRAM (car-grade) | 10 trillion | about 317,000 years |

*Our arithmetic: writes divided by 86,400 seconds in a day. Real designs spread writes over many addresses, which is called wear levelling. That multiplies the life by the number of addresses used.*

This is why FeRAM, a memory most students never meet, sits inside electricity meters and airbag recorders.

## Where each one is used

| Memory | Where you will find it | Why it won that job |
|---|---|---|
| SRAM | processor caches, registers, buffers in AI chips | nothing else keeps up with the processor |
| DRAM | main memory in phones, laptops, servers | best mix of speed, size and cost |
| HBM | beside GPUs and AI accelerators | thousands of wires give very high bandwidth |
| NAND flash | SSDs, phones, memory cards | cheapest way to keep data |
| NOR flash | start-up code in routers, cars, screens | code runs directly from it |
| MRAM | newer car controllers, industrial data logs | fast updates, long life |
| RRAM | wireless and car microcontrollers | fits below 28 nm at low added cost |
| PCM | car and high-end microcontrollers from ST | reliable when hot |
| FeRAM | meters, medical implants, event recorders | almost endless writes, tiny energy |

*Practical uses. Product examples are discussed and cited in the text.*

### The quiet success: microcontrollers

The new memories have found their first large home in microcontrollers, the small computers inside cars, watches and washing machines. These chips keep their program in flash built into the same silicon. That flash [generally stops shrinking at 28 nm](https://doi.org/10.1557/s43579-024-00660-2), while the logic around it can go further. Something had to take its place.

- NXP and TSMC put MRAM on a 16 nm car chip. Updating 20 MB of code takes [about 3 seconds, against about a minute for flash](https://www.nxp.com/company/about-nxp/newsroom/NW-NXP-AND-TSMC-DELIVER-FIRST16NM-FINFET-MRAM).
- Nordic's nRF54L15 wireless chip carries [12 Mb of RRAM on TSMC's 22 nm process](https://www.techinsights.com/blog/summary-nordic-nrf54l15-tsmc-22ull-12-mb-ereram-process-analysis), and [Infineon uses RRAM in its AURIX car controllers](https://www.newelectronics.co.uk/content/news/rram-technology-to-be-introduced-into-automotive-aurix-product-family).
- ST's STM32V8 has [4 MB of PCM on an 18 nm process](https://www.nasdaq.com/press-release/stmicroelectronics-introduces-industrys-first-18nm-microcontroller-high-performance).

Notice that three companies chose three different memories for nearly the same job. There is no single winner yet.

### Which one should you choose?

<figure class="fig">
<a href="/assets/img/posts/memory-which-one.svg" title="Open the figure full size"><img src="/assets/img/posts/memory-which-one.svg" width="560" height="560" alt="A flow chart with five yes or no questions leading to SRAM, DRAM, NAND flash, FeRAM or MRAM, embedded MRAM, RRAM or PCM, and NOR flash."></a>
<figcaption>A first guess in five questions. Real choices also depend on cost, supply and temperature.</figcaption>
</figure>

<!--ad-->

## Why memory became the bottleneck

Processors improved much faster than the memory feeding them. One widely cited study found that over 20 years peak computing speed in servers grew [about 3 times every two years, but DRAM bandwidth only 1.6 times](https://doi.org/10.1109/MM.2024.3373763). Waiting time hardly moved: between 1999 and 2017, DRAM capacity rose about 128 times and bandwidth 20 times, while [latency improved only 1.3 times](https://arxiv.org/abs/1712.08304).

There is an energy side too. Google's engineers published a useful table for a 7 nm class chip.

<figure class="fig">
<a href="/assets/img/posts/memory-energy.svg" title="Open the figure full size"><img src="/assets/img/posts/memory-energy.svg" width="560" height="352" alt="Energy in picojoules. An 8-bit multiply and add takes 0.077, a 32-bit multiply 1.31, a 64-bit read from small SRAM 7.5, from 1 MB SRAM 14, moving 64 bits from HBM2 250 to 450 and from DDR DRAM 1,300."></a>
<figcaption>Energy of arithmetic against energy of fetching data. Data: Jouppi et al., 2021, Table 2.</figcaption>
</figure>

Fetching 64 bits from ordinary DRAM costs about 1,300 pJ. An 8-bit multiply and add costs 0.077 pJ. [The calculation is nearly free; the delivery is not](https://doi.org/10.1109/ISCA52012.2021.00010).

### Work it out: how fast can an AI model talk?

A language model with 70 billion weights, stored at one byte each, takes 70 GB. To produce one word-piece (a *token*) for one user, the chip must read nearly all of it once. So there is a simple upper limit:

> **tokens per second = memory bandwidth ÷ model size**

| Memory feeding the chip | Bandwidth | Best possible speed |
|---|---|---|
| One flash card | 4 GB/s | 1 token every 17.5 seconds |
| One DDR5 module | 51 GB/s | 0.7 tokens per second |
| One HBM4 stack | 1,638 GB/s | 23 tokens per second |
| Eight HBM4 stacks (one Nvidia Rubin GPU) | 19,200 GB/s | 274 tokens per second |

*Our calculation. Bandwidths: [Ma and Patterson](https://doi.org/10.1109/MC.2026.3652916) for the first three and [ServeTheHome](https://servethehome.com/nvidia-updates-rubin-gpu-specs-as-first-production-hardware-arrives) for Rubin as shipped. It looks at bandwidth only: the model would not fit in one 48 GB stack or one 64 GB module. Real systems serve many users at once, which shares each read of the weights.*

No faster multiplier changes these numbers. Only the memory does.


## What the industry is working on now

The list below follows the evidence, not the headlines. Each item says how far it has really got. Several results come from the IEDM conference held this month in San Francisco.

<figure class="fig">
<a href="/assets/img/posts/memory-readiness.svg" title="Open the figure full size"><img src="/assets/img/posts/memory-readiness.svg" width="560" height="452" alt="Four steps of readiness. In products: HBM4, NAND above 300 layers, embedded MRAM, RRAM and PCM. Being qualified or sampled: HBM4E, 332-layer NAND, high-bandwidth flash specification. Test chips: ferroelectric NAND, fast 16 nm MRAM, computing in memory arrays. Research: 3D DRAM, capacitor-less DRAM, IGZO DRAM."></a>
<figcaption>How close each idea is to a product, December 2026. The grouping is our judgement from the sources cited below.</figcaption>
</figure>

### 1. Wider and closer: HBM4 and HBM4E

HBM does not make DRAM cells faster. It uses more wires. The [HBM4 standard](https://businesswire.com/news/home/20250416843598/en/JEDEC-and-Industry-Leaders-Collaborate-to-Release-JESD270-4-HBM4-Standard-Advancing-Bandwidth-Efficiency-and-Capacity-for-AI-and-HPC) has 2,048 data wires for each stack, for up to 2 TB/s and 64 GB. On 27 December, SK hynix said it had begun [early mass production of HBM4E at more than 16 Gb/s on each wire](https://news.skhynix.com/en/mass-production-hbm4e/), with units going to customers for testing.

There is a warning in the details. Nvidia first announced 22 TB/s for its Rubin GPU. The version that shipped has [19.2 TB/s](https://servethehome.com/nvidia-updates-rubin-gpu-specs-as-first-production-hardware-arrives). Even at the top of the market, memory speed is hard to deliver.

### 2. A new shape for the DRAM cell

DRAM's capacitor has become a very tall, thin tower, and it is now the hardest part to shrink. Cell size is measured in units of F², where F is the smallest feature the process can print. Today's cell takes 6F².

<figure class="fig">
<a href="/assets/img/posts/memory-dram-shapes.svg" title="Open the figure full size"><img src="/assets/img/posts/memory-dram-shapes.svg" width="560" height="330" alt="Today&#x27;s 6F squared cell has a flat transistor and tall capacitor, the 4F squared cell a standing transistor, and 3D DRAM has cells lying on their side in stacked tiers."></a>
<figcaption>Three shapes for a DRAM cell. Simplified drawings, not to scale.</figcaption>
</figure>

- **Stand the transistor up (4F²).** The cell shrinks by a third. SK hynix supports this route. [Micron has said it will skip it](https://www.trendforce.com/news/2026/10/22/news-micron-reportedly-rules-out-4f%C2%B2-dram-scaling-backs-6f%C2%B2-and-3d-dram-in-next-gen-memory-roadmap/) and go to 3D DRAM later.
- **Stack the cells (3D DRAM).** Samsung showed 16 tiers of cells built in one chip. Its authors were careful to say that building the structure [does not by itself ensure a working product](https://www.tomshardware.com/pc-components/dram/samsung-and-sk-hynix-show-two-routes-beyond-todays-dram-limitations-at-iedm-2026-16-stacked-cells-from-one-a-capacitor-less-cell-from-the-other).
- **Remove the capacitor.** SK hynix stored the bit as charge in the body of the transistor and reported 170 seconds of retention at 85 °C. That sounds far better than 32 ms. But [the weakest cell shown had almost lost its signal after one second](https://www.tomshardware.com/pc-components/dram/samsung-and-sk-hynix-show-two-routes-beyond-todays-dram-limitations-at-iedm-2026-16-stacked-cells-from-one-a-capacitor-less-cell-from-the-other), so the two numbers should not be compared directly. A memory chip is only as good as its weakest cells.
- **Change the transistor material.** Oxide transistors such as IGZO leak very little. imec and AMD reported stacked cells with a [median retention above 1,000 seconds](https://semihub.io/en/blog/iedm-2026-guide.html). "Median" means half the cells did worse.

None of these four has a product date.

### 3. Taller flash, and flash that behaves more like DRAM

SK hynix has made [321-layer NAND since 2025](https://www.prnewswire.com/news-releases/sk-hynix-begins-mass-production-of-321-layer-qlc-nand-flash-302537234.html) and plans [375 layers early next year](https://news.skhynix.com/en/hbf-at-fms-2026/). Kioxia and Sandisk are [sampling 332 layers](https://www.inkl.com/news/kioxia-and-sandisk-sample-worlds-densest-3d-nand-new-332-layer-beats-samsungs-400-layer-nand).

Two newer ideas matter more than the layer count:

- **High-bandwidth flash (HBF)** stacks NAND chips the way HBM stacks DRAM. The first specification, published in August, allows [up to 512 GB and 0.4 to 3 TB/s for each stack](https://news.skhynix.com/en/hbf-at-fms-2026/). It would suit data that is read often and rarely changed, such as the weights of an AI model. It cannot replace HBM: reads take microseconds and [writes wear it out](https://doi.org/10.1109/MC.2026.3652916). Reported dates differ. Sandisk has aimed for [first samples in the second half of 2026](https://www.techtimes.com/articles/323109/20260805/high-bandwidth-flash-wins-google-backing-before-any-chip-exists-samsung-left-without-open-spec.htm), while SK hynix's timeline shows [samples in early 2028](https://www.forbes.com/sites/tomcoughlin/2026/08/21/high-bandwidth-flash-advances-at-the-2026-fms-conference/).
- **Ferroelectric NAND** swaps trapped electrons for a flipped polarisation, which needs less voltage. SK hynix showed a [176-layer chip](https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf) this month. Its projected saving in read energy is 32 percent. That is a projection, not a measurement.

### 4. A faster memory that does not forget

At 16 nm, TSMC reported an MRAM cell of [0.0187 µm² and a 128 Mb test chip that writes in under 10 ns](https://semihub.io/en/blog/iedm-2026-guide.html). Compare that with the SRAM cell of about 0.021 µm² on TSMC's far more advanced 3 nm process. A memory that is smaller than SRAM and needs no power to hold its data could one day serve as a large, slower cache. Two hurdles remain: SRAM is still faster, and a cache is written far more often than program memory.

A newer type called SOT-MRAM separates the write path from the read path, so writing does less damage. It has switched in [about 1 ns in a 64 kb array](https://doi.org/10.3390/nano16130816). It needs an extra terminal, which makes the cell larger.

### 5. Do the work where the data is

If moving data is the expensive part, move less of it.

- **Near memory:** Samsung put small processors inside HBM. On its test system, applications ran [3.5 times faster with 3.2 times better energy efficiency](https://doi.org/10.1109/ISCA52012.2021.00013).
- **In memory:** store a number as the conductance of an RRAM or PCM cell, apply a voltage, and the current is their product. Add the currents on a shared wire and you have a multiply-and-add with almost no data movement. The NeuRRAM chip did this with [about 3 million RRAM cells](https://doi.org/10.1038/s41586-022-04992-8). The weak point is accuracy: running a larger network over several cores, it scored about 3 points below the same network in software.


## Two lessons from the past

**Optane.** Intel and Micron's 3D XPoint sat neatly between DRAM and NAND: faster than flash, larger than DRAM, and non-volatile. It worked. Intel still [closed the business in 2022](https://www.theregister.com/2022/07/29/intel_optane_memory_dead/). NAND kept getting cheaper, few factories made the new chips, and it needed special support in the system. A gap in a chart is not the same as a gap in the market.

**NVDRAM.** In 2023 Micron showed a [32 Gb ferroelectric memory with speed close to DRAM](https://doi.org/10.1109/IEDM45741.2023.10413848). As of July 2026 it [had not been turned into a product](https://semiengineering.com/new-nonvolatile-memory-winners-emerge/).

A well-known 2015 review argued that [no single "universal memory" will serve the whole system](https://doi.org/10.1038/nnano.2015.29), and that each new memory should be tuned for one level of it. Eleven years later, that has held up well.

## What we expect next

This part is our reading of the evidence, not a report of facts.

1. **DRAM and NAND will stay in charge for many years.** Their successors in the lab are mostly new shapes of DRAM and NAND.
2. **MRAM, RRAM and PCM will grow inside chips, not as separate memory chips.** Below 28 nm, embedded flash has run out of road, so the need is real.
3. **AI systems will add steps to the ladder.** HBM for the busiest data, something like HBF for large data that rarely changes, and more SRAM or fast MRAM close to the logic.
4. **Packaging will matter as much as the cell.** Nearly every idea above depends on stacking or bonding.

What would change our mind? Three things to watch: the full spread of retention across millions of cells in a capacitor-less DRAM, measured HBF chips in place of specifications, and an MRAM cache in a processor you can buy.

## What this means if you are a student in India

Micron's plant at Sanand in Gujarat [began commercial production in February 2026](https://www.pmindia.gov.in/en/news_updates/pm-inaugurates-micron-technologys-semiconductor-assembly-test-and-packaging-atmp-facility-in-sanandgujarat/). It assembles and tests DRAM and NAND; the wafers are made elsewhere. The nearest jobs are therefore in test, packaging, reliability and memory design, and all of them need the ideas in this article.

- **Learn one cell deeply.** Start with our free guides to the [6T SRAM cell](/learning/guides/6t-sram/) and the [DRAM cell](/learning/guides/dram/), then try [RRAM](/learning/guides/rram/).
- **Always ask "typical or worst case?"** It is the best question you can put to any memory number.
- **Do the bandwidth sum first.** Divide the bandwidth by the data you must move before you discuss anything else.


## What to remember

- Each memory stores a bit in a different physical way, and its strengths and limits follow from that.
- The big divide is between fast memories that forget and slow memories that remember. MRAM, RRAM, PCM and FeRAM sit in between.
- A laboratory record is not a product promise. The two can differ by a factor of millions.
- For large AI models, memory bandwidth sets the speed limit.
- The future is mostly DRAM and NAND in new shapes, with newer memories inside other chips.

## Sources

Review papers and original papers are used for physics and history, and company pages for products. Company figures are the companies' own claims. For the 2026 conference results we read the programme and press coverage, not the full papers.

- [Tom's Hardware. Kioxia and WD to present details on 3D NAND with 300+ layers (VLSI Symposium papers C2-1 and T7-1). 2023.](https://www.tomshardware.com/news/kioxia-and-wd-present-details-on-3d-nand-with-300-layers)
- [Tom's Hardware. TSMC's N2 process has a major advantage over Intel's 18A: SRAM density. 4 Dec 2024.](https://www.tomshardware.com/tech-industry/tsmcs-n2-process-has-a-major-advantage-over-intels-18a-sram-density)
- [IEEE International Electron Devices Meeting. 2026 technical programme: papers 2-1 (SK hynix) and 3.2 (TSMC). San Francisco, 12 to 16 Dec 2026.](https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf)
- [Chang K. K. et al. Improving DRAM performance by parallelizing refreshes with accesses. IEEE HPCA, 2014.](https://doi.org/10.1109/HPCA.2014.6835946)
- [SK hynix. SK hynix begins mass production of 321-layer QLC NAND flash. 24 Aug 2025.](https://www.prnewswire.com/news-releases/sk-hynix-begins-mass-production-of-321-layer-qlc-nand-flash-302537234.html)
- [Cai Y. et al. Error characterization, mitigation, and recovery in flash-memory-based solid-state drives. Proceedings of the IEEE, 2017.](https://doi.org/10.1109/JPROC.2017.2713127)
- [Renesas. AT25SF0641C 64-Mbit serial NOR flash data sheet.](https://www.renesas.com/en/document/dst/at25sf0641cat25qf0641c-datasheet)
- [Lanza M. et al. Memristive technologies for data storage, computation, encryption, and radio-frequency communication. Science, 2022.](https://doi.org/10.1126/science.abj9979)
- [Hellenbrand M., Teck I., MacManus-Driscoll J. L. Progress of emerging non-volatile memory technologies in industry. MRS Communications 14, 1099, 2024.](https://doi.org/10.1557/s43579-024-00660-2)
- [Wang Z., Li H., Jiang S. MRAM: a versatile non-volatile memory for next-generation computing. Nanomaterials 16(13), 816, 2026.](https://doi.org/10.3390/nano16130816)
- [Infineon. EXCELON F-RAM product page. Accessed Dec 2026.](https://infineon.com/cms/en/product/memories/f-ram-ferroelectric-ram/excelon-f-ram)
- [NXP. NXP and TSMC to deliver first 16 nm FinFET embedded MRAM. 16 May 2023.](https://www.nxp.com/company/about-nxp/newsroom/NW-NXP-AND-TSMC-DELIVER-FIRST16NM-FINFET-MRAM)
- [Moyer B. New nonvolatile memory winners emerge. Semiconductor Engineering, 16 Jul 2026.](https://semiengineering.com/new-nonvolatile-memory-winners-emerge/)
- [Everspin. EMxxLX STT-MRAM data sheet, v3.2.](https://www.mouser.com/datasheet/2/144/EMxxLX_Datasheet_v3_2-3474557.pdf)
- [TechInsights. Nordic nRF54L15, TSMC 22ULL 12 Mb eReRAM process analysis (summary page).](https://www.techinsights.com/blog/summary-nordic-nrf54l15-tsmc-22ull-12-mb-ereram-process-analysis)
- [New Electronics. RRAM technology to be introduced into automotive AURIX product family. 2022.](https://www.newelectronics.co.uk/content/news/rram-technology-to-be-introduced-into-automotive-aurix-product-family)
- [STMicroelectronics. First 18 nm microcontroller for high-performance applications. 18 Nov 2025.](https://www.nasdaq.com/press-release/stmicroelectronics-introduces-industrys-first-18nm-microcontroller-high-performance)
- [Gholami A. et al. AI and memory wall. IEEE Micro, 2024. Preprint: arXiv 2403.14123.](https://doi.org/10.1109/MM.2024.3373763)
- [Chang K. K. Understanding and improving the latency of DRAM-based memory systems. PhD thesis, Carnegie Mellon University, 2017.](https://arxiv.org/abs/1712.08304)
- [Jouppi N. P. et al. Ten lessons from three generations shaped Google's TPUv4i. ISCA, 2021.](https://doi.org/10.1109/ISCA52012.2021.00010)
- [Ma X., Patterson D. Challenges and research directions for large language model inference hardware. IEEE Computer, 2026. Preprint: arXiv 2601.05047.](https://doi.org/10.1109/MC.2026.3652916)
- [ServeTheHome. Nvidia updates Rubin GPU specs as first production hardware arrives. 31 Oct 2026.](https://servethehome.com/nvidia-updates-rubin-gpu-specs-as-first-production-hardware-arrives)
- [JEDEC. JEDEC and industry leaders release the JESD270-4 HBM4 standard. 16 Apr 2025.](https://businesswire.com/news/home/20250416843598/en/JEDEC-and-Industry-Leaders-Collaborate-to-Release-JESD270-4-HBM4-Standard-Advancing-Bandwidth-Efficiency-and-Capacity-for-AI-and-HPC)
- [SK hynix. HBM4E development completed, mass production begins. 27 Dec 2026.](https://news.skhynix.com/en/mass-production-hbm4e/)
- [TrendForce. Micron reportedly rules out 4F² DRAM scaling. 22 Oct 2026.](https://www.trendforce.com/news/2026/10/22/news-micron-reportedly-rules-out-4f%C2%B2-dram-scaling-backs-6f%C2%B2-and-3d-dram-in-next-gen-memory-roadmap/)
- [Tom's Hardware. Samsung and SK hynix show two routes beyond today's DRAM limitations (IEDM papers 11-1 and 11-2). 24 Dec 2026.](https://www.tomshardware.com/pc-components/dram/samsung-and-sk-hynix-show-two-routes-beyond-todays-dram-limitations-at-iedm-2026-16-stacked-cells-from-one-a-capacitor-less-cell-from-the-other)
- [SemiHub. IEDM 2026 program analysis (papers 20-4, TSMC; 37-3, imec and AMD). 2026.](https://semihub.io/en/blog/iedm-2026-guide.html)
- [SK hynix. First HBF standard specifications with Sandisk, FMS 2026. 4 Aug 2026.](https://news.skhynix.com/en/hbf-at-fms-2026/)
- [Kioxia and Sandisk sample 332-layer 3D NAND (news report). 2026.](https://www.inkl.com/news/kioxia-and-sandisk-sample-worlds-densest-3d-nand-new-332-layer-beats-samsungs-400-layer-nand)
- [Tech Times. High bandwidth flash wins Google backing before any chip exists. 5 Aug 2026.](https://www.techtimes.com/articles/323109/20260805/high-bandwidth-flash-wins-google-backing-before-any-chip-exists-samsung-left-without-open-spec.htm)
- [Coughlin T. High bandwidth flash advances at the 2026 FMS conference. Forbes, 21 Aug 2026.](https://www.forbes.com/sites/tomcoughlin/2026/08/21/high-bandwidth-flash-advances-at-the-2026-fms-conference/)
- [Lee S. et al. Hardware architecture and software stack for PIM based on commercial DRAM technology. ISCA, 2021.](https://doi.org/10.1109/ISCA52012.2021.00013)
- [Wan W. et al. A compute-in-memory chip based on resistive random-access memory. Nature 608, 504, 2022.](https://doi.org/10.1038/s41586-022-04992-8)
- [The Register. Intel to quit its Optane business. 29 Jul 2022.](https://www.theregister.com/2022/07/29/intel_optane_memory_dead/)
- [Ramaswamy N. et al. NVDRAM: a 32Gb dual layer 3D stacked non-volatile ferroelectric memory with near-DRAM performance. IEDM, 2023.](https://doi.org/10.1109/IEDM45741.2023.10413848)
- [Wong H.-S. P., Salahuddin S. Memory leads the way to better computing. Nature Nanotechnology 10, 2015 (a correction was published as 10.1038/nnano.2015.169).](https://doi.org/10.1038/nnano.2015.29)
- [Prime Minister's Office. PM inaugurates Micron's facility in Sanand, Gujarat. 28 Feb 2026.](https://www.pmindia.gov.in/en/news_updates/pm-inaugurates-micron-technologys-semiconductor-assembly-test-and-packaging-atmp-facility-in-sanandgujarat/)

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
