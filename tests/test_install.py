"""Exercise personal skill installs in isolated homes, without running an editor."""

import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import install


class Install(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name) / "テスト Home"
        self.shared = self.home / ".agents/skills" / install.NAME
        self.original = install.snapshot(install.SOURCE, source=True)

    def call(self, *args, expected=0, **kwargs):
        output = io.StringIO()
        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
            code = install.main(args, home=self.home, **kwargs)
        self.assertEqual(code, expected, output.getvalue())
        return output.getvalue()

    def test_preview_and_check_are_read_only(self):
        self.call("--dry-run", "all")
        self.call("all", "--check", expected=1)
        self.assertFalse(self.home.exists())

    def test_shared_location_once_and_idempotent(self):
        log = self.call(*install.SHARED)
        self.assertEqual(log.count("配置済み"), 1)
        self.assertEqual(list(self.home.iterdir()), [self.home / ".agents"])
        self.assertNotIn("配置済み", self.call("codex", "cursor"))
        self.call("vscode", "copilot", "antigravity", "--check")

    def test_all_and_optional_legacy_cli(self):
        self.call("all")
        self.assertFalse((self.home / ".cursor").exists())
        self.call("cursor-cli")
        for root in (".agents", ".claude", ".cline", ".kiro", ".cursor"):
            dest = self.home / root / "skills" / install.NAME
            self.assertEqual(install.snapshot(dest), self.original)
        self.call("all", "cursor-cli", "--check")

    def test_local_edits_and_extras_block_entire_plan(self):
        self.call("claude")
        dest = self.home / ".claude/skills" / install.NAME
        tip = dest / "SKILL.md"
        tip.write_bytes(b"local")
        self.call("all", expected=2)
        self.assertFalse(self.shared.exists())
        self.assertEqual(tip.read_bytes(), b"local")
        tip.write_bytes(self.original["SKILL.md"])
        (dest / "local.md").write_bytes(b"mine")
        self.call("claude", "--check", expected=2)
        self.call("claude", expected=2)
        self.assertEqual((dest / "local.md").read_bytes(), b"mine")

    def test_legacy_name_or_broken_link_is_not_replaced(self):
        old = self.shared.with_name("game_improvement_essence")
        old.mkdir(parents=True)
        self.call("shared", expected=2)
        self.assertFalse(self.shared.exists())
        old.rmdir()
        try:
            self.shared.symlink_to(self.home / "missing", target_is_directory=True)
        except OSError as error:
            self.skipTest(str(error))
        self.call("shared", expected=2)
        self.assertTrue(self.shared.is_symlink())

    def test_changed_distribution_is_not_installed(self):
        broken = self.home.parent / "broken"
        broken.mkdir()
        (broken / "SKILL.md").write_bytes(self.original["SKILL.md"])
        self.call("all", source=broken, expected=2)
        self.assertFalse(self.home.exists())

    def test_known_release_is_backed_up_outside_discovery(self):
        self.shared.mkdir(parents=True)
        (self.shared / "SKILL.md").write_bytes(b"old")
        old = install.snapshot(self.shared)
        with patch.dict(install.PREVIOUS, {install.fingerprint(old): "test"}):
            self.call("shared", "--check", expected=1)
            self.call("shared", "--dry-run")
            self.assertEqual(install.snapshot(self.shared), old)
            self.call("shared")
        self.call("shared", "--check")
        self.assertEqual(list(self.shared.parent.iterdir()), [self.shared])
        (backup,) = self.shared.parent.parent.glob(".*-backup-*")
        self.assertEqual(install.snapshot(backup / install.NAME), old)

    def test_failure_restores_previous_directory(self):
        self.shared.mkdir(parents=True)
        tip = self.shared / "SKILL.md"
        tip.write_bytes(b"old")
        digest = install.fingerprint(install.snapshot(self.shared))
        rename = Path.rename

        def fail_staged(path, target):
            if path.parent.parent == self.shared.parent:
                raise OSError("simulated rename failure")
            return rename(path, target)

        with (
            patch.dict(install.PREVIOUS, {digest: "test"}),
            patch.object(Path, "rename", fail_staged),
        ):
            self.call("shared", expected=2)
        self.assertEqual(tip.read_bytes(), b"old")
