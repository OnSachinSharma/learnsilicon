#!/usr/bin/env python3
"""Draw the 1200x630 picture that WhatsApp, LinkedIn and Telegram show with a shared link.

Run from the repo root:  python3 _tools/share-cards/make_cards.py
Reads titles from the source files and writes assets/og/<name>.png, where <name> is the page
address with "/" turned into "-" (/vlsi/my-post/ -> vlsi-my-post.png). _includes/head.html uses
the picture by itself when it exists; pages without one fall back to assets/img/og-image.png.
Needs: pip install pillow pyyaml, and the Inter font (falls back to DejaVu Sans).
"""
import glob, os, re, sys
import yaml
from PIL import Image, ImageDraw, ImageFont

W, H, PAD = 1200, 630, 72
BG, INK, MUTED, TEAL, LINE = "#fcfcfa", "#1c1f24", "#5b6470", "#0f766e", "#dfe3e1"
OUT = "assets/og"
CATS = {"vlsi": "VLSI", "electronics": "Electronics", "industry": "Industry", "careers": "Careers & AI"}


def font(bold, size):
    names = (["Inter-Bold.otf", "Inter-Bold.ttf", "DejaVuSans-Bold.ttf"] if bold
             else ["Inter-Medium.otf", "Inter-Medium.ttf", "DejaVuSans.ttf"])
    for n in names:
        for d in ("/usr/share/fonts/opentype/inter", "/usr/share/fonts/truetype/inter",
                  "/usr/share/fonts/truetype/dejavu"):
            if os.path.exists(f"{d}/{n}"):
                return ImageFont.truetype(f"{d}/{n}", size)
    sys.exit("No usable font found: install fonts-inter")


def front_matter(path):
    m = re.match(r"---\n(.*?)\n---", open(path, encoding="utf-8").read(), re.S)
    return yaml.safe_load(m.group(1)) if m else {}


def wrap(draw, text, f, width):
    lines, cur = [], ""
    for word in text.split():
        t = f"{cur} {word}".strip()
        if draw.textlength(t, font=f) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = word
    return lines + [cur]


def card(url, eyebrow, title, thumb=None):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 14, H), fill=TEAL)
    width = W - 2 * PAD
    if thumb and os.path.exists(thumb):
        pic = Image.open(thumb).convert("RGB")
        pic.thumbnail((430, 330), Image.LANCZOS)
        x, y = W - PAD - pic.width, 130
        im.paste(pic, (x, y))
        d.rectangle((x - 1, y - 1, x + pic.width, y + pic.height), outline=LINE, width=2)
        width = x - PAD - 40
    d.text((PAD, 66), eyebrow.upper(), font=font(True, 25), fill=TEAL)
    for size in range(68, 35, -2):
        f = font(True, size)
        lines = wrap(d, title, f, width)
        lh = round(size * 1.2)
        if len(lines) * lh <= 360 and all(d.textlength(l, font=f) <= width for l in lines):
            break
    y = 126
    for l in lines:
        d.text((PAD, y), l, font=f, fill=INK)
        y += lh
    d.line((PAD, 520, W - PAD, 520), fill=LINE, width=2)
    icon = Image.open("assets/img/icon-512.png").convert("RGBA").resize((58, 58), Image.LANCZOS)
    im.paste(icon, (PAD, 545), icon)
    f = font(True, 32)
    d.text((PAD + 74, 555), "Learn", font=f, fill=INK)
    d.text((PAD + 74 + d.textlength("Learn", font=f), 555), "Silicon", font=f, fill=TEAL)
    f = font(False, 26)
    d.text((W - PAD - d.textlength("learnsilicon.com", font=f), 559), "learnsilicon.com", font=f, fill=MUTED)
    name = url.strip("/").replace("/", "-")
    im.quantize(64, dither=Image.Dither.NONE).save(f"{OUT}/{name}.png")


def main():
    os.makedirs(OUT, exist_ok=True)
    n = 0
    for p in sorted(glob.glob("_posts/*.md")):
        fm = front_matter(p)
        cat = fm["categories"][0]
        slug = re.sub(r"^\d{4}-\d\d-\d\d-|\.md$", "", os.path.basename(p))
        card(f"/{cat}/{slug}/", CATS.get(cat, cat), fm["title"])
        n += 1
    for p in sorted(glob.glob("_courses/*/*.md")):
        fm = front_matter(p)
        course = front_matter(os.path.join(os.path.dirname(p), "index.md"))["title"]
        label = f"Free course · Lesson {fm['lesson']}" if fm.get("lesson") else "Free course"
        title = fm["title"] if not fm.get("lesson") else f"{course}: {fm['title']}"
        card(fm["permalink"], label, title)
        n += 1
    for t in yaml.safe_load(open("_data/learning_tools.yml", encoding="utf-8")):
        if front_matter(t["url"].strip("/") + ".html").get("image"):
            continue  # this page has its own share picture
        card(t["url"], f"Free tool · {t['kind']}", t["title"], t["thumb"].lstrip("/"))
        n += 1
    for p in sorted(glob.glob("learning/questions/*.md")):
        fm = front_matter(p)
        card(fm["permalink"], "Free question bank", fm["title"])
        n += 1
    card("/placement/", "Roadmap · Notes · Questions · Kits · Jobs", "VLSI Placement Preparation")
    n += 1
    print(f"{n} cards in {OUT}/")


if __name__ == "__main__":
    main()
