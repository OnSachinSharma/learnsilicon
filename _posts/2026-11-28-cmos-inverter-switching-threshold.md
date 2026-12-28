---
title: "The CMOS Inverter's Switching Threshold, Derived Step by Step"
seo_title: "CMOS Inverter Switching Threshold, Step by Step"
description: "At what input voltage does an inverter change its mind? A picture, a short derivation, a worked example, and a simulation that shows what really moves the switching threshold."
categories: [electronics]
tags: [cmos, analog, inverter, device-physics]
math: true
last_modified_at: 2026-12-29
---

An inverter turns a 0 into a 1 and a 1 into a 0. But real signals are voltages, and they pass through every value in between. So at what voltage does the inverter change its mind?

That voltage is the **switching threshold**, written $$V_M$$. In this article we find it with a picture, then with a little algebra, and then check it in a simulator.

<!--more-->

## Picture a tug of war

A CMOS inverter has two transistors sharing one input and one output.

<figure class="fig">
<a href="/assets/img/posts/inverter-tug-of-war.svg" title="Open the figure full size"><img src="/assets/img/posts/inverter-tug-of-war.svg" width="560" height="320" alt="CMOS inverter circuit. The PMOS on top connects the output to the 1.8 V supply and pulls up. The NMOS below connects it to ground and pulls down."></a>
<figcaption>Two transistors pull the same output in opposite directions.</figcaption>
</figure>

- Input **low**: the PMOS is on and the NMOS is off. The output is pulled up to the supply.
- Input **high**: the NMOS is on and the PMOS is off. The output is pulled down to ground.
- Input **in the middle**: both are on, and they fight.

$$V_M$$ is the input voltage where the fight is even. It is defined as the point where the **output voltage equals the input voltage**. Below $$V_M$$ the gate reads the input as 0. Above it, the gate reads a 1.

## Why designers care

Every wire on a chip picks up some noise. If $$V_M$$ sits near half the supply, a 0 and a 1 both have about the same room for error. If $$V_M$$ is far too low, a small bump on a 0 can be mistaken for a 1.

## Derive it in three steps

**Step 1. Write the current of each transistor.** At $$V_{in} = V_{out} = V_M$$, the gate and drain of each transistor are at the same voltage. That puts both of them in saturation, where the simple square-law model says:

$$
I_n = \frac{k_n}{2}(V_M - V_{Tn})^2
$$

$$
I_p = \frac{k_p}{2}(V_{DD} - V_M - \lvert V_{Tp}\rvert)^2
$$

Here $$V_{Tn}$$ and $$V_{Tp}$$ are the voltages at which each transistor starts to turn on. $$k_n$$ and $$k_p$$ say how strong each one is. A wider transistor has a larger $$k$$.

**Step 2. Set them equal.** No current leaves through the output, so whatever flows down through the PMOS must also flow through the NMOS. Take square roots of both sides:

$$
\begin{aligned}
&\sqrt{k_n}\,(V_M - V_{Tn}) \\
&\quad = \sqrt{k_p}\,(V_{DD} - V_M - \lvert V_{Tp}\rvert)
\end{aligned}
$$

**Step 3. Solve for $$V_M$$.** Let $$r = \sqrt{k_p/k_n}$$, which compares the strength of the two sides:

$$
V_M = \frac{V_{Tn} + r\,(V_{DD} - \lvert V_{Tp}\rvert)}{1 + r}
$$

If both sides are equally strong ($$r = 1$$) and the two turn-on voltages are equal, this gives exactly $$V_{DD}/2$$. A stronger PMOS pulls $$V_M$$ up. A stronger NMOS pulls it down.

<!--ad-->

## Worked example

Take $$V_{DD} = 1.8$$ V, both turn-on voltages 0.45 V, and a PMOS that is a little weaker, with $$r = 0.8$$:

$$
\begin{aligned}
V_M &= \frac{0.45 + 0.8\,(1.8 - 0.45)}{1 + 0.8} \\
&= \frac{1.53}{1.8} = 0.85\ \text{V}
\end{aligned}
$$

The PMOS is weaker, so the result is a little below half the supply (0.9 V), just as the picture suggests.

**Check it yourself.** This file runs as it is in the free simulator ngspice. The model lines are chosen to match the example.

```spice
* CMOS inverter: find the switching threshold
.model nm nmos (level=1 vto=0.45  kp=250u)
.model pm pmos (level=1 vto=-0.45 kp=80u)
Vdd vdd 0 1.8
Vin in  0 0
Mp  out in vdd vdd pm W=2u L=0.18u
Mn  out in 0   0   nm W=1u L=0.18u
.control
dc Vin 0 1.8 0.001
meas dc VM find v(in) when v(out)=v(in)
plot v(out) v(in)
.endc
.end
```

It prints `vm = 8.504806e-01`, or 0.85 V. The formula and the simulator agree, because both use the same simple model.

## What happens with real transistors?

Real transistors are more complicated than the square law. So we repeated the test with the transistor models of a real process, SkyWater's open 130 nm SKY130, and tried several PMOS widths.

<figure class="fig">
<a href="/assets/img/posts/inverter-vtc.svg" title="Open the figure full size"><img src="/assets/img/posts/inverter-vtc.svg" width="560" height="430" alt="Output voltage against input voltage for PMOS to NMOS width ratios 0.5, 2 and 8. The curves cross the line out equals in at 0.80, 0.87 and 0.94 V."></a>
<figcaption>Each curve falls from 1 to 0. The dot is where it crosses the dashed line "out = in", and that is the switching threshold.</figcaption>
</figure>

With the PMOS twice as wide as the NMOS, a common choice, the simulator gives 0.87 V. Our hand estimate was 0.85 V. Part of that close match is luck, since we used round numbers, but the simple model clearly points the right way.

Why make the PMOS wider at all? Its current is carried by holes, which move more slowly through silicon than the electrons in an NMOS. The extra width makes up for that.

<figure class="fig">
<a href="/assets/img/posts/inverter-vm-vs-ratio.svg" title="Open the figure full size"><img src="/assets/img/posts/inverter-vm-vs-ratio.svg" width="560" height="400" alt="Switching threshold against the PMOS to NMOS width ratio. It rises slowly from 0.80 V at ratio 0.5 to 0.94 V at ratio 8."></a>
<figcaption>Width is a weak control. The curve gets flatter as the PMOS gets wider.</figcaption>
</figure>

This is the useful surprise. Making the PMOS **sixteen times** wider moved the threshold by only **0.15 V**. The formula hints at the reason: $$r$$ contains a square root, so four times the width only doubles $$r$$.

For this process you would need a ratio of about 3.5 to reach 0.9 V. Many designers stop near 2 and accept a threshold slightly below the middle, because a wide PMOS takes more area and is harder for the previous gate to drive.

## What else moves it?

Sizing is under your control. These are not:

| Condition (width ratio 2) | $$V_M$$ |
|---|---|
| Typical chip, 27 °C | 0.87&nbsp;V |
| Cold, −40 °C | 0.83&nbsp;V |
| Hot, 125 °C | 0.92&nbsp;V |
| Both transistors made slow, or both fast | 0.87&nbsp;V |
| Strong NMOS with weak PMOS | 0.76&nbsp;V |
| Weak NMOS with strong PMOS | 1.00&nbsp;V |

Look at the last three rows. If manufacturing makes both transistors strong or both weak, nothing changes, because the tug of war stays even. The trouble comes when **one is strong and the other is weak**. That moves the threshold by 0.11 to 0.13 V, nearly as much as the whole range of widths we tried. This is why designers simulate these mismatched cases, called skewed corners, and not only the typical one.

## Check yourself

<details markdown="1"><summary>You want an inverter that switches at a lower input voltage. Which transistor do you widen?</summary>

The NMOS. It then wins the tug of war at a lower input voltage.
</details>

<details markdown="1"><summary>In the worked example, make the PMOS four times wider. What is the new threshold?</summary>

Four times the width doubles $$r$$, from 0.8 to 1.6. Then $$V_M = (0.45 + 1.6 \times 1.35)/2.6 = 1.00$$ V.
</details>

## What to remember

1. $$V_M$$ is the input voltage where the output equals the input.
2. The stronger transistor pulls $$V_M$$ towards its own side.
3. Width moves $$V_M$$ only slowly, so do not expect to fix everything with sizing.

**Next step:** the free [CMOS Inverter guide]({{ '/learning/guides/cmos-inverter/' | relative_url }}) carries on from here to noise margins, delay and power.

<div class="sources" markdown="1">
## Sources and further reading

- TU Delft, ET4293 Digital IC Design: [The CMOS inverter, static model](https://sps.ewi.tudelft.nl/~nick/courses/digic/slides/03_inverter.pdf) (definition of $$V_M$$, and the version of the formula for short transistors).
- Cornell University, ECE 4740: [CMOS inverter lecture](https://ocw.ece.cornell.edu/files/2019/06/4740_lecture04-CMOS-inverter.pdf).
- SkyWater SKY130 [transistor models](https://github.com/google/skywater-pdk-libs-sky130_fd_pr), used for our simulations.
- Our simulation: ngspice 42, NMOS 1 µm wide, both transistors 0.15 µm long, 1.8 V supply. Values are rounded to 0.01 V.
</div>

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
