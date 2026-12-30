param(
  [string]$Target = ".agents/skills",
  [string]$Skill = "",
  [switch]$Force
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
$Destination = if ([System.IO.Path]::IsPathRooted($Target)) { $Target } else { Join-Path (Get-Location) $Target }
New-Item -ItemType Directory -Force -Path $Destination | Out-Null

$count = 0
Get-ChildItem (Join-Path $RepoRoot "skills") -Directory | ForEach-Object {
  if ($Skill -and $_.Name -ne $Skill) { return }
  $source = Join-Path $_.FullName "SKILL.md"
  if (-not (Test-Path $source)) { return }
  $targetPath = Join-Path $Destination $_.Name
  if ((Test-Path $targetPath) -and -not $Force) {
    Write-Host "SKIP existing: $targetPath (use -Force to replace)"
    return
  }
  if (Test-Path $targetPath) { Remove-Item -Recurse -Force $targetPath }
  Copy-Item -Recurse $_.FullName $targetPath
  Write-Host "INSTALLED: $targetPath"
  $script:count++
}
Write-Host "Done. Installed $count skill(s) into $Destination"
