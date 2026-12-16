#!/usr/bin/env python3
"""Run repeatable Lighthouse before/after comparisons.

Examples:
  python3 tools/compare_lighthouse.py \
    --before http://127.0.0.1:3001/portfolio.html \
    --after http://127.0.0.1:3000/portfolio.html \
    --output-dir audits/lighthouse-comparison \
    --runs 3

The command requires Node.js/npx and the Lighthouse package available through npx.
It produces JSON reports, optional individual HTML reports, and consolidated
Markdown/HTML comparison summaries.
"""
from __future__ import annotations

import argparse
import json
import shutil
import statistics
import subprocess
import sys
from html import escape
from pathlib import Path
from urllib.parse import urlparse


SCENARIOS = {
    "mobile": [],
    "desktop": ["--preset=desktop"],
}
METRICS = {
    "performance": ("categories", "performance", "score"),
    "cls": ("audits", "cumulative-layout-shift", "numericValue"),
    "lcp_ms": ("audits", "largest-contentful-paint", "numericValue"),
    "fcp_ms": ("audits", "first-contentful-paint", "numericValue"),
    "tbt_ms": ("audits", "total-blocking-time", "numericValue"),
    "transfer_bytes": ("audits", "total-byte-weight", "numericValue"),
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--before", required=True, help="Before URL")
    parser.add_argument("--after", required=True, help="After URL")
    parser.add_argument("--output-dir", type=Path, default=Path("audits/lighthouse-comparison"))
    parser.add_argument("--runs", type=int, default=3, help="Runs per state and device (default: 3)")
    parser.add_argument("--skip-html", action="store_true", help="Skip individual Lighthouse HTML reports")
    parser.add_argument("--lighthouse-bin", default="npx", help="Lighthouse launcher, default: npx")
    parser.add_argument(
        "--lighthouse-package",
        default="lighthouse@13.8.0",
        help="Package passed to npx (default: lighthouse@13.8.0)",
    )
    return parser.parse_args()


def validate_url(value: str) -> str:
    parsed = urlparse(value)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise ValueError(f"URL inválida: {value}")
    return value


def run_lighthouse(binary: str, package: str, url: str, output_json: Path, extra: list[str]) -> None:
    command = [
        binary,
        "--yes",
        package,
        url,
        "--only-categories=performance",
        "--output=json",
        f"--output-path={output_json}",
        "--chrome-flags=--headless --no-sandbox --disable-dev-shm-usage",
        "--no-enable-error-reporting",
        "--quiet",
        *extra,
    ]
    subprocess.run(command, check=True)


def run_html(binary: str, package: str, url: str, output_html: Path, extra: list[str]) -> None:
    command = [
        binary,
        "--yes",
        package,
        url,
        "--only-categories=performance",
        "--output=html",
        f"--output-path={output_html}",
        "--chrome-flags=--headless --no-sandbox --disable-dev-shm-usage",
        "--no-enable-error-reporting",
        "--quiet",
        *extra,
    ]
    subprocess.run(command, check=True)


def metric(data: dict, name: str) -> float | None:
    section, key, field = METRICS[name]
    value = data.get(section, {}).get(key, {}).get(field)
    if value is None:
        return None
    if name == "performance":
        return float(value) * 100
    return float(value)


def fmt(name: str, value: float | None) -> str:
    if value is None:
        return "n/a"
    if name == "performance":
        return f"{value:.0f}"
    if name == "cls":
        return f"{value:.6f}"
    if name == "transfer_bytes":
        return f"{value / 1024:.0f} KiB"
    return f"{value:.0f} ms"


def aggregate(files: list[Path]) -> dict[str, dict[str, float | None]]:
    values: dict[str, list[float]] = {name: [] for name in METRICS}
    for path in files:
        data = json.loads(path.read_text(encoding="utf-8"))
        for name in METRICS:
            value = metric(data, name)
            if value is not None:
                values[name].append(value)
    result: dict[str, dict[str, float | None]] = {}
    for name, items in values.items():
        result[name] = {
            "mean": statistics.mean(items) if items else None,
            "median": statistics.median(items) if items else None,
            "runs": len(items),
        }
    return result


def delta(before: float | None, after: float | None) -> str:
    if before is None or after is None:
        return "n/a"
    change = after - before
    return f"{change:+.6f}" if abs(change) < 1 else f"{change:+.0f}"


def write_summary(output: Path, results: dict) -> None:
    lines = [
        "# Lighthouse before/after comparison",
        "",
        f"- Before: `{results['before_url']}`",
        f"- After: `{results['after_url']}`",
        f"- Runs per state/device: `{results['runs']}`",
        "- Category: `performance`",
        "",
    ]
    for scenario in SCENARIOS:
        lines += [f"## {scenario.title()}", "", "| Metric | Before median | After median | Delta |", "|---|---:|---:|---:|"]
        before = results["metrics"][scenario]["before"]
        after = results["metrics"][scenario]["after"]
        for name in METRICS:
            b = before[name]["median"]
            a = after[name]["median"]
            lines.append(f"| {name} | {fmt(name, b)} | {fmt(name, a)} | {delta(b, a)} |")
        lines += ["", "Median is preferred because Lighthouse lab runs can vary, especially when external resources are present.", ""]
    (output / "lighthouse-comparison.md").write_text("\n".join(lines), encoding="utf-8")


def cell_class(name: str, before: float | None, after: float | None) -> str:
    if before is None or after is None or before == after:
        return "neutral"
    improved = after > before if name == "performance" else after < before
    return "improved" if improved else "regressed"


def write_html_summary(output: Path, results: dict) -> None:
    cards: list[str] = []
    for scenario in SCENARIOS:
        before = results["metrics"][scenario]["before"]
        after = results["metrics"][scenario]["after"]
        rows: list[str] = []
        for name in METRICS:
            b = before[name]["median"]
            a = after[name]["median"]
            rows.append(
                "<tr>"
                f"<th scope=\"row\">{escape(name)}</th>"
                f"<td>{escape(fmt(name, b))}</td>"
                f"<td>{escape(fmt(name, a))}</td>"
                f"<td class=\"{cell_class(name, b, a)}\">{escape(delta(b, a))}</td>"
                "</tr>"
            )
        cards.append(
            f"""<section class="scenario">
              <h2>{escape(scenario.title())}</h2>
              <table>
                <thead><tr><th scope="col">Métrica</th><th scope="col">Antes</th><th scope="col">Depois</th><th scope="col">Variação</th></tr></thead>
                <tbody>{''.join(rows)}</tbody>
              </table>
            </section>"""
        )
    html = f"""<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Comparação Lighthouse antes/depois</title>
  <style>
    :root {{ color-scheme: light; font-family: Inter, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; color: #17213a; background: #f5f7fb; }}
    body {{ margin: 0; }}
    main {{ max-width: 1080px; margin: 0 auto; padding: 42px 22px 64px; }}
    header {{ background: #17213a; color: #fff; padding: 28px 30px; border-radius: 16px; box-shadow: 0 12px 30px rgba(23,33,58,.14); }}
    h1 {{ margin: 0 0 12px; font-size: clamp(26px, 4vw, 42px); }}
    h2 {{ margin: 0 0 18px; font-size: 22px; }}
    p {{ line-height: 1.55; }}
    .meta {{ color: #cbd6ee; font-size: 14px; overflow-wrap: anywhere; }}
    .scenario {{ background: #fff; border: 1px solid #dce3f0; border-radius: 14px; margin-top: 24px; padding: 24px; box-shadow: 0 6px 20px rgba(23,33,58,.06); overflow-x: auto; }}
    table {{ width: 100%; border-collapse: collapse; min-width: 560px; }}
    th, td {{ padding: 13px 12px; border-bottom: 1px solid #e7ebf2; text-align: right; white-space: nowrap; }}
    th:first-child, td:first-child {{ text-align: left; }}
    thead th {{ color: #65718b; font-size: 12px; letter-spacing: .04em; text-transform: uppercase; }}
    tbody th {{ font-weight: 650; }}
    .improved {{ color: #18794e; font-weight: 700; background: #edf9f2; }}
    .regressed {{ color: #b42318; font-weight: 700; background: #fff1f0; }}
    .neutral {{ color: #65718b; }}
    .note {{ margin-top: 28px; color: #65718b; font-size: 14px; }}
    code {{ background: rgba(255,255,255,.12); padding: 2px 5px; border-radius: 4px; }}
  </style>
</head>
<body>
  <main>
    <header>
      <h1>Comparação Lighthouse antes/depois</h1>
      <div class="meta">Antes: <code>{escape(results['before_url'])}</code></div>
      <div class="meta">Depois: <code>{escape(results['after_url'])}</code></div>
      <div class="meta">Rodadas por estado/dispositivo: {results['runs']} · Mediana das execuções · Lighthouse focado em Performance</div>
    </header>
    {''.join(cards)}
    <p class="note">Variação positiva indica melhora apenas para Performance. Para CLS, LCP, FCP, TBT e transferência, valores menores são melhores. As métricas são dados de laboratório e podem variar com fontes, rede e recursos externos.</p>
  </main>
</body>
</html>
"""
    (output / "lighthouse-comparison.html").write_text(html, encoding="utf-8")


def main() -> int:
    args = parse_args()
    if args.runs < 1:
        raise SystemExit("--runs deve ser pelo menos 1")
    before_url = validate_url(args.before)
    after_url = validate_url(args.after)
    if shutil.which(args.lighthouse_bin) is None:
        raise SystemExit(f"Comando não encontrado: {args.lighthouse_bin}")

    output = args.output_dir.resolve()
    output.mkdir(parents=True, exist_ok=True)
    results = {
        "before_url": before_url,
        "after_url": after_url,
        "runs": args.runs,
        "metrics": {},
    }

    for scenario, extra in SCENARIOS.items():
        scenario_dir = output / scenario
        scenario_dir.mkdir(exist_ok=True)
        json_files = {"before": [], "after": []}
        for state, url in (("before", before_url), ("after", after_url)):
            for run in range(1, args.runs + 1):
                stem = f"{state}-{scenario}-{run}"
                json_path = scenario_dir / f"{stem}.json"
                run_lighthouse(args.lighthouse_bin, args.lighthouse_package, url, json_path, extra)
                json_files[state].append(json_path)
                if not args.skip_html:
                    run_html(args.lighthouse_bin, args.lighthouse_package, url, scenario_dir / f"{stem}.html", extra)
        results["metrics"][scenario] = {
            "before": aggregate(json_files["before"]),
            "after": aggregate(json_files["after"]),
        }

    (output / "lighthouse-comparison.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
    write_summary(output, results)
    write_html_summary(output, results)
    print((output / "lighthouse-comparison.md").relative_to(Path.cwd()) if output.is_relative_to(Path.cwd()) else output / "lighthouse-comparison.md")
    print((output / "lighthouse-comparison.html").relative_to(Path.cwd()) if output.is_relative_to(Path.cwd()) else output / "lighthouse-comparison.html")
    for scenario in SCENARIOS:
        b = results["metrics"][scenario]["before"]["cls"]["median"]
        a = results["metrics"][scenario]["after"]["cls"]["median"]
        print(f"{scenario}: before CLS={fmt('cls', b)} after CLS={fmt('cls', a)} delta={delta(b, a)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
