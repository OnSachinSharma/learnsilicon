---
title: "Finite State Machines"
seo_title: "Verilog State Machines: Build a UART Transmitter"
course: verilog-fundamentals
kind: lesson
lesson: 7
permalink: /learning/verilog-fundamentals/finite-state-machines/
description: "Combine a state register, next-state logic and output logic into control hardware, and build a working UART transmitter that sends a byte on a serial line, bit by bit."
objectives:
  - "Split an FSM into a state register, next-state logic and output logic"
  - "Draw the state diagram before writing code"
  - "Control a datapath (counters, shift registers) from an FSM"
  - "Make an FSM recover from an illegal state"
---

## Why this matters on a real chip

Almost every block that talks to the outside world is run by a state machine: a UART, an SPI master, a DMA engine, a memory controller. Interviewers know this, so "design an FSM for ..." appears in nearly every RTL interview loop. FSM bugs are also some of the hardest to find, because the machine works for the sequences you tested and locks up on one you did not. This lesson builds a complete, working UART transmitter, so you can see how an FSM, a counter and a shift register cooperate on a real job.

**Before you start:** [Lesson 5](/learning/verilog-fundamentals/combinational-always-blocks/) (combinational blocks and defaults) and [Lesson 6](/learning/verilog-fundamentals/sequential-logic-flip-flops-resets-counters/) (registers and counters). For Moore versus Mealy machines and state encoding, read the companion article [Finite State Machines in Verilog](/vlsi/finite-state-machines-verilog/), which works through a sequence detector.

## The idea: three pieces, three blocks

Every synchronous FSM has the same three parts:

1. **State register:** flip-flops that hold the current state. Clocked, with reset.
2. **Next-state logic:** combinational logic that looks at the state and the inputs and decides the next state.
3. **Output logic:** combinational logic that drives the outputs. In a **Moore** machine the outputs depend only on the state; in a **Mealy** machine they also depend on the inputs.

Writing each part in its own block keeps them apart in your head and in the code: one clocked block with `<=`, two combinational blocks with `=` and defaults, exactly the habits of Lessons 5 and 6. Many teams use this three-block style; a two-block style that merges next-state and output logic is also common ([Cummings 2003](#sources)). Pick one and use it everywhere.

**Draw before you code.** List the states, the condition on every arrow and the output in every state. Most FSM bugs are missing arrows, and they are far easier to spot on paper.

## Worked example: a UART transmitter

A UART line idles at 1. To send a byte it sends a **start bit** (0), then the **8 data bits, least significant first**, then a **stop bit** (1). Each bit is held for a fixed number of clock cycles. At 50 MHz and 115,200 baud that is 50,000,000 / 115,200 = 434.03, so 434 clocks per bit, an error of under 0.01%.

**The state table** (one row per state, one arrow out besides "stay"):

| State | Line `tx` | Leave when | Go to |
|---|---|---|---|
| IDLE | 1 | `start` = 1 | START |
| START | 0 | one bit time has passed | DATA |
| DATA | current data bit | 8th bit's time has passed | STOP |
| STOP | 1 | one bit time has passed | IDLE |

Two pieces of **datapath** do the counting, and the FSM only reads their status:

- `tick` counts clocks within a bit; `bit_done` is high on the last clock of each bit.
- `bit_idx` counts which data bit (0 to 7) is on the line; `shreg` holds a copy of the byte taken when `start` arrives.

```verilog
module uart_tx #(
  parameter CLKS_PER_BIT = 4
) (
  input  wire       clk,
  input  wire       rst_n,
  input  wire       start,      // one-cycle pulse: send data
  input  wire [7:0] data,
  output reg        tx,         // serial line, idles high
  output wire       busy
);
  localparam IDLE  = 2'd0,
             START = 2'd1,
             DATA  = 2'd2,
             STOP  = 2'd3;

  reg [1:0] state, next;
  localparam [15:0] LAST_TICK = CLKS_PER_BIT - 1;
  reg [15:0] tick;                      // clocks spent in the current bit
  reg [2:0] bit_idx;                    // which data bit is on the line
  reg [7:0] shreg;                      // copy of data taken at start

  wire bit_done = (tick == LAST_TICK);

  // 1. State register
  always @(posedge clk or negedge rst_n)
    if (!rst_n) state <= IDLE;
    else        state <= next;

  // 2. Next-state logic
  always @(*) begin
    next = state;                      // default: stay
    case (state)
      IDLE:  if (start)                    next = START;
      START: if (bit_done)                 next = DATA;
      DATA:  if (bit_done && bit_idx == 3'd7) next = STOP;
      STOP:  if (bit_done)                 next = IDLE;
      default:                             next = IDLE;
    endcase
  end

  // 3. Output logic (Moore: depends on state and datapath registers only)
  always @(*) begin
    case (state)
      START:   tx = 1'b0;
      DATA:    tx = shreg[bit_idx];
      default: tx = 1'b1;              // IDLE and STOP
    endcase
  end
  assign busy = (state != IDLE);

  // Datapath registers that the FSM controls
  always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
      tick <= 16'd0; bit_idx <= 3'd0; shreg <= 8'd0;
    end else begin
      if (state == IDLE) begin
        tick <= 16'd0; bit_idx <= 3'd0;
        if (start) shreg <= data;
      end else if (bit_done) begin
        tick <= 16'd0;
        if (state == DATA) bit_idx <= bit_idx + 3'd1;
      end else begin
        tick <= tick + 16'd1;
      end
    end
  end
endmodule
```

Follow one byte, `8'h41` (the letter A), with `CLKS_PER_BIT = 4`:

1. `8'h41` is `0100_0001`. Least significant bit first, the data bits are 1, 0, 0, 0, 0, 0, 1, 0.
2. With the start bit in front and the stop bit behind, the line carries **0 1 0 0 0 0 0 1 0 1**.
3. Each bit lasts 4 clocks and there are 10 bits, so `busy` is high for 40 clocks.

The testbench for this lesson samples `tx` in the middle of each bit. In Icarus Verilog 12 it reads exactly `0 1 0 0 0 0 0 1 0 1` and counts 40 busy cycles. Verilator 5.020 `--lint-only -Wall` reports no warnings, and Yosys 0.33 infers no latches and 29 flip-flops: 2 for `state`, 16 for `tick`, 3 for `bit_idx` and 8 for `shreg`.

Three details make this FSM robust:

- **`next = state;` as the default** means "stay unless an arrow says otherwise". No missing arrow can create a latch.
- **`default: next = IDLE;`** sends any illegal state back to IDLE. With 2 bits and 4 states there are no spare codes here, but with one-hot or 5 states there are, and a radiation hit or a glitch can land the machine in one.
- **`shreg` is loaded on `start`**, so the byte being sent cannot change if the user changes `data` halfway through.

## Your turn: send a different byte

With the same design and `CLKS_PER_BIT = 4`:

1. Write the 10 line values for `8'hA5`.
2. How many clocks does the frame take at 50 MHz and 115,200 baud?
3. A user pulses `start` while `busy` is high. What happens?

<details markdown="1">
<summary>Show the answer</summary>

1. `8'hA5` is `1010_0101`; LSB first the data bits are 1, 0, 1, 0, 0, 1, 0, 1. The line carries **0 1 0 1 0 0 1 0 1 1**. (Checked in simulation.)
2. 10 bits × 434 clocks = 4,340 clocks, about 86.8 µs.
3. Nothing. `start` is only looked at in IDLE, so the request is lost. A real design either tells the user to wait for `busy` to fall or adds a FIFO in front.
</details>

<div class="try" markdown="1">
**Try it:** paste the module into [EDA Playground](https://www.edaplayground.com/) and write a testbench that pulses `start` with `data = 8'h41`. Open the waveform and find the start bit, the eight data bits and the stop bit. Then set `CLKS_PER_BIT` to 1 and predict the length of `busy` before you run it.
</div>

## Check yourself

<details markdown="1">
<summary>1. Is this transmitter a Moore or a Mealy machine?</summary>

Moore. `tx` and `busy` depend only on the state and on registers (`shreg`, `bit_idx`), not directly on an input.
</details>

<details markdown="1">
<summary>2. Why does the next-state block start with <code>next = state;</code>?</summary>

So that every path assigns `next`. Without it, any state with an `if` and no `else` would infer a latch, as in Lesson 5. It also states the common case, "stay", once.
</details>

<details markdown="1">
<summary>3. How many flip-flops would the state need with one-hot encoding?</summary>

Four, one per state. Binary needs 2. One-hot uses more flops but makes next-state and output logic simpler and faster; FPGA tools often choose it automatically.
</details>

<details markdown="1">
<summary>4. <code>tx</code> here comes from combinational logic. Why might a production UART register it?</summary>

A combinational output can glitch for a moment when the state changes. On an internal signal that is harmless, but `tx` leaves the chip, and a glitch on a serial line can be read as a false start bit. Registering outputs that leave the chip is a common rule.
</details>

<details markdown="1">
<summary>5. What does the receiving UART need that the transmitter does not?</summary>

It must find the falling edge of the start bit on an asynchronous input, synchronise it into its own clock domain, and sample each bit near its middle. That is why UART receivers are a favourite interview design question.
</details>

## Traps and the interview angle

- **Missing arrows.** Interviewers ask "what happens if input X arrives in state Y?" Have an answer for every state, and a `default` for illegal codes.
- **Output timing.** Be ready to say on which clock an output changes, and why a Mealy output can appear one cycle earlier than a Moore output.
- **Control and datapath.** Strong answers separate the FSM (decides) from counters and shift registers (do the work), as in the transmitter.
- **Common questions:** sequence detectors with and without overlap, traffic lights, vending machines, a UART transmitter or receiver, and a valid/ready handshake.

Practise with the FSMs section of the [RTL Design question bank](/learning/questions/rtl-design/).

## Using AI for this work

**Draw the state diagram yourself; let AI argue with it.**

AI assistants write FSM boilerplate quickly, but the states and arrows are the design, and that is your job. Use the assistant to attack the design rather than to invent it. Published benchmarks show AI models still make sequential-logic mistakes often enough to need checking ([Pinckney et al. 2024](#sources)).

1. **Review the diagram.** Paste your state table and ask: *"For each state, list every input combination and say where this FSM goes. Point out any input combination with no defined arrow."*
2. **Generate a protocol checker.** Ask for a testbench task that decodes the `tx` line back into a byte by sampling the middle of each bit. Run it against your design for a few bytes, including `8'h00` and `8'hFF`.
3. **Ask about illegal states.** Ask what happens if `state` is forced to an unused code, then force it in simulation and check that the machine returns to IDLE.

Never paste company RTL into public AI tools.

## Key takeaways

- An FSM is a state register, next-state logic and output logic. Writing them as three blocks keeps the code close to the diagram.
- Start next-state logic with `next = state;` and add a `default` that returns to a safe state.
- Let the FSM control counters and shift registers rather than counting in states.
- A UART transmitter is four states, two counters and a shift register.

**Next lesson:** testbenches and simulation in depth: self-checking tests, tasks and reading waveforms.

## Sources

- C. E. Cummings, "The Fundamentals of Efficient Synthesizable Finite State Machine Design using NC-Verilog and BuildGates", International Cadence User Group Conference, 2002; and C. E. Cummings, "Synthesizable Finite State Machine Design Techniques Using the New SystemVerilog 3.0 Enhancements", SNUG San Jose, 2003.
- Texas Instruments, [KeyStone Architecture Universal Asynchronous Receiver/Transmitter (UART) User Guide](https://www.ti.com/lit/ug/sprugp1/sprugp1.pdf), for the start, data and stop bit frame format.
- N. Pinckney, C. Batten, M. Liu, H. Ren and B. Khailany, [Revisiting VerilogEval: A Year of Improvements in Large-Language Models for Hardware Code Generation](https://arxiv.org/html/2408.11053v2), arXiv:2408.11053, 2024.
- Tools used to check every result: [Icarus Verilog](https://steveicarus.github.io/iverilog/) 12.0, [Verilator](https://www.veripool.org/verilator/) 5.020 and [Yosys](https://yosyshq.net/yosys/) 0.33.
