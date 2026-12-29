---
title: "LDO Regulators Explained: Dropout, Quiescent Current and Stability"
seo_title: "LDO Regulator: Dropout, Quiescent Current, Stability"
description: "How a low-dropout regulator keeps its output steady, with simple figures and simulations: what dropout really means, where the battery goes, and why some LDOs ring."
categories: [electronics]
tags: [analog, ldo, power-management, low-power]
math: true
last_modified_at: 2026-12-29
---

You are in the shower and someone opens a tap in the kitchen. The pressure drops, so you turn the handle a little until the flow feels right again. You are a regulator: you sense, compare and adjust.

A **low-dropout regulator (LDO)** does the same job for voltage. A battery slowly runs down, and a chip's current jumps up and down, but the LDO keeps turning its "handle" so that the output stays steady.

<!--more-->

## What is inside

<figure class="fig">
<a href="/assets/img/posts/ldo-loop.svg" title="Open the figure full size"><img src="/assets/img/posts/ldo-loop.svg" width="560" height="350" alt="LDO circuit. A pass transistor connects the 1.8 V input to the 1.2 V output. Resistors R1 and R2 feed part of the output to an amplifier, which compares it with a 0.6 V reference and controls the pass transistor."></a>
<figcaption>The whole regulator. Cout is a capacitor that acts as a small store of charge.</figcaption>
</figure>

There are four parts:

- **Pass transistor:** the valve between input and output. It is usually a very wide PMOS transistor.
- **Two resistors:** they give the amplifier a fixed fraction of the output to look at.
- **Reference:** a steady voltage to compare against, usually from a [bandgap reference]({{ '/electronics/how-bandgap-reference-works/' | relative_url }}).
- **Amplifier:** it compares the two and moves the valve.

The amplifier holds the middle of the two resistors at the reference voltage. That fixes the output:

$$
V_{OUT} = V_{REF}\left(1 + \frac{R_1}{R_2}\right)
$$

With a 0.6 V reference and two equal resistors, the output is $$0.6 \times 2 = 1.2$$ V.

<figure class="fig">
<a href="/assets/img/posts/ldo-loop-steps.svg" title="Open the figure full size"><img src="/assets/img/posts/ldo-loop-steps.svg" width="560" height="330" alt="Loop of steps: the chip needs more current, the output dips, the amplifier sees the dip, it opens the valve, and the output recovers."></a>
<figcaption>This loop never stops. It is what keeps the output steady.</figcaption>
</figure>

An LDO is judged mostly on three things: dropout, quiescent current and stability.

## 1. Dropout: how close can the input get?

A valve can only lower the pressure. In the same way, an LDO's output is always below its input. The smallest gap at which it still works is the **dropout voltage**.

<figure class="fig">
<a href="/assets/img/posts/ldo-dropout.svg" title="Open the figure full size"><img src="/assets/img/posts/ldo-dropout.svg" width="560" height="410" alt="Output against input voltage at 1 mA and 40 mA. Both are flat at 1.2 V for high input. The 40 mA curve starts to fall earlier than the 1 mA curve."></a>
<figcaption>Read it from right to left, as if a battery were running down.</figcaption>
</figure>

We simulated a 1.2 V LDO built from a SKY130 transistor. On the flat part, the input changes and the output does not. That is regulation. On the slope, the valve is fully open. It is now just a small resistor, so

$$
V_{dropout} \approx I_{load} \times R_{on}
$$

At 40 mA our regulator needed 65 mV, which means an open valve of about 1.6 Ω. At 1 mA it needed only about 2 mV. **So a dropout number means little unless you know the current.**

A wider transistor has a lower $$R_{on}$$ and a smaller dropout. The price is area, and a bigger gate that is harder for the amplifier to move. That will matter in part 3.

**Reading a datasheet.** Texas Instruments gives this example: a 3.3 V regulator with at most 175 mV of dropout at 200 mA needs an input of at least $$3.3 + 0.175 = 3.475$$ V.

<!--ad-->

## 2. Quiescent current: what the LDO itself uses

The amplifier, reference and resistors need current even when the chip is asleep. This is the **quiescent current**, $$I_Q$$. Your load never gets it.

For a device that sleeps most of the time, this can decide the battery life. Here is a 200 mAh battery that feeds nothing but the regulator itself:

| Quiescent current | Battery lasts |
|---|---|
| 50 µA | about 5.5 months |
| 5 µA | about 4.6 years |
| 0.5 µA | about 46 years (on paper: the battery itself would wear out first) |

This is why sensors, wearables and medical implants look for an $$I_Q$$ below 1 µA.

**And when the load is awake?** Then the main loss is heat in the valve. All of the load current passes through it, so

$$
P_{heat} \approx (V_{IN} - V_{OUT}) \times I_{load}
$$

| For a 1.2 V, 100 mA load | Heat in the LDO | Efficiency |
|---|---|---|
| From a 1.5 V input | 0.03 W | 80% |
| From a 3.3 V input | 0.21 W | 36% |

An LDO works well when the input is only a little above the output. With a large gap, it is mainly a heater.

<figure class="fig">
<a href="/assets/img/posts/ldo-or-switcher.svg" title="Open the figure full size"><img src="/assets/img/posts/ldo-or-switcher.svg" width="560" height="330" alt="Flow chart. If the output is close to the input or the current is small, use an LDO. Otherwise use a switching regulator, and add an LDO after it if the load is sensitive to noise."></a>
<figcaption>A switching regulator is another type of supply. It wastes less power but adds ripple.</figcaption>
</figure>

## 3. Stability: why some LDOs ring

Think of the shower again. If the water takes a few seconds to react, you turn the handle too far, then too far back, and it swings between hot and cold. A delay inside a feedback loop causes swinging.

An LDO has two main delays:

- **At the output:** the capacitor takes time to charge and discharge. This delay gets *shorter* as the load current grows.
- **At the gate:** the amplifier takes time to move the big gate of the pass transistor.

If both delays are of similar size, the loop overshoots. We tested the same LDO with two different gate drivers, a slow one and one that is 20 times faster:

<figure class="fig">
<a href="/assets/img/posts/ldo-ringing.svg" title="Open the figure full size"><img src="/assets/img/posts/ldo-ringing.svg" width="560" height="410" alt="Output voltage after the load jumps from 0.1 to 20 mA. With the slow gate driver the output swings up and down several times. With the fast one it moves smoothly to its new value."></a>
<figcaption>Zoomed in: the whole vertical scale is only a few millivolts.</figcaption>
</figure>

Engineers measure this with **phase margin**, the safety distance from endless oscillation. Around 60° is comfortable. Near 0° the output never settles.

| Gate driver | Phase margin at 0.1 mA | Phase margin at 20 mA |
|---|---|---|
| Slow | 87° | 16° |
| Fast | 90° | 61° |

There are two lessons in this small table:

1. **Test every load, not one.** The slow version looks perfect at light load and rings at heavy load. In other designs, the worst case is at light load.
2. **Speed costs current.** A faster gate driver usually needs more quiescent current. Dropout, $$I_Q$$ and stability pull against each other.

The output capacitor is part of this loop as well, so use the value and type that the datasheet asks for. Be careful with small ceramic capacitors. They lose capacitance when a voltage is applied and when they get hot. In one TI example, a "10 µF" part could be as low as 3.5 µF in the worst case.

## Other numbers on the datasheet

| Name | The question it answers |
|---|---|
| Line regulation | How much does the output move when the input changes? |
| Load regulation | How much does it move when the load current changes? |
| PSRR | How well is ripple on the input kept away from the output? |
| Load transient | How far does it dip after a sudden step, and how fast does it recover? |

You can see load regulation in the last figure. The output settles about 3 mV lower after the step, because the amplifier's gain is not infinite.

## Check yourself

<details markdown="1"><summary>You need 1.8 V from a 0.6 V reference. What is R1/R2?</summary>

$$1.8 / 0.6 = 3$$, so $$R_1/R_2 = 2$$.
</details>

<details markdown="1"><summary>An open pass transistor has 0.5 Ω. What is the dropout at 200 mA?</summary>

$$0.2 \times 0.5 = 0.1$$ V, or 100 mV.
</details>

<details markdown="1"><summary>You must make 1.0 V at 2 A from a 5 V supply. Is an LDO a good choice?</summary>

No. The heat would be about $$(5 - 1) \times 2 = 8$$ W, with only 20% efficiency. Use a switching regulator. If the load is sensitive to noise, switch down to a little above 1.0 V first, then add an LDO.
</details>

## What to remember

1. An LDO senses, compares and adjusts a valve, all the time.
2. Dropout is the smallest input-to-output gap that still works, and it grows with load.
3. $$I_Q$$ sets the battery life of a sleeping device.
4. Check stability from no load to full load, with the real capacitor.

**Next step:** see [how the bandgap reference works]({{ '/electronics/how-bandgap-reference-works/' | relative_url }}), or how a clean supply is spread across a chip with the free [Power Planning guide]({{ '/learning/guides/power-planning/' | relative_url }}).

<div class="sources" markdown="1">
## Sources and further reading

- Texas Instruments: [LDO Basics](https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/196/slyy151a.pdf), SLYY151A (the 3.3 V dropout example, heat formula, capacitor losses).
- B. Razavi: [The Low Dropout Regulator](https://www.seas.ucla.edu/brweb/papers/Journals/BR_SSCM_2_2019.pdf), IEEE Solid-State Circuits Magazine, 2019 (circuit choices and stability).
- SkyWater SKY130 [device models](https://github.com/google/skywater-pdk-libs-sky130_fd_pr) (`pfet_01v8`).
- Our simulation: ngspice 42, typical models, 27 °C, a PMOS 4 mm wide in total, 1.8 V input except in the dropout graph, 1 µF output capacitor. The amplifier is a simple mathematical model with a gain of 300. The slow and fast drivers have 100 kΩ and 5 kΩ output resistance. Dropout is read where the output has fallen by 2%.
</div>

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
