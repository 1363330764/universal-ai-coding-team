param(
  [string]$Target = ".agents/skills",
  [ValidateSet('architect','developer','tester','reviewer')][string]$Skill,
  [switch]$Force
)
$ErrorActionPreference = 'Stop'
$Root = Split-Path -Parent $PSScriptRoot
$Destination = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($Target)
if ($Destination.TrimEnd('\','/') -eq (Join-Path $Root 'skills')) { throw 'Source is target' }

function Assert-TeamPath([string]$Path) {
  $item = Get-Item -LiteralPath $Path -Force -ErrorAction SilentlyContinue
  if ($item -and ($item.Attributes -band [IO.FileAttributes]::ReparsePoint)) {
    throw "Linked target: $Path"
  }
}

function Copy-TeamResource([string]$Source, [string]$OutputPath) {
  Assert-TeamPath $OutputPath
  if ((Test-Path -LiteralPath $OutputPath) -and (-not $Force -or [IO.Directory]::Exists($OutputPath))) {
    throw "Conflict: $OutputPath"
  }
  [IO.File]::Copy($Source, $OutputPath, [bool]$Force)
}

Assert-TeamPath $Destination
foreach ($role in @('architect','developer','tester','reviewer')) {
  if ($Skill -and $role -ne $Skill) { continue }
  $out = Join-Path $Destination $role
  if ((Test-Path -LiteralPath $out) -and -not $Force) {
    Write-Output "SKIP $role"
    continue
  }
  foreach ($dir in @($out,"$out/references","$out/references/templates","$out/scripts")) {
    Assert-TeamPath $dir
    [void][IO.Directory]::CreateDirectory($dir)
  }
  Copy-TeamResource "$Root/workflows/INDEPENDENT_SESSION_COLLABORATION.md" "$out/references/PROTOCOL.md"
  Copy-TeamResource "$Root/docs/TOOLING.md" "$out/references/TOOLING.md"
  foreach ($file in (Get-ChildItem -LiteralPath "$Root/templates" -File -Filter '*_TEMPLATE.md')) {
    Copy-TeamResource $file.FullName "$out/references/templates/$($file.Name)"
  }
  Copy-TeamResource "$Root/scripts/team.py" "$out/scripts/team.py"
  Copy-TeamResource "$Root/skills/$role/SKILL.md" "$out/SKILL.md"
  Write-Output "INSTALLED $role"
}
