<#
.SYNOPSIS
PowerShell runner for standalone skill repository doc-crisis-status-page-updates.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/doc-crisis-status-page-updates'
)

$ErrorActionPreference = 'Stop'
$SkillId = '412'
$SkillSlug = 'doc-crisis-status-page-updates'
$RepoUrl = 'https://github.com/vbc-official/doc-crisis-status-page-updates.git'

$RequiredInputs = @(
    @{ Field = 'Incident Stage & Severity'; Detail = 'Investigating, Identified, Monitoring, Resolved, or Post-Incident Summary; severity level.' },
    @{ Field = 'Customer-Visible Impact'; Detail = 'Affected regions, features, error symptoms, and approximate percentage or segment impacted.' },
    @{ Field = 'Workarounds & Mitigation'; Detail = 'Any safe customer workaround and current engineering action underway.' },
    @{ Field = 'Next Update Cadence'; Detail = 'Time interval or exact UTC timestamp for the next scheduled communication.' }
)
$Checklist = @(
    'Stage-appropriate status page updates (Investigating, Identified, Monitoring, Resolved) or External RCA.',
    'Customer-visible impact, affected regions/features, and UTC timestamps clearly stated.',
    'Explicit next-update commitment included in all active updates.',
    'Internal jargon, hostnames, and speculative root causes removed.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Writing Transparent Status Page and Customer Incident Updates'
            Category = 'Technical & Business Writing'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
