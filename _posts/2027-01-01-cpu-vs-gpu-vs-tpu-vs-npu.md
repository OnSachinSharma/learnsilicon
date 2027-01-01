---
title: "CPU vs GPU vs TPU vs NPU: One Job, Four Kinds of Chip"
seo_title: "CPU vs GPU vs TPU vs NPU: Simple Comparison"
description: "What really separates a CPU, GPU, TPU and NPU, explained through one job that all four can do: multiplying two large tables of numbers. With our own measurements, simplified chip plans, and the TOPS trap to avoid when you compare them."
categories: [vlsi]
tags: [ai-hardware, ai-chips, gpu, systolic-array, google-tpu]
---

Suppose 10,000 envelopes need stamps. You could ask one brilliant professor, who works fast and can handle any surprise. You could ask a hall full of students, each with one stamp. Or you could build a stamping machine, which does nothing else.

The professor is a CPU. The hall of students is a GPU. The machine is a TPU or an NPU. This article turns that picture into real numbers.

<!--more-->

<div class="try" markdown="1">
**The short answer**

| Chip | Full name | Built for | Where you meet it |
|---|---|---|---|
| CPU | central processing unit | any program, one step after another | every computer and phone |
| GPU | graphics processing unit | the same step on thousands of items at once | gaming PCs, AI data centres |
| TPU | tensor processing unit | the matrix maths of neural networks | Google's data centres |
| NPU | neural processing unit | running trained AI models on little power | new phones and laptops |

From top to bottom, each chip does fewer kinds of work. In return it does its own kind with less waste.
</div>

## The one job that matters

A neural network spends most of its time multiplying **matrices**, which are tables of numbers. To get one number of the answer you take a row from the first table and a column from the second. You multiply them pair by pair and add up the results.

One multiply followed by one add is called a **MAC** (multiply-accumulate). Two tables of size *n* × *n* need *n* × *n* × *n* MACs. For *n* = 4,096, that is about 69 billion.

Two things make this job special:

- **Most of the steps do not depend on each other.** They can be done at the same time.
- **The order is known in advance.** There are no surprises and no decisions.

Chips differ in how much they use these two facts.

## Look inside

<figure class="fig">
<a href="/assets/img/posts/xpu-four-plans.svg" title="Open the figure full size"><img src="/assets/img/posts/xpu-four-plans.svg" width="560" height="600" alt="A CPU has a few large cores with much control and cache. A GPU has many small workers. A TPU has one large grid of multipliers with on-chip memory and little control. An NPU is a block beside the CPU and GPU in a phone or laptop chip."></a>
<figcaption>Simplified plans, not to scale. Look at how much of each chip does arithmetic.</figcaption>
</figure>

**CPU.** Ordinary programs are full of decisions: if this, do that. A CPU spends much of its area guessing what comes next and keeping data close, so that one chain of steps finishes soon. It runs [a few tens of threads at once](https://docs.nvidia.com/cuda/cuda-programming-guide/01-introduction/introduction.html). (A thread is one chain of steps.)

**GPU.** A GPU accepts that each thread will be slower, and runs [thousands of them together](https://docs.nvidia.com/cuda/cuda-programming-guide/01-introduction/introduction.html). More of its transistors calculate, and fewer manage. It was made for pictures, where millions of dots need the same sum. Neural networks happen to have the same shape. Modern GPUs also contain special matrix units, so they have borrowed part of the TPU idea.

**TPU.** Google's first TPU, in use since 2015, went further. Its heart is a grid of [256 × 256 = 65,536 small multipliers](https://arxiv.org/pdf/1704.04760). Control logic takes only about 2% of the chip.

**NPU.** An NPU uses the same idea at a small size. It is usually not a separate chip. It is a block inside the main chip of your phone or laptop. Microsoft describes it as [using less energy for AI work than a CPU or GPU](https://learn.microsoft.com/en-us/windows/ai/npu-devices/). That matters when you run on a battery.

"TPU" is Google's name for its own chips. "NPU" is a general name that many makers use, and their designs differ.

## The trick inside the grid

Fetching a number from memory costs far more energy than multiplying it. So the grid fetches each number once and uses it many times.

Numbers enter at the edge. On every clock tick each cell multiplies, adds, and passes its numbers to the next cell. They move through the grid in a steady beat, like blood pushed by the heart. That is why it is called a **systolic array**: systole is the moment when the heart squeezes.

Try the smallest useful case, a 3 × 3 grid multiplying two 3 × 3 tables, where each cell keeps its own answer:

- Work to do: 3 × 3 × 3 = **27 MACs**.
- One multiplier working alone needs **27 ticks**.
- The grid needs 3*n* − 2 = **7 ticks**.

Nine cells did not give a nine-times gain, because the corner cells wait for the first numbers to arrive. With a steady stream of work that waiting almost disappears. A large grid is fast when it is kept full, and wasteful when it is not.

<!--ad-->

## We timed it

We multiplied two 4,096 × 4,096 tables on one ordinary cloud processor (Intel Xeon, 4 cores). Then we added the best possible times of other chips, worked out from their data sheets.

<figure class="fig">
<a href="/assets/img/posts/xpu-matrix-time.svg" title="Open the figure full size"><img src="/assets/img/posts/xpu-matrix-time.svg" width="560" height="470" alt="Measured on a processor: plain Python about 94 minutes, simple C 42 seconds, math library on one core 1.1 seconds, on four cores 0.30 seconds. Data sheet best case: laptop NPU 1.7 milliseconds, first TPU 1.5, H100 GPU 0.07, Ironwood TPU 0.03."></a>
<figcaption>Python was timed on a smaller table and scaled up, and so was C. The green bars are limits that real programs do not reach.</figcaption>
</figure>

Two lessons are hidden in this chart.

**The software matters as much as the chip.** The first four bars are the *same* processor. Going from plain Python to a good library on four cores made it more than 10,000 times faster. So before you buy a new chip, check how well you use the one you have.

**The orange and green bars are not a race.** We measured the orange ones with precise 32-bit numbers. The green ones are paper limits with rough 8-bit numbers. This brings us to the biggest trap in the subject.

## The TOPS trap

Chip makers advertise **TOPS**: trillions of operations per second. Three questions tell you whether two figures can be compared.

**1. How many bits?** Smaller numbers need smaller multipliers, so the count goes up. Google lists its Ironwood TPU at [2,307 trillion operations in 16-bit and 4,614 in 8-bit](https://docs.cloud.google.com/tpu/docs/tpu7x). It is the same chip. For the newer [TPU 8i](https://cloud.google.com/blog/products/compute/tpu-8t-and-tpu-8i-technical-deep-dive), Google gives a 4-bit figure of 10,100 trillion.

**2. Does it skip zeros?** Nvidia's page for the H100 says [3,958 TOPS in 8-bit, "with sparsity"](https://www.nvidia.com/en-us/data-center/h100/). That assumes half the numbers are zero and can be skipped. Without that help it is half as much, 1,979. We used the smaller figure.

**3. Can memory keep up?** A chip that waits for data does nothing. When an AI model writes text for one person, memory speed usually sets the limit, not TOPS. We worked through this in [Eight Memories Compared]({{ '/vlsi/memory-technologies-compared/' | relative_url }}).

| Chip | Advertised peak | Conditions | Memory speed |
|---|---|---|---|
| Laptop NPU (Snapdragon X2 Elite) | [80 TOPS](https://www.techspot.com/news/111995-snapdragon-x2-laptops-reach-retail-aggressive-memory-display.html) | low-precision integers | shared with the laptop |
| TPU v1, 2015 | [92 TOPS](https://arxiv.org/pdf/1704.04760) | 8-bit | 34 GB/s |
| H100 GPU | [3,958 TOPS](https://www.nvidia.com/en-us/data-center/h100/) | 8-bit, with sparsity | 3,350 GB/s |
| Ironwood TPU | [4,614 TFLOPS](https://docs.cloud.google.com/tpu/docs/tpu7x) | 8-bit floating point | 7,380 GB/s |

Look at the first two rows. On paper, a 2026 laptop's NPU is close to the chip Google put in its data centres in 2015. Paper is the right word, because the two were never run on the same task here.

## Why not use the fastest one for everything?

Because speed on one job is bought by giving up others.

- **A TPU cannot run your browser.** It needs a CPU beside it to feed it work.
- **An NPU runs only what it supports.** Many handle [only low-precision whole numbers](https://learn.microsoft.com/en-us/windows/ai/npu-devices/), so a model must first be converted. Unsupported parts go back to the CPU or GPU.
- **A GPU uses a lot of power.** An H100 is rated at [up to 700 W](https://www.nvidia.com/en-us/data-center/h100/).
- **A CPU is rarely the fastest, but it is always needed.** Something has to make the decisions.

So the real answer is usually "several of them". Your phone uses its CPU to open the camera app, its GPU to draw the screen, and perhaps its NPU to sharpen the picture.

<figure class="fig">
<a href="/assets/img/posts/xpu-which-one.svg" title="Open the figure full size"><img src="/assets/img/posts/xpu-which-one.svg" width="560" height="450" alt="Flow chart. Mostly decisions and files: CPU. On a battery without internet: NPU. Training or trying new ideas: GPU. One big model served to many people in Google's cloud: TPU or GPU, test both. Otherwise start with a GPU and measure."></a>
<figcaption>A first guess. A test with your own program always beats a chart.</figcaption>
</figure>

## Check yourself

<details markdown="1"><summary>An NPU offers 80 TOPS. A GPU offers 60 TOPS in 16-bit. Which is faster?</summary>

You cannot tell. The NPU figure is probably for 8-bit numbers. You also need the memory speed, and whether your model runs on the NPU at all.
</details>

<details markdown="1"><summary>How many ticks does an 8 × 8 grid need to multiply two 8 × 8 tables, if each cell keeps its answer?</summary>

3 × 8 − 2 = 22 ticks, for 512 MACs. One multiplier alone would need 512 ticks.
</details>

<details markdown="1"><summary>Why does a CPU give so much area to cache and control, if arithmetic is the real work?</summary>

Ordinary programs make many decisions and jump around in memory. Without guessing and nearby data, the arithmetic units would spend most of their time waiting.
</details>

## What to remember

1. CPU: any job. GPU: one step on thousands of items. TPU and NPU: matrix maths.
2. The specialised chips win by spending area on arithmetic and by reusing each number they fetch.
3. Compare TOPS only at the same number of bits, without sparsity, and look at memory speed too.
4. Good software on an ordinary chip can be worth a factor of thousands.

**Next step:** build the grid yourself with our free [AI Hardware Foundations guide]({{ '/learning/guides/ai-hardware-foundations/' | relative_url }}), or read why [custom AI chips are catching up with GPUs]({{ '/industry/custom-ai-chips-overtake-gpus-2027/' | relative_url }}).

<div class="sources" markdown="1">
## Sources and further reading

- Jouppi N. P. et al.: [In-Datacenter Performance Analysis of a Tensor Processing Unit](https://arxiv.org/pdf/1704.04760), ISCA 2017.
- Nvidia: [CUDA Programming Guide, introduction](https://docs.nvidia.com/cuda/cuda-programming-guide/01-introduction/introduction.html) (CPU and GPU compared) and [H100 product page](https://www.nvidia.com/en-us/data-center/h100/).
- Google Cloud: [Ironwood (TPU7x) documentation](https://docs.cloud.google.com/tpu/docs/tpu7x) and [TPU 8t and 8i technical deep dive](https://cloud.google.com/blog/products/compute/tpu-8t-and-tpu-8i-technical-deep-dive), 2026.
- Microsoft Learn: [Develop for NPU devices](https://learn.microsoft.com/en-us/windows/ai/npu-devices/).
- TechSpot: [Snapdragon X2 laptops reach retail](https://www.techspot.com/news/111995-snapdragon-x2-laptops-reach-retail-aggressive-memory-display.html), 2026.
- Our timing: Intel Xeon at 2.1 GHz, 4 cores, in a shared cloud machine. Python at *n* = 128 (0.012 billion MACs per second). C at *n* = 1,024, compiled without vector instructions (1.64 billion). NumPy 2.5 at *n* = 4,096 (1.11 s on one core, 0.30 s on four). Middle or best of three runs, so expect other values on your machine.
- Best-case times are 2 × 4,096³ operations divided by the peak rate.
</div>

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
