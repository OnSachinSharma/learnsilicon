---
title: "LDO Regulators Explained: Dropout, Quiescent Current and Stability"
seo_title: "LDO Regulator: Dropout, Quiescent Current, Stability"
description: "How a low-dropout regulator works, what dropout voltage and quiescent current really mean, why stability is the hard part, and why quiescent current matters so much in battery-powered and implantable devices."
categories: [electronics]
tags: [analog, ldo, power-management, low-power]
math: true
---

Almost every chip needs a clean, steady supply voltage, but batteries droop and switching regulators are noisy. The **low-dropout regulator (LDO)** sits between the two: a small linear regulator that holds its output steady even when the input is only slightly higher. This article covers how an LDO works and the three numbers that define one.

<!--more-->

## The basic loop

An LDO has four parts:

1. A **reference voltage** $$V_{REF}$$, usually from a bandgap.
2. An **error amplifier** that compares a scaled-down copy of the output with $$V_{REF}$$.
3. A **pass transistor**, usually a large PMOS, that sits between input and output and acts as a variable resistor.
4. A **feedback divider** $$R_1$$, $$R_2$$ from output to ground.

The loop adjusts the pass transistor's gate until the divided output equals the reference:

$$
V_{OUT} = V_{REF}\left(1 + \frac{R_1}{R_2}\right)
$$

For example, with $$V_{REF} = 1.2$$ V, a 1.8 V output needs $$R_1/R_2 = 0.5$$.

## Number 1: dropout voltage

The **dropout voltage** is the smallest input-output difference at which the regulator still regulates:

$$
V_{DO} = V_{IN,min} - V_{OUT}
$$

With a PMOS pass device, the transistor can be driven fully on (its gate pulled to ground), and the dropout is roughly the load current times the on-resistance of the pass device:

$$
V_{DO} \approx I_{LOAD} \cdot R_{on}
$$

A lower dropout means a larger pass transistor, which costs more area and adds gate capacitance (and that affects stability, below). Low dropout matters because it lets a battery be used further down its discharge curve.

<!--ad-->

## Number 2: quiescent current

The **quiescent current** $$I_Q$$ is what the regulator itself consumes: the error amplifier, the reference and the divider. It is wasted from the battery's point of view, and at light load it dominates.

Efficiency is

$$
\eta = \frac{V_{OUT}\, I_{LOAD}}{V_{IN}\,(I_{LOAD} + I_Q)}
$$

At heavy load $$\eta \approx V_{OUT}/V_{IN}$$, but at light load $$I_Q$$ takes over. Consider a 200 mAh battery feeding only the regulator's own overhead:

| Quiescent current | Battery life from overhead alone |
|---|---|
| 50 µA | 4,000 hours (about 5.5 months) |
| 5 µA | 40,000 hours (about 4.6 years) |
| 0.5 µA | 400,000 hours (about 46 years) |

This is why devices that must run for years on one battery, such as wearables, wireless sensors and medical implants, push quiescent current down to the sub-microampere range.

## Number 3: stability

An LDO is a feedback loop, and feedback loops can oscillate. The challenge is that the LDO has **two significant poles**:

- the **output pole**, set by the load capacitance and the output resistance. Its position **moves with load current**, because the pass transistor's resistance changes.
- the **gate pole**, set by the error amplifier's output resistance and the large gate capacitance of the pass transistor.

Two low-frequency poles can give 180° of phase shift, and the design must keep enough **phase margin** across the whole load range, from no load to full load.

Two common approaches:

- **Externally compensated LDOs** use a large output capacitor (often microfarads). The output pole becomes dominant, and the capacitor's **ESR** can add a helpful zero.
- **Capacitor-less (capless) LDOs** remove the off-chip capacitor to save pins and board space, which is attractive in a system-on-chip. They rely on on-chip compensation such as Miller compensation and must handle fast load steps without a big capacitor to absorb them.

## Other specifications

| Spec | What it measures |
|---|---|
| **Line regulation** | Change in $$V_{OUT}$$ per volt of change in $$V_{IN}$$ |
| **Load regulation** | Change in $$V_{OUT}$$ across the load-current range |
| **PSRR** | How well supply ripple is kept out of the output, versus frequency |
| **Load transient** | Overshoot/undershoot and settling time after a step in load current |

These specs trade off against each other. More loop gain improves regulation and PSRR but makes stability harder, and more quiescent current speeds up the transient response but drains the battery.

## Key takeaways

- An LDO is an error amplifier, a pass transistor and a divider in a loop: $$V_{OUT} = V_{REF}(1 + R_1/R_2)$$.
- Dropout sets how far the battery can discharge, and quiescent current sets how long it lasts at light load.
- Stability across the full load range is the central design challenge, especially for capless on-chip LDOs.
