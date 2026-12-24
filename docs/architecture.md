# Architecture and decision log

## Confirmed product constraints

- Windows / Steam / offline single-player initially.
- Two independently selectable gameplay features; minimal changes to vanilla gameplay.
- MIT license for original project materials; no proprietary game files in this repository.

## Architecture status

No implementation language, runtime integration, file format or framework has been approved. C++, XS scripting, data mods and scenario triggers are candidates to investigate, not selected architecture.

| ID | Topic | Status | Rationale |
| --- | --- | --- | --- |
| ADR-001 | Official modding mechanisms first | Proposed | Lower maintenance and installation risk; test actual capabilities. |
| ADR-002 | Independent feature boundaries | Proposed | Isolate experiments and allow vanilla behavior when disabled. |
| ADR-003 | Native runtime integration | Deferred | Assess feasibility, applicable terms and risks before considering; no bypass of security or multiplayer restrictions. |
| ADR-004 | Save/load compatibility | Open | Requires empirical validation. |

## Conceptual boundaries (not an implementation design)

- Configuration: independent feature choices.
- Population: isolate changes to the population ceiling.
- Victory continuation: distinguish normal victory recognition from session termination, if the engine allows it.
- Compatibility: record tested game builds; fail safely when unsupported.

Keep accepted ADRs with evidence, alternatives, consequences and maintainer approval. Avoid committing to a technology before proofs of concept.
