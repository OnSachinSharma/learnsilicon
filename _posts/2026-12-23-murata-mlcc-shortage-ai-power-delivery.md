---
title: "Short of the Smallest Part: Why AI Servers Are Straining the Supply of Ceramic Capacitors"
seo_title: "MLCC Shortage: Why AI Servers Need So Many Capacitors"
description: "Murata, which makes about 40 percent of the world's multilayer ceramic capacitors, says orders are far beyond what it can build. We work out why one AI processor needs thousands of them, why a 47 µF part is not really 47 µF, and why new factories will not help before 2028."
categories: [industry]
tags: [mlcc, capacitors, power-integrity, decoupling, pdn, murata, ai-hardware, india, careers]
math: true
---

Murata makes about 1.5 trillion ceramic capacitors a year, or more than 47,000 every second, and it is not enough. The company's chief executive, Norio Nakajima, [told Reuters in an interview published on 22 December](https://wtvbam.com/2026/12/21/worlds-top-capacitor-maker-murata-races-to-meet-ai-data-centre-demand-ceo-says/) that customers are asking for far more than its factories can supply, with AI data centres behind the surge. These parts contain no transistors, and many are smaller than a grain of rice. Yet an AI accelerator cannot run without them, and the reason comes down to two short equations that every chip designer should know.

<!--more-->

## What happened

A multilayer ceramic capacitor, or MLCC, is the small beige block found by the hundred on almost every circuit board. Murata holds about 40 percent of that market. Samsung Electro-Mechanics of South Korea is second.

Nakajima's comments follow a plan [announced on 30 October](https://corporate.murata.com/en-us/newsroom/news/company/general/2026/1030c): about 1 trillion yen of investment over the five fiscal years to 2030, of which 350 billion yen is for buildings and 650 billion yen for equipment. Murata expects MLCC sales in fiscal 2030 to be at least twice those of fiscal 2025.

Its main rival sees the same pressure. On its October results call, Samsung Electro-Mechanics [forecast that demand for AI server MLCCs in 2027 would be about eight times this year's](https://en.sedaily.com/finance/2026/10/28/samsung-electro-mechanics-sees-ai-mlcc-demand-jumping), and said about 50 customers had signed or were negotiating long-term agreements. TrendForce, [cited by The Korea Herald](https://www.koreaherald.com/article/10924161), expects the shortage of high-end parts to be at its worst in the first half of 2027.

## Why a processor needs capacitors at all

A processor's current is not steady. When thousands of multipliers start work together, demand jumps almost at once. The voltage regulator cannot follow that quickly, because its control loop takes time to respond and the current has to travel through inductance on the way. In the gap, charge must come from somewhere closer. That is the job of a decoupling capacitor: a small local reservoir, refilled by the regulator once it catches up.

Power engineers express the requirement as a **target impedance**, the highest impedance the supply network may show the chip over the frequencies that matter:

$$
Z_{\text{target}} = \frac{\Delta V_{\text{allowed}}}{\Delta I_{\text{step}}}
$$

AMD's [board design guide for its Versal devices](https://docs.amd.com/r/en-US/ug863-versal-pcb-design/Target-Impedance) uses a 0.80 V rail with 2 percent allowed for ripple and a 40 A step. That is 16 mV over 40 A, or 0.4 mΩ.

Now take an AI accelerator. A [2025 paper by engineers at capacitor maker YAGEO](https://lv.mouser.com/pdfDocs/MLCCsandtheEvolution.pdf) describes current swings of up to 2,000 A within microseconds on a 1 V rail. With the same 2 percent allowance:

$$
Z_{\text{target}} = \frac{20\ \text{mV}}{2000\ \text{A}} = 10\ \mu\Omega
$$

That is 40 times stricter. The direction is not easing, either: a [2026 paper by Google engineers](https://research.google/pubs/towards-10kamp-ai-chip-a-system-perspective-from-lateral-to-vertical-power-delivery-2/) discusses accelerators whose current demand passes 10,000 A.

## Counting the capacitors

The second equation is the definition of capacitance, rearranged. Suppose the capacitors alone must carry that 2,000 A step for one microsecond while the rail drops no more than 20 mV. The one microsecond is our assumption, chosen to make the arithmetic clear:

$$
C = \frac{I\,\Delta t}{\Delta V} = \frac{2000 \times 10^{-6}}{0.02} = 0.1\ \text{F}
$$

A tenth of a farad is a great deal of ceramic. One of the densest parts available is a [47 µF capacitor that Murata put into mass production in 2025](https://www.businesswire.com/news/home/20250709615978/en/Murata-Begins-Worlds-First-Mass-Production-of-47F-Multilayer-Ceramic-Capacitor-in-0402-inch-Size), in a body of 1.0 × 0.5 mm. On paper, 0.1 F takes about 2,100 of them, for one processor.

In practice it takes more, because the number on the label is not what the circuit gets. High-value MLCCs use barium titanate, a ferroelectric material whose internal electric domains line up with an applied field. Once they are aligned they respond less to further changes, so capacitance falls as DC voltage rises. Murata's [own guide](https://article.murata.com/article/voltage-characteristics-of-electrostatic-capacitance) shows a 100 µF, 6.3 V X5R part losing about 10 percent at only 1.8 V. At the full rated voltage the loss can be severe: a [comparison of 10 µF, 6.3 V parts from three vendors](https://eepower.com/technical-articles/high-cv-mlcc-dc-bias-capacitance-loss-explained/) found 35 to 65 percent gone. Add tolerance (±20 percent for the 47 µF part) and temperature drift. If only 60 percent of the nominal value survives, the count rises to about 3,500.

<!--ad-->

## Inductance: why many small parts beat one large one

Quantity of charge is only half the problem. Every capacitor also has series inductance, from its own electrodes and from the pads and vias that connect it. Above a certain frequency that inductance dominates, and the part stops behaving like a capacitor.

[Simulations at Clemson University](https://cecas.clemson.edu/cvel/Reports/CVEL-10-019%20.pdf) put the effective inductance of a conventional 1.0 × 0.5 mm MLCC on a board at about 0.45 nH. For our 47 µF part, the crossover falls at

$$
f_0 = \frac{1}{2\pi\sqrt{LC}} \approx 1.1\ \text{MHz}
$$

At 10 MHz the inductance alone gives $$2\pi f L \approx 28\ \text{m}\Omega$$. To bring that down to 10 µΩ, about 2,800 parts would have to sit in parallel, and that ignores the inductance of the board between them and the chip.

This explains three things about AI boards:

- **Small parts win.** A larger capacitor adds charge but does little for inductance. Several small ones in parallel improve both. Samsung Electro-Mechanics [makes the same point](https://www.samsungsem.com/global/newsroom/news/view.do?id=9286) when it suggests replacing one larger 100 µF part with three smaller ones in the same area.
- **Distance matters.** Capacitors go under and around the processor because each extra millimetre of path adds inductance.
- **The board cannot do it all.** At higher frequencies the work passes to capacitors in the package and on the die. That is why power integrity spans chip, package and board.

## Why supply cannot simply catch up

For a stack of fixed height $$H$$ with dielectric layers of thickness $$d$$, there are roughly $$H/d$$ layers, and each layer's capacitance is proportional to $$1/d$$. So

$$
C \propto \frac{\varepsilon_r A H}{d^2}
$$

if the electrodes are thinned in step. Halving the layer thickness gives about four times the capacitance in the same body. It also doubles the electric field in the ceramic, which worsens the voltage loss described above.

This makes the leading parts a materials and process challenge. Samsung Electro-Mechanics says it can stack [up to 600 layers](https://samsungsem.com/global/product/passive-component/mlcc.do). Nickel electrodes are printed on ceramic sheets, stacked, pressed, cut and then [fired at about 1,000 to 1,300 °C](https://article.murata.com/article/basics-of-capacitors-3), and the whole stack must come through without cracks or shorts. The capacity that matters is capacity for these parts, not for capacitors in general.

New buildings are also slow. Murata's Okayama production building is due for completion at the end of 2028, after construction starts in April 2027. A second building there, for ceramic sheets and raw materials, and another in Thailand are due in 2030. If TrendForce is right about the first half of 2027, the tightest period will pass before any of them opens.

There is a reason for caution too. In its [October results presentation](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1030%EF%BD%82/26q2-e-speach.ashx?la=en-gb&cvid=20261030011256000000), Murata reported that data centre revenue for April to September was double the figure a year earlier, but also said some orders may have been placed early. When parts are scarce, buyers tend to order more than they need. The demand is real, but its exact size is hard to read from an order book.

## The India angle

Murata already has a foothold here. It [leased a 3,500 square metre factory](https://corporate.murata.com/en-sg/newsroom/news/company/general/2025/0217) near Chennai in February 2025, and [work began there that August](https://www.business-standard.com/companies/news/murata-makes-india-debut-with-chennai-unit-electronics-expansion-125080801204_1.html). The site packages and ships MLCCs. It does not make the ceramic, though Murata describes it as preparation for future manufacturing in the country.

That gap is the interesting part. India's Electronics Components Manufacturing Scheme had [106 approved projects by August 2026](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/sep/doc_9893_20260917_12411701.pdf), with ₹69,548 crore of approved investment, and the government names capacitors among the parts the country still imports heavily. The hard steps are the powder, the thin sheets and the firing, so ceramics and materials engineers will matter as much as electronics graduates.

## What it means for VLSI students and engineers

1. **Learn target impedance.** It links your chip's switching current to a real board, and it takes one line to calculate.
2. **Never trust the nominal value.** Look up capacitance at your actual DC voltage and temperature, then simulate with that figure.
3. **Reduce the step at its source.** Staggered clock enables, gradual wake-up of power domains and limits on how fast activity can rise all shrink $$\Delta I$$. Those are RTL and architecture decisions, and they save components on the board.
4. **Try the on-chip half.** Our [power grid planner](/learning/power-grid-planner/) covers IR drop inside the die, where the same current has to be delivered through metal.

The next useful signals are Murata's order figures, which will show whether early buying has faded, and any decision to make ceramic layers in India.

## Sources

- [Reuters via WTVB: Murata's chief executive on AI data centre demand](https://wtvbam.com/2026/12/21/worlds-top-capacitor-maker-murata-races-to-meet-ai-data-centre-demand-ceo-says/) (22 Dec 2026)
- [Murata: plan to expand MLCC production capacity](https://corporate.murata.com/en-us/newsroom/news/company/general/2026/1030c) (30 Oct 2026)
- [Murata: earnings release conference, second quarter of fiscal 2026](https://corporate.murata.com/-/media/corporate/about/newsroom/news/irnews/irnews/2026/1030%EF%BD%82/26q2-e-speach.ashx?la=en-gb&cvid=20261030011256000000) (30 Oct 2026)
- [Seoul Economic Daily: Samsung Electro-Mechanics on AI MLCC demand](https://en.sedaily.com/finance/2026/10/28/samsung-electro-mechanics-sees-ai-mlcc-demand-jumping) (28 Oct 2026)
- [The Korea Herald: TrendForce outlook for the capacitor shortage](https://www.koreaherald.com/article/10924161) (3 Nov 2026)
- [AMD: Versal PCB Design User Guide UG863, Target Impedance](https://docs.amd.com/r/en-US/ug863-versal-pcb-design/Target-Impedance) (accessed 23 Dec 2026)
- [YAGEO Group: MLCCs and the evolution of data centre power](https://lv.mouser.com/pdfDocs/MLCCsandtheEvolution.pdf) (Oct 2025)
- [Gan et al., "Towards 10kAmp AI Chip", IEEE T-CPMT](https://research.google/pubs/towards-10kamp-ai-chip-a-system-perspective-from-lateral-to-vertical-power-delivery-2/) (2026)
- [Murata: 47 µF MLCC in 0402-inch size](https://www.businesswire.com/news/home/20250709615978/en/Murata-Begins-Worlds-First-Mass-Production-of-47F-Multilayer-Ceramic-Capacitor-in-0402-inch-Size) (9 Jul 2025)
- [Murata: voltage characteristics of capacitance](https://article.murata.com/article/voltage-characteristics-of-electrostatic-capacitance) (28 Nov 2012)
- [EEPower: DC bias capacitance loss in high-CV MLCCs](https://eepower.com/technical-articles/high-cv-mlcc-dc-bias-capacitance-loss-explained/) (31 Jul 2019)
- [Kwak and Hubing, Clemson University report CVEL-10-019](https://cecas.clemson.edu/cvel/Reports/CVEL-10-019%20.pdf) (26 Sep 2010)
- [Samsung Electro-Mechanics: MLCCs for AI servers](https://www.samsungsem.com/global/newsroom/news/view.do?id=9286) (21 May 2025) and [MLCC product page](https://samsungsem.com/global/product/passive-component/mlcc.do) (accessed 23 Dec 2026)
- [Murata: how MLCCs are made](https://article.murata.com/article/basics-of-capacitors-3) (28 Jun 2011)
- [Murata: lease of a factory in India](https://corporate.murata.com/en-sg/newsroom/news/company/general/2025/0217) (17 Feb 2025)
- [Business Standard: Murata's Chennai unit](https://www.business-standard.com/companies/news/murata-makes-india-debut-with-chennai-unit-electronics-expansion-125080801204_1.html) (8 Aug 2025)
- [PIB: Electronics Components Manufacturing Scheme factsheet](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/sep/doc_9893_20260917_12411701.pdf) (17 Sep 2026)

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
