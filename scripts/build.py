# /// script
# requires-python = ">=3.9"
# dependencies = ["markdown"]
# ///
"""Build the site: copy src/ to dist/ and render src/posts/*.md into dist/blog/."""
import html
import re
import shutil
from datetime import date
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
DIST = ROOT / "dist"
WORDS_PER_MINUTE = 230


def parse_post(path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not match:
        raise SystemExit(f"{path.name}: missing front matter")
    meta = {}
    for line in match.group(1).splitlines():
        key, _, value = line.partition(":")
        meta[key.strip()] = value.strip()
    for key in ("title", "date", "standfirst"):
        if key not in meta:
            raise SystemExit(f"{path.name}: front matter missing '{key}'")
    body = match.group(2)
    md = markdown.Markdown(extensions=["tables", "fenced_code", "toc"])
    content = md.convert(body)
    words = len(re.findall(r"\w+", body))
    published = date.fromisoformat(meta["date"])
    if "url" in meta:
        return {
            "url": meta["url"],
            "source": meta.get("source", "External"),
            "title": meta["title"],
            "standfirst": meta["standfirst"],
            "date": published,
            "date_label": published.strftime("%d %b %Y").lstrip("0"),
        }
    slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", path.stem)
    return {
        "slug": slug,
        "title": meta["title"],
        "standfirst": meta["standfirst"],
        "date": published,
        "date_label": published.strftime("%d %b %Y").lstrip("0"),
        "minutes": max(1, round(words / WORDS_PER_MINUTE)),
        "content": wrap_sections(content),
    }


def wrap_sections(content):
    parts = re.split(r"(?=<h2[ >])", content)
    out = []
    for part in parts:
        if part.strip():
            out.append(f'<section class="art-section" data-reveal>{part}</section>')
    return "\n".join(out)


def render(template, values):
    return re.sub(r"\{\{(\w+)\}\}", lambda m: str(values[m.group(1)]), template)


def post_row(p):
    if "url" in p:
        link = (f'href="{html.escape(p["url"])}" target="_blank" '
                'rel="noopener noreferrer"')
        aside = f'{html.escape(p["source"])} <span aria-hidden="true">↗</span>'
    else:
        link = f'href="/blog/{p["slug"]}/"'
        aside = f'{p["minutes"]} min read'
    return (
        f'<li><a class="post-row" {link}>'
        f'<span class="post-date">{p["date_label"]}</span>'
        f'<span class="post-main"><strong>{html.escape(p["title"])}</strong>'
        f'<span>{html.escape(p["standfirst"])}</span></span>'
        f'<span class="post-time">{aside}</span></a></li>'
    )


def main():
    if DIST.exists():
        shutil.rmtree(DIST)
    shutil.copytree(SRC, DIST, ignore=shutil.ignore_patterns("posts", "templates"))

    posts = sorted(
        (parse_post(p) for p in (SRC / "posts").glob("*.md")),
        key=lambda p: p["date"],
        reverse=True,
    )
    post_tpl = (SRC / "templates" / "post.html").read_text(encoding="utf-8")
    index_tpl = (SRC / "templates" / "blog-index.html").read_text(encoding="utf-8")

    for post in posts:
        if "url" in post:
            continue
        out = DIST / "blog" / post["slug"]
        out.mkdir(parents=True)
        page = render(post_tpl, {
            "title": html.escape(post["title"]),
            "standfirst": html.escape(post["standfirst"]),
            "date": post["date"].isoformat(),
            "date_label": post["date_label"],
            "minutes": post["minutes"],
            "content": post["content"],
        })
        (out / "index.html").write_text(page, encoding="utf-8")

    items = "\n".join(post_row(p) for p in posts)
    (DIST / "blog").mkdir(exist_ok=True)
    (DIST / "blog" / "index.html").write_text(
        render(index_tpl, {"items": items}), encoding="utf-8"
    )
    print(f"Built {len(posts)} post(s) into {DIST.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
