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

See [Victory Observer v0.0.2](../poc/victory/README.md) for the executable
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

## Validated observer — natural victory result (2026-12-24)

The maintainer completed the same offline 1v1 conquest experiment with
v0.0.2 verified running before victory. Screenshots show the game's
original victory dialog, with return-to-map and leave-map choices, then
the map with the opponent crossed out, remaining enemy structures, and
23 selected human units. The maintainer attempted movement and reported
no further movement. No post-victory FMV entries are visible in the
provided screenshots.

| Acceptance check | Result |
| --- | --- |
| Observer initialization and periodic execution before victory | Passed (runtime evidence) |
| Legitimate victory and defeated opponent | Passed (runtime evidence) |
| Return to the same map | Passed (runtime evidence) |
| Movement after returning to the map | Failed (maintainer observation) |
| Post-victory XS callbacks and game-clock progression | Not established; no visible new entries, chat may be hidden |
| Construction/training after victory | Not established |
| FR-002 genuine continuation | Not met |

The observer was intentionally read-only; it did not attempt a resume.
This demonstrates that the built-in return-to-map operation does not
provide active gameplay on the tested build, even with the observer
running before victory. It does not identify the exact internal state
transition, prove that the XS scheduler stops, or prove all possible
implementation paths impossible. Do not repeat a full match with
v0.0.2. Standard XS continuation remains blocked pending a supported
mechanism. The Population v1.0.0 release remains unchanged.

## Next investigation — UI action discovery (read-only)

The public WidgetUI guidance documents configurable UI collections and
layout, not a general simulation-resume API. Inspect the installed
build's UI descriptors (`widgetui` and, if present, `wpfg`) to discover
whether the standard victory/return-to-map dialog exposes actions or
bindings related to play state. Build 188329 also documents
`xsUnsyncIsSandboxMode()` as a query for replay/campaign context only;
there is no documented switch for normal skirmishes. The presence of
a sandbox identifier alone would not demonstrate gameplay continuation.

- [Siege Engineers WidgetUI tutorial](https://github.com/SiegeEngineers/widgetui-docs/wiki/Tutorial-and-Basics)
- [WidgetUI JSON modding discussion](https://forums.ageofempires.com/t/widgetui-json-modding-support/65172)
- [Developer update 188329](https://www.ageofempires.com/news/age-of-empires-ii-definitive-edition-update-188329/)
- [Official replay/save guidance](https://support.ageofempires.com/hc/en-us/articles/9897722830100-Age-II-DE-Replays-on-PC)
- [Community discussion of replay-to-save limitation](https://forums.ageofempires.com/t/unable-to-save-a-recorded-game-as-a-playable-file-and-then-play-from-it/64265)

E22 (new read-only discovery step): run the filename/identifier
inventory in [UI discovery instructions](m3-ui-discovery.md). No new
match, mod installation, game executable inspection, patching or
process access required. Only inspect relevant local descriptors and
keep proprietary UI files outside GitHub. If a documented continuation
action exists, plan a minimal offline experiment that preserves genuine
victory. If descriptors only define appearance or delegate to fixed
engine actions, record the limitation rather than equating a UI change
with an engine-state change. Mere existence of action names is not
evidence they can be invoked safely or after victory.

Reopening saves, recreating a scenario from a recording, preventing
resignation, and delayed or simulated victory do not satisfy the
same-session acceptance criterion. Native integration is deferred under
ADR-003; no anti-cheat work, executable alterations or security bypass
are authorized. If the supported UI and XS paths prove insufficient,
seek developer documentation/support before proposing a new architecture.

## E22 initial result — spectator control, no explicit resume binding

Maintainer-provided local JSON inspection established that the return-to-map button is named `ButtonSpectate`, not a resume operation. Both victory and in-game-menu descriptors contain layout/visual state definitions but no explicit lifecycle action bindings; native handler ownership is an inference, not proven. See [E22 findings and final targeted cross-reference](m3-ui-discovery.md). No proprietary files are redistributed. No new playable code or repeat match is justified until a supported engine action is identified.

## E22 final cross-reference and disposition

Targeted installed-build WidgetUI search shows spectator and return-to-map references only; no visible resume/continue/sandbox identifiers. Root-level `wpfg` does not exist on the tested installation (the command reported an error for that path). Search results do not prove absence of every possible internal interface. Supported XS and examined UI routes are blocked on current evidence; FR-002 is still unmet. [Next gate: developer guidance and native feasibility](m3-next-gate.md). No additional match or modification is warranted until a plausible supported mechanism exists.

## Native hotkey check — no continuation (2026-12-24)

The maintainer reported that the attempted built-in player-switch/pause
hotkey procedure after victory did not work. The proposed procedure was
to enable cheats in a new offline game, win normally, return to map,
try Ctrl+Shift+F1 (P1), F3 if paused, and issue a movement order.
The user reported a negative overall result; exact intermediate
responses, cheat settings, clock progression, or perspective changes
were not separately reported. Do not infer those details.

Developer update 35584 introduced the single-player view-switch
hotkey and documents that using it prevents achievement progression.
A 2020 community report also describes player perspective switching
without restored control after defeat. Neither is proof of the
current victory-state implementation. The new negative result adds
evidence against relying on those built-in controls for FR-002.

- [Update 35584](https://www.ageofempires.com/news/aoe2de-update-35584/)
- [Historical defeat/perspective report](https://forums.ageofempires.com/t/switching-through-player-civ-points-of-view-in-singleplayer-feature/81515)

No repeat match or hotkey experiment is needed at this stage. Keep
the research gate open; do not claim a native extension is possible
or approved until its scope, permissions and mechanism are established.
