# Builds the reading copy boussinesq_curves_green_sigma.pdf from the .tex source.
# No LaTeX is installed on this machine, so the route is: .tex -> HTML with MathJax -> PDF by headless Edge.
# MathJax is loaded from cdn.jsdelivr.net, so the build needs an internet connection.
# Run from anywhere:  pwsh -NoProfile -File tools\build_pdf.ps1
# The script is safe to run again: it overwrites its own outputs only.

$tools = $PSScriptRoot
$repo = Split-Path $tools -Parent
$build = Join-Path $tools '_build'
$py = 'C:\venvs\BaseVenv\Scripts\python.exe'
$edge = 'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'

New-Item -ItemType Directory -Force $build | Out-Null
$html = Join-Path $build 'paper.html'
$pdf = Join-Path $build 'paper.pdf'

# The converter also reports uncited references, unreferenced labels and LaTeX commands it did not understand.
& $py (Join-Path $tools 'tex2html.py') (Join-Path $repo 'boussinesq_curves_green_sigma.tex') $html
if ($LASTEXITCODE -ne 0) { throw 'tex2html.py failed' }

if (Test-Path $pdf) { Remove-Item $pdf }
$url = 'file:///' + ($html -replace '\\', '/')
$edgeArgs = @(
    '--headless=new', '--disable-gpu', '--no-first-run',
    "--user-data-dir=$(Join-Path $build 'edge_profile')",
    '--virtual-time-budget=40000', '--no-pdf-header-footer',
    "--print-to-pdf=$pdf", $url
)
Start-Process $edge -ArgumentList $edgeArgs
$waited = 0
while (-not (Test-Path $pdf) -and $waited -lt 90) { Start-Sleep 1; $waited++ }
Start-Sleep 2
if (-not (Test-Path $pdf)) { throw 'Edge did not write the PDF within 90 seconds' }

Copy-Item $pdf (Join-Path $repo 'boussinesq_curves_green_sigma.pdf') -Force
Write-Output "wrote boussinesq_curves_green_sigma.pdf ($((Get-Item $pdf).Length) bytes)"
