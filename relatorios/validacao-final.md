# Validação: Voice AI Workspace

Data: 14/12/2026. Máquina: Windows 11 Home (build 26300), i5-13420H, 7,7 GB de RAM, RTX 3050 6 GB, Claude Code 2.1.347.

Legenda: ✅ feito e verificado · 🟡 pronto, aguardando você · ⛔ não aplicável ou bloqueado

## Status por funcionalidade

| Funcionalidade | Status | Configuração aplicada | Teste realizado | Resultado | Pendência | Ação do usuário |
|---|---|---|---|---|---|---|
| Diagnóstico do ambiente | ✅ | Nenhuma alteração | Coleta de SO, hardware, apps, microfones e permissões | fifine e microfone interno ativos; permissão liberada; 2 layouts de teclado | Nenhuma | Nenhuma |
| Pesquisa nas fontes oficiais | ✅ | Nenhuma | Docs da Wispr, do Claude Code e do Handy e transcrição do vídeo | Atalhos pedidos = padrão da Wispr; tap envia sozinho; snippets sem importação | Nenhuma | Nenhuma |
| Instalação da Wispr Flow | ✅ | winget `WisprFlow.WisprFlow` 1.6.1818, por usuário | Hash do winget + assinatura Authenticode | Hash verificado; assinatura válida (Wispr AI, Inc.). Login feito após o reinício | Nenhuma | Nenhuma |
| Configuração da Wispr (idioma, microfone, privacidade, estilo) | 🟡 | Passo a passo em `configuracoes/instrucoes.md` §1 | Ditado real no Bloco de Notas (14/12) | Ditado funcionou | Confirmar idioma pt-BR, microfone fifine e privacidade | Conferir em Settings |
| Atalhos Ctrl+Win / Ctrl+Win+Espaço / Alt+Shift+Z | 🟡 | Padrão do app, nenhuma mudança necessária | Análise de conflitos + teste real do Ctrl+Win no Bloco de Notas (14/12) | Ctrl+Win: ditado ok e **layout não mudou**. Ainda há risco em Win+Ctrl+Espaço e Alt+Shift | Testar Ctrl+Win+Espaço e Alt+Shift+Z | Testar os dois atalhos restantes |
| Dicionário (891 entradas) | ✅ | `dicionario-wispr-flow.csv` + versão essencial com 200 | Validador próprio: formato oficial, BOM, colunas, ≤60 caracteres, duplicatas, palavras comuns | OK, 0 problemas; 519 termos + 372 correções. Versão completa importada na Wispr (14/12) | Nenhuma | Nenhuma |
| Snippets (34) | ✅ | `snippets/*.md`, `snippets.json`, CSV | Gerador valida gatilho ≤60 e expansão ≤4.000 | OK, maior expansão com 575 caracteres. Os 34 cadastrados; "comando desenvolva esse projeto" expandiu por voz no Bloco de Notas (14/12) | Nenhuma | Nenhuma |
| Voz nativa do Claude Code | 🟡 | `language: "pt"`, `voice: {enabled: true, mode: "hold"}` | JSON válido; demais chaves idênticas ao backup; `claude -p` sem aviso de esquema | Carregou; respondeu em pt-BR | Teste com voz | Segurar Espaço no Claude Code e falar |
| Skill voice-to-prompt | ✅ | `~/.claude/skills/voice-to-prompt/SKILL.md` | `claude -p "/voice-to-prompt <fala bagunçada>"` | 12 seções, 9 `[CONFIRMAR]`, 3 perguntas, termos corrigidos, nada executado | Nenhuma | Nenhuma |
| Handy (offline) | 🟡 | winget `cjpais.Handy` 0.10.3; script de configuração | Hash + assinatura; `configurar-handy.py --check` | Instalado; o script mostra as 6 mudanças corretamente | Onboarding + modelo | Abrir, baixar o Parakeet V3 e rodar o script |
| Win + H | 🟡 | Nativo | Não testado | Não testado | Teste | Win+H no Bloco de Notas |
| Inicialização automática | 🟡 | Wispr: o app ativa sozinho no primeiro uso; Handy: desligado de propósito | Registro Run conferido (vazio antes do 1º uso) | Esperado | Conferir após o login | Nenhuma |
| Backups e recuperação | ✅ | `backups/claude-settings.20261214-180046.json` + `scripts/restaurar-claude-settings.ps1` | `-Listar` executado; sintaxe dos 3 `.ps1` validada | OK | Nenhuma | Nenhuma |
| Página de teste de ditado | ✅ | `scripts/teste-ditado.html` (offline) | Lógica de pontuação testada no Node com um ditado errado simulado | Detectou taiuind, Versel e "faca" sem cedilha | Nenhuma | Usar nos testes |

## Testes por ambiente (com a sua voz)

Use `scripts/teste-ditado.html` no Chrome e campos vazios nos demais apps. **Não envie nada.**

| Ambiente | Instalado | Wispr | Claude /voice | Handy | Win+H | Observação |
|---|---|---|---|---|---|---|
| Claude Code (Windows Terminal) | Sim | pendente | pendente | pendente | pendente | |
| ChatGPT (app) | Sim (rodando) | pendente | n/a | pendente | pendente | |
| Visual Studio Code 1.143 | Sim | pendente | n/a | pendente | pendente | |
| Cursor | **Não instalado** | ⛔ | ⛔ | ⛔ | ⛔ | Não instalei para evitar redundância com o VS Code |
| Google Chrome 158 | Sim | pendente | n/a | pendente | pendente | Página de teste |
| Gmail (Chrome) | Sim | pendente | n/a | pendente | pendente | Só no rascunho |
| WhatsApp Web / app | Sim (app) | pendente | n/a | pendente | pendente | Só na caixa de texto, sem enviar |
| PowerShell | Sim | pendente | n/a | pendente | pendente | Não tecle Enter |
| Windows Terminal 1.25 | Sim | pendente | n/a | pendente | pendente | |
| Bloco de Notas | Sim | ✅ | n/a | pendente | pendente | 14/12: ditado ok, snippet expandiu, layout não mudou |

Itens a observar em cada um: acentuação, pontuação, termos técnicos, texto no campo certo, Alt+Shift+Z, um snippet e se o layout do teclado mudou.

## Incidentes durante a configuração

1. **Memória e disco.** Para avaliar o pós-processamento local, rodei `ollama list`. O comando abriu o app do Ollama, que travou e chegou a 4,3 GB de memória privada. Somado ao VALORANT aberto (4,2 GB), isso zerou a RAM. O Windows expandiu o arquivo de paginação até 21 GB e o disco C caiu de 4,1 GB para cerca de 0,7 GB livre. O processo foi encerrado e a memória liberada, mas o `pagefile.sys` só encolhe com uma **reinicialização**. Decisão: **não usar LLM local** no fluxo de voz; com 7,7 GB de RAM, ele não convive com o resto.
2. **Dependência Vulkan do Handy.** O winget exigia `KhronosGroup.VulkanRT`, que precisa de instalação de administrador. Pulei a dependência porque `C:\Windows\System32\vulkan-1.dll` 1.4.321 já existe (vem do driver NVIDIA).

## O que não foi feito, e por quê

- **Configurar a Wispr pela interface:** não há arquivo de configuração nem linha de comando documentados, e o computer use não estava ativo nesta sessão. O passo a passo e o script de colagem cobrem isso.
- **Importar snippets automaticamente:** a Wispr não oferece importação de snippets (só de dicionário).
- **Modo tap do Claude Code:** substituído por hold, porque o tap envia o prompt sozinho. É reversível com `/voice tap`.
- **Pronúncias no CSV:** o formato oficial aceita só 1 ou 2 colunas. As pronúncias estão em `dicionario/termos-tecnicos.md`.
- **Nenhuma compra, assinatura ou envio** foi feito.
