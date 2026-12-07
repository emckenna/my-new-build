import json
import contextlib
import io
import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]


class GpuSelectionTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.parts_file = Path(self.directory.name) / "parts.json"
        self.parts_file.write_text(json.dumps({
            "parts": [
                {"id": "gpu", "category": "video card", "in_build": True},
                {"id": "gpu_alt", "category": "video card", "in_build": False},
                {"id": "cpu", "category": "cpu"},
            ],
        }))

    def select(self, gpu_id):
        return subprocess.run(
            ["python3", str(ROOT / "scripts" / "set_gpu.py"), gpu_id],
            cwd=self.directory.name, capture_output=True, text=True,
        )

    def test_existing_deselects_all_tracked_gpus(self):
        self.assertEqual(self.select("existing").returncode, 0)
        parts = json.loads(self.parts_file.read_text())["parts"]
        self.assertFalse(parts[0]["in_build"])
        self.assertFalse(parts[1]["in_build"])
        self.assertNotIn("in_build", parts[2])

    def test_select_tracked_gpu_and_reject_unknown(self):
        self.assertEqual(self.select("gpu_alt").returncode, 0)
        parts = json.loads(self.parts_file.read_text())["parts"]
        self.assertFalse(parts[0]["in_build"])
        self.assertTrue(parts[1]["in_build"])
        before = self.parts_file.read_text()
        self.assertNotEqual(self.select("unknown").returncode, 0)
        self.assertEqual(self.parts_file.read_text(), before)


class BuildStatusTests(unittest.TestCase):
    def test_selected_gpu_and_excluded_extras(self):
        spec = importlib.util.spec_from_file_location("build_status", ROOT / "scripts" / "build_status.py")
        status = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(status)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)
            (path / "parts.json").write_text(json.dumps({
                "build": {"name": "Test", "budget": 1000},
                "parts": [
                    {"id": "cpu", "name": "CPU", "category": "cpu"},
                    {"id": "ram", "name": "RAM", "category": "memory"},
                    {"id": "gpu", "name": "GPU", "category": "video card"},
                ],
                "extras": [
                    {"fixed_price": 50},
                    {"fixed_price": 80, "in_build": False},
                ],
            }))
            (path / "prices.json").write_text(json.dumps({
                "parts": {"cpu": {"lowest_price": 100}, "gpu": {"lowest_price": 200}},
            }))
            output = io.StringIO()
            with patch.object(status, "ROOT", path), patch.object(sys, "argv", ["build_status.py", "--json"]), contextlib.redirect_stdout(output):
                status.main()
            report = json.loads(output.getvalue())
            self.assertEqual(report["base_total"], 150)
            self.assertEqual(report["build_total"], 350)
            self.assertEqual(report["with_gpu_total"], 350)
            self.assertEqual(report["missing_build_prices"], ["RAM"])


if __name__ == "__main__":
    unittest.main()
