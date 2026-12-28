---
title: "The Current Buffer: Why the Common-Gate Stage Earns Its Place"
seo_title: "Common-Gate Current Buffer: Worked Example"
description: "A short guide to the current buffer: what an ideal one does, how a single common-gate transistor comes close, a worked example with real numbers, and where the circuit turns up in cascodes, LNAs and op-amp compensation."
categories: [electronics]
tags: [analog, amplifiers, common-gate, cascode]
math: true
---

A voltage buffer is the circuit everyone learns first: the source follower copies a voltage and can drive a heavy load. Its mirror image gets far less attention. A **current buffer** takes a current in through a very low impedance and delivers the same current out through a very high one. In CMOS, the common-gate stage does that job, and it sits quietly inside many circuits analog designers use every day.

<!--more-->

## What an ideal current buffer does

An ideal current buffer has three properties:

- **Current gain of one.** The output current equals the input current.
- **Zero input resistance.** All of the source's current flows in, none is lost in the source's own resistance.
- **Infinite output resistance.** The current it delivers does not change with the load voltage.

It is the dual of the voltage buffer, which has infinite input resistance and zero output resistance. The point of either one is not gain. It is **impedance transformation**: it lets a weak signal source drive something it could not drive directly.

## The common-gate stage

Tie the gate of an NMOS to a fixed bias, feed the signal current into the source, and take the output from the drain. The current entering the source has nowhere to go but through the channel, so the drain current follows it, and the current gain is close to one.

The interesting numbers are the two resistances. With a drain load $$R_D$$ and output resistance $$r_o$$, ignoring body effect:

$$
R_{in} = \frac{R_D + r_o}{1 + g_m r_o} \approx \frac{1}{g_m} \quad \text{(when } R_D \ll r_o\text{)}
$$

$$
R_{out} = r_o + R_S\,(1 + g_m r_o) \approx g_m r_o R_S
$$

where $$R_S$$ is the resistance of whatever drives the source. Looking in, the source sees roughly $$1/g_m$$. Looking back from the drain, the load sees the driver's resistance multiplied by the intrinsic gain $$g_m r_o$$. Body effect raises the effective transconductance to $$g_m + g_{mb}$$ and shifts both results a little, but the picture stays the same.

## A worked example

Take $$g_m = 2$$ mS and $$r_o = 25$$ kΩ, so $$g_m r_o = 50$$. The drain load is $$R_D = 10$$ kΩ and the driver is a current source with $$R_S = 100$$ kΩ.

- $$R_{in} = (10 + 25)\text{ kΩ} / 51 \approx 686$$ Ω. That is a little above $$1/g_m = 500$$ Ω, because the load is not negligible.
- The share of the driver's current that enters the buffer is $$R_S/(R_S + R_{in}) \approx 99.3\%$$.
- $$R_{out} \approx 25\text{ kΩ} + 100\text{ kΩ} \times 51 \approx 5.1$$ MΩ.

So a 100 kΩ source has become a 5 MΩ one, with almost no signal lost on the way. That is the whole trick.

The first formula also hides a trap that interviewers like. If the drain load is an ideal current source ($$R_D \to \infty$$), $$R_{in}$$ is no longer small at all. The low-impedance source node holds only while the drain sees a modest load.

## Where it shows up

**The cascode.** A common-source transistor followed by a common-gate one is a transconductor followed by a current buffer. The common-gate device passes the signal current through and multiplies the output resistance by about $$g_m r_o$$, which is why a cascode gets far more gain than a single stage. It also holds the first transistor's drain at a low impedance, which suppresses the Miller effect on its gate-drain capacitance.

**Wideband and RF inputs.** The gate is at AC ground, so the gate-drain capacitance is not multiplied by any gain, and the input pole sits roughly at $$g_m/C_S$$, where $$C_S$$ is the total capacitance at the source. Because $$R_{in} \approx 1/g_m$$, setting $$g_m = 20$$ mS gives a broadband 50 Ω match, which is why common-gate low-noise amplifiers are a standard choice. The same low input resistance makes the stage a good front end for a photodiode, whose large capacitance would otherwise set a slow pole.

**Op-amp compensation.** In a two-stage Miller op-amp, the compensation capacitor carries signal forward from the first stage to the output as well as backward, and that feedforward path creates a right-half-plane zero. Ahuja's 1983 technique puts a common-gate current buffer in series with the capacitor, so current still flows back to the high-impedance node but the forward path is blocked. Variants of this "indirect" compensation are still common in low-power designs.

**Regulated cascodes.** Adding a small amplifier that holds the source node of the cascode device steady raises its output resistance by a further factor of that amplifier's gain, as Säckinger and Guggenbühl showed in 1990.

## Key takeaways

- A current buffer has unity current gain, low input resistance and high output resistance.
- The common-gate stage gives $$R_{in} \approx 1/g_m$$ and $$R_{out} \approx g_m r_o R_S$$, but only while its drain load stays moderate.
- It is the upper half of every cascode, a broadband input stage, and a tool for removing the right-half-plane zero in Miller-compensated op-amps.

## Sources

- B. Razavi, *Design of Analog CMOS Integrated Circuits*, 2nd ed., McGraw-Hill, 2017, Chapter 3 (common-gate stage and cascode).
- A. S. Sedra and K. C. Smith, *Microelectronic Circuits*, Oxford University Press, chapters on single-stage amplifiers and the cascode.
- B. K. Ahuja, "[An improved frequency compensation technique for CMOS operational amplifiers](https://doi.org/10.1109/JSSC.1983.1052012)," *IEEE Journal of Solid-State Circuits*, vol. 18, no. 6, pp. 629–633, December 1983.
- E. Säckinger and W. Guggenbühl, "A high-swing, high-impedance MOS cascode circuit," *IEEE Journal of Solid-State Circuits*, vol. 25, no. 1, pp. 289–298, February 1990.

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
