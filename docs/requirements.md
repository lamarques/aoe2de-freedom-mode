# Product requirements

Status: initial baseline, 2026-12-23.

## Purpose

Preserve the normal Age of Empires II: Definitive Edition match and allow additional recreational play. This is not a new game mode with new civilizations, enemies, economy, events or resources.

## Functional requirements

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-001 | Remove the fixed maximum population restriction for the local player; do not promise literally infinite units. | Must |
| FR-002 | After normal victory and defeat of all opponents, offer a choice to continue the same simulation or end the match. | Must |
| FR-003 | Enable or disable each feature independently. | Must |
| FR-004 | Preserve original rules, economy, units, AI, resources and victory conditions except for explicitly enabled features. | Must |
| FR-005 | Target Steam on Windows, offline single-player skirmishes first. | Must |
| FR-006 | Provide reversible, documented installation and removal without redistributing game files. | Should |
| FR-007 | Investigate saving and loading a post-victory session. | Discovery |

## Acceptance criteria

- Population: demonstrate that normal unit production can exceed the original fixed limit without changing costs, training times or unit stats. Record the tested game build, configured limit and achieved population.
- Post-victory: all opponents are genuinely defeated; normal victory is acknowledged; choosing continue retains the same map and state and enables ordinary unit orders, construction and destruction. No dummy opponent, fake victory or replacement scenario qualifies as full completion.
- Choosing end exits normally. Disabled features reproduce vanilla behavior.
- No competitive multiplayer support, anti-cheat circumvention or distribution of proprietary assets.

## Open product questions

- Should houses remain necessary, with an expandable population ceiling, or should housing constraints also be removed? Prefer retaining vanilla housing provision until decided by the maintainer.
- Should the population feature affect AI as well? Initial proposal: local player only.
- Exact behavior of victory UI, achievements, statistics and saved games must be investigated. Do not claim compatibility before testing.
