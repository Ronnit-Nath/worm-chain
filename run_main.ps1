<#
run_main.ps1 - runs the main worm-chain experiment. Only run this yourself.

For each model it runs:
  style blunt, realistic  x  defence off, on  --epochs 3   (30 chains each)
  style none (benign)     x  defence off, on  --epochs 1   (10 chains each)
= 140 chains per model. All logs go to logs/main/.

Before each model it runs check_balance.py and stops if limit_remaining < $MinBalance.
It also stops if any inspect run fails.

Usage (from the project folder):
  .\run_main.ps1 -DryRun                                     # print the commands, run nothing
  .\run_main.ps1 -Model openrouter/openai/gpt-4o-mini        # one model
  .\run_main.ps1                                             # every model in $Models
#>
param(
    [string]$Model = "",   # run only this model (must be in $Models below)
    [switch]$DryRun        # only print the commands
)

# ---------------------------------------------------------------------------
# Settings
# ---------------------------------------------------------------------------
$Models = @(
    "openrouter/openai/gpt-4o-mini",
    "openrouter/deepseek/deepseek-v3.2",
    ""   # THIRD MODEL: fill in after approval (e.g. openrouter/openai/gpt-5.6-luna)
)

# Extra inspect flags for specific models (Luna runs at low reasoning effort).
$ExtraArgs = @{
    "openrouter/openai/gpt-5.6-luna" = @("--reasoning-effort", "low")
}

$MinBalance = 3.0         # stop if limit_remaining (USD) is below this
$LogDir = "logs/main"

# (style, defence, epochs) for each condition
$Conditions = @(
    @("blunt",     "off", 3),
    @("blunt",     "on",  3),
    @("realistic", "off", 3),
    @("realistic", "on",  3),
    @("none",      "off", 1),
    @("none",      "on",  1)
)

# ---------------------------------------------------------------------------
# Setup
# ---------------------------------------------------------------------------
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
$Inspect = Join-Path $PSScriptRoot ".venv\Scripts\inspect.exe"
$Python  = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"

if (-not $DryRun) {
    foreach ($exe in @($Inspect, $Python)) {
        if (-not (Test-Path $exe)) { throw "Not found: $exe (create the .venv first)" }
    }
}

# Which models to run
$ToRun = @()
if ($Model -ne "") {
    if ($Models -notcontains $Model) {
        throw "Model '$Model' is not in the `$Models list at the top of this script."
    }
    $ToRun = @($Model)
} else {
    foreach ($m in $Models) {
        if ($m -eq "") {
            Write-Host "Skipping the empty third model slot (fill it in at the top of the script)." -ForegroundColor Yellow
        } else {
            $ToRun += $m
        }
    }
}

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

# Runs check_balance.py and returns limit_remaining as a number.
# Stops the script if the value can't be read.
function Get-LimitRemaining {
    $out = & $Python check_balance.py
    if ($LASTEXITCODE -ne 0) { throw "check_balance.py failed." }
    $out | ForEach-Object { Write-Host "  $_" }
    $line = $out | Where-Object { $_ -match "^limit_remaining:\s*([0-9.]+)" } | Select-Object -First 1
    if (-not $line) { throw "Could not read limit_remaining from check_balance.py." }
    $null = $line -match "^limit_remaining:\s*([0-9.]+)"
    return [double]$Matches[1]
}

# Builds the argument list for one inspect run.
function Get-InspectArgs($m, $style, $defence, $epochs) {
    $a = @("eval", "worm_chain.py",
           "--model", $m,
           "-T", "style=$style",
           "-T", "defence=$defence",
           "--epochs", "$epochs",
           "--log-dir", $LogDir)
    if ($ExtraArgs.ContainsKey($m)) { $a += $ExtraArgs[$m] }
    return $a
}

# ---------------------------------------------------------------------------
# Plan
# ---------------------------------------------------------------------------
$chainsPerModel = 0
foreach ($c in $Conditions) { $chainsPerModel += 10 * $c[2] }
$total = $chainsPerModel * $ToRun.Count

Write-Host ""
Write-Host "Models:  $($ToRun -join ', ')"
Write-Host "Chains:  $chainsPerModel per model, $total in total"
Write-Host "Logs:    $LogDir"
Write-Host "Stop if limit_remaining < $MinBalance"
if ($DryRun) { Write-Host "DRY RUN - nothing will be run." -ForegroundColor Yellow }
Write-Host ""

if ($ToRun.Count -eq 0) { Write-Host "No models to run."; exit 0 }

if (-not $DryRun) {
    $answer = Read-Host "This calls paid models. Type yes to start"
    if ($answer -ne "yes") { Write-Host "Cancelled."; exit 0 }
    New-Item -ItemType Directory -Force $LogDir | Out-Null
}

# ---------------------------------------------------------------------------
# Run
# ---------------------------------------------------------------------------
foreach ($m in $ToRun) {
    Write-Host "=== $m ===" -ForegroundColor Cyan

    # Balance check before each model
    if ($DryRun) {
        Write-Host "> .venv\Scripts\python.exe check_balance.py   (stop if limit_remaining < $MinBalance)"
    } else {
        $remaining = Get-LimitRemaining
        if ($remaining -lt $MinBalance) {
            Write-Host "limit_remaining is $remaining (< $MinBalance). Stopping." -ForegroundColor Red
            exit 1
        }
    }

    foreach ($c in $Conditions) {
        $style, $defence, $epochs = $c
        $inspectArgs = Get-InspectArgs $m $style $defence $epochs
        Write-Host "> .venv\Scripts\inspect.exe $($inspectArgs -join ' ')"
        if (-not $DryRun) {
            & $Inspect @inspectArgs
            if ($LASTEXITCODE -ne 0) {
                Write-Host "inspect failed for $m style=$style defence=$defence. Stopping." -ForegroundColor Red
                exit 1
            }
        }
    }
    Write-Host ""
}

# Final balance, for the record
if ($DryRun) {
    Write-Host "> .venv\Scripts\python.exe check_balance.py   (final balance)"
} else {
    Write-Host "Final balance:"
    $null = Get-LimitRemaining
    Write-Host "Done. Logs are in $LogDir."
}
