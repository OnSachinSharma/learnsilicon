---
title: "Verilog Code for 14 Basic Circuits, Every One Tested"
seo_title: "Verilog Code: Adder, Mux, Flip-Flops, Counter"
description: "Short, clean Verilog for gates, adders, subtractor, multiplexer, decoder, encoder, comparator, D, T and JK flip-flops, counter and shift register. With one test bench for all of them, and the size of each in transistors."
categories: [vlsi]
tags: [verilog, rtl, synthesis, flip-flops, verification]
---

Learning Verilog from code that nobody tested is like learning to cook from recipes that nobody tasted. Many examples on the internet look right and fail in a corner.

Here are fourteen basic circuits. We ran a test on all of them: **10,881 checks, no errors.** Then we broke each circuit on purpose, to be sure that the test notices.

<!--more-->

<div class="try" markdown="1">
**What you get**

- The code: [verilog-basics.v](/assets/code/verilog-basics.v)
- The test bench: [verilog-basics-tb.v](/assets/code/verilog-basics-tb.v)

Run both with the free simulator Icarus Verilog:

```
iverilog -g2012 -o test verilog-basics.v verilog-basics-tb.v
vvp test
```

You should see `10881 checks, 0 errors`.
</div>

## Two kinds of circuit

- **Combinational:** the output depends only on the inputs *now*. Use `assign`, or `always @*` with `=`.
- **Sequential:** the circuit remembers. Use `always @(posedge clk)` with `<=`.

Keep these two patterns apart and you will avoid most beginner mistakes.

## Combinational circuits

### All six gates

```verilog
module gates(input a, b, output y_and, y_or, y_nand, y_nor, y_xor, y_xnor);
  assign y_and  = a & b;
  assign y_or   = a | b;
  assign y_nand = ~(a & b);
  assign y_nor  = ~(a | b);
  assign y_xor  = a ^ b;
  assign y_xnor = ~(a ^ b);
endmodule
```

### Half adder and full adder

A half adder adds two bits. A full adder also takes the carry from the column on its right, just as you do on paper.

```verilog
module half_adder(input a, b, output sum, carry);
  assign sum   = a ^ b;
  assign carry = a & b;
endmodule

module full_adder(input a, b, cin, output sum, cout);
  assign sum  = a ^ b ^ cin;
  assign cout = (a & b) | (cin & (a ^ b));
endmodule
```

Read the carry aloud: "both inputs are 1, *or* a carry comes in and exactly one input is 1."

### 4-bit adder

```verilog
module adder4(input [3:0] a, b, input cin, output [3:0] sum, output cout);
  assign {cout, sum} = a + b + cin;
endmodule
```

The curly brackets join two signals into one 5-bit signal, so the carry is not lost. You could also connect four full adders by hand. Do that once to understand it. In real work, write `+` and let the synthesis tool choose the adder.

### Full subtractor

```verilog
module full_subtractor(input a, b, bin, output diff, bout);
  assign diff = a ^ b ^ bin;
  assign bout = (~a & b) | (bin & ~(a ^ b));
endmodule
```

Compare it with the full adder. The difference has the same formula as the sum. Only the borrow differs from the carry.

### 4-to-1 multiplexer

A multiplexer is a selector switch. `sel` decides which of the four inputs reaches the output.

```verilog
module mux4(input [3:0] d, input [1:0] sel, output y);
  assign y = d[sel];
endmodule
```

### 2-to-4 decoder

```verilog
module decoder2to4(input [1:0] in, input en, output [3:0] y);
  assign y = en ? (4'b0001 << in) : 4'b0000;
endmodule
```

Exactly one output is 1, and the input says which one. Memories use large decoders to choose a row.

### Priority encoder

The reverse of a decoder. If several inputs are 1, the highest one wins.

```verilog
module priority_encoder4(input [3:0] in, output reg [1:0] y, output valid);
  always @* begin
    if      (in[3]) y = 2'd3;
    else if (in[2]) y = 2'd2;
    else if (in[1]) y = 2'd1;
    else            y = 2'd0;
  end
  assign valid = |in;
endmodule
```

Why `valid`? With no input at all, `y` is 0. With only input 0 active, `y` is also 0. The extra output tells the two cases apart. Many textbook versions forget it.

### 4-bit comparator

```verilog
module comparator4(input [3:0] a, b, output gt, eq, lt);
  assign gt = a > b;
  assign eq = a == b;
  assign lt = a < b;
endmodule
```

<!--ad-->

## Sequential circuits

All of these use a **synchronous reset**: reset is looked at only on the rising clock edge.

### D flip-flop

```verilog
module d_ff(input clk, rst, d, output reg q);
  always @(posedge clk)
    if (rst) q <= 1'b0;
    else     q <= d;
endmodule
```

It takes a photograph of `d` at each clock edge and shows it until the next edge. Nearly every real design is built from D flip-flops alone.

### T flip-flop and JK flip-flop

```verilog
module t_ff(input clk, rst, t, output reg q);
  always @(posedge clk)
    if (rst)    q <= 1'b0;
    else if (t) q <= ~q;
endmodule

module jk_ff(input clk, rst, j, k, output reg q);
  always @(posedge clk)
    if (rst) q <= 1'b0;
    else case ({j, k})
      2'b00: q <= q;       // keep
      2'b01: q <= 1'b0;    // clear
      2'b10: q <= 1'b1;    // set
      2'b11: q <= ~q;      // flip
    endcase
endmodule
```

These two live mainly in exams now. When you synthesise them, the tool builds a D flip-flop with a few gates in front.

### 4-bit counter

```verilog
module counter4(input clk, rst, en, output reg [3:0] count);
  always @(posedge clk)
    if (rst)     count <= 4'd0;
    else if (en) count <= count + 4'd1;
endmodule
```

After 15 it returns to 0 by itself, because there is no fifth bit.

### 4-bit shift register

```verilog
module shift_reg4(input clk, rst, in, output reg [3:0] q);
  always @(posedge clk)
    if (rst) q <= 4'd0;
    else     q <= {q[2:0], in};
endmodule
```

On every clock edge the bits move one place, and the new bit enters at the right.

## How big are they?

We gave each module to Yosys, a free synthesis tool, and asked for simple CMOS gates.

<figure class="fig">
<a href="/assets/img/posts/verilog-basics-size.svg" title="Open the figure full size"><img src="/assets/img/posts/verilog-basics-size.svg" width="560" height="520" alt="Transistors: half adder 16, six gates 20, priority encoder 24, decoder 28, multiplexer 34, full adder 36, full subtractor 38, comparator 126, 4-bit adder 152, D flip-flop 24, T flip-flop 26, JK flip-flop 38, shift register 96, counter 142."></a>
<figcaption>Estimates, not a real cell library. Reset is counted as part of the flip-flop.</figcaption>
</figure>

Two surprises for most students:

- **Memory is expensive.** One flip-flop costs more than a half adder. In the counter, more than half of the transistors only remember.
- **The tool's full adder has 36 transistors, and the classic hand-drawn one has 28.** A general tool using simple gates does not always find the cleverest circuit. That is why real libraries contain a ready-made full adder.

## Three mistakes that pass a quick look

### 1. The forgotten else

```verilog
always @*
  if (sel) y = a;        // and if sel is 0?
```

You did not say what happens when `sel` is 0, so `y` must keep its old value. To keep a value, hardware needs memory. Yosys reports it: `Latch inferred for signal y`.

<figure class="fig">
<a href="/assets/img/posts/verilog-latch.svg" title="Open the figure full size"><img src="/assets/img/posts/verilog-latch.svg" width="560" height="260" alt="With else, the tool builds a multiplexer with two inputs and no memory. Without else, it builds a latch that remembers the old value."></a>
<figcaption>One missing line changes the kind of circuit.</figcaption>
</figure>

**Cure:** always write the `else`, or give `y` a value in the first line of the block.

### 2. The shift register that shrinks

```verilog
always @(posedge clk) begin
  q[0] = in;  q[1] = q[0];  q[2] = q[1];  q[3] = q[2];
end
```

With `=` the lines run one after another, so `in` races through all four places in one clock edge. We synthesised it, and the tool built **one** flip-flop instead of four. Use `<=`. The reason is explained in our lesson on [blocking and non-blocking assignment]({{ '/vlsi/blocking-vs-nonblocking-verilog/' | relative_url }}).

### 3. The lost carry

```verilog
wire [3:0] sum = a + b;   // 9 + 8 gives 1
```

17 does not fit in four bits. Make the result one bit wider whenever you add.

## How do you know that a test is good?

A test that always says "pass" is worthless. So we changed one small thing in each of the fourteen modules, such as `|` in place of `^`, and ran the test again. All fourteen faults were caught.

One number is worth a thought. In the full adder we replaced `cin & (a ^ b)` by `cin & a`. Of more than ten thousand checks, **only one failed**. A test that tries "a few values" would probably have missed it. For small circuits, try *every* input. It takes a fraction of a second.

This idea has a name, **mutation testing**, and verification teams use it on real chips.

## Check yourself

<details markdown="1"><summary>Turn the 4-bit counter into one that counts 0 to 9 and starts again.</summary>

Inside the enabled branch, write `count <= (count == 4'd9) ? 4'd0 : count + 4'd1;`
</details>

<details markdown="1"><summary>Why does the full subtractor's `diff` have the same formula as the full adder's `sum`?</summary>

In both cases the result bit is 1 when an odd number of the three inputs is 1. Adding and subtracting one bit both flip the result. They differ only in what goes to the next column.
</details>

<details markdown="1"><summary>What does `|in` mean in the priority encoder?</summary>

It joins all bits of `in` with OR. The result is 1 if at least one bit is 1. This is called a reduction operator.
</details>

## What to remember

1. Combinational: `assign`, or `always @*` with `=`. Sequential: `always @(posedge clk)` with `<=`.
2. Cover every case, or you get a latch.
3. Let the result be wide enough.
4. Test every input when the circuit is small, and check your test by breaking the circuit.

**Next step:** work through the eight lessons of our free [Verilog Fundamentals course]({{ '/learning/verilog-fundamentals/' | relative_url }}), then try the [100 RTL design questions]({{ '/learning/questions/rtl-design/' | relative_url }}).

<div class="sources" markdown="1">
## Sources and further reading

- [IEEE 1364-2005](https://doi.org/10.1109/IEEESTD.2006.99495), the Verilog standard.
- [Icarus Verilog](https://steveicarus.github.io/iverilog/), the simulator, version 12.
- [Yosys](https://yosyshq.net/yosys/), the synthesis tool, version 0.33. Sizes come from its CMOS transistor estimate with simple gates, plus 24 transistors for each flip-flop, which is our own round figure.
- All code here was written for this article. You may use it freely.
</div>

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
