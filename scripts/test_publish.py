import contextlib
import hashlib
import io
import json
import os
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

import publish


class PublishingTest(unittest.TestCase):
    def setUp(self):
        self.config = publish.properties("gradle.properties")
        self.name = self.config["supported_minecraft_version_profiles"].split(",")[-1]
        self.selection = publish.profiles(self.config, self.name)
        p = self.selection[self.name]
        self.pid = p["profile_id"]
        self.games = p["modrinth_game_versions"].split(",")
        self.ids = {label: n for n, label in enumerate(self.games + ["Client", "Server", "Fabric"], 1)}
        version = self.config["mod_version"]
        self.data = {
            "project_id": self.config["modrinth_project_id"],
            "name": f"Quick Stack Nearby {version} for Minecraft {self.pid}",
            "featured": False, "file_parts": ["file"], "primary_file": "file",
            "version_number": f"{version}+mc{self.pid}",
            "game_versions": self.games,
            "loaders": ["fabric"],
            "dependencies": [{"project_id": self.config["modrinth_fabric_api_project_id"],
                              "dependency_type": "required"}],
            "changelog": Path(f"gradle/release-notes/{version}.md").read_text(encoding="utf-8").strip(),
            "version_type": "release",
            "requested_status": "listed",
        }
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        folder = self.root / f"validated-{self.name}"
        jar = folder / "release" / self.pid / f"quick-stack-nearby-{version}.jar"
        jar.parent.mkdir(parents=True)
        dependency = p["minecraft_dependency"]
        with zipfile.ZipFile(jar, "w") as archive:
            archive.writestr("quick-stack-nearby.mixins.json", Path("src/main/resources/quick-stack-nearby.mixins.json").read_bytes())
            archive.writestr("fabric.mod.json", json.dumps({
                "id": "quick-stack-nearby", "version": version, "environment": "*",
                "mixins": ["quick-stack-nearby.mixins.json"],
                "depends": {"java": ">=" + p["java_version"], "fabricloader": ">=" + p["loader_version"],
                            "fabric-api": "*", "minecraft": (["=" + g for g in self.games]
                                                             if dependency == "exact" else dependency)}}))
        self.content = jar.read_bytes()
        for game in self.games:
            directory = folder / "smoke-logs" / self.pid / game
            directory.mkdir(parents=True)
            for side, prefix, extra in [("client", "", "QUICKSTACKNEARBY_SCREEN_COMPAT_PASS"),
                                        ("server", "SERVER_", "selfTestItemsMoved=48")]:
                install = f"quick-stack-nearby-{side}-only"
                self.log = directory / (install + ".log")
                self.log.write_text(f"QUICKSTACKNEARBY_{prefix}SMOKE_TEST_PASS minecraftProfile={game} "
                                    f"gameVersion={game} releaseProfile={self.pid} installSet={install} {extra}\n"
                                    f"QUICKSTACKNEARBY_SHA512 {hashlib.sha512(self.content).hexdigest()}\n")
        self.plan = folder / "modrinth/upload-plan.json"
        self.plan.parent.mkdir()
        self.plan.write_text(json.dumps([{"profile_id": self.pid, "metadata": self.data,
                                          "sha512": hashlib.sha512(self.content).hexdigest()}]))

    def validated(self):
        return publish.validated(self.config, self.selection, self.root, "release", "listed")

    def test_filters_are_supported_and_unique(self):
        for selection in ["26.3-snapshot-1", "../unknown", f"{self.name},{self.name}"]:
            with self.assertRaises(ValueError):
                publish.profiles(self.config, selection)

    def test_catalog_requires_exact_unambiguous_labels(self):
        catalog = [{"id": n, "name": name, "gameVersionTypeID": 83806} for name, n in self.ids.items()]
        self.assertEqual(publish.curseforge_ids(catalog, self.games), self.ids)
        for bad in (catalog[1:], catalog + catalog[:1]):
            with self.assertRaises(ValueError):
                publish.curseforge_ids(bad, self.games)

    def test_mod_versions_exclude_duplicate_cross_version_categories(self):
        catalog = [{"id": n, "name": name, "gameVersionTypeID": 75208}
                   for n, name in enumerate(["Client", "Server", "Fabric"])]
        catalog += [
            {"id": 9970, "name": "1.20", "gameVersionTypeID": 615},
            {"id": 9974, "name": "1.20", "gameVersionTypeID": 1},
            {"id": 9971, "name": "1.20", "gameVersionTypeID": 75125},
        ]
        self.assertEqual(publish.curseforge_ids(catalog, ["1.20"])["1.20"], 9971)
        with self.assertRaisesRegex(ValueError, "Missing"):
            publish.curseforge_ids(catalog[:-1], ["1.20"])

    def test_rejects_mismatched_gameplay_and_jar_evidence(self):
        original = self.log.read_text()
        for marker in ("selfTestItemsMoved=48", "QUICKSTACKNEARBY_SHA512", "releaseProfile="):
            self.log.write_text(original.replace(marker, "wrong"))
            with self.assertRaisesRegex(ValueError, "smoke"):
                self.validated()

    def test_validation_rejects_changed_jar_or_metadata(self):
        self.assertEqual(self.validated()[0][3], self.content)
        original = json.loads(self.plan.read_text())
        for key, value in (("sha512", "0"), ("metadata", dict(self.data, game_versions=["wrong"]))):
            self.plan.write_text(json.dumps([dict(original[0], **{key: value})]))
            with self.assertRaises(ValueError):
                self.validated()

    @patch.dict(os.environ, {"GITHUB_REPOSITORY": "owner/repo"})
    @patch("publish.subprocess.check_output")
    def test_recovery_requires_verified_main_artifacts(self, command):
        source = {"head_repository": {"full_name": "owner/repo"}, "head_branch": "main",
                  "path": ".github/workflows/modrinth-publish.yml", "event": "workflow_dispatch",
                  "head_sha": "abc", "status": "completed", "conclusion": "failure"}
        passed = {"jobs": [{"name": f"validate ({self.name})", "conclusion": "success"}]}
        with self.assertRaisesRegex(ValueError, "numeric"):
            publish.check_source("../other", self.selection)
        command.assert_not_called()
        command.side_effect = [json.dumps(source), "scripts/publish.py\n", json.dumps(passed)]
        with contextlib.redirect_stdout(io.StringIO()):
            publish.check_source("123", self.selection)
        for bad in [dict(source, head_branch="other"), dict(source, event="pull_request"),
                    dict(source, head_repository={"full_name": "fork/repo"}),
                    dict(source, path="other.yml"), dict(source, status="in_progress")]:
            command.side_effect = [json.dumps(bad)]
            with self.assertRaisesRegex(ValueError, "completed main"):
                publish.check_source("123", self.selection)
        command.side_effect = [json.dumps(source), "build.gradle\n"]
        with self.assertRaisesRegex(ValueError, "publisher"):
            publish.check_source("123", self.selection)
        command.side_effect = [json.dumps(source), "", '{"jobs":[]}']
        with self.assertRaisesRegex(ValueError, "successful profile"):
            publish.check_source("123", self.selection)

    @patch("publish.request")
    def test_recovery_checks_public_primary_hash(self, request):
        jars = self.validated()
        file = {"primary": True, "filename": jars[0][2],
                "hashes": {"sha512": hashlib.sha512(self.content).hexdigest()}}
        version = dict(self.data, status="listed", id="mockMR", files=[file])
        request.return_value = [version]
        with contextlib.redirect_stdout(io.StringIO()):
            publish.check_listed(self.config, jars)
        request.assert_called_once_with("modrinth", "/v2/project/5Hu4HCfZ/version", public=True)
        for bad in [[], [version, version], [dict(version, status="draft")]]:
            request.return_value = bad
            with self.assertRaisesRegex(ValueError, "one listed"):
                publish.check_listed(self.config, jars)
        request.return_value = [version]
        file["hashes"]["sha512"] = "different"
        with self.assertRaisesRegex(ValueError, "file mismatch"):
            publish.check_listed(self.config, jars)

    @patch("publish.request")
    def test_dry_run_writes_both_plans_without_posts(self, request):
        jars = self.validated()
        with contextlib.chdir(self.root), contextlib.redirect_stdout(io.StringIO()):
            publish.deliver(self.config, jars, ["modrinth", "curseforge"], self.ids, False)
            report = Path("release-report")
            cf = json.loads((report / f"curseforge-{self.pid}.json").read_text())
            mr = json.loads((report / f"modrinth-{self.pid}.json").read_text())
        request.assert_not_called()
        self.assertEqual(mr["sha512"], cf["sha512"])
        self.assertEqual(set(cf["metadata"]["gameVersions"]), set(self.ids.values()))
        self.assertEqual(cf["metadata"]["changelog"], self.data["changelog"])
        self.assertIn(self.pid, cf["file"])
        [dep] = cf["metadata"]["relations"]["projects"]
        self.assertEqual(dep["projectID"], 306612)
        self.assertEqual((dep["slug"], dep["type"]), ("fabric-api", "requiredDependency"))

    @patch.dict(os.environ, {"MODRINTH_TOKEN": "mock", "CURSEFORGE_TOKEN": "mock"}, clear=True)
    @patch("publish.request")
    def test_posts_exact_bytes_and_records_ids(self, request):
        request.side_effect = [[], {"id": "mockMR"}, {"id": 120}]
        jars = self.validated()
        with contextlib.chdir(self.root), contextlib.redirect_stdout(io.StringIO()):
            publish.deliver(self.config, jars, ["modrinth", "curseforge"], self.ids, True)
            receipts = Path("release-report/uploaded.txt").read_text()
        self.assertIn("mockMR", receipts)
        self.assertIn("120", receipts)
        _, mr, cf = request.call_args_list
        self.assertEqual(mr.args[:2], ("modrinth", "/v2/version"))
        self.assertEqual(cf.args[:2], ("curseforge", "/api/projects/1866983/upload-file"))
        metadata = json.loads(cf.args[3].split(b"\r\n\r\n", 1)[1].split(b"\r\n", 1)[0])
        self.assertIsInstance(metadata["relations"]["projects"][0]["projectID"], int)
        for call, field in [(mr, b'data'), (cf, b'metadata')]:
            self.assertIn(b'name="' + field + b'"', call.args[3])
            self.assertIn(self.content, call.args[3])

    @patch.dict(os.environ, {"MODRINTH_TOKEN": "mock"}, clear=True)
    @patch("publish.request")
    def test_missing_secret_or_duplicate_prevents_posts(self, request):
        jars = self.validated()
        with contextlib.chdir(self.root), contextlib.redirect_stdout(io.StringIO()):
            with self.assertRaisesRegex(ValueError, "CURSEFORGE_TOKEN"):
                publish.deliver(self.config, jars, ["modrinth", "curseforge"], self.ids, True)
            request.assert_not_called()
            request.return_value = [self.data]
            with self.assertRaisesRegex(ValueError, "Already on Modrinth"):
                publish.deliver(self.config, jars, ["modrinth"], {}, True)
        request.assert_called_once()

    @patch.dict(os.environ, {"CURSEFORGE_TOKEN": "mock"}, clear=True)
    @patch("publish.request")
    def test_interrupted_release_resumes_only_missing_destination(self, request):
        jars = self.validated()
        _, data, filename, jar = jars[0]
        public = dict(data, id="listed-id", status="listed", files=[
            dict(primary=True, filename=filename, hashes={"sha512": hashlib.sha512(jar).hexdigest()})])
        request.side_effect = [[public], {"id": 45}]
        with contextlib.chdir(self.root), contextlib.redirect_stdout(io.StringIO()):
            publish.check_listed(self.config, jars)
            publish.deliver(self.config, jars, ["curseforge"], self.ids, True)
        read, upload = request.call_args_list
        self.assertEqual(read.kwargs, {"public": True})
        self.assertEqual(upload.args[:2], ("curseforge", "/api/projects/1866983/upload-file"))
        self.assertIn(jar, upload.args[3])

    @patch.dict(os.environ, {"MODRINTH_TOKEN": "mock", "CURSEFORGE_TOKEN": "mock"}, clear=True)
    @patch("publish.request")
    def test_failure_records_only_successful_receipts_without_retry(self, request):
        jars = self.validated()
        request.side_effect = [[], {"id": "listed-id"}, RuntimeError("rejected")]
        with contextlib.chdir(self.root), contextlib.redirect_stdout(io.StringIO()):
            with self.assertRaisesRegex(RuntimeError, "rejected"):
                publish.deliver(self.config, jars, ["modrinth", "curseforge"], self.ids, True)
            receipts = Path("release-report/uploaded.txt").read_text().splitlines()
        self.assertEqual(len(receipts), 1)
        self.assertIn("listed-id", receipts[0])
        self.assertEqual(request.call_count, 3)

    @patch("publish.request")
    def test_curseforge_catalog_has_no_snapshot_label(self, request):
        selected = publish.profiles(self.config, "26.x")
        profile = selected["26.x"]
        games = profile["modrinth_game_versions"].split(",")
        stable = ["26.1", "26.1.1", "26.1.2", "26.2"]
        labels = stable + ["Fabric", "Client", "Server"]
        ids = {name: n for n, name in enumerate(labels, 1)}
        request.return_value = [dict(name=name, id=n, gameVersionTypeID=5) for name, n in ids.items()]
        with patch.dict(os.environ, GITHUB_OUTPUT=str(self.root / "out")), contextlib.redirect_stdout(io.StringIO()):
            publish.preflight(selected, ["curseforge"])
            data = dict(self.data, game_versions=games)
            pid = profile["profile_id"]
            jars = [(pid, data, "sample.jar", self.content)]
            with contextlib.chdir(self.root):
                publish.deliver(self.config, jars, ["modrinth", "curseforge"], ids, False)
                cf = json.loads(Path(f"release-report/curseforge-{pid}.json").read_text())
                mr = json.loads(Path(f"release-report/modrinth-{pid}.json").read_text())
            self.assertEqual(mr["metadata"]["game_versions"], stable + ["26.3-snapshot-1"])
            self.assertEqual(cf["metadata"]["gameVersions"], list(ids.values()))
            self.assertNotIn("snapshot", cf["metadata"]["displayName"] + cf["file"])
            self.assertEqual(mr["sha512"], cf["sha512"])
            request.return_value = request.return_value[1:]
            with self.assertRaisesRegex(ValueError, "Missing"):
                publish.preflight(selected, ["curseforge"])
            with self.assertRaisesRegex(ValueError, "Review"):
                publish.curseforge_target(pid, games + ["26.3"])
