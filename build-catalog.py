#!/usr/bin/env python3
"""
Scans every subfolder for .md files and writes scripts.jsonl automatically.
A folder can contain multiple .md files (submodules) — each becomes its
own teleprompter entry, grouped under the folder's title in the menu.

Ordering: files sort alphabetically, so prefix with numbers to control it
(00-, 01-, 02-, ...). The FIRST file in each folder is always treated as
the "Overview" / main entry; the rest become indented sub-items.

Usage: ./generate-manifest.py   (or: python3 generate-manifest.py)
"""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "catalog.jsonl"

IGNORE_PREFIX = "."  # skip hidden files


def to_title_case(text: str) -> str:
    """'slug-name' or 'slug_name' -> 'Slug Name'"""
    words = re.sub(r"[-_]", " ", text).split()
    return " ".join(w.capitalize() for w in words)


def folder_title(folder_name: str) -> str:
    """'002-overview' -> '002 – Overview'"""
    match = re.match(r"^(\d+)-?(.*)$", folder_name)
    if match and match.group(1):
        number, words = match.group(1), match.group(2)
        return f"{number} – {to_title_case(words)}" if words else number
    return to_title_case(folder_name)


def strip_leading_number(stem: str) -> str:
    return re.sub(r"^\d+-", "", stem)


def main():
    entries = []

    for folder in sorted(ROOT.iterdir()):
        if not folder.is_dir():
            continue
        if folder.name.startswith(IGNORE_PREFIX):
            continue

        md_files = sorted(folder.glob("*.md"))
        if not md_files:
            continue

        group_title = folder_title(folder.name)

        for index, md_path in enumerate(md_files):
            stem = md_path.stem

            if index == 0:
                sub_title = "Overview"
            else:
                sub_title = to_title_case(strip_leading_number(stem))

            entries.append({
                "id": f"{folder.name}/{stem}",
                "group": group_title,
                "title": sub_title,
                "file": f"{folder.name}/{md_path.name}",
            })

    with OUT.open("w", encoding="utf-8") as f:
        for entry in entries:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")

    print(f"Wrote {len(entries)} script(s) to scripts.jsonl")


if __name__ == "__main__":
    main()