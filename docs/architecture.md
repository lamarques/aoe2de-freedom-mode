# Architecture and decision log

## Confirmed product constraints

- Windows / Steam / offline single-player initially.
- Two independently selectable gameplay features; minimal changes to vanilla gameplay.
- MIT license for original project materials; no proprietary game files in this repository.

## Architecture status

For the population edition, the maintainer accepted the bounded +10,000 increment and requested the first release. The selected implementation uses a locally generated Data Mod with an original XS fragment and standard-library Python installer. Runtime evidence is recorded in the development journal. Architecture for post-victory continuation remains undecided.

| ID | Topic | Status | Rationale |
| --- | --- | --- | --- |
| ADR-001 | Official modding mechanisms first | Proposed | Lower maintenance and installation risk; test actual capabilities. |
| ADR-002 | Independent feature boundaries | Proposed | Isolate experiments and allow vanilla behavior when disabled. |
| ADR-003 | Native runtime integration | Deferred | Assess feasibility, applicable terms and risks before considering; no bypass of security or multiplayer restrictions. |
| ADR-004 | Save/load compatibility | Open | Requires empirical validation. |
| ADR-005 | Population edition: local Data Mod and bounded XS effect | Accepted for v1.0.0 | Engine-effect path reached 525/525; 10,000-space increase read back as 10,025. Maintainer accepted the practical finite target and requested a release. No executable or proprietary assets distributed. High-load and save/load remain unverified. |

## Conceptual boundaries (not an implementation design)

- Configuration: independent feature choices.
- Population: isolate changes to the population ceiling.
- Victory continuation: distinguish normal victory recognition from session termination, if the engine allows it.
- Compatibility: record tested game builds; fail safely when unsupported.

Keep accepted ADRs with evidence, alternatives, consequences and maintainer approval. Avoid committing to a technology before proofs of concept.
