#!/usr/bin/env python3
"""Validate canonical and hreflang links from a local site or staging URL.

Examples:
  python3 tools/validate_seo_links.py --local-root . --sitemap sitemap.xml
  python3 tools/validate_seo_links.py --base-url https://staging.example.com --sitemap https://staging.example.com/sitemap.xml
"""
from __future__ import annotations

import argparse
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path


class LinkParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.canonicals: list[str] = []
        self.alternates: list[tuple[str, str]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() != "link":
            return
        data = {key.lower(): value or "" for key, value in attrs}
        rel = {part.lower() for part in data.get("rel", "").split()}
        href = data.get("href", "")
        if "canonical" in rel and href:
            self.canonicals.append(href)
        if "alternate" in rel and data.get("hreflang") and href:
            self.alternates.append((data["hreflang"], href))


def args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--local-root", type=Path)
    source.add_argument("--base-url")
    parser.add_argument("--sitemap", required=True, help="Local XML path or HTTP URL")
    parser.add_argument("--timeout", type=float, default=15)
    parser.add_argument("--allow-redirects", action="store_true")
    return parser.parse_args()


def read_source(url_or_path: str, base_url: str | None, root: Path | None, timeout: float) -> tuple[str, str, int, bool]:
    if root is not None:
        path = Path(url_or_path)
        if not path.is_absolute():
            path = root / path
        if not path.exists():
            raise FileNotFoundError(str(path))
        return path.read_text(encoding="utf-8"), url_or_path, 200, False

    url = urllib.parse.urljoin(base_url.rstrip("/") + "/", url_or_path.lstrip("/")) if not url_or_path.startswith("http") else url_or_path
    request = urllib.request.Request(url, headers={"User-Agent": "Reinar-SEO-QA/1.0"})
    opener = urllib.request.build_opener(urllib.request.HTTPRedirectHandler() if True else urllib.request.HTTPRedirectHandler())
    with opener.open(request, timeout=timeout) as response:
        final_url = response.geturl()
        return response.read().decode("utf-8", errors="replace"), final_url, response.status, final_url != url


def sitemap_urls(source: str, base_url: str | None, root: Path | None, timeout: float) -> list[str]:
    if root is not None:
        xml = Path(source)
        if not xml.is_absolute():
            xml = root / xml
        content = xml.read_bytes()
    else:
        content, _, status, _ = read_source(source, base_url, None, timeout)
        if status != 200:
            raise RuntimeError(f"Sitemap retornou HTTP {status}")
        content = content.encode()
    tree = ET.fromstring(content)
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    return [node.text.strip() for node in tree.findall(".//sm:loc", ns) if node.text]


def local_path_from_url(url: str, root: Path) -> str:
    parsed = urllib.parse.urlparse(url)
    path = parsed.path.lstrip("/") or "index.html"
    if path.endswith("/"):
        path += "index.html"
    return path


def normalize_url(url: str) -> str:
    parsed = urllib.parse.urlsplit(url)
    path = parsed.path.rstrip('/') or '/'
    return urllib.parse.urlunsplit((parsed.scheme.lower(), parsed.netloc.lower(), path, '', ''))


def main() -> int:
    cfg = args()
    base = cfg.base_url
    root = cfg.local_root.resolve() if cfg.local_root else None
    urls = sitemap_urls(cfg.sitemap, base, root, cfg.timeout)
    if not urls:
        print("ERRO: sitemap sem URLs", file=sys.stderr)
        return 2

    errors: list[str] = []
    known = {normalize_url(url): url for url in urls}
    parsed_pages: dict[str, LinkParser] = {}
    for listed_url in urls:
        try:
            if root is not None:
                html, final_url, status, redirected = read_source(local_path_from_url(listed_url, root), None, root, cfg.timeout)
            else:
                html, final_url, status, redirected = read_source(listed_url, base, None, cfg.timeout)
        except (OSError, urllib.error.URLError, ET.ParseError) as exc:
            errors.append(f"{listed_url}: falha de leitura: {exc}")
            continue
        if status != 200:
            errors.append(f"{listed_url}: HTTP {status}")
        if redirected and not cfg.allow_redirects:
            errors.append(f"{listed_url}: redirect inesperado para {final_url}")

        parser = LinkParser()
        parser.feed(html)
        parsed_pages[normalize_url(listed_url)] = parser
        if len(parser.canonicals) != 1:
            errors.append(f"{listed_url}: esperado 1 canonical, encontrado {len(parser.canonicals)}")
            continue
        canonical = urllib.parse.urljoin(final_url, parser.canonicals[0])
        if canonical.rstrip("/") != listed_url.rstrip("/"):
            errors.append(f"{listed_url}: canonical divergente: {canonical}")

        seen_languages: set[str] = set()
        for language, target in parser.alternates:
            if language in seen_languages:
                errors.append(f"{listed_url}: hreflang duplicado: {language}")
            seen_languages.add(language)
            absolute_target = urllib.parse.urljoin(final_url, target)
            if root is not None:
                target_path = local_path_from_url(absolute_target, root)
                if not (root / target_path).exists():
                    errors.append(f"{listed_url}: destino hreflang inexistente: {absolute_target}")
            elif normalize_url(absolute_target) not in known:
                errors.append(f"{listed_url}: destino hreflang ausente do sitemap: {absolute_target}")

        if parser.alternates and "x-default" not in seen_languages:
            errors.append(f"{listed_url}: grupo com hreflang sem x-default")

    for source_url, parser in parsed_pages.items():
        for language, target in parser.alternates:
            if root is not None:
                target_url = normalize_url(urllib.parse.urljoin(source_url, target))
            else:
                target_url = normalize_url(urllib.parse.urljoin(source_url, target))
            target_parser = parsed_pages.get(target_url)
            if not target_parser:
                continue
            source_present = any(
                normalize_url(urllib.parse.urljoin(target_url, back_target)) == source_url
                for _, back_target in target_parser.alternates
            )
            if not source_present:
                errors.append(f"{source_url}: hreflang {language} não é recíproco em {target_url}")

    print(f"URLs verificadas: {len(urls)}")
    if errors:
        print(f"Falhas: {len(errors)}")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Canonical e hreflang: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
