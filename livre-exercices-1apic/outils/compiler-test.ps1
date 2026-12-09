# Compile un tirage de test pour un ou plusieurs chapitres, un seul pdflatex à la fois sur la machine.
#   .\outils\compiler-test.ps1 5          -> build\test-ch05.pdf + aperçus PNG dans build\apercus\ch05\
#   .\outils\compiler-test.ps1 5 -SansApercu
param(
    [Parameter(Mandatory = $true)][int[]]$Chapitres,
    [switch]$SansApercu
)
$ErrorActionPreference = 'Continue'
$racine = Split-Path -Parent $PSScriptRoot
Set-Location $racine
$pdflatex = Join-Path $env:LOCALAPPDATA 'Programs\MiKTeX\miktex\bin\x64\pdflatex.exe'

python generer.py --test @Chapitres
if ($LASTEXITCODE -ne 0) { Write-Output 'ECHEC : generer.py'; exit 2 }
$nom = 'test-' + (($Chapitres | Sort-Object | ForEach-Object { 'ch{0:D2}' -f $_ }) -join '-')

# Verrou global : une seule compilation LaTeX à la fois (16 Go de RAM)
$mutex = New-Object System.Threading.Mutex($false, 'Global\livre-exercices-1apic-pdflatex')
Write-Output 'Attente du verrou de compilation...'
[void]$mutex.WaitOne()
try {
    $t0 = Get-Date
    foreach ($passe in 1..2) {
        & $pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build "build\$nom.tex" > "build\$nom.console.txt" 2> $null
        if ($LASTEXITCODE -ne 0) { break }
    }
    $code = $LASTEXITCODE
    Write-Output ("pdflatex : code {0}, {1:N0} s" -f $code, ((Get-Date) - $t0).TotalSeconds)
}
finally {
    $mutex.ReleaseMutex()
}
$log = "build\$nom.log"
if ($code -ne 0) {
    Write-Output 'ECHEC de compilation. Erreur :'
    Select-String -Path $log -Pattern '^!' -Context 0, 6 | Select-Object -First 3 | ForEach-Object { $_.Line; $_.Context.PostContext }
    exit 1
}
Write-Output '--- Avertissements (overfull > 1pt, références, erreurs) ---'
Select-String -Path $log -Pattern 'Overfull \\hbox \((\d+\.\d+)pt' | Where-Object { [double]$_.Matches[0].Groups[1].Value -gt 1.0 } | ForEach-Object { $_.Line }
Select-String -Path $log -Pattern 'Overfull \\vbox|undefined|Undefined|multiply defined|Missing character' | Select-Object -First 20 | ForEach-Object { $_.Line }
if (-not $SansApercu) {
    foreach ($c in $Chapitres) {
        $dossier = 'build\apercus\ch{0:D2}' -f $c
        python outils\rendre.py "build\$nom.pdf" 1-200 75 $dossier | Select-Object -Last 1
    }
}
Write-Output "PDF : build\$nom.pdf"
