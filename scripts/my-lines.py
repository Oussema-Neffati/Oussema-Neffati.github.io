#!/usr/bin/env python3
"""Keep the lines in content/my-lines.md and index.html in step.

    python3 scripts/my-lines.py          check: exit 1 if any line differs or is missing
    python3 scripts/my-lines.py --write  copy every line from my-lines.md into index.html

Each "## id" entry in my-lines.md fills the element with data-line="id" in index.html.
Standard library only; the site itself has no build step.
"""
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MD = ROOT / "content" / "my-lines.md"
PAGE = ROOT / "index.html"


def read_lines():
    lines, key, buf = {}, None, []
    for raw in MD.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^##\s+([a-z0-9-]+)\s*$", raw)
        if m:
            if key:
                lines[key] = " ".join(buf).strip()
            key, buf = m.group(1), []
        elif key and raw.strip():
            buf.append(raw.strip())
    if key:
        lines[key] = " ".join(buf).strip()
    return lines


def element(key):
    # <tag ... data-line="key" ...>text</tag>, text without nested tags
    return re.compile(r'(<(\w+)[^>]*\sdata-line="%s"[^>]*>)([^<]*)(</\2>)' % re.escape(key))


def main():
    write = "--write" in sys.argv[1:]
    lines = read_lines()
    page = PAGE.read_text(encoding="utf-8")
    problems = []
    for key, text in lines.items():
        pat = element(key)
        found = pat.findall(page)
        if len(found) != 1:
            problems.append(f"{key}: expected 1 data-line element in index.html, found {len(found)}")
            continue
        current = html.unescape(found[0][2]).strip()
        if current != text:
            if write:
                page = pat.sub(lambda m: m.group(1) + html.escape(text, quote=False) + m.group(4), page)
                print(f"updated {key}")
            else:
                problems.append(f"{key}: index.html differs from my-lines.md")
    for key in sorted(set(re.findall(r'data-line="([a-z0-9-]+)"', page)) - set(lines)):
        problems.append(f"{key}: in index.html but not in my-lines.md")
    if write:
        PAGE.write_text(page, encoding="utf-8")
    for p in problems:
        print(p)
    if problems:
        sys.exit(1)
    if not write:
        print(f"ok: {len(lines)} lines match")


if __name__ == "__main__":
    main()
