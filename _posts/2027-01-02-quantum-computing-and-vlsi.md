---
title: "Quantum Computing for Chip Engineers: What a Quantum Chip Is, and Will It Replace Ours?"
seo_title: "Quantum Computing vs VLSI: Will It Replace Chips?"
description: "Quantum computing in simple words for electronics students: qubit against bit, how a quantum chip is made, why it must be so cold, where VLSI engineers fit in, and what India's National Quantum Mission plans."
categories: [electronics]
tags: [quantum-computing, cryo-cmos, vlsi, india, careers]
---

Toss a coin and cover it with your hand. It is already heads or tails. You just do not know which. Now imagine a coin that is still spinning. It is neither, and a gentle push can change *how* it will land.

An ordinary bit is the covered coin. A qubit is the spinning one. Quantum computing is the art of pushing spinning coins so that they fall on the right answer.

<!--more-->

<div class="try" markdown="1">
**The short answer**

- **Will quantum computers replace normal chips?** No. They suit a few special problems. America's standards institute, NIST, says plainly that they [will not replace our familiar "classical" computers](https://www.nist.gov/quantum-information-science/quantum-computing-explained).
- **Are quantum chips made like ours?** More and more, yes. Good qubits have been made [on 300 mm wafers with ordinary factory tools](https://pmc.ncbi.nlm.nih.gov/articles/PMC11446867/).
- **Is there work for VLSI engineers?** Yes. Every quantum computer needs a large amount of ordinary electronics, and some of it must work a few degrees above absolute zero.
</div>

## Bit and qubit

| | Bit | Qubit |
|---|---|---|
| Value while working | 0 or 1 | a blend of 0 and 1 |
| When you read it | the same value | 0 or 1, by chance, and the blend is gone |
| Can be copied | yes | no |
| Typical error | about [once in a quintillion steps](https://www.nist.gov/quantum-information-science/quantum-computing-explained) | about [once in a thousand steps](https://www.nist.gov/quantum-information-science/quantum-computing-explained) |

The blend is called **superposition**. Two or more qubits can also share one joint state, so that you cannot describe one without the other. That is **entanglement**.

### Where the power comes from

A popular sentence says: "A quantum computer tries all answers at once." It is misleading. When you read the qubits, you get only *one* result.

The real trick is **interference**. The parts of a blend can add up or cancel out, like waves on water. A simple experiment shows it. One basic operation, the Hadamard gate, turns a 0 into an equal blend of 0 and 1.

- Apply it once and read: 0 or 1, half and half. It looks like a coin toss.
- Apply it **twice** and then read: 0, every single time.

Toss a real coin twice and it stays random. Here the two ways of reaching 1 cancelled each other. A quantum algorithm is a long sequence of such steps, planned so that wrong answers cancel and the right one grows. People know how to do this only for certain problems.

**What it may be good for:** simulating molecules and materials, some search and optimisation tasks, and breaking today's most common encryption. NIST adds that most of these uses are [years or decades away](https://www.nist.gov/quantum-information-science/quantum-computing-explained).

## Why it has to be so cold

Here is a sum that any electronics student can do. Many qubits switch between 0 and 1 with an energy step that matches a 5 GHz signal. Heat is random energy, and its typical size is *kT*.

- Energy of the step: *hf* = 6.63 × 10<sup>−34</sup> × 5 × 10<sup>9</sup> ≈ 3.3 × 10<sup>−24</sup> J
- Heat at room temperature, 300 K: *kT* ≈ 4.1 × 10<sup>−21</sup> J

<figure class="fig">
<a href="/assets/img/posts/quantum-heat.svg" title="Open the figure full size"><img src="/assets/img/posts/quantum-heat.svg" width="560" height="300" alt="Random heat is 1,250 times the qubit energy step at room temperature, 17 times at 4 kelvin, and 12 times smaller than the step at 0.02 kelvin."></a>
<figcaption>Our calculation for a 5 GHz qubit.</figcaption>
</figure>

At room temperature the heat is 1,250 times stronger than the signal we want to protect. Even at 4 K it is 17 times stronger. Only at about 20 thousandths of a degree above absolute zero does the qubit sit quietly in its 0 state.

Not every kind of qubit needs this. Trapped ions and neutral atoms are held in a vacuum by electric fields or light. But the kinds that look most like chips do need the cold.

## How a quantum chip is made

Two kinds are close to our world.

**Superconducting qubits.** These are small circuits of metal, without any transistors. The key part is a sandwich of aluminium, a very thin oxide, and aluminium again. Google's Willow chip has [105 of them](https://en.wikipedia.org/wiki/Willow_processor). For years such chips were made in small laboratories, with special tricks. In 2024 the Belgian centre imec made them on 300 mm wafers with standard optical lithography and etching. [393 out of 400 qubits worked](https://pmc.ncbi.nlm.nih.gov/articles/PMC11446867/), which is 98%.

**Silicon spin qubits.** Here a transistor-like gate traps *one single electron*. Its spin, up or down, is the qubit. The structure is a close relative of the MOSFET, which is why chip makers like it. In 2025 the company Diraq and imec showed [operations on two qubits with more than 99% accuracy](https://postquantum.com/quantum-modalities/silicon-based-qubits/) on devices from a 300 mm line. These were a few selected devices, and the largest silicon processors still have fewer than 20 qubits.

So the steps are familiar: deposit, print, etch, repeat. The aims differ.

| | Ordinary logic chip | Quantum chip |
|---|---|---|
| Number of devices | billions | tens to a few hundred |
| Biggest worry | speed, power, area | tiny defects that disturb the qubit |
| Tested at | room temperature and hot | near absolute zero |

A modern factory can print the shapes easily. Making every qubit *quiet* and *equal* is the hard part.

<!--ad-->

## Where VLSI comes in: the wiring problem

Today most qubits have their own cables to instruments at room temperature. With a hundred qubits that is a mess of cables. With a million it is impossible, because every cable takes up space and brings heat into the fridge.

The answer is to move the control electronics *into* the fridge.

<figure class="fig">
<a href="/assets/img/posts/quantum-fridge.svg" title="Open the figure full size"><img src="/assets/img/posts/quantum-fridge.svg" width="560" height="450" alt="Three levels. Room temperature electronics on top, cryo-CMOS control chips at 3 to 4 kelvin in the middle, the qubit chip at 0.02 kelvin at the bottom. With control in the middle, few wires go to room temperature."></a>
<figcaption>The plan: many short wires in the cold, few long ones to the outside.</figcaption>
</figure>

These control chips are ordinary CMOS, designed to work in the cold. The field is called **cryo-CMOS**.

- Intel and the Dutch institute QuTech drove two silicon qubits with a control chip at 3 K. The accuracy was [about 99.7%, the same as with laboratory instruments](https://physicsworld.com/a/cmos-controller-for-quantum-computer-operates-at-3-k/).
- A team from Sydney went further. Their 28 nm chip, with about 100,000 transistors, [worked right beside the qubits](https://arxiv.org/html/2407.15151v1), at a fraction of one degree.

The main limit is power. At 0.1 K such a fridge can remove [only about 1 mW](https://arxiv.org/html/2407.15151v1). A phone's processor uses a thousand times more. So a cryo-CMOS designer fights for every microwatt.

And the transistor itself changes. Its threshold voltage rises in the cold, and ordinary simulation models are not made for it. Good models for these temperatures are an active research topic, and a fine project for a student who likes devices.

## The other big problem: errors

If a qubit fails once in a thousand steps, a program with a million steps has no chance. The cure is to build one good **logical qubit** from many poor ones.

The classical version is easy to try. Store a bit as several copies, and take a majority vote:

<figure class="fig">
<a href="/assets/img/posts/quantum-copies.svg" title="Open the figure full size"><img src="/assets/img/posts/quantum-copies.svg" width="560" height="410" alt="Chance that a majority vote is wrong against the number of copies. With a 1 percent failure rate it falls to about one in a hundred million with nine copies. With 60 percent it gets worse."></a>
<figcaption>More copies help only if each copy is good enough.</figcaption>
</figure>

There is a **threshold**. Below it, each extra copy makes the result much better. Above it, extra copies make it worse. Quantum codes are more complicated, since qubits cannot simply be copied, and their threshold is far stricter. But the picture is the same. That is why it was news when Google reported in December 2024 that Willow's errors [went down as the code got bigger](https://doi.org/10.1038/s41586-024-08449-y). Critics answer that this was shown for storing a qubit, and [not yet for calculating with it](https://en.wikipedia.org/wiki/Willow_processor).

How far is there to go? One careful estimate for breaking a common kind of encryption (RSA-2048) asks for [just under a million qubits, running for almost a week](https://arxiv.org/abs/2505.15917). Today's best machines have hundreds.

## India's National Quantum Mission

The government approved the mission in April 2023, with [₹6,003.65 crore for 2023-24 to 2030-31](https://pib.gov.in/PressReleasePage.aspx?PRID=2111953). Its goals include:

- computers with 20 to 50 qubits in three years, 50 to 100 in five, and 50 to 1,000 in eight;
- secure quantum links over 2,000 km;
- better sensors, atomic clocks and materials.

Four hubs lead the work, at IISc Bengaluru, IIT Madras, IIT Bombay and IIT Delhi. The start-up QpiAI showed a [25-qubit machine in April 2025](https://www.computerweekly.com/news/366652487/Indias-quantum-mission-takes-shape-but-adoption-is-the-harder-test). An IBM machine with 156 qubits is being set up in Amaravati. The state government has said that it will [start work on 3 February 2027](https://www.computerweekly.com/news/366652487/Indias-quantum-mission-takes-shape-but-adoption-is-the-harder-test).

## Should you move from VLSI to quantum?

Our advice is not to treat it as a choice between two camps.

- The number of quantum jobs is small today, and many ask for a master's degree or a PhD.
- Most of the hardware work *is* electronics: low-noise amplifiers, fast converters, microwave circuits, low-power digital control, layout and testing.
- Those skills also give you a job outside quantum, if the field grows more slowly than people hope.

So become good at analog, RF or low-power design first. Then add linear algebra, basic quantum mechanics and one free course in quantum programming.

## Check yourself

<details markdown="1"><summary>Why can't we just cool an ordinary processor and use it as a quantum computer?</summary>

Its transistors hold a bit as a crowd of many electrons, which behaves like an ordinary on or off. A qubit needs one clean quantum state, kept away from every disturbance. Cold is needed, but it is not enough.
</details>

<details markdown="1"><summary>A qubit works at 10 GHz instead of 5 GHz. Can the fridge be warmer?</summary>

Yes, somewhat. The energy step doubles, so the same safety margin is reached at twice the temperature. But the control signals are then harder to make and to carry.
</details>

<details markdown="1"><summary>Ten qubits can be in a blend of 1,024 values. Can we store 1,024 numbers in them?</summary>

Not in a useful way. When you read ten qubits you get only ten ordinary bits. The rest of the blend is lost.
</details>

## What to remember

1. Quantum computers are special tools, and not faster versions of a laptop.
2. Their power comes from interference, and not from "trying everything".
3. Cold protects the qubit from random heat.
4. Quantum chips now use the methods of our factories, and their control needs our circuits.
5. The great obstacles are errors and wiring. Both are engineering problems.

**Next step:** see how an ordinary transistor is built in our [3D animation]({{ '/learning/transistor-fabrication/' | relative_url }}), and practise saving microwatts with the free [low-power design guide]({{ '/learning/guides/low-power-design/' | relative_url }}).

<div class="sources" markdown="1">
## Sources and further reading

- NIST: [Quantum computing explained](https://www.nist.gov/quantum-information-science/quantum-computing-explained).
- J. Van Damme and others: [Advanced CMOS manufacturing of superconducting qubits on 300 mm wafers](https://pmc.ncbi.nlm.nih.gov/articles/PMC11446867/), *Nature*, 2024.
- PostQuantum: [Silicon spin qubits](https://postquantum.com/quantum-modalities/silicon-based-qubits/), an overview with links to the papers.
- Physics World: [CMOS controller for quantum computer operates at 3 K](https://physicsworld.com/a/cmos-controller-for-quantum-computer-operates-at-3-k/).
- [Spin qubits with scalable milli-kelvin CMOS control](https://arxiv.org/html/2407.15151v1), arXiv 2024, later in *Nature*, 2025.
- R. Acharya and others: [Quantum error correction below the surface code threshold](https://doi.org/10.1038/s41586-024-08449-y), *Nature* 638, 2025. See also [Willow processor](https://en.wikipedia.org/wiki/Willow_processor) for the criticism.
- C. Gidney: [How to factor 2048 bit RSA integers with less than a million noisy qubits](https://arxiv.org/abs/2505.15917), arXiv, 2025.
- Press Information Bureau: [National Quantum Mission](https://pib.gov.in/PressReleasePage.aspx?PRID=2111953). Computer Weekly: [India's quantum mission takes shape](https://www.computerweekly.com/news/366652487/Indias-quantum-mission-takes-shape-but-adoption-is-the-harder-test), 22 October 2026.
- The heat and majority-vote figures are our own calculations.
</div>

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
