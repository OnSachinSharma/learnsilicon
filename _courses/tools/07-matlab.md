---
title: "MATLAB: From Raw Curves to Real Numbers"
seo_title: "MATLAB for Circuit Data: Gain and Noise Margins"
course: tools
kind: lesson
lesson: 7
permalink: /learning/tools/matlab/
description: "Load simulated inverter curves, find the switching threshold, gain and noise margins, and save a clean figure. The same script runs in free GNU Octave."
objectives:
  - "Load a CSV file and pick out columns"
  - "Find a crossing point and a slope from data"
  - "Work out noise margins from a transfer curve"
  - "Save a figure at the exact size a paper needs"
---

## Why this matters on a real chip

A simulator or a lab instrument gives you a table of numbers. A designer needs answers: how strong is the gain, how much noise can this gate survive, does it meet the spec? MATLAB is widely used in colleges and labs for the step in between.

<div class="note" markdown="1">
**No licence?** GNU Octave is free and reads the same language ([octave.org](https://octave.org/)). We ran this lesson's script in Octave 8.4, and the numbers below come from that run. We have not run it in MATLAB itself. The only lines that differ are the ones that save the figure, and the script picks the right ones by itself.
</div>

**Before you start:** open MATLAB or Octave and make `tool-practice` the current folder, for example `cd ~/tool-practice`.

## The idea: work on whole columns at once

In most languages you write a loop to handle 181 points. In MATLAB you treat the column as one thing:

```matlab
x = [0 1 2 3];
y = x.^2              % 0 1 4 9      the dot means "each item by itself"
y(2)                  % 1            counting starts at 1, not 0
y(end)                % 9            the last item
data(:, 1)            % every row of column 1
```

Two small signs cause most beginner errors. `.*` and `.^` work item by item, while `*` and `^` do matrix maths. And a line without `;` at the end prints its result, which is useful for a check and annoying for 181 points.

## What we want to find

The file `data/inv_vtc.csv` holds the transfer curve of a CMOS inverter: input voltage in column 1, and the output for four PMOS widths in columns 2 to 5.

![Transfer curves of an inverter for PMOS widths of 1, 2, 3 and 5 micrometres, with the straight line where output equals input](/assets/tools/inv-vtc.svg)

From each curve we want:

- **V<sub>M</sub>**, the switching threshold: where the curve meets the grey line, output = input.
- **Peak gain**: the steepest slope.
- **Noise margins**: how much noise a 0 or a 1 can carry before the next gate misreads it. By the usual textbook rule, the limits V<sub>IL</sub> and V<sub>IH</sub> are the two points where the slope is −1.

## Worked example

Here is the calculation part of `solutions/inv_vtc.m`:

```matlab
data  = dlmread('data/inv_vtc.csv', ',', 1, 0);   % skip the header row
vin   = data(:, 1);
vout  = data(:, 2:end);
wp    = [1 2 3 5];                                % PMOS width in um

for k = 1:numel(wp)
    y     = vout(:, k);
    vm    = interp1(y - vin, vin, 0);             % where vout = vin
    gain  = gradient(y, vin);                     % slope of the curve
    steep = find(gain <= -1);                     % region with |gain| >= 1
    vil   = vin(steep(1));
    vih   = vin(steep(end));
    nml   = vil - y(steep(end));                  % NML = VIL - VOL
    nmh   = y(steep(1)) - vih;                    % NMH = VOH - VIH
    fprintf('Wp = %d um: VM = %.3f V, peak gain = %.1f, NML = %.2f V, NMH = %.2f V\n', ...
            wp(k), vm, min(gain), nml, nmh);
end
```

```text
Wp = 1 um: VM = 0.838 V, peak gain = -13.1, NML = 0.64 V, NMH = 0.81 V
Wp = 2 um: VM = 0.870 V, peak gain = -12.9, NML = 0.68 V, NMH = 0.76 V
Wp = 3 um: VM = 0.893 V, peak gain = -11.2, NML = 0.69 V, NMH = 0.73 V
Wp = 5 um: VM = 0.916 V, peak gain = -11.3, NML = 0.73 V, NMH = 0.70 V
```

1. `dlmread` loads the numbers and skips one header row. In new MATLAB versions, `readmatrix('data/inv_vtc.csv')` is the recommended way. We use `dlmread` because it also works in Octave.
2. `y - vin` falls all the way from +1.8 to −1.8. `interp1(y - vin, vin, 0)` asks: at which `vin` is this difference zero? It draws a straight line between the two nearest points, so the answer is finer than our 10 mV step.
3. `gradient` gives the slope at every point, and `find` returns the positions where the slope is −1 or steeper. The first and the last of them are V<sub>IL</sub> and V<sub>IH</sub>.

**What do the numbers say?** A wider PMOS moves V<sub>M</sub> towards 0.9 V, half the supply. The two noise margins come close to each other, too: from 0.64 and 0.81 V to 0.73 and 0.70 V. The V<sub>M</sub> values match the table in the [OCEAN lesson](/learning/tools/ocean/), which measured the same curves in another way. Two methods that agree are a good reason to trust both.

**What do they not say?** The curve is nearly vertical in the middle, and we have only one point every 10 mV. The peak gain is therefore rough, and the step from −12.9 to −11.2 may partly come from where the points happen to fall. If you need the gain, simulate again with 1 mV steps around V<sub>M</sub>. Never report more digits than your data can support.

## Save the figure properly

An IEEE column is 3.5 inches wide, and the text in a figure should be about 9 to 10 points at its final size ([IEEE](#sources)). So make the figure that size from the start:

```matlab
figure('Units', 'inches', 'Position', [1 1 3.5 2.6]);
% ... plot commands ...
set(gca, 'FontName', 'Helvetica', 'FontSize', 9);
exportgraphics(gcf, 'inv_vtc.pdf', 'ContentType', 'vector');
```

`'vector'` stores lines as lines, so they stay sharp at any zoom. A screenshot stores dots and turns blurry in print. We also gave every curve its own line style, because some readers print in black and white and some cannot tell red from green.

## Your turn

1. Change the script to print the supply current, or any other column you add to the CSV. Which lines change?
2. Why does the script use `min(gain)` for the peak, and not `max(gain)`?
3. Use `polyfit` on the points between `vin` = 0.80 and 0.88 V of the first curve. What slope do you get, and why is it smaller than 13.1?

<details markdown="1">
<summary>Show the answers</summary>

1. Only the column index, for example `data(:, 6)`, and the label in `fprintf`. This is the reason to give columns names such as `vin` at the top of the script.
2. An inverter's slope is negative. The steepest point is the most negative number, so it is the minimum.
3. `i = vin >= 0.799 & vin <= 0.881; p = polyfit(vin(i), vout(i,1), 1)`. The slope is `p(1)`, about −12.5. A straight line through several points gives the average slope of the region, and the average is always gentler than the steepest point.
</details>

## Check yourself

<details markdown="1">
<summary>1. You see "Nonconformant arguments" or "Incorrect dimensions for matrix multiplication". What is wrong?</summary>

You probably wrote `*` where you meant `.*`. Check the sizes with `size(a)` and `size(b)`.
</details>

<details markdown="1">
<summary>2. Why start a script from the raw CSV every time, instead of saving the workspace?</summary>

Anyone can then repeat your figure from the data and the script. A saved workspace does not show how the numbers were made.
</details>

## Traps and the interview angle

- **`interp1` needs x values that never repeat.** Flat parts of a curve break it. Our `y - vin` works because `vin` always moves.
- **Noisy lab data** makes `gradient` jump around. Smooth it or fit a curve first, and say in the caption that you did.
- **Interviewers ask** what a noise margin is. Say: the noise a valid 0 or 1 can carry before the next gate may read it wrongly. Then point to the two slope = −1 points on the curve.

## Using AI for this work

**Let AI write the plot commands; you decide what the plot must prove.**

- Good request: "Make this figure 3.5 inches wide, 9-point font, four line styles that work without colour."
- Ask it to find the error in a formula by giving one point you worked out by hand.
- If your data is unpublished, share only the column names and a few invented rows.

## Key takeaways

- Work on columns, and remember the dot in `.*` and `.^`.
- `interp1` finds crossings, `gradient` finds slopes, `find` finds where a condition holds.
- Export vector figures at their final size.
- State the step size, and don't trust digits it can't support.

## Sources

- MathWorks, [Save Figure at Specific Size and Resolution](https://www.mathworks.com/help/matlab/creating_plots/save-figure-at-specific-size-and-resolution.html) and [readmatrix](https://www.mathworks.com/help/matlab/ref/readmatrix.html).
- [GNU Octave documentation](https://docs.octave.org/latest/).
- IEEE Author Center, [Resolution and Size](https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/create-graphics-for-your-article/resolution-and-size/) and [Improve Your Graphics](https://conferences.ieeeauthorcenter.ieee.org/write-your-paper/improve-your-graphics/).
- J. M. Rabaey, A. Chandrakasan and B. Nikolić, *Digital Integrated Circuits*, 2nd edition, Prentice Hall, 2003, chapter 5 (noise margins).
- Curves simulated with ngspice 42 and the open [SKY130 device models](https://github.com/google/skywater-pdk-libs-sky130_fd_pr).
