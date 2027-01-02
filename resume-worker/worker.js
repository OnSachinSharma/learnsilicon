// LearnSilicon resume builder: the small server piece.
//
// It runs on Cloudflare Workers (free plan). It also sells the Exclusive PDFs (see "shop" below).
// For the resume builder it does three jobs:
//   1. POST /order     makes a Rs 17 Razorpay order for the payment popup.
//   2. POST /generate  checks the payment is real, then asks Claude to write the resume.
//   3. Keeps the Claude API key and the Razorpay secret away from the public website.
//
// It stores no student details. The only thing it remembers (in the optional USES
// store) is how many resumes each payment id has already made, for 24 hours.
//
// Settings (Cloudflare dashboard > your Worker > Settings > Variables and Secrets):
//   ANTHROPIC_API_KEY    secret   your Claude API key
//   RAZORPAY_KEY_ID      secret   from Razorpay dashboard > Account & Settings > API keys
//   RAZORPAY_KEY_SECRET  secret   same place
//   TEST_CODE            secret   optional: a password that lets you try the builder without paying
//   ALLOWED_ORIGIN       text     https://learnsilicon.com
//   PRICE_PAISE          text     optional, default 1700 (= Rs 17)
//   MODEL                text     optional, default claude-opus-5-5
//   MAX_USES             text     optional, resumes per payment, default 2
// Binding (optional but recommended): a KV namespace bound as USES.
//
// Cloudflare deploys this file by itself after every merge to main (settings: wrangler.jsonc).
// It is one plain file with no packages, so it can also be pasted into the Cloudflare
// dashboard editor in an emergency. That is why it calls the Claude API with fetch().

const ROLES = {
  rtl: "RTL Design Engineer",
  dv: "Design Verification Engineer",
  pd: "Physical Design Engineer",
  dft: "DFT Engineer",
  analog: "Analog Design Engineer",
  layout: "Analog / Custom Layout Engineer",
  fpga: "FPGA / Embedded Hardware Engineer",
};

const LEVELS = {
  student: "Final-year student or fresher (no full-time experience)",
  junior: "0 to 2 years of experience",
  mid: "2 to 5 years of experience",
  senior: "5 or more years of experience",
};

const MAX_PDF_BYTES = 2 * 1024 * 1024;
const MAX_FIELD_CHARS = 4000;

// ---------- the resume shape Claude must return ----------
const str = { type: "string" };
const strList = { type: "array", items: str };
const obj = (props) => ({
  type: "object",
  properties: props,
  required: Object.keys(props),
  additionalProperties: false,
});

const RESUME_SCHEMA = obj({
  name: str,
  headline: str,
  contact: obj({ email: str, phone: str, location: str, links: strList }),
  summary: str,
  skills: { type: "array", items: obj({ group: str, items: strList }) },
  experience: {
    type: "array",
    items: obj({ title: str, org: str, location: str, dates: str, bullets: strList }),
  },
  projects: {
    type: "array",
    items: obj({ title: str, context: str, tools: strList, bullets: strList }),
  },
  education: {
    type: "array",
    items: obj({ degree: str, institution: str, dates: str, score: str }),
  },
  certifications: strList,
  achievements: strList,
  tips: strList,
});

const SYSTEM_PROMPT = `You write one-page resumes for VLSI and semiconductor job seekers in India.
You receive a target role, an experience level, the person's rough notes and, sometimes, their old resume.
Return the resume as JSON in the given schema.

Facts:
- Use only facts found in the notes or the old resume. Never invent a company, project, tool, number, grade, date or certificate.
- Where a strong bullet needs a number the person did not give (coverage %, frequency, area, slack, gate count, team size), write the bullet with a short placeholder in square brackets, such as "[add coverage %]", and add a matching item to tips.
- If notes and old resume disagree, prefer the notes.
- Leave a field as an empty string or empty list when there is nothing true to put there.

Writing:
- headline: the target role plus the main focus, under 12 words, e.g. "Design Verification Engineer | SystemVerilog, UVM, Coverage".
- summary: 2 or 3 lines naming the domain, level, main tools and the target role. No "hardworking", "passionate" or "team player".
- Bullets start with a strong past-tense verb, show what the person did, the method or tool, and a result. One line each where possible, at most two.
- Projects matter most for students and freshers: list them before experience in the person's mind, 2 to 4 bullets each, put the tools in the tools list.
- skills: 3 to 5 groups such as "HDL and languages", "EDA tools", "Concepts", "Scripting". Only skills that also appear in a project or job, or that the person clearly listed.
- Use the keywords recruiters look for in the target role, but only where the facts support them:
  RTL: Verilog, SystemVerilog, FSM, FIFO, CDC, lint, synthesis, STA basics.
  DV: SystemVerilog, UVM, testbench, SVA assertions, functional and code coverage, constrained random.
  PD: floorplan, placement, CTS, routing, STA, timing closure, IR drop, PPA.
  DFT: scan insertion, ATPG, BIST, JTAG, fault coverage, compression.
  Analog: op-amp, LDO, bandgap, PLL, ADC, corners, Monte Carlo.
  Layout: matching, common-centroid, guard rings, DRC, LVS, extraction.
- Keep it to one page: at most 4 projects, 4 jobs, 5 bullets per job, short education lines (degree, college, years, CGPA or %).
- Plain text only, no markdown, no emoji.

tips: 3 to 6 short, specific suggestions for the person to strengthen the resume (missing numbers, a project worth adding, a tool to show in use). Write them as instructions to the person.`;

// ---------- helpers ----------
function cors(env, req) {
  const origin = req.headers.get("Origin") || "";
  const allowed = (env.ALLOWED_ORIGIN || "https://learnsilicon.com").split(",").map((s) => s.trim());
  const ok = allowed.includes(origin) || /^http:\/\/(localhost|127\.0\.0\.1)(:\d+)?$/.test(origin);
  return {
    "Access-Control-Allow-Origin": ok ? origin : allowed[0],
    "Access-Control-Allow-Methods": "POST, OPTIONS",
    "Access-Control-Allow-Headers": "Content-Type",
    "Access-Control-Max-Age": "86400",
    Vary: "Origin",
  };
}

function json(data, status, headers) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { "Content-Type": "application/json", ...headers },
  });
}

function clip(v, n = MAX_FIELD_CHARS) {
  return typeof v === "string" ? v.slice(0, n).trim() : "";
}

async function hmacHex(secret, message) {
  const key = await crypto.subtle.importKey(
    "raw",
    new TextEncoder().encode(secret),
    { name: "HMAC", hash: "SHA-256" },
    false,
    ["sign"]
  );
  const sig = await crypto.subtle.sign("HMAC", key, new TextEncoder().encode(message));
  return [...new Uint8Array(sig)].map((b) => b.toString(16).padStart(2, "0")).join("");
}

function sameText(a, b) {
  if (typeof a !== "string" || typeof b !== "string" || a.length !== b.length) return false;
  let diff = 0;
  for (let i = 0; i < a.length; i++) diff |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return diff === 0;
}

// ---------- 1. make a Razorpay order ----------
async function createOrder(env) {
  if (!env.RAZORPAY_KEY_ID || !env.RAZORPAY_KEY_SECRET) {
    return { status: 503, body: { error: "Payments are not switched on yet." } };
  }
  const amount = parseInt(env.PRICE_PAISE || "1700", 10);
  const res = await fetch("https://api.razorpay.com/v1/orders", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Authorization: "Basic " + btoa(env.RAZORPAY_KEY_ID + ":" + env.RAZORPAY_KEY_SECRET),
    },
    body: JSON.stringify({
      amount,
      currency: "INR",
      receipt: "cv_" + Date.now(),
      notes: { product: "VLSI resume builder" },
    }),
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok || !data.id) {
    console.log("razorpay order failed", res.status, JSON.stringify(data).slice(0, 300));
    return { status: 502, body: { error: "Could not start the payment. Please try again." } };
  }
  return { status: 200, body: { order_id: data.id, key_id: env.RAZORPAY_KEY_ID, amount, currency: "INR" } };
}

// ---------- 2. check the payment ----------
async function checkPayment(env, body) {
  if (env.TEST_CODE && typeof body.test_code === "string" && sameText(body.test_code, env.TEST_CODE)) {
    return { ok: true, id: null };
  }
  const p = body.payment || {};
  const orderId = p.razorpay_order_id;
  const paymentId = p.razorpay_payment_id;
  const signature = p.razorpay_signature;
  if (!orderId || !paymentId || !signature || !env.RAZORPAY_KEY_SECRET) {
    return { ok: false, error: "Payment details are missing." };
  }
  const expected = await hmacHex(env.RAZORPAY_KEY_SECRET, orderId + "|" + paymentId);
  if (!sameText(expected, String(signature))) {
    return { ok: false, error: "We could not confirm this payment." };
  }
  if (env.USES) {
    const used = parseInt((await env.USES.get(orderId)) || "0", 10);
    const max = parseInt(env.MAX_USES || "2", 10);
    if (used >= max) {
      return { ok: false, error: "This payment has already been used for " + max + " resumes." };
    }
  }
  return { ok: true, id: orderId };
}

async function markUsed(env, id) {
  if (!env.USES || !id) return;
  const used = parseInt((await env.USES.get(id)) || "0", 10);
  await env.USES.put(id, String(used + 1), { expirationTtl: 60 * 60 * 24 });
}

// ---------- 3. ask Claude ----------
function buildUserContent(body) {
  const n = body.notes || {};
  const role = ROLES[body.role] || ROLES.rtl;
  const level = LEVELS[body.level] || LEVELS.student;
  const lines = [
    "Target role: " + role,
    "Experience level: " + level,
    clip(body.target, 300) && "Target companies or job post: " + clip(body.target, 300),
    "",
    "Rough notes from the person:",
    "Education:\n" + (clip(n.education) || "(none given)"),
    "Projects:\n" + (clip(n.projects) || "(none given)"),
    "Internships or work experience:\n" + (clip(n.experience) || "(none given)"),
    "Skills and tools:\n" + (clip(n.skills) || "(none given)"),
    "Certifications, achievements, anything else:\n" + (clip(n.other) || "(none given)"),
  ].filter((l) => l !== false && l !== "");
  const oldText = clip(body.resume_text, 12000);
  if (oldText) lines.push("", "Old resume (pasted text):\n" + oldText);

  const content = [];
  if (body.resume_pdf) {
    content.push({
      type: "document",
      source: { type: "base64", media_type: "application/pdf", data: body.resume_pdf },
    });
    lines.push("", "The person's old resume is the attached PDF.");
  }
  lines.push("", "Write the resume now.");
  content.push({ type: "text", text: lines.join("\n") });
  return content;
}

async function askClaude(env, body) {
  const res = await fetch("https://api.anthropic.com/v1/messages", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "x-api-key": env.ANTHROPIC_API_KEY,
      "anthropic-version": "2026-10-21",
      "anthropic-beta": "server-side-fallback-2026-07-01",
    },
    body: JSON.stringify({
      model: env.MODEL || "claude-opus-5-5",
      max_tokens: 16000,
      system: SYSTEM_PROMPT,
      fallbacks: "default",
      output_config: {
        effort: "medium",
        format: { type: "json_schema", schema: RESUME_SCHEMA },
      },
      messages: [{ role: "user", content: buildUserContent(body) }],
    }),
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    console.log("claude error", res.status, JSON.stringify(data).slice(0, 500));
    return { error: res.status === 429 || res.status >= 500 ? "busy" : "failed" };
  }
  if (data.stop_reason === "refusal") return { error: "refused" };
  if (data.stop_reason === "max_tokens") return { error: "failed" };
  const text = (data.content || []).filter((b) => b.type === "text").map((b) => b.text).join("");
  try {
    return { resume: JSON.parse(text), usage: data.usage };
  } catch (e) {
    console.log("bad json from claude", text.slice(0, 300));
    return { error: "failed" };
  }
}

async function generate(env, body) {
  if (!env.ANTHROPIC_API_KEY) return { status: 503, body: { error: "The resume builder is not switched on yet." } };

  const n = body.notes || {};
  const hasNotes = ["education", "projects", "experience", "skills"].some((k) => clip(n[k]).length > 20);
  if (!body.resume_pdf && !clip(body.resume_text) && !hasNotes) {
    return { status: 400, body: { error: "Please upload your old resume or fill in your projects and education." } };
  }
  if (body.resume_pdf) {
    if (typeof body.resume_pdf !== "string" || !/^[A-Za-z0-9+/=]+$/.test(body.resume_pdf)) {
      return { status: 400, body: { error: "The PDF could not be read. Please try another file." } };
    }
    if (body.resume_pdf.length * 0.75 > MAX_PDF_BYTES) {
      return { status: 400, body: { error: "The PDF is larger than 2 MB." } };
    }
  }

  const pay = await checkPayment(env, body);
  if (!pay.ok) return { status: 402, body: { error: pay.error } };

  const out = await askClaude(env, body);
  if (out.error) {
    const msg =
      out.error === "busy"
        ? "The resume writer is busy. Please press Try again in a minute. You will not be charged again."
        : "Something went wrong while writing your resume. Please press Try again. You will not be charged again.";
    return { status: 502, body: { error: msg, retry: true } };
  }
  await markUsed(env, pay.id);
  console.log("resume ok", JSON.stringify(out.usage || {}));
  return { status: 200, body: { resume: out.resume } };
}


// =====================================================================
// Exclusive PDF shop (learnsilicon.com/exclusive/get/)
//   POST /shop/order    {item}            makes a Razorpay order at the price below
//   POST /shop/verify   {item, payment}   checks the payment, returns short-lived download links
//   GET  /shop/file?t=…                   streams one PDF while the link is valid
//
// Prices live HERE (in paise), so nobody can change them in the browser.
// Keep them the same as _data/exclusive.yml.
// When you raise a price, put the lowest price ever charged in earlierPaise. New orders use paise; buyers who
// already paid an older price can still get fresh download links.
// The PDFs stay in Google Drive, in folders shared with the Worker's service account (normally the
// one named by DRIVE_FOLDER below). The Worker finds each one by its file name (the `pdf` of each
// item), so a new PDF needs no id. No PDF, no sale: an order is refused before any payment when a
// file cannot be found.
//   GOOGLE_DRIVE_KEY  secret   the whole JSON key file of a Google service account that the
//                              folder is shared with (Viewer)
//   SHOP_FILES   secret   optional, older way, used first when it has the item:
//                         {"rtl-design-kit":"<drive file id>", "vlsi-tools":"<drive file id>", ...}
//   LINK_SECRET  secret   optional: any long random text used to sign download links
//                         (if missing, RAZORPAY_KEY_SECRET is used)
// =====================================================================
const KIT_IDS = ["rtl-design-kit", "design-verification-kit", "physical-design-kit", "dft-kit", "analog-design-kit", "analog-layout-kit"];
const COURSE_IDS = ["vlsi-career-roadmap", "rtl-to-gdsii", "vlsi-tools", "layout-basics", "analog-design-flow"];
const GUIDE_IDS = ["cmos-inverter", "design-verification", "verilog-fundamentals-complete", "static-timing-analysis", "6t-sram", "dram", "rram", "ai-hardware-foundations", "computer-architecture-riscv", "digital-logic-arithmetic", "design-for-test", "low-power-design"];
// Each PDF's file name in Drive follows its id, except the ones listed here.
const PDF_NAMES = {
  "layout-basics": "layout-course-exclusive.pdf",
  "verilog-fundamentals-complete": "verilog-fundamentals-guide-exclusive.pdf",
};
const SHOP = {};
KIT_IDS.forEach((id) => (SHOP[id] = { paise: 4300, earlierPaise: 3500, files: [id], pdf: id.replace(/-kit$/, "-interview-kit-exclusive.pdf") }));
COURSE_IDS.forEach((id) => (SHOP[id] = { paise: 8300, earlierPaise: 5300, files: [id], pdf: PDF_NAMES[id] || id + "-course-exclusive.pdf" }));
GUIDE_IDS.forEach((id) => (SHOP[id] = { paise: 7400, earlierPaise: 6400, files: [id], pdf: PDF_NAMES[id] || id + "-guide-exclusive.pdf" }));
// Guides with a price of their own (`price:` in _data/exclusive.yml).
SHOP["vlsi-in-60-drawings"] = { paise: 16700, files: ["vlsi-in-60-drawings"], pdf: "vlsi-in-60-drawings-guide-exclusive.pdf" };
SHOP["basic-current-mirror"] = { paise: 9400, files: ["basic-current-mirror"], pdf: "basic-current-mirror-guide-exclusive.pdf" };
SHOP["cascode-current-mirror"] = { paise: 9400, files: ["cascode-current-mirror"], pdf: "cascode-current-mirror-guide-exclusive.pdf" };
SHOP["wide-swing-current-mirror"] = { paise: 9400, files: ["wide-swing-current-mirror"], pdf: "wide-swing-current-mirror-guide-exclusive.pdf" };
SHOP["current-sources"] = { paise: 9400, files: ["current-sources"], pdf: "current-sources-guide-exclusive.pdf" };
SHOP["placement-bundle"] = { paise: 20000, earlierPaise: 12900, files: KIT_IDS };

const LINK_MINUTES = 30;        // how long one download link works
const REDOWNLOAD_DAYS = 30;     // how long after paying a buyer can get fresh links

// One-off live test: set TEST_PRICE_ITEM (e.g. dft-kit) and TEST_PRICE_PAISE (e.g. 100 = Rs 1)
// in the Worker, buy that item once, then DELETE both variables.
function shopPrice(env, id) {
  if (env.TEST_PRICE_ITEM && env.TEST_PRICE_ITEM === id) {
    const p = parseInt(env.TEST_PRICE_PAISE || "100", 10);
    if (p >= 100) return p;
  }
  return SHOP[id].paise;
}

// The least a paid order may have cost for its download to be allowed.
function shopMinPaid(env, id) {
  return Math.min(shopPrice(env, id), SHOP[id].earlierPaise || Infinity);
}

function rzpAuth(env) {
  return "Basic " + btoa(env.RAZORPAY_KEY_ID + ":" + env.RAZORPAY_KEY_SECRET);
}

function b64url(text) {
  return btoa(text).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
}
function unb64url(text) {
  return atob(text.replace(/-/g, "+").replace(/_/g, "/"));
}

// ---------- finding the PDFs in Google Drive ----------
const DRIVE_FOLDER = "01-PAID-current";
const MAX_SHARED_FOLDERS = 8;          // keeps one listing inside the free plan's request limit
const DRIVE_API = "https://www.googleapis.com/drive/v3/files";
const LIST_KEEP_MS = 5 * 60 * 1000;   // reuse the folder listing for this long
const LIST_RETRY_MS = 15 * 1000;      // but look again after this long when a PDF is missing
let driveToken = null;                // { key, value, until }
let driveList = null;                 // { key, at, ids: Map(file name -> id) or null if Drive failed }

function shopFileIds(env) {
  try {
    return JSON.parse(env.SHOP_FILES || "{}") || {};
  } catch (e) {
    console.log("SHOP_FILES is not valid JSON");
    return {};
  }
}

// Google's service account sign-in: a JWT signed with the key, swapped for a one-hour token.
async function googleToken(env) {
  if (driveToken && driveToken.key === env.GOOGLE_DRIVE_KEY && Date.now() < driveToken.until) return driveToken.value;
  const acct = JSON.parse(env.GOOGLE_DRIVE_KEY);
  const pem = acct.private_key.replace(/-----[^-]+-----|\s/g, "");
  const key = await crypto.subtle.importKey(
    "pkcs8",
    Uint8Array.from(atob(pem), (c) => c.charCodeAt(0)),
    { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" },
    false,
    ["sign"]
  );
  const now = Math.floor(Date.now() / 1000);
  const unsigned =
    b64url(JSON.stringify({ alg: "RS256", typ: "JWT" })) + "." +
    b64url(JSON.stringify({
      iss: acct.client_email,
      scope: "https://www.googleapis.com/auth/drive.readonly",
      aud: "https://oauth2.googleapis.com/token",
      iat: now,
      exp: now + 3600,
    }));
  const sig = await crypto.subtle.sign("RSASSA-PKCS1-v1_5", key, new TextEncoder().encode(unsigned));
  const res = await fetch("https://oauth2.googleapis.com/token", {
    method: "POST",
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({
      grant_type: "urn:ietf:params:oauth:grant-type:jwt-bearer",
      assertion: unsigned + "." + b64url(String.fromCharCode(...new Uint8Array(sig))),
    }).toString(),
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok || !data.access_token) throw new Error("google sign-in failed " + res.status + " " + (data.error || ""));
  driveToken = { key: env.GOOGLE_DRIVE_KEY, value: data.access_token, until: Date.now() + 50 * 60 * 1000 };
  return driveToken.value;
}

async function driveQuery(token, q) {
  const files = [];
  let page = "";
  do {
    const params = new URLSearchParams({ q, pageSize: "1000", fields: "nextPageToken,files(id,name,mimeType,sharedWithMeTime)", orderBy: "modifiedTime desc" });
    if (page) params.set("pageToken", page);
    const res = await fetch(DRIVE_API + "?" + params, { headers: { Authorization: "Bearer " + token } });
    if (!res.ok) throw new Error("drive list failed " + res.status);
    const data = await res.json();
    files.push(...(data.files || []));
    page = data.nextPageToken || "";
  } while (page);
  return files;
}

// Every PDF shared with the service account, as a Map of file name -> Drive id: those inside any
// shared folder (and the folders inside it), then those shared one by one. DRIVE_FOLDER is read
// first, then the folder shared longest ago; the first copy of a name wins, so something shared
// later can add a PDF but never replace one. Archive folders are skipped: they hold old editions.
async function readDrive(env) {
  const token = await googleToken(env);
  const folderType = "application/vnd.google-apps.folder";
  const shared = await driveQuery(token, "sharedWithMe and trashed = false and (mimeType = '" + folderType + "' or mimeType = 'application/pdf')");
  const usable = (f) => f.mimeType === folderType && !/archive/i.test(f.name);
  const roots = shared
    .filter(usable)
    .sort((a, b) => (b.name === DRIVE_FOLDER) - (a.name === DRIVE_FOLDER) || (a.sharedWithMeTime || "").localeCompare(b.sharedWithMeTime || ""))
    .slice(0, MAX_SHARED_FOLDERS);
  const ids = new Map();
  const add = (files) => files.forEach((f) => f.mimeType === "application/pdf" && !ids.has(f.name) && ids.set(f.name, f.id));
  for (const root of roots) {
    let level = [root];
    for (let depth = 0; depth < 4 && level.length; depth++) {
      const inside = level.map((f) => "'" + f.id + "' in parents").join(" or ");
      const found = await driveQuery(token, "trashed = false and (" + inside + ")");
      add(found);   // newest first, so within one folder the latest file of a name is kept
      level = found.filter(usable);
    }
  }
  add(shared);
  if (!roots.length && !ids.size) throw new Error("nothing is shared with the service account");
  console.log("drive:", roots.length, "shared folders,", ids.size, "PDFs");
  return ids;
}

// The folder listing, or null when Drive is not set up or not answering.
async function drivePdfs(env, maxAgeMs) {
  if (!env.GOOGLE_DRIVE_KEY) return null;
  if (driveList && driveList.key === env.GOOGLE_DRIVE_KEY && Date.now() - driveList.at < maxAgeMs) return driveList.ids;
  let ids = null;
  try {
    ids = await readDrive(env);
  } catch (e) {
    console.log("drive folder not read:", e && e.message);
  }
  driveList = { key: env.GOOGLE_DRIVE_KEY, at: Date.now(), ids };
  return ids;
}

async function driveIdByName(env, id) {
  const pdf = SHOP[id] && SHOP[id].pdf;
  if (!pdf) return "";
  for (const age of [LIST_KEEP_MS, LIST_RETRY_MS]) {
    const ids = await drivePdfs(env, age);
    if (ids && ids.has(pdf)) return ids.get(pdf);
  }
  return "";
}

// Which of these PDFs cannot be found anywhere?
async function missingPdfs(env, ids) {
  const listed = shopFileIds(env);
  const missing = [];
  for (const id of ids) if (!listed[id] && !(await driveIdByName(env, id))) missing.push(id);
  return missing;
}

// The PDF itself: by its SHOP_FILES id if it has one, otherwise (or if that fails) by its name.
async function fetchPdf(env, id) {
  const good = (res) => res.ok && !(res.headers.get("Content-Type") || "").includes("text/html");
  const listedId = shopFileIds(env)[id];
  if (listedId) {
    const res = await fetch(
      "https://drive.usercontent.google.com/download?id=" + encodeURIComponent(listedId) + "&export=download&confirm=t"
    );
    if (good(res)) return res;
    console.log("drive download failed", id, res.status, res.headers.get("Content-Type"));
  }
  const driveId = await driveIdByName(env, id);
  if (driveId) {
    const res = await fetch(DRIVE_API + "/" + encodeURIComponent(driveId) + "?alt=media", {
      headers: { Authorization: "Bearer " + (await googleToken(env)) },
    });
    if (good(res)) return res;
    console.log("drive api download failed", id, res.status);
  }
  return null;
}

async function shopOrder(env, body) {
  if (!env.RAZORPAY_KEY_ID || !env.RAZORPAY_KEY_SECRET) {
    return { status: 503, body: { error: "Payments are not switched on yet." } };
  }
  const item = SHOP[body.item];
  if (!item) return { status: 400, body: { error: "Unknown item." } };
  const missing = await missingPdfs(env, item.files);
  if (missing.length) {
    console.log("order refused, no PDF for", missing.join(", "));
    return { status: 503, body: { error: "This PDF is not available right now, so we have not taken any payment. Please try again later." } };
  }
  const res = await fetch("https://api.razorpay.com/v1/orders", {
    method: "POST",
    headers: { "Content-Type": "application/json", Authorization: rzpAuth(env) },
    body: JSON.stringify({
      amount: shopPrice(env, body.item),
      currency: "INR",
      receipt: ("ex_" + body.item).slice(0, 26) + "_" + Date.now().toString(36),
      notes: { item: body.item, email: clip(body.email, 120) },
    }),
  });
  const data = await res.json().catch(() => ({}));
  if (res.status === 401) {
    console.log("razorpay auth failed");
    return { status: 401, body: { error: "Payments are not set up correctly yet. Please try again later." } };
  }
  if (!res.ok || !data.id) {
    console.log("shop order failed", res.status, JSON.stringify(data).slice(0, 300));
    return { status: 500, body: { error: "Could not start the payment. Please try again." } };
  }
  return { status: 200, body: { order_id: data.id, key_id: env.RAZORPAY_KEY_ID, amount: data.amount, currency: "INR" } };
}

async function shopVerify(env, body, origin) {
  if (!env.RAZORPAY_KEY_SECRET) return { status: 503, body: { error: "Payments are not switched on yet." } };
  const p = body.payment || {};
  const orderId = p.razorpay_order_id, paymentId = p.razorpay_payment_id, signature = p.razorpay_signature;
  if (!orderId || !paymentId || !signature) return { status: 400, body: { error: "Payment details are missing." } };

  // 1. The signature proves this payment id belongs to this order.
  const expected = await hmacHex(env.RAZORPAY_KEY_SECRET, orderId + "|" + paymentId);
  if (!sameText(expected, String(signature))) {
    return { status: 400, body: { error: "We could not confirm this payment." } };
  }
  // 2. Ask Razorpay what the order was for and whether it is fully paid.
  const res = await fetch("https://api.razorpay.com/v1/orders/" + encodeURIComponent(orderId), {
    headers: { Authorization: rzpAuth(env) },
  });
  const order = await res.json().catch(() => ({}));
  if (!res.ok) {
    console.log("shop order lookup failed", res.status);
    return { status: 500, body: { error: "Could not check the payment right now. Please press Try again.", retry: true } };
  }
  const itemId = order.notes && order.notes.item;
  const item = SHOP[itemId];
  if (!item || order.status !== "paid" || order.amount_paid < shopMinPaid(env, itemId)) {
    return { status: 400, body: { error: "This payment is not complete yet. If money was taken, write to us with your payment ID." } };
  }
  if (Date.now() / 1000 - order.created_at > REDOWNLOAD_DAYS * 86400) {
    return { status: 410, body: { error: "This download has expired. Write to us with your payment ID and we will help." } };
  }

  // 3. Make one short-lived signed link per PDF.
  const missing = await missingPdfs(env, item.files);
  if (missing.length) {
    console.log("paid, but no PDF for", missing.join(", "));
    return { status: 500, body: { error: "Your payment is confirmed, but the file is not ready. Please press Get my download again in a few minutes, or write to us with your payment ID.", paid: true } };
  }
  const secret = env.LINK_SECRET || env.RAZORPAY_KEY_SECRET;
  const exp = Math.floor(Date.now() / 1000) + LINK_MINUTES * 60;
  const links = [];
  for (const f of item.files) {
    const payload = b64url(JSON.stringify({ f, o: orderId, e: exp }));
    const sig = await hmacHex(secret, "file|" + payload);
    links.push({ file: f, url: origin + "/shop/file?t=" + payload + "." + sig });
  }
  return { status: 200, body: { item: itemId, payment_id: paymentId, expires_in_minutes: LINK_MINUTES, links } };
}

async function shopFile(env, url) {
  const t = url.searchParams.get("t") || "";
  const [payload, sig] = t.split(".");
  const secret = env.LINK_SECRET || env.RAZORPAY_KEY_SECRET;
  const text = (msg, status) => new Response(msg, { status, headers: { "Content-Type": "text/plain; charset=utf-8" } });
  if (!payload || !sig || !secret) return text("This download link is not valid.", 400);
  if (!sameText(await hmacHex(secret, "file|" + payload), sig)) return text("This download link is not valid.", 403);
  let data;
  try { data = JSON.parse(unb64url(payload)); } catch (e) { return text("This download link is not valid.", 400); }
  if (Date.now() / 1000 > data.e) {
    return text("This download link has expired. Go back to the LearnSilicon page where you paid and press Download again.", 410);
  }
  const res = await fetchPdf(env, data.f);
  if (!res) return text("Sorry, the file could not be fetched right now. Please try again in a minute, or write to way2learnsilicon@gmail.com.", 502);
  return new Response(res.body, {
    status: 200,
    headers: {
      "Content-Type": "application/pdf",
      "Content-Disposition": 'attachment; filename="learnsilicon-' + data.f + '.pdf"',
      "Cache-Control": "private, no-store",
    },
  });
}

// ---------- router ----------
export default {
  async fetch(req, env) {
    const headers = cors(env, req);
    if (req.method === "OPTIONS") return new Response(null, { status: 204, headers });
    const path = new URL(req.url).pathname.replace(/\/+$/, "");
    if (req.method === "GET" && path === "/shop/file") {
      try {
        return await shopFile(env, new URL(req.url));
      } catch (e) {
        console.log("shop file error", e && e.stack);
        return new Response("Something went wrong. Please try again.", { status: 500 });
      }
    }
    if (req.method === "GET" && (path === "" || path === "/health")) {
      const missing = await missingPdfs(env, Object.keys(SHOP).filter((k) => SHOP[k].pdf));
      const found = await drivePdfs(env, LIST_KEEP_MS);
      const drive = !env.GOOGLE_DRIVE_KEY ? "off" : found ? "on" : "error";
      return json(
        {
          ok: true,
          payments: !!(env.RAZORPAY_KEY_ID && env.RAZORPAY_KEY_SECRET),
          ai: !!env.ANTHROPIC_API_KEY,
          shop_files: missing.length === 0,
          missing,   // items on sale whose PDF cannot be found; buyers cannot pay for these
          drive,     // finding PDFs by name in Google Drive: on, off (no key) or error
          drive_pdfs: found ? found.size : 0,   // how many PDFs the service account can see
        },
        200,
        headers
      );
    }
    if (req.method !== "POST") return json({ error: "Not found" }, 404, headers);

    let body = {};
    try {
      body = await req.json();
    } catch (e) {
      return json({ error: "Bad request" }, 400, headers);
    }
    try {
      if (path === "/order") {
        const r = await createOrder(env);
        return json(r.body, r.status, headers);
      }
      if (path === "/shop/order") {
        const r = await shopOrder(env, body);
        return json(r.body, r.status, headers);
      }
      if (path === "/shop/verify") {
        const r = await shopVerify(env, body, new URL(req.url).origin);
        return json(r.body, r.status, headers);
      }
      if (path === "/generate") {
        const r = await generate(env, body);
        return json(r.body, r.status, headers);
      }
    } catch (e) {
      console.log("worker error", e && e.stack);
      return json({ error: "Something went wrong. Please try again.", retry: true }, 500, headers);
    }
    return json({ error: "Not found" }, 404, headers);
  },
};
