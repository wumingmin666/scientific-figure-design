[CmdletBinding(SupportsShouldProcess)]
param(
    [Parameter(Mandatory = $true)][string]$ProjectRoot,
    [ValidateSet('native', 'mcp')][string]$Mode = 'native',
    [switch]$Force
)

$ErrorActionPreference = 'Stop'
$resolvedRoot = [IO.Path]::GetFullPath($ProjectRoot)
if (-not (Test-Path -LiteralPath $resolvedRoot -PathType Container)) {
    New-Item -ItemType Directory -Path $resolvedRoot | Out-Null
}
$configPath = Join-Path $resolvedRoot '.scientific-figure-adapter.json'
if ((Test-Path -LiteralPath $configPath) -and -not $Force) {
    throw "Configuration already exists: $configPath. Use -Force only after preserving the existing file."
}

$doctorPath = Join-Path $PSScriptRoot 'doctor.ps1'
$doctor = & $doctorPath | ConvertFrom-Json
$config = [ordered]@{
    schema_version = '1.0.0'
    mode = $Mode
    platform = 'windows'
    capability = $doctor.illustrator_com
    runner = '../native/windows/run-illustrator.ps1'
    engine = '../engine/main.jsx'
    initialized_at = [DateTime]::UtcNow.ToString('o')
    smoke_test = 'not_run'
}

if ($PSCmdlet.ShouldProcess($configPath, 'Write project-local adapter configuration')) {
    $config | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath $configPath -Encoding UTF8
}
$config | ConvertTo-Json -Depth 5
