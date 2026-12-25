# M3 — Next decision gate: supported post-victory lifecycle access

Date: 2026-12-24. Target: Windows Steam, build 188329.
Status: blocked pending a supported mechanism; not abandoned.

## Result of supported-path investigations

- XS/Data Mod: a read-only observer initialized and produced recurring
  heartbeats during an actual match. Legitimate victory and
  return-to-map occurred; subsequent unit movement failed. No new
  post-victory observer messages were visible. The underlying scheduler
  and clock state are not established. No documented resume API found.
- WidgetUI: targeted end-game/menu descriptor inspection and identifier
  cross-reference revealed spectator controls, not a documented
  simulation-resume action. Root-level `wpfg` was absent on this
  installation. See E22 for limits.
- Official modding guidance supports ordinary content mods. No
  supported native lifecycle extension/interface was identified in
  the consulted documentation. Lack of public evidence is not proof
  of impossibility.

## Architectural decision gate

The desired separation is between genuine match outcome, continuation
of simulation, and termination of the session. This is a conceptual
requirement, not a description of the game's implementation.

1. Seek clarification from developers/community about an officially
   supported lifecycle callback or function that preserves the outcome
   and restores live local-player commands in the same match.
2. If it exists, design a minimal, reversible offline-only POC for
   the exact build and validate move/build/train plus genuine victory.
3. If no supported interface exists, document that dependency. Assess
   native integration only as a separate proposal under ADR-003, with
   applicable permissions and compatibility/security risks evaluated
   before any executable or process work. Do not infer permission from
   offline-only intent. No bypass, injection, binary patch, or native
   component is included or authorized by this document.
4. Do not substitute a dummy opponent, fake/delayed victory,
   pre-victory save or new scenario for FR-002. Any such different
   product scope would require a separate explicit decision.

This is a research-only gate; no further maintainer test is required
until a plausible method is identified. Preserve Population v1.0.0.

## Draft question for developer guidance (not submitted)

**Subject: Supported modding API for continuing an offline skirmish after genuine victory?**

We are developing AoE2DE Freedom Mode, a free open-source mod for
offline single-player games. On Windows Steam build 188329, the game
recognizes a normal conquest victory and lets us return to the same
map, but unit commands no longer cause movement.

Our read-only XS observer ran before the victory, and WidgetUI
inspection identifies the existing return-to-map control as a
spectator control. We have not found a documented mechanism to resume
the simulation.

Is there a supported XS function, UI action, game-mode setting or
extension point that allows the winner to continue controlling and
building in the same offline session after the genuine victory
result has been recorded? If not, could an opt-in continue-playing
option or a modding lifecycle callback be considered?

We are intentionally not changing opponent resignation or victory
recognition, accessing online matches, or requesting any security
bypass. Thank you for clarifying the supported scope.

## References

- [Official mod installation guidance](https://support.ageofempires.com/hc/en-us/articles/360050397471-Scenario-Mods-Download-and-Installation-Instructions)
- [Official feedback route](https://support.ageofempires.com/hc/en-us/articles/360048249511-What-is-the-best-way-for-me-to-provide-feedback-to-the-Age-of-Empires-team)
- [Official forum](https://forums.ageofempires.com/)
- [Steam listing's linked code of conduct](https://store.steampowered.com/eula/813780_eula_0)
- [Age of Empires Code of Conduct](https://www.ageofempires.com/code-of-conduct/)

The consulted code of conduct addresses fair play and game tampering
in the context of undermining matches; it is not a grant of permission
for offline native integration. No legal conclusion about general
reverse-engineering rights is made here.

## Additional negative result

Maintainer tried the proposed built-in offline player-switch/retake-control hotkey check after victory and reported no success. Exact intermediate behavior is unreported. See the [hotkey evidence](m3-victory-lifecycle.md#native-hotkey-check--no-continuation-2026-12-24). No further gameplay retesting without a viable mechanism.
