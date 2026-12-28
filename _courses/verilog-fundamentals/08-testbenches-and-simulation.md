---
title: "Testbenches and Simulation in Depth"
seo_title: "How to Write a Self-Checking Verilog Testbench"
course: verilog-fundamentals
kind: lesson
lesson: 8
permalink: /learning/verilog-fundamentals/testbenches-and-simulation/
description: "Write testbenches that check themselves: a reference model, exhaustive and random stimulus, tasks, a watchdog and a clear PASS or FAIL, applied to the adder from Lesson 4 and the UART transmitter from Lesson 7."
objectives:
  - "Write a self-checking testbench with a reference model"
  - "Choose between exhaustive, directed and random stimulus"
  - "Use tasks, fork/join and a watchdog to structure a test"
  - "Drive inputs without racing the design's clock"
---

## Why this matters on a real chip

A testbench that prints values for you to read is not a test; it is a log. On a real project nobody reads ten thousand lines of `$display` output, so a bug that prints the wrong number passes unnoticed. In this lesson a deliberately broken adder passes a hand-picked test and fails **32,768 of 131,072** cases in a self-checking one; a broken UART passes for the bytes `00` and `FF` and fails **186 of 200** random bytes. Verification takes a large share of the effort on most chip projects, and the habits here are where it starts.

**Before you start:** [Lesson 4](/learning/verilog-fundamentals/operators-and-continuous-assignment/) (the adder) and [Lesson 7](/learning/verilog-fundamentals/finite-state-machines/) (the UART transmitter).

## The idea: the testbench must know the right answer

A self-checking testbench has four parts:

1. **Stimulus:** the inputs you apply.
2. **Reference model:** an independent way to work out the correct output, usually simpler code that is not meant for hardware.
3. **Checker:** compares the design's output with the reference and counts mismatches.
4. **Verdict:** prints one line, `PASS` or `FAILED`, so a script (or a tired engineer) can read it.

Use `!==` in the checker, as in Lesson 3, so that an `x` or `z` from the design counts as a failure instead of slipping through.

**How much stimulus?** If the inputs are small, test every combination (**exhaustive**). If not, mix **directed** tests for the cases you know are risky with **random** tests for the ones you did not think of.

## Worked example 1: an exhaustive adder test

The 8-bit adder has 8 + 8 + 1 = 17 input bits, so there are 2<sup>17</sup> = 131,072 cases. At 1 ns per case that is 131 µs of simulated time, which Icarus Verilog runs in about a second. There is no reason to test fewer.

```verilog
`timescale 1ns/1ps
module tb_adder8;
  reg  [7:0] a, b;
  reg        cin;
  wire [7:0] sum;
  wire       cout;
  integer    i, errors;
  reg  [8:0] expected;

  adder8 dut (.a(a), .b(b), .cin(cin), .sum(sum), .cout(cout));

  initial begin
    errors = 0;
    for (i = 0; i < 131072; i = i + 1) begin     // every a, b and cin
      {cin, a, b} = i[16:0];
      #1;                                        // let the logic settle
      expected = a + b + cin;                    // 9-bit reference model
      if ({cout, sum} !== expected) begin
        errors = errors + 1;
        if (errors <= 5)
          $display("FAIL a=%0d b=%0d cin=%0d: got %0d, expected %0d",
                   a, b, cin, {cout, sum}, expected);
      end
    end
    if (errors == 0) $display("PASS: all 131072 cases");
    else             $display("FAILED: %0d of 131072 cases", errors);
    $finish;
  end
endmodule
```

1. `{cin, a, b} = i[16:0];` splits one counter into all three inputs, so the loop walks through every combination.
2. The reference is `a + b + cin` assigned to a **9-bit** variable, so by the width rule of Lesson 4 the carry is kept. It is a different expression from the design's, which is the point.
3. The testbench prints only the first five failures, then a count. A thousand lines of failures help no one.

**Run against the correct adder:** `PASS: all 131072 cases`.

**Run against a broken one** in which `cout` is written as `a[7] & b[7]` (a carry out only when both top bits are 1, forgetting carries that ripple up): `FAILED: 32768 of 131072 cases`, starting with `a=1 b=255`. A hand test with `200 + 100` or `255 + 1` would also catch this one, but `128 + 128`, `255 + 255`, `10 + 20` or `0 + 0` would not, and those are the kind of values people pick.

## Worked example 2: a self-checking UART test

The transmitter's output is a serial waveform, so the reference model is a small **receiver** written as a task. It waits for the start bit, moves to the middle of each bit and samples it.

```verilog
`timescale 1ns/1ps
module tb_uart_tx;
  localparam CPB = 4;               // clocks per bit, small for fast sims
  reg        clk = 1'b0;
  reg        rst_n, start;
  reg  [7:0] data;
  wire       tx, busy;
  integer    n, errors;
  reg  [7:0] sent, got;

  uart_tx #(.CLKS_PER_BIT(CPB)) dut (
    .clk(clk), .rst_n(rst_n), .start(start),
    .data(data), .tx(tx), .busy(busy));

  always #5 clk = ~clk;             // 100 MHz clock

  // Drive inputs on the falling edge so they are stable at the rising edge
  task send(input [7:0] byte_in);
    begin
      @(negedge clk);
      data  = byte_in;
      start = 1'b1;
      @(negedge clk);
      start = 1'b0;
    end
  endtask

  // Reference receiver: wait for the start bit, sample each bit mid-way
  task receive(output [7:0] byte_out, output frame_ok);
    integer k;
    begin
      @(negedge tx);                          // falling edge = start bit
      repeat (CPB/2) @(posedge clk);          // to the middle of the start bit
      frame_ok = (tx == 1'b0);
      for (k = 0; k < 8; k = k + 1) begin
        repeat (CPB) @(posedge clk);
        byte_out[k] = tx;                     // LSB first
      end
      repeat (CPB) @(posedge clk);
      frame_ok = frame_ok && (tx == 1'b1);    // stop bit
    end
  endtask

  reg ok;
  initial begin
    $dumpfile("uart_tx.vcd");               // waveform for GTKWave
    $dumpvars(0, tb_uart_tx);
    errors = 0; start = 1'b0; data = 8'h00;
    rst_n = 1'b0;
    repeat (3) @(posedge clk);
    rst_n = 1'b1;

    for (n = 0; n < 200; n = n + 1) begin
      sent = (n == 0) ? 8'h00 : (n == 1) ? 8'hFF : $urandom;
      fork
        send(sent);
        receive(got, ok);
      join
      if (!ok || got !== sent) begin
        errors = errors + 1;
        $display("FAIL #%0d: sent %h, received %h, frame_ok=%b", n, sent, got, ok);
      end
      wait (!busy);
    end
    if (errors == 0) $display("PASS: 200 bytes, including 00 and FF");
    else             $display("FAILED: %0d of 200 bytes", errors);
    $finish;
  end

  initial begin                              // watchdog: never hang
    #1_000_000;
    $display("TIMEOUT"); $finish;
  end
endmodule
```

Five techniques are at work:

1. **Tasks** (`send`, `receive`) name each activity, so the main sequence reads like the test plan.
2. **`fork ... join`** runs sending and receiving at the same time, as two independent processes, and waits for both.
3. **Directed then random:** `8'h00` and `8'hFF` first, then 198 values from `$urandom`. (In plain Verilog-2001, use `$random`; it gives the same result here.)
4. **Inputs change on the falling edge**, half a cycle away from the rising edge where the design samples them.
5. **A watchdog** ends the run after 1 ms of simulated time. A design that never raises `start` or never drops `busy` would otherwise hang your simulator, and your regression with it.

Results in Icarus Verilog 12: the Lesson 7 transmitter gives `PASS: 200 bytes, including 00 and FF`. A version that sends the most significant bit first gives `FAILED: 186 of 200 bytes`, and both directed bytes pass, because `00` and `FF` read the same in either bit order. Random stimulus found what the "obvious" corner cases could not. The `$dumpfile` and `$dumpvars` lines write `uart_tx.vcd`, which you can open in GTKWave to look at any failure.

## Your turn: find the race

This testbench drives a flip-flop's input on the **same** rising edge on which the flip-flop samples it:

```verilog
module dff (input clk, d, output reg q);
  always @(posedge clk) q <= d;
endmodule

module tb;
  reg clk = 0, d = 0;
  wire q;
  initial begin
    @(posedge clk) d = 1;     // stimulus on the sampling edge
    #1 $display("q=%b just after the first edge", q);
  end
  always #5 clk = ~clk;
  dff u (clk, d, q);
endmodule
```

1. On real hardware, if `d` changes exactly at the clock edge, what can happen?
2. In simulation, at time 5 two processes wake up on the same edge: the testbench's `d = 1` and the flip-flop's `q <= d`. Which runs first?
3. How do you remove the problem?

<details markdown="1">
<summary>Show the answer</summary>

1. The flip-flop's setup or hold time is violated. It may capture 0, 1 or go metastable.
2. The standard does not say. Processes woken at the same time may run in any order ([IEEE 1800-2017, clause 4.7](#sources)). Icarus Verilog 12 and Verilator 5.020 both print `q=1` for this code, meaning the flop captured the new value with zero delay, which is not what a real input arriving at that edge would do. Another simulator, or a small edit, may legally print 0.
3. Drive inputs on the falling edge (`@(negedge clk)`), or with a small delay after the rising edge, or with non-blocking `<=` from a clocked process. Then the design always sees the input one full edge later, as in hardware. The UART testbench above uses the falling edge.
</details>

<div class="try" markdown="1">
**Try it:** run the adder testbench in [EDA Playground](https://www.edaplayground.com/) against the correct adder, then break the design in a way of your own and see how many cases fail. Then run the UART test, open the waveform, and find the start bit of the first byte. Before each run, predict how many failures you expect.
</div>

## Check yourself

<details markdown="1">
<summary>1. Why compare with <code>!==</code> rather than <code>!=</code>?</summary>

If the design outputs `x`, `!=` returns `x`, the `if` treats that as false, and the failure is not counted. `!==` treats `x` as a mismatch.
</details>

<details markdown="1">
<summary>2. A 32-bit adder cannot be tested exhaustively (2<sup>65</sup> cases). What do you test instead?</summary>

Directed corner cases (0, all ones, the largest positive and most negative values, carries that ripple through every bit) plus a large number of random cases, all checked against a reference model. Formal equivalence checking against a trusted adder is another option.
</details>

<details markdown="1">
<summary>3. Why should the reference model not be a copy of the design?</summary>

A copy shares the design's bugs, so the comparison always passes. The reference should compute the same function a different way: wider arithmetic, a behavioural description, or a model written by someone else.
</details>

<details markdown="1">
<summary>4. What is the watchdog for?</summary>

To end the simulation with a clear `TIMEOUT` if the design or testbench gets stuck waiting for an event that never comes. Without it, an automated regression can hang forever.
</details>

<details markdown="1">
<summary>5. Why did the MSB-first bug pass for <code>00</code> and <code>FF</code>?</summary>

Both are palindromes in binary: the same read forwards or backwards. Any byte whose bits are symmetric would pass too. Randomness is how you find what your own choice of tests hides.
</details>

## Traps and the interview angle

- **"How do you know your testbench works?"** Break the design on purpose and check that the test fails. That is exactly what this lesson did with the adder and the UART.
- **Races between testbench and design** are a classic interview topic. Drive on the opposite edge, or use clocking blocks in SystemVerilog, which exist to solve this.
- **Self-checking is the minimum** for any test that will be rerun. Verification roles go further with SystemVerilog classes, constrained random stimulus, functional coverage and UVM, which is the next step after this course.
- **Seeds.** Random tests should print their seed so a failure can be reproduced.

Practise with the [Design Verification question bank](/learning/questions/design-verification/) and the testbench questions in the [RTL Design bank](/learning/questions/rtl-design/).

## Using AI for this work

**AI can write a thousand test vectors; only you can say what "correct" means.**

Testbenches are where AI assistants save the most time, because so much of a testbench is routine: clocks, resets, tasks, loops and print statements. The danger is a reference model that simply restates the design, so the test agrees with itself. Benchmark studies of AI-written Verilog still find frequent functional errors ([Pinckney et al. 2024](#sources)), so treat AI output as a first draft, here more than anywhere.

1. **Write the specification first, then ask for the test.** Give the assistant your one-paragraph spec, not your RTL, and ask: *"Write a self-checking Verilog testbench with a reference model, directed corner cases, random cases, a watchdog and a PASS/FAIL summary."* A test written from the spec is independent of your design's mistakes.
2. **Ask for corner cases by name.** *"List the corner cases for an 8-bit adder with carry in, and explain why each one is risky."* Compare its list with yours.
3. **Mutate to check the test.** Ask the assistant to suggest three small bugs to plant in the design. Plant each one and confirm that your testbench fails. A test that passes a broken design is the bug.

Keep company RTL and specifications out of public AI tools.

## Key takeaways

- A testbench must decide pass or fail on its own: stimulus, reference model, checker, one-line verdict.
- Test exhaustively when the input space is small; otherwise use directed corner cases plus random stimulus, and print the seed.
- Drive inputs away from the sampling edge to avoid races; add a watchdog so no test can hang.
- Prove your test works by planting a bug and watching it fail.

## Where to go next

You have finished Verilog Fundamentals. From here:

- **RTL design:** the [RTL to GDSII learning path](/learning/) shows what happens to your code after simulation: synthesis, timing and layout.
- **Verification:** SystemVerilog, constrained random testing, coverage and UVM build directly on this lesson.
- **Interview practice:** work through the [RTL Design question bank](/learning/questions/rtl-design/) and write each answer as compilable code with a self-checking testbench.

## Sources

- IEEE Std 1800-2017, *IEEE Standard for SystemVerilog*, clause 4.7 (nondeterminism in the scheduling of processes) and clause 14 (clocking blocks).
- J. Bergeron, *Writing Testbenches: Functional Verification of HDL Models*, 2nd ed., Springer, 2003.
- C. Spear and G. Tumbush, *SystemVerilog for Verification*, 3rd ed., Springer, 2012.
- N. Pinckney, C. Batten, M. Liu, H. Ren and B. Khailany, [Revisiting VerilogEval: A Year of Improvements in Large-Language Models for Hardware Code Generation](https://arxiv.org/html/2408.11053v2), arXiv:2408.11053, 2024.
- Tools used to check every result: [Icarus Verilog](https://steveicarus.github.io/iverilog/) 12.0 and [Verilator](https://www.veripool.org/verilator/) 5.020.
