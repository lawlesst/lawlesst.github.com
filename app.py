"""
Flask Frozen app to generate HTML for github pages.
"""

import glob
import os
import re
from datetime import datetime
from email.utils import format_datetime
from html.parser import HTMLParser
from itertools import groupby
from pathlib import Path
from zoneinfo import ZoneInfo

import dateparser
import markdown2
from flask import Flask, make_response, render_template, url_for

app = Flask(__name__)

cwd = os.getcwd()
posts_dir = os.path.join(cwd, "content", "notebook")
pages_dir = os.path.join(cwd, "content", "pages")
is_deploy = os.getenv("env") == ""
link = "https://lawlesst.github.io/"
rss_tz = ZoneInfo("America/New_York")

TAG_DESCRIPTIONS = {
    "baseball": "Baseball data and the Lahman database.",
    "code": "Programming, tools, and infrastructure.",
    "data": "Data exploration and analysis.",
    "library": "Academic libraries and library technology, where I worked from ~2008 to 2015.",
    "rdf": "I was actively involved in linked data, RDF, and ontology projects - now commonly referred to as knowledge graphs - from 2012 to 2021.",
    "music": "Music listening, playlists, and Spotify data.",
    "news": "Short notes on current news and articles.",
    "podcasts": "Notes on podcast episodes.",
    "read": "Short notes on things I've read.",
}


def _html_to_text(html):
    """Extract whitespace-normalized plain text from HTML."""
    f = HTMLFilter()
    f.feed(html)
    return " ".join(f.text.split())


def _truncate_words(text, max_chars):
    """Truncate text at a word boundary with an ellipsis."""
    if len(text) <= max_chars:
        return text
    truncated = text[:max_chars].rsplit(" ", 1)[0].rstrip(".,;:")
    return f"{truncated}..."


def summarize_html(html, max_chars=280):
    """Return a clean, whitespace-normalized plain-text summary of HTML."""
    return _truncate_words(_html_to_text(html), max_chars)


def extract_fallback_title(html, max_chars=80):
    """Return the first part of the first sentence from HTML for untitled notes."""
    text = _html_to_text(html)
    if not text:
        return ""
    first_sentence = re.split(r"(?<=[.!?])\s+", text, maxsplit=1)[0]
    return _truncate_words(first_sentence, max_chars)

# see: https://stackoverflow.com/a/55825140/758157
class HTMLFilter(HTMLParser):
    text = ""

    def handle_data(self, data):
        self.text += data


def read_post(path):
    """Parse a notebook markdown file with flexible frontmatter."""
    title = ""
    date = ""
    slug = Path(path).stem
    updated = ""
    ai_disclosure = False
    tags = []
    body_lines = []
    in_header = True
    header_keys = {"title", "date", "slug", "updated", "ai", "tags"}

    with open(path) as inf:
        for line in inf:
            if in_header:
                stripped = line.strip()
                if not stripped:
                    in_header = False
                    continue
                if ":" in stripped:
                    key, val = stripped.split(":", 1)
                    key_lower = key.strip().lower()
                    if key_lower in header_keys:
                        val = val.strip()
                        if key_lower == "title":
                            title = val
                        elif key_lower == "date":
                            date = val
                        elif key_lower == "slug":
                            slug = val
                        elif key_lower == "updated":
                            updated = val
                        elif key_lower == "ai":
                            ai_disclosure = val.lower() in {"true", "yes", "1"}
                        elif key_lower == "tags":
                            tags = [t.strip().lower() for t in val.split(",") if t.strip()]
                        continue
                in_header = False
            body_lines.append(line)

    text = "".join(body_lines)
    # Use custom --include= command for embedding python.
    for line in text.split("\n"):
        if line.startswith("--include="):
            chunks = line.split("=")
            source_path = Path(chunks[-1]).resolve()
            with open(source_path) as f:
                py = f.read()
            code_fence = f"```python\n{py}```"
            text = text.replace(line, code_fence)

    html = markdown2.markdown(text, extras=["footnotes", "fenced-code-blocks", "markdown_include.include", "tables", "header-ids"])
    if not title:
        title = extract_fallback_title(html) or slug

    return {
        "title": title,
        "slug": slug,
        "date": date,
        "date_obj": dateparser.parse(date),
        "updated": updated,
        "updated_obj": dateparser.parse(updated) if updated else None,
        "ai_disclosure": ai_disclosure,
        "tags": tags,
        "html": html,
    }


def index_posts():
    p = []
    for post in set(glob.glob(posts_dir + "/*.md")):
        details = read_post(post)
        if details not in p:
            p.append(details)
    sorted_posts = sorted(p, key=lambda x: x["date_obj"], reverse=True)
    return sorted_posts


@app.context_processor
def inject_datestamp():
    now = datetime.now()
    return dict(now=now.strftime("%Y-%m-%d %H:%M"), current_year=now.year)


@app.route("/")
def index():
    posts = index_posts()[:10]
    return render_template("index.html", recent_posts=posts)


@app.route("/notebook.html")
def notebook():
    posts = index_posts()
    all_tags = sorted({tag for p in posts for tag in p["tags"]})
    grouped_posts = [
        {"year": year, "posts": list(year_items)}
        for year, year_items in groupby(posts, key=lambda p: p["date_obj"].year)
    ]
    return render_template(
        "notebook.html",
        title="Notebook",
        grouped_posts=grouped_posts,
        all_tags=all_tags,
        tag_descriptions=TAG_DESCRIPTIONS,
    )


@app.route("/archive")
@app.route("/archives.html")
def archive():
    return notebook()


@app.route("/notebook/<slug>.html")
def post(slug):
    direct_path = os.path.join(posts_dir, f"{slug}.md")
    if os.path.exists(direct_path):
        item = read_post(direct_path)
    else:
        item = next(p for p in index_posts() if p["slug"] == slug)
    return render_template(
        "post.html",
        title=item["title"],
        date=item["date_obj"].strftime("%Y-%m-%d"),
        updated=item["updated_obj"].strftime("%Y-%m-%d") if item["updated_obj"] else None,
        tags=item["tags"],
        ai_disclosure=item["ai_disclosure"],
        text=item["html"],
    )


@app.route("/<slug>.html")
def page(slug):
    with open(f"{pages_dir}/{slug}.md") as inf:
        title = next(inf).split(":")[1]
        slug = next(inf).split(":")[1]
        md = inf.read()
    html = markdown2.markdown(md)
    return render_template("page.html", title=title, text=html)


@app.route("/feed.rss")
def rss():
    posts = index_posts()[:10]
    rss_posts = []
    for p in posts:
        item = dict(p)
        item["description"] = summarize_html(p["html"])
        item["content_html"] = p["html"].replace("]]>", "]]]]><![CDATA[>")
        item["pub_date_rfc2822"] = format_datetime(p["date_obj"].replace(tzinfo=rss_tz))
        item["link"] = f"{link}notebook/{p['slug']}.html"
        rss_posts.append(item)
    d = {
        "name": "Ted Lawless",
        "link": link,
        "description": "Work notebook",
        "feed_url": f"{link.rstrip('/')}{url_for('rss')}",
        "pub_date": format_datetime(datetime.now(rss_tz)),
        "posts": rss_posts,
    }
    template = render_template("rss.xml.jinja2", **d)
    response = make_response(template)
    response.headers["Content-Type"] = "application/xml"
    return response


@app.route("/tools/auth-redirect.html")
def tool():
    title = "Auth Redirect Helper"
    return render_template("tools/auth-redirect.html", title=title)