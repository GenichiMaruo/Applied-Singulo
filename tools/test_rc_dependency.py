"""Check the RC-only contract separately from distribution metadata expansion."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class CoreDependencyTest(unittest.TestCase):
    def test_exact_rc_per_loader(self):
        props = dict(line.split("=", 1) for line in (ROOT / "gradle.properties").read_text().splitlines()
                     if "=" in line and not line.startswith("#"))
        self.assertEqual(props["singulo_version_range"], "[1.0.0-rc1]")
        minecraft = props["minecraft_version"]
        pins = json.loads((ROOT / "tools/dependencies.json").read_text())
        core = {name: pin for name, pin in pins.items() if pin["property"] == "singuloJar"}
        loaders = {"N": "neoforge"}
        if minecraft == "1.20.1":
            loaders["F"] = "forge"
        self.assertEqual(len(core), len(loaders))
        for suffix, loader in loaders.items():
            name = f"Singulo-1.0.0-rc1-{minecraft}{suffix}.jar"
            pin = core[name]
            self.assertEqual(pin.get("loader", "neoforge"), loader)
            if "commit" in pin:
                self.assertIs(pin["unreleased"], True)
                self.assertRegex(pin["commit"], r"^[0-9a-f]{40}$")
            else:
                self.assertTrue(pin["url"].startswith("https://edge.forgecdn.net/files/"))
                self.assertTrue(pin["url"].endswith("/" + name))
                self.assertRegex(pin["sha256"], r"^[0-9a-f]{64}$")
