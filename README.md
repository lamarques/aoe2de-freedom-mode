# AoE2DE Freedom Mode

**Build without limits. Play beyond victory.**

An unofficial MIT-licensed open-source mod for Age of Empires II: Definitive Edition, Windows Steam, **offline single-player only**.

## Population edition — v1.0.0

Adds **10,000 population spaces** to the configured population limit for the human in player slot 1. For example, 500 becomes a target of 10,500. Houses remain necessary; the mod does not intentionally change unit costs, civilizations, AI, resources or victory rules.

This is the first population-only edition, approved by the maintainer for recreational use. On game build 188329, the +500 prototype reached 525/525 and the +10,000 prototype reported 25 → 10,025 in the game. Actual production at 10,025, save/load and other builds have not been validated. The edition retains the tested effect, not a claim of literally unlimited units.

## Install

1. Download and extract the [release ZIP](https://github.com/lamarques/aoe2de-freedom-mode/releases).
2. Close AoE2DE. Install Python 3.9 or newer if necessary.
3. Double-click `install.cmd`. Select your Steam game and numeric profile folders if prompted. Confirm locally.
4. Start AoE2DE offline. Disable earlier prototypes and select **Freedom Mode - Population v1.0.0** in the Data Mod picker for a **new** standard single-player match (human in slot 1).
5. Check the initialization messages and keep playing normally. Build houses as needed.

To disable, choose the default Data Mod. Close the game and run `uninstall.cmd` to remove the owned local copy, or `status.cmd` to inspect installation. See the [installation and compatibility guide](poc/population/README.md) for details and safety limitations. Never upload or redistribute the generated local game-data folder.

## Roadmap

- Population expansion: first edition available; remaining validation and compatibility work tracked in the [roadmap](docs/roadmap.md).
- Beyond victory: genuinely continue the same simulation after an acknowledged victory. **Not included in v1.0.0.** See the [independent victory observer](poc/victory/README.md) and [M3 investigation](research/m3-victory-lifecycle.md) on this experimental branch.

## Documentation

- [Changelog](CHANGELOG.md)
- [Product requirements](docs/requirements.md)
- [Technical discovery](research/m1-technical-discovery.md)
- [Architecture decisions](docs/architecture.md)
- [Roadmap](docs/roadmap.md)
- [Acceptance tests](tests/README.md)
- [Development journal](docs/development-log.md)
- [Contribution guide](CONTRIBUTING.md)
- [Project handoff](docs/handoff.md)

## License and affiliation

Original code and documentation are under the [MIT License](LICENSE). The installer builds a private local Data Mod from the game already installed on your PC. No game binaries, DAT files, or other proprietary assets are distributed. This is an independent fan project, not affiliated with or endorsed by Microsoft, Xbox Game Studios or World's Edge. Age of Empires is a trademark of its respective owner.

Competitive multiplayer, anti-cheat bypass and online advantages are out of scope.
