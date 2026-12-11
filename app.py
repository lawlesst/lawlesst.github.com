"""
Flask Frozen app to generate HTML for github pages.
"""

import glob
import os
from datetime import datetime
from email.utils import format_datetime
from html.parser import HTMLParser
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


def summarize_html(html, max_chars=280):
    """Return a clean, whitespace-normalized plain-text summary of HTML."""
    f = HTMLFilter()
    f.feed(html)
    text = " ".join(f.text.split())
    if len(text) <= max_chars:
        return text
    truncated = text[:max_chars].rsplit(" ", 1)[0].rstrip(".,;:")
    return f"{truncated}..."

# see: https://stackoverflow.com/a/55825140/758157
class HTMLFilter(HTMLParser):
    text = ""

    def handle_data(self, data):
        self.text += data


def read_post(path):
    with open(path) as inf:
        title = next(inf).split(":", 1)[1].strip()
        date = next(inf).split(":", 1)[1].strip()
        slug = next(inf).split(":", 1)[1].strip()
        ai_disclosure = False
        body_lines = []
        in_header = True
        for line in inf:
            if in_header:
                stripped = line.strip()
                if not stripped:
                    in_header = False
                    continue
                if stripped.lower().startswith("ai:"):
                    val = stripped.split(":", 1)[1].strip().lower()
                    ai_disclosure = val in {"true", "yes", "1"}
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
        md = text

    html = markdown2.markdown(md, extras=["footnotes", "fenced-code-blocks", "markdown_include.include", "tables", "header-ids"])
    return {
        "title": title,
        "slug": slug,
        "date": date,
        "date_obj": dateparser.parse(date),
        "ai_disclosure": ai_disclosure,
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


@app.route("/archive")
@app.route("/archives.html")
def archive():
    posts = index_posts()
    return render_template("archive.html", recent_posts=posts)


@app.route("/notebook/<slug>.html")
def post(slug):
    post = read_post(os.path.join(posts_dir, f"{slug}.md"))
    return render_template(
        "post.html",
        title=post["title"],
        date=post["date_obj"].strftime("%Y-%m-%d"),
        ai_disclosure=post["ai_disclosure"],
        text=post["html"],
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
        p["description"] = summarize_html(p["html"])
        p["content_html"] = p["html"].replace("]]>", "]]]]><![CDATA[>")
        p["pub_date_rfc2822"] = format_datetime(p["date_obj"].replace(tzinfo=rss_tz))
        p["link"] = f"{link}notebook/{p['slug']}.html"
        rss_posts.append(p)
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