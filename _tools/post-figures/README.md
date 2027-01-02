# Article figures

`python3 make.py` redraws the figures used in the basics articles (setup and hold, CMOS inverter, chiplets, blocking vs non-blocking, clock domain crossing, bandgap, LDO)
into `assets/img/posts/`. Needs `pip install fonttools brotli`.

- `saqp.py`: quadruple patterning figure for the CXMT article.
- `checkpoint.py`: checkpoint and restart timeline for the Moore Threads cluster article.
- `nand_tools.py`: wafers and bits from a taller NAND stack, for the China fab licence article.
- `korea_price_volume.py`: export value drawn as price times volume, for the Korea chip export article.
- `yttria_wall.py`: what fluorine plasma does to quartz, alumina and yttria, for the yttrium article.
- `three_topics.py`: the figures for the AI and VLSI engineers, CPU/GPU/TPU/NPU, and VLSI vs embedded articles.
- `missing_topics.py` (with `finfet_sky130.json`): figures for the FinFET, HBM, stick diagram and "What is VLSI" articles. `stick_order.py` counts diffusion breaks for every gate order.
- `missing_topics_2.py` (with `abc_recipes.json`): figures for the quantum, Verilog basics, free tools, AI in VLSI, VLSI career and in-memory computing articles.
- `memcmp.py`: the eight clean technical drawings in the memory comparison article and its PDF.
- `sketch.py`: small hand-drawn style SVG kit (wobbly lines, light and dark colours, embedded letters).
- `data.json`: simulated points (ngspice 42, SKY130, typical, 1.8 V, 27 °C) for the graphs.
- `patrick-hand.woff2`: Patrick Hand by Patrick Wagesreiter, SIL Open Font License 1.1 (`OFL.txt`).

Use it for a new article: draw at 560 wide, keep text at size 14 or more so it reads on a phone,
and place it with `<figure class="fig"><img ... alt="..."><figcaption>...</figcaption></figure>`.
