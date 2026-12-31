// Checks for the PDF shop, with Google and Razorpay faked. Run: node resume-worker/test.mjs
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { createHmac, generateKeyPairSync, createVerify } from "node:crypto";

const here = new URL(".", import.meta.url);
const pair = generateKeyPairSync("rsa", { modulusLength: 2048 });
const KEY = JSON.stringify({
  client_email: "shop@example.iam.gserviceaccount.com",
  private_key: pair.privateKey.export({ type: "pkcs8", format: "pem" }),
});
const FOLDER = "application/vnd.google-apps.folder";
const base = { RAZORPAY_KEY_ID: "rk", RAZORPAY_KEY_SECRET: "rs", ALLOWED_ORIGIN: "https://learnsilicon.com" };

// A small fake of Drive, the Google sign-in and Razorpay.
function world({ guides = [], shared = null, inside = {}, googleDown = false, publicOk = true, order = {} } = {}) {
  const w = { orders: 0, publicIds: [], apiIds: [], queries: 0, guides };
  globalThis.fetch = async (url, init = {}) => {
    const u = new URL(url);
    const reply = (d, status = 200) => new Response(JSON.stringify(d), { status, headers: { "Content-Type": "application/json" } });
    if (u.host === "api.razorpay.com") {
      if (init.method === "POST") { w.orders++; return reply({ id: "order_1", amount: JSON.parse(init.body).amount }); }
      return reply({ status: "paid", created_at: Date.now() / 1000 - 86400, ...order });
    }
    if (u.host === "drive.usercontent.google.com") {
      w.publicIds.push(u.searchParams.get("id"));
      return new Response("PUBLIC", { headers: { "Content-Type": publicOk ? "application/pdf" : "text/html" } });
    }
    if (googleDown) return reply({ error: "down" }, 500);
    if (u.host === "oauth2.googleapis.com") {
      const jwt = new URLSearchParams(init.body).get("assertion").split(".");
      const ok = createVerify("RSA-SHA256").update(jwt[0] + "." + jwt[1]).verify(pair.publicKey, Buffer.from(jwt[2], "base64url"));
      assert.ok(ok, "JWT signature");
      return reply({ access_token: "tok" });
    }
    assert.equal(init.headers.Authorization, "Bearer tok");
    if (u.searchParams.get("alt") === "media") {
      w.apiIds.push(u.pathname.split("/").pop());
      return new Response("PRIVATE", { headers: { "Content-Type": "application/pdf" } });
    }
    w.queries++;
    const q = u.searchParams.get("q");
    if (q.startsWith("sharedWithMe")) return reply({ files: shared || [{ id: "root0", name: "01-PAID-current", mimeType: FOLDER }] });
    for (const [id, files] of Object.entries(inside)) if (q.includes("'" + id + "' in parents")) return reply({ files });
    if (q.includes("'root0' in parents")) return reply({ files: [{ id: "g", name: "guides", mimeType: FOLDER }] });
    if (q.includes("'g' in parents")) return reply({ files: w.guides.map((name) => ({ id: "id-" + name, name, mimeType: "application/pdf" })) });
    throw new Error("unexpected query " + q);
  };
  return w;
}
let n = 0;
const fresh = async () => (await import(new URL("worker.js?" + n++, here))).default;   // new module = empty caches
const post = async (worker, env, path, body) => {
  const r = await worker.fetch(new Request("https://w.dev" + path, { method: "POST", body: JSON.stringify(body) }), env);
  return { status: r.status, body: await r.json() };
};
const health = async (worker, env) => (await worker.fetch(new Request("https://w.dev/"), env)).json();
const payment = {
  razorpay_order_id: "order_1", razorpay_payment_id: "pay_1",
  razorpay_signature: createHmac("sha256", "rs").update("order_1|pay_1").digest("hex"),
};
const DRAM = "dram-guide-exclusive.pdf";
const buy = { item: "dram" };
let w, worker, env, r;

// Today's setup (ids only, no Google key) behaves as before.
w = world({ order: { amount_paid: 6400, notes: { item: "dram" } } }); worker = await fresh(); env = { ...base, SHOP_FILES: '{"dram":"D1"}' };
assert.equal((await post(worker, env, "/shop/order", buy)).body.amount, 7400);
r = await post(worker, env, "/shop/verify", { payment });
assert.equal(await (await worker.fetch(new Request(r.body.links[0].url), env)).text(), "PUBLIC");
assert.deepEqual(w.publicIds, ["D1"]);
assert.equal(w.queries, 0);

// No id and no key: refused before an order is made.
r = await post(worker, env, "/shop/order", { item: "rram" });
assert.equal(r.status, 503); assert.equal(w.orders, 1);

// Older buyers who paid an earlier price can still download; anything below it is refused.
const allKits = JSON.stringify(Object.fromEntries(["rtl-design", "design-verification", "physical-design", "dft", "analog-design", "analog-layout"].map((k) => [k + "-kit", "K"])));
for (const [item, paid, files] of [["vlsi-tools", 5300, '{"vlsi-tools":"V"}'], ["vlsi-tools", 6700, '{"vlsi-tools":"V"}'], ["dram", 6400, '{"dram":"D1"}'], ["dft-kit", 3500, allKits], ["placement-bundle", 12900, allKits]]) {
  w = world({ order: { amount_paid: paid, notes: { item } } });
  assert.equal((await post(worker, { ...base, SHOP_FILES: files }, "/shop/verify", { payment })).status, 200, item + " at " + paid);
  w = world({ order: { amount_paid: 5299 > paid ? paid - 1 : 5299, notes: { item } } });
  assert.notEqual((await post(worker, { ...base, SHOP_FILES: files }, "/shop/verify", { payment })).status, 200, item + " underpaid");
}

// Found by name in Drive, with no SHOP_FILES at all.
w = world({ guides: [DRAM], order: { amount_paid: 6400, notes: { item: "dram" } } }); worker = await fresh(); env = { ...base, GOOGLE_DRIVE_KEY: KEY };
assert.equal((await post(worker, env, "/shop/order", buy)).status, 200);
r = await post(worker, env, "/shop/verify", { payment });
assert.equal(await (await worker.fetch(new Request(r.body.links[0].url), env)).text(), "PRIVATE");
assert.deepEqual(w.apiIds, ["id-" + DRAM]);
// Missing from Drive: refused, and named on the status page.
assert.equal((await post(worker, env, "/shop/order", { item: "rram" })).status, 503);
r = await health(worker, env);
assert.equal(r.drive, "on"); assert.equal(r.shop_files, false);
assert.ok(r.missing.includes("rram") && !r.missing.includes("dram"));
// Asking again straight away does not list Drive again...
const before = w.queries; await health(worker, env); assert.equal(w.queries, before);
// ...but a PDF added later is found.
w.guides.push("rram-guide-exclusive.pdf");
const now = Date.now; Date.now = () => now() + 20000;
assert.equal((await post(worker, env, "/shop/order", { item: "rram" })).status, 200);
Date.now = now;

// A SHOP_FILES id that stopped working falls back to the name.
w = world({ guides: [DRAM], publicOk: false, order: { amount_paid: 6400, notes: { item: "dram" } } }); worker = await fresh();
env = { ...base, GOOGLE_DRIVE_KEY: KEY, SHOP_FILES: '{"dram":"OLD"}' };
r = await post(worker, env, "/shop/verify", { payment });
assert.equal(await (await worker.fetch(new Request(r.body.links[0].url), env)).text(), "PRIVATE");

// Two folders of the same name, a file shared by itself, and an archive with old editions.
const pdf = (id, name) => ({ id, name, mimeType: "application/pdf" });
const folder = (id, name, sharedWithMeTime) => ({ id, name, mimeType: FOLDER, sharedWithMeTime });
w = world({
  shared: [
    pdf("LOOSE", "low-power-design-guide-exclusive.pdf"), pdf("LATE", DRAM), folder("arch", "02-archive-old-versions", "2026-01-01"),
    folder("other", "New guides", "2026-02-01"), folder("new", "01-PAID-current", "2026-12-31"), folder("old", "01-PAID-current", "2026-12-26"),
  ],
  inside: {
    old: [pdf("OLD", DRAM)],
    new: [pdf("NEW", DRAM), pdf("RRAM", "rram-guide-exclusive.pdf")],
    other: [pdf("X", "rram-guide-exclusive.pdf"), pdf("DFT", "design-for-test-guide-exclusive.pdf"), folder("sub-arch", "archive", "")],
  },
});
worker = await fresh(); env = { ...base, GOOGLE_DRIVE_KEY: KEY };
for (const [item, id] of [["dram", "OLD"], ["rram", "RRAM"], ["design-for-test", "DFT"], ["low-power-design", "LOOSE"]]) {
  const order = { amount_paid: 99999, notes: { item } };
  const inner = globalThis.fetch;
  globalThis.fetch = (url, init) => String(url).includes("/v1/orders/") ? Promise.resolve(Response.json({ status: "paid", created_at: Date.now() / 1000, ...order })) : inner(url, init);
  r = await post(worker, env, "/shop/verify", { payment });
  await worker.fetch(new Request(r.body.links[0].url), env);
  assert.equal(w.apiIds.pop(), id, item);
}
r = await health(worker, env); assert.equal(r.drive, "on"); assert.equal(r.drive_pdfs, 4);

// Google down, a broken key, or nothing shared: ids still sell, the rest is refused.
for (const [opts, key] of [[{ googleDown: true }, KEY], [{}, "not json"], [{ shared: [] }, KEY]]) {
  w = world({ guides: [DRAM, "rram-guide-exclusive.pdf"], ...opts }); worker = await fresh();
  env = { ...base, GOOGLE_DRIVE_KEY: key, SHOP_FILES: '{"dram":"D1"}' };
  assert.equal((await post(worker, env, "/shop/order", buy)).status, 200);
  assert.equal((await post(worker, env, "/shop/order", { item: "rram" })).status, 503);
  assert.equal((await health(worker, env)).drive, "error");
}

// Everything the website sells is in the Worker, at the same price.
const yml = readFileSync(new URL("../_data/exclusive.yml", here), "utf8");
const price = (k) => Number(yml.match(new RegExp("^  " + k + ": (\\d+)", "m"))[1]) * 100;
const onSale = [
  ...[...yml.matchAll(/^  - \{ bank: ([\w-]+)/gm)].map((m) => [m[1] + "-kit", price("kit")]),
  ...[...yml.split(/^guides:/m)[0].matchAll(/^  - \{ slug: ([\w-]+)/gm)].map((m) => [m[1], price("course")]),
  ...[...yml.split(/^guides:/m)[1].matchAll(/^  - \{ slug: ([\w-]+)(?:.*?\bprice: (\d+))?/gm)].map((m) => [m[1], m[2] ? m[2] * 100 : price("guide")]),
  ...[...yml.matchAll(/^  - id: ([\w-]+)/gm)].map((m) => [m[1], price("guide")]),
  ["placement-bundle", price("bundle")],
];
world(); worker = await fresh();
env = { ...base, SHOP_FILES: JSON.stringify(Object.fromEntries(onSale.map(([id]) => [id, "x"]))) };
for (const [id, paise] of onSale) assert.equal((await post(worker, env, "/shop/order", { item: id })).body.amount, paise, id);
r = await health(worker, env);
assert.deepEqual(r.missing, []); assert.equal(r.shop_files, true);

console.log("All shop checks passed (" + onSale.length + " items on sale).");
