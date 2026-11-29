#!/usr/bin/env python3
"""Update the README write-up index from platform Markdown files."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLATFORMS = ["TryHackMe", "HackTheBox", "PortSwigger", "OtherLabs"]
EMOJI = {"TryHackMe": "🟠", "HackTheBox": "🔴", "PortSwigger": "🟡", "OtherLabs": "🟢"}

def main():
    readme = ROOT / "README.md"
    content = readme.read_text(encoding="utf-8")
    sections = []
    for platform in PLATFORMS:
        folder = ROOT / platform
        if not folder.is_dir():
            continue
        files = sorted(p for p in folder.rglob("*.md")
            if p.name.lower() not in {"readme.md", "summary.md"}
            and not any(part.startswith(".") for part in p.relative_to(ROOT).parts))
        if not files:
            continue
        rows = [f"### {EMOJI[platform]} {platform}", "", "| Write-up |", "|---|"]
        for path in files:
            relative = path.relative_to(ROOT).as_posix()
            title = path.stem.replace("-", " ").replace("_", " ")
            rows.append(f"| [{title}](<./{relative}>) |")
        sections.append("\n".join(rows))
    generated = "\n\n".join(sections) if sections else "No write-ups added yet."
    pattern = r"(<!-- WRITEUPS_START -->).*?(<!-- WRITEUPS_END -->)"
    replacement = lambda m: m.group(1) + "\n\n" + generated + "\n\n" + m.group(2)
    updated = re.sub(pattern, replacement, content, flags=re.DOTALL)
    if updated != content:
        readme.write_text(updated, encoding="utf-8")
        print("Updated README.md")
    else:
        print("README.md is already up to date")

if __name__ == "__main__":
    main()
