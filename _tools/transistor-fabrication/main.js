// Bundled with esbuild into assets/js/transistor-fabrication.js (see README.md here).
// The page picks its device with <section id="fab" data-device="...">.
import { init } from './common.js';
import mosfet from './mosfet.js';
import finfet from './finfet.js';

const start = () => init({ mosfet, finfet });
if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
