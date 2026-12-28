---
title: "Germanium Returns for the PMOS: Intel's Nanoribbon Result at IEDM and the Road to Stacked CFETs"
seo_title: "Intel Germanium Nanoribbon PMOS at IEDM 2026"
description: "At IEDM 2026 Intel reports germanium nanoribbon p-channel transistors with a 0.64 nm equivalent oxide thickness, about 230 cm²/V·s hole mobility and lower NBTI than silicon. We explain why germanium's gate stack has been the hard part, and why stacked CFETs give it a second chance."
categories: [vlsi]
tags: [intel, germanium, nanoribbon, gaa, cfet, pmos, gate-stack, eot, nbti, iedm, careers]
math: true
---

Silicon has always had a weak side. Electrons move through it easily, but holes, the carriers in a p-channel transistor, are several times slower, and the PMOS half of every CMOS gate has paid for that in width, area or speed for decades. Germanium does not have this problem: holes move through it faster than through almost any common semiconductor. The obstacle has been the gate stack, the thin insulating layers that sit between the channel and the gate. On Wednesday morning, 16 December, the final day of the IEEE International Electron Devices Meeting (IEDM) in San Francisco, Intel presents [paper 33.1](https://www.blog.baldengineering.com/2026/12/iedm-2026-intel-demonstrates-germanium.html), which claims a germanium nanoribbon PMOS with a gate stack that is both very thin and reliable. Here is what Intel reports, the device physics behind it, and why the company ties it to the stacked transistor it expects to follow today's gate-all-around devices.

<!--more-->

## What Intel is presenting

The paper, "Germanium Nanoribbon PMOS with Reliable and Scaled Gate Stack for Low-Voltage CMOS Technology" by W. Mortelmans and colleagues, sits in Session 33 (advanced devices and process), which opens at 9:00 am Pacific time on 16 December, or 10:30 pm in India, according to a [session guide based on the IEDM programme](https://semihub.io/en/blog/iedm-2026-guide.html). The [IEDM 2026 tip sheet](https://ieee-iedm.org/wp-content/uploads/2026/11/IEDM-2026-Tipsheet-FINAL.pdf) and the figures from the IEDM press kit, as summarised by [BALD Engineering](https://www.blog.baldengineering.com/2026/12/iedm-2026-intel-demonstrates-germanium.html) on 9 December, give these results:

- **Two gate stacks.** One uses an ultra-thin germanium oxynitride (GeON) interfacial layer under hafnium oxide. The other caps the germanium with a thin silicon layer that is then nitrided, so the interface is silicon oxynitride. Both use a TiN metal gate.
- **Equivalent oxide thickness (EOT).** In MOS capacitors the GeON stack reaches 0.48 nm and the silicon-capped stack 0.87 nm, which the tip sheet calls record scaling for germanium. In nanoribbon transistors the GeON stack measures 0.64 nm against 1.00 nm for Intel's silicon nanoribbon reference, a 36 percent reduction.
- **Mobility.** Effective hole mobility in the GeON nanoribbons is about 230 cm²/V·s, roughly three times the silicon reference at a sheet charge of 5 × 10¹² cm⁻².
- **Reliability.** Negative bias temperature instability (NBTI) in the germanium nanoribbons is lower than in silicon at the same oxide field. The tip sheet states the germanium degradation as 40 percent of the silicon figure, while BALD's reading of the press-kit plot is a 40 percent reduction, so the exact margin should be checked against the full paper. In capacitors, the silicon-capped stack improves NBTI by about 100 times under the stated test conditions, at the cost of a thicker EOT.

The tip sheet does not report drive current, subthreshold swing, drain-induced barrier lowering or ribbon dimensions. Those decide whether a device is useful in a circuit, and they are not yet public.

## Why holes are slow in silicon and fast in germanium

Carrier mobility, $$\mu$$, sets how fast carriers drift for a given electric field. At room temperature, bulk silicon's hole mobility is at most about 450 cm²/V·s, against about 1,400 for electrons, according to the [Ioffe Institute's silicon data](https://www.ioffe.ru/SVA/NSM/Semicond/Si/electric.html). For germanium the [same database](https://www.ioffe.ru/SVA/NSM/Semicond/Ge/electric.html) lists hole mobility up to about 1,900 cm²/V·s. The difference comes from the valence band: germanium's holes have a smaller effective mass and scatter less.

Bulk numbers do not carry over directly to a few-nanometre ribbon. In a real transistor the carriers are squeezed against the gate dielectric, where surface roughness and charged defects scatter them, so the effective mobility is far below the bulk value for both materials. That is why Intel's 230 cm²/V·s is the useful figure, and why the comparison is made against silicon ribbons measured the same way.

Industry has already used germanium in a milder form. Silicon-germanium alloys strain PMOS channels and fill source and drain regions in most advanced processes. A pure germanium channel is a larger step.

## The gate-stack problem

To see why EOT matters, start from the inversion charge a gate can induce. Per unit area it is roughly

$$
Q_{inv} \approx C_{ox}\,(V_{GS} - V_T), \qquad C_{ox} = \frac{\varepsilon_{SiO_2}}{\mathrm{EOT}}
$$

EOT is the thickness of silicon dioxide that would give the same capacitance as the real stack. For a stack of an interfacial layer and a high-k film,

$$
\mathrm{EOT} = t_{IL}\,\frac{3.9}{k_{IL}} + t_{HK}\,\frac{3.9}{k_{HK}}
$$

where 3.9 is the relative permittivity of SiO₂. The high-k term can be made small by using hafnium oxide, but the interfacial layer has a low $$k$$ and sits in series, so it often dominates. Current is charge times velocity, and at low supply voltage the overdrive $$V_{GS} - V_T$$ is small, so a thin EOT and a high mobility are the two main ways to keep drive current up. This is the "low-voltage CMOS" in Intel's title.

Germanium's native oxide is the trouble. Unlike SiO₂, germanium dioxide is soluble in water and, when heated in contact with germanium, reacts to form volatile germanium monoxide that leaves the surface and damages the interface. Research groups, such as [Toriumi's at the University of Tokyo](https://www.jstage.jst.go.jp/article/jsssj/33/11/33_622/_article/-char/en), spent years learning to control this reaction. The two common fixes are to nitride the interface, which makes it more stable, or to cover the germanium with a thin silicon cap and build a familiar silicon-based stack on top. Intel's paper tries both and shows the trade-off: GeON gives the thinnest EOT, the silicon cap gives the better reliability.

<!--ad-->

## Why NBTI is the real test

NBTI is a slow drift in a PMOS transistor's threshold voltage when its gate is held negative at elevated temperature, which is the normal on-state of a pull-up device. Holes are trapped in the dielectric and defects form at the interface, the threshold magnitude rises, and the transistor slows over the years of a product's life. Reliability engineers therefore set the highest voltage a device may see, and the limit is often expressed as a maximum oxide field.

This is why EOT scaling is hard. Thinning the dielectric at a fixed voltage raises the field across it, so a stack that looks good on capacitance can fail on lifetime. A result that is thinner than silicon and still degrades less at the same field is the combination that matters, and it is the main claim of the paper.

## Where CFETs come in

A complementary FET (CFET) stacks the n-channel and p-channel transistors vertically instead of placing them side by side, which can roughly halve the footprint of a basic CMOS cell. Intel reported a stacked CFET inverter at a 60 nm contacted poly pitch at IEDM 2023, using backside contacts to reach the lower device, and TSMC and Samsung showed their own stacks at the same meeting, as [IEEE Spectrum reported](https://spectrum.ieee.org/cfet-intel-samsung-tsmc). Experts quoted then expected commercial CFETs seven to ten years later.

Stacking separates the two device types physically, so in principle each tier can use a different channel material. Intel calls this a hybrid-channel CFET, with silicon for the NMOS and germanium for the PMOS, and presents today's result as a credible step towards it. BALD Engineering's assessment is more cautious: contact resistance, variability, circuit performance and manufacturability are all still open, and a threefold mobility gain should not be read as a threefold faster transistor. Germanium's narrow band gap, about 0.66 eV against 1.12 eV for silicon, also raises junction and band-to-band leakage, which matters for standby power.

## The India angle

India has no leading-edge logic fab, and the first commercial fab under construction at Dholera targets mature nodes. The relevant work in India is elsewhere: device modelling, TCAD and reliability teams at global companies' design centres, and device research groups at IITs and IISc, all of which feed process design kits and aging models. When a new channel material arrives, designers see it first as new aging models, new corner definitions and new voltage limits in the PDK. Engineers who understand where those numbers come from will be the ones asked to judge them.

## What it means for VLSI students and engineers

1. **Learn EOT from first principles.** Be able to compute the EOT of a two-layer stack and explain why the interfacial layer dominates. It is a common device-physics interview question.
2. **Understand NBTI and its effect on design.** Aging guard bands, signoff at end-of-life corners and voltage limits all trace back to BTI. Know why PMOS is usually the weaker device.
3. **Separate mobility from performance.** Drive current depends on mobility, EOT, overdrive, series resistance and parasitics. A gain in one term rarely appears in full at circuit level.
4. **Follow CFET.** It changes standard-cell architecture, routing and power delivery together. Our articles on [backside power delivery export rules](/industry/backside-power-delivery-export-controls/) and [TSMC's A14 SRAM cell](/vlsi/tsmc-a14-sram-cell-iedm-2026/) cover the neighbouring pieces of the same roadmap.

The paper is a device result, not a process announcement. It shows that germanium's long-standing gate-stack weakness can be made competitive with silicon on both thickness and reliability in a nanoribbon. Whether it reaches a product depends on data that is not yet public, and on CFETs arriving at all.

## Sources

- [IEEE IEDM 2026 tip sheet, paper 33.1 (Intel)](https://ieee-iedm.org/wp-content/uploads/2026/11/IEDM-2026-Tipsheet-FINAL.pdf) (November 2026, accessed 16 Dec 2026)
- [BALD Engineering: IEDM 2026, Intel demonstrates germanium nanoribbon PMOS with sub-nanometre EOT](https://www.blog.baldengineering.com/2026/12/iedm-2026-intel-demonstrates-germanium.html) (9 Dec 2026)
- [SemiHub: IEDM 2026 programme analysis and session schedule](https://semihub.io/en/blog/iedm-2026-guide.html) (accessed 16 Dec 2026)
- [IEEE Spectrum: Intel, Samsung and TSMC demo 3D-stacked transistors](https://spectrum.ieee.org/cfet-intel-samsung-tsmc) (16 Dec 2023)
- [Ioffe Institute: electrical properties of silicon](https://www.ioffe.ru/SVA/NSM/Semicond/Si/electric.html) (accessed 16 Dec 2026)
- [Ioffe Institute: electrical properties of germanium](https://www.ioffe.ru/SVA/NSM/Semicond/Ge/electric.html) (accessed 16 Dec 2026)
- [A. Toriumi, Interface control of GeO₂/Ge for high-performance Ge CMOS, J. Surf. Sci. Soc. Jpn. 33(11)](https://www.jstage.jst.go.jp/article/jsssj/33/11/33_622/_article/-char/en) (10 Oct 2012)

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
