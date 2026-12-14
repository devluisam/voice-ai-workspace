# Voz → prompt profissional

Fluxo para falar uma ideia do jeito que vier à cabeça e receber um prompt estruturado, pronto para o Claude Code (ou outra IA) executar.

## Por que existe

A Wispr Flow limpa a fala (pontuação, vícios, autocorreção "não, na verdade..."), mas **não reorganiza** a ideia em requisitos. O recurso que faria isso na Wispr é o Command Mode, que só existe nos planos pagos. A solução gratuita é a skill `voice-to-prompt` do Claude Code, instalada em `%USERPROFILE%\.claude\skills\voice-to-prompt\SKILL.md`.

## Três jeitos de usar

### 1. Dentro do Claude Code (recomendado)

1. No Claude Code, digite `/voice-to-prompt ` (com espaço no fim).
2. Dite a ideia com **Ctrl+Win** (Wispr) ou segurando **Espaço** (voz nativa do Claude Code, modo hold).
3. Tecle **Enter**. O Claude mostra "Entendi assim:", o prompt completo, os itens `[CONFIRMAR]` e pergunta se pode executar.
4. Responda "pode executar", "ajuste X" ou "salve em arquivo". Prompts salvos vão para `prompts\gerados\`.

Nada é executado antes da sua confirmação.

### 2. Snippet em qualquer app (ChatGPT, Cursor, Gemini)

Segure Ctrl+Win e diga **"comando estruture minha fala"**, depois continue falando a ideia. A Wispr cola as instruções de estruturação seguidas da sua fala. Envie para a IA que quiser.

### 3. Prompt mestre

Cole o conteúdo de [`prompt-mestre.md`](prompt-mestre.md) nas instruções personalizadas do ChatGPT, de um Projeto do Claude ou das Rules do Cursor. A partir daí, qualquer fala ditada que comece com "estruture:" vira prompt automaticamente.

## As 12 seções (só as que se aplicam)

1. Contexto
2. Objetivo principal
3. Requisitos funcionais
4. Requisitos técnicos
5. Direção visual
6. Tecnologias recomendadas
7. Estratégia de implementação
8. Restrições
9. Critérios de qualidade
10. Testes e validações
11. Entregáveis
12. Critérios de conclusão

Mais **Perguntas em aberto** (até 3) quando faltar algo essencial.

## Regras que a skill segue

- Vale a **última versão** quando você muda de ideia no meio da fala.
- Corrige termos técnicos mal transcritos (taiuind → Tailwind, versel → Vercel, cloud code → Claude Code).
- Não acrescenta requisitos que mudem o objetivo. Toda suposição vem marcada com `[CONFIRMAR]`.
- Sempre inclui a restrição "não publicar, enviar, fazer deploy, pagar ou apagar sem confirmação".
- Remove senhas, tokens e dados de terceiros que apareçam na fala.

## Teste real feito em 14/12/2026

Fala de entrada, ditada de propósito com bagunça:

> tipo assim eu quero fazer um site pra uma barbearia né a royal barbershop, aí tem que ter agendamento, não, na verdade o agendamento é pelo whatsapp mesmo, só um botão, e tem que ser bonito tipo escuro com dourado, usa next js e taiuind, e coloca as fotos dos cortes e os preços, ah e tem que aparecer no google, seo essas coisa, e depois sobe na versel

Resultado: prompt com as 12 seções, agendamento corretamente reduzido a um botão de WhatsApp, "Next.js", "Tailwind CSS" e "Vercel" corrigidos, 9 suposições marcadas com `[CONFIRMAR]`, 3 perguntas em aberto (número do WhatsApp, endereço e fotos reais) e **nenhuma ação executada**.
