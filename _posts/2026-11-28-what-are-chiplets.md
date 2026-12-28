---
title: "Chiplets in Plain Words: Why the Industry Is Breaking Up Big Chips"
seo_title: "What Are Chiplets? Explained in Plain Words"
description: "Why chip makers split one big chip into several small ones, shown with drawings, simple sums and real AMD numbers, plus a flow chart for when splitting is worth it."
categories: [industry]
redirect_from: /tech-news/what-are-chiplets/
tags: [chiplets, packaging, ucie, semiconductors]
math: true
last_modified_at: 2026-12-29
---

For decades, chip makers tried to fit more and more onto one piece of silicon. Many of today's biggest processors do the opposite. They are built from several small pieces of silicon, called **chiplets**, joined inside one package so that they work like a single chip.

Why cut up something that worked? The main reason is dust-sized bad luck.

<!--more-->

## Two words you need first

- **Die:** one piece of silicon cut from a wafer, the round disc on which chips are made.
- **Package:** the case that holds the die and connects it to the circuit board.

A normal chip has one die in a package. A chiplet design has several.

## Reason 1: small dies waste less

No factory is perfect. Every wafer has a few random defects, and one defect in the wrong place can kill the whole die.

<figure class="fig">
<a href="/assets/img/posts/chiplet-yield.svg" title="Open the figure full size"><img src="/assets/img/posts/chiplet-yield.svg" width="560" height="370" alt="Two equal squares of silicon with the same three defects. Cut into 4 big dies, only 1 works. Cut into 16 small dies, 13 work."></a>
<figcaption>Nothing changed except where we cut.</figcaption>
</figure>

The share of dies that work is called **yield**. Now let us put numbers on it. Suppose the factory has 0.1 defects per square centimetre, close to the values researchers have used for 7 nm and 5 nm processes. A standard yield formula, where $$A$$ is the die area, $$D$$ is the defect density and $$c = 10$$ describes how defects cluster, is:

$$
Y = \left(1 + \frac{A\,D}{c}\right)^{-c}
$$

| | One big die | Four chiplets |
|---|---|---|
| Area of each die | 800&nbsp;mm² | 220&nbsp;mm² |
| Yield | 46% | 80% |
| Silicon used per good product | 1,727&nbsp;mm² | 1,094&nbsp;mm² |

The four chiplets add up to 880 mm², not 800, because each needs some extra area for the links between them (we assumed 10%). Even so, they use about **37% less silicon** for each good product. This works because each chiplet is tested before assembly, so a bad one is thrown away alone.

## Reason 2: there is a maximum size

A chip's patterns are printed with light, one rectangle at a time. On today's standard EUV printing machines, that rectangle is at most 26 mm × 33 mm, or 858 mm². One ordinary die cannot be bigger than that. If you need more silicon, you need more than one die.

<!--ad-->

## Reason 3: not every block needs the newest process

Logic gets smaller and better on each new manufacturing process. The circuits that talk to the outside world, such as memory and I/O interfaces, gain very little, and the new process costs much more per square millimetre.

With chiplets you can choose. AMD's second-generation EPYC server processors put the processor cores on small 7 nm dies of 74 mm² each, and the I/O on one 416 mm² die made on an older 14 nm process.

## Reason 4: reuse

A chiplet that works can be used again. The same core chiplet can go into a small product with one copy and a large product with eight. That saves design time and the cost of a new set of masks.

## What AMD reported

AMD gave a rare public comparison in 2017 for its first EPYC processor:

- As one big die, the company estimated it would need **777 mm²**.
- As four dies, it needed **852 mm²** in total, about 10% more silicon.
- Even with the extra silicon, AMD said the four-die version **cost 41% less** to make.

These are the company's own figures, but they follow the same pattern as our small calculation.

## How are chiplets joined?

There are three main ways. Each step down in this drawing packs the connections closer together, and costs more.

<figure class="fig">
<a href="/assets/img/posts/chiplet-joining.svg" title="Open the figure full size"><img src="/assets/img/posts/chiplet-joining.svg" width="560" height="520" alt="Three cross-sections. First, two chiplets side by side on a package substrate. Second, two chiplets on a silicon interposer on the substrate. Third, one chiplet stacked on another."></a>
<figcaption>Side views, not to scale. The dots are the tiny metal bumps that carry signals and power.</figcaption>
</figure>

To let chiplets from different companies connect, the industry created an open standard in 2022 called **UCIe** (Universal Chiplet Interconnect Express). It covers all three styles:

| UCIe style | Distance between bumps | Energy to move one bit |
|---|---|---|
| Normal package | 100 to 130 µm | 0.5 pJ |
| Silicon interposer or bridge | 25 to 55 µm | 0.25 pJ |
| Stacked (3D) | below 25 µm | below 0.05 pJ at 9 µm |

What does 0.5 pJ per bit mean in practice? Moving 1 terabyte per second is $$8 \times 10^{12}$$ bits per second. At 0.5 pJ each, that costs **4 watts**. On a silicon interposer it would be 2 watts. This energy is spent only on moving data, which is why closer connections are worth paying for.

The 3.0 version of the standard, released in August 2025, doubled the top speed for side-by-side chiplets from 32 to 64 billion transfers per second on each wire.

## What does it cost you?

Chiplets are not free:

- **Packaging.** Joining dies is extra work. One published cost model puts packaging at up to 30% of the total cost for a smaller, 16-core processor.
- **Power and delay.** A signal between two dies uses more energy and takes longer than one that stays inside a die.
- **Testing.** Every chiplet must be tested before assembly. One bad chiplet can waste all the good ones in its package.
- **Heat.** In a stack, the lower die has to push its heat out through the die above it.

So the answer is not always to split:

<figure class="fig">
<a href="/assets/img/posts/chiplet-decision.svg" title="Open the figure full size"><img src="/assets/img/posts/chiplet-decision.svg" width="560" height="500" alt="Flow chart. If the chip is bigger than 858 square millimetres, it must be split. If it is large and on a costly new process, splitting often pays. If blocks can use an older process or be reused, splitting may pay. Otherwise keep one die."></a>
<figcaption>A first rough guide. Real projects then compare full cost estimates, including how many units will be sold.</figcaption>
</figure>

## Check yourself

<details markdown="1"><summary>A 60 mm² chip on an old, cheap process: split it or not?</summary>

Most likely not. At the same defect density its yield is already about 94%, so there is little waste to save, and packaging would add cost.
</details>

<details markdown="1"><summary>Why does splitting an 800 mm² chip save more than splitting a 200 mm² chip?</summary>

Yield falls quickly as area grows. At 0.1 defects per square centimetre, an 800 mm² die yields about 46%, while a 200 mm² die already yields about 82%. The big die has much more waste to remove.
</details>

## What this means if you are learning VLSI

The question "how do I design this chip?" now starts with "how many dies should it be?" Useful skills in this area are die-to-die interface design, planning power and signals across a whole package, and testing chiplets before assembly. For the basics underneath, start with the free [RTL to GDSII guide]({{ '/learning/guides/rtl-to-gdsii/' | relative_url }}).

## What to remember

1. Small dies waste less silicon, because a defect kills only the die it lands on.
2. Chiplets also get around the size limit, mix old and new processes, and allow reuse.
3. The price is packaging, extra power, extra testing and heat.

<div class="sources" markdown="1">
## Sources and further reading

- Y. Feng, K. Ma: [Chiplet Actuary: a quantitative cost model](https://arxiv.org/pdf/2203.12268), 2022 (yield formula, defect densities, packaging cost share).
- Tom's Hardware: [AMD at Hot Chips 2017](https://www.tomshardware.com/news/amd-threadripper-epyc-mcm-cost,35306.html), 25 August 2017 (777 mm², 852 mm² and the 41% claim).
- AMD: [Chiplet architecture for server and desktop products](https://www.slideshare.net/AMD/amd-chiplet-architecture-for-highperformance-server-and-desktop-products), ISSCC 2020 slides (die sizes and processes).
- ASML: [TWINSCAN NXE:3600D](https://www.asml.com/products/euv-lithography-systems/twinscan-nxe-3600d) (26 mm × 33 mm maximum field).
- D. Das Sharma: [Updates on UCIe technology](https://snia.org/sites/default/files/2025-05/SNIA-SDC2024-DasSharma-Updates-on-UCIe-Technology.pdf), SNIA SDC 2024 (bump spacing, reach and energy per bit).
- UCIe Consortium: [UCIe 3.0 announcement](https://www.businesswire.com/news/home/20250805909613/en/UCIe-Consortium-Introduces-3.0-Specification-With-64-GTs-Performance-and-Enhanced-Manageability), 5 August 2025.
- The yield table is our own calculation from the formula above.
</div>

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
