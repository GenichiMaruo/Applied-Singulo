"""Check the Core runtime range and exact build pins separately from distribution metadata expansion."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class CoreDependencyTest(unittest.TestCase):
    def test_patch_range_and_exact_baseline_per_loader(self):
        props = dict(line.split("=", 1) for line in (ROOT / "gradle.properties").read_text().splitlines()
                     if "=" in line and not line.startswith("#"))
        self.assertEqual(props["singulo_version_range"], "[1.0.0,1.1.0-alpha)")
        minecraft = props["minecraft_version"]
        pins = json.loads((ROOT / "tools/dependencies.json").read_text())
        core = {name: pin for name, pin in pins.items() if pin["property"] == "singuloJar"}
        loaders = {"N": "neoforge"}
        if minecraft == "1.20.1":
            loaders["F"] = "forge"
        self.assertEqual(len(core), len(loaders))
        for suffix, loader in loaders.items():
            name = f"Singulo-1.0.0-{minecraft}{suffix}.jar"
            pin = core[name]
            self.assertEqual(pin.get("loader", "neoforge"), loader)
            self.assertFalse({"commit", "unreleased", "pending", "pending_public"} & pin.keys())
            self.assertTrue(pin["url"].startswith("https://edge.forgecdn.net/files/"))
            self.assertTrue(pin["url"].endswith("/" + name))
            self.assertRegex(pin["sha256"], r"^[0-9a-f]{64}$")
            prefix, suffix = pin["url"].split("/")[-3:-1]
            self.assertRegex(prefix, r"^[0-9]+$")
            self.assertRegex(suffix, r"^[0-9]{1,3}$")
            file_id = prefix + suffix.zfill(3)
            notes = ROOT / "docs/curseforge" / f"changelog-{props['mod_version']}.md"
            self.assertIn("Requires Singulo 1.0.x on ", notes.read_text())
            self.assertIn(f"https://www.curseforge.com/minecraft/mc-mods/singulo/files/{file_id})", notes.read_text())
