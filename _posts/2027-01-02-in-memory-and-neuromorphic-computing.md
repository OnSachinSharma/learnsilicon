---
title: "In-Memory and Neuromorphic Computing: Two Ways to Stop Moving Data"
seo_title: "In-Memory vs Neuromorphic Computing Explained"
description: "What in-memory computing and neuromorphic computing are, how they differ, and why they are hard. With Ohm's law as the multiplier, a spiking neuron you can follow by hand, and our simulation of what errors do to accuracy."
categories: [vlsi]
tags: [in-memory-computing, neuromorphic, memory, rram, ai-hardware, analog, sram]
---

A cook keeps every ingredient in a shop across the street. For each spoon of salt they cross the road, and then cross it again to put the salt back. The cooking is quick. The walking takes all day.

That is a normal computer. It spends more energy on *moving* numbers than on calculating with them. Two families of chips try to end the walking. One cooks inside the shop. The other cooks only when somebody is hungry.

<!--more-->

<div class="try" markdown="1">
**The short answer**

| | In-memory computing | Neuromorphic computing |
|---|---|---|
| Idea | do the sum where the number is stored | work like nerve cells, only when something happens |
| Saves energy by | not moving the weights | doing nothing most of the time |
| Good at | the matrix maths of neural networks | sensors that wait for rare events |
| Main problem | errors of analog circuits | hard to program, few proven uses |
| Stage in 2026 | products starting, mostly small devices | research systems and first small chips |

The two can be combined, but they are different ideas.
</div>

## The problem in one line

In a well-known comparison, an 8-bit multiply and add costs [0.077 picojoules, and fetching 64 bits from ordinary memory costs about 1,300](https://doi.org/10.1109/ISCA52012.2021.00010). The arithmetic is almost free. The delivery is not.

A neural network is mostly one operation: multiply each input by a stored **weight**, and add everything up. The weights do not change while the network is in use. So why carry them back and forth?

## Part 1: in-memory computing

### Ohm's law is a multiplier

Take a resistor. Put a voltage on it, and the current is

**I = V × G**

where *G* is the conductance, which is 1 divided by the resistance. That is a multiplication, and nature does it for free.

Now connect several resistors to one wire. Their currents join. That is an addition, known as Kirchhoff's law.

<figure class="fig">
<a href="/assets/img/posts/cim-crossbar.svg" title="Open the figure full size"><img src="/assets/img/posts/cim-crossbar.svg" width="560" height="430" alt="A grid with three input rows, three output columns and nine cells. Inputs are voltages, weights are conductances, and the current in each column is the sum of the products."></a>
<figcaption>A 3 × 3 array. Real ones are more like 256 × 256.</figcaption>
</figure>

Try one column. The inputs are 0.1, 0.2 and 0.3 V. The conductances are 10, 20 and 30 µS. The current is

0.1 × 10 + 0.2 × 20 + 0.3 × 30 = 1 + 4 + 9 = **14 µA**.

Three multiplications and two additions took place in one step, inside the memory. An array of 256 × 256 does 65,536 multiplications at once.

Each cell needs something that keeps its conductance: flash memory, phase-change memory, or [RRAM]({{ '/learning/guides/rram/' | relative_url }}).

### What goes wrong

A digital 1 is a 1, even if the voltage is a little low. An analog 14 µA may turn out to be 13.6. Three things disturb it:

1. **Cells are not equal**, and some drift with time and heat.
2. **The result must be turned back into bits.** This needs an analog-to-digital converter (ADC) at the columns. It takes area and power, often a large part of the total.
3. **Negative weights and high precision** need several cells for each weight. IBM's chip described below uses four.

How much error can a neural network bear? We simulated it. We trained a small network to read handwritten digits (97.1% correct). Then we gave every stored weight a random error, and repeated this for 40 imaginary chips.

<figure class="fig">
<a href="/assets/img/posts/cim-accuracy.svg" title="Open the figure full size"><img src="/assets/img/posts/cim-accuracy.svg" width="560" height="400" alt="Average accuracy falls from 97.1 percent with no error to 95.4 at 5 percent error, 89.7 at 10 percent, 66 at 20 percent and 41.9 at 30 percent. The worst chip of 40 falls much faster."></a>
<figcaption>The error is given as a share of the largest weight.</figcaption>
</figure>

- Small errors hardly hurt. With 5% the average is still 95.4%.
- Then it falls quickly. With 20% it is only 66%.
- **Look at the red line.** At 10% error, the average chip reads 90% of the digits, but the worst one only 81%. A company sells the worst chip too, not just the average one.

We tried the ADC as well. With 5 bits the result was as good as with perfect conversion (96.9%). With 3 bits it fell to 87%. So a simple converter can be enough, and this is what makes the idea practical. Larger networks are usually more sensitive than our small one.

### Real chips

IBM built a research chip with [64 cores and phase-change memory, in 14 nm CMOS](https://arxiv.org/pdf/2212.02872). It reached 92.8% on a standard picture test, with up to 9.8 trillion operations per second for each watt.

Start-ups promise more. Mythic claims 120 trillion per watt and EnCharge claims 40. IEEE Spectrum notes that there were [no independent tests of these claims](https://spectrum.ieee.org/analog-ai-chips). The same article mentions Syntiant, which began with analog flash and changed to a fully digital design in 2019.

### The digital version

There is a middle way: put small digital adders right beside [SRAM cells]({{ '/learning/guides/6t-sram/' | relative_url }}). It saves less energy than analog, but the results are [exact, and no ADC is needed](https://arxiv.org/html/2411.06079v2). One such block in a 3 nm process reached [32.5 trillion operations per watt](https://arxiv.org/html/2411.06079v2). For many companies this is the safer step.

<!--ad-->

## Part 2: neuromorphic computing

"Neuromorphic" means "shaped like nerves". The brain runs on [roughly 20 watts](https://www.ucl.ac.uk/news/2026/sep/analysis-your-brain-runs-20-watts-could-brain-inspired-computing-do-same), and most of its cells are silent at any moment.

### A neuron you can follow by hand

The usual model is called **leaky integrate-and-fire**. Think of a bucket with a small hole:

- each input pours in some water;
- the hole lets a little out all the time;
- when the water reaches the mark, the bucket tips over. It sends one **spike**, and starts again empty.

<figure class="fig">
<a href="/assets/img/posts/neuron-spikes.svg" title="Open the figure full size"><img src="/assets/img/posts/neuron-spikes.svg" width="560" height="330" alt="The level of a neuron over time. Four inputs close together push it over the limit and it fires. Single inputs leak away without a spike."></a>
<figcaption>Our simulation. Ten inputs, two output spikes.</figcaption>
</figure>

Four inputs close together make it fire. A single input is forgotten. So this neuron reacts to *timing*, and not only to amounts.

A chip built this way has no steady beat that drives every part. A neuron that receives nothing does nothing. If a camera looks at an empty corridor all night, such a chip is almost asleep.

### Real systems

The largest is **Hala Point**, built by Intel and installed at Sandia National Laboratories in the United States. It has [1.15 billion artificial neurons on 1,152 chips, in a box the size of a microwave oven](https://newsreleases.sandia.gov/artificial_neuron/). It is a research machine.

Small chips are beginning to reach products. Innatera's Pulsar is planned for a [baby monitor in 2027](https://spectrum.ieee.org/neuromorphic-gadgets). BrainChip's Akida is used in trial glasses for people with epilepsy. Aaroh Labs, near Pune, is working on a smoke detector that should run for five years on a battery.

### The honest view

Sellers speak of 100 to 500 times less energy. But these savings [have not been thoroughly measured](https://spectrum.ieee.org/neuromorphic-gadgets), and one expert in the field says that no neuromorphic chip can compete with GPUs in a data centre today. There are two main reasons:

- **Ordinary training does not fit.** A spike is either there or not, and the usual learning method needs smooth changes.
- **The gain depends on silence.** If the input is always busy, as in a stream of text, there is nothing to sleep through.

## Which one should you study?

| You like | Look at | Start with |
|---|---|---|
| analog circuits | in-memory arrays, ADCs | current mirrors, amplifiers, matching |
| memory | RRAM, SRAM with computing | one cell, then a small array in ngspice |
| digital design | digital in-memory blocks, event-driven logic | adder trees, clock gating |
| programming and AI | spiking networks | a single neuron in Python |

India has active research here too. In 2024 a team at IISc Bengaluru showed in *Nature* a memory film with [about 16,500 different conductance levels](https://iisc.ac.in/events/neuromorphic-platform-presents-huge-leap-forward-in-computing-efficiency/), where most devices manage far fewer. Both subjects suit a master's or PhD project, since many basic questions are open.

## Check yourself

<details markdown="1"><summary>In the worked example, the third cell drifts from 30 to 27 µS. What is the new current, and how large is the error?</summary>

0.3 × 27 = 8.1, so the total is 1 + 4 + 8.1 = 13.1 µA. That is 0.9 µA too low, or about 6%.
</details>

<details markdown="1"><summary>Why is in-memory computing less useful for a model that does not fit on the chip?</summary>

Then the weights have to be loaded from outside again and again, and writing them into the array costs energy too. The walking across the street is back.
</details>

<details markdown="1"><summary>A microphone waits for one spoken word. Which idea fits best?</summary>

Neuromorphic, or any design that sleeps until something happens. Most of the time there is silence, and that is when it saves energy.
</details>

## What to remember

1. Moving data costs more than calculating.
2. In-memory computing uses Ohm's law to multiply where the weight is stored.
3. Its enemies are unequal cells and the cost of ADCs. Small errors are fine, and large ones are not.
4. Neuromorphic chips save energy by being silent. They need a job that has silence in it.
5. Be careful with "times better" claims until someone independent has measured them.

**Next step:** compare the memories themselves in [Eight Memories Compared]({{ '/vlsi/memory-technologies-compared/' | relative_url }}), or see how today's AI chips do the same sums in [CPU vs GPU vs TPU vs NPU]({{ '/vlsi/cpu-vs-gpu-vs-tpu-vs-npu/' | relative_url }}).

<div class="sources" markdown="1">
## Sources and further reading

- N. Jouppi and others: [Ten lessons from three generations shaped Google's TPUv4i](https://doi.org/10.1109/ISCA52012.2021.00010), ISCA 2021 (energy figures).
- IBM: [A 64-core mixed-signal in-memory compute chip based on phase-change memory](https://arxiv.org/pdf/2212.02872), 2022, later in *Nature Electronics*.
- IEEE Spectrum: [Analog AI chips](https://spectrum.ieee.org/analog-ai-chips), on Mythic, EnCharge, Syntiant and others.
- [A review of SRAM-based compute-in-memory circuits](https://arxiv.org/html/2411.06079v2), arXiv, 2024.
- D. Kudithipudi and others: [Neuromorphic computing at scale](https://www.nature.com/articles/s41586-024-08253-8), *Nature*, 2025.
- Sandia National Laboratories: [1.15 billion artificial neurons arrive at Sandia](https://newsreleases.sandia.gov/artificial_neuron/), April 2024.
- IEEE Spectrum: [Brain-like computing is coming to consumers in 2027](https://spectrum.ieee.org/neuromorphic-gadgets).
- Our simulation: a network with 64 inputs, 32 hidden and 10 output neurons, the 8 × 8 digits set from scikit-learn, 719 test pictures, 40 random chips for each error level.
</div>

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
