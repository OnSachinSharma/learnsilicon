---
title: "SKILL: Make Virtuoso Do the Boring Work"
seo_title: "Cadence SKILL Scripting for Beginners"
course: tools
kind: lesson
lesson: 5
permalink: /learning/tools/skill/
description: "Start with SKILL, the scripting language inside Cadence Virtuoso. Count the devices in a schematic, draw a row of shapes in a layout, and learn to explore the design database."
objectives:
  - "Type and load SKILL in the Virtuoso command window"
  - "Read a design with the ~> arrow"
  - "Write a procedure that counts the cells in a schematic"
  - "Draw repeated layout shapes with a loop"
---

## Why this matters on a real chip

Your manager asks for the same change on 200 transistors. You can click 200 times and hope you missed none. Or you can write ten lines of SKILL, check them on two transistors, and run them on all 200.

SKILL is the scripting language of Cadence Virtuoso. Many Virtuoso menu clicks run a SKILL function behind the scenes, so what you do by hand can usually be done by a script. Analog layout teams also use it to write **PCells**, layouts that redraw themselves when you change a width or a length.

<div class="note" markdown="1">
**How this lesson was checked.** You need a licensed Virtuoso, usually through your college or company. We don't have one, so we checked the two scripts against public teaching material and ran their logic on a small stand-in we wrote. Try them first on a scratch cell, never on real work. If something behaves differently in your version, [tell us](/contact/).
</div>

**Before you start:** you should know how to open a schematic in Virtuoso. The [Tcl](/learning/tools/tcl/) or [Python](/learning/tools/python/) lesson helps, because loops and procedures are explained there.

## First steps: the CIW

The small main window of Virtuoso is called the **CIW**, the Command Interpreter Window. Type at the bottom, press Enter, and the answer appears above.

```text
x = 5
x * 2 + 1                     => 11
lst = list(3 1 2)             => (3 1 2)
car(lst)                      => 3        the first item
nth(1 lst)                    => 1        counting starts at 0
printf("x is %d\n" x)
```

Three habits are different from other languages:

- **Inputs are separated by spaces**, not commas: `nth(1 lst)`.
- **No space before the bracket.** Write `car(lst)`, not `car (lst)`. SKILL comes from the Lisp family, where a bracket after a space starts a new list.
- **`nil` means false or empty, and `t` means true.** Anything that is not `nil` counts as true, even the number 0.

Save longer code in a file that ends in `.il`, and load it in the CIW:

```text
load("cell_count.il")
```

## The idea: a design is a box of lists

An open schematic or layout is called a **cellview**. It holds lists: all placed cells, all shapes, all pins. The arrow `~>` opens the box and takes out one list.

![The open cellview cv leads to its instances, shapes and terminals through the arrow operator; each instance has a cellName and a name](/assets/tools/skill-database.svg)

Try it with a schematic open:

```text
cv = geGetEditCellView()      the cellview you are editing
cv~>cellName                  its name
length(cv~>instances)         how many cells are placed in it
car(cv~>instances)~>?         every name you can ask for
```

The last line is the most useful one in this lesson. `~>?` lists what an object knows about itself, and `~>??` also shows the values. When you don't know a property name, ask the object.

## Worked example 1: count the devices

A reviewer asks how many of each device you used. The idea in plain words: collect the different cell names, then count each one.

```lisp
; Count how many times each cell is used in the open schematic or layout.
; In the CIW:  load("cell_count.il")   then   lsCellCount()
procedure( lsCellCount( @optional (cv geGetEditCellView()) )
  let( (names count)
    unless( cv
      error("Open a schematic or layout first.\n")
    )
    foreach( inst cv~>instances
      unless( member(inst~>cellName names)
        names = cons(inst~>cellName names)
      )
    )
    foreach( name sort(names 'alphalessp)
      count = length( setof(i cv~>instances i~>cellName == name) )
      printf("%-12s %d\n" name count)
    )
    length(cv~>instances)
  )
)
```

Load it, open a schematic, and type `lsCellCount()`. For a schematic with three `nmos`, one `pmos` and one `cap`, it prints:

```text
cap          1
nmos         3
pmos         1
```

Read it slowly:

1. `procedure( lsCellCount( ... ) ... )` makes a new command. `@optional (cv geGetEditCellView())` means: if the caller gives no cellview, use the open one.
2. `let( (names count) ... )` makes `names` and `count` private to this procedure. Without it they would be shared with every other script in the session, and could break one of them.
3. `unless( cv error(...) )` stops with a clear message when nothing is open.
4. The first `foreach` builds the list of different names. `cons` adds an item to the front of a list.
5. `setof(i list test)` keeps only the items that pass the test. `length` counts them.

The `ls` in front of the name is our own prefix. Give your procedures a prefix too, so that they never replace a built-in one by accident.

## Worked example 2: draw an array of squares

Drawing contacts or dummy shapes by hand is slow, and the spacing is never exact. A double loop gets it right every time.

```lisp
; Draw a rows x cols array of squares in the open layout.
; layer is a layer-purpose pair from your own technology, for example
;   lsDrawArray( list("M1" "drawing") 2 4 0.2 0.3 )
procedure( lsDrawArray( layer rows cols size space )
  let( ((cv geGetEditCellView()) (pitch size + space) x y made)
    unless( cv
      error("Open a layout for editing first.\n")
    )
    made = 0
    for( r 0 rows-1
      for( c 0 cols-1
        x = c * pitch
        y = r * pitch
        dbCreateRect( cv layer list(x:y x+size:y+size) )
        made = made + 1
      )
    )
    printf("Drew %d shapes\n" made)
    made
  )
)
```

Open a **scratch** layout and call it with a layer from your own technology:

```text
lsDrawArray( list("M1" "drawing") 2 4 0.2 0.3 )
```

This asks for 2 rows and 4 columns of 0.2 µm squares with 0.3 µm between them. The first square runs from `0:0` to `0.2:0.2`, and the last from `1.5:0.5` to `1.7:0.7`. In SKILL, `x:y` is a point. `dbCreateRect` takes the cellview, the layer pair, and two opposite corners.

The layer name `"M1"` is only an example. Use the names in your own layer list, and take the size and space from your own design rules. Then run DRC. A script repeats a mistake as faithfully as it repeats a correct value.

## Your turn

1. Without a computer: what does `cv~>instances~>cellName` give you for the schematic above?
2. Write one line that counts only the `nmos` cells in `cv`.
3. In `lsDrawArray`, what is the total width of the array for 4 columns, size 0.2 and space 0.3? Write the formula too.

<details markdown="1">
<summary>Show the answers</summary>

1. A list with the cell name of every instance, for example `("nmos" "pmos" "nmos" "cap" "nmos")`. When the left side is a list, `~>` asks each item in turn.
2. `length( setof(i cv~>instances i~>cellName == "nmos") )`
3. `cols * size + (cols - 1) * space` = 4 × 0.2 + 3 × 0.3 = 1.7 µm. It matches the right edge of the last square.
</details>

<div class="try" markdown="1">
**Try it:** add a check to `lsDrawArray` that refuses a space smaller than a minimum you pass in. Use `when( space < minSpace error("Space is too small\n") )`.
</div>

## Check yourself

<details markdown="1">
<summary>1. Your script says a variable is unbound. What does that mean?</summary>

You used a name that has no value yet. Usually it is a spelling mistake, or a list you forgot to put in quotes: `(a b)` tries to run `a`, while `'(a b)` is just a list.
</details>

<details markdown="1">
<summary>2. What is the difference between <code>'(x 2)</code> and <code>list(x 2)</code>?</summary>

The quote keeps everything as typed, so the first item is the symbol `x`. `list` works out each item first, so with `x = 5` you get `(5 2)`.
</details>

<details markdown="1">
<summary>3. How do you make a script load every time Virtuoso starts?</summary>

Put its `load(...)` line in the `.cdsinit` file in the folder where you start Virtuoso.
</details>

## Traps and the interview angle

- **A script can change hundreds of objects in a second.** Work on a copy, and check two or three objects by hand before you save.
- **Changing a device property from a script may not run its callbacks,** the small functions that keep related values in step. A finger width can change while the total width stays old. Check the netlist afterwards.
- **Interviewers ask layout engineers:** "How would you automate a repeated layout task?" Name the task, the loop, and how you checked the result with DRC and LVS.

## Using AI for this work

**AI writes SKILL that looks right. Only Virtuoso can tell you if it is.**

Little SKILL code is public, so AI tools have seen less of it. In one 2026 study, scripts for circuit tools (SKILL, Tcl and Python) were right 76.5% of the time when the AI could run them and read the result, but only 19.7% when it could not ([Liu et al.](#sources)). You can copy that method by hand:

1. Ask for a script of ten lines, not a hundred.
2. Run it on a scratch cell and paste the exact error back.
3. Ask it to print what it would change before it changes anything.
4. Don't paste company code, PDK names or vendor manual pages into a public AI tool.

## Key takeaways

- `geGetEditCellView()` gives you the open design, `~>` looks inside it, and `~>?` shows what you can ask for.
- `foreach` visits every item, `setof` picks the ones you want.
- Use `let` for private variables and a prefix for your procedure names.
- Scratch cell first, then DRC and LVS.

## Sources

- P. Fischer, [SKILL lecture, VLSI Design course](https://sus.ziti.uni-heidelberg.de/Lehre/WS1920_VLSI/VLSI_Fischer_06_Skill.pptx.pdf), Heidelberg University, 2019.
- [Silicon-VLSI SKILL examples](https://github.com/silicon-vlsi/SKILL), public repository.
- Cadence, [The Cadence SKILL Language: Where Coding Blends with Chip Design](https://community.cadence.com/cadence_blogs_8/b/cic/posts/the-cadence-skill-language-where-coding-blends-with-chip-design), company blog.
- A. Beckett, [forum answer on geGetEditCellView and dbOpenCellViewByType](https://community.cadence.com/cadence_technology_forums/f/custom-ic-skill/43826/usage-of-commands-dbopencellviewbytype-and-deopencellview-and-difference-between-gegetwindowcellview-and-gegeteditcellview), Cadence Community.
- Y. Liu et al., [Run, Read Back, Refine: Observation Fidelity in Execution-Grounded EDA Agents](https://arxiv.org/abs/2611.19056), arXiv:2611.19056, 2026.

Cadence, Virtuoso, Spectre, SKILL and OCEAN are trademarks of Cadence Design Systems. LearnSilicon is independent and not connected with Cadence.
