---
title: "One Door Opens, Another Closes: What the Pentagon's Move on CXMT Really Changes"
seo_title: "CXMT Off the Pentagon List: What Really Changes"
description: "The Pentagon is taking CXMT, China's largest DRAM maker, off its list of Chinese military companies. A new US law, in force from 1 January, will tighten control of the scanners such fabs rely on. We sort out both rules and explain how 12 nm lines are made without EUV."
categories: [industry]
tags: [dram, cxmt, china, export-controls, lithography, memory, match-act, india, careers]
math: true
---

On Monday 28 December, a two-year-old label came off China's largest DRAM maker. The US Department of Defense is [removing ChangXin Memory Technologies, or CXMT](https://public-inspection.federalregister.gov/2026-26493.pdf), from its list of Chinese military companies, in a notice due for publication today. It sounds like a green light. It is closer to one door opening while another, more important to a chip factory, starts to close. To see why, you need a little law and a little lithography.

<!--more-->

## What happened

The list comes from Section 1260H of a US defence law. It names companies that the Pentagon says are tied to China's military. CXMT was [first listed in January 2025 and sued in August 2026](https://www.securities.io/deputy-defense-secretary-orders-cxmt-off-section-1260h-roster/).

The notice does not say that CXMT was wrongly listed. It points to a court ruling about a different company, the lidar maker Hesai. On 18 August, a US appeals court [held that Hesai should have been shown the unclassified evidence](https://caselaw.findlaw.com/court/us-dc-circuit/324152.html) and given a fair chance to answer it before being listed. That ruling was about procedure, and the court left Hesai on the list.

CXMT's removal is also "without prejudice". In plain words, the Pentagon can list it again on additional grounds.

## Four rules, often confused

News reports tend to blend several US rules into one "blacklist". They do different jobs.

| Rule | What it controls | CXMT's position now |
|---|---|---|
| Section 1260H list | What the Pentagon may buy | Removed, but can be relisted |
| Section 5949 | What all US federal agencies may buy | Still named; starts 23 December 2027 |
| Commerce Department export rules | What may be sold to advanced chip fabs in China | Not changed by the notice |
| Export Controls Modernization Act | Chipmaking tools and AI chips | Becomes law on 1 January |

The first row matters because the 1260H ban was about to grow. From 30 June 2027 it [reaches goods that merely contain items made by a listed company](https://www.hklaw.com/en/insights/publications/2026/07/department-of-war-updates-section-1260h). A laptop with a listed firm's memory inside could then be a problem for a Pentagon supplier. That pressure is now lifted, unless CXMT is relisted.

The relief may be short. Section 5949 [names CXMT, SMIC and YMTC directly](https://www.crowell.com/en/insights/client-alerts/section-5949-proposed-rule-puts-the-far-councils-chips-on-the-table), so it does not depend on the Pentagon's list. It covers ordinary off-the-shelf products too.

## Why CXMT matters

DRAM is the working memory in phones, laptops and servers. Three companies have long dominated it. Counterpoint puts the [third-quarter 2026 revenue shares](https://counterpointresearch.com/en/insights/global-dram-and-hbm-market-share) at 38 percent for Samsung, 29 for SK hynix and 21 for Micron. CXMT is fourth with 9 percent, up from 5 percent a year earlier.

In September the company announced [mass production of its fifth-generation process, G5](https://www.cxmt.com/en/news/info_22.html). It gave one striking number: a half-pitch of 11.95 nm in the memory array. It also said how: with quadruple patterning.

That number is CXMT's own, and it has published no yield figures. It does sit in a familiar range, though. Engineers at Lam Research's Semiverse Solutions put the matching pitch in the industry's D1b generation at [22 to 26 nm](https://semiengineering.com/unraveling-dram-saqp-process-complexity-with-monte-carlo-virtual-fabrication/). CXMT's is 23.9 nm.

<!--ad-->

## How to draw 12 nm lines with a 38 nm pen

First, two words. **Pitch** is the distance from one line to the next, counting the line and the gap. **Half-pitch** is half of that.

The smallest half-pitch a scanner can print in one exposure is

$$
R = k_1 \frac{\lambda}{NA}
$$

Here $$\lambda$$ is the wavelength of the light, and $$NA$$ describes how wide a cone of light the lens collects. The factor $$k_1$$ measures how hard you push the process. For simple lines and gaps, physics stops it at 0.25.

The best scanners using deep ultraviolet (DUV) light work through a film of water, which is why they are called immersion scanners. They have $$\lambda = 193$$ nm and $$NA = 1.35$$, so the hard limit is about 36 nm. ASML [quotes 38 nm in production](https://www.asml.com/en/products/duv-lithography-systems/twinscan-nxt2000i). CXMT's 11.95 nm is three times finer.

Extreme ultraviolet (EUV) scanners solve this with 13.5 nm light. CXMT describes another route: print wide lines, then let chemistry divide them. This is self-aligned quadruple patterning, or SAQP.

<figure class="fig">
<a href="/assets/img/posts/saqp-steps.svg" title="Open the figure full size"><img src="/assets/img/posts/saqp-steps.svg" width="560" height="520" alt="Five steps of quadruple patterning. Wide lines are printed 95.6 nm apart. Their sides are coated and the first lines removed, which doubles the count. Coating and removing again leaves four lines, 23.9 nm apart, for each printed one."></a>
<figcaption>Quadruple patterning in five steps. The final spacing is set by the thickness of the coatings. Sizes are our calculation for an 11.95 nm half-pitch.</figcaption>
</figure>

Every line has two sides. Coat the sides, remove the line, and two thin walls remain where one line stood. Do it again and you have four. Check the numbers:

- **Printed directly:** 11.95 nm half-pitch. Far below 38 nm, so impossible.
- **Doubled once:** the scanner must print 23.9 nm. Still impossible.
- **Doubled twice:** the scanner must print 47.8 nm. Comfortable.

So one doubling is not enough, and two are.

## The price of avoiding EUV

The extra steps cost time, and they add a special kind of error. In step 1, suppose the printed line comes out 1 nm too wide. The gap that forms where it stood grows by 1 nm. The gap beside it shrinks by 1 nm. Neighbouring gaps now differ by 2 nm, on a target of about 12 nm. One small mistake in the first step has become a 17 percent mismatch in the last.

This is called **pitch walking**. If it grows large enough, contacts miss their targets or lines touch. In their virtual study of a D1b-type process, the Lam engineers [met their pitch-walk limit in about 84 percent of trials](https://semiengineering.com/unraveling-dram-saqp-process-complexity-with-monte-carlo-virtual-fabrication/) at best. That is a simulation and not anyone's factory yield, but it shows how tight the control must be.

Half-pitch is also only one dimension of a cell. CXMT says G5 gives at least 50 percent more dies per wafer than its previous generation. That counts dies before testing, so it tells us nothing about how many work.

## The door that is closing

Now put the law and the lithography together. SAQP avoids EUV, but it still begins with an immersion DUV scanner.

The Export Controls Modernization Act, which [takes effect on 1 January without President Trump's signature](https://www.wsaz.com/2026/12/27/trump-says-he-wont-sign-chips-export-control-bill-it-can-become-law-without-him/), aims at that machine. [Its text](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/html/BILLS-119s6088enr.htm) orders controls on all immersion DUV scanners, with a narrow technical exception. They may not be shipped to "covered" fabs in China, and servicing machines already there will need a licence. The US rules are due within 150 days, and allies are pressed to match them.

Is CXMT covered? The definition includes advanced-node fabs run by companies based in China. US rules already count DRAM as advanced when [its cell is smaller than 0.0026 square microns](https://public-inspection.federalregister.gov/2025-00711.pdf), a line drawn to capture 18 nm half-pitch memory. By CXMT's own description, G5 is finer than that. So we expect it to be covered, but that is our reading, and the final rules will decide.

The balance is therefore uneven. Monday's notice makes CXMT's chips easier to **sell** to some American buyers. The new law could make them harder to **make** in larger numbers.

## The India angle

India feels memory supply directly. IDC counted 36.8 million smartphones shipped in India in the third quarter, [down 23.3 percent on the year](https://www.communicationstoday.co.in/memory-crunch-set-to-shrink-indias-smartphone-market-value-in-2026/), and the same report blames costly memory. A stronger fourth supplier could help in time. Do not expect quick relief, because the notice adds no factory capacity.

There is a lesson for policy as well. India [assembles and tests memory at Micron's Sanand plant](https://theprint.in/economy/micron-to-scale-up-assembly-and-testing-of-semiconductors-at-india-unit-multifold-next-year/3045170/) from wafers made elsewhere. CXMT's case shows that a fab depends on tools, spare parts and service visits for its whole life, long after the building opens.

## What it means for students and engineers

1. **Ask which list.** A buying ban, an export control and an investment ban are different things. Supply-chain engineers are expected to know which one applies.
2. **Practise the resolution formula.** With three numbers you can tell whether a layer needs one exposure, doubling, quadrupling or EUV.
3. **Look beyond the scanner.** In SAQP, deposition and etch set the final dimension. Those process skills are as central to patterning as optics.

Watch three things next: whether CXMT is relisted, how the Commerce Department words the scanner rules, and whether independent teardowns confirm the G5 dimensions.

## Sources

- [US Department of Defense: notice removing CXMT, document 2026-26493](https://public-inspection.federalregister.gov/2026-26493.pdf) (filed 28 Dec 2026)
- [Reuters via SRN News: CXMT removed from Pentagon list](https://srnnews.com/us-removes-cxmt-from-pentagons-list-of-chinese-military-companies-notice-shows/) (28 Dec 2026)
- [Securities.io: background to the notice and CXMT's lawsuit](https://www.securities.io/deputy-defense-secretary-orders-cxmt-off-section-1260h-roster/) (Dec 2026)
- [FindLaw: Hesai Technology v. Department of Defense, D.C. Circuit](https://caselaw.findlaw.com/court/us-dc-circuit/324152.html) (18 Aug 2026)
- [Holland & Knight: what a Section 1260H listing does](https://www.hklaw.com/en/insights/publications/2026/07/department-of-war-updates-section-1260h) (28 Jul 2026)
- [Crowell & Moring: the Section 5949 proposed rule](https://www.crowell.com/en/insights/client-alerts/section-5949-proposed-rule-puts-the-far-councils-chips-on-the-table) (2026)
- [US Congress: Export Controls Modernization Act, S.6088, enrolled text](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/html/BILLS-119s6088enr.htm) (Dec 2026)
- [Associated Press via WSAZ: the Act becomes law unsigned](https://www.wsaz.com/2026/12/27/trump-says-he-wont-sign-chips-export-control-bill-it-can-become-law-without-him/) (27 Dec 2026)
- [US Commerce Department: definition of advanced-node DRAM](https://public-inspection.federalregister.gov/2025-00711.pdf) (Jan 2025)
- [CXMT: G5 platform announcement](https://www.cxmt.com/en/news/info_22.html) (20 Sep 2026)
- [Counterpoint Research: DRAM revenue shares](https://counterpointresearch.com/en/insights/global-dram-and-hbm-market-share) (Q3 2026)
- [More and Hegde, Semiconductor Engineering: SAQP complexity in DRAM](https://semiengineering.com/unraveling-dram-saqp-process-complexity-with-monte-carlo-virtual-fabrication/) (16 Apr 2026)
- [ASML: TWINSCAN NXT:2000i](https://www.asml.com/en/products/duv-lithography-systems/twinscan-nxt2000i) (accessed 29 Dec 2026)
- [Communications Today: memory costs and India's phone market](https://www.communicationstoday.co.in/memory-crunch-set-to-shrink-indias-smartphone-market-value-in-2026/) (27 Nov 2026)
- [PTI via ThePrint: Micron's Sanand plans](https://theprint.in/economy/micron-to-scale-up-assembly-and-testing-of-semiconductors-at-india-unit-multifold-next-year/3045170/) (17 Sep 2026)

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
