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
