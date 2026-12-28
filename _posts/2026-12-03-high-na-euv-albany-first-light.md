---
title: "First Light in Albany: What High-NA EUV Changes, and What It Costs"
seo_title: "High-NA EUV in Albany: What 0.55 NA Changes"
description: "A publicly owned High-NA EUV scanner in New York has exposed its first wafers. Here is what happened, the optics behind a 0.55 numerical aperture explained from first principles, the trade-offs that come with it, and what it means for VLSI engineers in India."
categories: [industry]
tags: [lithography, euv, high-na, asml, ibm, process-technology, india, careers]
math: true
---

Every transistor on a modern chip begins as a pattern of light. For the past several years the most advanced patterns have been printed with extreme ultraviolet (EUV) light at a wavelength of 13.5 nm, and the industry's next step is a scanner that collects that light through a wider cone of optics. On 30 November, New York State said one of those machines, an ASML TWINSCAN EXE:5200B at the Albany NanoTech Complex, had reached "first light" and printed its first wafers. It is the first High-NA EUV tool in North America that is publicly owned and meant for shared research, not for one company's production line. The milestone is less about this one tool than about the physics it represents, and that physics is worth understanding for anyone who will design chips at the most advanced nodes.

<!--more-->

## What happened in Albany

According to the [New York governor's office](https://www.governor.ny.gov/news/governor-hochul-announces-grand-opening-ny-creates-high-na-euv-lithography-center-advancing), NY Creates and its industry partners ran the first wafers through the EXE:5200B after the system reached first light, meaning its source produced EUV photons that travelled through the optics and exposed resist on a silicon wafer. The centre is part of a $10 billion programme announced in December 2023, with $1 billion from the state and $9 billion from industry. ASML, Tokyo Electron, IBM, Applied Materials and Micron are named as the main partners.

The release is careful about what this does and does not mean. The scanner still has to complete a qualification process before partners can use it, followed by a broader development phase to set up the processes and infrastructure for wider research. The NanoFab Reflection building that houses it is due to be completed in early 2027. ASML's Jim Koonmen described the result as proof that the critical components work and that the system is nearing production readiness, which is not the same as being ready.

[IBM Research](https://research.ibm.com/blog/first-light-brings-high-na-euv-research-to-albany), a lead partner on the site, wrote on 2 December that this was the first time the fully installed system had operated as a whole. IBM notes that Albany received one of the world's first EUV machines in 2014 and that its researchers have spent several years working with High-NA tools at the joint ASML and imec lab in Veldhoven, the Netherlands. Calibration for resolution, pattern fidelity and placement is still in progress.

The tool itself arrived over the summer. When its first modules were delivered in July, the state [described the system](https://governor.ny.gov/news/governor-hochul-announces-worlds-most-advanced-equipment-semiconductor-chip-design-begins) as roughly the size of a double-decker bus, weighing more than 200 tonnes and shipped in 250 crates.

## Why it matters

Only a handful of companies can afford to buy a High-NA scanner and dedicate it to research. A shared, publicly owned tool gives universities, equipment makers, materials suppliers and smaller chip companies a place to develop resists, masks, metrology and process steps for High-NA before they ever touch a production fab. That is how the earlier generation of EUV matured: much of the groundwork was laid in shared research lines, not inside a single company.

It also matters for the roadmap. ASML positions the EXE:5200B for [volume production of sub-2 nm logic and leading-edge DRAM](https://www.asml.com/en/products/euv-lithography-systems/twinscan-exe-5200b). The company first [shipped High-NA modules to Intel](https://www.asml.com/en/news/stories/2024/5-things-high-na-euv) in December 2023. Each new site that learns how to run these tools reduces the risk for everyone who follows.

<!--ad-->

## The technical background: resolution from first principles

The smallest feature a lithography system can print is set by the wavelength of the light and by how wide an angle of light the projection optics can capture. The usual starting point is the Rayleigh criterion for the critical dimension (CD):

$$
CD = k_1 \frac{\lambda}{NA}
$$

Here $$\lambda$$ is the wavelength, $$NA$$ is the numerical aperture of the optics (the sine of the largest collection angle, since the light travels in vacuum), and $$k_1$$ is a process factor that captures everything else: resist chemistry, illumination shape, mask tricks. Practical values of $$k_1$$ sit around 0.3 to 0.4, with a theoretical floor of 0.25 for repeating lines and spaces.

There are only three ways to print smaller features: shorten the wavelength, push $$k_1$$ down, or raise $$NA$$. The industry already made the big wavelength jump, from 193 nm deep ultraviolet to 13.5 nm EUV. High-NA takes the third route, raising NA from 0.33 to 0.55.

Plugging in illustrative numbers with $$k_1 = 0.3$$:

$$
CD_{0.33} = 0.3 \times \frac{13.5}{0.33} \approx 12.3 \text{ nm}, \qquad CD_{0.55} = 0.3 \times \frac{13.5}{0.55} \approx 7.4 \text{ nm}
$$

That matches ASML's own figures closely: about 13 nm for its standard EUV (NXE) tools and 8 nm for the EXE series. ASML says this gives features [1.7 times smaller and transistor density 2.9 times higher](https://www.asml.com/en/news/stories/2024/5-things-high-na-euv) in a single exposure.

The words "single exposure" are the point. Today, when a metal layer needs a pitch finer than a 0.33-NA tool can resolve, the pattern is split across two or more masks and exposures, a family of techniques called multipatterning. Each extra exposure adds cost, cycle time and, crucially, another chance for one pattern to land slightly off from the other. IBM's post makes the same argument: High-NA can print some features in one pass that would otherwise need multipatterning, which can introduce errors.

## What it costs: three trade-offs

A higher NA is not free. Three effects shape how designers and process engineers will live with it.

**1. Shallower focus.** Depth of focus scales roughly as

$$
DOF = k_2 \frac{\lambda}{NA^2}
$$

so moving from 0.33 to 0.55 cuts it to about $$(0.33/0.55)^2 \approx 0.36$$ of its old value, a loss of almost two-thirds. Wafers must be flatter, resists thinner and focus control tighter. IBM lists the narrower process window as one of the main challenges.

**2. Half-size fields.** A wider cone of light would have hit the reflective mask at angles where its reflectivity drops. ASML's answer is [anamorphic optics](https://www.asml.com/en/news/stories/2024/5-things-high-na-euv): the image is shrunk by 4 times in one direction and 8 times in the other, so standard-size masks still work, but each exposure covers only half the usual field. A wafer needs twice as many exposures, and a die larger than the half field has to be stitched from two exposures. For very large AI and server chips, that is a floorplanning problem, not just a fab problem.

**3. Photon shot noise.** At 13.5 nm each photon carries about

$$
E = \frac{hc}{\lambda} = \frac{1240 \text{ eV nm}}{13.5 \text{ nm}} \approx 92 \text{ eV}
$$

roughly 14 times the energy of a 193 nm photon. So for the same dose there are about 14 times fewer photons. At a dose of 50 mJ/cm², a quick calculation gives about 34 photons per square nanometre. An 8 nm by 8 nm contact therefore receives on the order of 2,000 photons, and Poisson statistics put the random variation at about $$1/\sqrt{N} \approx 2\%$$ before the resist adds its own randomness. As features shrink, the photon count per feature falls and these *stochastic* effects grow, producing rough edges, missing contacts and bridges. IBM names stochastic defects and edge-placement error among the problems the Albany partners need to solve, alongside new resists, masks, computational patterning and metrology.

## The India angle

India's first commercial fab, being built by Tata Electronics with Taiwan's PSMC at Dholera, is planned for [28 nm to 110 nm technologies](https://www.tataelectronics.com/semiconductor-fab) at up to 50,000 wafers a month. Those nodes use 193 nm immersion lithography, not EUV, and that is the right fit for the automotive, power, analog and microcontroller products they serve. High-NA is not on India's manufacturing horizon any time soon.

It is very much on India's design horizon. Many of the engineers who will lay out cells, close timing and sign off physical verification for 2 nm and below are in design centres in Bengaluru, Hyderabad and Noida. Design rules shaped by High-NA, such as stitching limits for large dies, tighter tip-to-tip spacing and restricted pattern orientations, will land on their desks first. Process and lithography research is also a real career path for Indian graduates in physics, materials science and electrical engineering, through global equipment makers and research centres.

## What it means for VLSI students and engineers

1. **Learn the Rayleigh equation properly.** CD and depth of focus explain why design rules look the way they do, and why some layers cost more than others.
2. **Understand multipatterning, even if it fades.** Colouring rules and mask decomposition will remain on many layers for years. High-NA reduces them; it does not remove them overnight.
3. **Expect new physical design constraints.** Half-field stitching, stricter layout regularity and stochastic-aware rules will show up in PDKs for the most advanced nodes.
4. **Think statistically.** Shot noise and edge placement error are statistical problems. Engineers comfortable with variability analysis, Monte Carlo and yield models will be in demand in both design and process roles.

First light is an early step, and the Albany tool is a research machine with qualification still ahead. But the physics it carries will decide what the next generation of chips can look like, and much of that will be worked out on shared tools like this one.

## Sources

- [Office of the Governor of New York: Grand opening of NY Creates' High NA EUV Lithography Center](https://www.governor.ny.gov/news/governor-hochul-announces-grand-opening-ny-creates-high-na-euv-lithography-center-advancing) (30 Nov 2026)
- [IBM Research: First light brings High NA EUV research to Albany](https://research.ibm.com/blog/first-light-brings-high-na-euv-research-to-albany) (2 Dec 2026)
- [Office of the Governor of New York: First major components of the High NA EUV system arrive in Albany](https://governor.ny.gov/news/governor-hochul-announces-worlds-most-advanced-equipment-semiconductor-chip-design-begins) (21 Jul 2026)
- [ASML: TWINSCAN EXE:5200B product page](https://www.asml.com/en/products/euv-lithography-systems/twinscan-exe-5200b) (accessed 3 Dec 2026)
- [ASML: 5 things you should know about High NA EUV lithography](https://www.asml.com/en/news/stories/2024/5-things-high-na-euv) (2024)
- [Tata Electronics: Semiconductor foundry, Dholera](https://www.tataelectronics.com/semiconductor-fab) (accessed 3 Dec 2026)

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
