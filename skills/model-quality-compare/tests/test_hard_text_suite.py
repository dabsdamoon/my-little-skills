"""The bundled hard suite: shape, reproducible answer key, and runner compatibility."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SKILL = Path(__file__).resolve().parents[1]
ASSET = SKILL / "assets/hard-text-v1.json"


class HardTextSuite(unittest.TestCase):
    def test_six_categories_of_four_gradable_cases(self):
        suite = json.loads(ASSET.read_text())
        cases = suite["cases"]
        self.assertEqual(len({c["id"] for c in cases}), 24)
        counts = {}
        for c in cases:
            counts[c["category"]] = counts.get(c["category"], 0) + 1
            self.assertTrue(c["prompt"].strip())
            self.assertIn("expected", c)
        self.assertEqual(counts, {"math": 4, "code-tracing": 4, "simulation": 4,
                                  "logic": 4, "grounding": 4, "korean": 4})

    def test_builder_reproduces_the_committed_answer_key(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "suite.json"
            subprocess.run([sys.executable, "-I", str(SKILL / "scripts/build_hard_text_v1.py"), str(out)],
                           check=True, capture_output=True, text=True)
            self.assertEqual(out.read_bytes(), ASSET.read_bytes())

    def test_text_runner_freezes_the_suite(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "experiment"
            subprocess.run([sys.executable, str(SKILL / "scripts/codex_benchmark.py"), "plan",
                            "--out", str(out), "--suite", str(ASSET), "--models", "model-a", "model-b"],
                           check=True, capture_output=True, text=True)
            prompt = (out / "prompt.txt").read_text()
            for case in json.loads(ASSET.read_text())["cases"]:
                self.assertIn(f'"id": "{case["id"]}"', prompt)
            self.assertNotIn('"expected"', prompt)


if __name__ == "__main__":
    unittest.main()
