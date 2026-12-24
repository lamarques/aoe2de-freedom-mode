# Freedom Mode — Population POC 0.0.2

This is an experimental, locally built data mod for AoE2DE on Windows Steam.
It is not a release. Version 0.0.1 was selectable in the game but failed
to exceed 500 on build 188329. Version 0.0.2 is untested in the game. It tests a
finite +500 bonus to the configured population ceiling for the fixed player
slot 1. It does not implement unlimited growth or post-victory continuation.

## Quick start (local offline testing only)

1. Finish the current match and close AoE2DE. Use Windows, not WSL. Python
   3.9+ must be installed (the standard library is sufficient).
2. Download/extract this branch or clone it. Double-click
   `poc/population/install.cmd`, or run `py -3 install.py` from that folder
   in PowerShell. The installer attempts to find Steam and the existing
   numeric game profile, and asks for the path if needed. Confirm with `y`.
   To get the game folder, use Steam > game Properties > Installed Files >
   Browse. The normal profile folder is under
   `%USERPROFILE%\Games\Age of Empires 2 DE\<numeric-profile>`.
3. Start Steam and the game offline. Disable unrelated mods and the previous Freedom Mode POC. The new version
   installs into a separate folder; it does not modify the old one. In the in-game
   Mods manager find **Freedom Mode - Population v0.0.2** in local/installed
   mods. Enable/import local mods if needed, then restart the game if required.
4. Start a *new* **single-player skirmish**, with the human in slot 1, one AI
   in slot 2, conquest victory, no cheats, and select **Freedom Mode -
   Population v0.0.2** in the Data Mod picker (if it is recognized as a data mod).
   Do not select this mod in multiplayer; there is not yet a programmatic
   offline-mode guard. Never upload the generated folder as a mod.
5. Watch the chat immediately and after about 10 seconds of game time.
   Record the four diagnostic messages (rule active, bonus before, bonus after,
   delayed bonus). Save a screenshot if possible. The first marker establishes
   rule execution, not functional success. If the mod is not selectable or script errors occur, disable it
   and report the symptoms. Do not overwrite the game's original files.

Optional explicit paths:

```powershell
py -3 install.py install --game-dir "D:\SteamLibrary\steamapps\common\AoE2DE" --profile-dir "$env:USERPROFILE\Games\Age of Empires 2 DE\<numeric-profile>"
```

Replace the paths with the actual existing directories. The installer copies
the existing DAT unchanged and appends our original rule to a **local copy**
of the shipped Effects.xs. The local data-mod folder is built from the user's
installed game on their PC. The mod is intentionally not a prebuilt ZIP of
game data and no original game files are changed. The original bytes of the
local Effects.xs are retained, and hashes are recorded in a local marker.
Only project scripts and documentation may be shared. Do not upload the
generated folder, DAT, or modified Effects.xs.

## Minimal game test (5–15 minutes if comfortable)

The target is build 188329 (version 101.103.57257.0). Start with a low
configured cap so failure can be identified quickly. Do not spend another
full match training 500 units before the diagnostic has been checked.

- Record the full installed game version/build from Settings. In a new vanilla
  offline skirmish, choose an available low configured population limit
  (e.g. 25 or 50) to test quickly. Confirm ordinary training is blocked at
  the configured ceiling even when sufficient houses are built.
- Repeat with identical settings and the local Data Mod selected. Record
  the marker, population display, and whether you can construct houses and
  actually train one additional ordinary unit beyond the original limit.
  Check that normal food/wood/gold costs and housing behavior remain intact.
  A UI change without finished unit production is only partial evidence.
- If low-limit behavior works, repeat at the conventional 500 cap when
  practical. Check that the AI's population rules have not been altered.
- Send the game build, whether the Data Mod was selectable, whether the
  activation marker appeared, actual population reached and any errors.
  A screenshot of the game UI is sufficient; do not share proprietary data.
- Save/load, civilization bonuses, initialization after age-up and large
  population/performance are later separate tests. Do not use existing
  important saves for this prototype.

### Interpret the diagnostics

| Observation | Interpretation / next action |
| --- | --- |
| No markers seen | Rule execution is not established; verify script loading and chat visibility, then isolate the rule in a supported scenario or RMS if needed. |
| Rule active; before and after both zero | Rule ran, but the effect did not change the resource. Test an alternative supported effect path. |
| After increases by 500, delayed value returns to zero | Initialization or later engine processing may have overwritten the value; inspect timing. |
| After/delayed increase by 500, ordinary training still blocked | The resource is changed, but the effective cap is not proven to follow it. Test another supported data-effect path. |
| Finished unit above the configured low cap | Low-cap behavior confirmed; a separate test above 500 is still required. |

The revised rule calls `xsEffectAmount(cModResource, 32, cAttributeAdd, 500.0, 1)`
instead of `xsSetPlayerAttribute`. Explicit player targeting in the effect
API is documented for build 185872. Reading the resource immediately and
later helps distinguish script execution from effective cap behavior.

The probe is intentionally a one-time finite grant. It uses a guard
against repeated increments when the same bonus resource has already
reached 500; this rule is not a guarantee of idempotence on unknown XS
implementations and is not yet a save/load-compatible design. Housing,
normal training, and actual outcome depend on game behavior. We have
not verified that a copied vanilla DAT makes the engine load the local
Effects.xs or that this engine effect updates the effective cap. If the
experiment fails, the next step is a supported scenario or data-effect
diagnostic, not modifying the game executable.

## Disable and uninstall

Select **Default** in the Data Mod picker, disable the mod in the Mods
manager, exit the game and restart. Then, from the prototype folder:

```powershell
py -3 install.py uninstall
```

Confirm the numeric profile and removal. If the game has rewritten local
metadata or extra files were added, automatic removal refuses to delete
the folder. In that case use the game mod manager or manually move just
the generated `FreedomMode-Population-POC-v2` folder outside `mods/local`
after closing the game. Original game files and other mods are untouched.
Reinstall from the new local game data after a game update. Do not reuse
the old DAT with an updated game.

## Verification

```sh
python -m unittest discover -s tests -p test_population_installer.py -v
```

Thirteen synthetic filesystem tests passed in the development environment:
copy/preserve source, safe removal, refusal to overwrite, refusal to
delete modified/foreign/extra files, missing source, duplicate fragment,
UTF-16 byte preservation, alternate data root and profile checks, and preservation of the previous POC folder.
The Windows process check, launch script, installed file layout, XS engine
syntax/runtime and game UI have not been tested in the actual target environment.

## Technical basis

- [Developer XS function reference](https://www.forgottenempires.net/age-of-empires-ii-definitive-edition/xs-scripting-in-age-of-empires-ii-definitive-edition)
- [Developer update 153015 — Effects.xs](https://www.ageofempires.com/news/age-of-empires-ii-definitive-edition-update-153015/)
- [Developer update 185872 — XS initialization fixes](https://www.ageofempires.com/news/age-of-empires-ii-definitive-edition-update-185872/)
- [Community resource IDs](https://ugc.aoe2.rocks/general/resources/resources/)
- [Community XS rules guide](https://ugc.aoe2.rocks/general/xs/programmer/)
- [Local mod structure discussion](https://forums.ageofempires.com/t/guide-to-modding/61109/2)
- [Recent Effects.xs/data mod discussion](https://forums.ageofempires.com/t/save-chapter-glitch/206014/28)

No proprietary game content or third-party code is present in this folder.
All original project materials remain under MIT.
