# Roadmap

No release dates or feasibility guarantees.

| Phase | Deliverable | Exit criteria |
| --- | --- | --- |
| M0 | Repository baseline | Requirements, discovery plan and acceptance criteria recorded. |
| M1 | Technical discovery | Build identified, sources verified, alternatives and limitations documented. |
| M2 | Population proof of concept | Repeatable evidence of exceeding the original fixed cap, with vanilla behavior when disabled. |
| M3 | Victory continuation proof of concept | Genuine victory followed by continued interaction with the same simulation. |
| M4 | Integration | Independent toggles, regression tests and unsupported-build handling. |
| M5 | Distribution | Reversible installation, documentation, licensing review and versioned release. |

M2 and M3 can be investigated independently. Do not claim a milestone complete without recorded evidence and maintainer review.

## Current evidence (2026-12-24)

- M1: target build identified as 188329; technical research and remaining limitations documented.
- M2: v0.0.2 reached 525/525 in an actual offline skirmish. v0.0.3 immediate readback confirmed +10,000 (25 -> 10,025). Effective production at this larger ceiling, vanilla-disable regression and save/load remain open. Do not mark M2 complete yet.
- M3: read-only Victory Observer v0.0.2 ran before a legitimate offline 1v1 victory. Native return-to-map did not resume movement. Standard XS continuation is blocked pending a supported mechanism; internal engine state remains unconfirmed. E22 descriptor inspection and targeted UI cross-reference found spectator references but no candidate resume action. M3 is blocked pending supported lifecycle access or a separately approved architecture; it is not complete.

## Population-only v1.0.0 scope

The maintainer requested a release of the +10,000 population edition. Package this edition independently from M3. Do not infer that high-population stress tests, saved games, vanilla-disable regression, or the full two-feature M4/M5 scope have been completed.
