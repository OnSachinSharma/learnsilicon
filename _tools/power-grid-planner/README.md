# Power grid planner: source and checks

The page is `/learning/power-grid-planner/` (`learning/power-grid-planner.html`); the tutorial text is in that file.
Styles are the `.pg-*` block at the end of `assets/css/main.css`.

- `engine.js` is the calculation engine (power, closed-form estimates, the mesh solver, "Size it for me").
- `ui.js` is the page UI (inputs, tables, canvas map).
- `assets/js/power-grid-planner.js` is the two joined. After editing either file, rebuild it:

      cat engine.js ui.js > ../../assets/js/power-grid-planner.js

- `test.js` checks the engine against closed-form results (0.0737 square Poisson coefficient,
  the 1/8 strip limit, solver vs series for square and rectangular anisotropic meshes, current
  conservation, the IR/8 rail formula, and P = aCV^2f). Run `node test.js` after any engine change.

Layer values (sheet resistance, minimum width, DC EM limit) are from
`sky130_fd_sc_hd.tlef` in google/skywater-pdk-libs-sky130_fd_sc_hd, nominal corner.
If the tutorial's worked numbers are changed, re-check them in the planner: the text quotes its results.
