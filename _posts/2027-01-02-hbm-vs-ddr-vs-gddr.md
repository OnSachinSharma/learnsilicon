---
title: "HBM Explained: The Same DRAM Cell, With Two Thousand Wires"
seo_title: "HBM vs DDR5 vs GDDR7: What Is HBM Memory?"
description: "What HBM memory is, how it is built, and why AI chips need it. Compared with DDR5 and GDDR7 through three simple sums: speed, energy and waiting time, plus a measurement on an ordinary computer."
categories: [vlsi]
tags: [hbm, hbm4, dram, memory, ai-hardware, advanced-packaging, tsv]
---

A city has a water problem. One engineer wants to push the water faster through the old pipe. Another wants to lay two thousand pipes side by side and let the water flow gently.

High-bandwidth memory, or HBM, is the second answer. The memory cell inside is ordinary DRAM. What is new is the number of wires, and the packaging that makes so many wires possible.

<!--more-->

<div class="try" markdown="1">
**The short answer**

| | DDR5 | GDDR7 | HBM4 |
|---|---|---|---|
| Found beside | the CPU in PCs and servers | gaming GPUs | AI chips and supercomputers |
| Data wires | 64 per module | 32 per chip | 2,048 per stack |
| Speed of each wire | 6.4 Gb/s (common) | up to 48 Gb/s | 8 Gb/s in the standard |
| Peak data rate | 51 GB/s | up to [192 GB/s](https://www.tomshardware.com/pc-components/gpus/gddr7-graphics-memory-standard-published-by-jedec-next-gen-graphics-cards-to-get-up-to-192-gbs-of-bandwidth-per-device) | [2,048 GB/s](https://www.tomshardware.com/uk/pc-components/ram/jedec-finalizes-hbm4-memory-standard-with-major-bandwidth-and-efficiency-upgrades) |
| Can you add more later? | yes, it plugs in | no, soldered | no, sealed in the package |

**HBM stands for High Bandwidth Memory.** Bandwidth is the amount of data moved each second.
</div>

## Start with one sum

Every memory on that list follows the same rule:

**data rate = number of wires × speed of each wire ÷ 8**

We divide by 8 because a byte has 8 bits.

<figure class="fig">
<a href="/assets/img/posts/hbm-width-speed.svg" title="Open the figure full size"><img src="/assets/img/posts/hbm-width-speed.svg" width="560" height="390" alt="DDR5 module: 64 wires at 6.4 gigabits per second give 51.2 gigabytes per second. GDDR7 chip: 32 wires at 48 give 192. HBM4 stack: 2,048 wires at 8 give 2,048."></a>
<figcaption>GDDR7 wins on the speed of each wire. HBM wins on the number of wires, and by far more.</figcaption>
</figure>

To match one HBM4 stack you would need **40 DDR5 modules** or about **11 of the fastest GDDR7 chips**. There is no room for 40 modules beside a chip, and no chip has enough pins to talk to them.

## How do you connect 2,048 wires?

Not on a circuit board. The copper lines on a board are too wide, and a chip's package has too few pins. HBM needs three ideas together.

<figure class="fig">
<a href="/assets/img/posts/hbm-side-view.svg" title="Open the figure full size"><img src="/assets/img/posts/hbm-side-view.svg" width="560" height="440" alt="Side view. A stack of thin DRAM chips sits on a base die. Vertical wires pass through the stack. The stack and a GPU sit side by side on a silicon interposer, which carries the wires between them. The interposer sits on the package board."></a>
<figcaption>A simplified side view of one HBM stack beside a processor.</figcaption>
</figure>

**1. Stack the chips.** DRAM chips are ground down to [30 to 50 µm](https://semiengineering.com/hbm4-sticks-with-microbumps-postponing-hybrid-bonding/), thinner than most human hair, and piled up. The HBM4 standard allows [4 to 16 in a stack](https://www.tomshardware.com/uk/pc-components/ram/jedec-finalizes-hbm4-memory-standard-with-major-bandwidth-and-efficiency-upgrades).

**2. Go through the silicon.** Holes are made through each chip and filled with metal. These are **through-silicon vias**, or TSVs. An HBM4 stack has [more than 20,000](https://www.servethehome.com/sk-hynix-hbm-packaging-at-hot-chips-2026/). Most of them carry power, control signals and spare paths, and not only data.

**3. Sit beside the processor.** Stack and processor share a small slab of silicon, the **interposer**. Its wires are made like the wires of a chip, so thousands fit side by side, and each is only a few millimetres long.

At the bottom is the **base die**. It is a logic chip that runs the stack and talks to the processor. From HBM4 on, large customers can [order their own version](https://semiengineering.com/hbm4-sticks-with-microbumps-postponing-hybrid-bonding/).

## Why AI needs it

An AI chip has thousands of multipliers. They are useless while they wait for numbers.

When a language model writes one word, it has to read almost all of its weights from memory. Take a model of 70 GB:

- from one DDR5 module at 51 GB/s: 70 ÷ 51 ≈ **1.4 seconds for each word**;
- from one HBM4 stack at 2,048 GB/s: 70 ÷ 2,048 ≈ **0.03 seconds**.

(The model would need more than one 64 GB stack. Real AI chips carry several, and the speeds add up.) These are best cases, since no memory runs at its peak all the time. For more on this limit see [Eight Memories Compared]({{ '/vlsi/memory-technologies-compared/' | relative_url }}).

## The reason people forget: energy

A short wire takes less energy to drive than a long one. Google engineers listed the cost of moving 64 bits, in picojoules: [about 1,300 from ordinary DDR memory and 250 to 450 from HBM2](https://doi.org/10.1109/ISCA52012.2021.00010).

Now suppose we moved 2,048 GB/s both ways:

- 2,048 GB/s is 256 billion pieces of 64 bits every second;
- over DDR: 256 billion × 1,300 pJ ≈ **333 watts**;
- over HBM2: **64 to 115 watts**.

A whole AI chip has a budget of several hundred watts. Spending 333 of them only on fetching would leave little for thinking. These energy figures are for older generations, and both kinds have improved since. But the lesson holds: at this speed, distance is heat.

<!--ad-->

## What HBM does not fix

HBM is often called "faster memory". That is half true. It moves more data each second. It does *not* answer a single question much sooner, because the cell inside is still DRAM.

We measured the difference between the two on an ordinary cloud server with normal DDR memory:

| Test on the same memory | Result |
|---|---|
| Read 512 MB in order | 11 GB/s |
| Read one place, which tells you the next place, and so on | 0.34 GB/s |

It is the same hardware, and **32 times slower**. In the second test the processor waits about 190 ns for each answer (the time to look up the address is included) before it can ask again. Two thousand extra wires would not help, since only a few are in use at any time.

So HBM suits work that reads large blocks in a known order, like AI and physics simulation. A database that jumps from place to place gains far less.

There are other costs:

- **Price and supply.** It needs many good thin chips, TSVs and careful stacking. One bad layer can spoil a stack.
- **Heat.** The stack is a pile of blankets next to a hot processor, and DRAM loses its charge faster when it is warm.
- **No upgrades.** It is sealed in when the package is made.

## The generations

| | HBM2E | HBM3 | HBM3E | HBM4 |
|---|---|---|---|---|
| Data wires | 1,024 | 1,024 | 1,024 | 2,048 |
| Data rate per stack | [460 GB/s](https://www.servethehome.com/sk-hynix-hbm-packaging-at-hot-chips-2026/) | 717 GB/s | 1,024 GB/s | 2,048 GB/s |

These are SK hynix's figures for its own parts. Others differ a little. HBM4 doubled the wires and kept each one calm. The next step, HBM4E, raises the speed of each wire. SK hynix says its version passes [16 Gb/s](https://news.skhynix.com/en/mass-production-hbm4e/), and we looked at it in our [28 December article]({{ '/industry/sk-hynix-hbm4e-8-high-mass-production/' | relative_url }}).

After that the tiny solder bumps between the chips become the limit. **Hybrid bonding** joins copper directly to copper, without bumps. It was planned for HBM4 but [has been put off](https://semiengineering.com/hbm4-sticks-with-microbumps-postponing-hybrid-bonding/), because the industry agreed on a slightly taller stack (775 µm) and bumps still fit.

## Which memory fits which job?

- **General computing, large and upgradable:** DDR5.
- **Phones and thin laptops:** LPDDR, a low-power relative of DDR.
- **Graphics at a fair price:** GDDR.
- **Huge flow of data where cost comes second:** HBM.

Many AI servers use two kinds: HBM for the data in use, and DDR or LPDDR for the rest.

## Check yourself

<details markdown="1"><summary>A chip has six HBM stacks, each with 1,024 wires at 9.6 Gb/s. What is the total data rate?</summary>

One stack: 1,024 × 9.6 ÷ 8 = 1,229 GB/s. Six stacks: about 7,370 GB/s, or 7.4 TB/s.
</details>

<details markdown="1"><summary>Why not run 2,048 wires at 48 Gb/s, and have both?</summary>

Very fast wires need larger driver circuits, more careful timing and more energy for each bit. With thousands of them in a small space, the area and heat would be too much. HBM is attractive because each wire can be simple and slow.
</details>

<details markdown="1"><summary>Will HBM make a web browser faster?</summary>

Hardly. A browser makes many small, unpredictable requests. It waits for answers and does not run out of bandwidth.
</details>

## What to remember

1. HBM is ordinary DRAM, stacked, with a very wide connection.
2. Wires × speed ÷ 8 gives the data rate of any memory.
3. Short wires save energy, and at AI speeds that matters as much as the data rate.
4. HBM gives you more data each second. It does not give you a faster first answer.

**Next step:** see how one DRAM cell stores a bit in our free [DRAM guide]({{ '/learning/guides/dram/' | relative_url }}), or take a package apart in the [3D chip explorer]({{ '/learning/chip-explorer/' | relative_url }}).

<div class="sources" markdown="1">
## Sources and further reading

- Tom's Hardware: [JEDEC finalizes HBM4 memory standard](https://www.tomshardware.com/uk/pc-components/ram/jedec-finalizes-hbm4-memory-standard-with-major-bandwidth-and-efficiency-upgrades), April 2025.
- Tom's Hardware: [GDDR7 graphics memory standard published by JEDEC](https://www.tomshardware.com/pc-components/gpus/gddr7-graphics-memory-standard-published-by-jedec-next-gen-graphics-cards-to-get-up-to-192-gbs-of-bandwidth-per-device), March 2024.
- Kingston: [DDR5 memory standard, an introduction](https://www.kingston.com/en/memory/ddr5-overview) (module width and speeds).
- Semiconductor Engineering: [HBM4 sticks with microbumps, postponing hybrid bonding](https://semiengineering.com/hbm4-sticks-with-microbumps-postponing-hybrid-bonding/).
- ServeTheHome: [SK hynix HBM packaging at Hot Chips 2026](https://www.servethehome.com/sk-hynix-hbm-packaging-at-hot-chips-2026/).
- N. Jouppi and others: [Ten lessons from three generations shaped Google's TPUv4i](https://doi.org/10.1109/ISCA52012.2021.00010), ISCA 2021 (energy per 64 bits).
- SK hynix: [HBM4E mass production](https://news.skhynix.com/en/mass-production-hbm4e/), 27 December 2026.
- Measurement: a small C program on a cloud server (Intel Xeon, 2.8 GHz), 512 MB of data, one core, best of several runs.
</div>

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
