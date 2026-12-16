#!/usr/bin/env python3
"""Diagnose and safely repair canonical links in static HTML pages.

Default mode is dry-run. Use --write only after reviewing the report; when
writing, a backup copy is created before each changed file.

Examples:
  python3 tools/fix_static_canonicals.py --root . --sitemap sitemap.xml
  python3 tools/fix_static_canonicals.py --root . --sitemap sitemap.xml --write --backup-dir .canonical-backup
"""
from __future__ import annotations

import argparse
import re
import shutil
import sys
import urllib.parse
import xml.etree.ElementTree as ET
from pathlib import Path

CANONICAL_RE = re.compile(
    r"<link\b(?=[^>]*\brel\s*=\s*['\"][^'\"]*\bcanonical\b[^'\"]*['\"])[^>]*\bhref\s*=\s*(['\"])(.*?)\1[^>]*>",
    re.IGNORECASE | re.DOTALL,
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--sitemap", type=Path, required=True)
    parser.add_argument("--write", action="store_true", help="write changes; omitted means dry-run")
    parser.add_argument("--backup-dir", type=Path, default=None)
    return parser.parse_args()


def sitemap_urls(path: Path) -> list[str]:
    root = ET.fromstring(path.read_bytes())
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    return [node.text.strip() for node in root.findall(".//sm:loc", ns) if node.text and node.text.strip()]


def local_path(url: str) -> str:
    path = urllib.parse.urlparse(url).path.lstrip("/") or "index.html"
    return f"{path}index.html" if path.endswith("/") else path


def replace_canonical(html: str, target: str) -> tuple[str, int]:
    matches = list(CANONICAL_RE.finditer(html))
    if len(matches) != 1:
        return html, len(matches)
    match = matches[0]
    quote = match.group(1)
    replacement = re.sub(
        r"(\bhref\s*=\s*)['\"](.*?)['\"]",
        rf"\\1{quote}{target}{quote}",
        match.group(0),
        count=1,
        flags=re.IGNORECASE | re.DOTALL,
    )
    return html[: match.start()] + replacement + html[match.end() :], 1


def main() -> int:
    cfg = parse_args()
    root = cfg.root.resolve()
    sitemap = cfg.sitemap if cfg.sitemap.is_absolute() else root / cfg.sitemap
    urls = sitemap_urls(sitemap)
    if not urls:
        print("ERRO: sitemap sem URLs", file=sys.stderr)
        return 2

    changes: list[tuple[Path, str, str]] = []
    errors: list[str] = []
    for url in urls:
        path = root / local_path(url)
        if not path.exists():
            errors.append(f"{url}: arquivo ausente ({path})")
            continue
        html = path.read_text(encoding="utf-8")
        matches = list(CANONICAL_RE.finditer(html))
        if len(matches) != 1:
            errors.append(f"{url}: esperado 1 canonical, encontrado {len(matches)}")
            continue
        current = matches[0].group(2)
        absolute = urllib.parse.urljoin(url, current)
        if absolute.rstrip("/") == url.rstrip("/"):
            continue
        updated, _ = replace_canonical(html, url)
        changes.append((path, absolute, url))
        if cfg.write:
            backup_dir = cfg.backup_dir or root / ".canonical-backup"
            backup_path = backup_dir / path.relative_to(root)
            backup_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, backup_path)
            path.write_text(updated, encoding="utf-8")

    mode = "ESCRITA" if cfg.write else "DRY-RUN"
    print(f"Modo: {mode}")
    print(f"URLs analisadas: {len(urls)}")
    print(f"Canonicals divergentes: {len(changes)}")
    for path, current, expected in changes:
        print(f"- {path.relative_to(root)}: {current} -> {expected}")
    if errors:
        print(f"Problemas não alterados: {len(errors)}")
        for error in errors:
            print(f"- {error}")
        return 1
    if changes and not cfg.write:
        print("Nenhuma página foi alterada. Revise a lista e reexecute com --write e --backup-dir.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
