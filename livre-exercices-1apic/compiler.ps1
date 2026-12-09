# Reconstruit le livre complet : livre-exercices-1apic.pdf
#   .\compiler.ps1             (générer, couverture, 3 passes pdflatex)
#   .\compiler.ps1 -SansCouverture
param([switch]$SansCouverture, [int[]]$Chapitres = @())
$ErrorActionPreference = 'Continue'
Set-Location $PSScriptRoot
$bin = Join-Path $env:LOCALAPPDATA 'Programs\MiKTeX\miktex\bin\x64'

python generer.py @Chapitres
if ($LASTEXITCODE -ne 0) { Write-Output 'ECHEC : generer.py'; exit 2 }

$mutex = New-Object System.Threading.Mutex($false, 'Global\livre-exercices-1apic-pdflatex')
Write-Output 'Attente du verrou de compilation...'
[void]$mutex.WaitOne()
try {
    $t0 = Get-Date
    if (-not $SansCouverture) {
        foreach ($passe in 1..2) {
            & "$bin\lualatex.exe" -interaction=nonstopmode -halt-on-error -output-directory=couverture couverture\couverture.tex > couverture\console.txt 2> $null
        }
        Write-Output ("couverture : code {0}" -f $LASTEXITCODE)
    }
    foreach ($passe in 1..3) {
        & "$bin\pdflatex.exe" -interaction=nonstopmode -halt-on-error -output-directory=build livre-exercices-1apic.tex > build\livre.console.txt 2> $null
        Write-Output ("passe {0} : code {1}, {2:N0} s" -f $passe, $LASTEXITCODE, ((Get-Date) - $t0).TotalSeconds)
        if ($LASTEXITCODE -ne 0) { break }
    }
    $code = $LASTEXITCODE
}
finally { $mutex.ReleaseMutex() }

$log = 'build\livre-exercices-1apic.log'
if ($code -ne 0) {
    Select-String -Path $log -Pattern '^!' -Context 0, 6 | Select-Object -First 3 | ForEach-Object { $_.Line; $_.Context.PostContext }
    exit 1
}
Copy-Item build\livre-exercices-1apic.pdf . -Force
Write-Output '--- Avertissements ---'
Select-String -Path $log -Pattern 'Overfull \\hbox \((\d+\.\d+)pt' | Where-Object { [double]$_.Matches[0].Groups[1].Value -gt 1.0 } | ForEach-Object { $_.Line }
Select-String -Path $log -Pattern 'Overfull \\vbox|undefined|multiply defined|Missing character|Rerun' | Select-Object -First 20 | ForEach-Object { $_.Line }
Write-Output 'PDF : livre-exercices-1apic.pdf'
