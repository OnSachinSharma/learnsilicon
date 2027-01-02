---
title: "Stick Diagrams, Step by Step: From a Logic Gate to a Layout Plan"
seo_title: "Stick Diagram in VLSI: Steps, Rules, Examples"
description: "Learn to draw a stick diagram for any CMOS gate: the colours, the rules, an inverter, a NAND, and Y = (AB + CD)' using the Euler path. Then estimate the cell's width and check it against real standard cells."
categories: [vlsi]
tags: [layout, cmos, vlsi, standard-cells, euler-path]
---

Before an architect draws every brick, they make a rough sketch: kitchen here, stairs there, door on this side. Nobody measures the sketch. It settles *what goes next to what*.

A stick diagram is that sketch for a chip layout. Lines stand for layers. Nothing is to scale. In five minutes, with four coloured pens, you can find a good arrangement that would take an hour to fix later in a layout tool.

<!--more-->

<div class="try" markdown="1">
**The short answer**

1. Draw two metal rails: VDD on top, GND at the bottom.
2. Draw one p-diffusion strip near VDD and one n-diffusion strip near GND.
3. Draw one vertical polysilicon line for each input. Where it crosses a strip, there is a transistor.
4. Choose the order of the inputs so that neither strip has to be broken. This is the **Euler path**.
5. Add metal and contacts for the rails and the output.
</div>

## The colours

Textbooks use green for n-diffusion, red for polysilicon and blue for metal. P-diffusion is yellow or brown, depending on the book. We use orange here. If your exam gives its own colours, use those, and always draw a legend.

Only four rules matter:

1. **Red over green is an NMOS. Red over orange is a PMOS.** You cannot cross them by accident, because every crossing is a transistor.
2. **Two lines of the same colour that touch are connected.**
3. **Lines of different colours that cross are not connected**, unless you draw a contact (a black square). The exception is rule 1.
4. **Green and orange never touch.** PMOS transistors sit in an n-well, which must keep its distance.

## Two warm-up cells

<figure class="fig">
<a href="/assets/img/posts/stick-inverter-nand.svg" title="Open the figure full size"><img src="/assets/img/posts/stick-inverter-nand.svg" width="560" height="400" alt="Stick diagram of an inverter with one polysilicon line crossing both diffusion strips, and of a two-input NAND with two polysilicon lines. In the NAND the PMOS strip has VDD, Y, VDD and the NMOS strip has GND at the left and Y at the right."></a>
<figcaption>An inverter and a NAND gate. Compare the two strips of the NAND.</figcaption>
</figure>

**Inverter.** One red line crosses both strips. On the left, each strip goes to its rail. On the right, metal joins the two strips, and that is the output Y.

**NAND.** The two NMOS transistors are in *series*. Current goes from Y through B, through A, to GND. So the green strip needs contacts only at its ends, and the point between A and B needs no metal at all. The two PMOS transistors are in *parallel*. Both go from VDD to Y. So the orange strip reads VDD, Y, VDD, and the two transistors **share** the Y in the middle.

Sharing is the whole game. Two transistors side by side can use the same piece of diffusion if they meet at the same electrical point. It saves area, and it also saves capacitance, which makes the gate faster.

## A harder one: Y = (AB + CD)'

Now there are four inputs. First find the two networks.

- **NMOS (pulls Y down):** AND means series, OR means parallel. So A and B are in series, C and D are in series, and the two chains are in parallel between Y and GND.
- **PMOS (pulls Y up):** the opposite. A and B are in parallel, C and D are in parallel, and the two groups are in series between VDD and Y. Call the point between the groups **m**.

In which order should the red lines stand? Try the order A, C, B, D:

<figure class="fig">
<a href="/assets/img/posts/stick-breaks.svg" title="Open the figure full size"><img src="/assets/img/posts/stick-breaks.svg" width="560" height="300" alt="With order A, C, B, D both diffusion strips have a gap in the middle. With order B, A, C, D both strips are continuous."></a>
<figcaption>The same gate with two orders of its inputs.</figcaption>
</figure>

In the NMOS strip, A and C can share Y. But then C ends at the middle of its own chain, and B has no connection there. The strip must be cut. The PMOS strip has the same trouble. Each cut costs width, because design rules demand a gap, and the lost connection must be made again in metal.

### The Euler path

Think of each network as a map. The electrical points are towns. Each transistor is a road between two towns. An unbroken strip is a walk that **uses every road exactly once**. Mathematicians call such a walk an Euler path.

The same red lines cross both strips, so you need **one order that works on both maps.**

Here is the walk for B, A, C, D:

| | start | B | A | C | D |
|---|---|---|---|---|---|
| NMOS map | GND | (middle) | Y | (middle) | GND |
| PMOS map | m | VDD | m | Y | m |

Read the first row as: start at GND, cross B, arrive at the middle point, cross A, arrive at Y, and so on. No jump is needed in either row. So both strips are whole.

<figure class="fig">
<a href="/assets/img/posts/stick-aoi22.svg" title="Open the figure full size"><img src="/assets/img/posts/stick-aoi22.svg" width="560" height="420" alt="Complete stick diagram of Y = (AB + CD)' with gate order B, A, C, D. The p strip carries m, VDD, m, Y, m. The n strip carries GND, a middle point, Y, a middle point, GND."></a>
<figcaption>The finished plan. Check it against the table: each contact is one entry.</figcaption>
</figure>

### Do you have to be lucky?

We wrote a small script that tries every order and counts the cuts.

| Gate | Possible orders | Orders with no cut | Worst case |
|---|---|---|---|
| (AB + C)' | 6 | 4 | 1 cut |
| (AB + CD)' | 24 | 16 | 2 cuts |
| (A(B + C) + DE)' | 120 | 24 | 4 cuts |
| (AB + CD + E)' | 120 | 8 | 4 cuts |

For small gates a good order is easy to find by hand. It gets rarer as the gate grows. In the third gate, plain alphabetical order already costs one cut. (The script may swap transistors in series, since that does not change the logic.)

**A method by hand:** keep the inputs of each series chain next to each other. Then see whether the PMOS map agrees. If it does not, swap two inputs inside one chain and try again.

<!--ad-->

## Estimate the width

A stick diagram has no scale, but it does tell you the number of columns. With *n* inputs and no cuts you need *n* red lines and *n* + 1 contact columns. Each red line takes one step, and the two ends together take about one more:

**width ≈ (number of inputs + 1) × one step**

In the open SKY130 cell library one step is 0.46 µm. We looked up the real widths:

| Cell | Inputs | Our estimate | Real width | Real steps |
|---|---|---|---|---|
| NAND2 | 2 | 1.38 µm | 1.38 µm | 3 |
| NAND3 | 3 | 1.84 µm | 1.84 µm | 4 |
| (AB + C)' | 3 | 1.84 µm | 1.84 µm | 4 |
| (AB + CD)' | 4 | 2.30 µm | 2.76 µm | **6** |

Three out of four are exact. The last cell is one step wider than the count. A sketch cannot show every spacing rule, and the real cell needed more room for its wiring. That is the right way to treat a stick diagram: it gives a good first number, and the layout tool gives the last word.

The pin positions in that real cell also show its order, from left to right: CD's pair first, then AB's pair, each pair kept together. It is the same idea that our Euler path gave.

**In an exam** you may meet the older lambda rules. There, one wiring track is [4 λ of wire plus 4 λ of space, so 8 λ](https://pages.hmc.edu/harris/class/e190at/lect1.pdf). Count the tracks in each direction and multiply by 8. Between the two strips allow 12 λ for the well, which leaves room for one track.

## Five common mistakes

1. **Green touching orange.** They need the well gap. Join them with metal.
2. **A missing contact** where metal should meet diffusion. Without the black square there is no connection.
3. **A different input order in the two strips.** The red line is one straight piece. Its order is the same on top and below.
4. **PMOS at the bottom.** It belongs near VDD.
5. **Forgetting the body contacts.** Real cells also tie the n-well to VDD and the substrate to GND. Add them if your teacher expects them.

## Check yourself

<details markdown="1"><summary>Draw a NOR gate, Y = (A + B)'. What does each strip read?</summary>

It is the NAND upside down. The NMOS are in parallel, so the green strip reads GND, Y, GND. The PMOS are in series, so the orange strip reads VDD, (middle), Y.
</details>

<details markdown="1"><summary>Does the order A, B, C, D also work for (AB + CD)'?</summary>

Yes. Swap A and B inside their series chain, which does not change the logic. It is one of the 16 orders without a cut.
</details>

<details markdown="1"><summary>Why prefer one unbroken strip if a cut is allowed?</summary>

A cut makes the cell wider, adds metal to rejoin the points, and adds diffusion edges whose capacitance slows the gate. A standard cell is used thousands of times, so a small loss is repeated thousands of times.
</details>

## What to remember

1. A stick diagram shows order and connection, never size.
2. Red crossing a strip makes a transistor.
3. Share diffusion wherever two transistors meet at the same point.
4. Find one input order that is an Euler path in *both* networks.
5. Inputs + 1 is a good first guess for the width.

**Next step:** see how the sketch becomes real shapes in our free [layout basics guide]({{ '/learning/guides/layout-basics/' | relative_url }}), and test yourself with the [analog layout questions]({{ '/learning/questions/analog-layout/' | relative_url }}).

<div class="sources" markdown="1">
## Sources and further reading

- David Harris, Harvey Mudd College: [Lecture 1, circuits and layout](https://pages.hmc.edu/harris/class/e190at/lect1.pdf) (wiring tracks, well spacing, area estimates).
- Peter Kogge, University of Notre Dame: [Euler paths](https://www3.nd.edu/~kogge/courses/cse40462-VLSI-fa18/www/Public/Lectures/EulerPaths.pdf) (the method, with (A(B + C) + DE)' as its example).
- [SKY130 high-density standard cells](https://github.com/google/skywater-pdk-libs-sky130_fd_sc_hd), open library (cell widths and pin positions, from the LEF files).
- The script that tries every order is [`stick_order.py`](https://github.com/OnSachinSharma/learnsilicon/blob/main/_tools/post-figures/stick_order.py).
</div>

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
