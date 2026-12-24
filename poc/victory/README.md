# Freedom Mode — Victory Observer v0.0.2

**Diagnostic only.** A read-only XS observer for offline Windows Steam
skirmishes, independently installed from Population v1.0.0.

## Why this revision?

The maintainer won a genuine match by AI resignation using v0.0.1, returned
to the map, and could not issue orders. An enemy building still stood.
No FMV messages were noticed, so the first test establishes that victory
continuation failed but not whether the XS rule actually executed or stopped.
Do not repeat a complete match until initial script loading is verified.

v0.0.2 uses the already observed-successful population mod's P1-in-game
startup pattern, independent of the reported player count. A separate
heartbeat reports its invocation count, game seconds and P1/P2 status
every five scheduled game seconds. It removes the v0.0.1 strict
two-player startup gate and engine-turn call to simplify diagnosis.
The observer contains no gameplay writes or forced victory effects.

## Test A — quick startup check only

1. Close AoE2DE, extract the branch ZIP and ensure Python 3.9+ is installed.
2. Double-click `install-victory.cmd` in the extracted root folder (not
   `install.cmd`, which installs the population edition). Select the same
   numeric Steam profile used by the population mod and the game folder.
   Verify the console prints `Installed: ...FreedomMode-Victory-Observer-v0.0.2`.
   If installation is uncertain, run `status-victory.cmd`.
3. Start AoE2DE offline. In the Mods manager, enable the installed local
   Victory Observer v0.0.2, disable v0.0.1, Population v1.0.0 and unrelated
   mods; select **Freedom Mode - Victory Observer v0.0.2** in the Data Mod
   picker for a new standard game.
4. Use human P1 vs genuine enemy AI P2, different teams, conquest victory.
   Wait 10–20 game seconds. Capture the chat messages.
5. Expected: `FMV v0.0.2: observer loaded for P1`, player count, and
   increasing `heartbeat` / `game seconds`. Report these before running
   another victory test. If no messages, report the selected Data Mod
   and the symptoms; do not spend time winning another match.

## Test B — only after Test A succeeds

Prepare at least one villager, one production building, and spare
resources. Defeat the AI by legitimate conquest/resignation, without
cheats or preventing resignation. Capture the original victory screen
and latest FMV messages. Use the built-in return-to-map option if
available. Wait 30–60 real seconds and capture the map/chat again.
Attempt to move a unit, construct a house, and train a unit; record
whether actions finish, not just whether buttons can be clicked.

The active-player bits are interpretable for the expected two-player
setup: 3 both active, 1 only P1, 2 only P2, 0 neither. If the startup
count is not 2, P2 is intentionally not sampled. These are activity
observations, not an authoritative victory notification. Game time and
heartbeat can stop independently, and the game may hide chat while the
observer still runs. Missing chat alone is not proof.

| Observation | Interpretation |
| --- | --- |
| No startup message | Script execution remains unverified. Inspect version/mod selection or use an isolated scenario diagnostic. |
| Startup message but no heartbeat | Initial rule executed; ongoing scheduling/callback or message delivery not confirmed. |
| Heartbeat/time stop and orders fail | Strong evidence of a stopped supported simulation path; not proof of internal engine behavior. |
| Heartbeat increases but time is frozen | Callbacks alone do not prove a running simulation. |
| Time increases but orders fail | Simulation may run, but local control is unavailable. |
| Time advances and orders finish | Investigate genuine victory and same-state continuation criteria. |

## Uninstall and safety

Disable this mod, choose the default Data Mod, and close the game. Run
`uninstall-victory.cmd` from the same downloaded version. Automatic
removal is restricted to the verified local folder
`FreedomMode-Victory-Observer-v0.0.2`; if files changed, remove only that
folder manually after closing the game. Previous observers, population
mods and original game data remain untouched. The installer copies the
local DAT unchanged and appends the original XS source to a local copy
of Effects.xs. Never redistribute the generated local game-data folder.

## Automated checks

```sh
python -m unittest discover -s tests -p 'test_*installer.py' -v
```

28 synthetic tests passed (13 population regressions, 15 observer
installer/static checks). The observer's static XS call allowlist covers
only observation, chat, and disabling its own startup rule. These do not
verify real XS execution or continuation.

## Runtime result — 2026-12-24

Test A passed on build 188329. During Test B, legitimate victory and return to map were observed, but units did not resume movement. No post-victory observer entries were visible; actual scheduler state remains unconfirmed. Construction/training and clock progression were not independently established. The observer is not a continuation mod. No further full-match tests are required for this revision. See [M3 research](../../research/m3-victory-lifecycle.md) for the next investigation.
