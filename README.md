# AoE2DE Freedom Mode

**Build without limits. Play beyond victory.**

An independent, open-source project for Age of Empires II: Definitive Edition, designed to remove two restrictions from offline single-player gameplay while preserving the original experience.

## Planned features

- **Unlimited population:** remove the fixed population ceiling, subject to engine and hardware limits.
- **Beyond victory:** after defeating all opponents and receiving victory confirmation, optionally continue controlling units, building, exploring and destroying remaining structures. End the session whenever desired.
- Independent feature toggles; disabled features must preserve vanilla behavior.

## Status

Pre-alpha / technical discovery. An [experimental population POC and local installer](poc/population/README.md) are available for maintainer testing. No game build is confirmed and neither feature is validated in the game. No public release exists. Initial target: Windows, Steam edition, offline single-player skirmishes.

## Documentation

- [Product requirements](docs/requirements.md)
- [Research plan](research/README.md)
- [Architecture and decision log](docs/architecture.md)
- [Roadmap](docs/roadmap.md)
- [Manual acceptance tests](tests/README.md)
- [Development journal](docs/development-log.md)
- [Contribution guide](CONTRIBUTING.md)
- [Project handoff](docs/handoff.md)

## Development

The implementation language, extension mechanism and packaging are not yet selected. Prefer documented game modding mechanisms; validate feasibility before introducing additional dependencies. See the research plan for the first experiments.

## License and affiliation

Original project code and documentation are licensed under the [MIT License](LICENSE). Third-party material retains its own license. Do not distribute proprietary game files. This is an unofficial fan project, not affiliated with or endorsed by Microsoft, Xbox Game Studios or World's Edge. Age of Empires is a trademark of its respective owner.

Offline single-player only. Competitive multiplayer, anti-cheat bypass and online advantage are out of scope.
