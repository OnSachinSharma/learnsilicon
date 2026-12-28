---
title: "Git: Never Lose a Working Design"
seo_title: "Git for RTL and VLSI Engineers: a Beginner Lesson"
course: tools
kind: lesson
lesson: 2
permalink: /learning/tools/git/
description: "Save, compare, undo and merge versions of an RTL block with Git. You will fix a timing problem on a branch, break the design on purpose, and get it back."
objectives:
  - "Save versions of your RTL with add and commit"
  - "Try a risky change on a branch"
  - "Undo a bad change without losing history"
  - "Know which chip files do not belong in Git"
---

## Why this matters on a real chip

You have seen folders like this: `mac8_final.v`, `mac8_final2.v`, `mac8_final_really.v`. Which one passed simulation? Which one went to layout? If you can't answer, you can't trust the chip.

Git answers both questions. It keeps every version you save, who saved it, when, and why.

**Before you start:** do the [Linux lesson](/learning/tools/linux/). Install Git and Icarus Verilog (on Ubuntu or WSL: `sudo apt install git iverilog`).

## The idea: a chain of saved versions

A saved version is called a **commit**. Saving takes two steps:

1. `git add` chooses which changed files go into the next version.
2. `git commit` saves them, with a message that says why.

A **branch** is a side path for trying something. If it works, you **merge** it into the main path. If it fails, the main path never noticed.

![Git history: a first version with 6 failing paths, a branch that adds a register, a merge that is tagged, a tidy edit that breaks the block, and a revert that makes it work again](/assets/tools/git-history.svg)

We will now build exactly this picture.

## Worked example: fix the timing of mac8

**Step 1. Tell Git who you are.** You do this once per computer. The name and email are stored in every commit.

```bash
git config --global user.name  "Your Name"
git config --global user.email "you@example.com"
```

**Step 2. Start a project and save the first version.** Run this inside `tool-practice`:

```bash
mkdir ../mac && cp rtl/mac8.v rtl/tb_mac8.v ../mac && cd ../mac
printf '*.vcd\n*.log\nsim\nruns/\n' > .gitignore
git init -b main
git add .gitignore mac8.v tb_mac8.v
git commit -m "Add mac8 and its testbench"
```

`.gitignore` lists files Git should not track. Waveforms and logs are large, and a tool can make them again.

**Step 3. Test it.**

```bash
iverilog -o sim mac8.v tb_mac8.v && vvp sim
```

It prints `PASS: acc = 440`. Now run `git status`. It says there is nothing to commit, although the folder has two new files, `sim` and `mac8.vcd`. The ignore list is working.

**Step 4. Make the risky change on a branch.** Lesson 1 showed that six paths are too slow. The multiplier and the adder sit between the same two registers. The usual fix is to put a register between them.

```bash
git switch -c pipeline
cp ../tool-practice/rtl/mac8_pipe.v mac8.v
git diff
```

`git diff` shows what changed. Lines with `-` were removed and lines with `+` were added:

```diff
-      if (en_q) acc <= acc + a_q * b_q;
+      prod_q <= a_q * b_q; en_q2 <= en_q;
+      if (en_q2) acc <= acc + prod_q;
```

Read the diff before every commit. It is the cheapest review you will ever do.

**Step 5. Test, save and merge.**

```bash
iverilog -o sim mac8.v tb_mac8.v && vvp sim
git commit -am "Register the product to meet 3.3 ns"
git switch main
git merge --no-ff pipeline -m "Merge pipeline: timing met"
git tag -a timing-met -m "Worst slack 0.036 ns at 3.3 ns"
```

`-am` adds and commits every changed file that Git already tracks. The **tag** gives this version a name you can find next year. Teams tag the exact version they send for fabrication.

**Step 6. Break it, then undo it.** Open `mac8.v`, change `a_q * b_q` to `a_q + b_q`, and commit it with the message "Tidy multiplier". Run the test:

```text
ERROR: acc = 120, expected 440
```

Get the working version back:

```bash
git revert --no-edit HEAD
```

`HEAD` means "the newest commit". `git revert` makes a new commit that cancels it. The test passes again, and the history still shows honestly what happened. See it with:

```bash
git log --oneline --graph
```

## What belongs in Git?

| Yes | No |
|---|---|
| RTL and testbenches | Waveforms (`.vcd`, `.fsdb`) and simulation builds |
| Timing constraints (`.sdc`) | Logs and reports a tool can make again |
| Scripts and Makefiles | Large layout databases; many teams use a separate system for these |
| Notes and small drawings as text | PDK files, licence files, passwords |

The last row matters most. PDK files are usually covered by an agreement that you must not share them. Once pushed to a public site, even a deleted file stays in the history.

## Your turn

1. You edited `mac8.v` for an hour, you have not committed, and it is a mess. How do you go back to the last saved version of that file?
2. How do you see the file as it was at the tag `timing-met`, without changing anything?
3. The test fails today and it passed at the first commit. There are 30 commits in between. How can Git find the bad one quickly?

<details markdown="1">
<summary>Show the answers</summary>

1. `git restore mac8.v`. Careful: the unsaved edits are gone for good.
2. `git show timing-met:mac8.v`.
3. `git bisect`. You name one bad and one good commit, and Git tests the middle one, then the middle of what is left. Thirty commits need about five tests. With a script `check.sh` that returns 0 for pass and 1 for fail:

```bash
git bisect start HEAD <first-commit>
git bisect run ./check.sh
git bisect reset
```
</details>

<div class="try" markdown="1">
**Meet a conflict on purpose:** make a branch and change the first comment line of `mac8.v` there. Go back to `main`, change the same line in another way, and commit. Now merge the branch. Git stops and marks both versions with `<<<<<<<` and `>>>>>>>`. Edit the file so only the right line stays, then run `git add mac8.v` and `git commit`. After one safe conflict, the real ones feel ordinary.
</div>

## Check yourself

<details markdown="1">
<summary>1. What is the difference between <code>git commit</code> and <code>git push</code>?</summary>

`commit` saves on your own computer. `push` sends your commits to a shared server such as GitHub or GitLab. If your laptop dies before you push, the commits die with it.
</details>

<details markdown="1">
<summary>2. When should you use <code>revert</code>, and when <code>reset</code>?</summary>

`revert` adds a new commit that cancels an old one, so it is safe on shared branches. `reset` moves the branch back and can hide commits. Keep it for work you have not shared.
</details>

<details markdown="1">
<summary>3. Why is "Update files" a poor commit message?</summary>

The diff already shows that files changed. The message should give the reason: "Register the product to meet 3.3 ns".
</details>

## Traps and the interview angle

- **One commit, one idea.** If a commit fixes timing, renames signals and edits the testbench together, nobody can undo just one of them.
- **Git does not run your tests.** A clean merge only means the text did not clash. Simulate after every merge.
- **Interviewers ask:** "Two people changed the same file. What happens?" If they changed different parts, Git joins them. If they changed the same lines, Git stops and a person decides.

## Using AI for this work

**Let AI draft the commit message; you confirm it matches the diff.**

- Paste a diff and ask for a one-line message that gives the reason. Correct the reason if it guessed.
- Ask it to explain an error such as "detached HEAD" before you type a fix.
- Be careful with any suggestion that contains `--force`, `reset --hard` or `clean -fd`. These can delete work. Copy the folder first.

## Key takeaways

- Commit small, tested steps with a message that says why.
- Try risky ideas on a branch, and tag the versions that matter.
- `revert` undoes a mistake without hiding it.
- Keep waveforms, PDK files and passwords out.

## Sources

- S. Chacon and B. Straub, [Pro Git](https://git-scm.com/book/en/v2), 2nd edition: chapters 2 (Git Basics), 3 (Branching) and 7 (Git Tools).
- [Git reference manual](https://git-scm.com/docs): switch, restore, revert, bisect.
- Steps run with Git 2.43 and Icarus Verilog 12.
