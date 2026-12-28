---
title: "Origin: Graphs That Match, Every Time"
seo_title: "OriginLab Tutorial: Import, Plot, Template and Export"
course: tools
kind: lesson
lesson: 8
permalink: /learning/tools/origin/
description: "Import a CSV file into Origin, make a clean graph at journal size, save it as a template, and export it for a paper. Includes a short LabTalk script."
objectives:
  - "Import data and set which column is X and which is Y"
  - "Make one graph that is ready for a paper"
  - "Save its style as a template and use it again"
  - "Export at the right size, by menu and by script"
---

## Why this matters for your work

Research labs often use Origin because you can build a good graph by clicking, without writing code. The real benefit comes later. A thesis may have forty graphs, and they should all look like one person made them. Origin's templates do that for you.

<div class="note" markdown="1">
**How this lesson was checked.** Origin is paid Windows software. We don't have a licence, so we checked the steps and the script against OriginLab's public documentation instead of running them. Menu names can move a little between versions. OriginLab offers a [21-day trial](https://www.originlab.com/eval), and at times a free six-month [Learning Edition](https://www.originlab.com/learningedition.aspx) for students with a university email. Ask your college too, since many have a shared licence.
</div>

**Before you start:** have `data/inv_vtc.csv` from the [practice pack](/assets/tools/tool-practice.zip) ready.

## The idea: four stages

![Worksheet, graph, page size, export; a saved template keeps the fonts and line widths for the next figure](/assets/tools/origin-flow.svg)

The data lives in a **worksheet**. The **graph** is a window that draws from it, so if you correct a number, the graph follows. The **page** decides the real printed size. **Export** makes the file for your paper.

## Worked example: the inverter curves

**Step 1. Import.** Drag `inv_vtc.csv` onto an empty workbook. You get five columns.

**Step 2. Check the columns.** The first column should be marked X and the others Y. If not, right-click the column heading and choose **Set As**. Fill in the Long Name, Units and Comments rows at the top: `V\-(IN)` with unit V, and the PMOS widths as comments. Origin builds axis titles and legends from these rows, so two minutes here saves you typing later. In Origin, `\-( )` makes a subscript and `\+( )` a superscript.

**Step 3. Plot.** Select all the columns, then choose **Plot → Line**.

**Step 4. Set the real size first.** One journal column is 3.5 inches wide. Set the page or layer to that width before you touch the fonts. If you style a large graph and shrink it at the end, the text shrinks with it and nobody can read it.

**Step 5. Clean it.** Double-click the part you want to change.

| Part | A good choice |
|---|---|
| Axis range | 0 to 1.8 V on both axes, with no empty space |
| Text | One font (Arial or Helvetica), 9 to 10 pt at final size |
| Curves | 1 to 1.5 pt wide, each with its own line style |
| Legend | Inside the empty area, no thick frame |
| Grid and background | None, unless readers must take values off the graph |

**Step 6. Save the template.** With the graph active, choose **File → Save Template As** and name it, for example, `column_width`. Next time, select the new data and pick your template under **Plot → My Templates**. The fonts, sizes and lines are already right.

**Step 7. Export.** Choose **File → Export Graphs → Open Dialog**, pick PDF or EPS, and set the width under **Image Size**. Use TIFF or PNG only when the journal wants pixels: IEEE asks for more than 600 dpi for black-and-white line art and more than 300 dpi for colour and grey images.

## The same thing as a script

Origin has its own small language, **LabTalk**. Open **Window → Script Window**, change the two paths to your own, paste this, select all of it, and press Enter:

```text
newbook;
impASC fname:="C:\tool-practice\data\inv_vtc.csv";
plotxy iy:=(1,2:5) plot:=200;
layer.x.from = 0;  layer.x.to = 1.8;
layer.y.from = 0;  layer.y.to = 1.8;
label -xb V\-(IN) (V);
label -yl V\-(OUT) (V);
expGraph type:=pdf path:="C:\tool-practice" filename:="inv_vtc" tr1.unit:=0 tr1.width:=3.5;
```

- `iy:=(1,2:5)` means column 1 is X, and columns 2 to 5 are Y.
- `plot:=200` is a line. 201 is scatter, and 202 is line with symbols.
- `-xb` is the title of the bottom axis, `-yl` of the left axis.
- `tr1.unit:=0` means inches, so the exported width is 3.5 inches.

With ten data files, a script like this saves an afternoon.

## Your turn

1. Open the same data in the template you saved and add the straight line V<sub>OUT</sub> = V<sub>IN</sub>. How do you get the data for it?
2. Your co-author says: "In my black-and-white print, I can't tell curves 2 and 3 apart." What do you change?
3. A reviewer asks for the threshold value of each curve. Should you read it off the graph?

<details markdown="1">
<summary>Show the answers</summary>

1. Add a new Y column, right-click it, choose **Set Column Values**, and enter `col(1)`. Then drag the column into the graph.
2. Change the line style (dash, dot) or add symbols at every tenth point, or write a label next to each curve. Colour alone is not enough.
3. No. Read it from the data, where V<sub>OUT</sub> crosses V<sub>IN</sub>. The [MATLAB lesson](/learning/tools/matlab/) finds 0.838, 0.870, 0.893 and 0.916 V. A graph is for the shape, and data is for the value.
</details>

## Check yourself

<details markdown="1">
<summary>1. You fixed a wrong number in the worksheet. Must you plot again?</summary>

No. The graph is linked to the worksheet and updates by itself. If it does not, check that you edited the sheet the graph really uses.
</details>

<details markdown="1">
<summary>2. When should you fit a line or a curve to your points?</summary>

When you have a physical reason for its shape, for example a straight line of ln(I<sub>D</sub>) against V<sub>GS</sub> below threshold. Give the fitted value with its error. A curve that merely looks smooth proves nothing.
</details>

<details markdown="1">
<summary>3. Your file opens on a friend's computer with strange fonts. What went wrong?</summary>

The fonts were not stored in the file. Use a common font and export a PDF with the fonts embedded.
</details>

## Traps

- **Don't paste a graph into Word as a picture and then stretch it.** Export at the right size and insert it at 100%.
- **Don't smooth data without saying so.** Smoothing can hide a real effect. Show the raw points, and name the method in the caption.
- **Say it when an axis does not start at zero,** if readers will compare heights. A cut axis makes a small change look large.
- **Keep the project file and the raw CSV together.** Reviewers often ask for changes months later.

## Using AI for this work

**Ask AI to review the figure like a strict referee, then fix it yourself.**

- Show it an exported figure that is not confidential and ask: "What is unreadable at 3.5 inches wide?"
- Ask for a LabTalk loop over your files, and compare each command with OriginLab's documentation. AI tools often mix up LabTalk and Origin C, which are two different languages.
- Never let AI redraw your data as an image. A figure must come from the numbers.

## Key takeaways

- Fill in names and units first, and set the real size before the fonts.
- Style one graph well, save it as a template, and use it for all the others.
- Export vector PDF or EPS, and keep the raw data beside it.

## Sources

- OriginLab documentation: [Creating Graphs](https://docs.originlab.com/labtalk/guide/creating-graphs/), [Exporting Graphs](https://docs.originlab.com/labtalk/guide/exporting-graphs/), [Label command](https://docs.originlab.com/labtalk/ref/label-cmd/), [Escape Sequences](https://docs.originlab.com/origin-help/escape-sequences/), [Graph Template Basics](https://docs.originlab.com/origin-help/graph-template-basics/) and [Exporting Graphs tutorial](https://docs.originlab.com/tutorials/expgraphs/).
- IEEE Author Center, [Resolution and Size](https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/create-graphics-for-your-article/resolution-and-size/) and [Improve Your Graphics](https://conferences.ieeeauthorcenter.ieee.org/write-your-paper/improve-your-graphics/).

Origin and LabTalk are products of OriginLab Corporation. LearnSilicon is independent and not connected with OriginLab.
