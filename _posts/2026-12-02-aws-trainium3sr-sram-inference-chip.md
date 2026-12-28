---
title: "Two Chips, One Answer: Why AWS Built an SRAM Chip Just to Generate Tokens"
seo_title: "AWS Trainium3SR: Why an SRAM Chip for Inference"
description: "Amazon's new Trainium3SR splits AI inference into two jobs and gives the second one to an SRAM-based chip. Here is what was announced, why prefill and decode want different hardware, and what it means for VLSI engineers."
categories: [industry]
tags: [aws, trainium, ai-chips, inference, sram, hbm, memory-wall, careers, india]
math: true
---

When you ask an AI model a question, the answer arrives in two very different phases. First the model reads your whole prompt at once. Then it writes its reply one token at a time, and every single token needs the model's weights to be read from memory again. On 1 December, Amazon Web Services said these two phases are different enough to deserve different silicon. Its new Trainium3SR system runs the first phase on the existing Trainium3 accelerator and hands the second to a new chip that keeps its data in on-chip SRAM instead of external high-bandwidth memory. It is a clear signal of where AI hardware is heading, and it rests on circuit trade-offs every VLSI student learns in their first memory course.

<!--more-->

## What AWS announced

At its re:Invent conference in Las Vegas, Amazon [described Trainium3SR](https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip) as Trainium3 paired with "a new SRAM-based chip" for inference. Trainium3 handles **prefill**, the processing of the prompt, and the new chip handles **decode**, the step-by-step generation of output tokens. Amazon frames the whole thing as two chips, one high-speed scale-out network and one software development kit, so developers see a single system.

The headline result comes from Amazon's own coding model, Ergo. On Trainium3 alone it produces a little over 400 output tokens per second; with Trainium3SR added, Amazon says it reaches up to 2,200, close to five times faster. The system is in limited preview, with more capacity to follow over the next few months.

Amazon's announcement gives no die-level figures. The most detailed numbers come from [The Register](https://www.theregister.com/systems/2026/12/01/the-trainium4-choo-choo-is-still-rolling-down-the-track-with-bigger-promises-than-before/5313830), which quotes Trainium chief architect Ron Diamant as saying each Trn3SR system carries 512 GB of SRAM with about 41 PB/s of aggregate bandwidth. The same report notes that the chip has no HBM at all. AWS has not disclosed the process node, the number of chips per system or the SRAM per chip.

The same day, AWS also [raised its goals](https://www.theregister.com/systems/2026/12/01/the-trainium4-choo-choo-is-still-rolling-down-the-track-with-bigger-promises-than-before/5313830) for the next generation. Trainium4 is now meant to deliver ten times the FP4 compute, five times the memory bandwidth and twice the memory capacity of Trainium3, up from the six-times compute and four-times bandwidth goals [set a year earlier](https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip). It is due in the second half of 2027.

## Not a new idea, but a new step

Splitting inference this way, often called *disaggregated* inference, is not unique to Amazon. In March, AWS and Cerebras [announced a collaboration](https://www.businesswire.com/news/home/20260313406341/en/AWS-and-Cerebras-Collaboration-Aims-to-Set-a-New-Standard-for-AI-Inference-Speed-and-Performance-in-the-Cloud) with exactly this division of labour: Trainium servers for prefill, Cerebras CS-3 systems for decode, linked by AWS's Elastic Fabric Adapter network. The release described prefill as compute-intensive and decode as memory-bandwidth-intensive. Analyst Matt Kimball of Moor Insights & Strategy [told Data Center Knowledge](https://www.datacenterknowledge.com/data-center-chips/aws-fills-ai-chip-gap-with-trainium3sr) that Trainium3SR lets AWS cover the decode side with its own silicon instead of a partner's.

That is the real news. A cloud provider that designs its own chips has decided the decode phase matters enough to justify a separate, specialised piece of silicon.

<!--ad-->

## The technical background: why decode is starved for bandwidth

To see why, compare how much arithmetic each phase does for every byte it reads from memory. Engineers call this ratio **arithmetic intensity**.

In a transformer, most of the work is multiplying activations by weight matrices. For every weight that is fetched, the hardware does one multiply and one add, so two operations.

- **Prefill** processes all the prompt tokens together. If the prompt has a thousand tokens, each weight fetched from memory is reused a thousand times. This is a matrix-matrix multiplication, and the arithmetic units stay busy.
- **Decode** produces one new token per step. Each weight is fetched and used for that one token, then the step repeats. This is essentially a matrix-vector multiplication, with roughly two operations per weight read.

Batching many users together helps, because one weight read can serve every sequence in the batch. But latency targets limit how large a batch can grow, and each sequence also drags along its own key-value (KV) cache, which must be read at every step too.

A simple bound makes the consequence concrete. If a model must read $$W$$ bytes of weights to produce each token, and the memory delivers $$B$$ bytes per second, then one sequence can be generated no faster than

$$
\text{tokens per second} \le \frac{B}{W}
$$

As an illustration, take a dense model with 70 billion parameters stored at 8 bits, so $$W \approx 70$$ GB, running on an accelerator with $$B = 8$$ TB/s of HBM bandwidth. The ceiling is about 114 tokens per second per sequence, no matter how many teraflops the chip has. During decode, most of the compute array sits waiting for memory. This is the "memory wall" we discussed in our [look at the memory boom](/industry/wsts-chip-market-forecast-memory-boom/), seen from the inside of a single chip.

## Why SRAM, and what it costs

There are two ways to raise $$B$$: make external memory faster, or keep the data on the chip.

**HBM** is DRAM. Each bit is stored as charge on a tiny capacitor behind one transistor, the 1T1C cell. That makes it dense and comparatively cheap per bit, but the capacitor must be refreshed, the DRAM is built on its own specialised process, and every access has to leave the logic die, cross an interposer and return.

**SRAM** stores each bit in a pair of cross-coupled inverters with two access transistors, the classic 6T cell. It needs no refresh, it is built in the same logic process as the compute, and it sits micrometres from the multipliers. Thousands of SRAM macros can be read in parallel, which is how a system reaches petabytes per second.

The price is area. A 6T cell is many times larger than a DRAM cell, and at the newest nodes SRAM cells have shrunk much more slowly than logic gates. So capacity per chip is small, and holding a large model takes many chips. The Register's own arithmetic suggests a few gigabytes of SRAM per Trn3SR chip, and it points out that a 1.1-trillion-parameter model like Ergo needs more than 600 GB just for its 4-bit weights, so it likely spans more than one 512 GB system. That turns the network between chips into part of the memory system, which is why AWS stresses its scale-out fabric alongside the silicon.

The split is therefore a trade: HBM-equipped Trainium3 chips do the compute-heavy prefill where capacity matters, and the SRAM chips do the bandwidth-hungry decode where speed matters. The KV cache built during prefill has to move from one to the other over the network, which is one more engineering problem AWS has taken on.

## The India angle

Most of the work that makes a chip like this possible is the kind India already does at scale. SRAM compilers, memory macro design and characterisation, high-speed SerDes and network interfaces, physical design of very large dies, and the verification of all of it are mainstays of chip design centres in Bengaluru, Hyderabad and Noida. The architecture choices AWS describes increase the value of exactly those skills.

Packaging matters too. Large AI systems depend on advanced assembly and test, and India is building that workforce from the ground up. On 1 December, the NIELIT-Infineon Centre of Excellence in Ahmedabad [announced a five-day course](https://www.devdiscourse.com/article/headlines/4014625-gujarat-students-to-receive-specialised-semiconductor-training-at-chandkheda-iti-from-december-14) from 14 to 18 December on assembly, test, marking and packaging, covering die attach, wire bonding, moulding, inspection and cleanroom practice for ITI, diploma and degree students.

## What it means for VLSI students and engineers

1. **Learn memory design properly.** The 6T cell, read and write margins, sense amplifiers, bit-line capacitance and leakage are not textbook leftovers. They decide how fast an AI system answers.
2. **Think in bytes, not just FLOPs.** Arithmetic intensity and bandwidth bounds explain more about AI accelerator design than peak compute figures do. Practise estimating them for any workload you study.
3. **The interconnect is part of the chip.** When a model spans many dies, network and link design become as important as the datapath. Skills in SerDes, signal integrity and network-on-chip design are in demand.
4. **Watch the design tools change.** Amazon also [reports](https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip) that AI chip-design agents produced a circuit nearly 30% more energy efficient in about a week. Engineers who understand both the circuit and the automation will be best placed to judge what such tools produce.

The numbers here are Amazon's own, from a limited preview, and independent benchmarks will tell how they hold up across models. But the direction is clear: inference is no longer one problem, and the chips are starting to reflect that.

## Sources

- [Amazon: Amazon unveils Trainium3SR, a faster AI inference chip, plus new Trainium, Graviton and Nitro advancements](https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip) (1 Dec 2026)
- [The Register: Trainium4 is still on its way, with bigger promises than before](https://www.theregister.com/systems/2026/12/01/the-trainium4-choo-choo-is-still-rolling-down-the-track-with-bigger-promises-than-before/5313830) (1 Dec 2026)
- [Data Center Knowledge: AWS fills AI chip gap with Trainium3SR](https://www.datacenterknowledge.com/data-center-chips/aws-fills-ai-chip-gap-with-trainium3sr) (1 Dec 2026)
- [Business Wire: AWS and Cerebras collaboration on disaggregated inference](https://www.businesswire.com/news/home/20260313406341/en/AWS-and-Cerebras-Collaboration-Aims-to-Set-a-New-Standard-for-AI-Inference-Speed-and-Performance-in-the-Cloud) (13 Mar 2026)
- [ANI via Devdiscourse: semiconductor packaging training at Chandkheda ITI](https://www.devdiscourse.com/article/headlines/4014625-gujarat-students-to-receive-specialised-semiconductor-training-at-chandkheda-iti-from-december-14) (1 Dec 2026)

*Visit us: [learnsilicon.com](https://learnsilicon.com)*
