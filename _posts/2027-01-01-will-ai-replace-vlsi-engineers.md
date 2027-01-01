---
title: "Will AI Replace VLSI Engineers? What the Evidence Says"
seo_title: "Will AI Replace VLSI Engineers? The Evidence"
description: "AI can now draft Verilog, write tests and even build a small processor on its own. Yet first-time-right chips have become rarer. We look at the measurements, try a small experiment, and sort which VLSI tasks are moving and which are not."
categories: [careers]
tags: [ai, careers, jobs, vlsi, verification, eda]
---

In March 2026 a small company published a surprising paper. It gave an AI system a 219-word description of a processor. Twelve hours later the system had written the code, tested it and produced a finished layout file.

If you are studying VLSI, you have probably asked the obvious question. Is there any point?

<!--more-->

<div class="try" markdown="1">
**The short answer**

- **The profession is not disappearing. Some of its tasks are moving.** Writing simple code from a clear description is moving fastest.
- **Checking is still the hard part.** In a large 2026 industry survey, only 5% of chip projects reported success with the first silicon.
- **The risk is highest for a beginner who can only write code.** It is lower for one who can also find out why the code is wrong.
- Nobody has measured how many VLSI jobs AI has removed or added. Be careful with anyone who gives you a number.
</div>

## Three words you need first

- **RTL** is the code, usually Verilog, that describes what a chip should do.
- **Verification** means proving that this code does the right thing in every situation that matters.
- **Sign-off** is the moment when people accept responsibility and send the design to the factory. After that, most mistakes cannot be fixed with an update.

## What AI can already do

Three results are worth knowing. Each comes with a limit that headlines often leave out.

**It can build a small processor.** The system in the opening story is called [Design Conductor](https://arxiv.org/html/2603.08716). Its processor is real work: a five-stage RISC-V core with a finished layout. But the layout uses a practice process made for universities, and the paper does not report a manufactured chip. It reached 1.48 GHz where the request asked for 1.6. The authors work at the startup that is building this tool, and they still write that it "remains critical to have experienced human architects guide systems" like it.

**It is improving quickly on tests.** CVDP is a set of 783 chip design problems. When it was [published in June 2025](https://arxiv.org/abs/2506.14074), the best models solved no more than 34% of the code-writing problems on the first try. By [March 2026](https://arxiv.org/pdf/2603.19347), another team using the same problem set measured about 59% for a newer model in a single attempt. The two teams did not test in exactly the same way, so read this as a direction and not a precise gain. On [ChipBench](https://arxiv.org/html/2601.21448), which uses larger circuits, a leading model managed about 31%.

**Companies are using it.** In the [2026 functional verification study](https://verificationacademy.com/topics/planning-measurement-and-analysis/wrg-industry-data-and-trends/ai-in-functional-verification-what-the-2026-industry-data-reveals-paper/) by Siemens and Wilson Research Group, with 604 participants, about 83% said they use AI beyond trials. Only 9% said it is spread across their whole verification work.

Tool makers claim much larger gains, from 2 times to 50 times faster. [Tom's Hardware compared these claims](https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-agentic-ai-in-chip-design-tools-in-2026-cadence-synopsys-and-siemens-all-pitch-autonomous-engineers) and found that nearly all of them are the sellers' own numbers, each with a different starting point.

## The number that should surprise you

If AI writes code faster, are chips getting better? The same survey programme asks companies whether their chip worked without another costly round of manufacturing.

| Year of study | Chip projects reporting first-silicon success |
|---|---|
| 2024 | 14.4% |
| 2026 | 5% |

*Source: [Siemens, Verification Horizons, September 2026](https://blogs.sw.siemens.com/verificationhorizons/2026/09/08/the-2026-functional-verification-study/).*

This does **not** show that AI made chips worse. The study's authors say it [does not establish a single cause](https://blogs.sw.siemens.com/verificationhorizons/2026/10/28/are-we-looking-beyond-the-numbers-in-the-2026-functional-verification-study/). Chips also became larger, with more software and more safety and security rules. A survey is not an exact count either.

It does show something useful for your career. The industry is not short of code. It is short of *certainty*.

## Try it: a test that passes and a chip that fails

Here is a small example of the gap between code and certainty. We want to add two 8-bit numbers. If the answer is above 255, the output should stay at 255. Sound and image chips do this all the time.

```verilog
module sat_draft(input [7:0] a, b, output [7:0] y);
  wire [7:0] sum = a + b;
  assign y = (sum > 8'd255) ? 8'd255 : sum;
endmodule
```

It reads well. We wrote it ourselves to show a classic mistake. Then we tested it with every pair of numbers from 0 to 100. That is 10,201 tests, and all of them passed.

Next we tested every possible pair. Almost half the answers were wrong.

<figure class="fig">
<a href="/assets/img/posts/ai-vlsi-adder-map.svg" title="Open the figure full size"><img src="/assets/img/posts/ai-vlsi-adder-map.svg" width="560" height="430" alt="A square of all 65,536 input pairs. A small test in the corner, 10,201 pairs, is all correct. The upper right triangle, 32,640 pairs whose sum is above 255, is all wrong."></a>
<figcaption>Simulated with Icarus Verilog. The small test never touches the region where the design fails.</figcaption>
</figure>

For example, 200 + 100 gave 44 and not 255. The reason is the word `[7:0]` in front of `sum`. Eight bits can only count to 255, so the ninth bit, the carry, is thrown away *before* the comparison. `sum > 255` can never be true.

```verilog
  wire [8:0] sum = a + b;            // keep the ninth bit
  assign y = sum[8] ? 8'd255 : sum[7:0];
```

The corrected version passed all 65,536 pairs.

More tests were not the answer. The first 10,201 were simply the wrong ones. Somebody had to ask, "what happens near the limit?" That question is the job.

A real block has far too many input combinations to try them all. So the engineer must decide what to test, and when it is enough.

## Which tasks are moving?

<figure class="fig">
<a href="/assets/img/posts/ai-vlsi-who-decides.svg" title="Open the figure full size"><img src="/assets/img/posts/ai-vlsi-who-decides.svg" width="560" height="470" alt="Five stages. Specification: AI drafts documents, engineers settle what the chip is for. RTL: AI drafts small blocks, engineers settle architecture and corner cases. Verification: AI drafts tests, engineers settle what correct means. Physical design: AI drafts settings, engineers settle trade-offs. Sign-off: engineers decide."></a>
<figcaption>This is our judgement, not a measurement. It will change, so look at it again in a year.</figcaption>
</figure>

Analog design and layout move more slowly, in our view. There is less public material to learn from, and each new process changes the rules. But "slower" does not mean "never".

<!--ad-->

## This has happened before

In the early 1980s engineers drew digital circuits gate by gate. Then logic synthesis arrived: a program that turns code into gates. By [Synopsys's own account](https://www.synopsys.com/blogs/chip-design/synopsys-history-logic-synthesis-eda.html), work that took an engineer a month could be done in about a day.

Drawing gates by hand stopped being a normal job. Digital designers did not disappear. They [moved up to writing code](https://spectrum.ieee.org/aart-de-geus-profile), and chips grew to fill the new capacity.

The comparison has a weak point, and it is fair to say so. A synthesis tool follows fixed rules, and its output can be proved equal to its input. An AI model can be wrong in a new way each time. That makes checking more important than it was then. It also means the past cannot promise the future.

## What about freshers in India?

The honest picture has two sides.

- **Competition at the door is already hard, with or without AI.** In August 2026 the job site foundit counted [9.5 engineering candidates for each job](https://www.businesstoday.in/jobs/story/engineering-hiring-skips-freshers-as-jobs-shift-beyond-it-555575-2026-09-15) asking for 0 to 3 years of experience. Beyond three years it was about 4 to 5. This covers all engineering, not only VLSI.
- **Chip design openings have been rising again.** Careernet counted [3,549 open roles](https://ianslive.in/semiconductor-gcc-hiring-momentum-builds-in-india-with-3549-open-roles-in-march-report--20260514123524) in India's top chip design centres in March 2026, up from 2,426 in January. The report does not say how many were for freshers.

We found no study that separates the effect of AI on VLSI hiring in India. For what has been measured in other jobs, read our article on [AI and jobs]({{ '/careers/jobs-due-to-ai/' | relative_url }}).

Our reading is this. The simple tasks that used to train a fresher are the ones AI drafts well. So you need to arrive one step further along.

## What to do about it

1. **For every block you write, write the test that should break it.** Show both in your project. "Here is the bug my test found" is a strong sentence in an interview.
2. **Learn to read a waveform without help.** When an AI's answer fails, this is how you find out why.
3. **Use AI, then mark its work.** Ask for a small FIFO. List what it forgot: reset, full and empty together, reading while writing.
4. **Learn the reasons, not only the commands.** Setup time, clock domain crossing and power do not change when the tool changes.
5. **Protect secrets.** Never paste company code into a public AI tool unless the rules clearly allow it.

## Check yourself

<details markdown="1"><summary>A module passes 10,000 random tests. Is it correct?</summary>

Not necessarily. Ask which cases the tests reached. In our example 10,201 tests passed, and the design was still wrong for half of all inputs.
</details>

<details markdown="1"><summary>An AI writes both the design and its test, and everything passes. What is the danger?</summary>

Both may share the same misunderstanding. If the AI read the specification wrongly once, the test will agree with the mistake. The check needs an independent source, such as the specification read by a person or a separate reference model.
</details>

<details markdown="1"><summary>First-silicon success fell from 14.4% to 5% while AI use grew. Does this prove that AI causes bugs?</summary>

No. Two things happened in the same period. Chips also became more complex, and the survey does not establish a cause.
</details>

## What to remember

1. AI is good at drafting and weak at knowing when the draft is wrong.
2. The scarce skill in chip design is certainty, and verification is where it is made.
3. Past automation moved engineers to harder work. That is a hopeful sign, not a guarantee.
4. Learn to check, and every better AI tool makes you more useful.

**Next step:** practise with our free [design verification guide]({{ '/learning/guides/design-verification/' | relative_url }}), or compare the roles in [VLSI jobs in India]({{ '/careers/vlsi-chip-design-jobs/' | relative_url }}).

<div class="sources" markdown="1">
## Sources and further reading

- Verkor: [Design Conductor, an agent that autonomously builds a 1.5 GHz Linux-capable RISC-V CPU](https://arxiv.org/html/2603.08716), arXiv, March 2026.
- [Comprehensive Verilog Design Problems (CVDP)](https://arxiv.org/abs/2506.14074), arXiv, June 2025.
- [Later CVDP results, including agents](https://arxiv.org/pdf/2603.19347), arXiv, version of 30 March 2026 (58.61%, single attempt, Table I).
- [ChipBench](https://arxiv.org/html/2601.21448), arXiv, 2026.
- Siemens EDA and Wilson Research Group: [The 2026 functional verification study](https://blogs.sw.siemens.com/verificationhorizons/2026/09/08/the-2026-functional-verification-study/), 8 September 2026; [Looking beyond the numbers](https://blogs.sw.siemens.com/verificationhorizons/2026/10/28/are-we-looking-beyond-the-numbers-in-the-2026-functional-verification-study/), 28 October 2026; [AI in functional verification](https://verificationacademy.com/topics/planning-measurement-and-analysis/wrg-industry-data-and-trends/ai-in-functional-verification-what-the-2026-industry-data-reveals-paper/), 2026.
- Tom's Hardware: [The state of agentic AI in chip design tools in 2026](https://www.tomshardware.com/tech-industry/semiconductors/the-state-of-agentic-ai-in-chip-design-tools-in-2026-cadence-synopsys-and-siemens-all-pitch-autonomous-engineers).
- Synopsys: [A history of logic synthesis](https://www.synopsys.com/blogs/chip-design/synopsys-history-logic-synthesis-eda.html). IEEE Spectrum: [Profile of Aart de Geus](https://spectrum.ieee.org/aart-de-geus-profile).
- Business Today: [Engineering hiring skips freshers](https://www.businesstoday.in/jobs/story/engineering-hiring-skips-freshers-as-jobs-shift-beyond-it-555575-2026-09-15), 15 September 2026 (foundit data).
- IANS: [Semiconductor GCC hiring, March 2026](https://ianslive.in/semiconductor-gcc-hiring-momentum-builds-in-india-with-3549-open-roles-in-march-report--20260514123524) (Careernet data).
- The adder was simulated with Icarus Verilog over all 65,536 input pairs.
</div>

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
