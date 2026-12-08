[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'
$result = [ordered]@{
    platform = 'windows'
    illustrator_com = 'unavailable'
    illustrator_prog_id = $null
    powershell = $PSVersionTable.PSVersion.ToString()
    python = $null
    notes = @()
}

foreach ($progId in @('Illustrator.Application')) {
    try {
        $type = [Type]::GetTypeFromProgID($progId, $false)
        if ($null -ne $type) {
            $result.illustrator_com = 'detected'
            $result.illustrator_prog_id = $progId
            break
        }
    } catch {
        $result.notes += "COM discovery error: $($_.Exception.Message)"
    }
}

try {
    $pythonCmd = Get-Command python -ErrorAction Stop
    $result.python = $pythonCmd.Source
} catch {
    $result.notes += 'Python not found on PATH; native COM execution does not require Python.'
}

$result.notes += 'Read-only discovery only. Illustrator was not launched and no smoke test was run.'
$result | ConvertTo-Json -Depth 5
