#!/usr/bin/env python3
"""Generate GitBook SUMMARY.md from Markdown write-ups in platform folders."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLATFORMS = ["TryHackMe", "PortSwigger", "HackTheBox", "OtherLabs"]


def main():
    lines = ["# Table of contents", "", "* [Home](README.md)", ""]

    for platform in PLATFORMS:
        folder = ROOT / platform
        if not folder.is_dir():
            continue

        files = sorted(
            p for p in folder.rglob("*.md")
            if p.name.lower() not in {"readme.md", "summary.md"}
            and not any(part.startswith(".") for part in p.relative_to(ROOT).parts)
        )
        if not files:
            continue

        lines.extend([f"## {platform}", ""])
        for path in files:
            relative = path.relative_to(ROOT).as_posix()
            title = path.stem.replace("-", " ").replace("_", " ")
            lines.append(f"* [{title}](<{relative}>)")
        lines.append("")

    output = ROOT / "SUMMARY.md"
    content = "\n".join(lines).rstrip() + "\n"
    if not output.exists() or output.read_text(encoding="utf-8") != content:
        output.write_text(content, encoding="utf-8")
        print("Updated SUMMARY.md")
    else:
        print("SUMMARY.md is already up to date")


if __name__ == "__main__":
    main()
