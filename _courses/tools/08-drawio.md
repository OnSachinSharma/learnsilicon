---
title: "draw.io: Block Diagrams People Understand"
seo_title: "draw.io for VLSI: Clear Block Diagrams, Step by Step"
course: tools
kind: lesson
lesson: 8
permalink: /learning/tools/drawio/
description: "Draw a clean block diagram of a datapath in free draw.io. Learn a simple drawing order, connectors that stay attached, equations, and an export that fits a report."
objectives:
  - "Plan a block diagram before you open the tool"
  - "Use the grid, connectors and styles so it stays tidy"
  - "Keep the diagram in Git next to your RTL"
  - "Export a cropped PDF or SVG for a report"
---

## Why this matters on a real chip

Before anyone reads your Verilog, they ask for the block diagram. In a design review it is the first slide. In an interview, "draw your project" is often the first question. A clear diagram shows that you understand the design, and a messy one hides good work.

draw.io, also called diagrams.net, is free. It runs in the browser at [app.diagrams.net](https://app.diagrams.net/) or as a desktop program, and you don't need an account.

## The idea: boxes store, circles compute, arrows carry

Choose a few simple rules and keep them in every diagram:

| Shape | Meaning |
|---|---|
| Rectangle | A register or a block |
| Circle | An operation, such as × or + |
| Arrow | Data, always with a direction |
| Number on the arrow | How many bits it carries |

Data flows from left to right. Only feedback goes back to the left.

Here is version 2 of the `mac8` block from the [Git lesson](/learning/tools/git/), drawn with these rules:

![Block diagram: inputs a and b go into registers a_q and b_q, then a multiplier, the register prod_q, an adder and the register acc, whose output goes to acc[19:0] and back to the adder](/assets/tools/mac8-block.svg)

You can see at once why the timing improved: the register `prod_q` now stands between the multiplier and the adder. In the RTL you must read five lines to find that.

## Worked example: draw it yourself

**Step 1. Use paper first.** Two minutes with a pencil settle the order of the blocks. Tools are slow for thinking and fast for tidying.

**Step 2. Place the registers.** Open a blank diagram. Drag a rectangle from the left panel, double-click it and type `a_q`. Make it 60 × 40. Copy it with Ctrl+C and Ctrl+V for the others, so all of them have the same size.

**Step 3. Line them up.** Keep the grid on (**View → Grid**). Select several blocks and use **Arrange → Align**. Leave the same gap between neighbours.

**Step 4. Connect them properly.** Move the mouse over a block until small arrows appear, then drag from its edge to the next block until that one lights up. Now the line is **attached**, and it follows when you move a block. A line that only touches the block will be left behind.

**Step 5. Label the widths.** Double-click an arrow and type `16` or `20`.

**Step 6. Add the feedback path** from `acc` back to the adder. Route it below the main row, so it crosses nothing.

**Step 7. Compare with the RTL.** Go through the code line by line and point to each register in the drawing. A diagram that does not match the RTL is worse than none, because people will trust it.

Our picture leaves out the clock, the reset and the enable, to keep the data path clear. That is fine if you say so in the caption.

## Equations

Switch on **Extras → Mathematical Typesetting**. Then type LaTeX between double dollar signs in any text box:

```text
$$acc_{n+1} = acc_n + a \cdot b$$
```

## Export and store

- **For a report:** **File → Export As → PDF** and tick **Crop**, so there is no empty page around the drawing. **SVG** is good for web pages.
- **Private work:** the web version sends the diagram to draw.io's server to make the PDF, and their manual says it is deleted afterwards. To keep it on your own computer, use **File → Print** and print to PDF, or use the desktop program.
- **Keep it editable:** tick **Include a copy of my diagram**. You can then open the exported file in draw.io again and go on editing.
- **Keep it in Git:** a `.drawio` file is text. Save it next to the RTL, and change both in the same commit.

The desktop program can also export from the command line:

```bash
drawio -x -f pdf --crop -o mac8_pipe.pdf mac8_pipe.drawio
```

## Your turn

1. Open `drawings/mac8_pipe.drawio` from the [practice pack](/assets/tools/tool-practice.zip) and turn it into version 1, without the extra register. Which box goes, and which arrow changes?
2. Add the enable path of version 2: `en`, `en_q` and `en_q2`. Where should `en_q2` arrive?
3. Draw the block diagram of your own last project with at most nine boxes. What did you have to leave out?

<details markdown="1">
<summary>Show the answers</summary>

1. Remove `prod_q` and connect the multiplier directly to the adder. The 16-bit label moves to that arrow. Now the longest path runs through both circles between two registers, which is why version 1 was too slow.
2. At the register `acc`, as its enable. Draw it as a thin or dashed line, so control looks different from data. It has two registers because the data also passes two registers on its way: `a_q` and `prod_q`.
3. There is no single answer. If you need more than about nine boxes, make one top-level picture and a second picture for the busiest block. draw.io keeps both as pages in one file.
</details>

## Check yourself

<details markdown="1">
<summary>1. You move a block and its arrow stays behind. Why?</summary>

The end of the arrow is not attached. Drag it onto the block until the block lights up.
</details>

<details markdown="1">
<summary>2. Which jobs should you not do in draw.io?</summary>

draw.io is best for boxes and arrows that will change. Make graphs from data with a script instead, as in the [MATLAB lesson](/learning/tools/matlab/), so a new result needs only a new run. Draw circuits in your schematic editor, where the tool can check and simulate them.
</details>

<details markdown="1">
<summary>3. How many bits must <code>prod_q</code> have, and why?</summary>

Sixteen. The largest product of two 8-bit numbers is 255 × 255 = 65,025, and 16 bits can hold up to 65,535.
</details>

## Traps and the interview angle

- **Arrows without direction** force the reader to guess. Every line needs a head.
- **Too much detail.** A block diagram explains structure. It is not a schematic.
- **"Draw your project" in an interview:** start with inputs on the left and outputs on the right, then the two or three main blocks, then the widths. Talk while you draw, and finish with the slowest path and how you know.

## Using AI for this work

**Let AI list the blocks from your RTL; you draw, and check them against the code.**

- For your own public or practice code, ask: "List each register, its width, and what feeds it." Check that list against the file, then draw from it.
- AI can write a `.drawio` file or Mermaid text, which draw.io can import. The boxes are usually fine. Check the arrows, because that is where the mistakes hide.
- Don't upload a company block diagram. It can show as much as the code does.

## Key takeaways

- Boxes store, circles compute, arrows carry, numbers show the width.
- Attach your connectors and keep to the grid.
- Store the `.drawio` file with the RTL, and update both together.
- Check the finished diagram against the code, line by line.

## Sources

- draw.io documentation: [Export to PDF](https://www.drawio.com/docs/manual/export/export-to-pdf/) and [Mathematical typesetting](https://www.drawio.com/docs/manual/text/math-typesetting).
- The example files were opened and exported with draw.io desktop 26.0.9.
