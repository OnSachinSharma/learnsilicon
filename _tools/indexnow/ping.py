#!/usr/bin/env python3
"""Tell Bing and the other IndexNow search engines which pages changed (https://www.indexnow.org).

  python3 _tools/indexnow/ping.py --since <commit>   pages changed since that commit
  python3 _tools/indexnow/ping.py --all              every page in the live sitemap (first run)
  add --dry-run to print the list without sending it

Google does not use IndexNow; it reads /sitemap.xml by itself.
The key is not a secret: it is the public <key>.txt file at the site root.
"""
import argparse, glob, json, os, re, subprocess, sys
import urllib.error, urllib.request

HOST = "learnsilicon.com"
BASE = f"https://{HOST}"


def front(path, field):
    m = re.search(rf"^{field}:\s*(.+)$", open(path, encoding="utf-8").read().split("\n---", 1)[0], re.M)
    return m.group(1).strip().strip("\"'[]") if m else None


def url_for(path):
    if not os.path.exists(path):
        return []
    if path.startswith("_posts/"):
        slug = re.sub(r"^\d{4}-\d\d-\d\d-|\.md$", "", os.path.basename(path))
        cat = front(path, "categories").split(",")[0].strip()
        return [f"/{cat}/{slug}/", f"/categories/{cat}/", "/", "/blog/"]
    if path == "_data/news.yml":
        return ["/news/", "/"]
    if path == "_data/learning_paths.yml":
        return ["/learning/"]
    if path.startswith("_data/qbank/"):
        return [f"/learning/questions/{os.path.basename(path)[:-4]}/"]
    if path.endswith((".md", ".html")) and not path.startswith(("_layouts", "_includes", "_drafts", "_tools", "README")):
        if front(path, "sitemap") == "false":
            return []
        link = front(path, "permalink")
        return [link] if link else (["/"] if path == "index.html" else [])
    return []


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--since")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    if a.all:
        xml = urllib.request.urlopen(f"{BASE}/sitemap.xml", timeout=30).read().decode()
        urls = re.findall(r"<loc>(.*?)</loc>", xml)
    elif a.since:
        out = subprocess.run(["git", "diff", "--name-only", a.since, "HEAD"], check=True, capture_output=True, text=True).stdout
        urls = sorted({BASE + u for p in out.splitlines() for u in url_for(p)})
    else:
        ap.error("give --since or --all")
    if not urls:
        return print("No page changed, nothing to send.")
    print("\n".join(urls))
    if a.dry_run:
        return
    key = next(k for k in (os.path.basename(f)[:-4] for f in glob.glob("*.txt")) if re.fullmatch(r"[0-9a-f]{32}", k))
    body = json.dumps({"host": HOST, "key": key, "urlList": urls}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", body, {"Content-Type": "application/json; charset=utf-8"})
    try:
        print("IndexNow answered", urllib.request.urlopen(req, timeout=30).status)
    except urllib.error.HTTPError as e:
        sys.exit(f"IndexNow refused the list: {e.code} {e.read().decode(errors='replace')[:300]}")


if __name__ == "__main__":
    main()
