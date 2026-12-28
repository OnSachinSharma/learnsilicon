---
title: "Selling the Tool Is Only Half of It: The MATCH Act and the Fight Over Servicing Chipmaking Machines in China"
seo_title: "The MATCH Act and Servicing Chip Tools in China"
description: "US defence bill drafts released on 8 December carry the MATCH Act, which would require a licence to service advanced chipmaking tools at Chinese fabs and give allies 150 days to align. We explain why servicing matters as much as sales, why DUV immersion scanners are the focus, and what it means for India."
categories: [industry]
tags: [export-controls, match-act, asml, lithography, duv, semiconductor-equipment, china, netherlands, ndaa, india, careers]
math: true
---

Most debates about chip export controls are about what can be shipped. The bill now heading for a vote in Washington goes further and asks who may keep a machine running once it is already installed. On 8 December, the House and Senate released drafts of the annual US defence authorisation bill, and [both carry identical export-control language](https://thenextweb.com/news/match-act-asml-defence-bill-dutch-minister-washington) drawn from three earlier bills. The one that worries Europe most is the MATCH Act, which would require a licence to service advanced chipmaking equipment at Chinese factories and give US allies 150 days to adopt matching rules. A day later, [ASML said it was concerned](https://abcnews.com/Technology/wireStory/dutch-minister-heads-washington-ditch-bid-halt-ban-138781159) about "unintended consequences", and the Dutch trade minister flew to Washington to argue against it.

<!--more-->

## What happened

The MATCH Act, short for the Multilateral Alignment of Technology Controls on Hardware Act, was [introduced in the House in April](https://www.govinfo.gov/content/pkg/BILLS-119hr8170ih/html/BILLS-119hr8170ih.htm) with bipartisan sponsors, and a [Senate version](https://www.foreign.senate.gov/press/rep/release/risch-ricketts-kim-introduce-match-act-level-the-global-playing-field-for-us-tech) followed. In early December, [Bloomberg reported](https://news.bloombergtax.com/tech-and-telecom-law/congress-moves-closer-to-adopting-tougher-china-ai-chip-curbs) that it and two other measures were being added to the must-pass defence bill. The House Armed Services Committee [released the bill text](https://armedservices.house.gov/news/documentsingle.aspx?DocumentID=6792) on 8 December, and the House Rules Committee [scheduled it](https://rules.house.gov/bill/119/NDAA-FY-27) for 9 December. At the time of writing, neither chamber has passed it.

The two companion measures are the AI Overwatch Act, which would have the Commerce Department refuse licences for the most capable AI chips to companies in China, and the Chip Security Act, which would give Commerce a year to require proof that exported chips were not diverted. We looked at the technology behind that second idea in [Can a GPU prove where it is?](/industry/can-a-gpu-prove-where-it-is/)

Momentum for all three grew after recent Senate hearings on chip diversion and after the Justice Department [unsealed a superseding indictment](https://www.justice.gov/usao-sdny/pr/three-defendants-charged-superseding-indictment-conspiring-divert-us-technology-china) on 8 December. It charges three men with conspiring to route servers built with Nvidia GPUs to China, including orders allegedly placed for Singapore's Megaspeed through front companies. Those are allegations, and the defendants are presumed innocent.

## What the MATCH Act would do

Based on the April bill text and reporting on the December drafts, the main provisions are:

- **Covered equipment.** Tools that China cannot make in volume at a level comparable to the market leader. The bill names "all deep ultraviolet immersion photolithography machines" and certain deposition and etch tools, regardless of performance, and presumes coverage for items under export classifications 3B001, 3B002 and 3B993.
- **Covered facilities.** Advanced-node fabs in China, and all sites linked to named firms such as SMIC, Huawei, Hua Hong, YMTC and CXMT. Fabs in China owned by non-Chinese companies are carved out.
- **Servicing.** The bill defines servicing broadly: installation, repair, software updates, training and troubleshooting, in person or remote. In the April text, servicing at covered facilities needs a licence, with a policy of denial.
- **Allied alignment.** Allies get 150 days to adopt equivalent controls, with a possible one-time 90-day extension. If they do not, the US would apply its own rules to those countries' tools through its foreign direct product rules.
- **Sunset.** The provisions lapse after five years.

The final defence bill text will decide the details, and [earlier reporting](https://news.bloombergtax.com/tech-and-telecom-law/congress-moves-closer-to-adopting-tougher-china-ai-chip-curbs) suggested negotiators had discussed how strictly servicing of tools already installed would be handled. Readers should treat the April text as the baseline, not the final law.

<!--ad-->

## Why servicing is the real lever

A lithography scanner is not a product you install and forget. It is a precision optical and mechanical system that drifts, wears and needs regular calibration to hold overlay and focus within nanometres. Its light source, stages, sensors and software all need maintenance and updates over many years. A fab that cannot get trained engineers, spare modules or software updates for its scanners will see uptime and yield fall over time, even if it already owns the machines.

That is why the bill's definition of servicing is so wide. Shipping restrictions only affect future purchases. A servicing licence affects the installed base, which in China is large: ASML [shipped 48 EUV and 279 DUV systems](https://abcnews.com/Technology/wireStory/dutch-minister-heads-washington-ditch-bid-halt-ban-138781159) worldwide in 2025, and [Bloomberg reports](https://finance.yahoo.com/technology/articles/asml-warns-chip-industry-face-111249349.html) that China was its largest market last year and is expected to be about a fifth of its 2026 revenue.

## Technical background: why DUV immersion is the chokepoint

EUV scanners have never been sold to China. So why does the bill name DUV immersion tools?

The smallest pitch a scanner can print in one exposure follows the Rayleigh criterion:

$$
CD = k_1 \frac{\lambda}{NA}
$$

Here $$CD$$ is the critical dimension (roughly half the line pitch), $$\lambda$$ is the wavelength, $$NA$$ is the numerical aperture of the projection lens, and $$k_1$$ is a process factor with a physical lower limit of 0.25 for a single exposure. An ArF immersion scanner uses $$\lambda = 193$$ nm, and by putting water between the lens and the wafer it reaches $$NA = 1.35$$. At an aggressive $$k_1 = 0.28$$:

$$
CD \approx 0.28 \times \frac{193\ \text{nm}}{1.35} \approx 40\ \text{nm}
$$

That is a minimum pitch of about 80 nm in one exposure. Leading-edge metal and fin layers need pitches well below that. Without EUV, the way down is multipatterning: splitting one dense layer into two, three or four exposures (litho-etch repeats), or using self-aligned double and quadruple patterning, where spacers deposited on a printed line define features at half or a quarter of the original pitch.

This is how fabs can reach 7nm-class density with DUV alone. The cost is that every critical layer needs several exposures, each followed by deposition and etch steps, and each exposure must line up with the previous ones to within a few nanometres. More passes mean more scanner time, so a fab working this way needs more DUV tools for the same output, and it depends heavily on tight overlay. That makes DUV immersion scanners, together with the deposition and etch tools used in spacer patterning, the equipment that most limits a fab without EUV. It also explains why the bill lists those specific tool types, and why it cares about keeping them calibrated.

## Why the Netherlands and ASML object

The Dutch government's objection is less about the goal than about jurisdiction. It already controls ASML's most advanced exports and argues that the US should not be able to impose rules on Dutch-made tools after 150 days. Prime Minister Rob Jetten [called the bill](https://abcnews.com/Technology/wireStory/dutch-minister-heads-washington-ditch-bid-halt-ban-138781159) "extremely ill-advised", and trade minister Sjoerd Sjoerdsma travelled to Washington on 9 December to lobby against it.

ASML's argument, [reported by Bloomberg](https://finance.yahoo.com/technology/articles/asml-warns-chip-industry-face-111249349.html), is that losing oversight of installed machines could encourage China to build its own tools faster and raise the risk of intellectual-property loss, and that the effects would spread across the supply chain. Morningstar estimates [€5-7 billion of ASML's China sales](https://abcnews.com/Technology/wireStory/dutch-minister-heads-washington-ditch-bid-halt-ban-138781159) could be at risk, while noting that strong demand elsewhere could absorb most of those machines. China's foreign ministry said Beijing firmly opposes the measures.

Both sides have a point. Servicing restrictions are powerful exactly because a fab cannot do without them for long. But a policy that pushes China to develop its own scanners, lasers and service capability could, over a decade, weaken the very chokepoint it relies on.

## The India angle

India is not a country of concern under the bill, so Indian fabs and assembly plants are not targeted. The effects are indirect but real.

First, India's fab plans depend on the same toolmakers. Tata Electronics' Dholera fab is being equipped with support from [Japanese suppliers](https://www.socialnews.xyz/2026/12/08/indias-1st-semiconductor-fab-gets-backing-from-global-equipment-makers-ashwini-vaishnaw/) such as Screen Holdings and Tokyo Electron. If some tool demand shifts away from China, delivery slots and field-service engineers may become a little easier to get elsewhere, though ASML has [said](https://thenextweb.com/news/match-act-asml-defence-bill-dutch-minister-washington) it cannot meet all demand in 2027 or 2028 anyway.

Second, the bill shows how much of a fab's value sits in service. India's plans to train technicians and process engineers should include tool maintenance, metrology and equipment software, not only device and process work.

Third, Indian design companies with customers in China should keep watching how US rules on chips, tools and foundry access fit together. We covered the foundry side in our piece on [the November foundry rule and TSMC's China orders](/industry/tsmc-china-orders-16nm-foundry-rule/).

## What it means for VLSI students and engineers

1. **Learn the lithography basics.** The Rayleigh equation, numerical aperture, $$k_1$$, and the difference between LELE and SADP/SAQP come up in process and physical-design interviews.
2. **Multipatterning reaches the layout.** Double-patterning colouring rules, spacer-defined tracks and restricted design rules are why standard-cell libraries at advanced nodes look the way they do. Physical-design engineers work with these constraints every day.
3. **Equipment engineering is a career.** Field-service, applications and equipment-software engineers keep fabs running. As India's fabs come up, these roles will grow alongside design jobs.
4. **Policy is now part of the job.** Engineers who understand export classifications and where their tools and customers sit will be more useful to their companies.

For more background, see our explainer on [High-NA EUV](/industry/high-na-euv-albany-first-light/).

## Sources

- [AP via ABC News: Dutch minister heads to Washington in last-ditch bid to halt ban on selling chip machines to China](https://abcnews.com/Technology/wireStory/dutch-minister-heads-washington-ditch-bid-halt-ban-138781159) (9 Dec 2026)
- [The Next Web: Dutch minister heads to Washington as MATCH Act joins US defence bill](https://thenextweb.com/news/match-act-asml-defence-bill-dutch-minister-washington) (9 Dec 2026)
- [Bloomberg via Yahoo Finance: ASML warns chip industry to face knock-on effect from US curbs](https://finance.yahoo.com/technology/articles/asml-warns-chip-industry-face-111249349.html) (9 Dec 2026)
- [House Armed Services Committee: Rogers releases FY27 NDAA text](https://armedservices.house.gov/news/documentsingle.aspx?DocumentID=6792) (8 Dec 2026)
- [House Rules Committee: H.R. 11244, FY27 NDAA](https://rules.house.gov/bill/119/NDAA-FY-27) (accessed 10 Dec 2026)
- [US Department of Justice, SDNY: Three defendants charged in superseding indictment](https://www.justice.gov/usao-sdny/pr/three-defendants-charged-superseding-indictment-conspiring-divert-us-technology-china) (8 Dec 2026)
- [Bloomberg Tax: Congress moves closer to adopting tougher China AI chip curbs](https://news.bloombergtax.com/tech-and-telecom-law/congress-moves-closer-to-adopting-tougher-china-ai-chip-curbs) (4 Dec 2026)
- [GovInfo: H.R. 8170, MATCH Act, as introduced](https://www.govinfo.gov/content/pkg/BILLS-119hr8170ih/html/BILLS-119hr8170ih.htm) (2 Apr 2026)
- [Senate Foreign Relations Committee: Risch, Ricketts, Kim introduce MATCH Act](https://www.foreign.senate.gov/press/rep/release/risch-ricketts-kim-introduce-match-act-level-the-global-playing-field-for-us-tech) (8 Apr 2026)
- [IANS via Social News XYZ: Global equipment makers back India's first fab](https://www.socialnews.xyz/2026/12/08/indias-1st-semiconductor-fab-gets-backing-from-global-equipment-makers-ashwini-vaishnaw/) (8 Dec 2026)

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
