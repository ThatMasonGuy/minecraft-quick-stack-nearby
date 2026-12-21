"""Exercise the installed test launcher without downloading or running Minecraft."""

import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from modules.neoforge import smoke


class ReleaseSmokeTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        module = root / "modules/neoforge"
        work = root / "build/neo-matrix"
        work.mkdir(parents=True)
        self.profile = "1.20.5-1.21.8"
        self.enterContext(patch.dict(smoke.PROFILES[self.profile], release=True))
        key = "neoforge-" + self.profile
        self.jar = root / "build/release" / key / f"quick-stack-nearby-neoforge-mc{self.profile}-0.5.0.jar"
        self.probe = module / "build" / self.profile / "probes/quick-stack-nearby-installed-test.jar"
        for file in (self.jar, self.probe):
            file.parent.mkdir(parents=True)
            file.write_bytes(file.name.encode())
        self.directory = root / "build/smoke-logs" / key
        self.report = self.directory / "report.json"
        self.enterContext(patch.multiple(smoke, ROOT=root, WORK=work, MODULE=module))
        self.launch = self.enterContext(patch.object(smoke, "launch"))
        self.enterContext(contextlib.redirect_stdout(io.StringIO()))
        self.enterContext(contextlib.redirect_stderr(io.StringIO()))

    def run_release(self, *extra):
        with patch("sys.argv", ["smoke.py", self.profile, "--release", *extra]):
            smoke.main()

    def test_release_requires_both_sides_and_all_games(self):
        for args in (["--side", "server"], ["--games", "1.21.8"]):
            with self.assertRaises(SystemExit) as error:
                self.run_release(*args)
            self.assertEqual(error.exception.code, 2)
        self.launch.assert_not_called()

    def test_report_matches_all_probes_and_failed_rerun_clears_it(self):
        self.launch.return_value = True
        self.run_release()
        report = json.loads(self.report.read_bytes())
        self.assertEqual(report["sha256"], smoke.sha(self.jar))
        self.assertEqual(report["probe_sha256"], smoke.sha(self.probe))
        self.assertCountEqual([(r["minecraft"], r["neoforge"], r["side"], r["passed"]) for r in report["checks"]],
                              [(mc, pin, side, True) for mc, pin in smoke.PROFILES[self.profile]["runtimes"].items()
                               for side in ("client", "server")])
        self.launch.return_value = False
        with self.assertRaises(SystemExit):
            self.run_release()
        self.assertFalse(self.report.exists())

    def test_changed_bytes_prevent_export(self):
        for path in (self.jar, self.probe):
            def change(*args):
                path.write_bytes(path.read_bytes() + b"changed")
                return True

            self.launch.side_effect = change
            with self.assertRaises(SystemExit):
                self.run_release()
            self.assertFalse(self.report.exists())
