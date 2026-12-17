"""List recently added or updated content files from git and RSS feeds."""

import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]


def run_git(args):
    res = subprocess.run(
        ["git", *args],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    return [line.strip() for line in res.stdout.splitlines() if line.strip()]


def uncommitted_content():
    lines = run_git(["status", "--porcelain", "-uall", "content/"])
    paths = []
    for line in lines:
        path = line[3:].strip().split(" -> ")[-1]
        if path.endswith(".md"):
            paths.append(path)
    return sorted(set(paths))


def recent_git_content(days=14):
    lines = run_git(
        ["log", f"--since={days}.days", "--name-only", "--pretty=format:", "--", "content/"]
    )
    return sorted({line for line in lines if line.endswith(".md") and (ROOT / line).exists()})


def recent_rss_content(limit=5):
    feeds = [
        ("build/feed.rss", "content/notebook"),
    ]
    results = []
    for feed_rel, content_dir in feeds:
        feed_path = ROOT / feed_rel
        if not feed_path.exists():
            continue
        tree = ET.parse(feed_path)
        for item in tree.findall("./channel/item")[:limit]:
            link = item.findtext("link", "")
            pub_date = item.findtext("pubDate", "")
            slug = link.rstrip("/").rsplit("/", 1)[-1].removesuffix(".html")
            md_path = f"{content_dir}/{slug}.md"
            if (ROOT / md_path).exists():
                results.append((md_path, pub_date))
    return results


def main():
    uncommitted = uncommitted_content()
    recent_git = recent_git_content()
    rss_items = recent_rss_content()

    print("Uncommitted / staged markdown in content/:")
    for p in uncommitted or ["(none)"]:
        print(f"  - {p}")

    print("\nCommitted in last 14 days:")
    for p in recent_git or ["(none)"]:
        print(f"  - {p}")

    print("\nLatest RSS items:")
    if rss_items:
        for p, pub_date in rss_items:
            print(f"  - {p} ({pub_date})")
    else:
        print("  - (none)")


if __name__ == "__main__":
    main()
