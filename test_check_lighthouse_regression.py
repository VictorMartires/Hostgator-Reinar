#!/usr/bin/env python3
"""Tests for the Lighthouse CLS/LCP regression guardrail."""
from __future__ import annotations

import contextlib
import io
import importlib.util
import json
import sys
import subprocess
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "tools" / "check_lighthouse_regression.py"
SPEC = importlib.util.spec_from_file_location("check_lighthouse_regression", SCRIPT)
CHECKER = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(CHECKER)


class CheckLighthouseRegressionTests(unittest.TestCase):
    """Exercise the command-line contract with representative report fixtures."""

    def run_checker(self, report: dict, *extra_args: str) -> SimpleNamespace:
        with tempfile.TemporaryDirectory() as temporary_directory:
            report_path = Path(temporary_directory) / "lighthouse-comparison.json"
            report_path.write_text(json.dumps(report), encoding="utf-8")
            command = [str(SCRIPT), "--report", str(report_path), *extra_args]
            stdout = io.StringIO()
            stderr = io.StringIO()
            with patch.object(CHECKER.sys, "argv", command):
                with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                    returncode = CHECKER.main()
            return SimpleNamespace(returncode=returncode, stdout=stdout.getvalue(), stderr=stderr.getvalue())

    @staticmethod
    def report(
        *,
        mobile_before: tuple[float, float] = (0.05, 1800),
        mobile_after: tuple[float, float] = (0.05, 1800),
        desktop_before: tuple[float, float] = (0.04, 1600),
        desktop_after: tuple[float, float] = (0.04, 1600),
    ) -> dict:
        def metrics(values: tuple[float, float]) -> dict:
            cls, lcp_ms = values
            return {"cls": {"median": cls}, "lcp_ms": {"median": lcp_ms}}

        return {
            "metrics": {
                "mobile": {"before": metrics(mobile_before), "after": metrics(mobile_after)},
                "desktop": {"before": metrics(desktop_before), "after": metrics(desktop_after)},
            }
        }

    def test_unchanged_metrics_pass(self) -> None:
        result = self.run_checker(self.report())

        self.assertEqual(result.returncode, 0)
        self.assertIn("OK: nenhuma regressão bloqueante", result.stdout)
        self.assertNotIn("ALERTA: regressão bloqueante", result.stdout)

    def test_small_regression_within_guardrail_passes_with_warning(self) -> None:
        report = self.report(
            mobile_after=(0.06, 1900),
            desktop_after=(0.045, 1700),
        )
        result = self.run_checker(report)

        self.assertEqual(result.returncode, 0)
        self.assertIn("Avisos", result.stdout)
        self.assertIn("CLS piorou", result.stdout)
        self.assertIn("LCP piorou", result.stdout)

    def test_cls_regression_beyond_allowed_delta_fails(self) -> None:
        report = self.report(mobile_after=(0.08, 1800))
        result = self.run_checker(report)

        self.assertEqual(result.returncode, 1)
        self.assertIn("mobile: CLS piorou", result.stdout)
        self.assertIn("ALERTA: regressão bloqueante", result.stdout)

    def test_cls_absolute_limit_crossing_fails(self) -> None:
        report = self.report(mobile_before=(0.095, 1800), mobile_after=(0.11, 1800))
        result = self.run_checker(report)

        self.assertEqual(result.returncode, 1)
        self.assertIn("mobile: CLS cruzou o limite absoluto", result.stdout)

    def test_lcp_absolute_limit_crossing_fails(self) -> None:
        report = self.report(mobile_before=(0.05, 2400), mobile_after=(0.05, 2600))
        result = self.run_checker(report)

        self.assertEqual(result.returncode, 1)
        self.assertIn("mobile: LCP cruzou o limite absoluto", result.stdout)

    def test_lcp_regression_beyond_relative_and_absolute_delta_fails(self) -> None:
        report = self.report(mobile_before=(0.05, 1000), mobile_after=(0.05, 1400))
        result = self.run_checker(report)

        self.assertEqual(result.returncode, 1)
        self.assertIn("mobile: LCP piorou", result.stdout)

    def test_preexisting_absolute_violations_are_warnings_when_stable(self) -> None:
        report = self.report(
            mobile_before=(0.12, 3000),
            mobile_after=(0.12, 3000),
            desktop_before=(0.11, 2800),
            desktop_after=(0.11, 2800),
        )
        result = self.run_checker(report)

        self.assertEqual(result.returncode, 0)
        self.assertIn("problema já presente na baseline", result.stdout)
        self.assertNotIn("ALERTA: regressão bloqueante", result.stdout)

    def test_worsening_preexisting_lcp_still_fails(self) -> None:
        report = self.report(
            mobile_before=(0.12, 3000),
            mobile_after=(0.12, 3400),
        )
        result = self.run_checker(report)

        self.assertEqual(result.returncode, 1)
        self.assertIn("mobile: LCP piorou", result.stdout)

    def test_script_entrypoint_runs_via_subprocess(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            report_path = Path(temporary_directory) / "lighthouse-comparison.json"
            report_path.write_text(json.dumps(self.report()), encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(SCRIPT), "--report", str(report_path)],
                capture_output=True,
                text=True,
                check=False,
            )

        self.assertEqual(result.returncode, 0)
        self.assertIn("OK: nenhuma regressão bloqueante", result.stdout)


if __name__ == "__main__":
    unittest.main()
