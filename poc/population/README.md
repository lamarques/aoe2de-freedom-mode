# Freedom Mode — Population v1.0.0

A locally built data mod for Age of Empires II: Definitive
Edition, Windows Steam, offline single-player. Version 0.0.2 reached
525/525 in a real game on build 188329 (configured limit 25, effect +500).
Version 1.0.0 packages the v0.0.3 engine effect unchanged, with updated
version labels and start/remove/status launchers. For a configured cap of 500, the target is
10,500. A real v0.0.3 game configured at 25 has reported an immediate
cap readback of 10,025; actual high-population production is not yet verified. It is a practical
finite expansion, **not** mathematically unlimited population. Housing,
unit costs, and AI data are not changed. Post-victory continuation is
still separate and unimplemented.

## Install and test

1. Finish or save your current match, then close AoE2DE. Use Windows, not
   WSL. Python 3.9+ is required (no third-party dependencies).
2. Extract the release ZIP. Double-click `install.cmd` in the root
   folder (or run `py -3 install.py` in `poc/population`).
   Select the installed Steam game folder and existing numeric profile
   if asked, then confirm with `y`. For Steam, use the numeric Steam
   profile rather than the `0` profile when applicable.
3. Start the game offline. Disable other mods, including all preceding
   Freedom Mode POCs, in the Mods manager. Enable **Freedom Mode -
   Population v1.0.0** in the local mods list.
4. Start a **new** single-player standard skirmish with the human in slot
   1. Select the new Data Mod, configure the population ceiling to 500,
   build houses, and train units normally. Do not select this mod in
   multiplayer; there is no programmatic offline guard yet.
5. At match start, capture the chat diagnostics. Expected:
   - `FM v1.0.0: active for P1`
   - `FM v1.0.0: cap before = 500`
   - `FM v1.0.0: cap after = 10500`
   - `FM v1.0.0: delayed cap = 10500`
6. Build sufficient houses to raise the housing ceiling above 500 and
   confirm normal units can still be trained past 500. If the game
   supports a larger practical population, continue at a comfortable
   pace; it is not necessary to accumulate 10,500 units for the first
   diagnostic. Report actual HUD population, any failures, and unusual
   performance. Stop if the game stalls or becomes unstable.

A lower configured cap (e.g. 25) should instead produce 10,025. An
incomplete effect/readback is not proof of the full target. The HUD
normally shows housing capacity until that capacity reaches the
configured/modified ceiling. The resource value and finished unit
production must both be checked. Save/load and a full stress test of
10,500 occupied spaces remain unverified; very large populations can
make the engine or hardware slow or unstable.

Optional explicit paths:

```powershell
py -3 install.py install --game-dir "D:\SteamLibrary\steamapps\common\AoE2DE" --profile-dir "$env:USERPROFILE\Games\Age of Empires 2 DE\<numeric-profile>"
```

The installer creates a private local data mod using the installed DAT
unchanged and appending the original Freedom Mode XS fragment to a local
copy of Effects.xs. It does not modify the original game files. Local
hashes are recorded in the ownership marker. Do not share the generated
folder, DAT, or modified Effects.xs. Only project scripts and
documentation may be distributed. A versioned local folder is used; earlier prototype installations remain
available but should be disabled.

## Evidence and limitations

| Prototype | Observed or intended behavior |
| --- | --- |
| v0.0.1 | Failed at 500/500; script execution unknown. |
| v0.0.2 | Maintainer screenshots show rule active, resource 32 before 25, after 525, delayed 525, and later HUD 525/525. Confirmed this supported effect path can exceed the conventional 500 ceiling on build 188329. |
| v0.0.3 | Maintainer screenshot confirms script active, cap 25 -> 10,025 and initial HUD 12/15. Delayed readback, actual production beyond 525, save/load, civilization variations, housing behavior, AI isolation and performance remain to be tested. |

The v0.0.1 and v0.0.2 guard used a threshold of 500; the reported v0.0.2
initial value of 25 demonstrates that a configured cap is already
represented in resource 32 on the tested setup. In a 500-cap game that
old guard could skip the grant. The revised guard uses 10,000 instead,
waits for a positive initial cap, and leaves already high caps alone.
It is intended for fresh vanilla-like skirmishes and is not a general
save/load idempotence guarantee. A post-effect read and a delayed read
remain in the script. No fixed large-population stress test is claimed.

The release keeps the v0.0.3 engine effect and control flow, changing version labels and packaging only. Its own Windows/game execution is still unverified.

## Disable and uninstall

Select the default Data Mod, disable this version in the Mods manager,
exit the game and restart. Then double-click `uninstall.cmd` at the root of the extracted release.
Use `status.cmd` to inspect the installed version.

Confirm the numeric profile and removal. The installer refuses removal
if local files or metadata have changed. In that case use the Mods
manager or manually move only the `FreedomMode-Population-v1.0.0` folder
outside `mods/local` after exiting the game. All prior prototype
folders and original game files remain untouched. Rebuild from new local
game data after a game update; do not reuse an old DAT.

## Verification

```sh
python -m unittest discover -s tests -p test_population_installer.py -v
```

All 13 synthetic filesystem tests passed, including preservation of
all three previous prototypes, copying/preserving source bytes, safe removal,
overwrite/modified/foreign/extra-file refusal, missing source, duplicate
fragment, UTF-16 preservation, alternate root and numeric profile
checks. These tests check packaging and the presence of the intended
XS fragment, not actual XS execution or large-population operation.

## Technical references

- [Developer XS functions](https://www.forgottenempires.net/age-of-empires-ii-definitive-edition/xs-scripting-in-age-of-empires-ii-definitive-edition)
- [Developer update 153015 — Effects.xs](https://www.ageofempires.com/news/age-of-empires-ii-definitive-edition-update-153015/)
- [Developer update 185872 — XS initialization and effect targeting](https://www.ageofempires.com/news/age-of-empires-ii-definitive-edition-update-185872/)
- [Community resource IDs](https://ugc.aoe2.rocks/general/resources/resources/)
- [Community XS constants](https://ugc.aoe2.rocks/general/xs/constants/constants/)

Only original MIT-licensed project materials are included.
