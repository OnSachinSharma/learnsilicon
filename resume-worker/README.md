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
