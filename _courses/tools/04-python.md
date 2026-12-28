---
title: "Python: Compare Two Runs in One Second"
seo_title: "Python for VLSI: Parse and Compare Timing Reports"
course: tools
kind: lesson
lesson: 4
permalink: /learning/tools/python/
description: "Write a small Python script that reads two timing reports, says what got better, and stops the flow if timing still fails. No earlier Python needed."
objectives:
  - "Read a text report line by line"
  - "Pick out names and numbers with a pattern"
  - "Store results in a dictionary and compare two runs"
  - "Return pass or fail so other tools can use it"
---

## Why this matters on a real chip

You changed the design. Is it better? Two reports of about 2000 lines each hold the answer, and you will ask the same question again tomorrow, and after every change until the chip is done.

Linux commands are perfect for one quick question. When you ask the same question every day, write a small Python script.

**Before you start:** do the [Linux lesson](/learning/tools/linux/). You need Python 3.8 or newer; type `python3 --version` to check. We use only what comes with Python.

## The idea: read, store, summarise, decide

![Two report files go into two dictionaries of endpoint and slack; the script compares them and exits with 0 if timing is met or 1 if it still fails](/assets/tools/python-flow.svg)

Four Python pieces are enough.

**A dictionary** stores pairs. Here the name of a register leads to its slack:

```python
slacks = {"acc_reg_15_": -0.142, "acc_reg_18_": -0.138}
print(slacks["acc_reg_15_"])        # -0.142
print(min(slacks.values()))         # -0.142, the worst one
```

**A loop** goes through items one by one, and a short form of it builds a new list:

```python
failing = [s for s in slacks.values() if s < 0]
print(len(failing), sum(failing))   # 2 -0.28
```

**A pattern** (called a regular expression) finds text of a certain shape:

```python
import re
line = "           -0.142   slack (VIOLATED)"
m = re.search(r"(-?\d+\.\d+)\s+slack \(", line)
print(float(m.group(1)))            # -0.142
```

Read the pattern from left to right: maybe a minus sign (`-?`), digits (`\d+`), a dot (`\.`), digits, some spaces (`\s+`), then the word `slack (`. The brackets `( )` mark the part we want to keep. If nothing matches, `m` is `None`.

**A function** (`def`) gives a name to a piece of work, so you can use it for both reports.

## Worked example: compare run 1 and run 2

```python
"""Compare two timing reports.

usage: python3 compare_runs.py reports/timing_run1.rpt reports/timing_run2.rpt
"""
import re
import sys
from pathlib import Path

ENDPOINT = re.compile(r"^Endpoint: (\S+)")
SLACK = re.compile(r"(-?\d+\.\d+)\s+slack \(")


def read_slacks(path):
    """Return {endpoint: worst slack in ns} for one report."""
    slacks = {}
    endpoint = None
    for line in Path(path).read_text().splitlines():
        if m := ENDPOINT.match(line):
            endpoint = m.group(1)
        elif m := SLACK.search(line):
            value = float(m.group(1))
            slacks[endpoint] = min(value, slacks.get(endpoint, value))
    if not slacks:
        raise ValueError(f"no slack lines found in {path}")
    return slacks


def summary(slacks):
    bad = [s for s in slacks.values() if s < 0]
    return {"paths": len(slacks), "failing": len(bad),
            "wns": min(slacks.values()), "tns": sum(bad)}


def main(old_path, new_path):
    old, new = read_slacks(old_path), read_slacks(new_path)
    for name, slacks in (("old", old), ("new", new)):
        s = summary(slacks)
        print(f"{name}: {s['paths']} paths, {s['failing']} failing, "
              f"worst {s['wns']:.3f} ns, total {s['tns']:.3f} ns")
    changed = {e: new[e] - old[e] for e in old.keys() & new.keys()}
    for e in sorted(changed, key=changed.get, reverse=True)[:3]:
        print(f"  {e:<14} {old[e]:7.3f} -> {new[e]:7.3f}  ({changed[e]:+.3f})")
    return 1 if summary(new)["failing"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
```

Run it:

```bash
python3 solutions/compare_runs.py reports/timing_run1.rpt reports/timing_run2.rpt
```

```text
old: 57 paths, 6 failing, worst -0.142 ns, total -0.580 ns
new: 74 paths, 0 failing, worst 0.036 ns, total 0.000 ns
  acc_reg_6_       0.336 ->   1.676  (+1.340)
  acc_reg_18_     -0.138 ->   1.166  (+1.304)
  acc_reg_9_       0.133 ->   1.424  (+1.291)
```

What the script does, step by step:

1. `read_slacks` remembers the last `Endpoint` name and stores the slack that follows it. If a register appears twice, it keeps the worse value.
2. If it finds no slack at all, it stops with an error. An empty report must never look like a pass.
3. `summary` works out the number of paths, the failures, the worst and the total.
4. `old.keys() & new.keys()` keeps only registers that are in both runs. The second version has new registers, so not every name exists in both.
5. `return 1` or `return 0` becomes the exit code.

**Now think like an engineer.** Timing is met, but by only 0.036 ns, which is about 1% of the clock period. These reports come from synthesis, before real wires exist, so this margin will probably vanish in layout. The script says "pass". You should say "not yet safe". And where is the new worst path? Exercise 2 finds it.

## Why the exit code matters

Every Linux program ends with a hidden number. Zero means success. Anything else means failure. Other programs read it:

```bash
python3 solutions/compare_runs.py old.rpt new.rpt && ./start_layout.sh
```

`&&` runs the second command only if the first one succeeded. Layout never starts on a design that fails timing.

## Your turn

1. Make the script write a file `slacks.csv` with the columns `endpoint,old,new`, so you can open it in a spreadsheet.
2. Find the worst endpoint of run 2. What does its name tell you about the next thing to fix?
3. Add a safety margin: the script should also fail when the worst slack is below 0.1 ns.

<details markdown="1">
<summary>Show the answers</summary>

1. Add `import csv`, and inside `main`:

```python
with open("slacks.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["endpoint", "old", "new"])
    for e in sorted(old.keys() & new.keys()):
        writer.writerow([e, old[e], new[e]])
```

2. `min(new, key=new.get)` gives `prod_q_reg_15_`, with 0.036 ns. It is the register right after the multiplier. The adder is no longer the problem; the multiplier alone now nearly fills the clock period. To go faster, the multiplier itself must be split.
3. Replace the last line of `main` with `return 1 if summary(new)["wns"] < 0.1 else 0`. Run 2 now fails, which is the more honest answer.
</details>

<div class="try" markdown="1">
**Try it:** run the script with the two reports in the opposite order, then type `echo $?` straight after. You should see 1, because the "new" report is now the one that fails.
</div>

## Check yourself

<details markdown="1">
<summary>1. Why the letter <code>r</code> before the pattern, as in <code>r"\d+"</code>?</summary>

It tells Python to leave the backslashes alone, so the pattern reaches `re` exactly as you typed it.
</details>

<details markdown="1">
<summary>2. When is <code>awk</code> better than Python?</summary>

For one quick question that you will not ask again. When the task has several steps, needs a test, or will be used by others, choose Python.
</details>

<details markdown="1">
<summary>3. What does <code>if __name__ == "__main__":</code> do?</summary>

The lines under it run only when you start the file directly. Another script can then `import` your `read_slacks` function without running everything.
</details>

## Traps and the interview angle

- **A new tool version can change the report format.** Your pattern then finds nothing. The "no slack lines found" check turns that silent mistake into a loud one.
- **Don't compare decimals with `==`.** In Python, `0.1 + 0.2 == 0.3` is `False`. Compare with a small tolerance.
- **Huge files:** `read_text()` loads the whole file into memory. For files of many gigabytes, use `for line in open(path):`.
- **A common interview task:** "Parse this log and count errors by type." Use a dictionary, or `collections.Counter`.

## Using AI for this work

**Let AI write the parser; give it a report whose answer you already know.**

- Paste a short, made-up piece of a report with one passing and one failing path, and ask for a function that returns a dictionary.
- Ask it for tests too: an empty file, a report with no failures, a path that appears twice.
- Check the result against `grep -c`. Two different methods that agree are worth more than one clever script.

## Key takeaways

- Pattern, dictionary, function: these three handle most report work.
- Treat an empty result as an error.
- Return an exit code, so your check can stop the flow by itself.
- A script tells you the numbers. The margin that is safe is your decision.

## Sources

- Python Software Foundation, [The Python Tutorial](https://docs.python.org/3/tutorial/), [re](https://docs.python.org/3/library/re.html) and [pathlib](https://docs.python.org/3/library/pathlib.html).
- Reports made with [Yosys](https://yosyshq.net/yosys/) and [OpenSTA](https://github.com/The-OpenROAD-Project/OpenSTA) in the open SKY130 library.
- Script run with Python 3.13.
