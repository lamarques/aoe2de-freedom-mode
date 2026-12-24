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
