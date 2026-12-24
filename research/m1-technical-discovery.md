# M1 — Initial technical discovery report

Date: 2026-12-23 (maintainer local date)  
Status: Draft for maintainer review; documentary investigation only.  
Baseline: [73e8f9c](https://github.com/lamarques/aoe2de-freedom-mode/commit/73e8f9c58583eca28c1954782fa098efd329db07).

## Executive assessment

- FR-001 (population): promising through documented game extension mechanisms. A variable bonus to the population ceiling is a substantially better lead than changing the cost of units or providing free housing. It is not yet known whether it can be increased dynamically and reliably in ordinary random-map skirmishes for only the intended human player. A high finite cap is not proof of an unbounded product feature.
- FR-002 (beyond victory): higher risk. Public APIs expose player status, trigger effects and victory declaration, but no documented API was identified that separates normal victory recognition from simulation termination or resumes control after it. This is an evidence gap, not proof of impossibility.
- Both POCs remain independent. No language, architecture, framework, dependency or release mechanism is selected. No installed build or game test has been verified.

Evidence vocabulary: **Documented** means the cited developer or technical documentation describes a capability; **Community report** is a third-party observation, often for a different build; **Hypothesis** requires our own experiment; **Blocked** means missing prerequisite. No documentary evidence counts as an executed acceptance test.

## Repository baseline

The GitHub integration returned a public MIT-licensed repository, default branch `main`, initially only that branch, two commits, no open issues or pull requests, and the reference commit at HEAD. The complete tree (not truncated) contained only `.gitignore`, LICENSE, README, CONTRIBUTING, five documents in docs, and the research and tests READMEs. All were read, including the handoff. No implementation or test evidence exists. The C++-oriented gitignore is a template, not an architecture decision. This report preserves the existing FR-001..FR-007, T01..T09 and the proposed/open ADRs.

## Supported extension surfaces

| Surface | What is documented | Limits to investigate |
| --- | --- | --- |
| Scenario editor + triggers | Developer updates describe conditions, effects and trigger calls to XS [S1, S2, S5]. Community editor guide describes player-level pop-limit setting capped at 500 [S7]. | Scope is a custom scenario. Success there is a diagnostic, not proof for standard skirmishes. |
| XS | Developer reference covers reading/writing player attributes, effect amounts, chat output, player status and game time [S2]. Updates add data-driven calls, game-turn inspection and additional trigger-like functions [S3, S5]. | Availability is build/context dependent. A callback during normal simulation does not imply one after victory; do not modify synchronized state using the local-player ID. |
| Data mod | Developer documents game mod management, data mod text/effect behavior, and technology-to-XS dispatch using resource 33 and Effects.xs [S3, S4, S8]. | Candidate for ordinary skirmish, but data selection, startup, per-player scope, conflicts, housing and hard caps need testing. A derived DAT is generated locally from the user's existing game data; do not commit or distribute it. |
| Random map script (RMS) | Developer XS reference describes random-map effect amounts [S2]; community guide documents including XS in a custom RMS [S6]. Community reports population resource changes in custom RMS [S12]. | Requires a custom map script; cannot establish arbitrary vanilla map compatibility. Check exact constants in the installed build. Do not copy the game's map scripts. |
| AI scripts | Community XS guide describes script execution in AI context [S6]. | Changes AI integration and may not cover human players; not a preferred avenue under FR-004. |
| UI files/mods | Official mod management exists [S8]. | No public evidence found of a supported victory dialog extension that also changes simulation state. UI text/button visibility alone is insufficient. |
| Native/executable integration | No supported game extension API for this purpose was identified in this review. | Deferred under ADR-003: legal, compatibility, stability and safety gate before any such work. No binary patching, injection, reverse engineering or security bypass is planned. If supported surfaces are insufficient, request an official extension/API or report the feature blocked. |

The initial reference for XS predates several newer releases: update 153015 added data-effect calls using resource 33; 177723 adds `xsDeclareVictory(int playerId, bool victory = true)`, player attribute-name lookup, player-local ID and other functions; 185872 documents fixes to XS saved state, immediately running rules and Effects.xs startup [S3, S5, S9]. Do not assume every release has them. Consult the installed game's `resources\_common\xs\Constants.xs` and other shipped documentation locally (do not redistribute them). The 177723 developer note explicitly cautions that `xsGetLocalPlayerId()` is suitable for display/chat, not simulation state writes. Use an explicit known player slot in isolated offline experiments; investigate an appropriate human-player selection method before supporting arbitrary matches.

## FR-001 — Population

Separate three concepts:

1. Population currently occupied by units, including civ-specific population rules.
2. Available headroom provided by houses and other eligible buildings.
3. Configured per-player ceiling and permitted additional cap.

The community UGC resource reference identifies resource 4 as free population space, not the ceiling; resource 32 is Bonus Population Cap, with the Goths' +10 as an example [S6a]. Confirm their exact names, IDs and semantics on the target build. Preserve existing civilization bonuses and normal housing by default pending maintainer approval. Adding to an existing bonus differs from replacing it.

### Alternatives (ordered for investigation, not selected architecture)

| Candidate | Supporting evidence | Assessment |
| --- | --- | --- |
| P-A. Scenario trigger Modify Resource -> Bonus Population Cap (32) | Community examples in 2021 and 2025 [S11, S12]; editor supports player cap. | Lowest-cost isolation of semantics. Test +50 and +100 to a 500 ceiling, with actual production, not just display or units placed in editor. |
| P-B. XS attribute write or effect amount call | Developer documents attribute access and effect amounts [S2]; resource semantics from [S6a]. | Test one-time addition, then bounded incremental increases; preserve existing bonus, housing and AI. Compare direct write and supported effect path. |
| P-C. Data mod technology effect with resource 32; optionally resource 33 + Effects.xs | Developer added data-to-XS bridge [S3]; 2020 report describes resource-32 effect working in scenario but not standard game on build 40874 [S10]. | Priority for normal skirmishes after P-A/B. Validate build-specific behavior; startup must be automatic and idempotent, without changing existing tech costs/effects. No entire game DAT in Git. |
| P-D. Custom RMS | Community report [S12] and XS reference [S2, S6]. | Useful diagnostic for game-generated maps, but scope/compatibility differs from original maps. Not a full solution by itself. |
| P-E. Built-in `my cpu can handle it` cheat | Official support and release notes [S13, S14]. | Optional positive control only, offline disposable match. Sources differ: historical notes specify a cap of 1,000, support describes an increase by 1,000. Measure actual behavior, repeatability, player scope and achievement impact rather than assuming. Not the product: may affect all players, fixed/limited effect and cheat mode. |
| P-F. Zero population-cost units, oversized houses, repeated fake resource grants | Alternative hypothesis. | Reject as default: changes rules, population accounting or housing economy; can break AI and meaningful population display. |

**Risks:** UI display may exceed 500 while queue creation is still blocked; cap may be clamped or reset by lobby, age-up, civilization technology, save/load or recalculation; grants may affect AI or existing civ bonuses; multiple initialization paths may repeatedly apply a bonus; numeric ranges, CPU simulation time, pathfinding, memory and stability may impose finite limits. Do not push extreme numeric values to infer infinity.

**M2 gate:** reproducible ordinary offline skirmish with actual normal training beyond measured vanilla ceiling, without cost/time/stat changes, preserved housing behavior if approved, human-only unless approved otherwise, original victory behavior and normal baseline when disabled. A scenario-only result, display change or fixed 1,000-cap observation is partial. For a no-fixed-product-cap design, prove bounded increments can repeat across multiple thresholds until technical limits, with safety handling and an explicit statement of observed limits.

## FR-002 — Genuine post-victory continuation

Distinguish opponent defeat, winner registration, victory presentation, simulation tick progression, command acceptance and session exit. This is a conceptual test model, not a claim about the game's internal state machine.

The developer's `xsGetPlayerInGame` can observe that a player is no longer active (including defeat, resignation or disconnect). It does not independently prove victory or continued gameplay. The documented `xsGetVictoryPlayer` concerns specific alternative victory conditions (e.g. relics and wonders), not a documented general conquest completion event [S2]. Update 177723 exposes `xsDeclareVictory`; it is a trigger analogue, not documented as a pause/resume or continuation hook [S5]. Using it to force victory is only useful in a separate diagnostic and cannot satisfy FR-002.

| Candidate | Supporting evidence | Assessment |
| --- | --- | --- |
| V-A. Vanilla post-victory UI | Community discussions request active play after winning [S15, S16]. | Establish current baseline: return-to-map/spectator ability versus actual movement, production and construction; do not infer from labels. |
| V-B. Scenario trigger + read-only XS observer | Documented player-status and game-time APIs [S2]. | Determine whether a periodic observer runs after last opponent defeat and normal victory acknowledgement. No changes to victory rules. Even a running observer is insufficient if gameplay commands fail. |
| V-C. Data mod / Effects.xs observability | Supported data-driven XS bridge [S3, S9]. | Test transfer to a normal random-map skirmish only after scenario evidence. Still no documented continuation operation. |
| V-D. Scenario-specific free play | Community reports a DLC scenario deferring formal completion until research is selected [S16]. | Interesting experience-design precedent, but not our product: delays actual victory. Fake/delayed victory, dummy opponents, AI resignation prevention, map recreation and loading a pre-victory save fail FR-002. |
| V-E. UI-only change | Official mod distribution supports visual changes [S8]. | Cannot establish restored simulation or control. No UI implementation unless a legitimate continuation mechanism exists. |
| V-F. Official extension or developer request | No public supported API identified for this transition. | Seek clarification from Age support/modding community if V-A..C show that simulation stops; document negative results. Do not silently downgrade requirement. |

**M3 gate:** all genuine opponents defeated by normal rules, original victory acknowledged, player chooses continue, and the *same* session visibly advances game time and accepts move, gather, build, train, explore and attack/destroy orders. It must retain existing state (resources, buildings, units, exploration); choosing end must exit normally. Test separately when the final enemy resigns with buildings remaining and when defeated through normal conquest. Capture original result/statistics and separately investigate save/load; none guaranteed. No fake victory or artificial opponent.

## Third-party projects and licensing review

Checked public repositories and documentation on 2026-12-23. Research use only; no code or dependency added.

| Project | Evidence and utility | License status / policy |
| --- | --- | --- |
| [AoE2ScenarioParser](https://github.com/KSneijders/AoE2ScenarioParser) | Python scenario editor/parser with trigger, player, option and XS managers; version support described as scenario formats 1.36–1.59 in current docs [S17]. | **Conflicting metadata:** README and pyproject say MIT, but GitHub metadata and default-branch LICENSE returned GPL-3.0 at HEAD 130823ddb471e42a4d868e1278a8d4be13e557ba. Treat as unresolved; no import/copy/dependency until clarified for a pinned revision/release. Can study public docs and use the game editor instead. [S18] |
| [genieutils-py](https://github.com/SiegeEngineers/genieutils-py) | Read/write AoE2DE DAT files; potential local generator or inspection tool. README describes GV_C20/FileVersion 7.7+ support [S19]. | GitHub identifies LGPL-3.0. Do not vendor or relicense; evaluate distribution and obligations if selected. |
| [GenieDatParser](https://github.com/Divy1211/GenieDatParser) | Alternative Python DAT parser; upstream describes support for several Genie games including DE [S20]. | GPL-3.0. Reference/external research tool only pending license and integration review. Do not copy GPL code into an MIT-only project. |
| [AoE2DE UGC Guide](https://ugc.aoe2.rocks/) | Community reference for resource IDs, editor and XS contexts. | Reference and citation only; check licensing before reproducing content. |
| [Nexus Mods lead #56](https://www.nexusmods.com/ageofempires2definitiveedition/mods/56) | Existing population-mod lead from baseline research README. | Page inaccessible via research tools; functionality, build and license unverified. Do not install, copy or redistribute on this evidence. |

MIT applies only to original Freedom Mode materials. No third-party dependency is approved. A locally generated or modified proprietary DAT is still game-derived data: exclude it, game binaries, extracted data, saves, and assets from the repository/distribution. Share original scripts, instructions and sanitized evidence instead.

## Policy / distribution boundary

The official mod manager supports installation, activation/deactivation and priority [S8, S21]. The game Steam EULA link currently displays the World's Edge Code of Conduct [S22], which refers to Xbox Community Standards. Steam Subscriber Agreement section 2.G has restrictions on modification and reverse engineering subject to applicable permissions/law [S23]. Xbox Game Content Usage Rules describe a separate non-commercial content license with conditions [S24]; do not interpret this as blanket permission for runtime modifications or proprietary-file redistribution. Validate applicable terms for the chosen method and intended release channel before distribution; if unclear, obtain clarification. Offline play alone is not permission. No multiplayer advantages, access-control evasion or anti-cheat circumvention.

The developer historically documented automatic deactivation of unofficial mods after updates [S25]; re-check behavior on the installed build. Treat every update as a potential compatibility break. Test only reversible local mods with backups and a clean vanilla control.

## Open questions and next decision

1. Obtain exact game build, Steam BuildID and current branch from maintainer (E00); build is not inferred from release notes.
2. Confirm proposed housing-preserving, human-only behavior; no change to requirements until maintainer decision.
3. Run unmodified controls and separate diagnostic experiments in [M1 experimental protocol](../tests/m1-experiment-plan.md).
4. If population is promising, propose independent M2 POC and ADR with evidence. If victory continuation is unavailable through supported interfaces, mark M3 blocked rather than misrepresenting free play.
5. Resolve third-party licenses and applicable permissions before any dependency or distribution decision.

M1 remains in progress: its exit requires the installed build and maintainer-reviewed findings. M2/M3 are not complete.

## Source register

Developer/official references:

- S1: [Update 42848 — scenario XS introduction](https://staging.ageofempires.com/news/aoe2de-update-42848/)
- S2: [Forgotten Empires — XS scripting reference](https://www.forgottenempires.net/age-of-empires-ii-definitive-edition/xs-scripting-in-age-of-empires-ii-definitive-edition)
- S3: [Update 153015 — effects and XS](https://www.ageofempires.com/news/age-of-empires-ii-definitive-edition-update-153015/)
- S4: [Update 61321 — data mod and technology effects](https://www.ageofempires.com/news/age-of-empires-ii-definitive-edition-update-61321/)
- S5: [Update 177723 — XS functions and local-player warning](https://www.ageofempires.com/news/age-of-empires-ii-definitive-edition-update-177723/)
- S8: [Official scenario/mod download and installation](https://support.ageofempires.com/hc/en-us/articles/360050397471-Scenario-Mods-Download-and-Installation-Instructions)
- S9: [Update 185872 — XS fixes](https://www.ageofempires.com/news/age-of-empires-ii-definitive-edition-update-185872/)
- S13: [Official cheat-code reference](https://support.ageofempires.com/hc/en-us/articles/24726304415892-Cheat-codes-for-Age-of-Empires-II-Definitive-Edition)
- S14: [Update 58259 — population cheat and victory rule fixes](https://www.ageofempires.com/news/aoe-ii-de-update-58259/)
- S21: [Official mod enable/disable instructions](https://support.ageofempires.com/hc/en-us/articles/360047762971-How-do-I-enable-or-disable-a-mod)
- S22: [AoE2DE Steam EULA link / Code of Conduct](https://store.steampowered.com/eula/813780_eula_0)
- S23: [Steam Subscriber Agreement](https://store.steampowered.com/subscriber_agreement/)
- S24: [Xbox Game Content Usage Rules](https://www.xbox.com/en-US/developers/rules)
- S25: [Update 44725 — mod compatibility deactivation](https://www.ageofempires.com/news/aoeiide-update-44725/)
- S26: [Official build-number identification](https://support.ageofempires.com/hc/en-us/articles/4407647952148-Cannot-Match-with-Friends-Receive-Mod-Error-C04T00R16X-01-506172740681)
- S27: [Official PUP branch instructions](https://support.ageofempires.com/hc/en-us/articles/360057040552-Public-Update-Preview-Age-II-DE)

Community and upstream project references (not developer guarantees):

- S6: [UGC programmer XS reference](https://ugc.aoe2.rocks/general/xs/programmer/)
- S6a: [UGC resource reference](https://ugc.aoe2.rocks/general/resources/resources/)
- S7: [UGC scenario editor guide](https://ugc.aoe2.rocks/scenarios/)
- S10: [Standard-game population report, build 40874](https://forums.ageofempires.com/t/pop-limit-over-500-doesnt-work-in-standard-games/102782)
- S11: [Community trigger resource example, 2021](https://forums.ageofempires.com/t/is-there-a-way-to-change-pop-cap-with-a-trigger-mid-game/113920)
- S12: [Community scenario and RMS population discussion, 2025](https://forums.ageofempires.com/t/playing-with-more-population-mods/281248)
- S15: [Steam community continuation discussion](https://steamcommunity.com/app/813780/discussions/0/6490302633989629198/)
- S16: [Community discussion of scenario free play](https://forums.ageofempires.com/t/please-add-free-play/251462)
- S17: [AoE2ScenarioParser documentation](https://ksneijders.github.io/AoE2ScenarioParser/)
- S18: [AoE2ScenarioParser LICENSE pinned to observed HEAD](https://github.com/KSneijders/AoE2ScenarioParser/blob/130823ddb471e42a4d868e1278a8d4be13e557ba/LICENSE), [README at same revision](https://github.com/KSneijders/AoE2ScenarioParser/blob/130823ddb471e42a4d868e1278a8d4be13e557ba/README.md)
- S19: [genieutils-py repository and license](https://github.com/SiegeEngineers/genieutils-py)
- S20: [GenieDatParser repository and license](https://github.com/Divy1211/GenieDatParser)
