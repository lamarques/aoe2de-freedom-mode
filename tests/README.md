# Manual acceptance test plan

All cases are planned, not executed. Use offline single-player skirmishes on a recorded Steam/Windows game build, with a reproducible map and baseline match. Keep backups.

| ID | Case | Expected result |
| --- | --- | --- |
| T01 | Both features disabled | Vanilla population and victory behavior. |
| T02 | Population enabled, victory disabled | Produce units beyond the original cap; normal victory termination. |
| T03 | Victory enabled, population disabled | Normal population rules; genuine victory permits continued play. |
| T04 | Both enabled | Both features work without unrelated rule changes. |
| T05 | Post-victory actions | Same map and state; units move, build and destroy remaining structures. |
| T06 | End match after victory | Session exits normally. |
| T07 | Population stress | Record achieved population, performance and stability; no claim of infinite capacity. |
| T08 | Save/load after victory | Discovery: record whether state restores and remains playable. |
| T09 | Uninstall/disable | Original behavior restored; installation and user saves intact. |

For each execution record game build, mod revision, setup, steps, expected/actual behavior, evidence and pass/fail/blocked. Do not mark a case passed without actual execution.

## Discovery experiments

See [M1 reproducible experiment plan](m1-experiment-plan.md) for environment identification, vanilla controls, and independent population/victory diagnostic experiments. These are proposed discovery cases; no test has been executed and existing acceptance criteria are unchanged.
