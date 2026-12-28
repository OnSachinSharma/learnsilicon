---
title: "Sequential Logic: Flip-Flops, Resets and Counters"
seo_title: "Verilog Flip-Flops, Resets and Counters"
course: verilog-fundamentals
kind: lesson
lesson: 6
permalink: /learning/verilog-fundamentals/sequential-logic-flip-flops-resets-counters/
description: "Describe flip-flops with always @(posedge clk), choose between synchronous and asynchronous reset, build a counter with an enable, and see why one wrong assignment operator turns three flip-flops into one."
objectives:
  - "Write flip-flops, registers and enables with always @(posedge clk)"
  - "Explain why clocked blocks use non-blocking <="
  - "Write synchronous and asynchronous resets, and know when each is used"
  - "Design a modulo-N counter with a terminal-count output"
---

## Why this matters on a real chip

A three-stage shift register delays a signal by three clock cycles. Written with `=` instead of `<=`, it looks almost identical, simulates without errors, and synthesises to **one** flip-flop instead of three. Yosys 0.33 reports exactly that for the code in this lesson. The delay the rest of the design depends on is gone, and the bug only shows up when someone counts cycles. Choosing the assignment operator is not a style preference; it decides how much hardware you get.

**Before you start:** [Lesson 5](/learning/verilog-fundamentals/combinational-always-blocks/) (combinational `always` blocks and blocking `=`).

## The idea: a flip-flop samples on the edge and holds until the next one

A D flip-flop copies its input `d` to its output `q` at each rising clock edge and holds `q` steady in between. In Verilog:

```verilog
always @(posedge clk)
  q <= d;
```

Every register, counter and state machine on a synchronous chip is built from this one pattern. Three rules make clocked blocks behave like hardware:

1. **Only the clock (and an asynchronous reset) in the event list.** `@(posedge clk)` means "act on the rising edge, and do nothing otherwise".
2. **Use non-blocking `<=`.** All right-hand sides are read first, using the values from before the edge; all left-hand sides are updated afterwards ([IEEE 1800-2017, clause 4.9.4](#sources)). That is exactly what real flip-flops do: every one samples at the same instant.
3. **One clocked block per group of related registers, and never assign the same register from two blocks.**

An **enable** is just a condition: when it is false, the register keeps its value, which in hardware is a flip-flop with an enable pin (or a mux feeding `q` back to `d`).

```verilog
always @(posedge clk)
  if (en) q <= d;       // no else needed: holding is what a flip-flop does
```

Note the difference from Lesson 5. A missing `else` in a *combinational* block creates an unwanted latch. In a *clocked* block, holding the old value is the point.

<div class="try" markdown="1">
**Predict before you read on:** in the shift register below, `d` goes high for one clock. After the first rising edge, which of `q1`, `q2`, `q3` are 1 in each version?
</div>

## Worked example 1: the shift register that lost two flip-flops

```verilog
// Wrong: blocking assignments in a clocked block
always @(posedge clk) begin
  q1 = d;
  q2 = q1;   // reads the q1 written one line above
  q3 = q2;
end

// Right: non-blocking assignments
always @(posedge clk) begin
  q1 <= d;
  q2 <= q1;  // reads q1 as it was before the edge
  q3 <= q2;
end
```

Follow the first rising edge with `d` = 1:

1. **Blocking version.** `q1` becomes 1. The next line reads the *new* `q1`, so `q2` becomes 1, and then `q3` becomes 1. The input reaches `q3` in a single cycle.
2. **Non-blocking version.** All three right-hand sides are read first: `d` = 1, old `q1`, old `q2`. Then the updates happen together. Only `q1` changes to 1 on this edge; `q2` gets it on the next edge, and `q3` one edge after that.
3. **What synthesis builds.** Yosys 0.33 `synth` gives one `$_DFF_P_` cell for the blocking version and three for the non-blocking version. In the blocking version, `q1` and `q2` are just names for wires.

In Icarus Verilog 12, with `d` high for one cycle, the blocking version shows `q3` = 1 right after edge 1; the non-blocking version shows it after edge 3. That two-cycle difference is the bug.

## Resets: synchronous or asynchronous

A reset forces registers to a known value at power-up. Without one, a register starts as `x` in simulation and as an unknown 0 or 1 on silicon.

**Synchronous reset:** reset is just another input, checked on the clock edge.

```verilog
always @(posedge clk)
  if (rst) q <= 1'b0;
  else     q <= d;
```

**Asynchronous reset:** reset acts immediately, without waiting for a clock, so it goes in the event list.

```verilog
always @(posedge clk or negedge rst_n)   // rst_n: active-low reset
  if (!rst_n) q <= 1'b0;
  else        q <= d;
```

| | Synchronous | Asynchronous |
|---|---|---|
| Needs a running clock to reset | Yes | No |
| Reset logic | Sits in the data path, before `d` | Uses the flip-flop's reset pin |
| Main risk | Reset pulse shorter than a clock period is missed | Reset released close to a clock edge can make flops leave reset on different cycles |
| Common fix | Hold reset for several cycles | Assert asynchronously, release through a two-flop reset synchroniser |

Many ASIC teams use asynchronous assertion with synchronised release; many FPGA flows prefer synchronous reset or none for data registers. Cummings and Mills compare both in detail ([2002](#sources)). The release problem is a clock-domain-crossing problem; see [CDC and synchronisers](/vlsi/clock-domain-crossing-synchronizers/) for the two-flop circuit it uses.

## Worked example 2: a mod-10 counter with enable

A decade counter counts 0 to 9 and wraps, and raises a terminal-count pulse `tc` on the cycle it wraps. Chain `tc` into the enable of a second counter and you have two decimal digits.

```verilog
module cnt10 (
  input  wire       clk,
  input  wire       rst_n,
  input  wire       en,
  output reg  [3:0] count,
  output wire       tc
);
  assign tc = en && (count == 4'd9);

  always @(posedge clk or negedge rst_n) begin
    if (!rst_n)            count <= 4'd0;
    else if (en) begin
      if (count == 4'd9)   count <= 4'd0;
      else                 count <= count + 4'd1;
    end
  end
endmodule
```

1. Four bits hold 0 to 15, so the counter needs an explicit wrap at 9. Without it, it would run on to 15.
2. `tc` is combinational (`assign`), so it is high *during* the cycle when `count` is 9, which is the cycle in which the next edge will wrap it to 0.
3. When `en` is low, no branch assigns `count`, so it holds. That is an enable, not a latch, because the block is clocked.
4. Simulated in Icarus Verilog 12 with `en` held high after reset, the outputs on successive edges are `1 2 3 4 5 6 7 8 9 0 1 2`, with `tc` high only while `count` is 9. Pulling `rst_n` low between edges clears `count` to 0 at once, without a clock edge.
5. Yosys maps the register to four `$_DFFE_PN0P_` cells: flip-flops with an enable pin and an active-low reset to 0, exactly what the code describes.

## Your turn: a free-running counter

A 4-bit counter has no wrap logic: `count <= count + 4'd1;` on every edge. It is 13 now.

1. What is it after 3 edges?
2. After 5 edges?
3. You want it to count 0 to 11 and wrap, with `tc` high at 11. Which two lines of `cnt10` change?

<details markdown="1">
<summary>Show the answer</summary>

1. 13 → 14 → 15 → 0. After 3 edges it is **0**: 16 does not fit in 4 bits.
2. Two more edges: **2**.
3. `assign tc = en && (count == 4'd11);` and `if (count == 4'd11) count <= 4'd0;`. A good habit is a parameter, `localparam MAX = 4'd11;`, used in both places so they cannot drift apart.
</details>

<div class="try" markdown="1">
**Try it:** paste the two shift-register versions into [EDA Playground](https://www.edaplayground.com/) with a testbench that drives `d` high for one clock and prints `q3` after each edge. Then run Yosys on each and compare the number of flip-flops in the statistics. Before running, write down how many you expect.
</div>

## Check yourself

<details markdown="1">
<summary>1. What does <code>always @(posedge clk) begin a &lt;= b; b &lt;= a; end</code> do?</summary>

It swaps `a` and `b` on every edge. Both right-hand sides are read before either register updates. With `=`, both would end up holding the old `b`.
</details>

<details markdown="1">
<summary>2. Why is <code>rst_n</code> in the event list of an asynchronous-reset block but <code>d</code> is not?</summary>

The flip-flop must react to reset at any time, but it samples `d` only on the clock edge. Putting `d` in the list would describe a flip-flop that also reacts to data changes, which does not exist, so synthesis tools reject it or build something else.
</details>

<details markdown="1">
<summary>3. Is a missing <code>else</code> in a clocked block a latch?</summary>

No. In a clocked block the register simply holds, which a flip-flop does anyway. Latches come from missing assignments in combinational blocks.
</details>

<details markdown="1">
<summary>4. A testbench shows a register as <code>x</code> for the first few cycles. Why, and is it a problem?</summary>

The register has no reset, so simulation cannot know its starting value. It is a problem if anything downstream depends on that value before valid data arrives. Either add a reset or make sure the logic does not use the register until it has been written.
</details>

<details markdown="1">
<summary>5. Why can a reset released close to a clock edge break an asynchronous-reset design?</summary>

Release is like a data change near the edge: it can violate the flip-flop's recovery and removal times. Some flops leave reset on one cycle and others on the next, so a state machine can start in an illegal state. A reset synchroniser makes the release happen on a clean clock edge.
</details>

## Traps and the interview angle

- **"Blocking or non-blocking?"** Expect to explain the shift-register example from memory: non-blocking for clocked logic, blocking for combinational, and never both in one block ([Cummings 2000](#sources)).
- **Sync vs async reset** is a standard question. Give one advantage and one risk of each, then mention "asynchronous assert, synchronous de-assert".
- **Counter sizing.** Interviewers ask how many flip-flops a mod-N counter needs: the smallest number of bits *b* with 2<sup>*b*</sup> ≥ *N*, so 4 for mod-10.
- **Clock dividers** built from counters come up often. Divide-by-2 is one flip-flop toggling; odd ratios with 50% duty cycle need both clock edges.

Practise with the FSMs, counters and clock dividers section of the [RTL Design question bank](/learning/questions/rtl-design/).

## Using AI for this work

**Let AI write the counter; make the waveform sign off on it.**

Counters and registers are short, so AI assistants produce them quickly and usually close to correct. The mistakes they make are the ones in this lesson: `=` in a clocked block, a wrap one count off, a reset in the wrong polarity. Benchmarks of AI-written Verilog find that confusing sequential and combinational behaviour is a common failure ([Pinckney et al. 2024](#sources)).

1. **Ask for the design and its testbench separately.** First the counter, then, in a new request, *"Write a testbench that checks a mod-10 counter wraps from 9 to 0, holds when en is low, and clears immediately on rst_n."* A testbench written apart from the design is less likely to share its mistakes.
2. **Ask for the cycle table first.** Before you simulate, ask the assistant for the expected value of every output on each of the first 12 edges. Compare with the waveform; any difference is a bug in one of them, and you decide which.
3. **Check the flip-flop count.** Run Yosys `synth` and `stat`, and ask the assistant whether the number of flip-flops matches the design intent. A shift register of length 3 should have 3.

Keep company RTL out of public AI tools.

## Key takeaways

- `always @(posedge clk)` with non-blocking `<=` describes flip-flops. All registers sample together on the edge.
- `=` in a clocked block can merge registers and remove pipeline stages. Synthesis will not warn you.
- Synchronous reset waits for a clock edge; asynchronous reset acts at once and needs a synchronised release.
- In a clocked block, a missing `else` means "hold", which is an enable, not a latch.

**Next lesson:** finite state machines: putting registers and combinational logic together to build control logic.

## Sources

- IEEE Std 1800-2017, *IEEE Standard for SystemVerilog*, clause 4 (scheduling semantics, including the non-blocking assignment region) and clause 9.4.2 (event control with `posedge` and `negedge`).
- C. E. Cummings, "Nonblocking Assignments in Verilog Synthesis, Coding Styles That Kill!", SNUG San Jose, 2000.
- C. E. Cummings and D. Mills, "Synchronous Resets? Asynchronous Resets? I am so confused! How will I ever know which to use?", SNUG San Jose, 2002.
- N. Pinckney, C. Batten, M. Liu, H. Ren and B. Khailany, [Revisiting VerilogEval: A Year of Improvements in Large-Language Models for Hardware Code Generation](https://arxiv.org/html/2408.11053v2), arXiv:2408.11053, 2024.
- Tools used to check every result: [Icarus Verilog](https://steveicarus.github.io/iverilog/) 12.0 and [Yosys](https://yosyshq.net/yosys/) 0.33.
