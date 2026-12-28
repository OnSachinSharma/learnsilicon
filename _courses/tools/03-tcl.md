---
title: "Tcl: Talk to Every Chip Tool"
seo_title: "Tcl for VLSI: Beginner Lesson with a Timing Script"
course: tools
kind: lesson
lesson: 3
permalink: /learning/tools/tcl/
description: "Learn the small part of Tcl that chip tools need: brackets, lists, loops and procedures. Then write a script that reads a timing report and lists the failing registers."
objectives:
  - "Read any Tcl line using three simple rules"
  - "Use lists, loops and procedures"
  - "Write a script that lists failing endpoints from a timing report"
  - "Understand the Tcl inside an SDC file"
---

## Why this matters on a real chip

Open the synthesis, timing or place-and-route tool of almost any vendor and you find the same thing behind the menus: a Tcl prompt. AMD's Vivado manual calls Tcl "a standard language in the semiconductor industry" ([UG835](#sources)). Timing constraint files (SDC) are Tcl too.

So you learn Tcl once and use it in every tool. You also need only a small part of it.

**Before you start:** do the [Linux lesson](/learning/tools/linux/). Install Tcl (`sudo apt install tcl`) and type `tclsh` to get a `%` prompt.

## The idea: one kind of line, three kinds of brackets

Every Tcl line has the same shape: **command, then inputs, separated by spaces**. There is no `=` sign for storing a value. You write `set`:

```tcl
set period 3.3
puts "The clock period is $period ns"
```

Almost everything else is about three signs.

![Tcl reads the line set half, expr, period divided by 2: the dollar sign uses the value, square brackets run a command first, and braces leave the text alone](/assets/tools/tcl-reading.svg)

- `$period` means "put the value here".
- `[ ... ]` means "run this command first and put its answer here".
- `{ ... }` means "pass this on exactly as typed".

Arithmetic needs the command `expr`, and its formula goes in braces:

```tcl
set half [expr {$period / 2}]     ;# 1.65
puts [expr {7 / 2}]               ;# 3    whole numbers give a whole number
puts [expr {7 / 2.0}]             ;# 3.5
```

<div class="try" markdown="1">
**Predict first:** what does `puts "acc[3]"` print? Try it, then read on.
</div>

It gives an error: `invalid command name "3"`. Inside double quotes, `[3]` still means "run the command called 3". Bus names in chips are full of square brackets, so this catches everyone once. Write `{acc[3]}` with braces.

## Lists, loops and procedures

```tcl
set corners {slow typical fast}
puts [llength $corners]           ;# 3
puts [lindex $corners 0]          ;# slow   (counting starts at 0)
lappend corners cold              ;# adds one item, note: no $ before the name

foreach c $corners {
    puts "Run timing at the $c corner"
}

proc status {slack} {
    if {$slack < 0} { return "VIOLATED" }
    return "MET"
}
puts [status -0.142]              ;# VIOLATED
```

`proc` makes a new command. Keep the opening `{` on the same line, because a new line ends a Tcl command.

## Worked example: list the failing registers

In Lesson 1 you counted six failing paths. Now we want their names and slacks, worst first. In the report, each path has an `Endpoint:` line near the top and a `slack` line at the end:

```text
Endpoint: acc_reg_15_ (rising edge-triggered flip-flop clocked by clk)
...
           -0.142   slack (VIOLATED)
```

The plan: read line by line, remember the last endpoint, and store it when its slack appears.

```tcl
# usage: tclsh violations.tcl reports/timing_run1.rpt
proc read_slacks {path} {
    set fh [open $path r]
    set result {}
    set endpoint ""
    while {[gets $fh line] >= 0} {
        if {[regexp {^Endpoint: (\S+)} $line -> name]} {
            set endpoint $name
        } elseif {[regexp {(-?[0-9.]+)\s+slack \(} $line -> slack]} {
            lappend result [list $endpoint $slack]
        }
    }
    close $fh
    return $result
}

set paths [read_slacks [lindex $argv 0]]
set tns 0.0
set bad 0
foreach p [lsort -real -index 1 $paths] {
    lassign $p endpoint slack
    if {$slack < 0} {
        incr bad
        set tns [expr {$tns + $slack}]
        puts [format "%-16s %7.3f" $endpoint $slack]
    }
}
puts [format "%d of %d paths fail, TNS %.3f ns" $bad [llength $paths] $tns]
```

Run it:

```bash
tclsh solutions/violations.tcl reports/timing_run1.rpt
```

```text
acc_reg_15_       -0.142
acc_reg_18_       -0.138
acc_reg_19_       -0.124
acc_reg_17_       -0.079
acc_reg_14_       -0.055
acc_reg_13_       -0.042
6 of 57 paths fail, TNS -0.580 ns
```

Four lines deserve a second look:

1. `while {[gets $fh line] >= 0}` reads one line at a time into `line`. `gets` returns -1 at the end of the file.
2. `regexp {^Endpoint: (\S+)} $line -> name` searches for a pattern. The part in `( )` goes into `name`. The `->` is only a variable name, used by habit to hold the full match we don't need.
3. `lappend result [list $endpoint $slack]` stores a pair, so the name and its slack stay together.
4. `lsort -real -index 1` sorts the pairs by their second item, as decimal numbers. Plain `lsort` compares text, and as text "-0.042" comes before "-0.142".

## The same language inside a timing tool

A timing tool adds its own commands to Tcl. These are the constraints we used for `mac8`, and any SDC file looks like this:

```tcl
create_clock -name clk -period 3.3 [get_ports clk]
set_input_delay  0.5 -clock clk {en rst_n a[*] b[*]}
set_output_delay 0.5 -clock clk [all_outputs]
```

You can read it now. `[get_ports clk]` runs first and hands the clock port to `create_clock`. The braces protect the square brackets in `a[*]`.

Tools differ in one place. Commands such as `get_cells` often return a **collection**, which is the tool's own kind of list. Some tools need a special loop for it, such as `foreach_in_collection`. In OpenSTA, plain `foreach` worked for us. When a loop behaves oddly, check this first.

## Your turn

1. Write a procedure `period_to_mhz` that turns a period in ns into MHz. Test it with 3.3.
2. Why does `if {$slack < 0}{ puts bad }` fail?
3. Change the script to print the worst slack of each register bank (`acc`, `a_q`, `b_q`, `en_q`) instead of each path.

<details markdown="1">
<summary>Show the answers</summary>

1. `proc period_to_mhz {ns} { return [expr {1000.0 / $ns}] }`. For 3.3 ns it gives 303.03 MHz.
2. There is no space between `}` and `{`. Tcl separates words by spaces, so it sees one broken word. Tcl says `extra characters after close-brace`.
3. See `solutions/by_register.tcl`. It cuts the name at `_reg` and keeps the smallest slack in an array. For run 1 it gives `acc -0.142` and 2.695 for the other three. Only the accumulator is in trouble.
</details>

## Check yourself

<details markdown="1">
<summary>1. When do you write <code>slack</code> and when <code>$slack</code>?</summary>

Use `$slack` when you want its value. Use `slack` when a command changes the variable: `set slack 1`, `incr count`, `lappend list x`.
</details>

<details markdown="1">
<summary>2. Why put braces around the formula in <code>expr {$a / $b}</code>?</summary>

Without them, Tcl fills in the values once and `expr` then reads the result as a new formula. That is slower, and unsafe if a value contains brackets ([Tcl wiki](#sources)).
</details>

<details markdown="1">
<summary>3. What does <code>source setup.tcl</code> do?</summary>

It runs the file as if you had typed it at the prompt. Most flows are one main script that sources several smaller ones.
</details>

## Traps and the interview angle

- **A comment is a command.** `#` works only where a command could start. After code on the same line, write `;#`.
- **A pattern that matches nothing is silent.** If `get_ports` finds no port because of a spelling mistake, some tools only warn, and your constraint is not applied. Search the log for it.
- **Interviewers ask** for the difference between `" "` and `{ }`. Say: quotes allow `$` and `[ ]` to work, braces do not.

## Using AI for this work

**AI knows Tcl well, but it guesses tool commands. Run every one.**

In a 2026 test with 116 place-and-route tasks, the best general model wrote a script that ran without a syntax error on the first try only 31% of the time ([Xu et al.](#sources)). Plain Tcl is common on the internet, while tool commands are rare.

1. Ask AI for the plain Tcl: loops, `regexp`, formatting.
2. For tool commands, open the tool and use its own `help` or `man`, then give that text to the AI if your licence terms allow it.
3. Try the script on a small design first.

## Key takeaways

- Command first, then inputs. `$` uses a value, `[ ]` runs a command, `{ }` leaves text alone.
- Put `expr` formulas and bus names in braces.
- SDC is Tcl, so this lesson also lets you read constraint files.

## Sources

- AMD, [Vivado Tcl Command Reference Guide (UG835)](https://docs.amd.com/r/en-US/ug835-vivado-tcl-commands/Overview-of-Tcl-Capabilities-in-Vivado), overview of Tcl.
- Tcl community, [Brace your expr-essions](https://wiki.tcl-lang.org/page/Brace+your+expr-essions).
- N. Xu et al., [iScript: A Domain-Adapted Large Language Model and Benchmark for Physical Design Tcl Script Generation](https://arxiv.org/abs/2603.04476), arXiv:2603.04476, 2026.
- Scripts run with Tcl 8.6; reports made with [OpenSTA](https://github.com/The-OpenROAD-Project/OpenSTA).
