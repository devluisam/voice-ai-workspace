<#
Diagnóstico rápido da estação de voz. Só lê, não altera nada.
  powershell -ExecutionPolicy Bypass -File scripts\diagnostico.ps1
#>
$os = Get-CimInstance Win32_OperatingSystem
"== Recursos"
"RAM livre: {0:N1} de {1:N1} GB" -f ($os.FreePhysicalMemory/1MB), ($os.TotalVisibleMemorySize/1MB)
"Disco C livre: {0:N1} GB" -f ((Get-PSDrive C).Free/1GB)
""
"== Microfones ativos"
Get-PnpDevice -Class AudioEndpoint -Status OK -ErrorAction SilentlyContinue | Where-Object FriendlyName -match 'Microfone|Grupo de microfones|Headset' | ForEach-Object { "  $($_.FriendlyName)" }
$mic = (Get-ItemProperty 'HKCU:\Software\Microsoft\Windows\CurrentVersion\CapabilityAccessManager\ConsentStore\microphone' -ErrorAction SilentlyContinue).Value
$desk = (Get-ItemProperty 'HKCU:\Software\Microsoft\Windows\CurrentVersion\CapabilityAccessManager\ConsentStore\microphone\NonPackaged' -ErrorAction SilentlyContinue).Value
"Permissão de microfone: geral=$mic, apps desktop=$desk"
""
"== Programas"
"Claude Code: $(& claude --version 2>$null)"
"Wispr Flow: $(if (Test-Path "$env:LOCALAPPDATA\WisprFlow\Wispr Flow.exe") { (Get-ChildItem "$env:LOCALAPPDATA\WisprFlow" -Directory -Filter 'app-*' | Sort-Object Name | Select-Object -Last 1).Name } else { 'não instalada' })"
"Handy: $(if (Test-Path "$env:LOCALAPPDATA\Handy\handy.exe") { (Get-Item "$env:LOCALAPPDATA\Handy\handy.exe").VersionInfo.ProductVersion } else { 'não instalado' })"
"Rodando agora: " + ((Get-Process | Where-Object Name -match '^(Wispr Flow|handy)$' | ForEach-Object { "$($_.Name) ({0} MB)" -f [int]($_.WorkingSet64/1MB) }) -join ', ')
""
"== Inicialização com o Windows"
(Get-ItemProperty 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Run').PSObject.Properties | Where-Object Name -match 'Wispr|Flow|Handy' | ForEach-Object { "  $($_.Name)" }
Get-ChildItem "$env:APPDATA\Microsoft\Windows\Start Menu\Programs\Startup" -ErrorAction SilentlyContinue | Where-Object Name -match 'Wispr|Handy' | ForEach-Object { "  (pasta Inicializar) $($_.Name)" }
""
"== Claude Code (settings.json)"
node -e "const s=JSON.parse(require('fs').readFileSync(process.argv[1],'utf8'));console.log('  language:',JSON.stringify(s.language),' voice:',JSON.stringify(s.voice))" (Join-Path $env:USERPROFILE '.claude\settings.json')
"  skill voice-to-prompt: $(Test-Path (Join-Path $env:USERPROFILE '.claude\skills\voice-to-prompt\SKILL.md'))"
""
"== Layouts de teclado (Alt+Shift e Win+Ctrl+Espaço trocam layout quando há mais de um)"
Get-WinUserLanguageList | ForEach-Object { "  $($_.LanguageTag): $($_.InputMethodTips -join ', ')" }
