#!/usr/bin/env python3
"""Fail when Lighthouse CLS or LCP regress beyond configured guardrails."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path, required=True, help="lighthouse-comparison.json")
    parser.add_argument("--max-cls", type=float, default=0.10, help="Absolute CLS ceiling")
    parser.add_argument("--max-cls-regression", type=float, default=0.02, help="Allowed absolute CLS regression")
    parser.add_argument("--max-lcp-ms", type=float, default=2500, help="Absolute LCP ceiling in milliseconds")
    parser.add_argument("--max-lcp-regression-ms", type=float, default=250, help="Allowed absolute LCP regression in milliseconds")
    parser.add_argument("--max-lcp-regression-percent", type=float, default=0.10, help="Allowed relative LCP regression")
    return parser.parse_args()


def number(data: dict, *keys: str) -> float:
    value = data
    for key in keys:
        value = value[key]
    return float(value)


def main() -> int:
    args = parse_args()
    report = json.loads(args.report.read_text(encoding="utf-8"))
    failures: list[str] = []
    warnings: list[str] = []

    print("# Lighthouse regression guardrails")
    print()
    print(f"- CLS ceiling: `{args.max_cls:.3f}`")
    print(f"- Allowed CLS regression: `+{args.max_cls_regression:.3f}`")
    print(f"- LCP ceiling: `{args.max_lcp_ms:.0f} ms`")
    print(f"- Allowed LCP regression: `+{args.max_lcp_regression_ms:.0f} ms` and `+{args.max_lcp_regression_percent:.0%}`")
    print()

    for scenario in ("mobile", "desktop"):
        before = report["metrics"][scenario]["before"]
        after = report["metrics"][scenario]["after"]
        before_cls = number(before, "cls", "median")
        after_cls = number(after, "cls", "median")
        before_lcp = number(before, "lcp_ms", "median")
        after_lcp = number(after, "lcp_ms", "median")
        cls_delta = after_cls - before_cls
        lcp_delta = after_lcp - before_lcp
        allowed_lcp_delta = max(args.max_lcp_regression_ms, before_lcp * args.max_lcp_regression_percent)

        print(f"## {scenario.title()}")
        print(f"- CLS: `{before_cls:.6f}` → `{after_cls:.6f}` (delta `{cls_delta:+.6f}`)")
        print(f"- LCP: `{before_lcp:.0f} ms` → `{after_lcp:.0f} ms` (delta `{lcp_delta:+.0f} ms`)")

        if cls_delta > args.max_cls_regression:
            failures.append(f"{scenario}: CLS piorou {cls_delta:+.6f}, acima do limite +{args.max_cls_regression:.3f}")
        elif after_cls > args.max_cls and before_cls <= args.max_cls:
            failures.append(
                f"{scenario}: CLS cruzou o limite absoluto, de {before_cls:.6f} "
                f"para {after_cls:.6f} (limite {args.max_cls:.3f})"
            )
        elif after_cls > args.max_cls:
            warnings.append(
                f"{scenario}: CLS permanece acima do limite absoluto "
                f"({after_cls:.6f} > {args.max_cls:.3f}); problema já presente na baseline"
            )
        elif cls_delta > 0:
            warnings.append(f"{scenario}: CLS piorou {cls_delta:+.6f}, mas permanece dentro do limite")

        if lcp_delta > allowed_lcp_delta:
            failures.append(f"{scenario}: LCP piorou {lcp_delta:+.0f} ms, acima do limite +{allowed_lcp_delta:.0f} ms")
        elif after_lcp > args.max_lcp_ms and before_lcp <= args.max_lcp_ms:
            failures.append(
                f"{scenario}: LCP cruzou o limite absoluto, de {before_lcp:.0f} ms "
                f"para {after_lcp:.0f} ms (limite {args.max_lcp_ms:.0f} ms)"
            )
        elif after_lcp > args.max_lcp_ms:
            warnings.append(
                f"{scenario}: LCP permanece acima do limite absoluto "
                f"({after_lcp:.0f} ms > {args.max_lcp_ms:.0f} ms); problema já presente na baseline"
            )
        elif lcp_delta > 0:
            warnings.append(f"{scenario}: LCP piorou {lcp_delta:+.0f} ms, mas permanece dentro do limite")
        print()

    if warnings:
        print("### Avisos")
        for warning in warnings:
            print(f"- {warning}")
        print()

    if failures:
        print("## ALERTA: regressão bloqueante")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print("## OK: nenhuma regressão bloqueante de CLS ou LCP encontrada")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
