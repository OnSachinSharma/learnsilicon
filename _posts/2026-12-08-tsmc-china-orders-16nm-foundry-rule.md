---
title: "Why TSMC Is Holding Some Chinese Chip Orders: The 16nm Line in America's New Foundry Rule"
description: "A US rule that took effect on 19 November removed two ways for foundries to clear advanced chips from Chinese designers. TSMC has reportedly paused some China orders, and Taiwan's design-service firms are already feeling it. We explain the rule, why 16/14nm and FinFETs are the line, and what Indian designers should check."
categories: [industry]
tags: [export-controls, tsmc, foundry, finfet, china, taiwan, asic, india, careers]
---

For years, a foundry made whatever design it was given, and export questions belonged to the chip's designer and its buyer. That has changed. Under a US rule that took effect on 19 November, a foundry that makes an advanced logic chip for a Chinese designer is presumed to be making a controlled AI chip, and the two routes it used to clear such orders are gone. TSMC has reportedly paused some Chinese orders while licences are sought, and on 8 December Taiwan's [Commercial Times reported](https://www.trendforce.com/news/2026/12/08/news-new-u-s-curbs-hit-taiwans-asic-design-houses-as-tsmc-reportedly-pauses-chinese-shipments-wafer-starts-at-risk-in-1q27) that wafer starts for affected orders could freeze as early as the first quarter of 2027. This piece explains what the rule says, why the line is drawn at 16/14nm and FinFETs, and who gets caught.

<!--more-->

## What happened

The rule is an interim final rule from the US Commerce Department's Bureau of Industry and Security (BIS), titled [*Addressing Remote Access to Advanced Semiconductors*](https://www.govinfo.gov/content/pkg/FR-2026-11-19/html/2026-23529.htm). It was published and took effect on 19 November 2026, with comments open until 19 January 2027. Most attention went to its remote-access part, on data centres abroad that rent AI computing to Chinese firms. The foundry part is the one now hitting factories.

On the day the rule took effect, [Reuters reported](https://www.thestandard.com.hk/innovation/article/349047/TSMC-tightens-China-AI-chip-curbs-as-new-US-rules-close-manufacturing-loophole-sources-say), citing two people familiar with the matter, that TSMC had told Chinese chip designers to stop orders at 16nm and below unless they hold a US export licence. Without one, they would generally be limited to 28nm and 40nm, and only for chips without high-bandwidth memory (HBM) or advanced packaging. TSMC's guidance also called for closer checks on customers' operating locations, parent companies, major shareholders, packaging partners and shipping routes, including orders placed through subsidiaries or intermediaries in Taiwan, the US, Europe, Japan and Southeast Asia.

The Financial Times reported the same day, [as summarised by TrendForce](https://www.trendforce.com/news/2026/11/20/news-tsmc-samsung-reportedly-pause-china-consumer-chip-shipments-under-new-u-s-rules-16nm-orders-affected/), that TSMC and Samsung had suspended some shipments to Chinese customers, and that the effect reached consumer chips such as smartphone processors, not only AI parts. Industry sources expect most phone-chip licences to be granted eventually, but the wait can upset production plans.

Three weeks later the effect is showing up in numbers. Commercial Times reports that Progate Group, a design-service firm in TSMC's Design Center Alliance, saw its November revenue fall 48.6 per cent from a year earlier. Global Unichip had a record month on US customers' in-house chips, but also holds 5nm orders from Chinese carmakers. Xiaomi and several Chinese automotive chip designers are said to be among the affected TSMC customers.

TSMC has not commented publicly. Everything about its customer actions comes from unnamed sources, and should be read that way.

## How the rule works

The mechanism is a presumption. The rule defines an "applicable advanced logic integrated circuit" as a logic chip made at 16/14nm or below, or one that uses non-planar transistors. When a front-end fab or an outsourced assembly and test house (OSAT) ships such a chip, it must presume the chip is a controlled data-centre AI part under export category 3A090.a, unless it can show otherwise.

According to the law firm [Covington's analysis](https://www.cov.com/en/news-and-insights/insights/2026/12/us-department-of-commerce-publishes-interim-final-rule-addressing-remote-access-to-advanced-semiconductors-and-rescinding-the-ai-diffusion-rule), which was published in December, there are three ways to rebut that presumption:

1. **The designer is trusted.** The chip comes from an *approved* IC designer, named on a BIS list, or an *authorised* one, meaning a company headquartered in Taiwan or a closely allied country group and not owned from China or Macau. Reuters reports that the approved list includes Nvidia, AMD, Apple, MediaTek and Realtek, and no mainland Chinese company.
2. **The foundry attests to the design.** The fab confirms facts about the chip, chiefly that its transistor count falls below set limits.
3. **An approved OSAT attests.** A BIS-approved packaging house makes the same confirmation.

The November rule closes routes 2 and 3 for any designer located in, or ultimately owned from, China and the other countries in Country Group D:5, as well as groups D:1 and D:4 and five newly added countries: Brazil, Indonesia, Malaysia, Singapore and Thailand. [Mayer Brown notes](https://www.mayerbrown.com/en/insights/publications/2026/11/bis-extends-chip-controls-to-remote-access-and-tightens-license-requirements) that "located in" reaches design subsidiaries, not only parent companies. Separately, a new licence requirement applies when a fab or OSAT ships such a chip, to any destination, if the designer is neither approved nor authorised.

The important detail is what the rule does *not* contain: a carve-out for chips that are clearly not for data centres. A 5nm phone processor or a 7nm car chip from a Chinese designer now needs a licence on the same footing as an AI accelerator.

<!--ad-->

## Why 16/14nm and FinFETs are the line

The threshold looks arbitrary until you look at transistor history.

In a classic planar MOSFET the gate sits on top of a flat channel. As channels got shorter, the gate lost control over the region far below it, and leakage current rose. The fix was to stand the channel up as a thin vertical fin and wrap the gate around three sides of it. That is the FinFET, a "non-planar" transistor. Intel shipped the first ones at 22nm, and the major foundries introduced them at their 16nm and 14nm nodes. Gate-all-around transistors, now arriving at 2nm, wrap the gate fully around stacked horizontal sheets and are non-planar too.

So "16/14nm or non-planar" is really a way of saying "the FinFET era and everything after it". It is a sensible proxy for capability: competitive AI accelerators are built on non-planar processes, while planar 28nm and 40nm nodes supply most chips for cars, appliances and industry.

Why give a foundry this job at all? Because a foundry sees the physical design and not much else. It receives the layout, makes the masks, and knows the die size, the process and the transistor count. It does not know what the chip will run, or who will end up using it. Transistor count was the one hard number a fab could attest to, which is why it was used as a filter. The November rule says that, for designers in certain countries, regulators no longer trust that filter. A determined designer could split a large accelerator into smaller dies that each pass, then join them in a package elsewhere. Removing the route moves the decision from the fab to the licensing officer.

## Why it matters

**Compliance now sits inside the foundry.** Fabs and OSATs must do the customer diligence that used to belong to exporters of finished systems: who owns the customer, who packages the die, and where the parts go.

**Consumer products pay too.** Phone, car and industrial chips designed in China on FinFET nodes now need licences. Even if approvals come, wafers take months to process and launches are fixed a year ahead, so delay is a real cost.

**Taiwan's design-service firms are in the middle.** Companies such as Progate and Global Unichip turn customers' designs into manufacturable chips at TSMC, and their customer mix now matters as much as their engineering.

**Demand may move to older nodes.** Chinese designers without licences will lean harder on 28nm and above, and on domestic fabs.

## The India angle

India sits on the favourable side of this rule, but Indian teams should still check. India was placed in Country Group A:5 by a [Federal Register notice of 3 August 2018](https://regulations.justia.com/regulations/fedreg/2018/08/03/2018-16691.html), and A:5 is one of the groups whose companies can qualify as *authorised* IC designers. In general, an India-headquartered design company that is not owned from China or Macau should be able to keep taping out FinFET chips at TSMC or Samsung without a licence.

Three cautions apply. First, ownership counts more than address: a design centre in Bengaluru with an ultimate parent in China is treated as a Chinese designer. Second, foundries are now screening shareholders, packaging partners and shipping routes, so startups funded under the Design Linked Incentive scheme should keep their cap tables and supply-chain records clean and easy to show. Third, Mayer Brown reads the rule as setting 31 December 2026 as the deadline for approved-designer applications, after which authorised status depends on having an application pending. Companies relying on authorised status should take legal advice now.


## What it means for VLSI students and engineers

1. **Learn the device story.** Be able to explain why planar MOSFETs gave way to FinFETs and then to gate-all-around transistors: short-channel effects, electrostatic control, leakage. Interviewers ask about it, and regulators now use it too.
2. **Know what your tape-out reveals.** The GDS file, die size, transistor count and package plan you hand to a foundry are now compliance data as well as manufacturing data. Physical design and sign-off engineers should know which of these numbers leave the company and who reads them.
3. **Export classification is a real skill.** ECCNs such as 3A090, country groups and licence exceptions are now part of everyday work at fabless companies. An engineer who can read a BIS notice and explain it is valuable.
4. **Chiplets have a policy side.** Splitting a design into smaller dies helps with yield and cost. It also changes how a product looks to anyone measuring it die by die, which is one reason regulators are watching packaging so closely.

We will follow the licence decisions and the 31 December deadline on our [News page](/news/).

## Sources

- [Federal Register: Addressing Remote Access to Advanced Semiconductors (interim final rule)](https://www.govinfo.gov/content/pkg/FR-2026-11-19/html/2026-23529.htm) (19 Nov 2026)
- [Reuters via The Standard: TSMC tightens China AI chip curbs as new US rules close manufacturing loophole](https://www.thestandard.com.hk/innovation/article/349047/TSMC-tightens-China-AI-chip-curbs-as-new-US-rules-close-manufacturing-loophole-sources-say) (19 Nov 2026)
- [TrendForce: TSMC, Samsung reportedly pause China consumer chip shipments under new US rules](https://www.trendforce.com/news/2026/11/20/news-tsmc-samsung-reportedly-pause-china-consumer-chip-shipments-under-new-u-s-rules-16nm-orders-affected/) (20 Nov 2026)
- [Mayer Brown: BIS extends chip controls to remote access and tightens license requirements](https://www.mayerbrown.com/en/insights/publications/2026/11/bis-extends-chip-controls-to-remote-access-and-tightens-license-requirements) (Nov 2026)
- [Covington: Commerce publishes interim final rule addressing remote access to advanced semiconductors](https://www.cov.com/en/news-and-insights/insights/2026/12/us-department-of-commerce-publishes-interim-final-rule-addressing-remote-access-to-advanced-semiconductors-and-rescinding-the-ai-diffusion-rule) (Dec 2026)
- [TrendForce: US curbs hit ASIC firms as TSMC reportedly halts certain China-bound shipments](https://www.trendforce.com/news/2026/12/08/news-new-u-s-curbs-hit-taiwans-asic-design-houses-as-tsmc-reportedly-pauses-chinese-shipments-wafer-starts-at-risk-in-1q27) (8 Dec 2026)
- [Federal Register: U.S.-India Major Defense Partners, implementation under the EAR](https://regulations.justia.com/regulations/fedreg/2018/08/03/2018-16691.html) (3 Aug 2018)

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
