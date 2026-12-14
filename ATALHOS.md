# Atalhos

## Uso diário

| Atalho | Ferramenta | O que faz | Onde funciona |
|---|---|---|---|
| **Ctrl + Win** (segurar) | Wispr Flow | Grava enquanto segura; ao soltar, cola o texto | Qualquer app |
| **Ctrl + Win + Espaço** | Wispr Flow | Mãos livres: aperta uma vez, fala à vontade, aperta de novo para parar | Qualquer app |
| Ctrl + Win (dois toques) | Wispr Flow | Também inicia o mãos livres | Qualquer app |
| **Alt + Shift + Z** | Wispr Flow | Cola de novo a última transcrição | Qualquer app |
| **Esc** | Wispr Flow / Handy | Cancela a gravação em andamento | Qualquer app |
| Ctrl + Win + Alt | Wispr Flow | Command Mode (editar texto selecionado por voz) | **Só no plano pago** |
| **Espaço** (segurar) | Claude Code | Ditado nativo, modo hold: insere o texto **sem enviar** | Só no prompt do Claude Code |
| **Ctrl + Alt + Espaço** | Handy (reserva offline) | Segurar = grava; toque rápido = liga/desliga | Qualquer app (depois de rodar `configurar-handy.py`) |
| **Win + H** | Windows | Digitação por voz do Windows | Qualquer campo de texto |

Esses são os padrões oficiais da Wispr Flow no Windows (docs.wisprflow.ai), e são exatamente os que você pediu, então não foi preciso trocar nada. Para mudar: Wispr Flow → Settings → General → Shortcuts → Change (até 4 atalhos por ação; "Reset to default" apaga os personalizados sem confirmação).

## Comandos do Claude Code

| Comando | Efeito |
|---|---|
| `/voice` | Liga ou desliga o ditado nativo, mantendo o modo atual |
| `/voice hold` | Modo segurar: grava enquanto segura o Espaço e só insere o texto (**configurado**) |
| `/voice tap` | Modo toque: toca para começar e toca de novo para **enviar**. Com 3 ou mais palavras, o prompt é enviado sozinho |
| `/voice off` | Desliga |
| `/config` | Muda o idioma (`language`), que vale para o ditado **e** para as respostas |
| `/voice-to-prompt <fala>` | Transforma a fala num prompt estruturado e espera sua aprovação |

## Conflitos encontrados e como foram tratados

| Combinação | Conflito | Situação |
|---|---|---|
| Win + Ctrl + Espaço | No Windows, volta para o layout de teclado anterior. Você tem dois layouts (pt-BR ABNT e en-CA/US) | **Testar.** Se o layout trocar sozinho ao usar o mãos livres, mude o atalho na Wispr para **Ctrl + Win + Shift** ou use o duplo toque em Ctrl+Win |
| Alt + Shift (+ Z) | Alt+Shift esquerdo troca o layout de teclado no Windows | **Testar.** Se trocar, use Alt+Shift+Z com o Alt **direito**, ou mude para **Ctrl + Win + Z** |
| Ctrl + Espaço | IntelliSense no VS Code e no Cursor; era o padrão do Handy | Resolvido: o Handy passa para Ctrl + Alt + Espaço |
| Ctrl + Win + (←, →, D, O, C, Enter) | Atalhos do Windows para áreas de trabalho, teclado virtual, filtros de cor e Narrador | Sem conflito: a Wispr só reage a Ctrl+Win **sozinho**. Não aperte outra tecla enquanto dita |
| Espaço (Claude Code) | Segurar Espaço dita; tocar digita espaço | Sem conflito. Se incomodar, troque para `meta+k` em `~/.claude/keybindings.json` |
| Wispr + voz do Claude Code | Duas ferramentas de ditado | Sem conflito: atalhos diferentes. No Claude Code, use a que preferir |

## Dica para não enviar nada sem querer

Nenhuma ferramenta foi configurada para apertar Enter sozinha: a Wispr cola o texto, o Claude Code está em modo hold sem `autoSubmit`, e o Handy tem `auto_submit` desligado. O vídeo de referência sugere terminar com "press enter" para enviar automaticamente. **Isso não foi ativado**, por segurança.
