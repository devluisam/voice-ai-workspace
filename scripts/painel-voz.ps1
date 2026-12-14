# Painel do ditado por voz: aberto pelo ícone "Ditado por Voz" da área de trabalho.
# Só abre programas, pastas e os scripts desta pasta. Nada aqui envia mensagens, compra ou grava áudio.

$ErrorActionPreference = 'Continue'
try { [Console]::OutputEncoding = [System.Text.Encoding]::UTF8 } catch {}
$Host.UI.RawUI.WindowTitle = 'Ditado por Voz'

$Raiz    = Split-Path -Parent $PSScriptRoot
$Scripts = $PSScriptRoot
$Wispr   = Join-Path $env:LOCALAPPDATA 'WisprFlow\Wispr Flow.exe'
$Handy   = Join-Path $env:LOCALAPPDATA 'Handy\handy.exe'

function Open-Doc($arquivo) {
    $caminho = Join-Path $Raiz $arquivo
    try { Start-Process -FilePath $caminho -ErrorAction Stop }
    catch { Start-Process notepad.exe -ArgumentList "`"$caminho`"" }
}

function Start-App($exe, $nome) {
    if (Test-Path $exe) { Start-Process -FilePath $exe; Write-Host "  $nome aberto." -ForegroundColor Green }
    else { Write-Host "  $nome não encontrado em $exe" -ForegroundColor Yellow }
}

function Show-Status {
    $wisprOn = [bool](Get-Process -Name 'Wispr Flow' -ErrorAction SilentlyContinue)
    $handyOn = [bool](Get-Process -Name 'handy' -ErrorAction SilentlyContinue)
    $os = Get-CimInstance Win32_OperatingSystem
    $ram = [math]::Round($os.FreePhysicalMemory / 1MB, 1)
    $disco = [math]::Round((Get-PSDrive C).Free / 1GB, 1)
    $voz = 'não configurada'
    $settings = Join-Path $env:USERPROFILE '.claude\settings.json'
    if (Test-Path $settings) {
        try {
            $j = Get-Content $settings -Raw -Encoding UTF8 | ConvertFrom-Json
            if ($j.voice -and $j.voice.enabled) { $voz = "ligada, modo $($j.voice.mode)" }
        } catch { $voz = 'settings.json ilegível' }
    }
    $sim = @{ $true = 'aberta'; $false = 'fechada' }
    Write-Host ''
    Write-Host ("  Wispr Flow: {0}   |   Handy: {1}   |   Voz do Claude Code: {2}" -f $sim[$wisprOn], $sim[$handyOn], $voz) -ForegroundColor DarkGray
    $cor = 'DarkGray'; if ($disco -lt 2 -or $ram -lt 1) { $cor = 'Yellow' }
    Write-Host ("  RAM livre: {0} GB   |   Disco C livre: {1} GB" -f $ram, $disco) -ForegroundColor $cor
}

function Show-Checklist {
    Write-Host ''
    Write-Host '  DEPOIS DE REINICIAR, NESTA ORDEM' -ForegroundColor Cyan
    Write-Host '  1. Abra a Wispr Flow (opção 2) e entre na sua conta.'
    Write-Host '  2. Siga os passos 1 a 10 de configuracoes\instrucoes.md (abre agora).'
    Write-Host '     Idioma: só Portuguese. Microfone: fifine. Desligue "Improve the model for everyone".'
    Write-Host '  3. Dictionary > Import: dicionario-wispr-flow.csv (opção 4 abre a pasta).'
    Write-Host '     Os nomes de clientes estão em dicionario\privado: adicione à mão.'
    Write-Host '  4. Cadastre os 34 snippets (opção 5).'
    Write-Host '  5. Handy (reserva offline): abra (opção 3), escolha o modelo Parakeet V3,'
    Write-Host '     FECHE o Handy e use a opção H.'
    Write-Host '  6. Teste nos apps sem enviar nada (opção 6 abre a página de teste).'
    Write-Host '  7. No Claude Code: segure Espaço e fale. Rode "claude auth login" antes de 17/12.'
    Open-Doc 'configuracoes\instrucoes.md'
}

function Invoke-Handy {
    if (Get-Process -Name 'handy' -ErrorAction SilentlyContinue) {
        Write-Host '  Feche o Handy primeiro (ícone perto do relógio > Quit) e tente de novo.' -ForegroundColor Yellow
        return
    }
    $py = Join-Path $Scripts 'configurar-handy.py'
    & python -I $py --check
    $r = Read-Host '  Aplicar essas mudanças? (s/n)'
    if ($r -eq 's') { & python -I $py }
}

function Disable-Voz {
    $r = Read-Host '  Desligar a voz do Claude Code e voltar ao idioma anterior? (s/n)'
    if ($r -eq 's') { & (Join-Path $Scripts 'restaurar-claude-settings.ps1') -DesligarVoz }
}

while ($true) {
    Clear-Host
    Write-Host ''
    Write-Host '  DITADO POR VOZ' -ForegroundColor Cyan
    Write-Host '  Ctrl+Win: segure e fale   |   Ctrl+Win+Espaço: fala longa   |   Alt+Shift+Z: colar de novo' -ForegroundColor DarkCyan
    Show-Status
    Write-Host ''
    Write-Host '   1  Depois de reiniciar: o que fazer'
    Write-Host '   2  Abrir a Wispr Flow'
    Write-Host '   3  Abrir o Handy (offline)'
    Write-Host '   4  Abrir a pasta do dicionário (importar na Wispr)'
    Write-Host '   5  Cadastrar os snippets na Wispr (copia um por um)'
    Write-Host '   6  Teste de ditado no navegador'
    Write-Host '   7  Guia rápido'
    Write-Host '   8  Atalhos e conflitos'
    Write-Host '   9  Diagnóstico completo'
    Write-Host '   P  Abrir a pasta Voice-AI-Workspace'
    Write-Host '   H  Aplicar a configuração do Handy (com o Handy fechado)'
    Write-Host '   D  Desligar a voz do Claude Code'
    Write-Host '   0  Sair'
    Write-Host ''
    $op = (Read-Host '  Escolha').Trim().ToUpper()
    switch ($op) {
        '1' { Show-Checklist }
        '2' { Start-App $Wispr 'Wispr Flow' }
        '3' { Start-App $Handy 'Handy' }
        '4' { Start-Process explorer.exe -ArgumentList "`"$(Join-Path $Raiz 'dicionario')`"" }
        '5' { & (Join-Path $Scripts 'copiar-snippets.ps1') }
        '6' { Start-Process (Join-Path $Scripts 'teste-ditado.html') }
        '7' { Open-Doc 'GUIA-RAPIDO.md' }
        '8' { Open-Doc 'ATALHOS.md' }
        '9' { & (Join-Path $Scripts 'diagnostico.ps1') }
        'P' { Start-Process explorer.exe -ArgumentList "`"$Raiz`"" }
        'H' { Invoke-Handy }
        'D' { Disable-Voz }
        '0' { break }
        default { Write-Host '  Opção inválida.' -ForegroundColor Yellow }
    }
    if ($op -eq '0') { break }
    Write-Host ''
    Read-Host '  Enter para voltar ao menu' | Out-Null
}
