# Voice AI Workspace

Estação de trabalho por voz para desenvolvimento, prompts e comunicação profissional em português do Brasil, no Windows 11.

**Ideia central:** você explica o que quer em voz alta, do seu jeito, e recebe um texto limpo ou um prompt profissional pronto para o Claude Code. Nada é enviado nem executado sem você revisar.

## Componentes

| Camada | Ferramenta | Papel |
|---|---|---|
| Ditado principal | **Wispr Flow** 1.6.1818 | Ditado em qualquer app, com limpeza de fala, dicionário e snippets |
| Dentro do Claude Code | **Voz nativa** (`/voice`, modo hold) | Segurar Espaço para ditar no prompt, grátis |
| Fala → prompt | **Skill `voice-to-prompt`** | Reorganiza a fala nas 12 seções e pede aprovação |
| Reserva offline | **Handy** 0.10.3 | Ditado 100% local e ilimitado (Parakeet/Whisper) |
| Reserva imediata | **Win + H** | Digitação por voz do Windows |

## Comece por aqui

No Windows, o ícone **Ditado por Voz** da área de trabalho abre um painel com tudo: checklist pós-instalação, Wispr Flow, Handy, dicionário, snippets, teste de ditado e diagnóstico. Para recriar o ícone, veja `scripts/painel-voz.ps1`.

1. [`GUIA-RAPIDO.md`](GUIA-RAPIDO.md): como usar no dia a dia.
2. [`ATALHOS.md`](ATALHOS.md): todos os atalhos e conflitos conhecidos.
3. [`configuracoes/instrucoes.md`](configuracoes/instrucoes.md): configuração passo a passo e comparativo das alternativas.
4. [`relatorios/validacao-final.md`](relatorios/validacao-final.md): o que foi testado e o que falta.

## Estrutura

```text
Voice-AI-Workspace/
├── README.md, GUIA-RAPIDO.md, ATALHOS.md
├── dicionario/
│   ├── dicionario-wispr-flow.csv            891 entradas (519 termos + 372 correções), formato oficial de importação
│   ├── dicionario-wispr-flow-essencial.csv  200 entradas prioritárias
│   ├── termos-tecnicos.md                   termos por categoria, com pronúncia e erros comuns
│   └── privado/                             nomes de clientes (só no PC, fora do Git)
├── snippets/
│   ├── snippets.json                        FONTE ÚNICA (editar aqui)
│   ├── desenvolvimento.md, design.md, negocios.md, produtividade.md   (gerados)
│   └── snippets-wispr.csv                   gatilho,expansão (gerado)
├── prompts/
│   ├── voice-to-prompt.md                   fluxo fala → prompt
│   ├── prompt-mestre.md                     instruções personalizadas p/ ChatGPT, Claude.ai, Cursor
│   └── gerados/                             prompts salvos pela skill
├── configuracoes/instrucoes.md
├── scripts/
│   ├── painel-voz.ps1                       painel aberto pelo ícone da área de trabalho
│   ├── gerar-icone.py, voz.ico              ícone do atalho
│   ├── diagnostico.ps1                      estado geral (só leitura)
│   ├── copiar-snippets.ps1                  ajuda a cadastrar os snippets na Wispr
│   ├── restaurar-claude-settings.ps1        desfaz a configuração de voz do Claude Code
│   ├── configurar-handy.py                  aplica atalho, idioma e palavras no Handy
│   ├── gerar-snippets.py                    regenera os .md e o CSV a partir do JSON
│   ├── validar-dicionario.py                valida os CSV antes de importar
│   └── teste-ditado.html                    página offline que mede a precisão do ditado
├── backups/                                 cópias do settings.json do Claude Code e do Handy
└── relatorios/validacao-final.md
```

## Manutenção

| Quero... | Faça |
|---|---|
| Adicionar um termo | Acrescente uma linha no CSV, rode `python scripts\validar-dicionario.py` e reimporte (ou adicione direto na Wispr: Dictionary → Add new) |
| Criar ou alterar um snippet | Edite `snippets\snippets.json`, rode `python scripts\gerar-snippets.py` e atualize na Wispr |
| Desfazer a voz no Claude Code | `scripts\restaurar-claude-settings.ps1 -DesligarVoz` |
| Ver se está tudo em ordem | `scripts\diagnostico.ps1` |
| Desinstalar | Configurações → Aplicativos → Wispr Flow / Handy → Desinstalar |

## Segurança e privacidade

- Nenhum arquivo daqui contém senha, token, credencial ou dado pessoal de terceiros.
- Nenhuma ferramenta aperta Enter sozinha, nenhum microfone fica gravando direto, nenhum comando ditado é executado automaticamente.
- Wispr Flow e a voz do Claude Code processam o áudio na nuvem. Para assuntos sigilosos, use o Handy (local).
