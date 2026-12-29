---
title: "Finite State Machines in Verilog: Moore vs Mealy, Worked Through a Sequence Detector"
seo_title: "Moore vs Mealy FSM in Verilog: Sequence Detector"
description: "State machines from zero: draw one in five steps, code it in SystemVerilog as Moore and Mealy, see when each output changes, and compare binary with one-hot."
categories: [vlsi]
tags: [verilog, systemverilog, fsm, rtl, digital-design]
math: true
last_modified_at: 2026-12-29
---

Think of a turnstile at a metro station. It is either **locked** or **open**. A coin opens it. Walking through locks it again. If you push while it is locked, nothing happens.

The same push gives two different results. It depends on what happened *before*. The turnstile remembers one small fact, and that is all a **finite state machine (FSM)** is: a circuit that remembers where it is, and decides where to go next.

<!--more-->

<figure class="fig">
<a href="/assets/img/posts/fsm-turnstile.svg" title="Open the figure full size"><img src="/assets/img/posts/fsm-turnstile.svg" width="560" height="300" alt="Two circles, Locked and Open. A coin leads from Locked to Open. A push leads from Open to Locked. A push while locked, or a coin while open, stays in the same state."></a>
<figcaption>A state diagram. You can read any state machine from a picture like this.</figcaption>
</figure>

Most control logic inside a chip is built this way: a serial port that receives a byte, a memory controller, a bus that waits for an answer.

## What is inside

<figure class="fig">
<a href="/assets/img/posts/fsm-blocks.svg" title="Open the figure full size"><img src="/assets/img/posts/fsm-blocks.svg" width="560" height="330" alt="Block diagram. Next-state logic feeds the state register, which feeds the output logic. The current state returns to the next-state logic. A dashed red line takes input x straight to the output logic, only in a Mealy machine."></a>
<figcaption>Only the teal box has memory. The other two are ordinary gates.</figcaption>
</figure>

- **State register:** flip-flops that hold the current state. They change only at the clock edge.
- **Next-state logic:** looks at the current state and the input, and picks the next state. These are the arrows of the diagram.
- **Output logic:** decides what to say to the outside world.

There are two classic types, and the red line is the only difference:

- **Moore machine:** the output depends on the state only.
- **Mealy machine:** the output depends on the state *and* on the input right now.

## Our example: find 1 0 1

Bits arrive one per clock on input `x`. Output `y` must be 1 when the last three bits were `1`, `0`, `1`. Matches may overlap, so `10101` contains two of them. The last 1 of the first match is also the first 1 of the second.

<figure class="fig">
<a href="/assets/img/posts/fsm-steps.svg" title="Open the figure full size"><img src="/assets/img/posts/fsm-steps.svg" width="560" height="400" alt="Five steps: write the job in one sentence, ask what must be remembered, draw an arrow for every input, try an example on paper, copy the drawing into code."></a>
<figcaption>Do the first four steps on paper. The code is then easy.</figcaption>
</figure>

**What must we remember?** Not every bit, only how much of the pattern we have so far:

| State | It means |
|---|---|
| `S0` | nothing useful yet |
| `S1` | the last bit was `1` |
| `S10` | the last two bits were `10` |
| `S101` | found it: the last three were `101` |

Now draw two arrows from every state, one for `x = 0` and one for `x = 1`:

<figure class="fig">
<a href="/assets/img/posts/fsm-moore.svg" title="Open the figure full size"><img src="/assets/img/posts/fsm-moore.svg" width="560" height="350" alt="Moore diagram with four states. S0 goes to S1 on 1. S1 goes to S10 on 0. S10 goes to S101 on 1. S10 goes to S0 on 0. S101 goes to S10 on 0 and to S1 on 1. S0 stays on 0 and S1 stays on 1. Only S101 has output 1."></a>
<figcaption>The Moore version. The output is written inside each circle.</figcaption>
</figure>

Beginners often get two arrows wrong:

- **From `S1` with another 1:** stay in `S1`. The latest 1 can still start a match.
- **From `S101` with a 0:** go to `S10`, not `S0`. The last two bits are `1 0`, so we are already two thirds of the way to the next match.

## The Moore machine in code

There is one block for each part of the picture.

```systemverilog
module det101_moore (
  input  logic clk, rst_n, x,
  output logic y
);
  typedef enum logic [1:0] {S0, S1, S10, S101} state_t;
  state_t state, next;

  // 1. State register: the memory
  always_ff @(posedge clk or negedge rst_n)
    if (!rst_n) state <= S0;
    else        state <= next;

  // 2. Next-state logic: the arrows
  always_comb begin
    next = state;                    // default: stay where you are
    case (state)
      S0:      if (x)  next = S1;
      S1:      if (!x) next = S10;
      S10:     if (x)  next = S101;
               else    next = S0;
      S101:    if (x)  next = S1;
               else    next = S10;
      default:         next = S0;    // unknown state: start again
    endcase
  end

  // 3. Output logic: looks at the state only
  assign y = (state == S101);
endmodule
```

Three things to notice:

1. The clocked block uses `<=` and the combinational block uses `=`. If you are not sure why, read [blocking vs non-blocking]({{ '/vlsi/blocking-vs-nonblocking-verilog/' | relative_url }}).
2. `next = state;` comes first. Every path then gives `next` a value, so no accidental latch appears.
3. The names `S0`, `S1` and so on come from `typedef enum`. A waveform viewer can show them instead of numbers.

<!--ad-->

## The Mealy machine

A Mealy machine may look at the input directly. In state `S10`, if `x` is 1, the pattern is complete at that moment. So it does not need the `S101` state.

<figure class="fig">
<a href="/assets/img/posts/fsm-mealy.svg" title="Open the figure full size"><img src="/assets/img/posts/fsm-mealy.svg" width="560" height="320" alt="Mealy diagram with three states. Arrows are marked with input and output. Only the arrow from S10 to S1, with input 1, has output 1."></a>
<figcaption>The Mealy version. The output is written on the arrows. Only the orange one says 1.</figcaption>
</figure>

```systemverilog
module det101_mealy (
  input  logic clk, rst_n, x,
  output logic y
);
  typedef enum logic [1:0] {S0, S1, S10} state_t;
  state_t state, next;

  always_ff @(posedge clk or negedge rst_n)
    if (!rst_n) state <= S0;
    else        state <= next;

  always_comb begin
    next = state;
    case (state)
      S0:      if (x)  next = S1;
      S1:      if (!x) next = S10;
      S10:     if (x)  next = S1;
               else    next = S0;
      default:         next = S0;
    endcase
  end

  assign y = (state == S10) && x;    // looks at the state AND the input
endmodule
```

Apart from the missing state, only the last line is different: `y` now uses `x` as well.

## When does the output change?

We sent `1 0 1 0 1` into both machines:

<figure class="fig">
<a href="/assets/img/posts/fsm-timing.svg" title="Open the figure full size"><img src="/assets/img/posts/fsm-timing.svg" width="560" height="400" alt="Waveforms over six cycles for input 1 0 1 0 1 0. The Mealy output is 1 in cycles 3 and 5. The Moore output is 1 in cycles 4 and 6."></a>
<figcaption>Both find two matches. Moore answers one cycle later, because it must first arrive in S101.</figcaption>
</figure>

So Mealy is faster. Is it always better? No, because its output is connected to its input through gates only. If `x` is not steady during the cycle, `y` is not steady either:

<figure class="fig">
<a href="/assets/img/posts/fsm-glitch.svg" title="Open the figure full size"><img src="/assets/img/posts/fsm-glitch.svg" width="560" height="300" alt="Within one clock cycle in state S10, input x goes up and down twice. The Mealy output follows it. The Moore output stays at 0."></a>
<figcaption>This is fine if y is only sampled at the clock edge. It is dangerous if y drives a clock or a reset.</figcaption>
</figure>

| | Moore | Mealy |
|---|---|---|
| Output depends on | state | state and input |
| States for our example | 4 | 3 |
| Answers | one cycle later | in the same cycle |
| Output can follow a noisy input | no | yes |

A simple rule: **start with Moore. Use Mealy when you really need that extra cycle.** Many teams also put a flip-flop on every output of a block, so that it is clean and its timing is easy to plan.

To be sure of the code above, we sent 10,000 random bits through both machines and compared each answer with a direct check of the last three bits. There were 1,257 matches and no errors.

## How are the states stored?

Names like `S10` must become bits in flip-flops. There are two common ways:

- **Binary:** number the states 0, 1, 2, 3 and so on. $$N$$ states need $$\lceil \log_2 N \rceil$$ flip-flops, so 10 states need 4.
- **One-hot:** one flip-flop per state, and only one of them is 1. So 10 states need 10.

One-hot looks wasteful. But "am I in state 7?" is then a single wire instead of a 4-bit comparison. We built a 10-state detector for a longer pattern both ways and synthesised it with the SKY130 library:

| 10-state detector | Binary | One-hot |
|---|---|---|
| Flip-flops | 4 | 10 |
| Logic gates | 21 | 13 |
| Total cell area | 238 µm² | 330 µm² |
| Shortest clock period (no wires) | 1.09 ns | 0.86 ns |

One-hot was about 20% faster and 39% larger. That is one example, and other machines will give other numbers. The pattern explains a common habit, though: one-hot is popular in FPGAs, where flip-flops are plentiful. Synthesis tools can often choose the encoding for you.

**Unused codes.** Our Mealy machine has 3 states in 2 bits, so the code `11` means nothing. In simulation we forced the register to `11`, and the `default` line brought it back to `S0` at the next clock. Be careful, though. A synthesis tool may decide that this state can never happen and remove the recovery logic. If your product needs protection from such errors, ask the tool for a "safe" state machine and check the result.

## Check yourself

<details markdown="1"><summary>The Moore machine is in S10 and x is 0. Where does it go, and why?</summary>

To `S0`. The last bits are `1 0 0`. No ending of that can start `1 0 1`, so nothing useful is left.
</details>

<details markdown="1"><summary>How many matches are in 1 1 0 1 0 1 1, with overlap?</summary>

Two. They end at bit 4 and at bit 6.
</details>

<details markdown="1"><summary>What changes in the Moore diagram if overlap is not allowed?</summary>

Only one arrow. From `S101` with `x = 0`, go to `S0` instead of `S10`. With `x = 1` it still goes to `S1`, because that new 1 has not been used yet.
</details>

<details markdown="1"><summary>How many flip-flops do 6 states need in binary and in one-hot?</summary>

Binary needs 3, because 2 flip-flops give only 4 codes. One-hot needs 6.
</details>

## What to remember

1. A state machine is a memory of where you are, plus rules for where to go next.
2. Draw it first. Every state needs an arrow for every input.
3. Moore: output from the state. Mealy: output from the state and the input, one cycle sooner.
4. In code: `<=` for the state register, `=` for the logic, a default first, and a `default` case.

**Next step:** build a serial transmitter as a state machine in the free [Verilog course, lesson 7]({{ '/learning/verilog-fundamentals/finite-state-machines/' | relative_url }}), or see [how RTL becomes a chip]({{ '/vlsi/asic-design-flow-rtl-to-gdsii/' | relative_url }}).

<div class="sources" markdown="1">
## Sources and further reading

- C. E. Cummings: [The Fundamentals of Efficient Synthesizable Finite State Machine Design](https://teclix.dte.us.es/docencia/master/micr/dapa/bibliografia/CummingsICU2002_FSMFundamentals.pdf), ICU 2002 (separate blocks for state and logic, registered outputs, one-hot and binary).
- SkyWater SKY130 [standard cells](https://github.com/google/skywater-pdk-libs-sky130_fd_sc_hd) (`sky130_fd_sc_hd`).
- Our tests: Icarus Verilog 12 for simulation, Yosys 0.33 for synthesis, OpenSTA for timing. Typical transistors, 1.8 V, 25 °C. The 10-state machine detects `101100111`. The clock period is the longest register-to-register path plus setup time, before layout.
</div>

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
