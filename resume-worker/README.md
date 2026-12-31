# Resume builder: switching it on

The page `learnsilicon.com/resume/` is already part of the site. It shows "opening soon" until
you finish the steps below. Do them one at a time; each one takes about 5 minutes.

`worker.js` in this folder is the small server code. It is **not** published with the website
(it is excluded in `_config.yml`).

## Step 1. Get a Claude API key

1. Go to <https://console.anthropic.com> and sign up (use the LearnSilicon Gmail if you want to stay anonymous).
2. Open **Billing** and add $10 of credit. That pays for about 150 to 300 resumes.
3. Open **API keys**, click **Create key**, name it `learnsilicon-resume`, and copy the key.
   Keep it somewhere safe for Step 2. Never paste it into the website files.

## Step 2. Put the server code on Cloudflare (free)

1. Go to <https://dash.cloudflare.com> and sign up for free.
2. In the left menu open **Compute (Workers)** > **Workers & Pages** > **Create** > **Start with Hello World**.
   Name it `learnsilicon-resume` and click **Deploy**.
3. Click **Edit code**. Delete everything in the editor, paste the whole of `worker.js`, and click **Deploy**.
   This is only for a brand new Worker. The live one, `learnsilicon-api`, deploys from GitHub (see Step A below).
4. Go back to the Worker, open **Settings** > **Variables and Secrets**, and add:

   | Name | Type | Value |
   | --- | --- | --- |
   | `ANTHROPIC_API_KEY` | Secret | the key from Step 1 |
   | `TEST_CODE` | Secret | any password you make up, e.g. `chip-2026-test` |
   | `ALLOWED_ORIGIN` | Text | `https://learnsilicon.com` |

5. Optional but recommended (stops one payment being reused many times):
   **Storage & Databases** > **KV** > **Create** a namespace called `resume-uses`.
   Then in the Worker: **Settings** > **Bindings** > **Add** > **KV namespace**,
   variable name `USES`, namespace `resume-uses`.
6. Copy the Worker's address shown at the top, like `https://learnsilicon-resume.yourname.workers.dev`.
   Open it in your browser: you should see `{"ok":true,"payments":false,"ai":true}`.

## Step 3. Connect the website

In `_config.yml`, set:

```yaml
resume_api: "https://learnsilicon-resume.yourname.workers.dev"
```

Commit. After GitHub Pages rebuilds, try it free with your test password:
`https://learnsilicon.com/resume/#test=chip-2026-test`

## Step 4. Switch on payments (after Razorpay KYC)

1. In the Razorpay dashboard open **Account & Settings** > **API Keys** > **Generate Key** (Live mode).
2. Add two more **Secrets** to the Worker: `RAZORPAY_KEY_ID` and `RAZORPAY_KEY_SECRET`.
3. Open the Worker address again: it should now say `"payments":true`.
4. Make one real ₹17 payment yourself to check, then share the page.

## Good to know

- **Price:** change with the `PRICE_PAISE` text variable (1700 = ₹17) **and** `resume_price` in `_config.yml`.
- **AI model:** `claude-opus-5-5` by default. To spend less per resume, add a text variable
  `MODEL` = `claude-sonnet-5-5`.
- **Resumes per payment:** 2 by default (so a student can fix their notes and rebuild once). Change with `MAX_USES`.
- **Nothing is stored:** student details are only in memory while the resume is written.
  The `USES` store keeps only the Razorpay order number and a count, for 24 hours.
- **Cost check:** see spending any time at <https://console.anthropic.com> > Usage.
- **Analytics:** the page sends `resume_start`, `begin_checkout`, `purchase`, `resume_ready`
  and `resume_download` events to Google Analytics.

---

# Exclusive PDF shop: switching on Razorpay checkout

The same Worker also sells the Exclusive PDFs on `learnsilicon.com/exclusive/`. The buyer pays in a
Razorpay pop-up on your site, the Worker checks the payment with Razorpay, and the page shows download
buttons that work for 30 minutes. The PDFs stay in your Google Drive, and nobody ever sees the Drive links.

**Never put any key, secret or Drive link in the website files.** They go only into the Worker's
**Variables and Secrets** in Cloudflare.

## Step A. Let Cloudflare deploy the Worker from GitHub
Cloudflare can publish `worker.js` by itself after every merge to `main`. `wrangler.jsonc` in this folder
holds the settings; its `name` must match the Worker's name in Cloudflare (`learnsilicon-api`).

1. In Cloudflare open **Workers & Pages** > **learnsilicon-api** > **Settings** > **Bindings**. If anything is
   listed there (such as a KV store called `USES`), add it to `wrangler.jsonc` first. A deploy from GitHub
   keeps your secrets and text variables, but removes bindings that are not in the file.
2. Open **Settings** > **Build** > **Connect**. Choose GitHub and the `learnsilicon` repository.
3. Production branch: `main`. Root directory: `resume-worker`. Build command: leave empty.
   Deploy command: `npx wrangler deploy`. Switch off preview builds for other branches.
4. Connecting does not deploy anything by itself: the next merge to `main` starts the first build. After this, change `worker.js` only on GitHub: a change made
   in Cloudflare's **Edit code** is overwritten by the next merge.

## Step B. Add the Razorpay keys (test keys first)
1. Razorpay dashboard: switch to **Test mode**, then **Account & Settings** > **API Keys** > **Generate Key**.
2. In the Worker, add two **Secrets**: `RAZORPAY_KEY_ID` and `RAZORPAY_KEY_SECRET`.
3. Add one more **Secret** `LINK_SECRET`: type any long random text (it signs the download links).
4. Make sure `ALLOWED_ORIGIN` (Text) is `https://learnsilicon.com`.

## Step C. Let the Worker find the PDFs
The Worker looks for each PDF by file name in every Drive folder shared with its service account (normally
`01-PAID-current`) and the folders inside, skipping any folder with "archive" in its name.
If two folders hold the same name, `01-PAID-current` wins, then the folder shared first.
It signs in as a Google "service account", a robot user that can only see what you share with it.

1. In <https://console.cloud.google.com> create a project, then enable the **Google Drive API** for it.
2. Open **IAM & Admin** > **Service Accounts** > **Create service account**. Give it a name and no roles.
3. Open the new account > **Keys** > **Add key** > **Create new key** > **JSON**. A file downloads.
4. In Google Drive, share the `01-PAID-current` folder with the service account's email as **Viewer**.
5. In the Worker, add a **Secret** called `GOOGLE_DRIVE_KEY` and paste everything in the JSON file.
   Then delete the file. Never put it in the repository.

File names follow the item's id: `<id>-guide-exclusive.pdf`, `<id>-course-exclusive.pdf` and
`<bank>-interview-kit-exclusive.pdf`. The two exceptions are in `PDF_NAMES` in `worker.js`.
If a PDF cannot be found, the shop refuses the order before any payment.

`SHOP_FILES` is the older way and still works: a secret like `{"dram":"FILE_ID"}` with the ids of PDFs shared as
**Anyone with the link**. An id listed there is used first, and the name is the fallback. New PDFs do not need it.

Open the Worker address in your browser. It should say `"payments":true`, `"shop_files":true` and `"drive":"on"`.
Any PDF it cannot find is named in `"missing"`.

## Step D. Connect the website and test
1. In `_config.yml`, set `shop_api:` to the Worker address (the same one as `resume_api`).
2. After GitHub Pages rebuilds, open a kit page, fill in the form and press **Pay**.
   In test mode no real money moves: choose UPI and use `success@razorpay`, or a test card from
   Razorpay's docs.
3. You should see the download buttons, and the PDF should download.

## Step E. Go live (after KYC is approved)
1. In Razorpay switch to **Live mode** and generate Live API keys.
2. Replace `RAZORPAY_KEY_ID` and `RAZORPAY_KEY_SECRET` in the Worker with the Live ones.
3. Do a ₹1 check: add two **Text** variables to the Worker, `TEST_PRICE_ITEM` = `dft-kit` and
   `TEST_PRICE_PAISE` = `100`. Buy the DFT kit (the pop-up says ₹1), check the download works,
   then **delete both variables** straight away. Refund yourself from Razorpay > Transactions if you like.

## Good to know (shop)
- **Prices** are set at the top of the shop part of `worker.js` (in paise: 4300 = ₹43). If you change a price,
  change it there **and** in `_data/exclusive.yml`.
  When you raise a price, put the lowest price ever charged in `earlierPaise` so earlier buyers can still re-download.
  Both go live from the same merge, a minute or two apart.
- **Checks:** `node resume-worker/test.mjs` tests the shop with Google and Razorpay faked, and that every item in
  `_data/exclusive.yml` is in `worker.js` at the same price. Run it after changing either file.
- **Re-downloads:** a buyer can press *Get my download again* on the same device for 30 days after paying.
  On another device, they email you their payment ID and you send the PDF.
- **Where to see sales:** Razorpay dashboard > **Transactions**. Each order shows the item and the buyer's email in its notes.
