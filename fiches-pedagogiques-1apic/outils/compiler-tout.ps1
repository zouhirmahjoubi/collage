# Compile le recueil complet (3 passes pdflatex, une compilation LaTeX à la fois sur la machine).
#   .\outils\compiler-tout.ps1     -> fiches-pedagogiques-1apic.pdf (copie à la racine)
$ErrorActionPreference = 'Continue'
$racine = Split-Path -Parent $PSScriptRoot
Set-Location $racine
if (-not (Test-Path 'images\entete-officiel.pdf')) { & (Join-Path $PSScriptRoot 'entete.ps1') }
$pdflatex = Join-Path $env:LOCALAPPDATA 'Programs\MiKTeX\miktex\bin\x64\pdflatex.exe'
$nom = 'fiches-pedagogiques-1apic'
$mutex = New-Object System.Threading.Mutex($false, 'Global\livre-exercices-1apic-pdflatex')
[void]$mutex.WaitOne()
try {
    $t0 = Get-Date
    foreach ($passe in 1..3) {
        $console = & $pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build "$nom.tex"
        $code = $LASTEXITCODE
        if ($code -ne 0) { break }
    }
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
Select-String -Path $log -Pattern 'Overfull \\vbox|undefined|Undefined|Missing character|fiches Warning' -Context 0, 1 | Select-Object -First 20 | ForEach-Object { $_.Line; $_.Context.PostContext }
Copy-Item "build\$nom.pdf" "$nom.pdf" -Force
Write-Output "PDF : $nom.pdf"
