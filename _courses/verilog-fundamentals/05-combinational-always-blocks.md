---
title: "Combinational Logic with always Blocks"
seo_title: "Verilog always @(*): Combinational Logic, No Latches"
course: verilog-fundamentals
kind: lesson
lesson: 5
permalink: /learning/verilog-fundamentals/combinational-always-blocks/
description: "Write decoders, multiplexers and priority encoders with always @(*), if and case, and learn the one rule that stops synthesis from building a latch you never asked for."
objectives:
  - "Write combinational logic with always @(*), if and case"
  - "Explain why a missing branch infers a latch, and prevent it"
  - "Build a priority encoder with casez"
  - "Avoid the sensitivity-list bug that makes simulation disagree with the chip"
---

## Why this matters on a real chip

A 2-to-4 decoder with an enable passes simulation. Synthesis then prints one line most beginners scroll past: `Latch inferred for signal y`. On silicon that latch holds the last output whenever the enable is low, so a select line stays active when it should be off, and the timing tools now have a level-sensitive element to analyse that no one designed. This lesson shows exactly which line of code creates the latch and the one habit that removes it.

**Before you start:** [Lesson 3](/learning/verilog-fundamentals/data-types-and-numbers/) (why an `always` output is declared `reg`) and [Lesson 4](/learning/verilog-fundamentals/operators-and-continuous-assignment/) (`assign` and the conditional operator).

## The idea: an `always @(*)` block is still just wires

`assign` is fine for one expression. When the logic needs `if`, `case` or several steps, use a procedural block:

```verilog
always @(*) begin
  if (sel) y = b;
  else     y = a;
end
```

`@(*)` means "re-run whenever anything read inside the block changes". The tool works out that list for you ([IEEE 1800-2017, clause 9.4.2.2](#sources)). Synthesis turns the block into a multiplexer, exactly as `assign y = sel ? b : a;` would.

Three habits keep a combinational block correct:

1. **Use `@(*)`**, never a hand-written list. A forgotten signal makes simulation wrong while the synthesised chip is right, so your tests stop describing your hardware.
2. **Use blocking `=`** inside combinational blocks. Non-blocking `<=` is for clocked logic (Lesson 6).
3. **Give every output a value on every path.** If some path leaves an output unassigned, the output must remember its old value, and remembering needs storage. With no clock in the block, that storage is a **latch**.

The simplest way to follow habit 3 is a **default assignment** at the top of the block. Later assignments override it; any path that does nothing leaves the default in place.

<div class="try" markdown="1">
**Predict before you read on:** in the decoder below, what should `y` be when `en` is 0? What will it actually be?
</div>

## Worked example 1: the decoder that grew a latch

```verilog
module dec2to4 (
  input  wire [1:0] sel,
  input  wire       en,
  output reg  [3:0] y
);
  always @(*) begin
    if (en)
      case (sel)
        2'd0: y = 4'b0001;
        2'd1: y = 4'b0010;
        2'd2: y = 4'b0100;
        2'd3: y = 4'b1000;
      endcase
    // no else: when en is 0, y is never assigned
  end
endmodule
```

1. When `en` = 1, every value of `sel` assigns `y`. That part is fine.
2. When `en` = 0, the `if` has no `else`, so `y` is not assigned. Verilog's rule is that an unassigned variable keeps its value.
3. Keeping a value with no clock means a latch, enabled by `en`.

Both open-source tools catch it. Yosys 0.33 (`proc` step) reports `Latch inferred for signal \dec2to4.\y`, and Verilator 5.020 with `--lint-only -Wall` gives `%Warning-LATCH: Latch inferred for signal 'y' (not all control paths of combinational always assign a value)`.

In simulation, set `en` = 1 and `sel` = 2, then drop `en` to 0. The latched version still shows `0100`; the intended decoder shows `0000`.

**The fix** is one line:

```verilog
  always @(*) begin
    y = 4'b0000;          // default: every path now assigns y
    if (en)
      case (sel)
        2'd0: y = 4'b0001;
        2'd1: y = 4'b0010;
        2'd2: y = 4'b0100;
        2'd3: y = 4'b1000;
      endcase
  end
```

Yosys now reports `No latch inferred for signal \dec2to4.\y`.

## Worked example 2: a priority encoder

Four requesters raise bits of `req`. The output `idx` names the lowest-numbered active request, and `valid` says whether any request is active. This is the core of many arbiters and interrupt controllers.

```verilog
module prio_enc4 (
  input  wire [3:0] req,
  output reg  [1:0] idx,
  output reg        valid
);
  always @(*) begin
    idx   = 2'd0;          // defaults first
    valid = 1'b1;
    casez (req)
      4'b???1: idx = 2'd0;
      4'b??10: idx = 2'd1;
      4'b?100: idx = 2'd2;
      4'b1000: idx = 2'd3;
      default: valid = 1'b0;   // req == 0
    endcase
  end
endmodule
```

1. In `casez`, a `?` means "don't care". `4'b??10` matches any value whose bit 1 is 1 and bit 0 is 0.
2. Branches are checked top to bottom and the first match wins, so bit 0 has the highest priority.
3. For `req = 4'b0110`, the first pattern fails (bit 0 is 0) and the second matches, so `idx` = 1. Bit 2 is also set but loses.
4. For `req = 4'b0000`, nothing matches, `default` runs, `valid` = 0 and `idx` keeps its default of 0.

Both results were checked in Icarus Verilog 12, and Yosys infers no latch for either output because both have defaults.

## Your turn: find the latch

```verilog
always @(*) begin
  case (op)            // op is 2 bits
    2'b00: result = a + b;
    2'b01: result = a - b;
    2'b10: begin result = a & b; zero = (result == 0); end
  endcase
end
```

1. Which value of `op` leaves `result` unassigned?
2. Which values of `op` leave `zero` unassigned?
3. Write the two lines that remove both latches.

<details markdown="1">
<summary>Show the answer</summary>

1. `2'b11`: no branch matches and there is no `default`.
2. `2'b00`, `2'b01` and `2'b11`. `zero` is only assigned in the `2'b10` branch.
3. Put defaults at the top of the block, for example `result = 0;` and `zero = 1'b0;`. Adding `default: result = 0;` alone would fix `result` but still leave a latch on `zero`, which is why defaults at the top are the safer habit.
</details>

<div class="try" markdown="1">
**Try it:** in [EDA Playground](https://www.edaplayground.com/), choose Yosys as the synthesis tool and paste the first `dec2to4`. Find the "Latch inferred" line in the log. Add the default line and run again. If you have Verilator installed, run `verilator --lint-only -Wall dec2to4.v` and read the `LATCH` warning.
</div>

## Check yourself

<details markdown="1">
<summary>1. Is <code>always @(a or sel)</code> safe for <code>y = sel ? b : a;</code>?</summary>

No. `b` is missing. In simulation, a change on `b` alone does not re-run the block, so `y` goes stale (with `sel` = 1, changing `b` from 0 to 1 leaves `y` at 0). Synthesis ignores the list and builds a correct mux, so simulation and the chip disagree. Use `@(*)`.
</details>

<details markdown="1">
<summary>2. Does a <code>case</code> with every value of a 2-bit selector listed need a <code>default</code>?</summary>

Not to avoid a latch, provided every branch assigns every output. Many teams still add one, because it protects against later edits and handles `x` on the selector in simulation.
</details>

<details markdown="1">
<summary>3. Why use <code>=</code> rather than <code>&lt;=</code> in a combinational block?</summary>

With `=`, each line sees the values written by the lines above it, which is how a chain of gates behaves. With `<=`, later lines read old values, and the block can need several passes to settle, which makes results confusing and simulation slower. Clifford Cummings' widely used guideline is: blocking for combinational, non-blocking for sequential ([Cummings 2000](#sources)).
</details>

<details markdown="1">
<summary>4. In the priority encoder, what are <code>idx</code> and <code>valid</code> for <code>req = 4'b1000</code>?</summary>

`idx` = 3, `valid` = 1. Only the last pattern matches.
</details>

<details markdown="1">
<summary>5. Is a latch ever intended?</summary>

Yes, in some low-power and high-speed designs, and in clock gating cells. When it is intended, SystemVerilog lets you say so with `always_latch`, and you write `always_comb` for logic that must not latch, so the tools can check your intent.
</details>

## Traps and the interview angle

- **"Why did synthesis infer a latch?"** is one of the most common RTL interview questions. The answer: an output was not assigned on some path of a combinational block. The fix: default assignments, a complete `else`, or a `default` branch.
- **Sensitivity lists.** Interviewers show `always @(a or b)` with a missing signal and ask what simulation prints. Say that synthesis ignores the list, which is why simulation and hardware disagree.
- **`casez` vs `casex`.** `casex` also treats `x` in the *selector* as don't-care, which can hide unknowns in simulation. Prefer `casez`.
- **Avoid `full_case` and `parallel_case` pragmas.** They change what synthesis builds without changing what simulation does ([Cummings 1999](#sources)).

Practise with the FSM, clock-divider and logic-puzzle sections of the [RTL Design question bank](/learning/questions/rtl-design/).

## Using AI for this work

**Ask AI where the missing branch is; ask Yosys to prove it is gone.**

An AI assistant is good at reading a long `always` block and pointing at paths that leave an output unassigned. It is not a reliable judge of whether a latch was inferred. Even strong models still write Verilog that confuses combinational and sequential logic ([Pinckney et al. 2024](#sources)). The synthesis log is the answer that counts.

1. **Find the gaps.** Paste a block and ask: *"List every output of this always block and, for each, the input conditions under which it is not assigned."* Check each condition by hand.
2. **Explain the log.** Paste the Yosys `Latch inferred` line or Verilator's `LATCH` warning and ask which line causes it and what the cleanest fix is. Apply the fix, then re-run the tool.
3. **Generate test vectors.** Ask for inputs that would make a latched and an unlatched version give different outputs (for the decoder: set `en` = 1, then drop it to 0). Run them in simulation.

Never paste company or unreleased RTL into public AI tools.

## Key takeaways

- `always @(*)` with blocking `=` describes combinational logic. Synthesis ignores hand-written sensitivity lists; simulation does not.
- If any path leaves an output unassigned, synthesis builds a latch. Put a default assignment for every output at the top of the block.
- `if` and `casez` chains are priority logic: the first match wins.
- Read every synthesis and lint warning about latches. Most are bugs.

**Next lesson:** sequential logic: flip-flops, resets and counters, and why clocked blocks use `<=`.

## Sources

- IEEE Std 1800-2017, *IEEE Standard for SystemVerilog*, clause 9.2.2 (always procedures, including `always_comb` and `always_latch`) and 9.4.2.2 (implicit event expression `@*`).
- C. E. Cummings, "Nonblocking Assignments in Verilog Synthesis, Coding Styles That Kill!", SNUG San Jose, 2000.
- C. E. Cummings, "'full_case parallel_case', the Evil Twins of Verilog Synthesis", SNUG Boston, 1999.
- N. Pinckney, C. Batten, M. Liu, H. Ren and B. Khailany, [Revisiting VerilogEval: A Year of Improvements in Large-Language Models for Hardware Code Generation](https://arxiv.org/html/2408.11053v2), arXiv:2408.11053, 2024.
- Tools used to check every result: [Icarus Verilog](https://steveicarus.github.io/iverilog/) 12.0, [Yosys](https://yosyshq.net/yosys/) 0.33, [Verilator](https://www.veripool.org/verilator/) 5.020.
