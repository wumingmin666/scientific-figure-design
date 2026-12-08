[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][string]$SpecPath,
    [Parameter(Mandatory = $true)][string]$OutputPath,
    [string]$EnginePath = (Join-Path $PSScriptRoot '..\..\engine\main.jsx'),
    [string]$ProjectRoot,
    [string]$LogPath,
    [switch]$AllowOverwrite
)

$ErrorActionPreference = 'Stop'
function Escape-JsxString([string]$value) {
    return $value.Replace('\', '\\').Replace('"', '\"').Replace("`r", '').Replace("`n", '\n')
}

$spec = [IO.Path]::GetFullPath($SpecPath)
$output = [IO.Path]::GetFullPath($OutputPath)
$engine = [IO.Path]::GetFullPath($EnginePath)
if (-not (Test-Path -LiteralPath $spec -PathType Leaf)) { throw "Spec file not found: $spec" }
if (-not (Test-Path -LiteralPath $engine -PathType Leaf)) { throw "JSX engine not found: $engine" }
if ([IO.Path]::GetExtension($spec).ToLowerInvariant() -ne '.json') { throw 'SpecPath must end in .json' }
if ([IO.Path]::GetExtension($output).ToLowerInvariant() -ne '.ai') { throw 'OutputPath must end in .ai' }
if ((Test-Path -LiteralPath $output) -and -not $AllowOverwrite) { throw "Refusing to overwrite: $output" }
$parent = Split-Path -Parent $output
if (-not (Test-Path -LiteralPath $parent)) { New-Item -ItemType Directory -Path $parent | Out-Null }

$engineSource = Get-Content -LiteralPath $engine -Raw
$bootstrap = 'var SFD_SPEC_PATH="' + (Escape-JsxString $spec) + '";' +
             'var SFD_OUTPUT_PATH="' + (Escape-JsxString $output) + '";' +
             $(if ($ProjectRoot) { 'var SFD_PROJECT_ROOT="' + (Escape-JsxString ([IO.Path]::GetFullPath($ProjectRoot))) + '";' } else { '' }) +
             'var SFD_ALLOW_OVERWRITE=' + $(if ($AllowOverwrite) { 'true;' } else { 'false;' }) +
             $engineSource

$started = [DateTime]::UtcNow
try {
    $illustrator = New-Object -ComObject Illustrator.Application
    $raw = $illustrator.DoJavaScript($bootstrap)
    if (-not (Test-Path -LiteralPath $output -PathType Leaf)) { throw "Illustrator returned without creating output: $output" }
    $result = [ordered]@{status='smoke_tested'; transport='windows_com'; output=$output; engine_result=$raw; started_at=$started.ToString('o'); finished_at=[DateTime]::UtcNow.ToString('o')}
} catch {
    $result = [ordered]@{status='failed'; transport='windows_com'; output=$output; error=$_.Exception.Message; started_at=$started.ToString('o'); finished_at=[DateTime]::UtcNow.ToString('o')}
    if ($LogPath) { $result | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $LogPath -Encoding UTF8 }
    $result | ConvertTo-Json -Depth 8
    exit 1
}
if ($LogPath) { $result | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $LogPath -Encoding UTF8 }
$result | ConvertTo-Json -Depth 8
