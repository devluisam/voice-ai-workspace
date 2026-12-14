# Guia rápido

## O básico (90% do tempo)

1. Clique onde quer escrever (WhatsApp Web, Gmail, ChatGPT, VS Code, terminal).
2. **Segure Ctrl + Win**, fale normalmente e solte. O texto aparece já pontuado.
3. Errou ou mudou de ideia? Fale "não, na verdade..." e continue: a Wispr mantém só a versão final.
4. O texto sumiu ou colou no lugar errado? **Alt + Shift + Z** cola de novo a última transcrição.
5. Revise e envie você mesmo. Nada é enviado sozinho.

Para falas longas (explicar um projeto inteiro): **Ctrl + Win + Espaço** inicia o mãos livres; aperte de novo para parar.

## Transformar uma ideia em prompt profissional

No Claude Code:

```text
/voice-to-prompt  ← digite isso, depois segure Ctrl+Win e explique a ideia do seu jeito
```

O Claude devolve o prompt estruturado e pergunta se pode executar. Responda "pode executar".

Em qualquer outra IA: segure Ctrl+Win e diga **"comando estruture minha fala"**, seguido da ideia.

## Snippets mais úteis (fale exatamente assim)

| Diga | Vira |
|---|---|
| comando desenvolva esse projeto | Briefing de engenheiro sênior para implementar com testes |
| comando revise todo o projeto | Auditoria completa priorizada |
| comando continue o projeto | Retomar de onde parou, lendo README e git antes |
| comando corrija os erros | Investigação de causa raiz com teste de regressão |
| comando melhore esse design | Direção de arte com UI/UX |
| comando melhore esse prompt | Reescrita do seu pedido como prompt profissional |
| comando estruture minha fala | Sua fala vira prompt com as 12 seções |
| comando responda o cliente | Resposta cordial pronta para revisar |
| comando gere uma proposta comercial | Proposta com escopo, prazos e [PREENCHER] |
| comando checklist de entrega | Lista do que verificar antes de dizer "pronto" |

Lista completa (34): `snippets\desenvolvimento.md`, `design.md`, `negocios.md` e `produtividade.md`.

Os que terminam em dois-pontos (crie um site, crie um SaaS, responda o cliente...) esperam que você **continue falando** o contexto na mesma gravação.

## Exemplos reais de uso

- **WhatsApp:** Ctrl+Win → "Oi, tudo bem? Terminei o manual do painel, te mando o link ainda hoje." → solte, revise, envie.
- **Claude Code:** Ctrl+Win → "comando corrija os erros: o build do Next.js quebra com erro de hydration na página de agenda" → Enter.
- **Gmail:** Ctrl+Win + Espaço → dite o e-mail inteiro → Ctrl+Win + Espaço → revise.
- **Terminal:** dite só texto (mensagem de commit, descrição). Comandos ditados nunca rodam sozinhos: confira antes de teclar Enter.

## Se a Wispr acabar ou ficar sem palavras

| Situação | Use |
|---|---|
| Dentro do Claude Code | Segure **Espaço** (ditado nativo, gratuito, não gasta tokens) |
| Qualquer app, com internet | **Win + H** (Windows, gratuito) |
| Qualquer app, sem internet ou com assunto sigiloso | Abra o **Handy** e use **Ctrl + Alt + Espaço** (100% local) |

## Quando algo der errado

| Problema | Solução |
|---|---|
| Não grava nada | Confira o microfone em Wispr → Settings → General → Microphone e em Configurações do Windows → Privacidade → Microfone |
| Layout do teclado mudou sozinho (ç virou ;) | Foi Win+Ctrl+Espaço ou Alt+Shift. Volte com Win+Espaço e veja `ATALHOS.md` |
| Termo técnico sai errado sempre | Wispr → Dictionary → Add new (ou acrescente ao CSV e reimporte) |
| Claude Code não reconhece a voz | Rode `/voice`. Se disser que precisa de login, rode `claude auth login` |
| Claude Code começou a responder em outro idioma ou quer desfazer tudo | `scripts\restaurar-claude-settings.ps1 -DesligarVoz` |
| Quer ver o estado geral | `powershell -ExecutionPolicy Bypass -File scripts\diagnostico.ps1` |
