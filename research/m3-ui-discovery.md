# M3 — E22: read-only UI action discovery

Target: AoE2DE Windows Steam, build 188329. Purpose: locate the original
victory UI and candidate state-transition identifiers for manual review.

## Maintainer procedure (no gameplay test)

1. Close the game. In Steam Library, right-click Age of Empires II:
   Definitive Edition > Manage > Browse local files.
2. Open PowerShell in that installation directory (type `powershell`
   in File Explorer's address bar and press Enter).
3. Run the following read-only command. It searches only JSON and XAML
   descriptors under the two known UI directories and prints relative
   filenames, without copying or changing game files.

```powershell
$root = (Get-Location).Path
$dirs = @('widgetui', 'wpfg') | Where-Object {
    Test-Path -LiteralPath (Join-Path $root $_) -PathType Container
}
if (-not $dirs) {
    Write-Output 'No UI directories found; verify the installation directory.'
} else {
    $pattern = 'return[ _-]*to[ _-]*map|back[ _-]*to[ _-]*map|continue[ _-]*play|keep[ _-]*play|resume[ _-]*game|sandbox[ _-]*mode'
    Get-ChildItem -Path $dirs -Recurse -File -Include *.json,*.xaml |
        Where-Object {
            $_.Name -match 'victory|defeat|gameover|postgame|endgame|winlose|sandbox|ingamemenu' -or
            (Select-String -LiteralPath $_.FullName -Pattern $pattern -Quiet)
        } |
        ForEach-Object { $_.FullName.Substring($root.Length).TrimStart('\') } |
        Sort-Object -Unique
}
```

4. Share only the resulting relative file names in the private project
   conversation. No original assets, directory archive, binaries,
   saves, credentials or personal paths are requested.

## Interpretation

The pattern search is deliberately heuristic. A match may be a text
label, layout element or hard-coded binding, not a callable action.
A missing match does not prove an action is absent; names and file
formats can vary across versions. Once candidates are identified,
inspect relevant descriptors privately and record only factual findings
and limited identifiers in research notes. No proprietary UI file
should be committed or redistributed.

This is an exploratory read-only command, not a tested mod or a claim
that the UI exposes a simulation-resume capability. It has not been
executed on the maintainer's Windows installation.

## E22 — Installed-build descriptor analysis (2026-12-24)

The maintainer's read-only filename search identified
`dialogendgame.json`, `dialogingamemenu.json`,
`editorbottomvictorypanel.json`, and a defeat image. The maintainer
provided the first two JSON descriptors privately for inspection. Both
parsed as valid JSON. A recursive inspection of every widget and key
found the following:

| Descriptor | Observed structure |
| --- | --- |
| `dialogendgame.json` | Collection `DialogEndGame`; return-to-map control is named `ButtonSpectate` and uses localization identifier `IDS_RETURN_TO_MAP`. The exit control is named `ButtonLeave`. Both are ordinary button definitions with layout, text and visual state properties. |
| `dialogingamemenu.json` | Collection `DialogIngameMenu`; the only explicitly declared button is `ButtonClose`. Other controls are not declared in this descriptor. |

Neither complete descriptor contains an explicit action, command,
click-handler, event binding or script reference for resuming the
simulation. The observed identifiers distinguish the return-to-map
control from an actual resume action; they do not by themselves expose
the action implementation. The hypothesis that the game binds widget
names to engine handlers is consistent with their shape and previous
runtime evidence, but the native implementation was not inspected.
Changing labels/geometry or inventing an unrecognized button name
would not constitute a resume implementation.

The files were inspected locally only. No game assets or complete
original descriptors are included in the repository.

### Final targeted cross-reference search

The earlier Windows filename search did not search descriptor contents.
To check for other exposed references, run this read-only query from
the game installation root. It outputs only relative filenames, line
numbers and matched identifiers, not full descriptor content.

```powershell
$root = (Get-Location).Path
$pattern = 'ButtonSpectate|IDS_RETURN_TO_MAP|ButtonResume|ResumeGame|ContinueGame|ContinuePlaying|SandboxMode'
Get-ChildItem -Path .\widgetui,.\wpfg -Recurse -File -Include *.json,*.xaml,*.xml |
    Select-String -Pattern $pattern -AllMatches |
    ForEach-Object {
        [PSCustomObject]@{
            File = $_.Path.Substring($root.Length).TrimStart('\')
            Line = $_.LineNumber
            Identifier = ($_.Matches.Value -join ', ')
        }
    } | Format-Table -AutoSize -Wrap
```

Only additional relevant bindings would justify a UI experiment; do
not install a cosmetic button change or request another match without
a plausible continuation mechanism. If the search only confirms the
spectator/exit paths or unrelated uses, document the limitation and
request developer guidance about a supported post-victory lifecycle
hook. This search is heuristic rather than a proof that no such
interface exists; it has not yet been run on the target build.

## E22 completion — targeted cross-reference result (2026-12-24)

The maintainer executed the targeted identifier search on the installed
Windows Steam build. The `widgetui` search returned only
spectator-related identifiers (including `ButtonSpectate`,
`ButtonSpectateGame`, and `ButtonSpectateCA`) and return-to-map
localization references. The original end-game dialog and achievements,
load-game, and other screen descriptors were among the results.
No matches for the searched resume/continue/sandbox identifiers were
visible. Some filename/line columns were truncated by the PowerShell
table, so do not infer exact contents of uninspected widgets.

The command also reported that the root-level `wpfg` directory did not
exist on this installation. This did not prevent the observed
`widgetui` results and did not modify any files. The absence is specific
to the tested directory, not proof of absence of all other UI resources.
The original command should check directory existence before scanning.

**Disposition:** No viable continuation action was found in the
examined JSONs or targeted UI cross-references. E22 is complete as a
bounded read-only investigation; the UI-based continuation route is
blocked on current evidence. This is not an exhaustive search of all
game internals and does not prove that a native capability cannot exist.
Do not ship a visual-only button or ask for more full matches for this
diagnostic.

Next gate: [developer guidance and native feasibility](m3-next-gate.md).
