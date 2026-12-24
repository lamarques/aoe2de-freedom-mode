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
