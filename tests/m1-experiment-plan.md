# M1 — Reproducible Windows experiment plan

Date: 2026-12-23  
Status: Proposed, not executed. Owner of game execution: maintainer.  
Companion: [initial discovery report](../research/m1-technical-discovery.md).  
Scope: Windows, Steam, offline single-player only. Diagnostic experiments do not redefine T01–T09 or imply an approved M2/M3 POC.

## Safety and evidence protocol

- Create disposable test saves and original, small editor scenarios. Back up existing user saves first; do not overwrite them.
- Disable unrelated mods and restart if requested. Record enabled mods, game settings, DLC, branch, locale, and build. Use Steam offline mode if available; never join multiplayer with experimental changes; never disable or evade security controls.
- Use the built-in scenario editor, mod manager and supported file placements only. Do not overwrite base-game data or executables. Work on copies locally; no proprietary game files, saved games, binaries, copied maps, extracted game data, credentials or personal IDs in Git.
- For each comparison keep the same setup and seed when supported, including map size, civilizations, difficulty, game speed, pop setting and initial resources. Change exactly one experimental variable at a time. Keep population and victory experiments independent.
- Where an experiment requires a script or fixture not yet authored, it is blocked until the maintainer approves the minimal diagnostic artifact. No development beyond this plan is implied.
- Record every attempt including negative results and crashes. Repeat promising cases independently at least twice with a fresh match and the same build. No PASS without observable evidence. Stop on severe lag, crash, unexpected state/AI modifications, incompatibility or signs of unintended online availability.

## E00 — Identify the installed game and environment

**Goal:** establish the test target; required before further tests.

1. Launch Age of Empires II: Definitive Edition via Steam. From the title screen open Settings. Official support says the full game build number is shown at the upper-right of Settings. Capture it exactly (including all components), e.g. an older build might be shown as `101.101.40874.0`; this is an example, not the installed build.
2. In the Steam library, right-click the game -> Properties -> Game Versions & Betas (or Betas, depending on client UI). Record the branch name or None/default; do not change it.
3. In Properties -> Installed Files, use Browse to find the actual installed directory. The Steam AppID is 813780. If the build is not shown in Steam UI, read the local manifest `steamapps\appmanifest_813780.acf` in that same library. Extract only the `buildid` field. Do not share the manifest itself, since it can contain identifiers.
4. Optional read-only PowerShell from the game directory:

   ```powershell
   $game = (Get-Location).Path
   $exe = Join-Path $game 'AoE2DE_s.exe'
   $manifest = Join-Path (Split-Path (Split-Path $game -Parent) -Parent) 'appmanifest_813780.acf'
   if (Test-Path $exe) {
       (Get-Item $exe).VersionInfo | Select-Object FileVersion, ProductVersion
       Get-FileHash $exe -Algorithm SHA256 | Select-Object Algorithm, Hash
   } else {
       Write-Output 'Executable not found; use the in-game build number.'
   }
   if (Test-Path $manifest) {
       Select-String -Path $manifest -Pattern '^\s*"buildid"\s*"([0-9]+)"' |
           ForEach-Object { $_.Matches[0].Groups[1].Value }
   } else {
       Write-Output 'Steam manifest not found; verify the library path.'
   }
   ```

   Steam BuildID, game build string and executable version/hash are different identifiers. The game build string is mandatory; Steam BuildID and executable version/hash are supporting metadata. If executable name differs, inspect file properties manually; do not change any file.
5. Record Windows version, CPU, RAM, GPU and VRAM; game language, version branch, enabled DLC and enabled mods (expected none for controls). Check for bundled `Tools_Builds` / Advanced Genie Editor and `resources\_common\xs\Constants.xs` locally; record presence and tool version if available. Do not upload these files.

Sources: [build support instructions](https://support.ageofempires.com/hc/en-us/articles/4407647952148-Cannot-Match-with-Friends-Receive-Mod-Error-C04T00R16X-01-506172740681), [Steam preview branch instructions](https://support.ageofempires.com/hc/en-us/articles/360057040552-Public-Update-Preview-Age-II-DE).

Expected output: completed environment record and cropped screenshot of Settings (remove personal identifiers). Status: BLOCKED pending installed build.

## Baseline experiments

### E01 — Vanilla population (T01 control)

- Start a fresh local standard random-map skirmish, 1 human vs 1 AI, moderate/large land map, conquest victory, fixed map seed if available, no cheats. Suggested setup to keep testing manageable: default civilization without a known population bonus, low AI difficulty, high starting resources or post-imperial start if useful; document chosen settings and use the same settings for comparison. Use a configured population limit of 500 if available, otherwise the measured maximum offered by the UI.
- Record the selectable limit, used population, displayed current capacity, number of houses/other housing buildings, player slot and AI slot.
- Build normal housing until displayed capacity reaches the limit. Attempt ordinary Villager and military production at the boundary; record queue behavior and cost/training time. If the match ends prematurely or time is insufficient, record partial results; never use unit-spawning cheats to establish a production result.
- Destroy a house below the cap in a disposable save; check that housing and training constraints behave normally. Preserve a pre-boundary save for local comparison, if possible.
- Record whether additional houses affect capacity once the configured cap is reached.

Expected: measured vanilla ceiling and control behavior, not an assumed 500. Repeat in the custom diagnostic scenario for E10 comparison.

### E02 — Vanilla victory (T01, T05, T06 baseline)

- Start a fresh local 1v1 standard skirmish with conquest victory, no cheats/mods, low AI difficulty and ordinary rules, using a recorded civilization/map/seed. Choose a manageable map.
- Prepare at least one villager, a spare production building, available resources, unexplored region if possible, and enemy buildings that might survive resignation. Save immediately before the final defeat if feasible.
- Defeat the genuine AI opponent normally. Capture victory UI and actual final result; do not use a forced victory cheat or artificial opponent.
- Enumerate all buttons/options. If a return-to-map option exists, use it and observe whether the map is inspectable only or game time, simulation and local player control actually resume.
- Attempt to move a surviving unit, order a villager to gather and place a building, queue and finish a unit, explore a previously unseen area, and attack a remaining enemy building if present. Record orders, resource deltas, construction progress, population, time and results over at least 60 seconds real time. Camera movement alone does not count.
- If possible, repeat on a match ending with genuine AI resignation while buildings remain. Test normal exit from victory/result screen. Check whether a save is available post-victory, but do not substitute a pre-victory save for continuation.

Expected: observed vanilla behavior, not a presupposed freeze. If vanilla already satisfies FR-002 on this build, verify both choices and report a scope reassessment rather than developing redundant functionality.

## Population diagnostics

### E10 — Isolate resource-32 semantics in the scenario editor (P-A)

1. Create a new disposable original scenario (not based on proprietary maps). Use two opposing players, human P1 and AI P2, generic civilization without bonus population behavior, adequate normal resources, town center, barracks, villagers, normal housing. Use default production stats. Set P1 and P2 configured pop limit to 500 (or measured maximum). For faster testing, a second diagnostic fixture can pre-place approximately 490 ordinary one-population units and enough housing to permit at least 550 *if* the cap is raised. Pre-placement is setup only, not evidence of normal production.
2. Save a control and identical experiment variant; run control with no cap trigger. Verify normal training stops at its measured cap. If the fixture cannot establish a valid control (e.g. editor placement itself bypasses cap), revise the fixture and record the issue.
3. In the experiment variant use one enabled, non-looping starting trigger with effect Modify Resource, source P1, resource Bonus Population Cap (community ID 32), operation Add, amount 50. Confirm the labels/field names in the installed editor; if absent, block. Do not change Population Headroom, Current Population or unit costs.
4. Start a fresh copy, observe UI before/after trigger. With enough housing, train normal villagers or military units beyond the control cap (at least cap+1, ideally cap+10). Verify resource deductions, time, stats and unit completion. Check that P2's cap/bonus remains unchanged using equivalent editor settings/read-only observation; do not alter AI.
5. Repeat from fresh copies with +100, then a separate single later-time +50 trigger to test a second increase. Compare to control and test housing shortage by training up to available housing, then adding a normal house. Confirm original civ bonus is preserved in a separate Goth test.
6. Record changes and rollback: close scenario and discard experimental copy or disable trigger in a copy. Re-run control.

Expected hypothesis: additive cap increases can permit normal production beyond the configured limit in a scenario. If only capacity UI changes or ordinary training still fails, mark partial/failed. If success is scenario-only, FR-001 remains open.

### E11 — XS attribute and effect path (P-B)

Prerequisite: E10 finding and approval of a minimal original XS diagnostic.

- Create an original XS probe for a new copy of E10. Using the installed build's documented APIs/Constants.xs, read-only log game time and values for bonus cap, headroom, and used population (verify the corresponding IDs locally) for P1 and P2. Confirm script loading first with a distinct chat marker and no writes.
- Run a separate probe with one supported additive effect or read-modify-write of the verified bonus resource on explicit P1. Use known scenario slot, not `xsGetLocalPlayerId()` for simulation changes. Record values before/after exactly; test actual production as E10.
- Compare one-time initialization and a separately approved bounded dynamic grant (e.g. additional 50 only when approaching the measured ceiling, with a finite safety guard). Each trigger/grant must be idempotent; log reason, previous/new value and number of invocations.
- Save/load a disposable pre-victory session and age-up where applicable; verify no accidentally repeated grant, loss of original bonus or UI mismatch. Record actual side effects.
- Rollback by removing the diagnostic scenario/script from its isolated local location and restarting with no probe.
  
Expected: prove or disprove capability in a controlled scenario; no claim about standard skirmish or unlimited growth yet.

### E12 — Ordinary skirmish data-mod diagnostic (P-C, T02 precursor)

Prerequisite: E10/E11 outcomes, verified tool/file layout and separate approval of a minimal local data-mod artifact. No public release.

- On this build, use the bundled editor or approved local tooling to inspect a **copy** of the user's installed DAT. Create a new local mod folder using the game's supported mod path (commonly `%USERPROFILE%\Games\Age of Empires 2 DE\<local-profile-id>\mods\local\FreedomMode-M1-Population\resources\_common\dat`; confirm via installed mod UI). Never modify the original installation; never upload the DAT. Determine the exact installed filename locally.
- First create a minimal tested resource-32 technology effect for the known human slot with no change to existing technology/unit costs or AI. If startup requires an experimental manual action, label it diagnostic, not final UX. Where supported, separately test the resource-33/Effects.xs bridge with a marker, then a bounded cap increase; preserve original game data and do not override unrelated Effects.xs behavior.
- Select the local data mod in an ordinary random-map skirmish (if the current build exposes selection), not scenario test. Recreate E01's settings/seed. Measure human cap, AI cap, housing, ability to finish training beyond baseline, performance and save/load.
- Test disabling/removing the local mod, restart if needed, and repeat E01. Document if selection is unavailable, behavior is clamped/reset or AI is affected.

Expected: actual production beyond the vanilla ceiling in an ordinary skirmish, no unrelated changes, mod-off baseline restored. If E10 works but E12 fails, reserve that as a critical compatibility finding; a scenario-only POC is not product completion.

### E13 — Custom RMS comparator (P-D)

If E12 is blocked and after approval, create a minimal original test RMS using documented support for XS/effect amounts, without copying existing maps. Confirm the resource identifier in installed documentation. Compare cap modification against a control generated by the same original RMS; validate actual training and housing as above. This isolates map initialization and is a partial result unless vanilla map compatibility is established.

### E14 — Optional built-in positive control (P-E)

Only if useful, enable cheats in a separate offline, disposable skirmish after completing vanilla controls. Use the officially documented population cheat `my cpu can handle it`. Measure cap before/after for both players, test housing and actual training, note whether the command is accepted and achievements are affected. Do not use it in any acceptance run or attempt to unlock restricted cheats. This is an engine-capability comparator only; it cannot pass FR-001.

### E15 — Controlled stress / repeated thresholds (T07 precursor)

Only after E12 demonstrates normal training. Use conservative staged population targets such as 501, 550, 600, 750, 1000, adjusted relative to measured baseline and hardware. Record completed living units, effective cap, housing, simulation time versus wall time over a fixed observation window, responsiveness, CPU/RAM/GPU if available, crash/stability, and save/load results. Stop at noticeable instability, not at numeric extremes. Repeat at least two distinct cap increases. No claim of literally infinite units, no hard-coded large value alone as evidence for an unlimited product.

## Victory diagnostics (never change victory conditions)

### E20 — Observe the natural end of a custom scenario (V-B)

Prerequisite: E02 and approval of minimal read-only XS diagnostic.

- Create an original tiny scenario for P1 human and P2 genuine enemy AI. Use standard conquest conditions and no additional dummy player, false victory, trigger-forced victory or resignation-prevention mechanism. Ensure the human retains normal units, resources, production/housing buildings and a possible remaining enemy structure before winning.
- Run one vanilla copy; capture final UI, result and behavior.
- Attach a small read-only XS observer to another copy via editor support. Before battle verify that the observer periodically records a sequence number (counter), elapsed game time, and `xsGetPlayerInGame` for each known player. Use private/local diagnostics only; verify function availability for the build.
- Defeat the AI by normal play. Record the last pre-victory and any post-victory observer samples, original victory UI and all available choices. If return-to-map is available, attempt E02's actions again. Marker absence is not alone proof: compare game time and order results while checking whether chat/UI visibility changed.
- Repeat with a real resignation while buildings remain if possible. A genuine outcome plus advancing time but rejected orders is still partial; a displayed victory with frozen simulation fails FR-002.
- Discard diagnostic copy and reproduce vanilla behavior.

Expected: establish whether the supported scripting context and actual simulation survive normal victory. Never call `xsDeclareVictory` as a substitute for legitimate conquest.

### E21 — Standard-skirmish observer (V-C)

Prerequisite: E20 and verified supported local XS initialization path (e.g. Effects.xs where appropriate), plus maintainer approval. Repeat E02 as a standard random-map skirmish with an observer only (no population or victory modification). Record whether code runs before/after victory, state, order acceptance and normal exit. If no supported way to execute observer can be validated, mark BLOCKED. No native runtime escalation is authorized.

### E22 — Supported continuation capability and go/no-go

Only if a documented continuation mechanism is identified, propose a separate POC alteration for approval. Establish paired control and experimental runs, genuine last-opponent defeat, normal win UI/result, an explicit continuation or end choice, and test actual orders/state from E02. If the only available approach delays or fabricates victory, changes AI resignation, retains a dummy player, or loads a pre-victory save, record as not meeting FR-002. If no supported mechanism is found, document the block and seek developer clarification; do not change the requirement.

### E23 — Save/load and normal exit (T06, T08 precursor)

Only after E22 shows true continuation. In a disposable match record pre/post-win state, save after choosing continue (if possible), exit normally, reload and compare units, resources, buildings, exploration, victory/result persistence and accepted orders. Repeat with choose-end. Save/load is discovery, not a guaranteed feature; note effect on statistics/achievements separately.

## Evidence template (one record per run)

```text
Experiment ID:
Run ID / date / tester:
Game version shown in Settings:
Steam BuildID / branch:
Executable version / optional SHA-256:
Windows / CPU / RAM / GPU / VRAM:
Game language / DLC / mods:
Project revision / fixture revision:
Map (original diagnostic or ordinary skirmish) / seed / size:
Civilizations / known human and AI slots / difficulty / speed:
Victory type / starting age and resources / configured pop:
Feature states and one changed variable:
Hypothesis:
Exact steps performed:
Expected result:
Observed result:
Baseline comparison:
Population (used, housing capacity, configured/effective cap):
Victory result / game time before and after / accepted orders:
Performance / crashes / save-load / unrelated changes:
Evidence reference (sanitized screenshot/log; no proprietary files):
Rollback performed / baseline rechecked:
Result: NOT RUN | PASS | FAIL | PARTIAL | BLOCKED
Limitations / next action:
```

## Execution priority and dependencies

| Order | Work | Status |
| --- | --- | --- |
| 1 | E00, E01, E02 — environment and vanilla controls | Awaiting maintainer |
| 2 | E10 — editor resource experiment; E20 design — victory observer | Planned / no execution |
| 3 | E11, E12 — supported normal-game population experiments; E20, E21 — natural victory observation | Conditional |
| 4 | E13/E14 (optional diagnostics), E15 (stress), E22/E23 (only if supported continuation found) | Conditional |

Acceptance remains in [manual acceptance plan](README.md). M1 is discovery, not delivery: report build and evidence, review with maintainer, then scope separate M2/M3 POCs. All experiment IDs are additions for discovery, not replacements for existing T01–T09. No tests have been run.
