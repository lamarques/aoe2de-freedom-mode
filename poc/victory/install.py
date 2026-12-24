"""Build a private, disposable AoE2DE victory diagnostic data mod from an installed game.

No third-party libraries or proprietary files are bundled. Tested packaging
with synthetic game fixtures; victory observation remains an in-game experiment.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

MOD_NAME = "FreedomMode-Victory-Observer-v0.0.2"
MARKER = "freedom-mode.local.json"
FRAGMENT = Path(__file__).with_name("freedom_victory_observer.xs")
PROJECT = "aoe2de-freedom-mode"
DAT_NAME = "empires2_x2_p1.dat"
EFFECTS_REL = Path("resources", "_common", "xs", "Effects.xs")
DAT_REL = Path("resources", "_common", "dat", DAT_NAME)
FILES = ("info.json", EFFECTS_REL.as_posix(), DAT_REL.as_posix())
VERSION = "0.0.2-victory-observer"


def sha256(path: Path) -> str:
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest() if hasattr(
            hashlib, "file_digest"
        ) else _stream_hash(handle)


def _stream_hash(handle) -> str:
    digest = hashlib.sha256()
    for block in iter(lambda: handle.read(1024 * 1024), b""):
        digest.update(block)
    return digest.hexdigest()


def locate_game_data(root: Path) -> Path:
    root = root.expanduser().resolve(strict=True)
    for data_root in (root, root / "AgeOfEmpires2Data"):
        if (data_root / EFFECTS_REL).is_file() and (data_root / DAT_REL).is_file():
            return data_root
    raise ValueError("Game data not found. Select the folder opened by Steam "
                     "Properties > Installed Files > Browse. A compatible "
                     "Effects.xs and empires2_x2_p1.dat are required.")


def steam_install_candidates() -> list[Path]:
    roots: list[Path] = []
    for env_name in ("ProgramFiles(x86)", "ProgramFiles"):
        if os.environ.get(env_name):
            roots.append(Path(os.environ[env_name]) / "Steam")
    if os.name == "nt":
        import winreg
        for hive, key in ((winreg.HKEY_CURRENT_USER, r"Software\Valve\Steam"),
                          (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\WOW6432Node\Valve\Steam")):
            try:
                with winreg.OpenKey(hive, key) as reg:
                    for name in ("SteamPath", "InstallPath"):
                        try:
                            value, _ = winreg.QueryValueEx(reg, name)
                            roots.append(Path(value))
                        except OSError:
                            pass
            except OSError:
                pass
    libraries = list(roots)
    for root in roots:
        vdf = root / "steamapps" / "libraryfolders.vdf"
        if vdf.is_file():
            for value in re.findall(r'"path"\s+"([^"]+)"', vdf.read_text(
                    encoding="utf-8", errors="replace")):
                libraries.append(Path(value.replace("\\\\", "\\")))
    result: list[Path] = []
    for library in libraries:
        common = library / "steamapps" / "common"
        for name in ("AoE2DE", "Age of Empires II Definitive Edition"):
            candidate = common / name
            if candidate.is_dir() and candidate not in result:
                result.append(candidate)
        manifest = library / "steamapps" / "appmanifest_813780.acf"
        if manifest.is_file():
            match = re.search(r'"installdir"\s+"([^"]+)"',
                              manifest.read_text(encoding="utf-8", errors="replace"))
            if match:
                candidate = common / match.group(1)
                if candidate.is_dir() and candidate not in result:
                    result.append(candidate)
    return result


def pick_path(candidates: list[Path], label: str) -> Path:
    candidates = list(dict.fromkeys(p.resolve() for p in candidates if p.is_dir()))
    if len(candidates) == 1:
        print(f"{label}: {candidates[0]}")
        return candidates[0]
    print(f"Select {label}:")
    for idx, path in enumerate(candidates, 1):
        print(f"  {idx}. {path}")
    val = input("Enter number or full folder path: ").strip().strip('"')
    if val.isdigit() and 1 <= int(val) <= len(candidates):
        return candidates[int(val) - 1]
    if not val:
        raise ValueError("No folder selected.")
    return Path(val).expanduser()


def profile_candidates() -> list[Path]:
    base = Path(os.environ.get("USERPROFILE", str(Path.home()))) / "Games" / "Age of Empires 2 DE"
    if not base.is_dir():
        return []
    return sorted(p for p in base.iterdir() if p.is_dir() and p.name.isdigit())


def mod_parent(profile: Path, *, create: bool = False) -> Path:
    profile = profile.expanduser().resolve(strict=True)
    if not profile.is_dir() or not profile.name.isdigit():
        raise ValueError("Select the existing numeric profile folder inside Games/Age of Empires 2 DE.")
    parent = profile / "mods" / "local"
    for path in (profile / "mods", parent):
        if path.is_symlink():
            raise ValueError("Refusing a symlinked mod directory.")
    if create:
        parent.mkdir(parents=True, exist_ok=True)
    return parent


def ensure_game_closed() -> None:
    if os.name != "nt":
        return
    result = subprocess.run(["tasklist", "/FO", "CSV", "/NH"], capture_output=True,
                            text=True, errors="replace", check=True)
    if re.search(r'(?im)^"?(?:AoE2DE(?:_s)?|AgeOfEmpires2DE)\.exe"', result.stdout):
        raise ValueError("Close Age of Empires II: DE before installing or removing the mod.")


def combine_script(source: bytes, fragment: str) -> bytes:
    # Preserve every original byte and avoid introducing a second main() or BOM.
    if source.startswith(b"\xff\xfe"):
        encoding = "utf-16-le"
    elif source.startswith(b"\xfe\xff"):
        encoding = "utf-16-be"
    else:
        encoding = "utf-8"
    existing = source.decode(encoding)
    if "freedomModePopulationProbe" in existing or "freedomModeVictoryObserver" in existing:
        raise ValueError("Source Effects.xs already contains the Freedom Mode fragment; use clean game data.")
    return source + ("\n\n" + fragment + "\n").encode(encoding)


def install(game_root: Path, profile: Path, *, fragment: str | None = None) -> Path:
    data_root = locate_game_data(game_root)
    parent = mod_parent(profile, create=False)
    if parent.resolve().is_relative_to(data_root.resolve()):
        raise ValueError("Mod target must not be within the installed game data.")
    target = parent / MOD_NAME
    if target.exists() or target.is_symlink():
        raise ValueError("Mod folder already exists. Disable and uninstall this version first.")
    source_xs = data_root / EFFECTS_REL
    source_dat = data_root / DAT_REL
    fragment = FRAGMENT.read_text(encoding="utf-8") if fragment is None else fragment
    original_script = source_xs.read_bytes()
    new_script = combine_script(original_script, fragment)
    source_hashes = {"Effects.xs": hashlib.sha256(original_script).hexdigest(),
                     DAT_NAME: sha256(source_dat)}
    parent = mod_parent(profile, create=True)
    # Stage a complete folder; if any copy fails, leave no partially installed mod.
    with tempfile.TemporaryDirectory(prefix=".freedom-staging-", dir=parent) as temporary:
        stage = Path(temporary) / MOD_NAME
        (stage / EFFECTS_REL).parent.mkdir(parents=True)
        (stage / DAT_REL).parent.mkdir(parents=True)
        (stage / EFFECTS_REL).write_bytes(new_script)
        shutil.copyfile(source_dat, stage / DAT_REL)
        if sha256(stage / DAT_REL) != source_hashes[DAT_NAME]:
            raise ValueError("Data file changed while copying; close the game and retry.")
        if sha256(source_xs) != source_hashes["Effects.xs"]:
            raise ValueError("Source Effects.xs changed while copying; retry after Steam finishes updating.")
        info = {"Author": "Freedom Mode (local build)", "CacheStatus": 0,
                "Title": "Freedom Mode - Victory Observer v0.0.2",
                "Description": "Read-only victory lifecycle diagnostic for offline P1 vs P2 skirmish. No changes to gameplay. Do not upload."}
        (stage / "info.json").write_text(json.dumps(info, indent=2) + "\n", encoding="utf-8")
        marker = {"project": PROJECT, "version": VERSION, "source_sha256": source_hashes,
                  "files": {name: sha256(stage / name) for name in FILES}}
        (stage / MARKER).write_text(json.dumps(marker, indent=2) + "\n", encoding="utf-8")
        if target.exists():
            raise ValueError("Mod folder appeared during installation; refusing overwrite.")
        stage.rename(target)
    return target


def manifest_for(target: Path) -> dict:
    if target.is_symlink() or not target.is_dir():
        raise ValueError("No owned Freedom Mode mod folder found.")
    marker_path = target / MARKER
    if marker_path.is_symlink() or not marker_path.is_file():
        raise ValueError("Ownership marker missing. Refusing to touch this folder.")
    marker = json.loads(marker_path.read_text(encoding="utf-8"))
    if not isinstance(marker, dict) or marker.get("project") != PROJECT or marker.get("version") != VERSION:
        raise ValueError("Unknown mod ownership/version. Refusing removal.")
    expected = marker.get("files", {})
    if not isinstance(expected, dict) or set(expected) != set(FILES):
        raise ValueError("Unexpected file manifest. Refusing removal.")
    return marker


def uninstall(profile: Path) -> Path:
    parent = mod_parent(profile)
    target = parent / MOD_NAME
    marker = manifest_for(target)
    # Never remove unrelated files or follow links. If the game has changed
    # metadata or the user added files, leave the folder for manual removal.
    actual_names = set()
    for path in target.rglob("*"):
        if path.is_symlink():
            raise ValueError("Unexpected symlink; refusing automatic removal.")
        if path.is_file():
            actual_names.add(path.relative_to(target).as_posix())
    if actual_names != set(FILES) | {MARKER}:
        raise ValueError("Unexpected files; use the in-game disable/remove workflow or move the folder manually.")
    for name, expected in marker["files"].items():
        if sha256(target / name) != expected:
            raise ValueError(f"File changed: {name}. Refusing automatic removal; use manual removal.")
    shutil.rmtree(target)
    return target


def status(profile: Path) -> None:
    target = mod_parent(profile) / MOD_NAME
    if not target.exists():
        print("Freedom Mode Victory Observer is not installed.")
        return
    marker = manifest_for(target)
    print(f"Installed: {target}\nVersion: {marker['version']}")
    print("Local files are game-derived: never upload or redistribute this folder.")
    print("Use the in-game Mods/Data Mod menu to verify the selection.")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", nargs="?", choices=("install", "uninstall", "status"), default="install")
    parser.add_argument("--game-dir", type=Path)
    parser.add_argument("--profile-dir", type=Path)
    args = parser.parse_args()
    if sys.version_info < (3, 9):
        parser.error("Python 3.9 or newer is required.")
    if os.name != "nt":
        parser.error("This installation workflow targets Windows Steam only.")
    try:
        if args.action != "status":
            ensure_game_closed()
        profile = args.profile_dir or pick_path(profile_candidates(), "AoE2DE numeric profile folder")
        if args.action == "status":
            status(profile)
        elif args.action == "uninstall":
            if input("Remove the generated local mod? [y/N]: ").strip().lower() != "y":
                print("Cancelled.")
                return 0
            print(f"Removed: {uninstall(profile)}")
        else:
            game = args.game_dir or pick_path(steam_install_candidates(), "Steam game folder")
            print("Offline single-player only. Close the game before installing.")
            print("This creates a private local copy of game data; do not upload or publish it.")
            if input("Install Freedom Mode Victory Observer locally? [y/N]: ").strip().lower() != "y":
                print("Cancelled.")
                return 0
            print(f"Installed: {install(game, profile)}")
            print("Disable the previous Victory Observer, the population mod and any other data mods for an isolated test.")
            print("Start the game OFFLINE, then select Freedom Mode - Victory Observer v0.0.2 as Data Mod.")
            print("Use P1 human vs P2 AI. First confirm the FMV v0.0.2: observer loaded message.")
        return 0
    except (OSError, ValueError, UnicodeError, subprocess.SubprocessError, EOFError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
