"""Check this skill's local library offline with Python 3.10+ and no packages."""

from collections import defaultdict
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
SKILL = Path("SKILL.md")


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.links = []

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key == "id":
                self.ids.append(value)
            if key in {"href", "xlink:href", "src", "poster"} and value:
                self.links.append(value)


def scan(path):
    body = (ROOT / path).read_text(encoding="utf-8")
    page = Page()
    if path.suffix == ".md":
        body = re.sub(r"^\x60{3}.*?^\x60{3}", "", body, flags=re.M | re.S)
        # This library uses inline Markdown links and simple heading fragments.
        page.links = re.findall(r"\]\(([^\s)]+)\)", body)
        for title in re.findall(r"^#+ (.+)$", body, re.M):
            slug = re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")
            page.ids.append(slug)
    else:
        if path.suffix == ".svg":
            ElementTree.fromstring(body)
        page.feed(body)
        page.links.extend(re.findall(r"""url\(['"]?([^'")]+)""", body))
    return page


def main():
    files = {f.relative_to(ROOT) for d in ("assets", "references")
             for f in (ROOT / d).rglob("*") if f.is_file()}
    docs = {SKILL} | {f for f in files if f.suffix in {".md", ".svg", ".css", ".html"}}
    readme = Path(".github/README.md")
    if (ROOT / readme).exists():
        docs.add(readme)
    pages = {f: scan(f) for f in docs}
    graph = defaultdict(set)
    sources, problems = set(), []
    count = 0
    for f, page in pages.items():
        if len(set(page.ids)) != len(page.ids):
            problems.append(f"Duplicate ID or heading in {f}")
        for link in page.links:
            url = urlsplit(link)
            if url.scheme or url.netloc:
                if f.suffix == ".md" and url.scheme == "https" and url.netloc:
                    sources.add(link)
                else:
                    problems.append(f"Unexpected external dependency in {f}: {link}")
                continue
            count += 1
            path = unquote(url.path)
            dest = (ROOT / f.parent / path).resolve() if path else ROOT / f
            if (Path(path).is_absolute() or not dest.is_relative_to(ROOT)
                    or not dest.is_file() or dest.stat().st_size == 0):
                problems.append(f"Broken or nonportable link in {f}: {link}")
                continue
            target = dest.relative_to(ROOT)
            graph[f].add(target)
            if url.fragment and (target not in pages or unquote(url.fragment) not in pages[target].ids):
                problems.append(f"Missing anchor in {f}: {link}")
    seen, todo = set(), [SKILL]
    while todo:
        current = todo.pop()
        if current not in seen:
            seen.add(current)
            todo.extend(graph[current] - seen)
    for f in sorted(files - seen):
        problems.append(f"Unreachable from {SKILL}: {f}")
    if problems:
        raise SystemExit("\n".join(problems))
    print(f"{len(files)} resources reachable, {count} local links, {len(sources)} distinct external URLs (not fetched)")


if __name__ == "__main__":
    main()
