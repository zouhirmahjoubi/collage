# Compile le bandeau officiel images\entete-officiel.pdf (LuaLaTeX) et en fait un aperçu PNG.
#   .\outils\entete.ps1
$racine = Split-Path -Parent $PSScriptRoot
Push-Location (Join-Path $racine 'images')
$lua = Join-Path $env:LOCALAPPDATA 'Programs\MiKTeX\miktex\bin\x64\lualatex.exe'
$sortie = & $lua -interaction=nonstopmode -halt-on-error entete-officiel.tex
$code = $LASTEXITCODE
Pop-Location
Write-Output "lualatex : code $code"
if ($code -ne 0) { $sortie | Select-String '^!' -Context 0, 4 | Select-Object -First 2 | ForEach-Object { $_.Line; $_.Context.PostContext }; exit 1 }
python -c "import fitz,sys;d=fitz.open(sys.argv[1]);d[0].get_pixmap(dpi=150).save(sys.argv[2])" (Join-Path $racine 'images\entete-officiel.pdf') (Join-Path $racine 'build\entete-apercu.png')
Write-Output 'aperçu : build\entete-apercu.png'
