"""Host-side tests for the LacikaXD research configuration generator."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
GENERATOR = ROOT / "tools" / "kernel-config.py"
PROFILE = ROOT / "configs" / "hanoip.json"


class KernelConfigTests(unittest.TestCase):
    def run_generator(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(GENERATOR), *args],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )

    def test_default_profile_generates_research_manifest(self) -> None:
        result = self.run_generator()
        self.assertEqual(result.returncode, 0, result.stderr)
        generated = json.loads(result.stdout)
        self.assertEqual(generated["format"], "lacikaxd-kernel-research-config")
        self.assertEqual(generated["target"]["codename"], "hanoip")
        self.assertFalse(generated["xnu_build_configuration"]["generated"])
        self.assertEqual(generated["xnu_build_configuration"]["options"], [])

    def test_output_file_is_valid_json(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / "nested" / "hanoip.json"
            result = self.run_generator("--output", str(output))
            self.assertEqual(result.returncode, 0, result.stderr)
            generated = json.loads(output.read_text(encoding="utf-8"))
            self.assertEqual(generated["source"]["tag"], "xnu-12377.121.6")

    def test_wrong_architecture_is_rejected(self) -> None:
        profile = json.loads(PROFILE.read_text(encoding="utf-8"))
        profile["target"]["architecture"] = "x86_64"
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "invalid.json"
            path.write_text(json.dumps(profile), encoding="utf-8")
            result = self.run_generator("--profile", str(path))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("target.architecture", result.stderr)

    def test_unverified_xnu_options_are_rejected(self) -> None:
        profile = json.loads(PROFILE.read_text(encoding="utf-8"))
        profile["xnu_build_options"] = ["CONFIG_EXAMPLE"]
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "invalid.json"
            path.write_text(json.dumps(profile), encoding="utf-8")
            result = self.run_generator("--profile", str(path))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("xnu_build_options must remain empty", result.stderr)


if __name__ == "__main__":
    unittest.main()
