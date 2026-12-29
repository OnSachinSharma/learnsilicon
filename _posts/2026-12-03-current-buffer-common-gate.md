---
title: "The Current Buffer: Why the Common-Gate Stage Earns Its Place"
seo_title: "Common-Gate Current Buffer: Worked Example"
description: "What a current buffer does and why one transistor is enough: a photodiode example that becomes ten times faster, the load trap, the cascode, and where it is used."
categories: [electronics]
tags: [analog, amplifiers, common-gate, cascode]
math: true
last_modified_at: 2026-12-29
---

Hold a thin garden hose over a wide funnel. The water flows in easily, because the funnel does not push back. Now put a pump under the funnel. It sends the same water up to the roof, and the hose never feels how high the roof is.

A **current buffer** does this for electric current. It takes a weak current in without pushing back, and delivers the same current firmly to whatever comes next. In CMOS, a single transistor can do it. It is called the **common-gate stage**.

<!--more-->

<figure class="fig">
<a href="/assets/img/posts/current-buffer-idea.svg" title="Open the figure full size"><img src="/assets/img/posts/current-buffer-idea.svg" width="560" height="270" alt="A weak source sends current into a current buffer, which sends the same current to a load. The way in has low resistance and the way out has high resistance."></a>
<figcaption>The current does not grow. What changes is the resistance on each side.</figcaption>
</figure>

## Words you need first

- **Input resistance:** how much the input "pushes back". If you push in 1 µA more and the voltage rises by 1 mV, it is 1 kΩ. For a current input, low is good.
- **Output resistance:** how little the output current changes when the output voltage changes. For a current output, high is good.
- **$$g_m$$ (transconductance):** how much the drain current changes when the gate-to-source voltage changes. A typical value here is 1 to 2 mA per volt.
- **$$r_o$$:** the transistor's own output resistance.

You may already know the **voltage buffer**, or source follower. It copies a *voltage* and has a low output resistance. The current buffer is its mirror image.

## A real problem: reading a photodiode

A photodiode turns light into a small current. The simplest way to read it is circuit A: let the current flow through a resistor and measure the voltage. With 10 kΩ, a current of 10 µA gives 100 mV.

<figure class="fig">
<a href="/assets/img/posts/current-buffer-circuit.svg" title="Open the figure full size"><img src="/assets/img/posts/current-buffer-circuit.svg" width="560" height="420" alt="Circuit A: a 10 kilohm resistor connects directly to a photodiode and its 1 pF capacitance. Circuit B: an NMOS transistor M1 with a fixed gate voltage sits between the resistor and the photodiode."></a>
<figcaption>The only new part in the signal path of circuit B is one transistor, M1.</figcaption>
</figure>

There is a catch. A photodiode is also a capacitor, here 1 pF. In circuit A the output cannot move until this capacitor has been charged *through the 10 kΩ resistor*. That is slow.

Circuit B adds a transistor whose gate is held at a fixed voltage. The signal current enters at the source and leaves at the drain. This is what happens when light falls on the diode for 60 ns:

<figure class="fig">
<a href="/assets/img/posts/current-buffer-speed.svg" title="Open the figure full size"><img src="/assets/img/posts/current-buffer-speed.svg" width="560" height="410" alt="Output change against time for a 60 ns light pulse. The resistor-only circuit rises slowly and only just reaches 100 mV. With the buffer the output reaches 100 mV almost at once."></a>
<figcaption>Same diode, same resistor, same final voltage. Only the speed is different.</figcaption>
</figure>

| | A. Resistor only | B. With current buffer |
|---|---|---|
| Final change at the output | 100 mV | 100 mV |
| Rise time (10% to 90%) | 22 ns | 1.9 ns |
| Bandwidth | 16 MHz | 181 MHz |

The buffer made it more than ten times faster. Why?

## Why it works

**The current has only one way to go.** No steady current flows into the gate of a MOSFET. So whatever changes at the source must also appear at the drain. In our simulation, 1 µA at the source gave 1 µA at the drain.

**The source hardly moves.** Suppose the source voltage falls a little. The gate is fixed, so the gate-to-source voltage grows, and the transistor at once carries more current. It takes only a tiny voltage change to carry the whole signal. That is what a low input resistance means:

$$
R_{in} \approx \frac{1}{g_m}
$$

In circuit B, the 1 pF sees this small resistance, not the 10 kΩ. For our transistor $$R_{in}$$ was 679 Ω, which is about 15 times less than 10 kΩ. So the capacitor is no longer the slow part.

**The price.** M1 needs a steady bias current all the time, 100 µA here, and it uses up some of the supply voltage. The bias current also adds noise. For the very weakest signals, designers often choose other circuits.

<!--ad-->

## Worked example, with the exact formula

The short formula ignores the load. The full one, for a load $$R_D$$, is:

$$
R_{in} = \frac{R_D + r_o}{1 + g_m r_o}
$$

Our transistor has $$r_o$$ = 46.7 kΩ. Its $$g_m$$ is 1.73 mA/V, counting the small extra help from the silicon body under the channel (the body effect).

- $$g_m r_o = 1.73 \times 46.7 \approx 81$$
- $$R_{in} = (10 + 46.7) / 82 \approx 0.69$$ kΩ

The simulation gave 0.68 kΩ, so the formula works well. The short version, $$1/g_m$$, gives 0.58 kΩ. That is good enough for a first guess.

## The trap: do not make the load too large

Look at the formula again. If $$R_D$$ becomes very large, $$R_{in}$$ grows with it. The simulation shows how much:

<figure class="fig">
<a href="/assets/img/posts/current-buffer-trap.svg" title="Open the figure full size"><img src="/assets/img/posts/current-buffer-trap.svg" width="560" height="410" alt="Input resistance against load resistance on logarithmic scales. It is flat near 600 ohm up to about 10 kilohm, then rises to about 11 kilohm with a 1 megohm load."></a>
<figcaption>The way in stays easy only while the load is smaller than the transistor's own resistance, about 47 kΩ here.</figcaption>
</figure>

With a 1 MΩ load, the input resistance was 11 kΩ, not 0.6 kΩ. This is a favourite interview question: *"What is the input resistance of a common-gate stage?"* The full answer is "about $$1/g_m$$, **if** the load is not too large".

## The other side: a firm output

A good current source keeps its current the same whatever the output voltage is. One transistor alone does this only roughly. Put a common-gate transistor on top of it, and you have the famous **cascode**:

<figure class="fig">
<a href="/assets/img/posts/current-buffer-cascode.svg" title="Open the figure full size"><img src="/assets/img/posts/current-buffer-cascode.svg" width="560" height="410" alt="Output current against output voltage. A single transistor rises steadily from about 110 to 145 microamps. The cascode stays nearly flat at 111 microamps."></a>
<figcaption>A flat line is what we want: the current ignores the voltage.</figcaption>
</figure>

The upper transistor holds the lower one at a steady voltage of about 0.3 V. So the lower one hardly notices what happens at the output.

| | Output resistance |
|---|---|
| One transistor | 52 kΩ |
| Cascode | 2.5 MΩ, about 48 times more |

As a formula, if $$R_S$$ is the resistance below the common-gate transistor:

$$
R_{out} \approx g_m r_o \times R_S
$$

Higher output resistance means more gain in an amplifier, which is why cascodes are everywhere. **The price is voltage.** Two transistors are stacked, so our cascode needs about 0.4 V at the output to work well, and one transistor needs about 0.2 V. With a low supply voltage, that hurts.

## Where you will meet it

<figure class="fig">
<a href="/assets/img/posts/current-buffer-uses.svg" title="Open the figure full size"><img src="/assets/img/posts/current-buffer-uses.svg" width="560" height="390" alt="Flow chart with four problems and answers. Large sensor capacitance: common-gate input stage. Too little gain: cascode. 50 ohm match: common-gate amplifier with 1/gm of 50 ohm. Op-amp capacitor leaks signal forward: current buffer in series with the capacitor."></a>
<figcaption>Four different problems, one idea.</figcaption>
</figure>

- **Sensor inputs.** This is our photodiode story.
- **Cascodes.** Inside most op-amps and current mirrors that need high gain or accuracy.
- **Radio inputs.** Antenna cables expect 50 Ω. A common-gate stage with $$g_m$$ = 20 mA/V has $$1/g_m$$ = 50 Ω.
- **Op-amp compensation.** A two-stage op-amp uses a capacitor to stay stable. The capacitor also lets some signal slip forward, which harms stability. A current buffer in series lets current pass in one direction only. Ahuja described this in 1983.

## Check yourself

<details markdown="1"><summary>A common-gate transistor has gm = 5 mA/V. What is its input resistance, roughly?</summary>

$$1/g_m = 1/0.005 = 200$$ Ω, if the load is small compared with $$r_o$$.
</details>

<details markdown="1"><summary>Does a current buffer make the signal current larger?</summary>

No. The current gain is about 1. It changes the resistance on each side, so the current is not lost or slowed down on the way.
</details>

<details markdown="1"><summary>In circuit B, you raise the resistor from 10 kΩ to 12 kΩ. What gets better, and what must you watch?</summary>

The output signal grows by 20%. But the 100 µA bias also flows through the resistor, so its voltage drop grows from 1.0 V to 1.2 V. With a 1.8 V supply, there is less room left for M1.
</details>

<details markdown="1"><summary>Why does the cascode need more output voltage than a single transistor?</summary>

Two transistors are stacked, and each needs some voltage across it to work as a good current source.
</details>

## What to remember

1. A current buffer: same current, easy way in, firm way out.
2. Common-gate stage: fixed gate, signal into the source, output from the drain.
3. $$R_{in} \approx 1/g_m$$, but only while the load is smaller than $$r_o$$.
4. On top of another transistor it becomes a cascode: much higher output resistance, at the price of some voltage.

**Next step:** see a circuit that has to hold a steady output in [LDO regulators explained]({{ '/electronics/ldo-regulator-explained/' | relative_url }}), or how a steady voltage is made in [how a bandgap reference works]({{ '/electronics/how-bandgap-reference-works/' | relative_url }}).

<div class="sources" markdown="1">
## Sources and further reading

- MIT OpenCourseWare 6.012: [Lecture 20, common-gate and common-drain stages](https://www.ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/0bfabd84bd43328556f84b51bd0abcc8_lec20.pdf) (input and output resistance of the current buffer).
- S. Palermo, Texas A&M: [Transimpedance amplifiers](https://people.engr.tamu.edu/spalermo/ecen689_oi/lecture5_ee689_tias.pdf) (resistor and common-gate photodiode inputs, and their noise).
- B. Razavi, *Design of Analog CMOS Integrated Circuits*, 2nd ed., McGraw-Hill, 2017, Chapter 3 (common-gate stage and cascode).
- B. K. Ahuja: [An improved frequency compensation technique for CMOS operational amplifiers](https://doi.org/10.1109/JSSC.1983.1052012), IEEE Journal of Solid-State Circuits, vol. 18, no. 6, December 1983.
- SkyWater SKY130 [device models](https://github.com/google/skywater-pdk-libs-sky130_fd_pr) (`nfet_01v8`).
- Our simulation: ngspice 42, typical models, 27 °C, 1.8 V supply. Each NMOS is 20 µm wide and 0.35 µm long. The photodiode is modelled as a 10 µA current pulse with 1 pF, and the output has a 20 fF load. The bias current is ideal, so real bias circuits will do slightly worse. Output resistance is measured between 1.0 V and 1.6 V.
</div>

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
