<#
Recupera o ~/.claude/settings.json caso algo dê errado com a configuração de voz.

  powershell -ExecutionPolicy Bypass -File scripts\restaurar-claude-settings.ps1 -Listar
  powershell -ExecutionPolicy Bypass -File scripts\restaurar-claude-settings.ps1 -DesligarVoz
  powershell -ExecutionPolicy Bypass -File scripts\restaurar-claude-settings.ps1 -Restaurar <arquivo>

-DesligarVoz  remove só as chaves "voice" e "language" (o resto fica igual).
-Restaurar    volta um backup inteiro da pasta backups\.
Antes de qualquer mudança o arquivo atual é copiado para backups\claude-settings.antes-restaurar.<data>.json.
Requer Node.js (já instalado) para editar o JSON sem estragar a formatação.
#>
param([switch]$Listar, [switch]$DesligarVoz, [string]$Restaurar)
$ErrorActionPreference = 'Stop'
$settings = Join-Path $env:USERPROFILE '.claude\settings.json'
$backups = Join-Path $PSScriptRoot '..\backups'
$stamp = Get-Date -Format 'yyyyMMdd-HHmmss'

if ($Listar -or (-not $DesligarVoz -and -not $Restaurar)) {
    Get-ChildItem $backups -Filter 'claude-settings*.json' | Sort-Object LastWriteTime | Format-Table Name, LastWriteTime
    return
}
Copy-Item $settings (Join-Path $backups "claude-settings.antes-restaurar.$stamp.json")
if ($DesligarVoz) {
    node -e "const f=process.argv[1],fs=require('fs');const s=JSON.parse(fs.readFileSync(f,'utf8'));delete s.voice;delete s.language;fs.writeFileSync(f,JSON.stringify(s,null,2)+'\n');console.log('voice e language removidos')" $settings
}
if ($Restaurar) {
    $origem = if (Test-Path $Restaurar) { $Restaurar } else { Join-Path $backups $Restaurar }
    node -e "JSON.parse(require('fs').readFileSync(process.argv[1],'utf8'))" $origem
    if ($LASTEXITCODE -ne 0) { throw "Backup inválido: $origem" }
    Copy-Item $origem $settings -Force
    Write-Host "Restaurado de $origem"
}
node -e "JSON.parse(require('fs').readFileSync(process.argv[1],'utf8'));console.log('settings.json válido')" $settings
