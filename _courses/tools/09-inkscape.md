---
title: "Inkscape: Finish a Figure Like a Professional"
seo_title: "Inkscape for Research Papers: IEEE Figure Tutorial"
course: tools
kind: lesson
lesson: 9
permalink: /learning/tools/inkscape/
description: "Combine a circuit and a graph into one paper-ready figure with free Inkscape. Set the real size, align the panels, fix the fonts and export PDF or 600 dpi PNG."
objectives:
  - "Know when a figure should be vector and when pixels are fine"
  - "Combine two drawings into one aligned figure"
  - "Set the exact width a journal asks for"
  - "Export PDF and PNG by menu or by one command"
---

## Why this matters for your work

Reviewers look at the figures first. A blurry screenshot with tiny text makes good work look careless. Inkscape is a free drawing program that opens the output of almost every plotting tool, so it is a good last stop for every figure.

This is the kind of figure you will finish in this lesson:

![Finished two-panel figure: (a) a CMOS inverter schematic with transistor sizes, (b) its transfer curves for four PMOS widths](/assets/tools/inverter-figure.svg)

Panel (b) is the plot from the [MATLAB lesson](/learning/tools/matlab/). Panel (a) is a schematic drawn with a few straight lines.

**Before you start:** install Inkscape from [inkscape.org](https://inkscape.org/) and open `drawings/inverter_figure.svg` from the [practice pack](/assets/tools/tool-practice.zip). It is fully editable, so take it apart and see how it is made.

## The idea: lines or dots?

- A **vector** file (SVG, PDF, EPS) stores instructions: "a line from here to there, this thick". It is sharp at any size.
- A **pixel** file (PNG, TIFF, JPEG) stores coloured dots. Zoom in and you see the dots.

Use vector for graphs, circuits and block diagrams. Use pixels for photographs, such as a die photo or a microscope image. JPEG blurs the edges of thin lines and letters, so never save a graph as JPEG.

Putting a PNG inside a PDF does **not** make it vector. Zoom to 800% to find out: if the edges break into squares, it is pixels.

## Worked example: build the two-panel figure

**Step 1. Set the page to the final size.** Open **File → Document Properties** and set the width to 7.16 in. That is the full two-column width for IEEE; one column is 3.5 in. Now 100% on screen is what the reader gets.

**Step 2. Bring in the graph.** Use **File → Import** and choose a PDF or SVG of your plot. Don't import a screenshot.

**Step 3. Take it apart.** An imported plot is one group. Press **Shift+Ctrl+G** to ungroup, a few times if needed. Now you can click a single curve or label. To change something inside a group without breaking it, double-click it, or use Ctrl+click.

**Step 4. Scale it safely.** Hold **Ctrl** while you drag a corner, so the shape keeps its proportions. Look at the text size afterwards. If it is far from 9 or 10 pt, go back and export the plot again at the right size. That is better than stretching.

**Step 5. Align the panels.** Select both, open **Object → Align and Distribute** (Shift+Ctrl+A), and align their top edges. Your eye accepts 1 mm of error, but the printed page shows it.

**Step 6. Add the letters.** Press **T** for the text tool and type (a) and (b) in bold, 10 pt, at the top left of each panel.

**Step 7. Save two files.** Keep the **SVG** as your master copy, and export a **PDF** for the paper. You will edit the SVG again when the reviewers ask for changes. They will.

## Export with one command

Inkscape also works without its window. If you have twelve figures, this helps a lot:

```bash
inkscape inverter_figure.svg --export-type=pdf --export-filename=fig1.pdf
inkscape inverter_figure.svg --export-type=png --export-dpi=600 --export-filename=fig1.png
```

The PNG comes out 4296 pixels wide, which is 7.16 in × 600 dpi.

Check your fonts before you submit. A journal may reject a PDF whose fonts are not inside the file:

```bash
pdffonts fig1.pdf
```

Look at the column `emb`. Every row should say `yes`. Another way out is to turn all letters into shapes, so no font is needed:

```bash
inkscape inverter_figure.svg --export-text-to-path --export-type=pdf --export-filename=fig1.pdf
```

IEEE accepts both ways ([IEEE](#sources)). Do this only to the exported copy, because letters turned into shapes can no longer be edited as text.

## Your turn

1. Change the figure to fit **one** column (3.5 in). What must change besides the page width?
2. Your supervisor sends a plot as a PNG and wants it "in vector". What do you do?
3. Export all SVG files in a folder to PDF with one line of Linux.

<details markdown="1">
<summary>Show the answers</summary>

1. The layout. Side by side at half the width, 9 pt text becomes 4.5 pt, which nobody can read. Put (b) below (a) instead, and export the plot again at 3.5 in so its text stays at 9 pt.
2. Ask for the data or the original plot file, and plot it again. Automatic tracing guesses the lines, so it can change the data slightly.
3. `for f in *.svg; do inkscape "$f" --export-type=pdf; done`. Each PDF gets the name of its SVG.
</details>

<div class="try" markdown="1">
**Squint test:** print the figure at real size, or view it at 100%, and hold it at arm's length. If you can't tell the curves apart or read the axis numbers, your reader can't either.
</div>

## Check yourself

<details markdown="1">
<summary>1. Why not draw the graph itself in Inkscape?</summary>

A graph must come from data. In Inkscape you can move a curve by accident and nobody would know. Style the text and the layout, but leave the curves alone.
</details>

<details markdown="1">
<summary>2. Your lines are fine on screen but nearly vanish in print. Why?</summary>

They are too thin. Lines below about 0.5 pt are risky. Use around 1 pt for curves, and set it at the final size.
</details>

## Traps

- **Scaling may also scale line widths.** There is a button for this in the toolbar of the select tool. Decide which one you want before you resize.
- **Copying a figure from someone's paper needs permission,** even if you redraw it closely. Draw your own from your own understanding, and cite the source of the idea.
- **Too many colours.** Two or three are enough. Red with green is hard for many readers to tell apart.

## Using AI for this work

**AI can write SVG code for a simple drawing. You check every wire.**

SVG is plain text, so you can ask for "an SVG of a CMOS inverter, black lines, 9 pt labels" and open the result in Inkscape. Then check it as you would check a schematic: Is the PMOS on top? Is the bubble on the right device? Do lines that cross without a dot really not connect? AI drawings often look neat and contain a wrong connection. Don't use AI image generators for technical figures, and check the journal's own rule on AI-made images.

## Key takeaways

- Vector for lines, pixels for photographs.
- Set the final size first, and then the text.
- Keep the SVG as the master and send the PDF.
- Run `pdffonts` before you submit.

## Sources

- Inkscape project: [keyboard and mouse reference](https://inkscape.org/doc/keys.html) and [command line guide](https://wiki.inkscape.org/wiki/Using_the_Command_Line).
- IEEE Author Center, [Resolution and Size](https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/create-graphics-for-your-article/resolution-and-size/), [File Formatting](https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/create-graphics-for-your-article/file-formatting/) and [Improve Your Graphics](https://conferences.ieeeauthorcenter.ieee.org/write-your-paper/improve-your-graphics/).
- Commands run with Inkscape 1.2.2.
