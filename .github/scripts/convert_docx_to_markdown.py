#!/usr/bin/env python3
"""Convert one DOCX file to a reviewable Markdown file beside the source."""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path


def title_for(path: Path) -> str:
    value = re.sub(r"[_-]+", " ", path.stem).strip()
    return value.title() or path.name


def main() -> int:
    if len(sys.argv) != 2:
        print(f"Usage: {Path(sys.argv[0]).name} path/to/file.docx", file=sys.stderr)
        return 2

    source = Path(sys.argv[1])
    if not source.is_file():
        print(f"DOCX file not found: {source}", file=sys.stderr)
        return 2
    if source.suffix.lower() != ".docx":
        print(f"Expected .docx input: {source}", file=sys.stderr)
        return 2

    pandoc = shutil.which("pandoc")
    if pandoc is None:
        print("Pandoc is not installed on the GitHub Actions runner.", file=sys.stderr)
        return 1

    result = subprocess.run(
        [pandoc, str(source), "--from=docx", "--to=gfm", "--wrap=none"],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        print(result.stderr.strip() or f"Pandoc failed for {source}", file=sys.stderr)
        return result.returncode or 1

    relative_source = source.as_posix()
    output = source.with_suffix(".md")
    body = result.stdout.strip()
    generated = "\n".join(
        [
            f"# {title_for(source)}",
            "",
            "<!-- Generated automatically from DOCX by GitHub Actions. Edit the DOCX source, not this file. -->",
            f"> Source: `{relative_source}`  ",
            "> Converter: `Pandoc via GitHub Actions`",
            "",
            body,
            "",
            "## Conversion notes",
            "",
            "- Visual page layout, comments, Track Changes, headers, footers, and complex fields require review against the DOCX.",
            "- Tables and links were extracted by Pandoc but should be checked before treating this Markdown as approved source.",
            "",
        ]
    )
    output.write_text(generated, encoding="utf-8")
    print(f"Converted {source} -> {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
