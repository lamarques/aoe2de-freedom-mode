# Freedom Mode — Victory Observer v0.0.1

**Diagnostic only.** This is not a post-victory continuation mod yet.
It runs an original read-only XS rule inside a locally built Data Mod
and reports whether the game still schedules XS rules and advances
simulation time around legitimate victory. It does not alter the
population cap, AI behavior, player state, victory conditions, combat,
or orders. No fake victory, dummy opponents, or deferred victory.

## Install (Windows Steam; offline only)

1. Close AoE2DE, extract the observer branch ZIP and ensure Python
   3.9+ is installed.
2. Double-click `poc/victory/install.cmd`. Select the actual numeric
   game profile and Steam game folder, then confirm the installation.
3. Start the game offline. Disable the population mod and all other
   mods for this isolated experiment. Select **Freedom Mode - Victory
   Observer v0.0.1** in the Data Mod picker of a new standard match.
4. Configure **exactly two players**, human P1 and genuine enemy AI P2,
   different teams, conquest victory, small land map, easy AI. High
   starting resources and later starting age are permitted to reduce
   test time; record settings. Do not enable cheats or prevent
   resignation.
5. At match start and during play, verify `FMV v0.0.1: observer started`
   and periodic messages. Each sample shows rule invocations, elapsed
   simulation seconds, engine turn, and active-player status bits.
6. Keep at least one villager, one production building, and spare
   resources. Defeat the enemy normally, including a genuine AI
   resignation if it occurs.

## Evidence to capture

- Before the final outcome: the latest FMV sample and game clock.
- At victory: screenshot of the original victory dialog, including every
  offered option. Capture any FMV messages visible.
- Choose a return-to-map option if available. Capture immediately and again
  after 30–60 seconds of real time. Check whether game seconds, engine
  turn or the sample counter has advanced. Test a normal move order, a
  villager building a house, and training a unit; if enemy structures
  remain, attempt to attack one. Record what actually occurs, not merely
  whether buttons can be clicked.
- If no return-to-map option exists, record that; do not invent a
  replacement session or manipulate the result. Exit normally.
- If you encounter an XS error, no startup marker, or a crash, report the
  symptom and disable the observer. A startup marker alone does not
  establish that the scripting environment survives victory.

The diagnostic reports once at startup and roughly every 30 observer
invocations during normal play. After a player ceases to be active it
logs immediately when the transition is observed and then roughly every
five invocations, up to twelve non-both-active samples. It does not issue
any gameplay commands. The active-player bits are:

| Bits | Meaning |
| ---: | --- |
| 3 | P1 and P2 still active |
| 1 | Only P1 still active |
| 2 | Only P2 still active |
| 0 | Neither active |

These are player-status observations, **not** a victory signal.
The game may stop scheduling rules or hide chat before the observer can
report a final status. No visible final message is not proof by itself.

| Evidence | Interpretation |
| --- | --- |
| Observer and clock freeze, orders fail | Supported simulation path appears to stop at victory. |
| Sample counter advances but turn/time do not | Callbacks alone do not establish simulation continuation. |
| Turn/time advance, orders fail | Simulation may still be running, but player control is unavailable. |
| Turn/time advance and orders finish | Investigate which vanilla UI choice enabled continuation; verify all FR-002 criteria. |

## Uninstall and safety

Disable the observer in the Mods manager, choose the default Data Mod
and exit the game. Run `poc/victory/uninstall.cmd` from the extracted
branch ZIP. Only the local, owned folder
`FreedomMode-Victory-Observer-v0.0.1` is removed; if files changed, the
installer refuses automatic removal. Move only that folder outside
`mods/local` manually if necessary after exiting the game. The population
mod and original game data remain untouched.

The installer uses the previously demonstrated local Data Mod packaging
path, copying the installed DAT unchanged and appending the original
observer fragment to a local copy of Effects.xs. Never share the
generated folder or proprietary game data. The independent installer is
intentionally based on the population installer's proven code rather than
refactoring the released population implementation during discovery.

## Automated checks

```sh
python -m unittest discover -s tests -p 'test_*installer.py' -v
```

28 synthetic tests passed (13 population regression tests and 15 observer
installer/static checks). The observer's static call allowlist includes
only observation, chat, and disabling its own rule. The game runtime
and XS syntax/compiler have not been tested for this observer.
