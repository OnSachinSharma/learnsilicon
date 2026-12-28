---
title: "Operators and Continuous Assignment"
seo_title: "Verilog Operators and assign: Width and Sign Rules"
course: verilog-fundamentals
kind: lesson
lesson: 4
permalink: /learning/verilog-fundamentals/operators-and-continuous-assignment/
description: "Build adders, comparators and multiplexers with assign, and learn the two rules that decide every result: how wide an expression is, and whether it is signed."
objectives:
  - "Write combinational logic with assign and Verilog's operators"
  - "Tell bitwise, logical and reduction operators apart"
  - "Predict how wide an expression is, and keep a carry from being lost"
  - "Spot the signed/unsigned mix that silently breaks a comparison"
---

## Why this matters on a real chip

An image pipeline averages two 8-bit pixels with `(a + b) >> 1`. It passes every test with dark images, then a bright frame comes in and the output turns black in patches. The code looks right. The bug is in a rule most beginners never meet: Verilog worked out the sum at 8 bits and threw the carry away before the shift. This lesson teaches the rules that decide what an expression really computes, so that you catch this kind of bug while writing the line, not in the lab.

**Before you start:** [Lesson 2](/learning/verilog-fundamentals/modules-and-hierarchy/) (modules and testbenches) and [Lesson 3](/learning/verilog-fundamentals/data-types-and-numbers/) (wire, vectors and sized numbers).

## The idea: `assign` describes wires that never stop computing

A continuous assignment ties a net to an expression. Whenever any signal on the right changes, the left side updates. There is no order of execution, no clock and no memory: it is a piece of combinational logic.

```verilog
assign y = (a & b) | c;   // an AND gate feeding an OR gate
```

Three `assign` statements in a module are three blocks of logic working in parallel, not three steps that run one after another. Write them in any order; the circuit is the same.

### The operators you will use

| Group | Operators | Result width | Example |
|---|---|---|---|
| Bitwise | <code>~ &amp; &#124; ^ ~^</code> | width of the operands | `4'b1100 & 4'b1010` gives `4'b1000` |
| Reduction | <code>&amp; &#124; ^</code> (one operand) | 1 bit | `^data` gives the parity of `data` |
| Logical | <code>! &amp;&amp; &#124;&#124;</code> | 1 bit | `(a != 0) && en` |
| Arithmetic | `+ - * / % **` | context (see below) | `a + b` |
| Relational, equality | `< <= > >= == != === !==` | 1 bit | `count == 8'd255` |
| Shift | `<< >>` (logical), `<<< >>>` (arithmetic) | width of the left operand | `x >> 1` |
| Conditional | `sel ? a : b` | wider of `a` and `b` | a 2:1 multiplexer |
| Concatenation | `{a, b}` `{n{a}}` | sum of the parts | `{cout, sum}` |

Two pairs cause most beginner bugs. **Bitwise vs logical:** `~4'b0100` inverts every bit and gives `4'b1011`, while `!4'b0100` asks "is this zero?" and gives `1'b0`. **Logical vs arithmetic right shift:** `>>` always fills with zeros; `>>>` copies the sign bit, but only when the operand is declared signed.

The conditional operator is how you write a multiplexer with `assign`:

```verilog
// 4:1 multiplexer: sel picks one of four 8-bit inputs
assign y = (sel == 2'd0) ? d0 :
           (sel == 2'd1) ? d1 :
           (sel == 2'd2) ? d2 : d3;
```

### Rule 1: the width of an expression comes from its context

For arithmetic, Verilog first finds the widest item among the operands **and the left-hand side**, extends everything to that width, and only then computes ([IEEE 1800-2017, clause 11.6](#sources)). Nothing is widened just because a result might overflow.

### Rule 2: one unsigned operand makes the whole expression unsigned

If any operand is unsigned, the expression is evaluated as unsigned, whatever the operator ([IEEE 1800-2017, clause 11.8.1](#sources)). Plain `wire` and `reg` vectors and sized literals like `8'd10` are unsigned unless you write `signed` or `'sd`.

## Worked example: an adder and a pixel average

**An 8-bit adder with carry out.**

```verilog
module adder8 (
  input  wire [7:0] a, b,
  input  wire       cin,
  output wire [7:0] sum,
  output wire       cout
);
  assign {cout, sum} = a + b + cin;
endmodule
```

Take `a = 200`, `b = 100`, `cin = 0`.

1. The left side `{cout, sum}` is 1 + 8 = 9 bits. The operands are 8, 8 and 1 bits. The widest is 9, so the sum is computed at 9 bits.
2. 200 + 100 = 300. In 9 bits that is `9'b1_0010_1100`.
3. The top bit goes to `cout` (1) and the lower 8 bits to `sum`: `8'b0010_1100` = 44.

So `sum` = 44 and `cout` = 1, which is 256 + 44 = 300. Nothing was lost because the left side was wide enough to hold the carry.

**The pixel average from the opening.**

```verilog
assign avg = (a + b) >> 1;            // avg is [7:0]
```

1. Operands `a`, `b` and the left side `avg` are all 8 bits, so the widest item is 8 and the addition happens at 8 bits.
2. 200 + 100 = 300, but 8 bits hold at most 255, so the result wraps to 300 − 256 = 44.
3. 44 >> 1 = 22. The correct average is 150.

The fix is to make one operand 9 bits so the whole expression is computed at 9 bits:

```verilog
assign avg = ({1'b0, a} + b) >> 1;    // 300 >> 1 = 150, which fits in 8 bits
```

With small inputs such as `a = 10`, `b = 20`, both versions give 15. That is why this bug survives a weak testbench: it only shows when the sum passes 255.

## Your turn: a signed comparison

A temperature reading is signed; the limit is a plain constant.

```verilog
wire signed [7:0] t     = -8'sd5;     // -5 degrees
wire        [7:0] limit = 8'd10;
assign over = (t > limit);
```

Work through it:

1. `limit` is unsigned, so by Rule 2 the comparison is done as unsigned.
2. As an unsigned 8-bit value, the bit pattern of −5 (`8'b1111_1011`) reads as ...
3. So `over` is ...

<details markdown="1">
<summary>Show the answer</summary>

Step 2: 251. Step 3: 251 > 10, so `over` = 1. The chip reports "over the limit" at −5 degrees.

Fix it by making both sides signed: declare `limit` as `wire signed [7:0]`, or compare against `$signed(limit)`. Either way `over` becomes 0.
</details>

<div class="try" markdown="1">
**Try it:** paste this testbench into [EDA Playground](https://www.edaplayground.com/) (Icarus Verilog) or run it with `iverilog`. Before you press Run, write down what you expect each line to print.

```verilog
module tb;
  reg  [7:0] a, b;
  wire [7:0] bad  = (a + b) >> 1;
  wire [7:0] good = ({1'b0, a} + b) >> 1;
  initial begin
    a = 10;  b = 20;  #1 $display("small: bad=%0d good=%0d", bad, good);
    a = 200; b = 100; #1 $display("large: bad=%0d good=%0d", bad, good);
  end
endmodule
```

Expected output, checked with Icarus Verilog 12: `small: bad=15 good=15`, then `large: bad=22 good=150`. Then add the signed comparison above and confirm that `over` prints 1.
</div>

## Check yourself

Answer each one before opening it.

<details markdown="1">
<summary>1. What is <code>&4'b1011</code>?</summary>

`1'b0`. Reduction AND gives 1 only if every bit is 1, and bit 2 is 0.
</details>

<details markdown="1">
<summary>2. What does <code>wire [3:0] n = 4'd9 + 4'd9;</code> hold?</summary>

It holds 2. Everything is 4 bits, so 18 wraps to 18 − 16 = 2.
</details>

<details markdown="1">
<summary>3. <code>4'b10x1 == 4'b10x1</code> and <code>4'b10x1 === 4'b10x1</code>: what does each give?</summary>

`==` gives `x`, because an unknown bit makes the answer unknown. `===` compares `x` literally and gives 1. Use `===` and `!==` in testbenches, never in design code: synthesis has no `x`.
</details>

<details markdown="1">
<summary>4. <code>p</code> is <code>reg signed [7:0]</code> holding <code>8'b1000_0000</code>. What are <code>p >> 2</code> and <code>p >>> 2</code>?</summary>

`p >> 2` = `8'b0010_0000` (zeros shifted in). `p >>> 2` = `8'b1110_0000` (sign bit copied in), which is −128 / 4 = −32. If `p` were unsigned, `>>>` would also shift in zeros.
</details>

<details markdown="1">
<summary>5. Is <code>!sel</code> the same as <code>~sel</code>?</summary>

Only when `sel` is 1 bit. For a 4-bit `sel = 4'b0100`, `!sel` is `1'b0` and `~sel` is `4'b1011`.
</details>

## Traps and the interview angle

- **A lost carry.** If a sum can overflow, make the left side (or one operand) one bit wider. Interviewers like to ask for the output of `(a + b) >> 1` with 8-bit values.
- **Mixed signedness.** One unsigned operand turns the whole expression unsigned, including comparisons. Lint tools such as Verilator warn about width and sign mismatches: read those warnings, do not silence them.
- **`>>>` on an unsigned value** is a plain logical shift. Arithmetic shift needs a signed operand.
- **Nested `? :` chains** build priority logic: the first condition wins. That is fine for a mux with a binary select, but a one-hot select is better written as an AND-OR.

For more practice, try the Verilog and datapath sections of the [RTL Design question bank](/learning/questions/rtl-design/).

## Using AI for this work

**Let AI draft the tests and explain the warnings; let the simulator decide who is right.**

AI assistants such as ChatGPT, Claude and GitHub Copilot write plausible Verilog quickly, but they get width and sign rules wrong often enough that you must check. In a 2024 NVIDIA and Cornell study, the best model tested passed about 63% of specification-to-RTL problems, and common failures included mixing up combinational and sequential logic and declaring a `reg` as a `wire` ([Pinckney et al.](https://arxiv.org/html/2408.11053v2)). Use AI where it saves time and a tool can confirm the answer:

1. **Generate edge cases.** Ask: *"List input pairs that would expose a width or overflow bug in `assign avg = (a + b) >> 1;` with 8-bit a and b."* Paste the pairs into your testbench and run it.
2. **Explain a lint warning.** Run `verilator --lint-only -Wall` on your module, paste one warning into the assistant, and ask what it means and which line causes it. Then fix the line yourself.
3. **Predict, then verify.** Ask the assistant for the width and signedness of an expression. Write down its answer, simulate, and compare. When they differ, the simulator is right; ask the assistant to explain its mistake against IEEE 1800 clause 11.6.

Do not paste company code or unreleased designs into public AI tools. Most employers forbid it.

## Key takeaways

- `assign` describes combinational logic that updates whenever an input changes. Order does not matter.
- Arithmetic is computed at the width of the widest operand **or** the left-hand side. Widen on purpose when a carry matters.
- One unsigned operand makes the whole expression unsigned. Keep signed data signed end to end, or cast with `$signed`.
- Bitwise, logical and reduction operators look alike but mean different things. Check which one you meant.

**Next lesson:** combinational logic with `always @(*)`, and how to avoid inferring a latch by accident.

## Sources

- IEEE Std 1800-2017, *IEEE Standard for SystemVerilog*, clause 11.3 (operators), 11.6 (expression bit lengths) and 11.8.1 (rules for expression types). The same rules appear in IEEE Std 1364-2005 for Verilog.
- S. Sutherland and D. Mills, *Verilog and SystemVerilog Gotchas*, Springer, 2007: chapter on expression sizing and signed arithmetic.
- N. Pinckney, C. Batten, M. Liu, H. Ren and B. Khailany, [Revisiting VerilogEval: A Year of Improvements in Large-Language Models for Hardware Code Generation](https://arxiv.org/html/2408.11053v2), arXiv:2408.11053, 2024.
- [Icarus Verilog](https://steveicarus.github.io/iverilog/) 12.0, used to check every number in this lesson.
