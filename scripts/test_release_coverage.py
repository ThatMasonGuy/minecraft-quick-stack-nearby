"""Guard the supported set independently of the release metadata."""
import json
from pathlib import Path
import unittest

from mod_properties import properties
from publish import profiles


class ReleaseCoverageTests(unittest.TestCase):
    def test_default_jar_accepts_only_the_four_stable_runtimes(self):
        profile = profiles(properties("gradle.properties"), "26.x")["26.x"]
        self.assertEqual(profile["minecraft_version"], "26.2")
        self.assertEqual(profile["minecraft_dependency"], "exact")
        self.assertEqual(profile["modrinth_game_versions"], "26.1,26.1.1,26.1.2,26.2")
        anchor = properties("gradle/version-profiles/26.2.properties")
        for pin in ("loader_version", "fabric_api_version", "java_version", "loom_version"):
            self.assertEqual(profile[pin], anchor[pin])

    def test_release_groups_cover_each_supported_runtime_once_per_loader(self):
        config = properties("gradle.properties")
        selected = profiles(config, "")
        stable = {"1.20", *(f"1.20.{n}" for n in range(1, 7)),
                  "1.21", *(f"1.21.{n}" for n in range(1, 12)),
                  "26.1", "26.1.1", "26.1.2", "26.2", "26.3", "26.4", "26.4.1"}
        wanted = {"fabric": stable, "neoforge": stable - {"1.20", "1.20.1"}}
        matrix = json.loads(Path("gradle/smoke-tests.json").read_bytes())["profiles"]
        for loader, games in wanted.items():
            groups = {name: p for name, p in selected.items() if p["loader"] == loader}
            self.assertEqual(len(groups), 7)
            labels = []
            for name, profile in groups.items():
                versions = profile["modrinth_game_versions"].split(",")
                labels.extend(versions)
                self.assertIn(profile.get("minecraft_version", profile.get("anchor")), versions)
                overlay = profile.get("compat_group", profile.get("compat"))
                self.assertTrue(Path("src/compat", overlay).is_dir())
                if loader == "fabric":
                    evidence = matrix[profile["profile_id"]]
                    self.assertEqual(evidence["source_profile"], name)
                    self.assertEqual(set(evidence["game_versions"]), set(versions))
                    for game in versions:
                        self.assertEqual(evidence["game_versions"][game]["status"], "pass")
                        runtime = properties(f"gradle/version-profiles/{game}.properties")
                        self.assertEqual(runtime["minecraft_version"], game)
                        self.assertEqual(runtime["java_version"], profile["java_version"])
                        self.assertTrue(runtime["fabric_api_version"] and runtime["loader_version"])
                else:
                    self.assertTrue(profile["release"])
                    self.assertTrue(all(profile["runtimes"].values()))
            self.assertCountEqual(labels, games)
