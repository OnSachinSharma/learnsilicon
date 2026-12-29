# "How it is made": source of the 3D animators

Two pages share one viewer and one script (`assets/js/transistor-fabrication.js`, three.js r187, bundled):

| Page | Model | Words (titles, one-line captions, explanations) |
|---|---|---|
| `/learning/transistor-fabrication/` | `mosfet.js` | `_includes/transistor-fabrication-guide.html` |
| `/learning/finfet-fabrication/` | `finfet.js` | `_includes/finfet-fabrication-guide.html` |

- `common.js`: drawing helpers, camera, labels and page controls. `main.js` starts the right model from `data-device`.
- `_includes/fab-viewer.html` is the animator box and `_includes/fab-style.html` its styles.
- The animator reads its text from the guide files, so edit the words there and not in the JS.
- `update(step, progress, clock)` draws the model for any moment, so the slider works in both directions.
  Steps and their lengths are in `STEPS`, floating labels in `LABELS`, colours in `COL` and `LEGEND`.
- To add a practical tip to a step, put `<p class="note">...</p>` inside that step's `<section>` in the guide file.

Rebuild the bundle:

    npm i three@0.187.0 esbuild
    npx esbuild main.js --bundle --minify --format=iife --target=es2019 \
        --legal-comments=eof --outfile=../../assets/js/transistor-fabrication.js

Redraw the pictures after changing a model (needs Chrome and puppeteer-core, and the built site on :8765):

    node stills.js mosfet ../../assets/img/transistor-fabrication
    node stills.js finfet ../../assets/img/finfet-fabrication

Link to one step: `/learning/finfet-fabrication/#step-epi`.
