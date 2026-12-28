# LearnSilicon

## DAILY RUN RULES (owner's standing rules, these override older instructions)

Anyone, human or automated, doing the daily update must follow these:

1. **Every day, by default, do both:** update the News section (`_data/news.yml`) and publish
   **one polished, professional article** in `_posts/`.
2. **Article topic:** the day's biggest chip, VLSI, semiconductor or AI-hardware story, explained
   in depth (what happened, why it matters, technical background, what it means for engineers
   and for India). Quality bar: `_posts/2026-11-30-nvidia-congress-chip-export-hearings.md`.
   Work like a serious professional journalist and engineer: accurate, balanced, no hype,
   no rumours, clear H2 sections, 900-1500 words.
3. **Own words only:** rephrase every news title, summary and article sentence. Never copy or
   lightly edit text from any source; keep only facts, figures and names.
4. **Cite sources:** link facts inline and end the article with a "Sources" list (with dates).
5. **End every article with** `*Visit us: [learnsilicon.com](https://learnsilicon.com)*`.
6. **Mention no prices** (no product prices, share prices or price targets).
7. No personal details about the site owner anywhere on the site.
8. **Refresh the home page every day.** The home page fills itself from the data: the
   "Latest on LearnSilicon" lead card is always the newest post, the next three sit beside it,
   "News highlights" shows the five newest news items, and the "Updated" label takes the newest
   article or news date. So do not hand-edit `index.html` for daily content, and do not use
   `featured: true`. Write the article's `description` so it works as the home page teaser:
   concrete and specific, no clickbait.
9. **Check the home page before pushing.** After the build, open `/tmp/site/index.html` and
   confirm the lead card is today's article with today's date (Asia/Kolkata), the "Updated"
   label shows today, and the first News highlights item is one added today. If not (for example
   Jekyll skipped a post dated in the future), fix the cause and rebuild. Say in the run's
   final message that the home page was checked.
10. **Make the article easy to find and share.** Give it a `seo_title:` (under about 55
   characters, plain words naming the subject, e.g. "SK hynix HBM4E 8-High: Why the Shorter
   Stack"); the headline itself can stay as creative as you like. Then run
   `python3 _tools/share-cards/make_cards.py` and commit the new picture in `assets/og/`, so the
   link shows the article's title on WhatsApp and LinkedIn. Use existing tags where they fit:
   they choose the free lessons offered under the article (`_data/learn_next.yml`).

A clean, fast technical blog built with Jekyll. It runs on GitHub Pages for free.

Built in: Verilog/SPICE syntax highlighting, LaTeX maths (KaTeX, self-hosted),
SEO tags + Open Graph, sitemap.xml, RSS feed, robots.txt, light/dark mode,
category pages, privacy policy (needed for AdSense) and ready-made ad slots.

## Publish on GitHub Pages with learnsilicon.com

1. **Buy the domain** learnsilicon.com (Namecheap, Cloudflare, GoDaddy, etc.).
2. Create a new public GitHub repo, e.g. **learnsilicon**, and upload every file in this
   folder (drag and drop on github.com works, or `git push`).
3. In the repo: **Settings → Pages → Build and deployment → Source: Deploy from a branch**,
   branch `main`, folder `/ (root)`. Save. The `CNAME` file already tells GitHub the domain.
4. At your domain registrar, add these DNS records:

   | Type  | Host | Value |
   |-------|------|-------|
   | A     | @    | 185.199.108.153 |
   | A     | @    | 185.199.109.153 |
   | A     | @    | 185.199.110.153 |
   | A     | @    | 185.199.111.153 |
   | CNAME | www  | <github-user>.github.io |

5. Wait for DNS (minutes to a few hours), then tick **Enforce HTTPS** in Settings → Pages.
   The site is live at https://learnsilicon.com

**Want it online before buying the domain?** Delete the `CNAME` file and in `_config.yml` set
`url: "https://<github-user>.github.io"` and `baseurl: "/learnsilicon"` (your repo name).
Put both back once the domain is ready.

## Add a free PDF guide

1. Put the PDF and its cover at `assets/learning-paths/<slug>.pdf` and `<slug>.jpg`.
2. Add an entry to `_data/learning_paths.yml` (with `added: "YYYY-MM-DD HH:MM"`).
3. Copy any file in `learning/guides/` to `learning/guides/<slug>.md` and change the slug,
   title, description, image and permalink. That gives the guide its own shareable page at
   `/learning/guides/<slug>/`, which is the link to send people (it shows the cover, an
   "Open free PDF" button and share buttons). Cards on the home and Learning pages link to it.

## Placement Preparation page

`placement.html` (`/placement/`, opened by the first button on the home page) gathers all placement material.
Question banks, kits and prices come from the data files. To add an article to its "Jobs and careers"
section, give the post the tag `jobs`.

## Search

The search panel (header button, home page box and `/search/`) reads `/search.json`, which is
rebuilt from the data files on every build. New guides, question banks, tools, lessons, Exclusive
PDFs, articles and news become searchable by themselves; there is nothing to update by hand.
Code: `search.json`, `assets/js/search.js`, `_includes/search-panel.html`.

## Being found: search titles, share pictures, IndexNow

- `seo_title:` in any page's front matter sets the search-result title; without it the page title is used.
- `_tools/share-cards/make_cards.py` draws `assets/og/*.png`, picked up by `_includes/head.html` on its own.
  Run it after adding or renaming a post, lesson, tool or question bank.
- `.github/workflows/indexnow.yml` tells Bing and other IndexNow engines about changed pages after each
  push. The `<key>.txt` file in the root proves the site is ours; do not delete it.
- `_data/learn_next.yml` maps article tags to free lessons and tools. Add a line for each new guide or tool.

## Write a new post

1. Copy `_drafts/post-template.md` into `_posts/` and rename it `YYYY-MM-DD-short-title.md`.
2. Fill in the front matter (title, description, category, tags).
3. Write in Markdown. Commit. The site rebuilds automatically.

- Code: fence it with ```` ```verilog ````, ```` ```systemverilog ````, ```` ```python ````, ```` ```c ```` etc.
- Maths: set `math: true`, then use `$$ ... $$` (inline or on its own lines).
- Ads: put `<!--ad-->` once in a post where an in-article ad should go.
- A new category: add a line under `nav_categories` in `_config.yml` and copy a file in `categories/`.

## Turn on ads and analytics

1. Get approved for Google AdSense (needs a handful of good original posts; a custom domain helps).
2. In `_config.yml` fill `adsense_client`, `adsense_slot_in_article`, `adsense_slot_sidebar`.
3. Add a file `ads.txt` in the root with the line AdSense gives you.
4. Optional: put your GA4 ID in `google_analytics`.

Until these are filled in, no ad code is loaded and the slots stay invisible.

## Preview locally (optional)

```
bundle install
bundle exec jekyll serve
```
Then open http://localhost:4000/

## Before going live, edit
- `contact.md`: your public email.
- `_config.yml`: social links (LinkedIn, X).
- Logo files are in `assets/img/` (logo-light.svg, logo-dark.svg, favicon.svg, og-image.png).
- The post footer shows a LearnSilicon box; edit it in `_layouts/post.html`.
