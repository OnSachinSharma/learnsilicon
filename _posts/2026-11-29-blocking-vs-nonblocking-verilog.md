---
title: "Blocking vs Non-Blocking Assignments in Verilog: The Rule That Prevents Race Conditions"
seo_title: "Blocking vs Non-Blocking Assignments in Verilog"
description: "What = and <= really do, shown with simple figures and small experiments you can run: a shift register that collapses, a race with two different answers, and one easy rule."
categories: [vlsi]
tags: [verilog, rtl, simulation, synthesis]
last_modified_at: 2026-12-29
---

Imagine three people in a line, each holding a card. On a whistle, everyone hands their card to the next person **at the same moment**. Each card moves one place.

Now change the rule. The first person passes a card, then the second person passes on whatever they hold *now*, then the third. One card runs all the way to the end on a single whistle.

That is the whole difference between `<=` and `=` in Verilog. Flip-flops behave like the first line of people, so they need `<=`.

<!--more-->

## The two operators

- **Blocking, `=`** : work out the value and store it **now**. The next line sees the new value. The name means that the next line is blocked until this one has finished.
- **Non-blocking, `<=`** : work out the value now, but store it **a little later**, together with all the others. Every line sees the old values.

## See it on a shift register

A shift register is a row of flip-flops that moves data along by one place on every clock edge. Here it is, written both ways:

```verilog
// WRONG: blocking
always @(posedge clk) begin
  q1 = d;
  q2 = q1;   // q1 has already changed
  q3 = q2;   // q2 has already changed
end

// RIGHT: non-blocking
always @(posedge clk) begin
  q1 <= d;
  q2 <= q1;  // uses the old q1
  q3 <= q2;  // uses the old q2
end
```

<figure class="fig">
<a href="/assets/img/posts/nba-shift-register.svg" title="Open the figure full size"><img src="/assets/img/posts/nba-shift-register.svg" width="560" height="400" alt="Three registers all holding 0 with d equal to 1. After one clock edge, the blocking version holds 1, 1, 1 and the non-blocking version holds 1, 0, 0."></a>
<figcaption>The same input and the same clock edge. Only the operator is different.</figcaption>
</figure>

This is not only a simulation problem. We gave both versions to Yosys, a free tool that turns Verilog into gates. The non-blocking version became **three flip-flops**. The blocking version became **one**, because all three outputs always hold the same value. The circuit you wanted is gone, and the code gave no error.

## Why it works: one instant, two phases

A simulator cannot really do everything at once. So at each clock edge it splits the work into two phases.

<figure class="fig">
<a href="/assets/img/posts/nba-two-phases.svg" title="Open the figure full size"><img src="/assets/img/posts/nba-two-phases.svg" width="560" height="400" alt="Phase 1: the simulator works out every right-hand side and stores blocking results at once. Phase 2: it stores all the non-blocking results together. Then time moves on."></a>
<figcaption>Phase 2 starts only after phase 1 has finished for every block in the design.</figcaption>
</figure>

Verilog's standard calls these the *active* and *NBA* (non-blocking assignment) regions. The idea is simple: **first everyone reads, then everyone writes.** This is close to what real flip-flops do. They all capture their inputs at the edge, before any output has had time to change.

<!--ad-->

## The hidden danger: a race

In the example above, the order of the lines decided the result. Now put each register in its own block. Which block runs first? The standard does not say, so a simulator may choose either order.

Try it. This is a complete file:

```verilog
module race;
  reg clk = 0, d = 1, q1 = 0, q2 = 0;

  always @(posedge clk) q1 = d;    // block A
  always @(posedge clk) q2 = q1;   // block B

  initial begin
    #5 clk = 1;
    #1 $display("q1=%b q2=%b", q1, q2);
    $finish;
  end
endmodule
```

We ran it in the free simulator Icarus Verilog. Then we swapped blocks A and B in the file, which should change nothing, and ran it again. With `=`, the answer for `q2` changed. With `<=`, it stayed the same.

<figure class="fig">
<a href="/assets/img/posts/nba-race.svg" title="Open the figure full size"><img src="/assets/img/posts/nba-race.svg" width="560" height="330" alt="Table of q2 after one clock edge. Blocking gives 1 if the q1 block runs first and 0 if the q2 block runs first. Non-blocking gives 0 in both cases."></a>
<figcaption>The correct answer is 0, because q2 should receive the old q1.</figcaption>
</figure>

Neither blocking result is a bug in the simulator. Both are allowed. This is called a **race condition**, and it is dangerous for one reason: your test can pass today and fail in another tool, or after a harmless edit. The synthesised hardware may also behave differently from your simulation.

## One rule for choosing

<figure class="fig">
<a href="/assets/img/posts/nba-which-one.svg" title="Open the figure full size"><img src="/assets/img/posts/nba-which-one.svg" width="560" height="300" alt="Flow chart. If the always block waits for a clock edge, use non-blocking everywhere in it. If not, use blocking everywhere in it."></a>
<figcaption>One question is enough to decide.</figcaption>
</figure>

**Why is `=` right for plain logic?** Because there you *want* each line to use the result of the line before:

```verilog
always @(*) begin
  sum   = a ^ b;
  carry = a & b;
  out   = sum ^ cin;   // needs the new sum
end
```

With `<=`, the last line would first use the old `sum`. The block would then have to run a second time to correct itself.

<div class="note" markdown="1">
**A different bug that looks similar.** In a plain logic block, give every output a value in every case. If you write `if (sel) y = a;` with no `else`, `y` has to remember its old value, and the tool adds a memory element called a **latch**. The easy fix is a default on the first line, such as `y = b;`.
</div>

## Check yourself

<details markdown="1"><summary>On a clock edge you write <code>a &lt;= b;</code> and then <code>b &lt;= a;</code>. What happens?</summary>

They swap. Both right-hand sides are read first, using the old values, and then both are stored. With `=` you would lose the old value of `a`, and both would end up equal to `b`.
</details>

<details markdown="1"><summary>Can you make the blocking shift register work by reordering its lines?</summary>

Yes. Write `q3 = q2; q2 = q1; q1 = d;` and it works inside one block. But it breaks as soon as someone reorders the lines or moves one into another block. Using `<=` works in any order.
</details>

<details markdown="1"><summary>You print a register with <code>$display</code> right after a <code>&lt;=</code> line and see the old value. Is that a bug?</summary>

No. `$display` runs in phase 1, before the new value is stored. Use `$strobe`, which prints at the end of the time step.
</details>

## What to remember

1. `=` stores now. `<=` reads now and stores together with the others.
2. Clocked blocks use `<=`. Plain logic blocks use `=`.
3. Never mix them in one block, and set each signal from only one block.

**Next step:** practise in the free [Verilog course]({{ '/learning/verilog-fundamentals/' | relative_url }}), which covers combinational and clocked blocks one at a time.

<div class="sources" markdown="1">
## Sources and further reading

- C. E. Cummings: [Nonblocking Assignments in Verilog Synthesis, Coding Styles That Kill!](https://rfsoc.mit.edu/6S965/_static/F24/lectures/CummingsSNUG2000SJ_NBA.pdf), SNUG 2000. The classic paper on this topic, with eight guidelines and many more examples.
- IEEE Std 1364 (Verilog) and IEEE Std 1800 (SystemVerilog) define the order of events inside a time step.
- Our experiments: Icarus Verilog 12.0 for simulation and Yosys 0.33 for synthesis.
</div>

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
