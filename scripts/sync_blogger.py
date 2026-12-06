#!/usr/bin/env python3
"""Archive all public Blogger posts in dated GitHub subfolders using Blogger's Atom feed."""
from __future__ import annotations

import hashlib
import html
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

BLOG_URL = os.environ.get("BLOG_URL", "https://honeyvig.blogspot.com/").strip()
FEED_URL = os.environ.get(
    "BLOGGER_FEED_URL",
    urllib.parse.urljoin(BLOG_URL.rstrip("/") + "/", "feeds/posts/default")
    + "?alt=atom&max-results=100",
)
ROOT = Path(__file__).resolve().parents[1]
POSTS_DIR = ROOT / "posts"
PYTHON_DIR = ROOT / "python_posts"
INDEX_PATH = POSTS_DIR / "INDEX.md"
USER_AGENT = "HoneyVig-Blogger-GitHub-Sync/1.0"
MAX_PAGES = 100


def lname(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def text_child(parent: ET.Element, name: str) -> str:
    for child in list(parent):
        if lname(child.tag) == name:
            return "".join(child.itertext()).strip()
    return ""


def body_html(entry: ET.Element) -> str:
    for name in ("content", "summary"):
        for child in list(entry):
            if lname(child.tag) == name:
                if list(child):
                    return "".join(
                        ET.tostring(node, encoding="unicode", method="html")
                        for node in list(child)
                    )
                return child.text or ""
    return ""


def alternate_url(entry: ET.Element) -> str:
    for child in list(entry):
        if lname(child.tag) == "link":
            if child.attrib.get("rel", "alternate") == "alternate":
                return child.attrib.get("href", "")
    return ""


def stable_id(entry: ET.Element, url: str) -> str:
    raw_id = text_child(entry, "id")
    match = re.search(r"\.post-(\d+)", raw_id)
    if not match:
        match = re.search(r"/(\d+)(?:\.html)?(?:$|[?#])", url)
    return match.group(1) if match else hashlib.sha256((raw_id or url).encode()).hexdigest()[:16]


def year_month(value: str) -> tuple[str, str]:
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
        return dt.strftime("%Y"), dt.strftime("%m")
    except (ValueError, AttributeError):
        now = datetime.now(timezone.utc)
        return now.strftime("%Y"), now.strftime("%m")


class HTMLToMarkdown(HTMLParser):
    BLOCKS = {"p", "div", "section", "article", "blockquote", "ul", "ol", "li",
              "table", "tr", "h1", "h2", "h3", "h4", "h5", "h6"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self.anchor_href: str | None = None
        self.anchor_text: list[str] = []

    def add(self, value: str) -> None:
        if self.anchor_href is not None:
            self.anchor_text.append(value)
        else:
            self.parts.append(value)

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        attr = dict(attrs)
        if tag == "a":
            self.anchor_href = attr.get("href") or ""
            self.anchor_text = []
        elif tag == "img":
            src = attr.get("src") or attr.get("data-src") or ""
            alt = attr.get("alt") or "Article image"
            if src:
                self.add("![{}]({})\n\n".format(alt, src))
        elif tag == "br":
            self.add("\n")
        elif tag in {"strong", "b"}:
            self.add("**")
        elif tag in {"em", "i"}:
            self.add("*")
        elif tag == "code":
            self.add(chr(96))
        elif tag == "pre":
            self.add("\n" + chr(96) * 3 + "text\n")
        elif tag.startswith("h") and len(tag) == 2 and tag[1].isdigit():
            self.add("\n" + "#" * int(tag[1]) + " ")
        elif tag == "li":
            self.add("\n- ")
        elif tag in self.BLOCKS:
            self.add("\n\n")

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if tag == "a" and self.anchor_href is not None:
            label = "".join(self.anchor_text).strip() or self.anchor_href
            href = self.anchor_href
            self.anchor_href = None
            self.anchor_text = []
            self.parts.append("[{}]({})".format(label, href) if href else label)
        elif tag in {"strong", "b"}:
            self.add("**")
        elif tag in {"em", "i"}:
            self.add("*")
        elif tag == "code":
            self.add(chr(96))
        elif tag == "pre":
            self.add("\n" + chr(96) * 3 + "\n")
        elif tag in self.BLOCKS:
            self.add("\n\n")

    def handle_data(self, data: str) -> None:
        self.add(data)

    def result(self) -> str:
        value = html.unescape("".join(self.parts))
        value = value.replace("\r\n", "\n").replace("\r", "\n")
        value = re.sub(r"[ \t]+\n", "\n", value)
        value = re.sub(r"\n{3,}", "\n\n", value)
        return value.strip()


def html_to_markdown(source: str) -> str:
    parser = HTMLToMarkdown()
    try:
        parser.feed(source)
        parser.close()
        result = parser.result()
        if result:
            return result
    except Exception:
        pass
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html.unescape(source))).strip()


def get_bytes(url: str) -> bytes:
    error: Exception | None = None
    for attempt in range(3):
        try:
            request = urllib.request.Request(
                url,
                headers={"User-Agent": USER_AGENT,
                         "Accept": "application/atom+xml, application/xml, text/xml"},
            )
            with urllib.request.urlopen(request, timeout=45) as response:
                return response.read()
        except Exception as exc:
            error = exc
            if attempt < 2:
                time.sleep(2 ** attempt)
    raise RuntimeError("Unable to download feed {}: {}".format(url, error))


def fetch_posts() -> tuple[str, list[dict]]:
    url = FEED_URL
    visited: set[str] = set()
    posts: dict[str, dict] = {}
    blog_title = "HoneyVig"
    for _ in range(MAX_PAGES):
        if not url or url in visited:
            break
        visited.add(url)
        root = ET.fromstring(get_bytes(url))
        if lname(root.tag) == "feed":
            blog_title = text_child(root, "title") or blog_title
        next_url = ""
        for node in list(root):
            tag = lname(node.tag)
            if tag == "link" and node.attrib.get("rel") == "next":
                next_url = urllib.parse.urljoin(url, node.attrib.get("href", ""))
            if tag != "entry":
                continue
            post_url = alternate_url(node)
            if not post_url:
                continue
            post_id = stable_id(node, post_url)
            published = text_child(node, "published") or text_child(node, "updated")
            updated = text_child(node, "updated") or published
            labels = sorted({
                child.attrib.get("term", "").strip()
                for child in list(node)
                if lname(child.tag) == "category" and child.attrib.get("term")
            }, key=str.casefold)
            original_html = body_html(node)
            posts[post_id] = {
                "id": post_id,
                "title": text_child(node, "title") or "Untitled post",
                "url": post_url,
                "published": published,
                "updated": updated,
                "labels": labels,
                "html": original_html,
                "markdown": html_to_markdown(original_html),
            }
        url = next_url
    return blog_title, list(posts.values())


def write_post(blog_title: str, post: dict) -> tuple[str, bool]:
    year, month = year_month(post.get("published", ""))
    folder = POSTS_DIR / year / month / post["id"]
    folder.mkdir(parents=True, exist_ok=True)
    title = post["title"].strip()
    body = post["markdown"] or "_No article body was included in the public feed._"
    labels = ", ".join(post["labels"]) or "None"
    content = (
        "# " + title + "\n\n"
        + "- **Blog:** " + blog_title + "\n"
        + "- **Published:** " + (post.get("published") or "Unknown") + "\n"
        + "- **Last updated:** " + (post.get("updated") or "Unknown") + "\n"
        + "- **Labels:** " + labels + "\n"
        + "- **Original article:** [" + post["url"] + "](" + post["url"] + ")\n"
        + "- **Blogger post ID:** `" + post["id"] + "`\n\n"
        + "---\n\n" + body + "\n\n---\n\n"
        + "_Archived from the public Blogger feed. The original Blogger article remains the canonical source._\n"
    )
    metadata = {
        "id": post["id"], "title": title, "url": post["url"],
        "published": post.get("published", ""), "updated": post.get("updated", ""),
        "labels": post["labels"], "blog_title": blog_title,
    }
    files = {
        folder / "README.md": content,
        folder / "metadata.json": json.dumps(metadata, ensure_ascii=False, indent=2) + "\n",
    }
    if post["html"]:
        files[folder / "article.html"] = post["html"].strip() + "\n"
    changed = False
    for path, data in files.items():
        if not path.exists() or path.read_text(encoding="utf-8") != data:
            path.write_text(data, encoding="utf-8")
            changed = True
    return folder.relative_to(ROOT).as_posix(), changed


def write_python_post(blog_title: str, post: dict) -> tuple[str, bool]:
    """Create one importable Python data module for this Blogger post."""
    PYTHON_DIR.mkdir(parents=True, exist_ok=True)
    slug = re.sub(r"[^a-z0-9]+", "_", post["title"].casefold()).strip("_")[:60] or "post"
    filename = "{}_{}.py".format(post["id"], slug)
    path = PYTHON_DIR / filename
    payload = {
        "blog_title": blog_title,
        "blog_url": BLOG_URL,
        "post_id": post["id"],
        "title": post["title"],
        "url": post["url"],
        "published": post.get("published", ""),
        "updated": post.get("updated", ""),
        "labels": post["labels"],
        "content_html": post.get("html", ""),
        "content_markdown": post.get("markdown", ""),
    }
    source = (
        '"""Blogger post data module; generated automatically.\\n'
        'Original URL: ' + post["url"] + '\\n"""\\n\\n'
        + "POST = " + json.dumps(payload, ensure_ascii=False, indent=2) + "\\n"
    )
    changed = not path.exists() or path.read_text(encoding="utf-8") != source
    if changed:
        path.write_text(source, encoding="utf-8")
    return path.relative_to(ROOT).as_posix(), changed


def write_index(blog_title: str, posts: list[dict]) -> bool:
    rows = [
        "# " + blog_title + " — Blogger Post Archive", "",
        "Source: " + BLOG_URL, "",
        "This index is updated by the daily GitHub Actions workflow.", "",
        "| Published | Article | Labels | Folder |",
        "|---|---|---|---|",
    ]
    for post in sorted(posts, key=lambda p: p.get("published", ""), reverse=True):
        year, month = year_month(post.get("published", ""))
        folder = year + "/" + month + "/" + post["id"]
        title = post["title"].replace("|", "\\|").replace("[", "\\[").replace("]", "\\]")
        labels = (", ".join(post["labels"]) or "—").replace("|", "\\|")
        rows.append("| {} | [{}]({}/README.md) | {} | `{}/` |".format(
            (post.get("published") or "Unknown")[:10], title, folder, labels, folder
        ))
    data = "\n".join(rows) + "\n"
    if not INDEX_PATH.exists() or INDEX_PATH.read_text(encoding="utf-8") != data:
        INDEX_PATH.parent.mkdir(parents=True, exist_ok=True)
        INDEX_PATH.write_text(data, encoding="utf-8")
        return True
    return False


def write_summary(blog_title: str, fetched: int, changed: int, message: str = "") -> None:
    path = os.environ.get("GITHUB_STEP_SUMMARY")
    if not path:
        return
    text = "## Blogger sync — {}\n\n- Posts fetched: **{}**\n- Files/folders changed: **{}**\n".format(
        blog_title, fetched, changed
    )
    if message:
        text += "\n" + message + "\n"
    with open(path, "a", encoding="utf-8") as handle:
        handle.write(text)


def main() -> int:
    print("Fetching public posts from " + BLOG_URL)
    try:
        blog_title, posts = fetch_posts()
        if not posts:
            raise RuntimeError("No posts were returned. Check blog visibility and Blogger feed settings.")
        changed = 0
        for post in posts:
            folder, did_change = write_post(blog_title, post)
            py_file, py_changed = write_python_post(blog_title, post)
            changed += int(py_changed)
            changed += int(did_change)
            print("{} {} — {}".format("UPDATED" if did_change else "UNCHANGED", folder, post["title"]))
            print("{} {}".format("WROTE" if py_changed else "UNCHANGED", py_file))
        changed += int(write_index(blog_title, posts))
        print("Fetched {} posts; {} changed items.".format(len(posts), changed))
        write_summary(blog_title, len(posts), changed)
        return 0
    except Exception as exc:
        print("ERROR: " + str(exc), file=sys.stderr)
        write_summary("HoneyVig", 0, 0, "Error: " + str(exc))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
