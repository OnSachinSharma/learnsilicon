---
title: "OCEAN: Run Fifty Simulations While You Sleep"
seo_title: "Cadence OCEAN Script for Beginners, with an Inverter"
course: tools
kind: lesson
lesson: 6
permalink: /learning/tools/ocean/
description: "Use an OCEAN script to sweep a transistor width, measure each result and write a CSV file. A free ngspice version of the same exercise is included."
objectives:
  - "Turn a simulation you set up by hand into a script"
  - "Loop over design values and measure each result"
  - "Write the results to a CSV file"
  - "Do the same sweep in free ngspice"
---

## Why this matters on a real chip

A circuit must work for every process corner, supply and temperature. Three corners, three supplies and three temperatures already make 27 simulations. Add a few transistor sizes and it is hundreds.

Clicking through hundreds of simulations is slow, and nobody can repeat it exactly. OCEAN lets you write the whole job in a text file. You run it at night and read a table in the morning.

OCEAN is a set of simulation commands built on SKILL, so everything from the [SKILL lesson](/learning/tools/skill/) works here too.

<div class="note" markdown="1">
**How this lesson was checked.** OCEAN needs a licensed Cadence setup. We don't have one, so we checked the commands against public university scripts and tested the script's logic on a small stand-in. The numbers in the results table are real: we simulated the inverter in ngspice with the open SKY130 models. The free ngspice exercise below was run exactly as shown.
</div>

## The idea: do it once by hand, then let the script repeat it

![Flow chart: set up, choose the analysis, set one value, run, measure, write one line, and loop back while there are more widths, then close the file](/assets/tools/ocean-loop.svg)

You don't start from an empty file. Set up the simulation once in the Virtuoso analog window (ADE), check that it works, and choose **Session → Save Ocean Script**. The menu can sit in a slightly different place in your version. You get a script with the right paths and models for your project. Then you add a loop.

## Worked example: how does PMOS width move the switching threshold?

The switching threshold V<sub>M</sub> of an inverter is the input voltage where the output equals the input. A wider PMOS pulls up harder, so V<sub>M</sub> rises. We want to know by how much, for widths of 1, 2, 3 and 5 µm.

In the schematic, the PMOS width is a design variable called `WP`, the supply is `VDD`, and the input source is swept through a variable called `VIN`.

```lisp
; Sweep the inverter input for four PMOS widths and write one CSV row per width.
; Change the two paths and the model line to match your own setup, then run:
;   ocean -nograph < inv_vtc.ocn
simulator( 'spectre )
design( "./netlist/netlist" )
resultsDir( "./results" )
modelFile( '("./models/my_models.scs" "tt") )
temp( 27 )
desVar( "VDD" 1.8 )
analysis( 'dc ?param "VIN" ?start "0" ?stop "1.8" ?step "0.01" )

out = outfile( "./vm.csv" "w" )
fprintf( out "wp_um,vm\n" )
foreach( wp '(1 2 3 5)
  desVar( "WP" wp*1e-6 )
  run()
  selectResult( 'dc )
  vm = cross( v("/out") - v("/in") 0 1 'falling )
  fprintf( out "%d,%.4f\n" wp vm )
)
close( out )
exit()
```

Line by line:

1. `simulator`, `design`, `resultsDir` and `modelFile` say which simulator, which netlist, where to put results, and which models. Copy these from your saved script.
2. `desVar( "VDD" 1.8 )` gives a design variable its value.
3. `analysis( 'dc ... )` sweeps `VIN` from 0 to 1.8 V in 10 mV steps. A name with `?` in front, such as `?start`, is a named input.
4. Inside `foreach`, `desVar` changes the width and `run()` starts the simulator and waits.
5. `selectResult( 'dc )` picks the DC results.
6. `cross( wave 0 1 'falling )` finds where a curve crosses 0 for the first time while falling. Our curve is output minus input, which is exactly zero at V<sub>M</sub>.
7. `fprintf` writes one line into the file. This happens inside the loop, so a crash at the third width still leaves you the first two results.

Run it without opening any window:

```bash
ocean -nograph < inv_vtc.ocn
```

### What you should see

We simulated the same inverter (NMOS 1 µm, all lengths 0.15 µm, 1.8 V, 27 °C, typical corner) in the open SKY130 process:

| PMOS width | V<sub>M</sub> |
|---|---|
| 1 µm | 0.838 V |
| 2 µm | 0.870 V |
| 3 µm | 0.893 V |
| 5 µm | 0.916 V |

Your process will give other numbers, but the pattern should be the same: V<sub>M</sub> goes up, and by less and less. Making the PMOS five times wider moved V<sub>M</sub> by only 78 mV. If your table does not rise, look for a mistake before you trust it. The free [CMOS inverter guide](/learning/guides/cmos-inverter/) explains the reason.

## Try it free with ngspice

No Virtuoso? The same loop works in ngspice (`sudo apt install ngspice`). The practice pack has `spice/inv_vtc.cir`, with simple textbook transistor models. This is its loop:

```text
foreach wp 1u 2u 3u 5u
  alter @mp[w] = $wp
  dc VIN 0 1.8 0.01
  meas dc vm WHEN v(out)=v(in)
end
```

Set, run, measure, repeat: the same steps in another accent. Run it with `ngspice -b spice/inv_vtc.cir` and look for the four `vm` lines: 0.778, 0.851, 0.896 and 0.952 V. They differ from the SKY130 table because these are simple models, not a real process. The pattern is the same.

## Your turn

1. Change the OCEAN script to sweep temperature (−40, 27 and 125 °C) at a fixed width of 2 µm. Which lines change?
2. You also want the 27 combinations of 3 widths, 3 supplies and 3 temperatures. How do the loops look, and what must each CSV line contain?
3. In the ngspice file, add widths until V<sub>M</sub> passes 1.0 V. Is that a good way to design an inverter?

<details markdown="1">
<summary>Show the answers</summary>

1. The loop becomes `foreach( tc '(-40 27 125)`, with `temp( tc )` inside it. `desVar( "WP" 2e-6 )` moves above the loop. The CSV header and the `fprintf` line should say temperature, not width.
2. Three `foreach` loops, one inside the other, with `run()` in the innermost one. Each line needs all three settings and the result, for example `wp,vdd,temp,vm`. A result without its settings is useless next week. For sweeps this size, OCEAN also has `paramAnalysis` with `paramRun()`, which does the loops for you.
3. With these simple models, 8 µm is enough: it gives 1.002 V. But the PMOS is then 8 times the NMOS, which costs area and input capacitance. You would do it only if a special threshold is worth that price.
</details>

## Check yourself

<details markdown="1">
<summary>1. Why save the script from ADE instead of writing the first lines yourself?</summary>

The paths, model files and options are long and specific to your setup. The saved script has them right, because you just ran it by hand.
</details>

<details markdown="1">
<summary>2. All four widths give exactly the same V<sub>M</sub>. What is the likely cause?</summary>

The design variable is not connected to the device. Perhaps the PMOS width in the schematic is a fixed number instead of `WP`, or the netlist is old. Netlist again and check that `WP` appears in it.
</details>

<details markdown="1">
<summary>3. What happens if <code>cross</code> finds no crossing?</summary>

It returns `nil`, and `fprintf` with `%f` then fails. In a long run, test first: `if( vm then ... else ... )`, and write a clear word such as `none` in the file.
</details>

## Traps and the interview angle

- **Old results look like new ones.** If a run fails, the previous data may still be in the results folder. Use a new folder for each big run, and check the simulator log.
- **Measure once by eye.** Before you trust 200 numbers, open one waveform and check that `cross` picked the point you meant.
- **Interviewers ask analog candidates:** "How do you check a design over corners?" Describe the loop, the measurement and the pass limit, then say how you look at the worst case by hand.

## Using AI for this work

**Let AI write the loop. Take the setup lines from your own saved script.**

- Give the AI your plan in words: what changes, what you measure, what one CSV line contains.
- Remove paths, model names and company cell names before you paste anything.
- Ask for a short list of physical checks, for example "V<sub>M</sub> must rise with PMOS width". Then check the table against it.

## Key takeaways

- Set up once by hand, save the script, add a loop.
- Every loop does the same thing: set, run, measure, write.
- Save the settings next to each result.
- Know the expected direction before you look at the numbers.

**Next:** the [MATLAB lesson](/learning/tools/matlab/) turns the full curves into gain and noise margins.

## Sources

- E. Brunvand, [OCEAN script for cell characterisation](https://users.cs.utah.edu/~elb/cadbook/Chapters/AppendixB/test.ocn.txt), University of Utah.
- M. Rahimi, [OCEAN introduction (PDF)](https://www1.eleceng.adelaide.edu.au/personal/dabbott/wiki/images/8/8c/OCEAN_Mostafa_Rahimi_Adelaide.pdf), University of Adelaide.
- A. Beckett, [forum answer on parametric simulations in OCEAN](https://community.cadence.com/cadence_technology_forums/f/custom-ic-skill/15854/question-regarding-running-parametric-simulations-using-ocean), Cadence Community.
- [ngspice manual](https://ngspice.sourceforge.io/docs.html); simulations run with ngspice 42 and the open [SKY130 device models](https://github.com/google/skywater-pdk-libs-sky130_fd_pr).

Cadence, Virtuoso, Spectre, SKILL and OCEAN are trademarks of Cadence Design Systems. LearnSilicon is independent and not connected with Cadence.
