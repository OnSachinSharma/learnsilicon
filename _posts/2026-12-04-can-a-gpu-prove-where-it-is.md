---
title: "Can a GPU Prove Where It Is? The Engineering Behind Chip Location Checks"
description: "Nvidia's chief executive told US senators that servers built with its chips are being smuggled into China, and Congress wants chips that can report their own location. Here is how delay-based location verification works from first principles, where it falls short, and what it means for chip designers in India."
categories: [industry]
tags: [nvidia, export-controls, hardware-security, location-verification, ai-chips, india, careers]
math: true
---

On Thursday, for more than three hours, US senators asked Nvidia's chief executive Jensen Huang one question in many forms: how do the world's most controlled AI chips keep turning up in China? Huang [accepted](https://www.aljazeera.com/news/2026/12/3/nvidia-ceo-jensen-huang-testifies-before-us-senate-key-takeaways) that computers containing Nvidia chips are being smuggled there, while saying the company had not knowingly allowed it and that no single firm can police a supply chain this large. The same day, senators moved to attach a bill to the annual defence act that would require advanced chips to carry location-verification mechanisms before export. Behind the politics is a real engineering question that chip designers will increasingly be asked to answer: can a piece of silicon prove where it is?

<!--more-->

## What happened this week

The Senate Banking Committee hearing on 3 December followed nearly twelve hours of closed-door questioning by House committees earlier in the week, [reported by CBS News](http://www.cbsnews.com/live-updates/jensen-huang-nvidia-testimony-senate-banking-china-ai-chips/). The public session ranged widely, from Nvidia's governance to the administration's role in chip licensing. On export enforcement specifically, [Al Jazeera's summary](https://www.aljazeera.com/news/2026/12/3/nvidia-ceo-jensen-huang-testifies-before-us-senate-key-takeaways) records three points:

- Huang said Nvidia's own investigations had found no evidence that Megaspeed, a Singapore-based company under US investigation, diverted chips to China, though he said Nvidia was still learning about companies linked to it.
- He offered three safeguards: a new chief compliance officer, a board committee on national security and export controls, and technology to help track Nvidia chips.
- The committee authorised its chairman to subpoena Commerce Secretary Howard Lutnick if he does not appear before the panel on 17 December.

Meanwhile, [The Washington Sun reported](https://www.washingtonsun.com/congress/senate-export-controls-ai-chips-bill-trump-huang-nvidia) that a Senate amendment to the National Defense Authorization Act (NDAA) bundles three bills. The AI Overwatch Act would give Congress 30 days to review and block exports of the most advanced AI chips to adversaries. The MATCH Act targets sales of chipmaking equipment. The Chip Security Act would direct the Commerce Department to require location-verification mechanisms on chips before they are exported. The House passed its NDAA without these controls and the White House has not backed the amendment, so the outcome is unsettled.

## Why it matters

Export rules today rely mostly on paperwork: licences, end-user declarations and occasional site visits. That model struggles when a rack of servers can be shipped to a permitted country and then moved again. An [IEEE Spectrum report](https://spectrum.ieee.org/find-my-ai-chip) from November describes a case in which a man was arrested on 1 October over alleged shipments of more than $300 million worth of GPU servers to China using paperwork meant for Malaysia and Singapore.

If the chip itself can report its location, enforcement shifts from trusting documents to measuring physics. For engineers, a legal requirement like this eventually becomes a line in a chip's specification.

<!--ad-->

## The technical background: locating a chip with the speed of light

The approach most studied by researchers is ping-based location verification (PLV). A September report from Georgetown University's [Center for Security and Emerging Technology (CSET)](https://cset.georgetown.edu/publication/tracking-ai-chips/) judged it the most feasible option, ahead of inventory tools, mail-in checks and video inspections. The idea rests on one fact: nothing travels faster than light.

**Step 1: a challenge only the real chip can answer.** A trusted "landmark" server sends the chip a fresh random number (a nonce). The chip signs it with a private key that, ideally, never leaves a protected region of the silicon, and returns the signature. Because the nonce is new each time, the answer cannot be prepared in advance. Because only that chip holds the key, nobody else can answer for it.

**Step 2: turn time into distance.** The landmark measures the round-trip time (RTT). In optical fibre, light travels at roughly

$$
v = \frac{c}{n} \approx \frac{3 \times 10^{8}\ \text{m/s}}{1.47} \approx 2 \times 10^{8}\ \text{m/s}
$$

which is about 200 km per millisecond. The signal must travel out and back, so the chip can be no farther from the landmark than

$$
d_{max} = \frac{v \cdot RTT}{2}
$$

An RTT of 1 ms therefore places the chip within about 100 km of that landmark.

**Step 3: intersect the circles.** Each landmark gives a circle that must contain the chip. With several landmarks in different directions, the chip has to lie where all the circles overlap. This is multilateration, using upper bounds instead of exact ranges.

The elegant part is the security property. Real networks add routing detours, queuing and processing time, so the measured RTT is always longer than the straight-line light time. Delay can be added but never removed. A chip in one city cannot make itself look closer to a landmark in another city, because that would require its signal to beat light.

## Where the method falls short

The same physics that makes PLV secure also limits it. Extra network delay inflates every circle, so the answer is honest but blurry. CSET estimates that landmarks in major data-centre hubs outside the US, China and Russia could reach country-level accuracy, an error radius of about 116 miles, for most chips. Even in the best case, accuracy is unlikely to be better than about 20 miles, which cannot separate two neighbouring data centres run by different companies.

CSET lists further gaps:

- **Silence is ambiguous.** A chip that stops answering may be smuggled, or simply in storage, in transit or switched off.
- **Location is not identity.** PLV shows where a chip sits, not who is renting it. Remote access from an approved site goes unseen.
- **Keys can be attacked.** An adversary with physical access who extracts the signing key could answer from a relay server near a permitted landmark. The whole scheme is only as strong as the hardware that protects the key.
- **Retrofits need cooperation.** Chips already in the field can gain the feature only through firmware updates that each operator must install.

CSET's researchers describe PLV as a tool that generates leads for physical inspections to follow up, not a replacement for them.

Nvidia's current tools sit at the lighter end of this spectrum. Its fleet-management service, [described by the company](https://blogs.nvidia.com/blog/optional-data-center-fleet-management-software) in December 2025, is opt-in, customer-installed and read-only, and Nvidia states that its GPUs have no hardware tracking, kill switches or backdoors. [Tech Times reports](https://www.techtimes.com/articles/331793/20261130/nvidia-chip-tracking-shows-where-gpus-sit-not-who-rents-them-before-jensen-huangs-senate-hearing.htm) that the attestation such schemes rely on is supported only on Nvidia's Blackwell and Vera Rubin generations. The Chip Security Act, if it passes, would decide how far beyond this voluntary model the industry must go.

## The India angle

India is on the receiving end of these chips. According to a [PIB release](https://pib.gov.in/PressReleasePage.aspx?PRID=2245069) from March, more than 38,000 GPUs had been onboarded to the IndiaAI Mission's common compute portal for startups and researchers. If location checks become a condition of export, Indian data centres hosting advanced accelerators would need to keep them online and reachable by landmark servers, and Indian hub cities would be natural sites for those landmarks.

There is also an opportunity on the design side. The same release notes 24 approved projects under the Design Linked Incentive scheme. Hardware roots of trust, key storage and attestation are self-contained, high-value blocks that Indian design teams can build and sell as IP, whatever happens in Washington.

## What it means for VLSI students and engineers

1. **Security is now a datapath, not an afterthought.** Location verification needs a key that never leaves the die, stored in one-time programmable fuses or derived from a physically unclonable function (PUF), plus a signing engine and secure boot. IEEE Spectrum notes that researchers have already built proof-of-concept fingerprints for H200 GPUs from manufacturing variation.
2. **Latency becomes part of the specification.** Every nanosecond the chip spends signing a nonce adds to the RTT and inflates the error circle. A fast, constant-time signing path in hardware directly improves location accuracy, which is a neat example of a policy goal turning into a timing constraint.
3. **Tamper resistance is a verification problem.** If the key can be extracted through side channels or fault injection, the physics guarantee is lost. Side-channel analysis, fault-injection testing and formal checks of security logic are growing specialisations.
Whatever Congress decides, the direction is clear: high-end chips are expected to carry evidence about their own whereabouts, and producing that evidence is a hardware design task.

## Sources

- [Al Jazeera: Nvidia CEO Jensen Huang testifies before US Senate, key takeaways](https://www.aljazeera.com/news/2026/12/3/nvidia-ceo-jensen-huang-testifies-before-us-senate-key-takeaways) (3 Dec 2026)
- [CBS News: Jensen Huang Senate Banking testimony, live updates](http://www.cbsnews.com/live-updates/jensen-huang-nvidia-testimony-senate-banking-china-ai-chips/) (3 Dec 2026)
- [The Washington Sun: Lawmakers look for Trump's approval on stricter AI chip export controls](https://www.washingtonsun.com/congress/senate-export-controls-ai-chips-bill-trump-huang-nvidia) (3 Dec 2026)
- [Tech Times: Nvidia chip tracking shows where GPUs sit, not who rents them](https://www.techtimes.com/articles/331793/20261130/nvidia-chip-tracking-shows-where-gpus-sit-not-who-rents-them-before-jensen-huangs-senate-hearing.htm) (30 Nov 2026)
- [IEEE Spectrum: The race to build a "Find My" for AI chips](https://spectrum.ieee.org/find-my-ai-chip) (9 Nov 2026)
- [CSET: Tracking AI Chips, assessing location verification as an export control enforcement tool](https://cset.georgetown.edu/publication/tracking-ai-chips/) (Sep 2026)
- [PIB: IndiaAI Mission expands AI ecosystem with affordable compute and startup support](https://pib.gov.in/PressReleasePage.aspx?PRID=2245069) (25 Mar 2026)
- [Nvidia: Opt-in Nvidia software enables data center fleet management](https://blogs.nvidia.com/blog/optional-data-center-fleet-management-software) (10 Dec 2025)

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
