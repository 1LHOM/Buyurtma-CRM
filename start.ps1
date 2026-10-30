param([int]$Port = 8000)
$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
$projectPython = Join-Path $PSScriptRoot '.venv/Scripts/python.exe'
if (-not (Test-Path -LiteralPath $projectPython)) {
    Write-Host 'Virtual muhit topilmadi. README.md dagi o‘rnatish qadamlarini bajaring.'
    exit 1
}
& $projectPython scripts/init_env.py
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
& $projectPython manage.py migrate --settings=config.settings_local
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
& $projectPython manage.py collectstatic --noinput --settings=config.settings_local
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
Write-Host "Xizmat paneli: http://127.0.0.1:$Port"
& $projectPython manage.py runserver "127.0.0.1:$Port" --settings=config.settings_local
