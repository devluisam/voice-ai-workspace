# Snippets de produtividade e prompts

Gerado por `scripts/gerar-snippets.py` a partir de `snippets.json`. Edite o JSON, não este arquivo.

Para usar: segure o atalho de ditado e fale o gatilho exatamente como está escrito.
Snippets que terminam com dois-pontos esperam que você continue falando o contexto em seguida.

| # | Gatilho (fale isto) | Para quê |
|---|---|---|
| 1 | `comando melhore esse prompt` | Melhorar prompt |
| 2 | `comando estruture minha fala` | Estruturar fala em prompt |
| 3 | `comando organize minhas ideias` | Organizar ideias |
| 4 | `comando planeje o projeto` | Planejar projeto |
| 5 | `comando resuma isso` | Resumir conteúdo |
| 6 | `comando explique de forma simples` | Explicar de forma simples |
| 7 | `comando checklist de entrega` | Checklist de entrega |

## Melhorar prompt

**Gatilho:** `comando melhore esse prompt`

**Expansão** (363 caracteres):

```text
Transforme minha solicitação em um prompt profissional, completo, estruturado e altamente eficiente. Preserve minha intenção original, elimine ambiguidades, organize os requisitos, estabeleça critérios de qualidade e defina entregáveis verificáveis. Complete lacunas com decisões técnicas justificadas e não invente requisitos que alterem o objetivo. Solicitação:
```

## Estruturar fala em prompt

**Gatilho:** `comando estruture minha fala`

**Expansão** (572 caracteres):

```text
O texto a seguir foi ditado por voz e pode conter erros, repetições, frases incompletas e mudanças de ideia. Interprete minha intenção final e reescreva como um prompt estruturado com: contexto, objetivo principal, requisitos funcionais, requisitos técnicos, direção visual, tecnologias recomendadas, estratégia de implementação, restrições, critérios de qualidade, testes e validações, entregáveis e critérios de conclusão (omita seções que não se aplicam). Marque com [CONFIRMAR] o que for suposição sua. Mostre o prompt e espere minha aprovação antes de executar. Fala:
```

## Organizar ideias

**Gatilho:** `comando organize minhas ideias`

**Expansão** (355 caracteres):

```text
Organize as ideias soltas que vou falar a seguir. Agrupe por tema, remova repetições, identifique o que é decisão, o que é dúvida e o que é tarefa, e ordene por prioridade e dependência. Entregue: um resumo de três linhas, os temas em tópicos, a lista de tarefas com próximo passo concreto para cada uma e as perguntas que ainda preciso responder. Ideias:
```

## Planejar projeto

**Gatilho:** `comando planeje o projeto`

**Expansão** (384 caracteres):

```text
Crie um plano de projeto para o que vou descrever. Inclua objetivo e critério de sucesso, escopo e fora de escopo, fases com entregáveis verificáveis, estimativa de esforço por fase, dependências, riscos com plano de mitigação, decisões técnicas a tomar e o primeiro passo que posso executar hoje. Seja realista com prazos para uma pessoa trabalhando sozinha com apoio de IA. Projeto:
```

## Resumir conteúdo

**Gatilho:** `comando resuma isso`

**Expansão** (288 caracteres):

```text
Resuma o conteúdo a seguir em português do Brasil. Comece com a ideia central em uma frase, depois os pontos principais em tópicos curtos, os números e fatos relevantes, as decisões ou ações necessárias e o que ficou em aberto. Não acrescente informações que não estão no texto. Conteúdo:
```

## Explicar de forma simples

**Gatilho:** `comando explique de forma simples`

**Expansão** (338 caracteres):

```text
Explique o assunto a seguir como se eu fosse um estudante de Engenharia de Software no início do curso: comece pela intuição com uma analogia do dia a dia, depois o conceito técnico correto, um exemplo prático em código quando fizer sentido, os erros comuns e como verificar se entendi. Seja direto e evite jargão sem explicação. Assunto:
```

## Checklist de entrega

**Gatilho:** `comando checklist de entrega`

**Expansão** (461 caracteres):

```text
Antes de considerar esta tarefa concluída, verifique e me mostre com evidências: build de produção passa; testes, lint e checagem de tipos passam; a funcionalidade foi testada de verdade no navegador ou terminal; não há segredos, senhas ou tokens no código nem no histórico; README e variáveis de ambiente estão documentados; o layout funciona em celular e desktop; mudanças foram commitadas com mensagem clara. Liste o que não foi possível verificar e por quê.
```
