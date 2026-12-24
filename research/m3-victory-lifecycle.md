# M3 — Genuine victory continuation investigation

Date: 2026-12-24. Target: AoE2DE build 188329, Windows Steam offline.
Baseline: released Population v1.0.0, which remains independent.

## Required behavior

Normal conquest or opponent resignation must cause an authentic
victory, not be prevented or replaced. The player can choose to continue
in the same simulation, with resources, units, buildings and scope of
control intact, or end normally. A frozen spectator map is not full
continuation. No dummy player, fake victory, delayed victory, loading a
pre-victory save, altered AI resignation behavior, executable patch,
injection or multiplayer/security bypass meets the approved scope.

## Documented evidence

| Source | What is established | What is not established |
| --- | --- | --- |
| Forgotten Empires XS reference | `xsGetPlayerInGame` reports active status including defeat/resignation; `xsGetGameTime` measures elapsed game seconds. | Status is not an authoritative conquest-result event; no continuation API is documented. |
| Update 153015 | `xsGetTurn` exposes current simulation turn; Effects.xs integration introduced. | Availability of callbacks after legitimate victory. |
| Update 177723 | `xsDeclareVictory(int playerId, bool victory = true)` corresponds to a victory/defeat trigger effect. | It does not document a resume operation or a way to retain simulation after genuine victory. Calling it is not authorized for the normal-outcome experiment. |
| Update 185872 | Effects.xs rule startup and saved-state issues addressed. | No guarantee of behavior after game over. |
| Update 188329 | Added XS synchronization helpers and `xsUnsyncIsSandboxMode()`, a read-only test for replay/campaign sandbox context. | No documented setter to enable continued ordinary skirmish play or transition after victory. |
| Community reports | Players have requested continuation for years; some campaign free-play designs defer completion. | Neither proves a supported true post-victory skirmish mechanism. |

The M2 runtime evidence validates a local Effects.xs path on the
maintainer's build, allowing the read-only observer to be tried directly in
a normal skirmish without altering the separate population release. No
runtime continuation mechanism is currently verified. This is an evidence
gap, not a conclusion about all possible engine implementations.

## First experiment

See [Victory Observer v0.0.1](../poc/victory/README.md) for the executable
probe, setup, diagnostic sample interpretation and UI/interaction
acceptance tests. This is the E21 standard-skirmish observation path from
the existing M1 experiment plan. Run a comparable vanilla control if
needed, especially if the observer changes symptoms. The observer
samples status, simulation seconds, turn and its own invocation counter;
it does not write game state. If the game still processes callbacks but
time or command execution is frozen, that is only partial evidence.

If the observer cannot see the transition because the engine stops
scheduling rules, the next candidate is a supported scenario-local
read-only diagnostic or documented logging interface, not a speculative
mutation of victory state. If no supported continuation operation can
be identified, document the blocker and seek developer guidance; do not
claim a workaround that violates FR-002 is the requested feature.

## References

- [Developer XS scripting reference](https://www.forgottenempires.net/age-of-empires-ii-definitive-edition/xs-scripting-in-age-of-empires-ii-definitive-edition)
- [Update 153015](https://www.ageofempires.com/news/age-of-empires-ii-definitive-edition-update-153015/)
- [Update 177723](https://www.ageofempires.com/news/age-of-empires-ii-definitive-edition-update-177723/)
- [Update 185872](https://www.ageofempires.com/news/age-of-empires-ii-definitive-edition-update-185872/)
- [Update 188329](https://www.ageofempires.com/news/age-of-empires-ii-definitive-edition-update-188329/)
- [Community: continue playing after victory](https://steamcommunity.com/app/813780/discussions/0/6490302633989629198/)
- [Community: scenario free play](https://forums.ageofempires.com/t/please-add-free-play/251462)

## First run result and revised diagnostic (2026-12-24)

The maintainer observed legitimate AI resignation with structures remaining, selected return to map, and could not issue orders. No FMV messages were noticed. This confirms failure of actual continuation on that run, but not the state of the observer or proof of engine scheduling behavior. The built-in return-to-map option is not sufficient on the tested build. v0.0.2 introduces a separate startup check and short heartbeat using the previously demonstrated P1 startup guard; test initial execution before another full match. No runtime mutation is introduced.

## Observer startup verified

Maintainer screenshot evidence for v0.0.2: successful P1 initialization, two players, heartbeat 6 at 30 game seconds and 7 at 35 seconds, both players active (bits 3). This establishes ordinary scheduling and game-time readback in the real target build, not behavior after match completion. The next test uses this same match and compares the final naturally triggered victory with subsequent samples and actual command execution.
