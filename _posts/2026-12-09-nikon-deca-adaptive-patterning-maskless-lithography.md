---
title: "Drawing the Wires After the Chips Land: Nikon, Deca and Maskless Lithography for Chiplets"
seo_title: "Adaptive Patterning: Nikon, Deca, Maskless Lithography"
description: "Nikon has agreed to explore licensing Deca's Adaptive Patterning, which redraws each package's wiring to fit where its dies actually landed, for use on its maskless lithography tools. We explain die shift, why it caps chiplet density, how maskless exposure works, and what it means for packaging engineers in India."
categories: [industry]
tags: [advanced-packaging, chiplets, lithography, nikon, deca, rdl, fan-out, panel-level-packaging, eda, india, careers]
math: true
---

In a chip fab, a lithography tool prints a pattern onto a wafer that is flat, rigid and where everything is exactly where the design says it is. Advanced packaging is messier. When several dies are placed on a carrier and sealed in mould compound, each one drifts a little: a few micrometres here, a slight rotation there. On 7 December, [Nikon signed a memorandum of understanding](https://www.nikon.com/company/news/2026/1207_01/) with US packaging company Deca Technologies to explore licensing Deca's Adaptive Patterning, a method that stops fighting that drift and instead redraws the wiring for every package to match where its dies actually ended up. Nikon's maskless lithography tools would then print that one-off pattern. It is a small deal on paper, but it touches a real limit on how densely chiplets can be wired together.

<!--more-->

## What was announced

According to Nikon's release, the two companies have signed an MoU, not a licence. They will keep negotiating towards a licence agreement that would pair Deca's software with Nikon's digital lithography systems, which expose patterns with a spatial light modulator instead of a photomask. No terms or dates were given.

[TrendForce, relaying a Nikkei report](https://www.trendforce.com/news/2026/12/08/news-nikon-eyes-2027-launch-of-maskless-lithography-tools-for-advanced-packaging-taps-deca-to-boost-ai-chip-yields/), adds that Nikon plans to release systems using this die-position-aware approach in 2027, that its current tools reach 1 µm resolution, and that it is developing a 0.5 µm tool with support from Japan's NEDO research agency. Nikon has also [taken its first order](https://www.trendforce.com/news/2026/12/08/news-nikon-eyes-2027-launch-of-maskless-lithography-tools-for-advanced-packaging-taps-deca-to-boost-ai-chip-yields/) for its DSP-100 packaging lithography system, from an unnamed customer.

The timing matters. AI accelerators are now built from many dies, a compute die or several, plus stacks of high-bandwidth memory, joined in one package. Intel Foundry, for example, [said this month](https://en.sedaily.com/business/2026/12/04/intel-foundrys-lee-all-three-hbm-makers-chips-validated-for) that it is building packages about nine times the size of a lithography reticle and developing ones around forty times larger. The wiring that links those dies is becoming as important to performance as the dies themselves.

## The problem: dies do not stay where you put them

Many advanced packages use a redistribution layer (RDL): thin copper lines in a polymer dielectric, built on top of the dies, that carry signals from die pads to other dies or to the package's outer bumps. In a "chips-first" fan-out flow, the dies are placed face down or face up on a carrier, moulded, and then the RDL is built over the moulded wafer or panel.

Placement is never perfect. The pick-and-place step leaves small random offsets in X, Y and rotation, and the mould compound shrinks and moves as it cures. Nikon's release describes random die shifts of tens of micrometres. A conventional lithography step uses one fixed mask for the whole wafer or panel, so every via is printed where the *design* says a die pad should be, not where it actually is.

The traditional fix is to make the landing target bigger. If a via has diameter $$d_{via}$$ and the worst-case shift it must tolerate is $$\Delta$$, the pad on the die (or a copper stud above it) must be roughly

$$
d_{pad} \geq d_{via} + 2\Delta
$$

so the via lands on copper wherever the die moved. Then the pad pitch is at least $$d_{pad}$$ plus the minimum spacing. As an illustration only, a 6 µm via with a 10 µm shift budget already needs a pad of about 26 µm, before any spacing. Fewer, larger pads mean fewer connections per square millimetre. In a [2023 ECTC paper](https://conferences.computer.org/ectc/pdfs/ECTC2023-1NkkviSxgDnmPjptC1ysqm/349800a271/349800a271.pdf), Deca engineers put the practical limit of the capture-pad approach at around a 45 µm bond-pad pitch.

<!--ad-->

## How Adaptive Patterning works

Deca's answer is to measure first and design second. The ECTC paper describes the flow:

1. **Measure.** After moulding and planarisation, an optical die measurement system records the actual position of every die on the panel. The paper quotes accuracy better than 500 nm (3σ).
2. **Redesign.** Software takes those measurements and generates a new layout file for that particular wafer or panel, shifting each die's via openings and RDL region to where the die really sits.
3. **Reconnect.** Routing between neighbouring dies is adjusted so the moved regions still connect, and the result goes straight to the exposure tool.

Because the vias now land where the pads are, the pads can shrink. The same paper lists a first generation at 45 µm pitch and a second at 20 µm pitch, with about five times the I/O density, and a roadmap towards 10 µm. Nikon's release says Deca works with EDA suppliers so that the electrical effect of each pattern change is accounted for, and [Siemens says](https://www.siemens.com/en-us/products/ic-packaging/deca-technologies/) its Xpedition package design tool has built-in Adaptive Patterning and shift regions, developed with Deca, ASE and SkyWater.

This is a real change in how engineers think about a layout. In normal sign-off, one design is checked once and printed millions of times. Here, every panel carries a slightly different layout, generated inside the factory. The design rules, the allowed adjustment zones and the checks must be set up in advance so that any pattern the software produces is still correct.

## Why maskless lithography fits

A per-panel layout is impossible with photomasks: nobody can make a new mask for every panel. That is why the pairing with Nikon makes sense. Nikon's [DSP-100](https://www.nikon.com/company/news/2025/0716_01/) uses a spatial light modulator, an array of tiny programmable elements that acts like a very precise projector, to write the pattern directly. The data changes; the hardware does not.

Nikon's published figures for the DSP-100 are 1.0 µm line and space, overlay of ±0.3 µm or better, an i-line-equivalent solid-state light source, and 50 panels per hour on 510 × 515 mm panels. It borrows the multi-lens array from Nikon's flat-panel display tools, so several projection lenses act as one large lens. A [faster sibling announced in June](https://www.nikon.com/company/news/2026/0605_01/) targets 1.5 µm line and space at 65 or more panels per hour, for release in fiscal 2027.

Two other points explain why packaging is moving to panels and maskless writing:

- **Size.** A scanner's exposure field is limited by its reticle. A maskless writer has no such limit, which helps with the very large interposers and substrates that AI packages now use.
- **Area.** Square packages fit a rectangular panel better than a round wafer. Nikon says that for 100 mm square packages, a panel gives nine times the output of a 300 mm wafer.

## Caveats

An MoU is a statement of intent. There is no signed licence, no named customer for the combined system, and no public data yet on yield from the pairing. Direct-write tools have traditionally traded speed for flexibility, so throughput will decide where they are used. Panel processing also brings its own problems, such as warpage, which Nikon says its tools correct for. Other equipment makers are also moving into packaging: [Reuters reported in March](https://www.reuters.com/world/asia-pacific/asml-plots-future-chipmaking-tools-ai-beyond-euv-2026-03-02/) that ASML is expanding its packaging tool range. This is a promising direction, not a settled standard.

## The India angle

India's chip programme has started at the back end. Four of the India Semiconductor Mission's approved units in Gujarat, mostly assembly and test plants, [are now in commercial production](https://theblunttimes.in/gujarat-emerges-as-semiconductor-hub-four-chip-plants-begin-production/78535/). Packaging is also where technology is changing fastest, which gives newer players a chance to adopt panel-level and fan-out processes without legacy lines to protect.

Equipment is part of the same story. On 8 December, Electronics and IT Minister Ashwini Vaishnaw, writing from Tokyo, [said Japanese tool makers](https://www.socialnews.xyz/2026/12/08/indias-1st-semiconductor-fab-gets-backing-from-global-equipment-makers-ashwini-vaishnaw/) Screen Holdings and Tokyo Electron are supporting India's first fab, and that HTL plans a facility to serve Tata Electronics' Dholera site. As Indian OSATs move from mature packages to chiplet work, choices about lithography tools for RDL, and about the data flow that feeds them, will be part of their roadmap.

## What it means for VLSI students and engineers

1. **Packaging is now a design discipline.** RDL routing, bump and pad planning, and signal integrity across dies are core skills for AI hardware, not an afterthought.
2. **"Design during manufacturing" needs EDA people.** Someone has to define the adjustable regions, write the rules, and make sure every auto-generated layout passes DRC and LVS. That is CAD and physical-verification work.
3. **Learn the numbers.** Line and space, overlay, pad pitch and I/O density per mm² are how packaging technologies are compared. Being able to work through a calculation like the one above is useful in interviews.
4. **Metrology and data matter.** The whole method depends on measuring die positions fast and accurately, and on moving that data into the exposure tool without slowing the line.

If you are new to multi-die design, start with our explainer on [what chiplets are](/industry/what-are-chiplets/) and our piece on [co-packaged optics](/industry/ayar-labs-mediatek-coupe-co-packaged-optics/).

## Sources

- [Nikon: Nikon and Deca sign an MoU on licensing Adaptive Patterning](https://www.nikon.com/company/news/2026/1207_01/) (7 Dec 2026)
- [TrendForce: Nikon eyes 2027 launch of maskless packaging lithography, taps Deca (via Nikkei)](https://www.trendforce.com/news/2026/12/08/news-nikon-eyes-2027-launch-of-maskless-lithography-tools-for-advanced-packaging-taps-deca-to-boost-ai-chip-yields/) (8 Dec 2026)
- [Nikon: Orders open for the DSP-100 digital lithography system](https://www.nikon.com/company/news/2025/0716_01/) (16 Jul 2025)
- [Nikon: Development of a 1.5 µm digital lithography system](https://www.nikon.com/company/news/2026/0605_01/) (5 Jun 2026)
- [San Jose et al., Deca Technologies and nepes, ECTC 2023: Chips-first chiplet integration with Adaptive Patterning](https://conferences.computer.org/ectc/pdfs/ECTC2023-1NkkviSxgDnmPjptC1ysqm/349800a271/349800a271.pdf) (2023)
- [Siemens: Deca Technologies and Adaptive Patterning in Xpedition](https://www.siemens.com/en-us/products/ic-packaging/deca-technologies/) (accessed 9 Dec 2026)
- [Seoul Economic Daily: Intel Foundry validates HBM from all three makers for large packages](https://en.sedaily.com/business/2026/12/04/intel-foundrys-lee-all-three-hbm-makers-chips-validated-for) (4 Dec 2026)
- [Reuters: ASML plots future chipmaking tools for AI beyond EUV](https://www.reuters.com/world/asia-pacific/asml-plots-future-chipmaking-tools-ai-beyond-euv-2026-03-02/) (2 Mar 2026)
- [The Blunt Times: Four Gujarat chip plants begin production](https://theblunttimes.in/gujarat-emerges-as-semiconductor-hub-four-chip-plants-begin-production/78535/) (5 Dec 2026)
- [IANS via Social News XYZ: Global equipment makers back India's first fab](https://www.socialnews.xyz/2026/12/08/indias-1st-semiconductor-fab-gets-backing-from-global-equipment-makers-ashwini-vaishnaw/) (8 Dec 2026)

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
