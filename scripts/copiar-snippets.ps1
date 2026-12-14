<#
Ajuda a cadastrar os snippets na Wispr Flow, que não tem importação de snippets.
Para cada snippet: copia o GATILHO, você cola no campo "Snippet" e tecla Enter aqui;
copia a EXPANSÃO, você cola no campo "Expansion", clica em "Add snippet" e tecla Enter aqui.

Uso (PowerShell):
  powershell -ExecutionPolicy Bypass -File scripts\copiar-snippets.ps1
  powershell -ExecutionPolicy Bypass -File scripts\copiar-snippets.ps1 -Inicio 12   # retoma do 12º
Digite "s" + Enter a qualquer momento para sair.
#>
param([int]$Inicio = 1)
$ErrorActionPreference = 'Stop'
$json = Join-Path $PSScriptRoot '..\snippets\snippets.json'
$itens = (Get-Content -Raw -Encoding UTF8 $json | ConvertFrom-Json).snippets
$total = $itens.Count
Write-Host "Wispr Flow > Snippets > Add new. $total snippets no total." -ForegroundColor Cyan
for ($i = $Inicio; $i -le $total; $i++) {
    $s = $itens[$i - 1]
    Set-Clipboard -Value $s.gatilho
    Write-Host ""
    Write-Host "[$i/$total] $($s.titulo)" -ForegroundColor Yellow
    Write-Host "  GATILHO copiado: $($s.gatilho)"
    if ((Read-Host '  Cole no campo Snippet e tecle Enter (s = sair)') -eq 's') { break }
    Set-Clipboard -Value $s.expansao
    Write-Host "  EXPANSAO copiada ($($s.expansao.Length) caracteres)."
    if ((Read-Host '  Cole no campo Expansion, clique em Add snippet e tecle Enter (s = sair)') -eq 's') { break }
}
Set-Clipboard -Value ' '
Write-Host "`nFim. Para retomar: -Inicio $i" -ForegroundColor Cyan
