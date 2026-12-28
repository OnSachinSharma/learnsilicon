---
title: "Linux: Find the Problem in a Long Log"
seo_title: "Linux Commands for VLSI Engineers, with Exercises"
course: tools
kind: lesson
lesson: 1
permalink: /learning/tools/linux/
description: "The few Linux commands chip engineers type all day, learned by finding real warnings and timing failures in a synthesis log and a timing report."
objectives:
  - "Move around a project and look inside big files"
  - "Search a log with grep, and join commands with a pipe"
  - "Pull numbers out of a report with awk"
  - "Start a long job that keeps running after you log out"
---

## Why this matters on a real chip

A chip tool runs for hours and leaves a log with thousands of lines. Somewhere in it is the one line that explains why your result is wrong. Nobody reads the whole file. You ask Linux to find the line for you.

Most chip tools run on Linux servers, so this is often the first skill a new engineer needs.

**Before you start:** unzip the [practice pack](/assets/tools/tool-practice.zip), open a terminal and go into the folder with `cd tool-practice`.

## The idea: small commands, joined together

Every Linux command does one small job. You get powerful results by joining them.

First, the commands to look around:

| Type this | It does this |
|---|---|
| `pwd` | shows which folder you are in |
| `ls -l` | lists files with their size and date |
| `cd reports` | goes into a folder; `cd ..` comes back out |
| `less logs/synth_run1.log` | opens a big file page by page; press `/` to search, `q` to quit |
| `tail -20 logs/synth_run1.log` | shows the last 20 lines, where most tools print their summary |
| `tail -f run.log` | keeps showing new lines while a tool is still running |
| `man grep` | opens the manual of any command |

Then the command you will use most, `grep`. It prints only the lines that contain your word:

```bash
grep "Chip area" logs/synth_run1.log
```

```text
   Chip area for module '\mac8': 4636.947200
```

Useful options: `-n` adds line numbers, `-c` counts the lines, `-i` ignores capital letters, and `-r` searches every file in a folder.

## Worked example 1: 234 warnings, or 3?

Ask how many warnings the synthesis run gave:

```bash
grep -c "^Warning:" logs/synth_run1.log
```

The answer is 234. (The `^` means "at the start of the line".) That looks frightening. But are they all different? Join four commands with the pipe sign `|`:

```bash
grep "^Warning:" logs/synth_run1.log | sort | uniq -c | sort -nr | less
```

![The log has 1008 lines, grep keeps 234 warnings, sort groups the same lines, uniq finds 26 different lines, and only 3 kinds are left to read](/assets/tools/linux-pipeline.svg)

1. `grep` keeps the 234 warning lines.
2. `sort` puts identical lines next to each other.
3. `uniq -c` squeezes identical neighbours into one line and writes the count in front. It only compares neighbours, which is why `sort` comes first.
4. `sort -nr` puts the biggest count on top.

Only 26 different lines remain. Read them and you will see they are one message about 26 cells, with 3 different expressions. It says that Yosys skipped some flip-flop types it could not understand, such as scan flip-flops. Our block does not need those cells, so the warning is safe here.

That last step is the real skill. The commands made the list short. **You** decide whether each message matters.

## Worked example 2: how bad is the timing?

A timing report ends each path with its **slack**. Slack is the time left over before the deadline. Negative slack means the signal arrives too late.

```bash
grep -c "slack (VIOLATED)" reports/timing_run1.rpt
```

Six paths fail. To add up numbers we need `awk`, which splits each line into columns called `$1`, `$2` and so on:

```bash
grep "slack (VIOLATED)" reports/timing_run1.rpt | awk '{ sum += $1 } END { print sum }'
```

It prints `-0.58`. For every line, `awk` adds column 1 to `sum`. After the last line (`END`), it prints the total. Engineers call this number **TNS**, total negative slack. The worst single value, here -0.142 ns, is **WNS**, worst negative slack.

## Keep a long job alive

If you start a tool and close your laptop, the tool may stop with it. Start it like this instead:

```bash
nohup ./run_synth.sh > run.log 2>&1 &
```

- `>` sends the output to a file, and `2>&1` sends the error messages to the same file.
- `nohup` tells the job to ignore the logout.
- `&` gives you the prompt back at once.

Then watch it with `tail -f run.log`. Many teams use `tmux` or a job queue for the same purpose, so ask what your group prefers.

## Your turn

1. Which cell does the design use most? Hint: the list is near the end of `logs/synth_run1.log`, and every cell name starts with `sky130_fd_sc_hd__`.
2. How much bigger did the block get in run 2? Search both logs with one command.
3. List only the names of the failing endpoints in run 1. Hint: `Endpoint` lines come in the same order as the slacks, worst first.

<details markdown="1">
<summary>Show the answers</summary>

1. `tail -60 logs/synth_run1.log | awk 'NF==2 {print $2, $1}' | sort -nr | head -3`. The top line is `206 sky130_fd_sc_hd__nand2_1`. `NF==2` keeps only lines with exactly two columns.
2. `grep "Chip area" logs/*.log`. The area goes from 4636.9 to 4931.0 µm², about 6.3% more.
3. `grep "^Endpoint" reports/timing_run1.rpt | head -6 | awk '{print $2}'`. You get `acc_reg_15_`, then 18, 19, 17, 14 and 13. All six are upper bits of the accumulator.
</details>

<div class="try" markdown="1">
**Go one step further:** write one `awk` command that prints the number of paths, the number of failing paths, WNS and TNS together. Compare yours with `solutions/wns_tns.awk`.
</div>

## Check yourself

<details markdown="1">
<summary>1. Why must <code>sort</code> come before <code>uniq</code>?</summary>

`uniq` only compares a line with the one just above it. Without `sort`, equal lines that are far apart are counted separately.
</details>

<details markdown="1">
<summary>2. What is the difference between <code>&gt;</code> and <code>&gt;&gt;</code>?</summary>

`>` replaces the file. `>>` adds to the end of it. Using `>` by mistake wipes your old log.
</details>

<details markdown="1">
<summary>3. Your setup file says <code>setenv PDK_ROOT /tools/pdk</code> and bash answers "command not found". Why?</summary>

`setenv` belongs to the C shell (`csh` or `tcsh`), which some chip teams use. In bash, write `export PDK_ROOT=/tools/pdk`. Type `echo $0` to see which shell you have.
</details>

<details markdown="1">
<summary>4. You typed <code>./run_synth.sh</code> and got "Permission denied". What now?</summary>

The file is not marked as a program. Run `chmod +x run_synth.sh` once, then try again.
</details>

## Traps and the interview angle

- **`rm` has no recycle bin.** `rm -r` on the wrong folder is gone for good. Run `ls` with the same pattern first, and look at what it lists.
- **Zero errors is not a pass.** If the tool crashed early, `grep -c Error` also gives 0. Check that the final summary line exists too.
- **A common interview task:** "Find the worst slack in this report with one command." One answer: `awk '/slack \(/ {print $1}' timing.rpt | sort -n | head -1`.

## Using AI for this work

**Let AI write the pipeline; you check it on ten lines you can count by hand.**

- Paste a few lines of the log and say exactly what you want out. `awk` and `sed` one-liners are a good use of AI.
- Ask it to explain each part. If you can't explain a command, don't run it on a shared server, above all one with `rm`, `sed -i` or `>`.
- Test on a small piece first: `head -200 big.log | your command`.
- Company logs hold design names and paths. Don't paste them into a public AI tool.

## Key takeaways

- `grep` finds lines, `sort | uniq -c` groups them, `awk` works on columns.
- The pipe `|` joins small commands into the exact tool you need.
- A count is not a judgement. Read each kind of warning once and decide.

## Sources

- [GNU grep manual](https://www.gnu.org/software/grep/manual/), [GNU coreutils manual](https://www.gnu.org/software/coreutils/manual/) (sort, uniq, tail, nohup) and [GNU awk manual](https://www.gnu.org/software/gawk/manual/), Free Software Foundation.
- Practice files made with [Yosys](https://yosyshq.net/yosys/) 0.33, [OpenSTA](https://github.com/The-OpenROAD-Project/OpenSTA) and the [SKY130](https://github.com/google/skywater-pdk) standard cells.
