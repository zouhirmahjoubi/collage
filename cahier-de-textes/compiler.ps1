# Reconstruit le cahier de textes 2026/2027 : données datées, puis les PDF
# (cahier complet + une version par classe). Usage :  .\compiler.ps1
# Pour une seule version :  .\compiler.ps1 3APIC1   (ou  .\compiler.ps1 complet)
param([string[]]$Versions = @('complet', '1APIC1', '1APIC2', '3APIC1', '3APIC2'))
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
$lua = Join-Path $env:LOCALAPPDATA 'Programs\MiKTeX\miktex\bin\x64\lualatex.exe'

python generer.py
if ($LASTEXITCODE -ne 0) { throw 'generer.py a échoué' }

function Compiler([string]$job, [string]$entree) {
    foreach ($passe in 1, 2) {   # deux passes : sommaire, renvois de pages et signets
        & $lua -interaction=nonstopmode -halt-on-error -aux-directory=build "-jobname=$job" $entree |
            Out-File -Encoding utf8 "build\$job.console.txt"
        if ($LASTEXITCODE -ne 0) { throw "Échec de la compilation de $job (voir build\$job.console.txt)" }
    }
    Write-Host "OK  $job.pdf"
}

foreach ($v in $Versions) {
    if ($v -eq 'complet') {
        Compiler 'cahier-de-textes-2026-2027' 'cahier-de-textes-2026-2027.tex'
    } else {
        Compiler "cahier-de-textes-$v" "\def\seuleclasse{$v}\input{cahier-de-textes-2026-2027}"
    }
}
