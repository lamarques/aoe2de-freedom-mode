"""Synthetic-only tests; no proprietary game files or actual game execution."""
import importlib.util
from pathlib import Path
import tempfile
import re
import unittest

MODULE = Path(__file__).resolve().parents[1] / "poc" / "victory" / "install.py"
spec = importlib.util.spec_from_file_location("victory_installer", MODULE)
installer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(installer)


class VictoryInstallerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        root = Path(self.temp.name)
        self.game = root / "Steam" / "AoE2DE"
        self.profile = root / "profiles" / "123"
        self.profile.mkdir(parents=True)
        self.script = self.game / installer.EFFECTS_REL
        self.dat = self.game / installer.DAT_REL
        self.script.parent.mkdir(parents=True)
        self.dat.parent.mkdir(parents=True)
        self.original = b"// synthetic fixture, not game content\n"
        self.script.write_bytes(self.original)
        self.dat.write_bytes(b"synthetic fixture")
        self.target = self.profile / "mods" / "local" / installer.MOD_NAME

    def tearDown(self):
        self.temp.cleanup()

    def test_install_preserves_source_and_builds_local_data_mod(self):
        self.assertEqual(installer.install(self.game, self.profile), self.target)
        compiled = (self.target / installer.EFFECTS_REL).read_bytes()
        self.assertTrue(compiled.startswith(self.original))
        self.assertIn(b"rule freedomModeVictoryObserver", compiled)
        self.assertIn(b"xsGetGameTime()", compiled)
        self.assertIn(b"FMV v0.0.2: observer loaded", compiled)
        self.assertIn(b"xsGetPlayerInGame(2)", compiled)
        self.assertNotIn(b"xsEffectAmount(", compiled)
        self.assertNotIn(b"xsDeclareVictory(", compiled)
        self.assertEqual((self.target / installer.DAT_REL).read_bytes(), self.dat.read_bytes())
        self.assertEqual(self.script.read_bytes(), self.original)
        self.assertEqual(installer.manifest_for(self.target)["files"].keys(), set(installer.FILES))
        self.assertEqual(installer.manifest_for(self.target)["version"], "0.0.2-victory-observer")

    def test_observer_leaves_population_mods_intact(self):
        previous_versions = ["FreedomMode-Population-POC", "FreedomMode-Population-POC-v2", "FreedomMode-Population-POC-v3", "FreedomMode-Population-v1.0.0", "FreedomMode-Victory-Observer-v0.0.1"]
        for name in previous_versions:
            previous = self.target.parent / name
            previous.mkdir(parents=True)
            (previous / "sentinel.txt").write_text(name)
        installer.install(self.game, self.profile)
        self.assertIn("Victory Observer v0.0.2", (self.target / "info.json").read_text())
        installer.uninstall(self.profile)
        for name in previous_versions:
            self.assertEqual((self.target.parent / name / "sentinel.txt").read_text(), name)

    def test_fragment_calls_only_observation_and_self_rule_apis(self):
        fragment = installer.FRAGMENT.read_text(encoding="utf-8")
        code = re.sub(r"//[^\n]*", "", fragment)
        actual = set(re.findall(r"\b(xs[A-Za-z0-9_]+)\s*\(", code))
        self.assertEqual(actual, {
            "xsGetNumPlayers", "xsGetPlayerInGame", "xsChatData",
            "xsGetGameTime", "xsDisableSelf",
        })

    def test_refuses_existing_victory_fragment(self):
        self.script.write_bytes(b"// freedomModeVictoryObserver")
        with self.assertRaises(ValueError):
            installer.install(self.game, self.profile)
        self.assertFalse(self.target.exists())

    def test_uninstall_removes_only_verified_own_folder(self):
        installer.install(self.game, self.profile)
        neighbor = self.target.parent / "unrelated"
        neighbor.mkdir()
        (neighbor / "keep.txt").write_text("keep")
        installer.uninstall(self.profile)
        self.assertFalse(self.target.exists())
        self.assertTrue((neighbor / "keep.txt").is_file())
        self.assertEqual(self.script.read_bytes(), self.original)

    def test_refuses_overwrite(self):
        installer.install(self.game, self.profile)
        before = (self.target / installer.EFFECTS_REL).read_bytes()
        with self.assertRaises(ValueError):
            installer.install(self.game, self.profile)
        self.assertEqual(before, (self.target / installer.EFFECTS_REL).read_bytes())

    def test_refuses_modified_files(self):
        installer.install(self.game, self.profile)
        (self.target / "info.json").write_text("changed")
        with self.assertRaises(ValueError):
            installer.uninstall(self.profile)
        self.assertTrue(self.target.exists())

    def test_refuses_foreign_folder(self):
        self.target.mkdir(parents=True)
        (self.target / "foreign.txt").write_text("keep")
        with self.assertRaises(ValueError):
            installer.uninstall(self.profile)
        self.assertTrue((self.target / "foreign.txt").exists())

    def test_refuses_extra_file(self):
        installer.install(self.game, self.profile)
        (self.target / "user-added.txt").write_text("keep")
        with self.assertRaises(ValueError):
            installer.uninstall(self.profile)
        self.assertTrue((self.target / "user-added.txt").is_file())

    def test_missing_source_fails_without_install(self):
        self.dat.unlink()
        with self.assertRaises(ValueError):
            installer.install(self.game, self.profile)
        self.assertFalse(self.target.exists())

    def test_duplicate_fragment_fails_without_install(self):
        self.script.write_bytes(b"// freedomModePopulationProbe")
        with self.assertRaises(ValueError):
            installer.install(self.game, self.profile)
        self.assertFalse(self.target.exists())

    def test_utf16_preserves_bom_and_bytes(self):
        source = b"\xff\xfe" + "// synthetic".encode("utf-16-le")
        result = installer.combine_script(source, "rule example {}")
        self.assertTrue(result.startswith(source))
        self.assertIn("rule example {}", result.decode("utf-16"))
        self.assertEqual(result.count(b"\xff\xfe"), 1)

    def test_alternate_data_root(self):
        alternate = self.game / "AgeOfEmpires2Data"
        for original, relative in ((self.script, installer.EFFECTS_REL), (self.dat, installer.DAT_REL)):
            new = alternate / relative
            new.parent.mkdir(parents=True, exist_ok=True)
            original.rename(new)
        self.assertEqual(installer.locate_game_data(self.game), alternate)

    def test_wrong_profile_fails(self):
        with self.assertRaises(ValueError):
            installer.mod_parent(self.game)

    def test_original_script_unchanged_on_duplicate(self):
        content = b"// freedomModePopulationProbe"
        self.script.write_bytes(content)
        with self.assertRaises(ValueError):
            installer.install(self.game, self.profile)
        self.assertEqual(self.script.read_bytes(), content)


if __name__ == "__main__":
    unittest.main()
