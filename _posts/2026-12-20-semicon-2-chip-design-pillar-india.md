---
title: "India's New Chip Design Rulebook: What the Semicon 2.0 Design Pillar Offers, and What It Asks"
seo_title: "Semicon 2.0 Chip Design Scheme: Support and Terms"
description: "India has opened applications for the chip design pillar of Semicon 2.0: advances of up to Rs 15 crore for startups, 9 percent of net sales for five years on chips that ship, and a door opened to established Indian firms. We explain the terms, work through the numbers, and look at what it means for VLSI engineers."
categories: [industry]
tags: [india, semicon-2, india-semiconductor-mission, chip-design, fabless, startups, dli, meity, c-dac, eda, careers]
---

India's semiconductor push has so far been told mostly through fabs and assembly plants: Dholera, Sanand, Assam. On 18 December the government turned to the part of the industry where India already has the most people. Union Minister Ashwini Vaishnaw launched the design pillar of Semicon 2.0 in New Delhi and opened applications on the India Semiconductor Mission (ISM) portal, [IANS reported](https://gulfnews.com/world/asia/india/india-aims-to-have-a-global-top-five-semiconductor-design-company-within-10-years-1.500789352). The stated ambition is large: at least one Indian company among the world's five biggest fabless chip firms within ten years. Below we set out what the guidelines offer, work through the numbers, explain why chip design needs such support, and consider what it means for engineers.

<!--more-->

## What was launched

Semicon 2.0 is the second phase of the Semicon India Programme. It was [notified on 31 August](https://newsonair.gov.in/government-notifies-semicon-2-0-scheme-with-1-27-lakh-crore-rupees-outlay/) with an outlay of ₹1,27,500 crore spread across six pillars: design, machines and materials, fabs, assembly and test, R&D, and talent. Guidelines for the equipment, fab and packaging pillars came out on 6 November. Last week's release completes the first four, and applications for all of them are now open.

The design pillar has three routes, according to the guidelines summarised by [IANS](https://gulfnews.com/world/asia/india/india-aims-to-have-a-global-top-five-semiconductor-design-company-within-10-years-1.500789352) and [ThePrint](https://theprint.in/tech/two-japanese-chip-material-makers-commit-to-india-vaishnaw-govt-vcs-to-co-invest-in-design-startups/3130368/):

- **Strategic chips.** IP, chips, SoCs and modules of national importance, such as those for defence, drones and telecom. C-DAC invites bids for these, and the resulting IP is jointly owned by the company and C-DAC.
- **Commercial chips.** IP, chips and SoCs for the open market. Startups and MSMEs can get milestone-linked advances of up to half the project cost or ₹15 crore, whichever is lower. Beyond that, the government will co-invest in equity alongside venture funds. Established companies owned by Indian citizens or Overseas Citizens of India can take equity co-investment or royalty-based financing, repaid at 5 percent of net revenue until the government has recovered 1.5 times its support.
- **Deployment-linked incentive.** For newly launched chips that reach the market, 9 percent of net sales for up to five years, capped at ₹30 crore per application and ₹120 crore per company, including group companies, as [Dataquest](https://www.dqindia.com/news/meity-launches-semicon-20-design-pillar-to-boost-indigenous-chips-12928667) reports.

For commercial projects, the company must be incorporated and headquartered in India, with Indian or OCI ownership and control, and the IP and design files must stay in the country. Shared design infrastructure (EDA tools, IP cores, multi-project wafer runs and post-silicon validation) is offered through the ChipIN Centre, which C-DAC runs.

At the launch, ten startups backed in the first phase showed their chips. They included Netrasemi, whose 12 nm edge-AI chip for on-device video analytics has validated silicon, and optoML, which is building a 12 nm inference chip that computes inside on-chip memory.

## What changed from the first phase

The first-phase Design Linked Incentive scheme, [announced in January 2022](https://pib.gov.in/PressReleasePage.aspx?PRID=1790346), had the same broad shape: up to 50 percent of eligible spending capped at ₹15 crore, and a deployment incentive of 6 to 4 percent of net sales over five years, capped at ₹30 crore. Three differences stand out.

1. **Money arrives first.** Phase one reimbursed costs after they were incurred. Phase two pays advances against agreed milestones. For a startup living from one funding round to the next, the timing matters as much as the amount.
2. **The sales incentive is richer.** A flat 9 percent replaces a rate that fell from 6 to 4 percent, and the company-level cap of ₹120 crore lets a firm claim on up to four products at the full per-application limit.
3. **The door is wider.** Phase one was aimed at startups and MSMEs. Phase two adds established Indian-owned firms, which is where most finished products are likely to come from.

The first phase was small. By [January 2026](https://pib.gov.in/PressReleasePage.aspx?PRID=2219248), 24 startups were supported and had completed 16 tape-outs. ISM's chief executive told ThePrint that 21 startups have raised about ₹1,500 crore from venture investors, and that the government wants about ten times that. The target for the new phase is at least 200 design companies, against 105 in phase one.

<!--ad-->

## Why chip design needs this support: the economics from first principles

Software startups can ship a product with a laptop and a cloud account. A chip startup pays for every attempt in silicon, and it pays long before it sells anything. A typical design flow runs roughly like this:

1. **Specification and architecture.** Decide what the chip does and what it must beat.
2. **RTL design and verification.** Write the logic, then prove it correct. Verification usually takes more engineering effort than design itself, because a bug that reaches silicon cannot be patched.
3. **Physical design.** Turn the netlist into a layout that meets timing, power and manufacturing rules on a specific process.
4. **Tape-out and fabrication.** Send the layout to a foundry. A full mask set at an advanced node is very expensive, so early prototypes usually go on a **multi-project wafer (MPW)** run, where many designs share one mask set and one batch of wafers, and each pays only for its share of the area.
5. **Packaging, test and post-silicon validation.** Check that real silicon behaves like the simulation, across voltage, temperature and process corners.
6. **Customer qualification.** Persuade a system maker to design the chip into a product. In automotive or industrial markets this can take years.

EDA licences, licensed IP blocks and shuttle runs all cost money in steps 2 to 5, and revenue only begins after step 6. That gap is the reason for the two halves of the scheme. The shared infrastructure and seed advances lower the cost of steps 2 to 5. The deployment incentive rewards step 6, which the government cannot buy on a company's behalf. Vaishnaw put the problem plainly at the launch, [telling reporters](https://theprint.in/tech/two-japanese-chip-material-makers-commit-to-india-vaishnaw-govt-vcs-to-co-invest-in-design-startups/3130368/) that replacing an established chip with a new one is always a hard decision for a buyer.

### Working through the numbers

The caps say a lot about the size of company the scheme has in mind. Here is a simple check, using only the published rates.

- **Seed advance.** Half the project cost or ₹15 crore, whichever is lower, means the full ₹15 crore is reached only by a project costing ₹30 crore or more. Smaller projects get half their cost.
- **Deployment incentive.** At 9 percent, the ₹30 crore cap per application is reached at about ₹333 crore of cumulative net sales over five years (30 ÷ 0.09), or roughly ₹67 crore a year. Under the old 6-to-4 percent scheme, assuming an average of about 5 percent, the same cap needed around ₹600 crore. So the new rate reaches the cap on a little over half the sales.
- **Royalty route.** A firm that takes ₹15 crore of support repays ₹22.5 crore (1.5 times), which at 5 percent of net revenue means about ₹450 crore of sales before the obligation ends.

These are our own calculations, not figures from the guidelines, and real claims depend on what counts as eligible sales. The point stands: the scheme pays best for chips that sell in volume.

## The India angle: talent is not the constraint, products are

India already has a large share of the world's chip designers. MeitY Secretary S. Krishnan has said that [more than a fifth of the global chip design workforce](https://www.newsbytesapp.com/news/business/s-krishnan-says-meity-will-help-startups-market-semiconductors/tldr) is in India, and Vaishnaw now wants that share at 40 percent by 2032, [according to The SwipeUp](https://www.theswipeup.com/2026/12/ashwini-vaishnaw-india-needs-to-have.html). But most of those engineers work in design centres of foreign companies, and the IP they create belongs elsewhere. The ownership and IP-in-India conditions are aimed squarely at that gap.

The top-five fabless goal deserves a sober reading. The largest fabless firms built their positions over decades, usually around one product category they came to dominate. An Indian entrant is most likely to get there the same way, through a focused market such as power management, RF, or edge AI, where the ten launch chips already sit. Two practical limits remain. The Tata–PSMC fab at Dholera [will support nodes down to 28 nm](https://pib.gov.in/PressReleasePage.aspx?PRID=2219248), so advanced designs such as the 12 nm chips shown last week will still be made abroad. And the hardest step, being designed in by system makers, is one that no subsidy can fully solve.

## What it means for VLSI students and engineers

1. **Product skills will be in demand.** Startups need people who can carry a chip from specification to qualified silicon, not only those who can do one block. Experience across verification, physical design and post-silicon bring-up becomes valuable.
2. **Post-silicon validation is a gap.** Every funded tape-out needs bring-up, characterisation and test. These are hands-on lab skills that India's service-heavy design industry has produced in small numbers.
3. **Learn the tools you will get.** Students at colleges with ChipIN access should use its EDA tools and MPW runs to take a small design all the way to tape-out.
4. **Watch the follow-through.** The test is not the number of applications but the number of chips in shipping products by 2028 to 2030. The deployment incentive's payouts, once reported, will be the most honest measure of the scheme.

## Sources

- [IANS via Gulf News: India aims to have a global top five semiconductor design company within 10 years](https://gulfnews.com/world/asia/india/india-aims-to-have-a-global-top-five-semiconductor-design-company-within-10-years-1.500789352) (19 Dec 2026)
- [Dataquest: MeitY launches Semicon 2.0 design pillar to boost indigenous chips](https://www.dqindia.com/news/meity-launches-semicon-20-design-pillar-to-boost-indigenous-chips-12928667) (19 Dec 2026)
- [ThePrint: Two Japanese chip material makers commit to India; government and VCs to co-invest in design startups](https://theprint.in/tech/two-japanese-chip-material-makers-commit-to-india-vaishnaw-govt-vcs-to-co-invest-in-design-startups/3130368/) (18 Dec 2026)
- [The SwipeUp: India needs one top-five fabless company within 10 years and 40% of chip designers by 2032](https://www.theswipeup.com/2026/12/ashwini-vaishnaw-india-needs-to-have.html) (18 Dec 2026)
- [News On AIR: Government notifies Semicon 2.0 scheme with Rs 1.27 lakh crore outlay](https://newsonair.gov.in/government-notifies-semicon-2-0-scheme-with-1-27-lakh-crore-rupees-outlay/) (31 Aug 2026)
- [NewsBytes: S Krishnan says MeitY will help startups market semiconductors](https://www.newsbytesapp.com/news/business/s-krishnan-says-meity-will-help-startups-market-semiconductors/tldr) (3 Dec 2026)
- [PIB: Minister interacts with chip design companies approved under the DLI scheme](https://pib.gov.in/PressReleasePage.aspx?PRID=2219248) (27 Jan 2026)
- [PIB: Applications invited under the Design Linked Incentive scheme](https://pib.gov.in/PressReleasePage.aspx?PRID=1790346) (16 Jan 2022)

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
