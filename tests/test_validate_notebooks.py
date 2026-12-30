"""Offline runner checks: python -m unittest discover -s tests -p test_validate_notebooks.py"""

import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


PWSH = shutil.which("pwsh")
RUNNER = Path(__file__).resolve().parents[1] / "scripts" / "validate-notebooks.ps1"


@unittest.skipUnless(PWSH, "PowerShell (pwsh) is required")
class NotebookTrustTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        scripts = self.root / "scripts"
        scripts.mkdir()
        self.runner = scripts / RUNNER.name
        shutil.copyfile(RUNNER, self.runner)
        self.calls = self.root / "interpreter-calls.jsonl"
        self.cwd = self.root
        self.output = self.root / "output"
        self.marker = self.root / "notebook-executed"
        self.interpreter = self.root / "stub-python.ps1"
        self.interpreter.write_text(
            "ConvertTo-Json -InputObject @($args) -Compress | "
            "Add-Content -LiteralPath $env:RUNNER_TEST_CALLS\n"
            "if ($args -contains '--version') { 'Python 3.12.0' }\n"
            "$global:LASTEXITCODE = 0\n",
            encoding="utf-8",
        )
        self.env = os.environ.copy()
        self.env.update(
            AIAB_PYTHON=str(self.interpreter),
            RUNNER_TEST_CALLS=str(self.calls),
        )
        self.selected = self.add_notebook("01-reviewed/reviewed.ipynb")
        self.untrusted = self.add_notebook("02-added/unreviewed.ipynb")

    def add_notebook(self, relative_path):
        path = self.root / relative_path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({
            "nbformat": 4,
            "nbformat_minor": 5,
            "metadata": {},
            "cells": [{
                "cell_type": "code",
                "metadata": {},
                "execution_count": None,
                "outputs": [],
                "source": [
                    "from pathlib import Path\n",
                    f"Path({str(self.marker)!r}).write_text('executed')\n",
                ],
            }],
        }), encoding="utf-8")
        return path

    def run_runner(self, *arguments):
        interpreter = [] if "-Python" in arguments else [
            "-Python", str(self.interpreter),
        ]
        return subprocess.run(
            [
                PWSH, "-NoLogo", "-NoProfile", "-NonInteractive",
                "-File", str(self.runner),
                *interpreter,
                "-OutputDir", str(self.output),
                *arguments,
            ],
            cwd=self.cwd,
            env=self.env,
            capture_output=True,
            text=True,
            timeout=30,
        )

    def assert_blocked_before_interpreter(self, result, message):
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(message, result.stdout + result.stderr)
        self.assertFalse(self.calls.exists(), "Interpreter must not start")
        self.assertFalse(self.output.exists(), "No execution artifacts expected")
        self.assertFalse(self.marker.exists(), "Notebook cells must not execute")

    def test_execution_requires_trust_even_with_selection(self):
        for arguments in ((), ("-All",), ("-Filter", "01-*"), ("-Only", "reviewed")):
            with self.subTest(arguments=arguments):
                result = self.run_runner(*arguments)
                self.assert_blocked_before_interpreter(
                    result, "Notebook execution is blocked",
                )

    def test_trust_without_selection_is_not_enough(self):
        result = self.run_runner("-TrustSelectedNotebooks")
        self.assert_blocked_before_interpreter(result, "Select notebooks")

    def test_list_never_starts_python_even_with_invalid_interpreter(self):
        for arguments in ((), ("-Filter", "01-*"), ("-Only", "01-reviewed")):
            with self.subTest(arguments=arguments):
                result = self.run_runner(
                    "-List", "-Python", str(self.root / "missing-python"),
                    *arguments,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn(self.selected.name, result.stdout)
                if arguments:
                    self.assertNotIn(self.untrusted.name, result.stdout)
                else:
                    self.assertIn(self.untrusted.name, result.stdout)
                self.assertFalse(self.calls.exists())
                self.assertFalse(self.output.exists())
                self.assertFalse(self.marker.exists())

    def test_all_cannot_override_a_filter(self):
        for selection in (("-Filter", "01-*"), ("-Only", "reviewed")):
            with self.subTest(selection=selection):
                result = self.run_runner(
                    "-All", "-TrustSelectedNotebooks", *selection,
                )
                self.assert_blocked_before_interpreter(
                    result, "Use either -All or -Filter/-Only",
                )

    def test_empty_selection_fails_before_interpreter(self):
        result = self.run_runner(
            "-TrustSelectedNotebooks", "-Filter", "missing-*",
        )
        self.assert_blocked_before_interpreter(result, "No notebooks matched")

    def test_approved_execution_passes_only_selected_paths_to_interpreter(self):
        for selection in (("-Filter", "01-*"), ("-Only", "01-reviewed")):
            with self.subTest(selection=selection):
                result = self.run_runner("-TrustSelectedNotebooks", *selection)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                calls = [
                    json.loads(line)
                    for line in self.calls.read_text(encoding="utf-8-sig").splitlines()
                ]
                executions = [call for call in calls if "--execute" in call]
                self.assertEqual(len(executions), 1)
                self.assertIn(str(self.selected), executions[0])
                self.assertNotIn(str(self.untrusted), executions[0])
                self.assertIn("This is not a sandbox", result.stdout)
                rows = json.loads((self.output / "results.json").read_text(
                    encoding="utf-8-sig",
                ))
                self.assertEqual(rows["Status"], "PASS")
                self.assertFalse(self.marker.exists())
                self.calls.unlink()

    def test_relative_output_dir_is_resolved_from_the_calling_directory(self):
        self.cwd = self.root / "caller"
        self.cwd.mkdir()
        self.output = Path("run output")
        result = self.run_runner("-TrustSelectedNotebooks", "-Filter", "01-*")

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        output = self.cwd / self.output
        row = json.loads((output / "results.json").read_text(encoding="utf-8-sig"))
        self.assertTrue(Path(row["Log"]).is_file())
        self.assertTrue(Path(row["Log"]).parent.samefile(output))
        calls = [
            json.loads(line)
            for line in self.calls.read_text(encoding="utf-8-sig").splitlines()
        ]
        execution = next(call for call in calls if "--execute" in call)
        target = Path(execution[execution.index("--output-dir") + 1])
        self.assertTrue(target.is_absolute())
        self.assertTrue(target.samefile(output))

    def test_deliberate_all_execution_includes_all_discovered_notebooks(self):
        result = self.run_runner("-All", "-TrustSelectedNotebooks")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        calls = [
            json.loads(line)
            for line in self.calls.read_text(encoding="utf-8-sig").splitlines()
        ]
        executions = [call for call in calls if "--execute" in call]
        self.assertEqual(len(executions), 2)
        self.assertEqual(
            {call[call.index("--execute") + 1] for call in executions},
            {str(self.selected), str(self.untrusted)},
        )
        self.assertFalse(self.marker.exists())


if __name__ == "__main__":
    unittest.main()
