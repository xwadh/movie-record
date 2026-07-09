#!/usr/bin/env python3
"""Write a movie note into the configured Obsidian movie vault."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


VAULT_DIR = Path("/Users/willian/Documents/Obsidian Vault/电影")
INVALID_FILENAME_CHARS = re.compile(r'[/:*?"<>|]')


def safe_filename(title: str, year: str | None) -> str:
    cleaned_title = INVALID_FILENAME_CHARS.sub("-", title).strip()
    cleaned_title = re.sub(r"\s+", " ", cleaned_title)
    if not cleaned_title:
        raise ValueError("title cannot be empty after filename sanitization")

    cleaned_year = (year or "").strip()
    if cleaned_year:
        cleaned_year = INVALID_FILENAME_CHARS.sub("-", cleaned_year)
        return f"{cleaned_title} ({cleaned_year}).md"
    return f"{cleaned_title}.md"


def write_note(title: str, year: str | None, content: str, overwrite: bool) -> Path:
    VAULT_DIR.mkdir(parents=True, exist_ok=True)
    target = VAULT_DIR / safe_filename(title, year)

    if target.exists() and not overwrite:
        raise FileExistsError(
            f"{target} already exists. Re-run with --overwrite only after user approval."
        )

    target.write_text(content, encoding="utf-8")
    return target


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--title", required=True, help="Movie title for the filename")
    parser.add_argument("--year", default="", help="Movie year for the filename")
    parser.add_argument(
        "--content-file",
        required=True,
        type=Path,
        help="Markdown draft file to write into the Obsidian vault",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Overwrite an existing note after explicit user approval",
    )
    return parser.parse_args(argv)


def main(argv: list[str]) -> int:
    args = parse_args(argv)

    try:
        content = args.content_file.read_text(encoding="utf-8")
        target = write_note(args.title, args.year, content, args.overwrite)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    print(target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
