#!/usr/bin/env python3
"""Generate GitBook SUMMARY.md while preserving the repository folder tree."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLATFORMS = ["PortSwigger", "TryHackMe", "HackTheBox", "OtherLabs"]


def markdown_label(path: Path) -> str:
    # Keep the .md extension to match the repository tree shown in GitBook.
    return path.name


def render_directory(folder: Path, indent: int = 0) -> list[str]:
    lines = []
    entries = sorted(folder.iterdir(), key=lambda p: (p.is_file(), p.name.casefold()))
    for entry in entries:
        if entry.name.startswith(".") or entry.name.lower() in {"readme.md", "summary.md"}:
            continue
        prefix = "  " * indent + "* "
        if entry.is_dir():
            children = [p for p in entry.iterdir() if not p.name.startswith(".")]
            if not children:
                continue
            lines.append(prefix + entry.name)
            lines.extend(render_directory(entry, indent + 1))
        elif entry.is_file() and entry.suffix.lower() == ".md":
            relative = entry.relative_to(ROOT).as_posix()
            lines.append(prefix + f"[{markdown_label(entry)}](<{relative}>)")
    return lines


def main():
    lines = ["# Table of contents", "", "* [Home](README.md)", ""]
    for platform in PLATFORMS:
        folder = ROOT / platform
        if not folder.is_dir():
            continue
        children = [p for p in folder.iterdir() if not p.name.startswith(".")]
        if not children:
            continue
        lines.append(f"* {platform}")
        lines.extend(render_directory(folder, 1))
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
