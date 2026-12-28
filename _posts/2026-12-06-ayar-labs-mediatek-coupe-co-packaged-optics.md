---
title: "Light Moves Into the Package: Ayar Labs and MediaTek Tape Out Optical Engines on TSMC's COUPE"
seo_title: "Co-Packaged Optics: Ayar Labs, MediaTek, TSMC COUPE"
description: "Ayar Labs and MediaTek have taped out optical engines on TSMC's COUPE photonics platform, aimed at linking AI accelerators with light instead of copper. We explain why copper is running out of reach, how an optical engine is built, and which skills this shift rewards."
categories: [industry]
tags: [silicon-photonics, co-packaged-optics, tsmc, coupe, mediatek, serdes, interconnect, ai-hardware, packaging, india, careers]
math: true
---

This week two chip companies said they had finished the design of something that, until recently, sat in research papers and conference demos: optical engines meant to sit right beside an AI chip and carry its data as light. Ayar Labs, a silicon photonics start-up, and MediaTek, better known for phone processors, [announced on 2 December](https://ayarlabs.com/news/ayar-labs-and-mediatek-collaborate-to-tape-out-portfolio-of-optical-engines-on-tsmcs-coupe-platform/) that they have taped out a family of these engines on TSMC's COUPE process. A tape-out is not a product, and no customer or volume date was given. But it is a concrete step in a change that will shape how AI systems are built over the next few years, and it touches almost every discipline in chip design, from SerDes to packaging. This piece explains what was announced, why the industry is turning to light, and how the technology works.

<!--more-->

## What was announced

According to the joint release, the portfolio covers three kinds of engine, all built on TSMC's Compact Universal Photonic Engine (COUPE), which joins an electronic die to a photonic die by hybrid bonding:

- engines aligned with **Generation 1** of the Optical Compute Interconnect Multi-Source Agreement (OCI-MSA), tuned for power and switch radix;
- engines targeting **Generation 2** of the same specification, carrying the design to the next SerDes generation;
- **200 Gb/s-per-wavelength** variants using PAM4 signalling over coarse wavelength-division multiplexing (CWDM), aimed at IEEE P802.3dj Ethernet and future bidirectional links.

The engines are designed for both near-packaged optics (NPO), where the optics sit on the board close to the chip, and co-packaged optics (CPO), where they share the chip's package. The division of labour is clear from the release: MediaTek brings SerDes and ASIC design, and Ayar Labs brings optical engine design and manufacturing experience. The next milestone is first silicon for customer evaluation.

The same week brought related news. Avicena, which uses microLEDs rather than lasers for short optical links, [raised more than $100 million](https://avicena.tech/avicena-raises-100-million-series-c-to-accelerate-commercialization-of-microled-optical-interconnects-for-ai-infrastructure/) on 24 November, and the OIF [published its CEI 6.0 agreement](https://www.oiforum.com/oif-publishes-common-electrical-i-o-cei-6-0-ia-with-new-224g-long-reach-and-medium-reach-specifications/) with 224G electrical specifications on 23 November. Electrical and optical interconnect are both moving fast, because both are now limits on AI system performance.

## Why copper is running out of room

A large AI system works only if thousands of accelerators can exchange data quickly. Inside a rack this "scale-up" traffic still runs mostly over copper, and copper has a basic problem: the faster the signal, the more it is attenuated per metre.

Signalling rate and channel loss are tied together. A serial link that sends symbols at a baud rate $$R_s$$ has most of its energy below the Nyquist frequency:

$$
f_N = \frac{R_s}{2}
$$

The 200 Gb/s-per-lane Ethernet project, IEEE P802.3dj, uses PAM4, which carries 2 bits per symbol, at about 106 Gbaud. That puts the Nyquist frequency near 53 GHz, and the project's [objectives](https://grouper.ieee.org/groups/802/3/dj/projdoc/objectives_P802d3dj_240314.pdf) are written around a die-to-die loss budget of at most 40 dB at 53.125 GHz for backplanes. Forty decibels means the signal reaching the receiver has one hundredth of the amplitude that left the transmitter. Recovering it takes heavy equalization, clock recovery and forward error correction, all of which burn power and add latency. Each doubling of lane rate pushes the Nyquist frequency up, loss grows, and the usable copper reach shrinks.

Pluggable optical modules at the front of a switch help with distance, but the signal still has to travel electrically across the board from the chip to the module. A [Tom's Hardware analysis of foundry CPO roadmaps](https://www.tomshardware.com/tech-industry/artificial-intelligence/co-packaged-optics-cpo-foundry-roadmaps-breaking-down-tsmc-intel-samsung-and-globalfoundries-approach-to-next-generation-scale-up-connectivity) describes how, at 200-400 Gb/s per lane, that board trace needs retimers, better materials and more equalization, adding both cost and power. Co-packaged optics shortens the electrical path to a few millimetres and turns the data into light as close to the chip as possible.

<!--ad-->

## Power is the number that matters

Interconnect is judged by energy per bit. Power is simply energy per bit multiplied by bit rate:

$$
P = E_b \times B
$$

The OCI-MSA physical layer [reportedly targets about 3 pJ/bit](https://convergedigest.com/optical-compute-interconnect-v1-0-brings-nrz-dwdm-to-ai-scale-up/). To see why every picojoule counts, take an illustrative switch or accelerator with 100 Tb/s of off-chip bandwidth. At 3 pJ/bit its I/O consumes

$$
P = 3 \times 10^{-12}\,\text{J/bit} \times 100 \times 10^{12}\,\text{bit/s} = 300\,\text{W}
$$

and each additional picojoule per bit adds another 100 W. Multiplied across a data hall, that is why system designers now care as much about the path between chips as about the arithmetic inside them.

## How an optical engine is built

An optical engine has two halves, and COUPE stacks them.

**The photonic integrated circuit (PIC)** guides light in silicon waveguides. Light comes from a laser, usually outside the package because lasers are hard to make in silicon and dislike heat. A modulator writes data onto the light. In TSMC's roadmap this is a **micro-ring modulator**: a tiny ring waveguide that resonates at one wavelength. A voltage shifts that resonance slightly, so the ring passes or absorbs light and encodes bits. Rings are compact and efficient, but their resonance drifts with temperature, so each one needs a heater and a control loop to stay locked. On the receive side, a germanium photodetector turns light back into current.

**The electronic integrated circuit (EIC)** holds the drivers that swing the modulators, the transimpedance amplifiers that turn photocurrent into voltage, the ring-tuning control and the SerDes interface to the host chip. This is classic analog and mixed-signal design.

COUPE bonds the EIC directly onto the PIC with TSMC's SoIC hybrid bonding, so the wires between them are extremely short and have very little capacitance, which saves energy on every bit. According to the [Tom's Hardware roadmap analysis](https://www.tomshardware.com/tech-industry/artificial-intelligence/co-packaged-optics-cpo-foundry-roadmaps-breaking-down-tsmc-intel-samsung-and-globalfoundries-approach-to-next-generation-scale-up-connectivity), TSMC plans COUPE in three stages: a 1.6 Tb/s engine for pluggable modules, a 6.4 Tb/s engine co-packaged with a switch on a substrate, and an exploratory 12.8 Tb/s engine on the processor's interposer. It also shows micro-ring lane speeds rising from 200 Gb/s in 2026 to 400 Gb/s by 2030.

Wavelength-division multiplexing lets one fibre carry several data streams on different colours of light. The OCI-MSA, founded in March 2026 by AMD, Broadcom, Meta, Microsoft, Nvidia and OpenAI, [starts with four wavelengths at 50 Gb/s each](https://www.businesswire.com/news/home/20260312254951/en/Optical-Scale-up-Consortium-Established-to-Create-an-Open-Specification-for-AI-Infrastructure-Led-by-Founding-Members-AMD-Broadcom-Meta-Microsoft-NVIDIA-and-OpenAI) using simple NRZ signalling, giving 200 Gb/s per direction, then moves to bidirectional links for up to 800 Gb/s per fibre, with a roadmap to 3.2 Tb/s. The choice of NRZ is deliberate: it needs little DSP, which keeps energy and latency low for short links inside a cluster.

## Why it matters, and the caveats

A common, multi-vendor optical standard matters because it would let accelerators and switches from different companies talk over light with predictable behaviour, the way Ethernet did for copper. The Ayar Labs and MediaTek portfolio spans both OCI generations and an Ethernet variant, which suggests the partners expect several formats to coexist for a while.

The open problems are real. Co-packaged optics puts lasers, fibres and delicate photonics next to a chip that may dissipate a kilowatt. If an optical engine fails, the whole package may have to be replaced, unlike a pluggable module that can be swapped by hand. Attaching fibres precisely and at high volume, testing photonics at wafer level, and managing ring temperature are all manufacturing challenges that do not appear in a press release. That is why first-silicon evaluation, not tape-out, is the milestone to watch.

## The India angle

Most of India's operational semiconductor projects today are in assembly and test. Micron, Kaynes Semicon, CG Semi and Suchi Semicon all [now have units producing in Gujarat](https://theblunttimes.in/gujarat-emerges-as-semiconductor-hub-four-chip-plants-begin-production/78535/). Co-packaged optics is, at heart, an advanced packaging problem, so the skills these plants build in die attach, substrate handling and test are a foundation for photonics packaging later, even though optical assembly is a step beyond today's work.

On the design side, the Design Linked Incentive scheme has [sanctioned 24 chip design projects](https://www.pib.gov.in/PressNoteDetails.aspx?NoteId=156811&ModuleId=3&reg=3&lang=1), which by January 2026 had completed 16 tape-outs. High-speed SerDes, drivers and receiver front ends are the electronic half of every optical engine, and they are an area where Indian design teams can compete without owning a fab.

## What it means for VLSI students and engineers

1. **Learn high-speed links from first principles.** Nyquist frequency, insertion loss, PAM4 versus NRZ, equalization (CTLE, FFE, DFE) and jitter come up in interviews for SerDes, signal integrity and package design roles.
2. **Analog and mixed-signal design is central.** Modulator drivers, transimpedance amplifiers and ring-tuning loops are analog circuits working at the edge of what CMOS can do. A solid grounding in amplifiers and feedback carries straight over.
3. **Packaging is now part of design.** Hybrid bonding, interposers and thermal behaviour decide whether a CPO product works. Engineers who understand both the die and the package are rare.
4. **Photonics is learnable.** Waveguides, ring resonators and photodetectors can be studied with free tools and textbooks. Even a basic understanding lets an electronics engineer work effectively alongside photonics specialists.

We will follow this story on our [News page](/news/) when first silicon results or customer evaluations are reported.

## Sources

- [Ayar Labs: Ayar Labs and MediaTek collaborate to tape out portfolio of optical engines on TSMC's COUPE platform](https://ayarlabs.com/news/ayar-labs-and-mediatek-collaborate-to-tape-out-portfolio-of-optical-engines-on-tsmcs-coupe-platform/) (2 Dec 2026)
- [Avicena: Avicena raises $100 million Series C](https://avicena.tech/avicena-raises-100-million-series-c-to-accelerate-commercialization-of-microled-optical-interconnects-for-ai-infrastructure/) (24 Nov 2026)
- [OIF: OIF publishes CEI 6.0 IA with new 224G long-reach and medium-reach specifications](https://www.oiforum.com/oif-publishes-common-electrical-i-o-cei-6-0-ia-with-new-224g-long-reach-and-medium-reach-specifications/) (23 Nov 2026)
- [IEEE P802.3dj objectives](https://grouper.ieee.org/groups/802/3/dj/projdoc/objectives_P802d3dj_240314.pdf) (14 Mar 2024)
- [Business Wire: Optical Scale-up Consortium established to create an open specification for AI infrastructure](https://www.businesswire.com/news/home/20260312254951/en/Optical-Scale-up-Consortium-Established-to-Create-an-Open-Specification-for-AI-Infrastructure-Led-by-Founding-Members-AMD-Broadcom-Meta-Microsoft-NVIDIA-and-OpenAI) (12 Mar 2026)
- [Converge Digest: Optical Compute Interconnect v1.0 brings NRZ DWDM to AI scale-up](https://convergedigest.com/optical-compute-interconnect-v1-0-brings-nrz-dwdm-to-ai-scale-up/) (May 2026)
- [Tom's Hardware: Co-packaged optics foundry roadmaps: TSMC, Intel, Samsung and GlobalFoundries](https://www.tomshardware.com/tech-industry/artificial-intelligence/co-packaged-optics-cpo-foundry-roadmaps-breaking-down-tsmc-intel-samsung-and-globalfoundries-approach-to-next-generation-scale-up-connectivity) (accessed 6 Dec 2026)
- [The Blunt Times: Gujarat emerges as semiconductor hub, four chip plants begin production](https://theblunttimes.in/gujarat-emerges-as-semiconductor-hub-four-chip-plants-begin-production/78535/) (5 Dec 2026)
- [PIB: Design Linked Incentive Scheme: Catalyzing India's Semiconductor Design Ecosystem](https://www.pib.gov.in/PressNoteDetails.aspx?NoteId=156811&ModuleId=3&reg=3&lang=1) (4 Jan 2026)

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
