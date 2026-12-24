# Changelog

## 1.0.0 — 2026-12-24

First population-only edition.

- Adds 10,000 to the initialized population-cap resource for player slot 1, retaining the v0.0.3 engine effect and guard.
- Local Windows Steam installer, uninstaller and status launchers at the repository root.
- Preserves the earlier prototype folders and never modifies the original game files.
- MIT-licensed source only; no proprietary assets included.
- Evidence: v0.0.2 reached 525/525 on game build 188329; v0.0.3 reported a 25 → 10,025 immediate cap readback. Thirteen synthetic installer tests passed for v1.0.0. The release version itself has not been run in the game; save/load, high-population performance, other builds and all civilization variations remain unverified.
- Offline single-player, human player 1 only. The mod does not include post-victory continuation.

## 0.0.3 — 2026-12-24 (prototype)

Increased the bounded increment to 10,000 and fixed the reapplication threshold; observed 10,025 readback from a 25 cap.

## 0.0.2 — 2026-12-24 (prototype)

Used the engine resource-effect path; observed 525/525 in actual play.

## 0.0.1 — 2026-12-23 (prototype)

Initial installer and direct XS resource write; did not exceed 500 in the first game test.
