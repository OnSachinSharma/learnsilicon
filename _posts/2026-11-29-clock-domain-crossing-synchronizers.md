---
title: "Clock Domain Crossing: Why the Two-Flop Synchronizer Works, and When It Doesn't"
seo_title: "Clock Domain Crossing and the Two-Flop Synchronizer"
description: "Why signals go wrong between two clocks, how two flip-flops fix it, a simple failure-rate calculation, and a chart for choosing the right method for bits, pulses and buses."
categories: [vlsi]
tags: [cdc, metastability, verilog, synchronizer]
math: true
last_modified_at: 2026-12-29
---

Try to step onto a moving escalator without looking at the steps. Most of the time you land safely. Now and then your foot lands right on the edge between two steps, and you wobble before you find your balance.

A signal that moves from one clock to another has the same problem. The receiving clock cannot know when the signal will change, so sooner or later it looks at exactly the wrong moment. This is called a **clock domain crossing (CDC)**. Get it wrong, and you have a bug that appears rarely, at random, and often only in the finished chip.

<!--more-->

## Two words you need first

- **Clock domain:** all the flip-flops that share one clock. Most chips have several, for example one for the processor and another for the USB port.
- **Flip-flop (flop):** a one-bit memory that copies its input at each clock edge. The input must be still for a short time around the edge. That is the [setup and hold rule]({{ '/vlsi/setup-and-hold-time-explained/' | relative_url }}).

Inside one domain, tools check that the rule is always met. Between two unrelated clocks, nobody can promise that.

## What goes wrong: metastability

If the input changes too close to the edge, the flop can be caught halfway, like a ball balanced on top of a hill.

<figure class="fig">
<a href="/assets/img/posts/cdc-ball-on-hill.svg" title="Open the figure full size"><img src="/assets/img/posts/cdc-ball-on-hill.svg" width="560" height="290" alt="A ball balanced on top of a hill. One side leads down to 0 and the other side to 1."></a>
<figcaption>A flop caught halfway behaves like this ball.</figcaption>
</figure>

This state is called **metastability**. It always ends, but not on schedule. We measured this in a circuit simulator, on a flip-flop from the open SKY130 process. We moved the data closer and closer to the exact tipping point between "captured" and "missed":

<figure class="fig">
<a href="/assets/img/posts/cdc-settling-time.svg" title="Open the figure full size"><img src="/assets/img/posts/cdc-settling-time.svg" width="560" height="400" alt="Graph of flip-flop output delay against distance from the tipping point. The delay climbs in a straight line, from 207 ps at 17 ps away to 473 ps at 0.04 ps away."></a>
<figcaption>Each mark on the bottom axis is ten times closer than the last. The delay keeps climbing in a straight line.</figcaption>
</figure>

Each time the data lands about 2.7 times closer to the tipping point, the output needs about 50 ps more. That 50 ps is the flop's **settling time constant**, written $$\tau$$ (tau). A smaller $$\tau$$ means a flop that recovers faster.

The good news is hidden in the same graph. To cause a *long* delay, the data must land *unbelievably* close to the tipping point, and that is unlikely.

## The fix: give it time

You cannot prevent metastability here. You can wait for it to end. The **two-flop synchronizer** does exactly that:

<figure class="fig">
<a href="/assets/img/posts/cdc-two-flop.svg" title="Open the figure full size"><img src="/assets/img/posts/cdc-two-flop.svg" width="560" height="300" alt="A flip-flop in clock domain A drives FF1 in clock domain B, which drives FF2. FF1 may wobble and has one clock period to settle. FF2 is safe to use."></a>
<figcaption>Use only the output of FF2. Never connect anything else to FF1.</figcaption>
</figure>

FF1 takes the risk. It then has almost a full clock period to settle before FF2 looks at it.

```verilog
module sync_2ff (
  input  wire clk_b,
  input  wire rst_n,
  input  wire d_async,     // from another clock domain
  output wire q_sync
);
  (* ASYNC_REG = "TRUE" *) reg ff1, ff2;   // Xilinx: keep the two flops close

  always @(posedge clk_b or negedge rst_n)
    if (!rst_n) {ff2, ff1} <= 2'b00;
    else        {ff2, ff1} <= {ff1, d_async};

  assign q_sync = ff2;
endmodule
```

FF1 may still settle to the old value. Then the new value simply arrives one clock later. So a synchronizer gives you a **clean** signal, not an exact arrival time.

<!--ad-->

## How safe is it? A quick calculation

Engineers use the **mean time between failures (MTBF)**, the average time until a wobble lasts too long:

$$
\text{MTBF} = \frac{e^{\,t_r/\tau}}{T_W \; f_{clk} \; f_{data}}
$$

- $$t_r$$ is the time allowed for settling.
- $$T_W$$ is a small window around the edge where trouble can start.
- $$f_{clk}$$ is the receiving clock, and $$f_{data}$$ is how often the data changes.

Take our flop with $$\tau = 50$$ ps, assume $$T_W = 50$$ ps too, a 500 MHz clock, and data that changes 50 million times a second:

| Design | Time to settle | Average time between failures |
|---|---|---|
| One flop, then logic straight after it | 0.2 ns | 0.00004 seconds |
| Two flops | 1.7 ns | about 15 years |
| Three flops | 3.4 ns | far longer than the age of the universe |

The settling time sits in the exponent, so a little more time helps enormously.

Is 15 years good enough? For one chip, perhaps. But sell **a million chips** and, across all of them, one fails about every **8 minutes**. That is why fast designs use three flops, and why you should do this sum instead of trusting "two is always enough". It also gets worse when $$\tau$$ grows, for example at low supply voltage. At a slower clock, two flops are usually plenty.

## Trap 1: do not synchronize a bus bit by bit

Suppose a 4-bit counter crosses to another clock, with a two-flop synchronizer on each wire. It looks safe. It is not.

<figure class="fig">
<a href="/assets/img/posts/cdc-gray-code.svg" title="Open the figure full size"><img src="/assets/img/posts/cdc-gray-code.svg" width="560" height="350" alt="Counting from 7 to 8 in binary changes four bits, so a sample can read 0, 15 or 10. In Gray code only one bit changes, so a sample reads 7 or 8."></a>
<figcaption>The cure is to change only one bit at a time.</figcaption>
</figure>

The wires never change at exactly the same instant. If the receiving clock samples in the middle, it gets a mix of old and new bits, a number that never existed. We simulated this with wires that differed by only 0.1 to 0.3 ns. In 100,000 samples, the binary counter made **1,394 wrong jumps**. The same counter in **Gray code**, where only one bit changes at each step, made **none**.

Gray code works only for values that move one step at a time. For any other data, hold the word still and synchronize a single "ready" bit. When the receiver has taken the word, it sends an "acknowledge" bit back the same way. This is called a **handshake**.

## Trap 2: short pulses disappear

A pulse that lasts one cycle of a fast clock can start and end between two edges of a slow clock. In our simulation, a 5 ns pulse was sent into a domain with a 15.7 ns clock. Only **319 of 1,001 pulses** arrived.

The fix is to send a change instead of a pulse. Flip a bit for every pulse, synchronize that bit, and look for a change on the other side:

```verilog
// Fast side: flip a bit for every pulse
always @(posedge clk_a or negedge rst_n)
  if (!rst_n)       toggle <= 1'b0;
  else if (pulse_a) toggle <= ~toggle;

// Slow side: synchronize it, then detect a change
always @(posedge clk_b or negedge rst_n)
  if (!rst_n) {s3, s2, s1} <= 3'b000;
  else        {s3, s2, s1} <= {s2, s1, toggle};

assign pulse_b = s2 ^ s3;
```

With this version, all 1,001 pulses arrived. The pulses must still be far enough apart. A safe rule is to hold each new level across at least **three edges** of the receiving clock.

## Trap 3: logic on the crossing wire

The wire that crosses must come **straight from a flop**. Logic gates can produce tiny false pulses while their inputs are changing. Inside one domain these die out before the next edge. Another clock can sample one and treat it as real.

## Which method should I use?

<figure class="fig">
<a href="/assets/img/posts/cdc-which-method.svg" title="Open the figure full size"><img src="/assets/img/posts/cdc-which-method.svg" width="560" height="440" alt="Chart. Slow control bit: two-flop synchronizer. Short pulse: toggle then synchronize. Counter: Gray code. Occasional word: handshake. Steady stream: asynchronous FIFO."></a>
<figcaption>Start with what you are sending, then read across.</figcaption>
</figure>

An **asynchronous FIFO** is a small memory written by one clock and read by the other. Inside, it uses the ideas above: its read and write positions cross in Gray code.

## Ordinary simulation will not find these bugs

A normal Verilog simulation has perfect flops that never wobble, so a design with a missing synchronizer can pass every test. Chip teams therefore run a separate **CDC check**, a tool that examines every crossing in the design and reports the unsafe ones. If your design has more than one clock, plan for this step.

## Check yourself

<details markdown="1"><summary>Does a two-flop synchronizer prevent metastability?</summary>

No. FF1 can still become metastable. The synchronizer gives it time to settle before anyone uses the value.
</details>

<details markdown="1"><summary>One signal is needed in two places in the new domain. Can you use two separate synchronizers?</summary>

Avoid it. One may deliver the change a clock earlier than the other, so the two places would disagree for a cycle. Synchronize once, then share the result.
</details>

<details markdown="1"><summary>You must send an 8-bit temperature reading across once per second. Which method?</summary>

A handshake. The value can jump by any amount, so Gray code does not fit, and one word per second does not need a FIFO.
</details>

## What to remember

1. Metastability cannot be prevented between unrelated clocks. Give it time to end.
2. Two flops are for **one bit**. Add a third for fast clocks or high volume.
3. Buses need Gray code, a handshake or a FIFO. Short pulses need a toggle.

**Next step:** read the free [Static Timing Analysis guide]({{ '/learning/guides/static-timing-analysis/' | relative_url }}) for how timing is checked inside a single clock domain.

<div class="sources" markdown="1">
## Sources and further reading

- R. Ginosar: [Metastability and Synchronizers: A Tutorial](https://webee.technion.ac.il/~ran/papers/Metastability%20and%20Synchronizers.posted.pdf), IEEE Design & Test, 2011 (failure-rate formula, number of flops, common mistakes).
- C. E. LaForest: [A Primer on Clock Domain Crossing Theory](https://fpgacpu.ca/fpga/cdc.html) (three-edge rule, no logic before the synchronizer).
- SkyWater SKY130 [standard-cell library](https://github.com/google/skywater-pdk-libs-sky130_fd_sc_hd) (the flip-flop we simulated, `dfxtp_1`).
- Our experiments: ngspice 42 for the flop (typical transistors, 1.8 V, 27 °C, no wiring parasitics, so real values will differ) and Icarus Verilog 12.0 for the counter and pulse tests. The settling times in the table are the clock period minus our flop's 191 ps delay and 109 ps setup time.
</div>

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
