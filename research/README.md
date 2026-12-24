# Technical discovery

## Questions

1. How do official data mods, XS scripts and scenario triggers represent population capacity, housing and player limits?
2. Is the fixed cap editable or dynamically expandable using supported mechanisms? Can the change target only the local player?
3. Can official modding mechanisms observe normal victory and keep the simulation running after every opponent is defeated?
4. Can the original victory UI expose a continuation option? What happens to match statistics and saved games?
5. What are the current modding terms and compatibility constraints for the Steam build?

## Starting references (leads, not validated findings)

- Official mod catalog: https://www.ageofempires.com/mods/
- Official forums: https://forums.ageofempires.com/
- AoE2ScenarioParser: https://github.com/KSneijders/AoE2ScenarioParser
- Existing population mod lead: https://www.nexusmods.com/ageofempires2definitiveedition/mods/56

Verify availability, documentation, license and behavior before relying on any third-party project. Do not copy third-party code without reviewing its license.

## Experiment protocol

Record game build/version, platform, mod version, match setup, baseline, hypothesis, exact reproducible steps, expected and observed results, limitations and rollback. Keep original saves and installations intact; run offline. Prefer official mechanisms and reversible changes. Do not bypass anti-cheat or security controls.

Suggested first task: obtain the installed game build and verify official modding capabilities against primary documentation. Record findings separately for both features. If a mechanism cannot meet acceptance criteria, mark it partial or infeasible instead of redefining success.

## M1 discovery (draft)

- [Initial technical discovery report](m1-technical-discovery.md)
- [Reproducible Windows experiment plan](../tests/m1-experiment-plan.md)

Documentary findings only. The installed build and experimental results remain pending.
