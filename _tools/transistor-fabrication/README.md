# How a transistor is made: source of the 3D animator

The page is `/learning/transistor-fabrication/` (`learning/transistor-fabrication.html`).
The words for every step (title, one-line caption, explanation) are in
`_includes/transistor-fabrication-guide.html`. The animator reads them from there, so edit the text
there and not in the JS. The styles are inside the page itself.

`fab.js` is the source of `assets/js/transistor-fabrication.js` (three.js r187, bundled). `update(step, progress, clock)`
draws the model for any moment, so the slider works in both directions. Steps and their lengths are in
`STEPS`, floating labels in `LABELS`, colours in `COL` and `LEGEND`.

Rebuild the bundle:

    npm i three@0.187.0 esbuild
    npx esbuild fab.js --bundle --minify --format=iife --target=es2019 \
        --legal-comments=eof --outfile=../../assets/js/transistor-fabrication.js

Redraw the pictures in `assets/img/transistor-fabrication/` after changing the model (needs Chrome and puppeteer-core):

    node stills.js ../../assets/img/transistor-fabrication

Link to one step: `/learning/transistor-fabrication/#step-spacer`.
