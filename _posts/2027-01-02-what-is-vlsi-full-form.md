---
title: "What Is VLSI? Full Form, Generations and Uses, in Plain Words"
seo_title: "VLSI Full Form and Meaning, Explained Simply"
description: "VLSI stands for Very Large Scale Integration: putting a very large number of transistors on one chip. What the words mean, how we got there, where VLSI is used, which computer generation it belongs to, and how big a 'large' design really is."
categories: [vlsi]
tags: [vlsi, semiconductors, cmos, careers, asic]
---

Pick up your phone. Inside is a chip smaller than a postage stamp, and it holds billions of switches. Nobody soldered them one by one. They were all made together, on one piece of silicon.

The craft of designing and making such chips is called VLSI.

<!--more-->

<div class="try" markdown="1">
**The short answer**

**VLSI stands for Very Large Scale Integration.** It means building a very large number of transistors, and the wires between them, on a single chip.

- **Integration:** putting many parts together as one piece.
- **Scale:** how many parts.
- **Very large:** from tens of thousands at the start to billions today.

Almost every chip in a phone, computer, car or satellite is a VLSI chip.
</div>

## One word you need: transistor

A transistor is a tiny switch with no moving parts. A small voltage turns it on or off. Join two of them and you get an **inverter**, which turns a 1 into a 0. Join more and you get gates that add, compare and remember. A processor is a very large number of these simple gates.

So the history of VLSI is mostly the history of one question: *how many switches fit on one chip?*

## The steps before VLSI

| Name | Full form | Rough size | Time |
|---|---|---|---|
| SSI | Small Scale Integration | [about ten devices](https://en.wikipedia.org/wiki/Very-large-scale_integration) | early 1960s |
| MSI | Medium Scale Integration | [hundreds of gates](https://en.wikipedia.org/wiki/Very-large-scale_integration) | late 1960s |
| LSI | Large Scale Integration | [a thousand gates or more](https://en.wikipedia.org/wiki/Very-large-scale_integration) | 1970s |
| **VLSI** | Very Large Scale Integration | tens of thousands of transistors, and now billions | late 1970s to today |
| ULSI | Ultra Large Scale Integration | millions of transistors | a term of the 1980s and 1990s |

Books disagree about the exact limits, so do not worry if your textbook has other numbers. In an exam, use its table. In real life people stopped inventing new names. The word VLSI stayed and covers everything above LSI.

Each name was once impressive. In 1971 Intel's first microprocessor, the 4004, had [2,300 transistors](https://www.intel.com/content/www/us/en/history/museum-story-of-intel-4004.html). In 2024 Nvidia announced a GPU with [208 billion](https://www.nvidia.com/en-us/data-center/technologies/blackwell-architecture/), spread over two pieces of silicon in one package.

Try the sum. 208 billion ÷ 2,300 is about 90 million. That is the same as doubling 26 times in 53 years, so **one doubling about every two years**. This is the famous pattern called Moore's law.

## How big is "large"? We counted

Numbers like these are hard to feel. So we took some small designs, let a free tool (Yosys) turn them into gates, and counted the transistors.

<figure class="fig">
<a href="/assets/img/posts/vlsi-scale.svg" title="Open the figure full size"><img src="/assets/img/posts/vlsi-scale.svg" width="560" height="430" alt="Transistors on a logarithmic scale. Inverter 2, 1-bit full adder 36, 32-bit adder 1,140, Intel 4004 2,300, 32-bit multiplier 43,492, small RISC-V processor about 79,000, Nvidia Blackwell 208 billion."></a>
<figcaption>Each grey line is a thousand times more than the one before.</figcaption>
</figure>

Three things stand out.

- **One 32-bit adder needs 1,140 transistors.** That is half of an Intel 4004.
- **One 32-bit multiplier needs about 43,000.** This single block is already VLSI by the old definition, and it takes one line of code to describe.
- **A small complete processor needs about 79,000.** It is an open RISC-V design, called PicoRV32. You can read its code in an evening or two. It would fit into Nvidia's chip more than two million times.

No person can draw 79,000 transistors by hand, and certainly not 208 billion. That is why VLSI is as much about *method* as about silicon: write code, let tools build the gates, and check everything many times.

## How a chip is made

<figure class="fig">
<a href="/assets/img/posts/vlsi-chain.svg" title="Open the figure full size"><img src="/assets/img/posts/vlsi-chain.svg" width="560" height="330" alt="Five steps: specification, design, manufacture, package and test, product."></a>
<figcaption>Green steps happen on computers. Orange steps happen in factories.</figcaption>
</figure>

Design and manufacture are usually done by different companies. Nvidia, Qualcomm and AMD design chips but own no chip factory. They are called **fabless**. TSMC makes chips for others and is called a **foundry**. India has had large design teams for decades, and its first factories for making and packaging chips are now being built.

To see the design step in detail, follow [one design through the ASIC flow]({{ '/vlsi/asic-design-flow-rtl-to-gdsii/' | relative_url }}) or read the free [RTL to GDSII guide]({{ '/learning/guides/rtl-to-gdsii/' | relative_url }}).

<!--ad-->

## Where VLSI is used

- **Phones:** the processor, memory, radio, camera sensor and battery control are all separate VLSI designs or blocks.
- **Computers and AI:** CPUs, GPUs and memory.
- **Cars:** braking, airbags, battery management, cameras.
- **Medicine:** hearing aids, pacemakers, scanners.
- **Space and defence:** chips hardened against radiation.
- **Everyday things:** bank cards, washing machines, smart meters.

## Questions people ask

**What is the full form of VLSI in computer science?** The same: Very Large Scale Integration. In a computer course it usually comes up as the technology that made the microprocessor possible.

**Which generation of computers uses VLSI?** The [fourth generation](https://opentextbc.ca/computerstudies/chapter/classification-of-generations-of-computers/), from the 1970s on. Before it came vacuum tubes (first), transistors (second) and early integrated circuits (third). Many books put ULSI in the fifth generation.

**Is VLSI hardware or software?** The product is hardware. But much of the daily work is writing code, because engineers describe circuits in languages such as Verilog, and use scripts to run their tools.

**Is VLSI the same as an IC?** Every VLSI chip is an integrated circuit (IC). Not every IC is VLSI. A simple chip with four NAND gates is an IC of the SSI class.

**Is VLSI the same as embedded systems?** No. VLSI makes the chip. Embedded engineers build products with it. We compare the two in [VLSI vs Embedded Systems]({{ '/careers/vlsi-vs-embedded-systems/' | relative_url }}).

**Which students can enter VLSI?** Mostly electronics, electrical and computer engineering, and also physics. What counts is digital logic, basic circuits, and for many roles some programming.

## Check yourself

<details markdown="1"><summary>A chip has 50,000 transistors. Is it SSI, MSI, LSI or VLSI?</summary>

By the usual definition it is VLSI, which starts at around ten thousand transistors or more. By today's standards it is a very small one.
</details>

<details markdown="1"><summary>If the number of transistors doubles every two years, how much does it grow in 20 years?</summary>

20 years is 10 doublings, so 2<sup>10</sup> = 1,024 times.
</details>

<details markdown="1"><summary>Why not join many small chips on a board instead?</summary>

Signals between chips travel through larger wires and pins. That is slower, uses more power and takes more space. Every solder joint can also fail. Putting everything on one chip solves these problems together.
</details>

## What to remember

1. VLSI means Very Large Scale Integration: a very large number of transistors on one chip.
2. The order is SSI, MSI, LSI, VLSI. ULSI is rarely used now.
3. It belongs to the fourth generation of computers, and it is still what we use.
4. Good methods and tools, and not only small transistors, make such chips possible.

**Next step:** start with one switch in our free [CMOS inverter guide]({{ '/learning/guides/cmos-inverter/' | relative_url }}), or look at the whole field in the [VLSI career roadmap]({{ '/learning/guides/vlsi-career-roadmap/' | relative_url }}).

<div class="sources" markdown="1">
## Sources and further reading

- Wikipedia: [Very-large-scale integration](https://en.wikipedia.org/wiki/Very-large-scale_integration) (history and the names of the scales, with its own references).
- C. Mead and L. Conway: *Introduction to VLSI Systems*, Addison-Wesley, 1980. The book that taught a generation to design chips.
- Intel: [The story of the Intel 4004](https://www.intel.com/content/www/us/en/history/museum-story-of-intel-4004.html).
- Nvidia: [Blackwell architecture](https://www.nvidia.com/en-us/data-center/technologies/blackwell-architecture/) (208 billion transistors).
- BCcampus: [Classification of generations of computers](https://opentextbc.ca/computerstudies/chapter/classification-of-generations-of-computers/).
- Our counts: Yosys 0.33, simple CMOS gates, one run per design. The processor is [PicoRV32](https://github.com/YosysHQ/picorv32): 40,504 transistors in its gates, plus 1,597 flip-flops that we counted at 24 transistors each. Another tool or cell library gives other numbers.
</div>

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
