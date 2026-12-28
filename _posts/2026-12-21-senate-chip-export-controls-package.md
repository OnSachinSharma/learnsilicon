---
title: "The Senate Passes a Chip Export Package: Licences, Location Checks and Allied Tool Curbs in One Bill"
seo_title: "US Senate Chip Export Control Package Explained"
description: "The US Senate has passed, without objection, a package that would write AI chip licensing into law, require location verification on exported accelerators and push allies to curb chipmaking-tool sales and servicing to China. We explain what is in it, how regulators decide which chips count as advanced, and what it means for engineers in India."
categories: [industry]
tags: [export-controls, ai-overwatch-act, chip-security-act, match-act, ai-accelerators, tpp, location-verification, china, entity-list, india, careers]
math: true
---

For most of this year, US chip export controls have been made by the Commerce Department, one rule at a time, and could be changed the same way. That may be about to end. Early on Sunday 20 December the US Senate passed, by unanimous consent, a package that would put the main pieces of AI chip policy into statute. According to the [office of Senator Jim Banks](https://banks.senate.gov/news/press-releases/banks-overwatch-act-passes-the-senate), it is called the Export Controls Modernization Act, and it joins three bills that have been circulating since spring: the AI Overwatch Act, the Chip Security Act and the MATCH Act. The House was due to vote on 21 December. Below we set out what the package does, explain how regulators decide which chips are "advanced", and look at what it means for India and for engineers.

<!--more-->

## What happened

The three bills were meant to travel inside the annual defence authorisation bill. That bill stalled in the Senate, and lawmakers pulled the export measures out and moved them on their own after overnight negotiations, [Bloomberg reported](https://www.spokesman.com/stories/2026/dec/20/ai-chip-export-controls-pass-us-senate-in-measure-/). Unanimous consent means no senator objected; there was no recorded vote. At the time of writing, the combined text had not been published, so the descriptions below come from the sponsors' statements and from Reuters and Bloomberg reporting, not from the final bill.

The House planned to take up the package under suspension of the rules, a fast-track route that needs a two-thirds majority. House Foreign Affairs Committee chairman Brian Mast said he expected quick approval, [Reuters reported](https://www.arabnews.com/world/us-senate-passes-export-control-legislation-amid-nvidia-concerns-3017219). If the House agrees, the package goes to the President. Bloomberg noted that the Senate version is very close to the bills the House had scheduled, which should make that step easier.

## The three parts

**AI Overwatch Act (sponsor: Senator Jim Banks).** This is the licensing piece. Banks's office says it writes into law the current ban on exporting the most capable AI chips to countries of concern and keeps that ban for at least 18 months. Exports of somewhat less capable chips would need a licence, blanket approvals would be prohibited, and before granting such licences Commerce would have to certify to Congress that the sales would not cut into US supply, take up global foundry capacity, break end-use rules or allow unauthorised remote access. The office says it codifies the "H200 rule" that Commerce published in January 2026. Bloomberg reports that one section was narrowed at Lenovo's request so that it applies to Chinese military companies; how far that change reaches will only be clear from the text.

**Chip Security Act (sponsor: Senator Tom Cotton).** Commerce would have to require location verification, or inventory monitoring, on export-controlled advanced chips, and exporters would have to report to the Bureau of Industry and Security (BIS) if chips are diverted or tampered with, according to [Bloomberg](https://www.spokesman.com/stories/2026/dec/20/ai-chip-export-controls-pass-us-senate-in-measure-/) and [Townhall's summary of the sponsors' descriptions](https://townhall.com/news/frank-camp/2026/12/20/after-ndaa-stalls-senate-unanimously-passes-fast-tracked-ai-security-package-n2688399). We explained how a chip can prove its location, using signed round-trip timing to trusted servers, in [Can a GPU prove where it is?](/industry/can-a-gpu-prove-where-it-is/)

**MATCH Act (sponsors: Senators Pete Ricketts and Andy Kim).** This targets the tools that make chips. It restricts sales of key chipmaking equipment to China, requires US permission to service restricted tools there, and presses allies to adopt matching rules. Reuters names ASML's DUV immersion scanners as one target, and a Senate aide told Bloomberg the MATCH language was unchanged from earlier drafts. We covered why servicing matters as much as sales in [our 10 December explainer](/industry/match-act-chipmaking-tool-servicing-ndaa/).

Bloomberg also describes a fourth element, the Blade Act, aimed at stopping foreign adversaries from extracting capabilities from closed US AI models by distillation. That is about software rather than hardware, so we leave it aside here.

## Why it matters

The main change is durability. A Commerce rule can be relaxed by the next rule. A law can only be changed by Congress. Chip companies plan product lines years ahead, and the most important question for them is not where the line sits today but whether it will move. Writing the line into law, and making Commerce report to Congress before approving exceptions, makes it much harder to move.

The package also arrives as enforcement is tightening. A BIS rule [filed on 18 December](https://public-inspection.federalregister.gov/2026-26009.pdf) added 47 entities in 12 destinations to the Entity List, most of them over the diversion of advanced computing hardware, with licence applications reviewed on a presumption of denial. Location checks, licensing and entity listings work together: the first finds diverted chips, the second limits who may buy them, the third shuts out those who were caught.

## Technical background: how a regulator decides a chip is "advanced"

A law that restricts "advanced AI chips" needs a measurable definition. Since October 2023, BIS has used a metric called Total Processing Performance (TPP) for ECCN 3A090. In the regulation's terms it is

$$
\text{TPP} = 2 \times \text{MacTOPS} \times \text{bit length}
$$

where MacTOPS is the chip's peak rate of multiply-accumulate operations on dense data, in units of $$10^{12}$$ per second, and the bit length is the operand width. One multiply-accumulate counts as two operations, which is where the factor of 2 comes from. The chip is assessed at every supported precision and the highest value counts, as [CSET's explainer](https://cset.georgetown.edu/article/bis-2023-update-explainer/) describes.

Multiplying by bit length is a deliberate choice. A tensor core that does twice as many 8-bit operations as 16-bit ones per cycle gets the same TPP at both precisions, so a vendor cannot make a chip look weaker by quoting only its low-precision numbers. Take Nvidia's H100 SXM. Its [datasheet](https://www.nvidia.com/en-us/data-center/h100/) lists 1,979 FP16 tensor teraFLOPS and 3,958 FP8 teraFLOPS, both with structured sparsity; the dense figures are half of those. Then

$$
\text{TPP}_{\text{FP16}} \approx 989.5 \times 16 \approx 15{,}800, \qquad \text{TPP}_{\text{FP8}} \approx 1979 \times 8 \approx 15{,}800
$$

The two values match, as they should. The 2023 rule requires a licence for a data-centre chip when TPP is 4,800 or more, or when TPP is at least 1,600 and *performance density* is at least 5.92. Performance density is TPP divided by the total logic die area in mm², counting on-die cache but not separate memory stacks such as HBM. The density test closes a loophole: without it, a vendor could stay under the TPP line by selling many small chips that together do the same work. By either test, the H100 is well inside the controlled region.

Sponsors say the Overwatch Act defines restricted chips by "objective technical metrics", but which metric and which thresholds it uses will only be known once the text is out. For engineers, TPP is a useful habit of thought anyway: a chip's export class follows from its MAC array width, clock frequency, supported precisions and die area, all of which are fixed early in architecture work.

## The India angle

India is not a country of concern under these rules, but three points deserve attention.

First, compute supply. India's AI Mission buys GPU capacity for researchers and startups through empanelled cloud providers. A law that makes licensing and location checks permanent will add compliance work for any data centre that hosts controlled accelerators, in India as elsewhere, and providers will need to show where their chips are and who uses them.

Second, tools. Tata Electronics' Dholera fab and the other projects under Semicon 2.0 depend on the same equipment makers the MATCH Act covers. Tighter rules on servicing in China do not restrict India, but they show that tool support is a controlled service, and Indian fabs will need clean compliance records with every toolmaker.

Third, design. Indian teams design and verify accelerators and networking chips for global firms. Where a design sits relative to the TPP and density lines affects who the end product can be sold to, and design centres that understand export classification add value to their parent companies.

## What it means for VLSI students and engineers

1. **Learn how throughput is counted.** Peak MAC rate, dense versus sparse figures, and precision scaling come up in architecture interviews, and they now come up in compliance too.
2. **Secure hardware is a growing field.** Location verification needs on-chip roots of trust, signed attestation, secure timers and tamper detection. These are real design problems for hardware-security and SoC engineers.
3. **Area and partitioning carry policy weight.** Performance density links export class to die size and chiplet choices, which is unusual: a floorplan decision can affect where a product may be sold.
4. **Follow the text, not the headlines.** The final bill wording will decide the thresholds and deadlines. Read primary sources such as the Federal Register and the bill text before drawing conclusions.

The House vote is the next step. If the package becomes law, the rules that today shift with each Commerce release will become a fixed part of the industry's planning for years.

## Sources

- [Office of Sen. Jim Banks: Banks' Overwatch Act passes the Senate](https://banks.senate.gov/news/press-releases/banks-overwatch-act-passes-the-senate) (20 Dec 2026)
- [Bloomberg via The Spokesman-Review: AI chip export controls pass US Senate in measure aimed at China](https://www.spokesman.com/stories/2026/dec/20/ai-chip-export-controls-pass-us-senate-in-measure-/) (20 Dec 2026)
- [Reuters via Arab News: US Senate passes export control legislation](https://www.arabnews.com/world/us-senate-passes-export-control-legislation-amid-nvidia-concerns-3017219) (20 Dec 2026)
- [Townhall: After NDAA stalls, Senate unanimously passes fast-tracked AI security package](https://townhall.com/news/frank-camp/2026/12/20/after-ndaa-stalls-senate-unanimously-passes-fast-tracked-ai-security-package-n2688399) (20 Dec 2026)
- [Federal Register public inspection: Additions and Revisions to the Entity List, document 2026-26009](https://public-inspection.federalregister.gov/2026-26009.pdf) (filed 18 Dec 2026)
- [CSET, Georgetown University: explainer on the BIS October 2023 export control update](https://cset.georgetown.edu/article/bis-2023-update-explainer/) (accessed 21 Dec 2026)
- [Nvidia: H100 Tensor Core GPU specifications](https://www.nvidia.com/en-us/data-center/h100/) (accessed 21 Dec 2026)

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
