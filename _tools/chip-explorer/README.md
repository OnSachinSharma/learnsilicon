# 3D chip explorer: source and video renderer

The page is `/learning/chip-explorer/` (`learning/chip-explorer.html`).
The written text for every part is in `_includes/chip-explorer-guide.html`. The viewer reads its
side-panel text from those `<section data-part>` blocks, so edit the text there, not in the JS.

`explorer.js` is the source of `assets/js/chip-explorer.js` (three.js r187 + OrbitControls, bundled).

Rebuild the bundle:

    npm i three@0.187.0 esbuild
    npx esbuild explorer.js --bundle --minify --format=iife --target=es2019 \
        --legal-comments=eof --outfile=../../assets/js/chip-explorer.js

Render GIF/MP4 frames (needs Chrome and puppeteer-core; serve the built page on :8765 first):

    node capture.js digital package 1080 24 out/digital-package
    ffmpeg -framerate 24 -i out/digital-package/f%04d.png -c:v libx264 -pix_fmt yuv420p -crf 20 digital-package.mp4

Views: digital package | floorplan | stack, analog package | floorplan | match.
Opening the page with `?capture=1` hides the controls and exposes `window.chipExplorer.frame(explode, angle, partId)`.
Deep links: `/learning/chip-explorer/#analog-floorplan/a-bgr` opens a view with a part selected.
