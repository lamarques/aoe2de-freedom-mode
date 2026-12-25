# Development journal

## 2026-12-23 — Project inception

- Maintainer created public GitHub repository with MIT license, README and C++-oriented ignore template (language remains undecided).
- Product goal defined: remove the population ceiling and optionally continue the original match after genuine victory.
- Target environment: Steam on Windows, offline single-player.
- Initial requirements, research plan, architecture questions, roadmap and acceptance tests prepared.
- No implementation, build validation or runtime testing performed.
- Next: inspect official modding capabilities and identify the installed game build; investigate both features independently.

## 2026-12-23 — M1 initial documentary discovery

- Verified the default branch and read the entire foundation at `73e8f9c58583eca28c1954782fa098efd329db07` through GitHub. No code, dependency, or accepted architecture is present.
- Reviewed developer XS references, patch notes, official mod support, applicable policy references, community reports and upstream tool licenses. Identified Bonus Population Cap (resource 32) as a lead; ordinary skirmish compatibility and dynamic growth remain unproven.
- Identified documented victory/player-status capabilities but no documented method to continue normal simulation after acknowledged victory. Deferred/free-play victory does not meet FR-002.
- Found an upstream AoE2ScenarioParser license discrepancy (README/pyproject MIT versus GPL-3.0 LICENSE and repository metadata). No third-party code or dependency incorporated.
- Prepared [initial discovery report](../research/m1-technical-discovery.md) and [reproducible experimental plan](../tests/m1-experiment-plan.md), including installed game build identification (E00), independent vanilla controls and provisional experiments. Maintainer authorized a documentation branch and draft pull request, not implementation or merge.
- No game build confirmed, executable run, game test performed, acceptance criterion passed or ADR approved. M1 remains in progress. Next: maintainer review and E00, E01, E02.

## 2026-12-23 — First population prototype

- Maintainer delegated technical decisions to the development partner and asked for an offline recreational mod, prioritizing a testable prototype over extended research.
- Proposed a local Data Mod with a bounded +500 bonus to player slot 1 via an original XS rule appended to a local copy of installed Effects.xs. The original DAT is copied unmodified locally for explicit Data Mod selection. Housing is untouched; no existing technology, executable or security control is modified. The selected approach is provisional and build-dependent.
- Added a standard-library Python installer, Windows launcher, rollback protections, test instructions and synthetic automated tests. Generated game data is excluded from Git.
- Executed 12 synthetic installer tests successfully. No real game files or runtime were available; Windows UI, XS loading/compiler, normal unit production, actual effective cap, saved games and post-victory continuation remain unvalidated. The +500 grant is a diagnostic, not unlimited population.
- Next: maintainer finishes current match, records exact in-game build, installs the local prototype, and compares ordinary training on a low vanilla cap and the enabled POC. No implementation merge or release claimed.

## 2026-12-24 — Population POC v0.0.1 runtime result and v0.0.2 diagnostic

- Maintainer supplied the game menu version: `101.103.57257.0 (#188329) 26249352` (Windows Steam). Local Data Mod v0.0.1 was selectable in a standard skirmish.
- Runtime result: the population display reached 500/500 and an additional house did not allow another unit. The maintainer did not notice the activation message. Therefore the >500 acceptance criterion failed in this run; script loading is not established and the root cause remains unknown.
- The next bounded probe replaces the direct XS resource write with the documented engine resource effect and explicit player-1 targeting. It reports rule activation plus resource 32 before, immediately after and later. This tests a different write path; it is not proof of unlimited population.
- The v0.0.2 installer creates a separate local mod folder, preserving v0.0.1. All 13 synthetic installer tests passed, including preservation of the old mod folder. Real XS execution and effective cap remain unverified.
- Next: disable v0.0.1, install/select v0.0.2, start a fresh offline skirmish with a low population cap, capture diagnostic messages and train beyond the configured cap if possible. Only after that succeeds, test actual unit production above 500. Post-victory continuation is still a separate, unresolved feature.

## 2026-12-24 — Population ceiling exceeded; practical +10,000 target

- Runtime evidence from two maintainer screenshots (build 188329, v0.0.2): the chat reported the rule active for P1, resource 32 before 25, immediately after 525, and delayed 525. Later the in-game HUD displayed 525/525 with numerous trained units. This confirms the original 500 ceiling is not an absolute engine limit for this supported effect path on the tested setup.
- The initial reading of 25 also explains a possible flaw in the v0.0.1/v0.0.2 guard: if the game returns the configured cap of 500, the old `< 500` condition would skip the grant. The exact cause of the earlier failure remains unconfirmed.
- The maintainer explicitly accepted a practical finite +10,000 cap increment instead of requiring a dynamic unlimited solution for immediate recreational use. Retain mathematically unlimited population as an unproven longer-term goal. No dynamic-growth code was published.
- v0.0.3 uses the already demonstrated engine effect with +10,000 to the initialized cap, an updated reapplication guard, and immediate/delayed readbacks. It targets 10,500 for a configured cap of 500. No proprietary files are distributed, no housing/AI data or executable changed, and no multiplayer support is intended.
- All 13 synthetic installer tests passed, including isolation of both older mod folders. The 10,000 increment itself, save/load, actual production at very high population, and performance remain unverified. Next: fresh offline P1 skirmish, configured cap 500, verify chat 500 -> 10,500 and train beyond 500 as practical. Post-victory feature remains unresolved.

## 2026-12-24 — v0.0.3 +10,000 cap accepted at initialization

- Maintainer screenshot of the newly installed v0.0.3 shows `FM v0.0.3: active for P1`, `cap before = 25`, `cap after = 10025` and HUD 12/15 in the Dark Age. This confirms immediate resource 32 readback of the requested +10,000 effect on the target build. The 12/15 HUD is consistent with the initial housing capacity; it does not itself establish a high effective production ceiling.
- Delayed readback, actual unit production past 525 in v0.0.3, save/load persistence, and high-population performance remain open. No need to train 10,025 units just to check the effect; a practical test should exceed the previously observed 525 ceiling and verify normal housing and training. Continue M3 investigation independently; no claim of post-victory implementation.

## 2026-12-24 — Population edition v1.0.0 preparation

- Maintainer asked to finalize the population mod and publish a release. Scope is +10,000 spaces for P1 in an offline Windows Steam skirmish; beyond-victory remains for a separate future effort.
- Kept v0.0.3 XS effect and control flow, updated version labels and local mod identity, added root Windows install/uninstall/status launchers, README, changelog, compatibility notes and decision record.
- All 13 synthetic installer tests passed, including preservation of all three earlier prototypes. No additional in-game run of v1.0.0 was performed; the v0.0.2 production and v0.0.3 immediate readback observations remain the available runtime evidence. A full high-population test, save/load, other builds and M3 remain open.

- Both foundation and population pull requests were merged into main. A narrowly scoped GitHub Actions release workflow is prepared for v1.0.0; it runs synthetic tests, assembles an allowlisted source-only ZIP and publishes the versioned release using the repository's built-in short-lived token. No additional authentication credentials or proprietary files are included.

## 2026-12-24 — Population edition v1.0.0 published

- GitHub Actions run [51600148100](https://github.com/lamarques/aoe2de-freedom-mode/actions/runs/51600148100) succeeded. The public non-prerelease [v1.0.0](https://github.com/lamarques/aoe2de-freedom-mode/releases/tag/v1.0.0) contains the allowlisted installation ZIP and SHA256SUMS.txt. This distribution milestone is specific to the population-only edition; full M2/M3/M4 acceptance and high-population stress testing are not claimed.

## 2026-12-24 — M3 victory lifecycle investigation

- Maintainer asked to proceed independently with genuine post-victory continuation. The published population edition and main remain unchanged by the diagnostic branch.
- Rechecked developer XS reference and update 153015, 177723, 185872, 188329. Player activity, game time and engine turn can be observed. No documented operation was identified to continue a normal skirmish after acknowledged victory; the new sandbox-mode query is not a setter. The victory declaration function is not a resume API.
- Created independent read-only Victory Observer v0.0.1, based on the proven local Data Mod packaging mechanism. It emits status bits, seconds, engine turn and invocation counter. No victory/player-state writes, population effect, AI change, executable modification or proprietary game-data distribution. Uses known slots P1/P2, with two-player startup guard.
- Passed 28 synthetic installer/static tests: 13 population regressions and 15 observer checks. No actual XS compilation or game execution of the observer yet. Maintainer should install separately and record natural victory UI, before/after samples and whether move/build/train orders finish. M3 remains in progress; no continuation capability claimed.

## 2026-12-24 — M3 first natural victory observation

- Maintainer won the offline 1v1 match by genuine AI resignation. Screenshot shows the enemy resignation and a remaining enemy building. Maintainer confirmed returning to the map but could not issue movement/other orders. No genuine post-victory continuation was achieved.
- Maintainer did not notice FMV v0.0.1 messages; screenshot contains no observer marker. Consequently the actual observer execution, final callbacks, time progression and root cause are unconfirmed. It is not valid to infer that XS execution stopped merely from the absent marker.
- Rechecked public modding documentation; still no documented resume API for a normal ended skirmish. The next isolated diagnostic uses the proven population startup pattern, removes the player-count startup gate and engine-turn call, and reports frequent status/time heartbeats. v0.0.2 is packaged in its own folder with 28 passing synthetic tests. First test only startup for 10–20 seconds; no repeat full match until the observer is confirmed. Neither v0.0.2 nor genuine continuation has been runtime-validated. Population v1.0.0 is untouched.

## 2026-12-24 — Observer selection issue

- Maintainer screenshot confirms Population v1.0.0 runtime initialization (cap 25 -> 10,025); no Victory Observer marker. A subsequent screenshot of the Data Mod selector shows only Default and Population, not Victory Observer. Therefore the v0.0.2 observer runtime test has not been established. The reason may be the wrong installer, numeric profile or mod enablement; none is assumed proven.
- Added clearly named root install/status/uninstall launchers for Victory Observer, retaining existing population launchers. Confirm exact local folder and enable the observer in the Mods manager, then perform the short startup test only.

## 2026-12-24 — Victory Observer v0.0.2 startup validated

- Maintainer screenshots confirm that both Population v1.0.0 and Victory Observer v0.0.2 are installed, and that the Victory Observer is selectable as a separate Data Mod.
- Actual game chat shows `FMV v0.0.2: observer loaded for P1`, `player count = 2`, heartbeat 6 at game second 30, heartbeat 7 at second 35, and `active-player bits = 3`. The observer therefore initializes and runs repeatedly within a normal offline 1v1 match on build 188329. The screenshot at 35 seconds shows the game manually paused. Population HUD is 21/25, consistent with the isolated observer rather than the population expansion.
- Next: resume the same match, defeat the genuine AI normally, capture victory and return-to-map UI, and compare last visible heartbeat/time and movement/construction/training acceptance after waiting. Post-victory callback execution and genuine continuation remain unverified.

## 2026-12-24 — Natural victory test with validated observer

- The maintainer completed the offline 1v1 conquest test with Victory Observer v0.0.2 confirmed running before victory. Original victory UI and return-to-map were observed, with the opponent crossed out and a remaining opponent structure. Selected human units did not move after commands; the maintainer confirmed no further movement. No fresh FMV message is visible in the returned-map screenshots. Exact engine state, scheduler behavior and elapsed game time are not proven by those screenshots; construction and training were not separately established.
- FR-002 failed on this test. The observer is read-only, not a resume implementation. No more full matches are required for this version. No documented XS resume operation was identified. M3 remains open, with the supported XS route blocked; do not label the feature complete or publish a victory release.
- Next investigation: read-only UI descriptor discovery on the exact installed build (E22). Review WidgetUI/WPFG action bindings and distinguish visual elements from actual engine lifecycle controls. The documented sandbox XS query does not enable the mode. No file modifications or executable/process inspection; native integration remains deferred under ADR-003. Population v1.0.0 and main remain untouched.

## 2026-12-24 — E22 initial WidgetUI discovery

- The maintainer identified and supplied the two relevant local dialog descriptors privately. Both parsed successfully; every nested widget/key was inspected, without changes. `DialogEndGame` contains `ButtonSpectate` (return to map) and `ButtonLeave`; `DialogIngameMenu` declares only `ButtonClose`. No explicit resume action, event binding, script or handler is declared in either descriptor. A native name-to-handler mapping is a hypothesis, not a verified implementation detail.
- No supported resume operation has been identified. Perform the targeted descriptor cross-reference described in E22 before ruling out the current UI path. Do not modify the original files, send them to the repository, publish a cosmetic mod, or repeat victory tests without a plausible mechanism. M3 remains open; population release stays independent.

## 2026-12-24 — E22 targeted UI search completed

- The maintainer ran the content cross-reference. Visible WidgetUI matches were spectator controls and return-to-map localization references. No searched resume/continue/sandbox identifiers were shown. Root-level `wpfg` was absent, generating a harmless read-only path error. Some rows were truncated; do not infer uninspected contents. No original game data or screenshots distributed.
- The examined UI path and documented XS route lack an identified continuation operation. M3 remains blocked pending support/architecture clarification (FR-002 not met); exact native behavior and feasibility remain unknown. Prepared a developer-guidance question and next decision gate in `research/m3-next-gate.md`, not submitted. Native integration remains deferred; no security bypass or game executable changes. No additional gameplay test requested. Population v1.0.0 remains unaffected.

## 2026-12-24 — Built-in retake-control hotkey check

- Reviewed update 35584 and historical post-defeat perspective-switch report. Maintainer tried the proposed native offline hotkey procedure after victory and reported that it did not work. No individual intermediate responses were provided. This does not establish exact internal engine state, but no post-victory control was obtained. Stop repeating gameplay tests and proceed only through the M3 decision gate.
