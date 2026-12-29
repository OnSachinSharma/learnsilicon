---
title: "How a Bandgap Reference Works: Cancelling Temperature with PTAT and CTAT"
seo_title: "How a Bandgap Reference Works: PTAT and CTAT"
description: "How a chip makes a steady 1.2 V when everything in it drifts with temperature: one voltage that falls, one that rises, a worked example, and a chart for finding faults."
categories: [electronics]
tags: [analog, bandgap, voltage-reference, low-power]
math: true
last_modified_at: 2026-12-29
---

You want to measure a table, but your ruler is made of rubber. It stretches on hot days and shrinks on cold ones. No measurement can be trusted.

A chip has the same problem. Almost everything inside it drifts with temperature. Yet its sensors, converters and power supplies all need one voltage that stays still, to compare everything else against. The circuit that makes this voltage is the **bandgap reference**.

<!--more-->

## The idea in one picture

Do not look for something that never drifts. Take one voltage that **falls** as the chip gets hotter and one that **rises**. Add them in the right amounts, and the two drifts cancel.

<figure class="fig">
<a href="/assets/img/posts/bandgap-sum.svg" title="Open the figure full size"><img src="/assets/img/posts/bandgap-sum.svg" width="560" height="410" alt="Graph from minus 40 to 125 degrees. The base-emitter voltage falls, the multiplied difference rises, and their sum stays near 1.23 V."></a>
<figcaption>The falling line and the rising line are both useless as a reference. Their sum is excellent.</figcaption>
</figure>

Engineers have names for the two parts:

- **CTAT**, complementary to absolute temperature: it falls as temperature rises.
- **PTAT**, proportional to absolute temperature: it rises in step with temperature.

## The voltage that falls

Push a small current through a **bipolar transistor**, a type of transistor that behaves here like a diode. The voltage between its base and emitter, $$V_{BE}$$, is about 0.6 to 0.8 V. It falls by roughly **1.5 to 2 mV for every degree** of heating.

Bipolar transistors sound out of place on a modern CMOS chip, but most CMOS processes provide a simple one at no extra cost.

## The voltage that rises

Now take two sets of the same transistor and give each the same current. The first set is a single transistor. The second is **eight side by side**, so each of them carries only one eighth of the current. They need slightly less voltage. The difference is

$$
\Delta V_{BE} = V_T \ln 8, \qquad V_T = \frac{kT}{q}
$$

Here $$k$$ and $$q$$ are constants of nature and $$T$$ is the absolute temperature in kelvin. $$V_T$$ is about 26 mV at room temperature. So the difference depends on **temperature and a ratio**, and on almost nothing else. That is what makes it so useful.

It is small, only about 54 mV, so it has to be multiplied before we add it.

<!--ad-->

## Worked example

We simulated the bipolar transistors of SkyWater's open 130 nm process, SKY130, at 27.5 °C:

| | Value | Change per degree |
|---|---|---|
| $$V_{BE}$$ | 697 mV | −1.77 mV |
| $$\Delta V_{BE}$$ | 54.5 mV | +0.183 mV |

**Step 1. Find the multiplier.** The rise must cancel the fall:

$$
K = \frac{1.77}{0.183} \approx 9.7
$$

**Step 2. Add them up:**

$$
V_{REF} = 697 + 9.7 \times 54.5 \approx 1226\ \text{mV}
$$

So the steady voltage is about **1.23 V**. You get a value close to 1.2 V with almost any silicon process. It sits near the **bandgap of silicon**, the energy an electron needs to break free in the crystal, extended to absolute zero. That is where the circuit gets its name.

## The circuit that does it

<figure class="fig">
<a href="/assets/img/posts/bandgap-circuit.svg" title="Open the figure full size"><img src="/assets/img/posts/bandgap-circuit.svg" width="560" height="400" alt="Bandgap circuit. The output feeds two equal resistors R2. The left one goes to a single transistor. The right one goes through R1 to eight transistors. An amplifier compares the two midpoints and drives the output."></a>
<figcaption>The amplifier, three resistors and nine transistors. The start-up circuit is left out here.</figcaption>
</figure>

Follow it slowly:

1. The amplifier adjusts the output until the two dots are at the same voltage.
2. The two R2 resistors are equal, so both sides carry the same current.
3. The left dot is at $$V_{BE}$$ of one transistor. The right dot must match it, so the difference $$\Delta V_{BE}$$ appears across R1.
4. The same current flows through R1 and the R2 above it. So R2 carries $$\Delta V_{BE}$$ multiplied by R2/R1.

The output is therefore

$$
V_{REF} = V_{BE} + \frac{R_2}{R_1}\,\Delta V_{BE}
$$

The multiplier $$K$$ is just **R2/R1**. On a chip, a resistor's value can be wrong by 20% or so, but two resistors made side by side are wrong by nearly the same amount. The ratio stays accurate.

## What happens if the ratio is wrong?

<figure class="fig">
<a href="/assets/img/posts/bandgap-ratio.svg" title="Open the figure full size"><img src="/assets/img/posts/bandgap-ratio.svg" width="560" height="410" alt="Output against temperature for ratios 8.5, 9.75 and 11. The first falls, the last rises, and 9.75 gives a shallow arch near 1.23 V."></a>
<figcaption>Same circuit, three different resistor ratios. The vertical scale is zoomed in.</figcaption>
</figure>

Look closely at the best curve. It is not perfectly flat. It is a shallow arch, because $$V_{BE}$$ does not fall in a perfectly straight line. In our simulation, the output moved by 3.8 mV between −40 °C and 125 °C. This leftover is called **curvature**. Precision designs add an extra circuit to reduce it.

Datasheets describe the drift with one number, the **temperature coefficient (TC)**, in parts per million per degree:

$$
TC = \frac{V_{max} - V_{min}}{V_{nom} \times (T_{max} - T_{min})} \times 10^6
$$

For us that is $$0.0038 / (1.228 \times 165) \times 10^6 \approx 19$$ ppm/°C. Remember that our amplifier and resistors were ideal. Real circuits do worse before they are trimmed.

## Two problems that catch beginners

**It may never start.** If no current flows, both transistors sit at 0 V, the two dots are equal, and the amplifier is satisfied. The circuit can stay off for ever. Every real bandgap has a small **start-up circuit** that gives it a push when power arrives.

**Small amplifier errors grow.** A real amplifier has an **offset**: it treats two slightly different voltages as equal. When we added an offset of just 3 mV, the output moved by **35 mV**. The offset is multiplied along with $$\Delta V_{BE}$$. Using more transistors on the large side makes $$\Delta V_{BE}$$ bigger, so a smaller multiplier is needed.

<figure class="fig">
<a href="/assets/img/posts/bandgap-debug-flow.svg" title="Open the figure full size"><img src="/assets/img/posts/bandgap-debug-flow.svg" width="560" height="380" alt="Fault chart. Stuck near 0 V: check start-up. Falls with heat: ratio too small. Rises with heat: ratio too large. Flat but tens of millivolts off: amplifier offset or mismatch."></a>
<figcaption>Start with what you see, then read across.</figcaption>
</figure>

## Check yourself

<details markdown="1"><summary>Your reference falls as the chip heats up. Which resistor do you make larger?</summary>

R2. The rising part is too weak, so you need a larger R2/R1.
</details>

<details markdown="1"><summary>What is the difference voltage at room temperature with 16 transistors instead of 8?</summary>

About $$26 \times \ln 16 = 72$$ mV, compared with 54 mV for eight. A larger difference needs less multiplication.
</details>

<details markdown="1"><summary>Your supply is only 1.0 V. Can this circuit give you 1.2 V?</summary>

No. It cannot produce an output above its supply. Low-voltage designs add the falling and rising parts as **currents**, then pass the sum through a resistor to get any voltage they want, for example 0.5 V.
</details>

## What to remember

1. $$V_{BE}$$ falls with temperature. $$\Delta V_{BE}$$ rises. The right mix is nearly flat.
2. The result is about 1.2 V, and the mix is set by a resistor **ratio**.
3. Plan for start-up and amplifier offset from the first day.

**Next step:** a reference usually feeds a regulator. See [how an LDO works]({{ '/electronics/ldo-regulator-explained/' | relative_url }}), or read the free [Analog Design Flow guide]({{ '/learning/guides/analog-design-flow/' | relative_url }}).

<div class="sources" markdown="1">
## Sources and further reading

- B. Razavi: [The Design of a Low-Voltage Bandgap Reference](https://www.seas.ucla.edu/brweb/papers/Journals/BR_SSCM_3_2021.pdf), IEEE Solid-State Circuits Magazine, 2021 (temperature slope, amplifier offset, start-up, and a 0.5 V design).
- A. M. Niknejad, B. E. Boser: [References](https://rfic.eecs.berkeley.edu/ee240sp06/pdf/lect8.pdf), UC Berkeley EECS 240 lecture 8, 2006 (falling and rising voltages, start-up, how accuracy is specified).
- SkyWater SKY130 [device models](https://github.com/google/skywater-pdk-libs-sky130_fd_pr) (`pnp_05v5`, 3.4 µm × 3.4 µm).
- Our simulation: ngspice 42, typical models, R1 = 27 kΩ (about 2 µA on each side), ideal resistors and an ideal amplifier.
</div>

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
