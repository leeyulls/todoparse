#!/usr/bin/env python3
"""todoparse: Zero-dependency CLI to extract DECISION and ACTION items from meeting notes into Markdown."""
import argparse
import re
import sys

LINE_RE = re.compile(r"^(DECISION|TODO|ACTION)\s*[:\-]\s*(.+)$", re.IGNORECASE)
OWNER_RE = re.compile(r"@([A-Za-z0-9_.-]+)")
DUE_RE = re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")

def parse_notes(text: str) -> list[dict[str, str]]:
    items: list[dict[str, str]] = []
    for raw in text.splitlines():
        m = LINE_RE.match(raw.strip())
        if not m:
            continue
        kind = "DECISION" if m.group(1).upper() == "DECISION" else "ACTION"
        body = m.group(2).strip()
        om = OWNER_RE.search(body)
        dm = DUE_RE.search(body)
        items.append({
            "type": kind,
            "owner": "@" + om.group(1) if om else "-",
            "due": dm.group(1) if dm else "-",
            "text": body,
        })
    return items

def to_markdown(items: list[dict[str, str]]) -> str:
    lines = ["| Type | Owner | Due | Item |", "| :--- | :--- | :--- | :--- |"]
    for it in items:
        lines.append(f"| {it['type']} | {it['owner']} | {it['due']} | {it['text']} |")
    return "\n".join(lines) + "\n"

def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Extract meeting decisions & actions to Markdown.")
    p.add_argument("file", nargs="?", help="Meeting notes file (reads stdin if omitted)")
    args = p.parse_args(argv)
    txt = open(args.file, "r", encoding="utf-8", errors="replace").read() if args.file else sys.stdin.read()
    sys.stdout.write(to_markdown(parse_notes(txt)))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
