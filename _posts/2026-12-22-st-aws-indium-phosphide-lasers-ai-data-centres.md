---
title: "The Part Silicon Cannot Make: Why ST and AWS Signed a Multi-Billion-Dollar Deal for Lasers"
seo_title: "Indium Phosphide Lasers: The ST and AWS Deal"
description: "STMicroelectronics has closed its purchase of photonics firm PICadvanced, days after agreeing to supply AWS with indium phosphide lasers for AI data centre links. We explain why silicon cannot make its own light, work through a laser power budget, and look at why these small chips are in short supply."
categories: [industry]
tags: [silicon-photonics, indium-phosphide, lasers, stmicroelectronics, aws, optical-interconnect, co-packaged-optics, bicmos, ai-hardware, india, careers]
math: true
---

A silicon photonics chip can guide light, split it, switch it on and off more than a hundred billion times a second, and detect it at the far end. What it cannot do well is produce it. That gap now carries a multi-billion-dollar contract. On 21 December STMicroelectronics [completed its acquisition of PICadvanced](https://www.globenewswire.com/news-release/2026/12/21/3424879/0/en/stmicroelectronics-expands-silicon-photonics-design-and-development-capabilities-with-closing-of-the-acquisition-of-picadvanced.html), a Portuguese photonics design and test firm. Five days earlier it had [agreed to supply Amazon Web Services with lasers](https://www.globenewswire.com/news-release/2026/12/16/3422337/0/en/stmicroelectronics-further-expands-strategic-engagement-with-amazon-web-services-to-supply-lasers-at-scale-for-cloud-optical-interconnect-deployment-in-ai-data-centers.html) for the optical links inside its AI data centres. Here is what was agreed, why the laser needs a different semiconductor, and how much light one link takes.

<!--more-->

## What happened

**The supply agreement.** ST and AWS signed a multi-year deal, described as worth multiple billions of dollars, for continuous-wave (CW) lasers made in indium phosphide (InP). AWS receives warrants over as many as 13.6 million ST shares, which vest in steps as it buys lasers, so the customer gains a stake in the supplier only by placing orders. Volumes and delivery dates were not given. [Converge Digest](https://convergedigest.com/st-lands-multibillion-dollar-aws-deal-for-inp-lasers/) points out that AWS has not said whether the lasers will go into pluggable modules, external laser units for co-packaged optics, or something else.

**The laser technology.** The InP laser technology itself comes from outside ST. Under an agreement with Almae Technologies of France, [filed with the US SEC](https://www.sec.gov/Archives/edgar/data/932787/000094787126001103/ss7174417_6k-1.htm), it takes on specialist engineers, a sole licence to the technology and the use of Almae's existing manufacturing capacity. High-volume production is planned at ST's site in Tours. This is a transfer of people, rights and capacity, not a purchase of the company. Almae is a [subsidiary of China's Accelink Technologies](https://equalocean.com/news/2026113022423-accelinks-french-unit-proposes-optical-chip-licensing-deal-worth-up-usd-300/amp).

**The platform.** ST has grouped its optical technologies under the name ST Lumiere: InP lasers, silicon photonics (its PIC100 process), BiCMOS for the fast analog circuits (B55X), and microcontrollers for control. PIC100 and B55X already run in volume on 300 mm wafers at Crolles, where ST is also setting up packaging with through-silicon vias. PICadvanced adds optical design and laboratory testing.

## Why silicon cannot make its own light

The reason is in the band structure. A semiconductor emits a photon when an electron drops from the conduction band to the valence band. Energy and momentum must both be conserved, and a photon carries very little momentum. In a **direct bandgap** material such as InP, the lowest conduction band states sit at the same crystal momentum as the highest valence band states, so the electron can drop straight down and emit light. In silicon the two are at different momenta. The electron needs a lattice vibration, a phonon, to make up the difference at the same moment. That three-body event is rare, and most carriers lose their energy as heat first. A [2023 review in *eLight*](https://pmc.ncbi.nlm.nih.gov/articles/PMC9810524) gives this low emission efficiency as the reason on-chip light sources have trailed the rest of silicon photonics.

The bandgap that makes silicon a poor emitter also makes it a good waveguide. The energy of a photon at the common data centre wavelength of 1310 nm is

$$
E = \frac{hc}{\lambda} \approx \frac{1.24\ \text{eV·µm}}{1.31\ \text{µm}} \approx 0.95\ \text{eV}
$$

That is below silicon's gap of about 1.12 eV, so the light passes through without being absorbed.

Why not grow the laser on the silicon wafer? The crystals do not match. InP has a lattice constant of about 5.87 Å and silicon about 5.43 Å, a difference of roughly 8 percent. Growing one directly on the other produces dense crystal defects, and carriers recombine there without giving off light, which costs both efficiency and lifetime. The *eLight* review covers several ways round this, including bonding III-V material onto silicon, but the conventional route is still to build the laser on its own InP wafer and couple its light in.

## CW lasers and EMLs: two ways to send data

There are two mainstream ways to put data on light in a data centre.

An **externally modulated laser (EML)** places the laser and an electro-absorption modulator on one InP chip. It is fast and proven, but every lane needs its own high-speed InP part.

The **CW laser with silicon photonics** route divides the work. The InP device does one simple thing: it shines steadily. The data is written afterwards by modulators in the silicon chip. ST's PIC100 uses Mach-Zehnder modulators with [about 50 GHz of electro-optical bandwidth](https://blog.st.com/pic100). The CW laser is in effect a power supply for photons.

This has two consequences. The laser no longer has to be fast, only powerful, quiet and reliable. And because it is steady, one laser can be split across several lanes. Nokia's [1.6T module data sheet](https://www.nokia.com/asset/f/215574/) shows the effect: four lasers and eight modulators for eight lanes, with optical amplifiers on the chip to restore the signal.

<!--ad-->

## Working out how much light a lane needs

Because losses multiply, engineers add them up in decibels. In dBm, where 0 dBm is 1 mW,

$$
P_{\text{laser}} = P_{\text{lane}} + L_{\text{fibre}} + L_{\text{mod}} + L_{\text{couple}} + 10\log_{10} N
$$

where $$N$$ is the number of lanes sharing a laser. The Nokia sheet lists an average launch power of at least 2 dBm per lane, so we take that as the target. The losses below are our own round numbers for illustration, not any vendor's, and assume no optical amplifier: 1.5 dB out to the fibre, 7 dB through the modulator and waveguides (including the light a modulator blocks when it sends lower levels), and 2 dB from laser to chip. With two lanes per laser the split adds 3 dB:

$$
P_{\text{laser}} = 2 + 1.5 + 7 + 2 + 3 = 15.5\ \text{dBm} \approx 35\ \text{mW}
$$

Sharing across four lanes takes this to about 71 mW. Any loss in the chain also comes straight out of the laser: 1 dB of extra coupling loss demands about 26 percent more optical power.

Now convert it to electricity. If the laser turns 10 percent of its input power into light, 35 mW of light costs about 355 mW of electrical power, or 177 mW per lane. At 200 Gb/s that is

$$
E_b = \frac{0.177\ \text{W}}{200 \times 10^{9}\ \text{bit/s}} \approx 0.9\ \text{pJ/bit}
$$

In our [article on optical engines](/industry/ayar-labs-mediatek-coupe-co-packaged-optics/) we noted a reported target of about 3 pJ/bit for a whole optical link. On these assumptions the light source alone would use nearly a third of it.

## Heat is the laser's enemy

Data from a [2022 paper by Lumentum and Facebook](https://resource.lumentum.com/s3fs-public/technical-library-items/cleo_2022_high_power_cw_laser_for_co-packaged_optics.pdf) shows the difficulty. Their 1310 nm high-power laser needed 99 mA to start lasing at 25 °C, but 150 mA at 50 °C. Over the same range its slope efficiency fell from 0.45 to 0.35 watts of light per ampere. Threshold current is usually modelled as

$$
I_{th}(T) = I_0\, e^{T/T_0}
$$

and those two points give a characteristic temperature $$T_0 = 25/\ln(150/99) \approx 60$$ K. Each additional 10 °C raises the threshold by about 18 percent.

This is why many co-packaged designs keep the laser away from the hot switch or accelerator, in a separate module that feeds light in through fibre.

## Why supply is tight

InP manufacturing is small by silicon standards. A [Tom's Hardware review of the supply chain](https://www.tomshardware.com/tech-industry/photonics/inside-the-indium-phosphide-squeeze-and-the-optical-boom-inp-remains-tightly-constrained-as-the-demand-from-ai-puts-the-entire-supply-chain-under-pressure) in November found the industry still moving from 3-inch to 6-inch wafers, with three substrate suppliers holding most of the market. China refines about 70 percent of the world's indium and has required export licences for InP since February 2025. Lumentum's chief executive said in July that its InP fabs were shipping over 30 percent less than customers wanted.

Against that background, the AWS deal looks like a cloud company reserving scarce capacity early. Laser production has to move from Almae's line to high volume at Tours, and optical chips must be qualified for long service life. ST has not published a date for either. LightCounting, cited in the same review, projected in April that the wider optical shortage would largely clear by the end of 2026, so new capacity may arrive in a different market from the one that prompted it.

## The India angle

India has a foothold on the silicon side of this split. In April MeitY [launched a silicon photonics process design kit and a programmable photonic test engine](https://www.digitalindia.gov.in/press_release/indigenously-developed-silicon-photonics-technology-solutions-launched/) developed at its centre at IIT Madras, intended as a shared national facility.

The ST agreement shows that the light source is a separate capability, with its own materials, epitaxy and reliability work. ST, with decades in silicon, chose to license it and hire the people. Any plan for optical interconnect in India will have to say where the lasers come from.

## What it means for VLSI students and engineers

1. **Learn to do a link budget.** Adding gains and losses in decibels applies to optical, RF and SerDes work alike, and it shows quickly which block deserves your effort.
2. **Analog design surrounds the laser.** A CW laser needs a low-noise current driver, power monitoring and temperature control. The modulator needs a fast driver, and the receiver a transimpedance amplifier.
3. **Revisit band diagrams.** Direct and indirect gaps can feel like exam material. Here they decide which company supplies which part of an AI data centre.
4. **Think in terms of the whole system.** Better coupling saves laser power, which reduces heat, which makes the laser more efficient.

The milestones to look for next are first volume output from Tours, and any word from AWS on where in its network these lasers will sit.

## Sources

- [STMicroelectronics: closing of the PICadvanced acquisition](https://www.globenewswire.com/news-release/2026/12/21/3424879/0/en/stmicroelectronics-expands-silicon-photonics-design-and-development-capabilities-with-closing-of-the-acquisition-of-picadvanced.html) (21 Dec 2026)
- [STMicroelectronics: laser supply agreement with Amazon Web Services](https://www.globenewswire.com/news-release/2026/12/16/3422337/0/en/stmicroelectronics-further-expands-strategic-engagement-with-amazon-web-services-to-supply-lasers-at-scale-for-cloud-optical-interconnect-deployment-in-ai-data-centers.html) (16 Dec 2026)
- [STMicroelectronics, SEC Form 6-K: Almae agreement and ST Lumiere](https://www.sec.gov/Archives/edgar/data/932787/000094787126001103/ss7174417_6k-1.htm) (16 Dec 2026)
- [Converge Digest: ST's AWS deal for InP lasers](https://convergedigest.com/st-lands-multibillion-dollar-aws-deal-for-inp-lasers/) (16 Dec 2026)
- [EqualOcean: Accelink's French unit and its optical chip licensing plan](https://equalocean.com/news/2026113022423-accelinks-french-unit-proposes-optical-chip-licensing-deal-worth-up-usd-300/amp) (30 Nov 2026)
- [Tom's Hardware: the indium phosphide supply squeeze](https://www.tomshardware.com/tech-industry/photonics/inside-the-indium-phosphide-squeeze-and-the-optical-boom-inp-remains-tightly-constrained-as-the-demand-from-ai-puts-the-entire-supply-chain-under-pressure) (26 Nov 2026)
- [Zhou et al., "Prospects and applications of on-chip lasers", *eLight* 3, 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC9810524) (4 Jan 2023)
- [Zhou et al., "High Power CW Laser for Co-Packaged Optics", CLEO 2022, paper SS2D.3](https://resource.lumentum.com/s3fs-public/technical-library-items/cleo_2022_high_power_cw_laser_for_co-packaged_optics.pdf) (2022)
- [ST Blog: PIC100 silicon photonics](https://blog.st.com/pic100) (updated 9 Mar 2026)
- [Nokia: 1.6T DR8 OSFP LPO transceiver data sheet](https://www.nokia.com/asset/f/215574/) (accessed 22 Dec 2026)
- [Digital India, MeitY: silicon photonics solutions launched](https://www.digitalindia.gov.in/press_release/indigenously-developed-silicon-photonics-technology-solutions-launched/) (24 Apr 2026)

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
