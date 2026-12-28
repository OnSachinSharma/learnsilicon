---
title: "Setup and Hold Time, Explained with Verilog and a Little Maths"
seo_title: "Setup and Hold Time Explained, with Examples"
description: "What setup and hold time mean, measured on a real flip-flop, with pictures, one worked example and a flow chart for fixing violations. Written for first-time readers."
categories: [vlsi]
tags: [sta, timing, verilog, flip-flops]
math: true
last_modified_at: 2026-12-29
---

Think of taking a photo of a friend. They must stand still a moment **before** you press the button, and stay still a moment **after**. If they move in between, the photo is blurred.

A flip-flop takes a photo of its input on every clock edge. **Setup time** is how long the input must be still before the edge. **Hold time** is how long it must stay still after it. Almost all of digital timing is built on these two numbers.

<!--more-->

## Three words you need first

- **Clock:** a signal that switches between 0 and 1 at a steady rate. All parts of the circuit follow it.
- **Clock edge:** the instant the clock goes from 0 to 1.
- **Flip-flop (or flop):** a one-bit memory. At each clock edge it copies its input D to its output Q, then holds that value until the next edge.

<figure class="fig">
<a href="/assets/img/posts/setup-hold-window.svg" title="Open the figure full size"><img src="/assets/img/posts/setup-hold-window.svg" width="560" height="300" alt="Timing drawing: the data signal may change freely, except in a shaded window that starts one setup time before the clock edge and ends one hold time after it."></a>
<figcaption>The data may change at any time outside the shaded window. Inside it, the data must be still.</figcaption>
</figure>

If the data changes inside the window, the flop may store the wrong value. It can also become **metastable**, which means its output takes an unpredictable time to settle to 0 or 1. ([This article on clock domain crossing]({{ '/vlsi/clock-domain-crossing-synchronizers/' | relative_url }}) shows what to do when you cannot avoid that.)

## Where do the numbers come from?

Setup time is not a law of physics written on the flop. Somebody measures it. We repeated the measurement in a circuit simulator, using a flip-flop from SkyWater's open 130 nm chip process (SKY130).

The method is simple. Make the data arrive closer and closer to the clock edge, and time how long the output takes to respond.

<figure class="fig">
<a href="/assets/img/posts/setup-time-measured.svg" title="Open the figure full size"><img src="/assets/img/posts/setup-time-measured.svg" width="560" height="400" alt="Graph of clock-to-output delay against data arrival. The delay is about 191 ps when data arrives early, rises to 210 ps when data arrives 109 ps before the edge, and the flop fails to capture the data below about 91 ps."></a>
<figcaption>Read it from left to right. Early data gives a normal delay of 191 ps. As the data gets later, the flop slows down, and then it misses the data completely.</figcaption>
</figure>

The flop does not fail suddenly. It gets slower first. So engineers draw the line a little before the failure: **setup time is the point where the flop has become 10% slower than normal.** In our simulation that is 109 ps before the edge. The library file supplied with the process uses the same 10% rule and lists about 104 ps for a similar case.

Hold time is found the same way, by changing the data closer and closer *after* the edge.

<div class="note" markdown="1">
**Hold time can be negative.** Our flop's hold time came out at about −28 ps when the data rises. This is normal. The data needs longer than the clock to get inside the cell, so a change just before the edge arrives too late to do any harm.
</div>

## From one flop to a real circuit

In a chip, data leaves one flop, passes through some logic and is captured by the next flop.

<figure class="fig">
<a href="/assets/img/posts/setup-hold-path.svg" title="Open the figure full size"><img src="/assets/img/posts/setup-hold-path.svg" width="560" height="250" alt="Flip-flop FF1 launches data into a cloud of logic, and flip-flop FF2 captures the result. Both use the same clock."></a>
<figcaption>Every timing check is about a path like this one: launch, travel, capture.</figcaption>
</figure>

Here is the same circuit in Verilog. The adder is the logic in the middle.

```verilog
module reg2reg (
  input  wire       clk,
  input  wire [7:0] a, b,
  output reg  [8:0] sum_q
);
  reg [7:0] a_q, b_q;

  always @(posedge clk) begin   // FF1: launch
    a_q <= a;
    b_q <= b;
  end

  always @(posedge clk)         // adder, then FF2: capture
    sum_q <= a_q + b_q;
endmodule
```

You need three more names:

- **Clock-to-Q delay** $$t_{cq}$$: how long FF1 takes to show its new value after the edge.
- **Logic delay** $$t_{logic}$$: how long the adder takes. It has a slowest case and a fastest case.
- **Skew** $$t_{skew}$$: how much later the clock reaches FF2 than FF1. The wires are never perfectly equal.

<!--ad-->

## The setup check: is the slowest data in time?

Data launched at one edge must be ready, and still, one setup time before the **next** edge. One clock period $$T$$ is all the time there is:

$$
t_{cq} + t_{logic,max} + t_{setup} \;\le\; T + t_{skew}
$$

The time left over is called **slack**. Positive slack is good. Negative slack means the data is late.

## The hold check: is the fastest data slow enough?

This one surprises most beginners. At the **same** edge, FF2 is still capturing the old value while FF1 is already sending the new one. If the new value gets there too quickly, it spoils the old one:

$$
t_{cq} + t_{logic,min} \;\ge\; t_{hold} + t_{skew}
$$

Look for $$T$$ in this formula. It is not there. **So a slower clock cannot fix a hold problem.** A finished chip with a setup problem can often be run at a lower speed. A chip with a hold problem fails at every speed.

## One worked example

Take a 1 GHz clock, so $$T = 1000$$ ps. The numbers below are chosen to be easy to add.

| Quantity | Value |
|---|---|
| Clock-to-Q | 80&nbsp;ps |
| Slowest logic | 620&nbsp;ps |
| Fastest logic | 40&nbsp;ps |
| Setup time | 50&nbsp;ps |
| Hold time | 30&nbsp;ps |
| Skew (FF2's clock is later) | 20&nbsp;ps |

<figure class="fig">
<a href="/assets/img/posts/setup-hold-budget.svg" title="Open the figure full size"><img src="/assets/img/posts/setup-hold-budget.svg" width="560" height="330" alt="Two bars. Setup: 80 plus 620 plus 50 is 750 ps against a limit of 1020 ps, leaving 270 ps. Hold: 80 plus 40 is 120 ps against a need of 50 ps, leaving 70 ps."></a>
<figcaption>The whole example in one picture. Slack is simply the gap that is left.</figcaption>
</figure>

**Setup:** the data needs $$80 + 620 + 50 = 750$$ ps. It has $$1000 + 20 = 1020$$ ps. Slack is **270 ps**, so it passes.

**Hold:** the new data arrives after $$80 + 40 = 120$$ ps. It must not arrive before $$30 + 20 = 50$$ ps. Slack is **70 ps**, so it passes.

**How fast could this clock run?** Shrink $$T$$ until setup slack is zero: $$T = 750 - 20 = 730$$ ps, which is about **1.37 GHz**.

Notice what the skew did. The late clock at FF2 gave the setup check 20 ps extra and took 20 ps away from the hold check. Skew always helps one and hurts the other.

## What if a check fails?

<figure class="fig">
<a href="/assets/img/posts/setup-hold-fix-flow.svg" title="Open the figure full size"><img src="/assets/img/posts/setup-hold-fix-flow.svg" width="560" height="420" alt="Flow chart. Setup failure: use faster or bigger cells, simplify the logic, add a pipeline register, or give the path a later capture clock. Hold failure: add delay cells on the short path, reduce skew, then check setup again."></a>
<figcaption>Setup fixes make the slow path faster. Hold fixes make the fast path slower.</figcaption>
</figure>

Two of these need a word of explanation. A **pipeline register** cuts a long path into two shorter ones, so the result appears one clock cycle later. Giving FF2 a **later clock on purpose** is called useful skew. It borrows time from the path that comes after FF2, so that path must have some to spare.

## Check yourself

<details markdown="1"><summary>The slowest logic grows to 920 ps. Does the example still pass setup at 1 GHz?</summary>

No. $$80 + 920 + 50 = 1050$$ ps, but only 1020 ps is available. Slack is −30 ps.
</details>

<details markdown="1"><summary>The skew grows from 20 ps to 100 ps. Which check fails?</summary>

Hold. The new data still arrives after 120 ps, but it must now wait until $$30 + 100 = 130$$ ps. Hold slack is −10 ps. Setup gets easier, with 350 ps of slack.
</details>

<details markdown="1"><summary>A chip comes back from the factory and works only below 800 MHz. Setup or hold?</summary>

Most likely setup, because slowing the clock helped. A hold problem does not go away at a lower clock speed.
</details>

## What to remember

1. Setup is about the **slowest** path and the **next** edge.
2. Hold is about the **fastest** path and the **same** edge.
3. A slower clock can rescue setup, but never hold.

**Next step:** put your own numbers into the [timing calculator]({{ '/learning/timing-calculator/' | relative_url }}), or read the free [Static Timing Analysis guide]({{ '/learning/guides/static-timing-analysis/' | relative_url }}) to see how tools check millions of these paths.

<div class="sources" markdown="1">
## Sources and further reading

- Cornell University, ECE 2300: [timing analysis notes](https://web.csl.cornell.edu/courses/ece2300/pdf/timing-analysis-notes.pdf) (setup and hold conditions, with and without skew).
- G. L. Zhang, B. Li, U. Schlichtmann: [PieceTimer](https://arxiv.org/pdf/1705.04993), 2017 (how setup and hold times are read from the clock-to-Q curve).
- SkyWater SKY130 [standard-cell library](https://github.com/google/skywater-pdk-libs-sky130_fd_sc_hd) (the flip-flop we simulated, `dfxtp_1`, and its library timing).
- Our simulation: ngspice 42, typical transistors, 1.8 V, 27 °C, 40 ps input ramps, 5 fF load, transistor-level netlist without wiring parasitics. Expect small differences from the official library numbers.
</div>

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
