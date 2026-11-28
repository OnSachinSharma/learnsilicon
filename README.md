# LearnSilicon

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
   | CNAME | www  | onsachinsharma.github.io |

5. Wait for DNS (minutes to a few hours), then tick **Enforce HTTPS** in Settings → Pages.
   The site is live at https://learnsilicon.com

**Want it online before buying the domain?** Delete the `CNAME` file and in `_config.yml` set
`url: "https://onsachinsharma.github.io"` and `baseurl: "/learnsilicon"` (your repo name).
Put both back once the domain is ready.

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
- `assets/img/author.svg`: replace with your photo (e.g. `author.jpg`, then update `_layouts/post.html`).
