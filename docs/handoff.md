# Project continuation

Repository: https://github.com/lamarques/aoe2de-freedom-mode

The maintainer is Rogerio Lamarques. Work with him as a technical research, architecture and development partner. Communicate in Brazilian Portuguese; maintain public documentation in English.

Start by reading the README, requirements, architecture notes, research plan, roadmap, test plan and development journal from the current default branch. Treat the repository as the source of truth and do not assume that a previous proposal was implemented.

Goal: create a free MIT-licensed unofficial mod for Age of Empires II: Definitive Edition, Steam on Windows, offline single-player. It must remove the fixed population ceiling and allow continued interaction with the same match after all opponents are defeated and normal victory is acknowledged. These features should be independently selectable; preserve all other original mechanics.

The first phase is technical discovery. Verify current official modding documentation and applicable terms, identify the installed game build with the maintainer, compare mechanisms, and create minimal reproducible experiments for each feature. Distinguish observed evidence from assumptions. A scenario that prevents actual victory is not a complete solution. Do not treat C++, DLLs or other runtime mechanisms as approved architecture. Avoid security bypass and multiplayer functionality.

Maintain requirements, decisions, research evidence and a chronological development journal. Present material decisions for maintainer approval. Use small reviewable commits and report what was actually changed, tested and blocked. The maintainer runs Windows/game tests; never claim local execution without evidence.

First deliverable: a discovery report with verified sources, candidate approaches, risks, open questions, and a practical plan for the two independent proofs of concept.

## Current continuation (2026-12-24)

The maintainer approved releasing the practical +10,000 population edition as v1.0.0. The v0.0.2 prototype reached 525/525; v0.0.3 read back 25 → 10,025. The release uses the same effect with version/packaging updates. Preserve remaining test caveats. Start the next independent effort with genuine post-victory continuation (M3); do not conflate it with simulated victory or preventing match termination. See the current release and development journal.

## M3 continuation on `poc/victory-observer` (draft PR #3)

Observer v0.0.2 initialization and five-second heartbeats were confirmed on build 188329. The maintainer then won legitimately, returned to the map, and reported no movement; the provided screenshots show no new observer messages. Standard XS continuation remains blocked; the actual internal state and callback behavior are not established. Do not request another full match for this observer. Investigate UI descriptors read-only using E22 in `research/m3-ui-discovery.md`; no executable modifications or new architecture are approved. Population v1.0.0 stays independent.

E22 initial local descriptor inspection: `ButtonSpectate` is the return-to-map control; neither of the two relevant JSONs declares a resume binding. Do not redistribute the supplied descriptors. Final targeted identifier cross-reference is in `research/m3-ui-discovery.md`; no new match is required until a plausible supported mechanism has been identified.

E22 final cross-reference confirmed only visible spectator/return-to-map identifiers; `wpfg` was missing at the installation root. No supported resume action identified. M3 is blocked, not completed. See `research/m3-next-gate.md`: seek supported developer guidance before considering any native implementation; no further maintainer match tests until a viable mechanism exists. Preserve the published population edition.

Built-in offline player-switch hotkey test (proposed Ctrl+Shift+F1 and F3 if paused after victory) reported unsuccessful overall. Do not repeat without a new mechanism. M3 remains blocked pending developer guidance or separately authorized native feasibility investigation.
