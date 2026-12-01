// LearnSilicon resume builder: the small server piece.
//
// It runs on Cloudflare Workers (free plan). It does three jobs:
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
// It is one plain file with no packages so it can be pasted into the Cloudflare
// dashboard editor. That is why it calls the Claude API with fetch().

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

// ---------- router ----------
export default {
  async fetch(req, env) {
    const headers = cors(env, req);
    if (req.method === "OPTIONS") return new Response(null, { status: 204, headers });
    const path = new URL(req.url).pathname.replace(/\/+$/, "");
    if (req.method === "GET" && (path === "" || path === "/health")) {
      return json(
        { ok: true, payments: !!(env.RAZORPAY_KEY_ID && env.RAZORPAY_KEY_SECRET), ai: !!env.ANTHROPIC_API_KEY },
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
