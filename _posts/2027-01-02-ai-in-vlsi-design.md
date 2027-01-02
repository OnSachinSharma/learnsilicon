---
title: "AI in VLSI Design: What It Really Does at Each Step"
seo_title: "AI in VLSI Design: Uses at Each Step, Tested"
description: "How artificial intelligence and machine learning are used in chip design today, step by step from RTL to the factory. With an honest look at the famous AlphaChip dispute, and a small search experiment of our own."
categories: [vlsi]
tags: [ai, eda, ai-hardware, physical-design, verification, synthesis]
---

Imagine tuning an old radio with forty knobs. Each setting takes six hours to try. An experienced engineer turns the three knobs they trust. A patient machine could try thousands of settings, learn which ones matter, and never get bored.

Much of "AI in chip design" is that patient machine. It is useful, and it is less mysterious than the advertisements suggest.

<!--more-->

<div class="try" markdown="1">
**The short answer**

AI does four different jobs in chip design:

1. **Searching:** trying many tool settings or placements, and learning from the results.
2. **Predicting:** guessing the result of a slow calculation in a moment.
3. **Sorting:** finding patterns in test logs and wafer maps.
4. **Drafting:** writing code, scripts and text.

In all four, something else must prove that the answer is right.
</div>

## The map

<figure class="fig">
<a href="/assets/img/posts/ai-eda-map.svg" title="Open the figure full size"><img src="/assets/img/posts/ai-eda-map.svg" width="560" height="560" alt="Seven steps with the use of AI and the proof. RTL: drafting, proven by tests. Verification: choosing tests and grouping failures, proven by the full regression. Synthesis and placement: searching, proven by reports and checks. Sign-off: predicting, proven by the trusted tool. Masks: predicting, proven by physical simulation. Factory: pattern finding, proven by engineers."></a>
<figcaption>Our own summary. Read the right column first: it is what makes the middle one safe.</figcaption>
</figure>

Let us walk through it.

### RTL: drafting

Language models can write small Verilog modules, scripts and test benches. They still make mistakes that look convincing. We tested this question in detail in [Will AI Replace VLSI Engineers?]({{ '/careers/will-ai-replace-vlsi-engineers/' | relative_url }}).

### Verification: sorting

A large project runs thousands of tests every night. Machine learning helps in two ways. It groups hundreds of failures that have the same cause, and it chooses the tests most likely to touch the code that changed today. Synopsys gives the example of a quick check that [might shrink from 100 tests to 10](https://www.synopsys.com/blogs/chip-design/ai-driven-bug-discovery-coverage-closure-chip-design.html). "Might" is their word. The full set must still run before the chip is sent out.

### Synthesis, placement and routing: searching

Design tools have hundreds of settings. Programs such as Synopsys DSO.ai and Cadence Cerebrus start many runs, compare the results, and choose the next settings. The makers report large numbers, for example [a hundred chips sent to the factory and up to 15% less power](https://bits-chips.com/article/machines-that-think-the-design-loop/). These are claims by the sellers. The same article found no public data that lets an outsider check them.

### Sign-off: predicting

A full timing or voltage-drop analysis can take hours. A trained model can guess the result in seconds, so that the engineer sees trouble early. The guess guides the work. It does not replace the final check.

### Masks: predicting

Light bends around the tiny shapes on a mask, so the mask must be drawn "wrong" in order to print right. The calculation is enormous: a set of masks can take [30 million hours of processor time](https://nvidianews.nvidia.com/news/tsmc-synopsys-nvidia-culitho). Nvidia, TSMC and Synopsys moved it to GPUs and report speedups of 40 to 60 times. Note where that gain comes from. **Most of it is ordinary computing on better hardware.** The AI step gives a good first guess and adds [another factor of two](https://nvidianews.nvidia.com/news/tsmc-synopsys-nvidia-culitho). Then a strict physical method finishes the work.

### The factory: sorting

Failed chips often form patterns on the wafer: a ring, a scratch, one bad corner. Image recognition sorts such maps quickly. A person still has to find the machine that made the scratch.

<!--ad-->

## We tried the searching ourselves

You do not need an expensive tool to see how this works. We took a small 16-bit arithmetic unit and the free synthesis program ABC.

ABC improves a circuit by a **recipe**, a list of small clean-up steps. There are seven steps to choose from in our test, and each recipe has twelve. That makes 7<sup>12</sup>, almost 14 billion recipes. People usually run one well-known standard recipe.

We measured *size × depth* of the circuit, where smaller is better, and compared three ways:

| Method | Recipes tried | Best result |
|---|---|---|
| The standard recipe, by experts | 1 | 0 (our reference) |
| Random recipes | 720 | 4.8% better |
| Evolution: keep the best, mix them, repeat | 720 | 5.0% better |

<figure class="fig">
<a href="/assets/img/posts/ai-eda-search.svg" title="Open the figure full size"><img src="/assets/img/posts/ai-eda-search.svg" width="560" height="400" alt="Histogram of 720 random recipes. Most are within one percent of the standard recipe. About one fifth are three percent better or more. Some are ten percent worse."></a>
<figcaption>Every random recipe against the standard one. Left of the red line is better.</figcaption>
</figure>

What this small test teaches:

1. **Searching works.** About five percent for about a minute of computer time and no human effort is a fair deal. On a real chip, five percent matters.
2. **The learning added little.** Evolution was only slightly better than pure luck with the same number of tries. Always ask: *better than what?* A clever method must beat a simple one that gets the same computer time.
3. **The result has no reason.** The best recipe is a strange list of steps. It works for this circuit, and nobody can say why, or whether it suits the next one.

One circuit and one goal are not proof about large commercial tools. But the three questions above fit every advertisement you will read.

## The AlphaChip dispute: a lesson in evidence

In 2021 Google researchers wrote in *Nature* that a learning program could place the large blocks of a chip, in hours, as well as human experts or better. It is the most famous result in the field, and the most disputed.

**What Google says:** the method, now called AlphaChip, was used in [three generations of its TPU chips, for 10, then 15, then 25 blocks](https://arxiv.org/html/2411.10053v1). The authors say that critics did not train the program first and gave it too little computer time.

**What the critics say:** a group at UC San Diego rebuilt the method and tested it in public. In the latest version of their study, from March 2026, a much older method, **simulated annealing**, and human experts [still give better results, with far less computing](https://arxiv.org/html/2302.11014v3). In one example they estimate about 19,000 processor hours against 11.

Both sides have reasons to believe what they say. Google's chips are real, but the data inside Google cannot be checked by others. The public tests can be checked, but they use older technologies and different training.

For a student the lesson is not who won. It is this: **a result that cannot be repeated by others stays a claim.** Look for shared data, a fair comparison, and equal computer time.

## Why AI does not simply design the whole chip

- **Errors are expensive.** A wrong word in an essay is annoying. A wrong wire in a chip costs months.
- **Data is secret.** A language model learned from millions of public texts. Good chip designs are not public.
- **The goal must be given.** A search finds what you ask for. Deciding what to ask, such as speed, power, price or date, is the real design decision.

## What should you learn?

1. **The flow itself.** You cannot judge an AI's answer about timing if you cannot read a timing report.
2. **Python and a little statistics.** Much of this work is collecting results and comparing them fairly.
3. **Basic machine learning.** Regression, trees and simple search methods come before neural networks.
4. **A small project.** Repeat our experiment: take a Verilog module, try different recipes in Yosys and ABC, and plot what you find.

## Check yourself

<details markdown="1"><summary>A tool finds 10% lower power after 5,000 runs. What two questions should you ask?</summary>

Compared with what starting point? An untuned design is easy to improve. And what would 5,000 random runs, or one experienced engineer with the same time, have achieved?
</details>

<details markdown="1"><summary>Why may AI choose tests during the week, but not before tape-out?</summary>

Choosing tests saves time by leaving some out, so it may miss a bug. During the week you can find it the next day. After tape-out it is in the silicon.
</details>

<details markdown="1"><summary>In mask making, why does a physical calculation follow the AI's guess?</summary>

The AI gives a shape that is probably nearly right. The physical method corrects it and shows that it prints within the limits. A good first guess just means fewer corrections.
</details>

## What to remember

1. AI in VLSI means searching, predicting, sorting and drafting.
2. Every use needs an independent check.
3. Ask "better than what, and with how much computing?"
4. Much of the speed comes from GPUs and simple search, and not only from learning.

**Next step:** see the steps of a real design in the free [RTL to GDSII guide]({{ '/learning/guides/rtl-to-gdsii/' | relative_url }}), or install the tools with our [free VLSI tools walk]({{ '/vlsi/free-vlsi-tools-code-to-layout/' | relative_url }}).

<div class="sources" markdown="1">
## Sources and further reading

- A. Goldie, A. Mirhoseini, J. Dean: [That chip has sailed](https://arxiv.org/html/2411.10053v1), arXiv, November 2024 (Google's side).
- C.-K. Cheng, A. Kahng and others: [An updated assessment of reinforcement learning for macro placement](https://arxiv.org/html/2302.11014v3), arXiv, version of 10 March 2026 (the critics' side).
- Communications of the ACM: [Updates spark uproar](https://cacm.acm.org/news/updates-spark-uproar), a report on the dispute.
- Bits & Chips: [Machines that think: the design loop](https://bits-chips.com/article/machines-that-think-the-design-loop/), 2026 (vendors' claims and their limits).
- Synopsys: [AI-driven bug discovery and coverage closure](https://www.synopsys.com/blogs/chip-design/ai-driven-bug-discovery-coverage-closure-chip-design.html), 2026.
- Nvidia: [TSMC and Synopsys bring computational lithography platform to production](https://nvidianews.nvidia.com/news/tsmc-synopsys-nvidia-culitho), 2024.
- Our experiment: ABC inside Yosys 0.33, a 16-bit unit with eight operations. The reference is the known "resyn2" list. We ran three series of 240 recipes for each method. Size is the number of AND nodes, and depth is the number of levels.
</div>

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
