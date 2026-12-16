#!/usr/bin/env python3
"""Fail if published pages or stylesheets reference Google Fonts.

Examples:
  python3 tools/validate_no_google_fonts.py --root .
  python3 tools/validate_no_google_fonts.py --root . --extensions .html .css

The validator intentionally ignores generated reports, templates, Git metadata,
and dependencies so audit artifacts cannot create false positives.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

DEFAULT_EXTENSIONS = {".html"}
EXCLUDED_PARTS = {".git", "node_modules", "audits", "templates", "__pycache__"}
PATTERNS = (
    re.compile(r"fonts\.googleapis\.com", re.IGNORECASE),
    re.compile(r"fonts\.gstatic\.com", re.IGNORECASE),
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="Project root")
    parser.add_argument(
        "--extensions",
        nargs="+",
        default=sorted(DEFAULT_EXTENSIONS),
        help="File extensions to scan, e.g. .html .css",
    )
    return parser.parse_args()


def files_to_scan(root: Path, extensions: set[str]) -> list[Path]:
    return sorted(
        path
        for path in root.rglob("*")
        if path.is_file()
        and path.suffix.lower() in extensions
        and not any(part in EXCLUDED_PARTS for part in path.relative_to(root).parts)
    )


def find_hits(path: Path) -> list[tuple[int, str]]:
    hits: list[tuple[int, str]] = []
    for line_number, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        for pattern in PATTERNS:
            if pattern.search(line):
                hits.append((line_number, pattern.pattern))
    return hits


def main() -> int:
    args = parse_args()
    root = args.root.resolve()
    if not root.is_dir():
        print(f"ERRO: raiz não encontrada: {root}", file=sys.stderr)
        return 2

    extensions = {ext if ext.startswith(".") else f".{ext}" for ext in args.extensions}
    files = files_to_scan(root, extensions)
    findings: list[tuple[Path, int, str]] = []
    for path in files:
        findings.extend((path, line, pattern) for line, pattern in find_hits(path))

    print(f"Arquivos verificados: {len(files)}")
    print(f"Extensões: {', '.join(sorted(extensions))}")
    print(f"Referências Google Fonts: {len(findings)}")

    if findings:
        print("\nFALHA: referências encontradas:")
        for path, line, pattern in findings:
            print(f"- {path.relative_to(root)}:{line} [{pattern}]")
        return 1

    print("OK: nenhuma referência a fonts.googleapis.com ou fonts.gstatic.com foi encontrada.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except BrokenPipeError:
        # Allow commands such as `... | head` without a traceback.
        pass
