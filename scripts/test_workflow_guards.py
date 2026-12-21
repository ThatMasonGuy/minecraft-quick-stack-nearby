"""Test the actual dispatch guards without access to GitHub or a store."""
import os
from pathlib import Path
import re
import shutil
import subprocess
import textwrap
import unittest


class DispatchTests(unittest.TestCase):
    def test_listing_and_release_guards(self):
        shell = r"C:\Program Files\Git\bin\bash.exe" if os.name == "nt" else shutil.which("bash")
        if not shell or not Path(shell).is_file():
            self.skipTest("Git Bash or bash is required to execute Actions guards")
        for workflow, count in [("sync-store-pages", 1), ("modrinth-publish", 2)]:
            source = Path(f".github/workflows/{workflow}.yml").read_text(encoding="utf-8")
            blocks = re.findall(r'(?m)(^ +test "\$GITHUB_EVENT_NAME".*(?:\n +test .*){3})', source)
            self.assertEqual(len(blocks), count)
            for guard in blocks:
                script = 'set -e\ngh() { echo current; }\n' + textwrap.dedent(guard)
                env = dict(GITHUB_EVENT_NAME="workflow_dispatch", GITHUB_REF="refs/heads/main",
                           GITHUB_RUN_ATTEMPT="1", GITHUB_REPOSITORY="example/test", GITHUB_SHA="current")
                for override in [{}, {"GITHUB_EVENT_NAME": "push"}, {"GITHUB_REF": "refs/heads/other"},
                                 {"GITHUB_RUN_ATTEMPT": "2"}, {"GITHUB_SHA": "stale"}]:
                    with self.subTest(workflow=workflow, override=override):
                        result = subprocess.run([shell, "--noprofile", "--norc", "-ec", script],
                                                env={**env, **override})
                        self.assertEqual(result.returncode == 0, not override)

    def test_no_publisher_secrets_in_build_or_validation(self):
        for name in ("build", "candidate-smoke-validation"):
            self.assertNotIn("secrets.", Path(f".github/workflows/{name}.yml").read_text())
        publisher = Path(".github/workflows/modrinth-publish.yml").read_text()
        self.assertNotIn("secrets.", publisher.split("  validate:\n")[1].split("  release:\n")[0])
        self.assertIn("default: true", publisher.split("      dry_run:")[1].split("      destination:")[0])
        self.assertIn("if: ${{ !inputs.dry_run }}", publisher.split("Verify all jars and publish")[1])
