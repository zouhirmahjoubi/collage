# Compile un tirage de test d'une fiche (un seul pdflatex à la fois sur la machine).
#   .\outils\compiler-fiche.ps1 01        -> build\test-f01.pdf + aperçus PNG dans build\apercus\f01\
param([Parameter(Mandatory = $true)][string]$Num, [switch]$SansApercu)
$ErrorActionPreference = 'Continue'
$racine = Split-Path -Parent $PSScriptRoot
Set-Location $racine
$pdflatex = Join-Path $env:LOCALAPPDATA 'Programs\MiKTeX\miktex\bin\x64\pdflatex.exe'
$Num = '{0:D2}' -f [int]$Num
$nom = "test-f$Num"
$mutex = New-Object System.Threading.Mutex($false, 'Global\livre-exercices-1apic-pdflatex')
[void]$mutex.WaitOne()
try {
    $t0 = Get-Date
    foreach ($passe in 1..2) {
        & $pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build "-jobname=$nom" "\def\numfiche{$Num}\input{fiche-test}" > "build\$nom.console.txt" 2> $null
        if ($LASTEXITCODE -ne 0) { break }
    }
    $code = $LASTEXITCODE
    Write-Output ("pdflatex : code {0}, {1:N0} s" -f $code, ((Get-Date) - $t0).TotalSeconds)
}
finally { $mutex.ReleaseMutex() }
$log = "build\$nom.log"
if ($code -ne 0) {
    Write-Output 'ECHEC de compilation. Erreur :'
    Select-String -Path $log -Pattern '^!' -Context 0, 6 | Select-Object -First 3 | ForEach-Object { $_.Line; $_.Context.PostContext }
    exit 1
}
Write-Output '--- Avertissements ---'
Select-String -Path $log -Pattern 'Overfull \\hbox \((\d+\.\d+)pt' | Where-Object { [double]$_.Matches[0].Groups[1].Value -gt 1.0 } | ForEach-Object { $_.Line }
Select-String -Path $log -Pattern 'Overfull \\vbox|undefined|Undefined|Missing character|fiches Warning' -Context 0,1 | Select-Object -First 20 | ForEach-Object { $_.Line; $_.Context.PostContext }
if (-not $SansApercu) { python outils\rendre.py "build\$nom.pdf" 1-50 80 "build\apercus\f$Num" | Select-Object -Last 1 }
Write-Output "PDF : build\$nom.pdf"
