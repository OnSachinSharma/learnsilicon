---
title: "Follow the GPU: Nvidia Goes Before Congress Over Where Its AI Chips End Up"
description: "This week Nvidia's Jensen Huang faces three days of questions in Washington about AI chips reaching China despite US export rules. Here is what is happening, what Nvidia changed just before, why memory stocks jumped, and what it all means for VLSI engineers in India."
categories: [industry]
tags: [nvidia, export-controls, ai-chips, hbm, india, semicon-2, careers]
featured: true
---

A GPU does not stop being Nvidia's problem once it leaves the factory. That is the question US lawmakers will press this week, when Nvidia chief executive Jensen Huang spends three days answering questions in Washington about how some of the world's most advanced AI chips may have ended up in China despite US export rules. For anyone who designs, verifies or builds chips, the outcome could shape where those chips can be sold, how they are tracked, and where the next wave of semiconductor jobs appears.

<!--more-->

## The week ahead in Washington

The schedule, as reported by [The Next Web](https://thenextweb.com/news/nvidia-export-compliance-fleet-intelligence-huang-congress) and [TokenPost](https://www.tokenpost.com/news/regulation/64442), runs across three days (all dates US Eastern time):

| Date | Who | What |
| --- | --- | --- |
| Tue 1 Dec | Jensen Huang | Closed-door interview with three House committees: intelligence, foreign affairs, and the select committee on China |
| Wed 2 Dec | Tim Teter, Nvidia general counsel | Follow-up session with the same House panels |
| Thu 3 Dec, 10 a.m. | Jensen Huang | Public hearing of the Senate Banking Committee, titled "Protecting America's AI Advantage: Oversight of U.S. Export Controls" |

Senate Banking chairman Tim Scott [called the hearing on 13 November](https://www.aljazeera.com/news/2026/11/13/nvidias-huang-lutnick-summoned-to-testify-to-us-senate), saying recent reports raised serious national security concerns, and warned of subpoenas if the invitations were refused. Senators are also scrutinising the Commerce Department, which is responsible for granting chip export licences. Because the 3 December hearing starts at 10 a.m. in Washington, it begins at 8:30 p.m. India time.

## Why lawmakers are asking

US rules have limited sales of top-end AI chips to China for several years, and the rules keep getting tighter. Three threads came together this month:

- **Diversion through third parties.** On 17 November the US Justice and Commerce departments [released new details](https://semiengineering.com/chip-industry-week-in-review-165/) of an investigation into Megaspeed. Nvidia had put the company on its do-not-sell list in June 2025, yet its Malaysian arm reportedly received more than $800 million worth of Nvidia AI technology, mostly through other buyers. Nvidia says it has blocked new orders.
- **Licence numbers made public.** US government data [released by a House committee](https://semiengineering.com/chip-industry-week-in-review-165/) show licence requests covering 3.4 million advanced Nvidia and AMD AI chips for China, with more than 879,000 approved. How many actually shipped is not clear.
- **New rules on remote access.** Commerce has [added a rule](https://semiengineering.com/chip-industry-week-in-review-165/) covering access to advanced US AI computing through data centres abroad, with new licence requirements touching Singapore, Malaysia, Thailand, Indonesia and Brazil.

The hearings also follow a turbulent month inside Nvidia: Huang stepped away from the company and was reinstated as CEO on 23 November. Lawmakers want to know who at Nvidia is responsible for making sure its chips stay where the rules allow.

<!--ad-->

## What Nvidia changed just before the hearings

On 30 November, a day before the first session, Nvidia announced a set of compliance changes, [according to The Next Web](https://thenextweb.com/news/nvidia-export-compliance-fleet-intelligence-huang-congress):

- **Chip tracking becomes mandatory for some customers.** Nvidia's Fleet Intelligence software, launched in 2025, lets a customer prove where its GPUs physically are, and those records can feed audits by the Commerce Department. It already covers more than 100,000 data-centre GPUs, and will now be required for cloud companies outside the US that rent out GPU capacity.
- **Checks after shipment.** Nvidia says it will keep visiting customer sites after delivery to confirm that products stay where they are allowed to be.
- **Remote-access rules applied worldwide.** Nvidia will follow the new US remote-access rules in every market, and says it supports putting them into law.
- **New people at the top.** A new chief compliance officer will oversee export and trade compliance and report to both Huang and the board. The chief security officer now reports directly to Huang. A new vice president for global intelligence and national security will lead a team of former government staff who assess the security risk of Nvidia's products and customers.

Whether these steps satisfy Congress is the real question of the week.

## Why memory stocks jumped

Markets did not wait for the hearings. On 30 November, [24/7 Wall St. reported](https://247wallst.com/investing/2026/11/30/sk-hynix-jumps-9-micron-surges-8-as-memory-rally-extends-ahead-of-jensen-huangs-congress-hearings-sandisk-climbs-5/) that SK Hynix rose about 9%, Micron about 8% and Sandisk about 5%. Part of the reason was specific to Korea: SK Hynix doubled its daily share buyback and South Korea activated a market stabilisation fund. The deeper reason is demand. Every AI accelerator needs stacks of high-bandwidth memory (HBM), and KB Securities expects HBM to take 32% of all DRAM wafers in 2027, up from 22%. Memory makers benefit from AI growth whichever company's GPU wins.

## The India angle: building the tools, not just the chips

While Washington argues about where chips go, India is working on making more of them at home. Semicon 2.0, the second phase of the India Semiconductor Mission, has an outlay of ₹1,27,500 crore, about 68% more than the first phase, [reports Communications Today](https://www.communicationstoday.co.in/semicon-2-0-broadens-indias-chip-push-to-equipment-and-materials/). The big change is scope. Phase one mainly funded fabs and packaging plants. Phase two also backs the supply chain behind them:

- **Machines and materials:** research on chip-making equipment, and plants for wafers, photomasks, photoresists, substrates, chemicals and gases. The government says it has received $11-12 billion of investment proposals, and it aims to bring in at least three major equipment makers and five chemicals and gases companies.
- **Applications are open:** the Semicon 2.0 portal opened on 6 November for equipment and materials, new fabs, and assembly and test (ATMP/OSAT) units.
- **People:** the targets include at least 200 chip design companies and startups, and 1 lakh skilled technicians and factory workers.

Tighter US controls make trusted, diversified supply chains more valuable, and India is positioning itself as one of them.

## What it means for VLSI students and engineers

1. **Security is becoming part of the chip.** Proving where a GPU is located depends on secure identity, attestation and telemetry built into the hardware and its firmware. Hardware security, secure boot and on-chip telemetry are growing skill areas for RTL and verification engineers.
2. **Export rules shape the products you design.** Performance limits in export rules have already produced "cut-down" chip variants for some markets. Engineers who understand why a product is binned or capped are more valuable in architecture and product roles.
3. **Memory is a career in its own right.** HBM, advanced packaging and memory interfaces are where much of AI hardware's performance and cost now sit. Physical design, signal integrity and packaging skills are in strong demand.
4. **India's growth is moving beyond design.** With Semicon 2.0 funding equipment, materials, fabs and OSAT units, expect more roles in process, equipment, test and packaging, not only in design centres.

We will update our [News page](/news/) with what comes out of the hearings.

## Sources

- [The Next Web: Nvidia adds GPU tracking and a compliance chief before Huang faces Congress](https://thenextweb.com/news/nvidia-export-compliance-fleet-intelligence-huang-congress) (30 Nov 2026)
- [TokenPost: Senate Banking hearing details](https://www.tokenpost.com/news/regulation/64442) (29 Nov 2026)
- [Al Jazeera: US Senate summons Nvidia's Huang to testify](https://www.aljazeera.com/news/2026/11/13/nvidias-huang-lutnick-summoned-to-testify-to-us-senate) (13 Nov 2026)
- [Semiconductor Engineering: Chip Industry Week in Review](https://semiengineering.com/chip-industry-week-in-review-165/) (20 Nov 2026)
- [24/7 Wall St.: memory stocks rally](https://247wallst.com/investing/2026/11/30/sk-hynix-jumps-9-micron-surges-8-as-memory-rally-extends-ahead-of-jensen-huangs-congress-hearings-sandisk-climbs-5/) (30 Nov 2026)
- [Communications Today: Semicon 2.0 broadens India's chip push](https://www.communicationstoday.co.in/semicon-2-0-broadens-indias-chip-push-to-equipment-and-materials/) (24 Nov 2026)

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
