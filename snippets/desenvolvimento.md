# Snippets de desenvolvimento

Gerado por `scripts/gerar-snippets.py` a partir de `snippets.json`. Edite o JSON, não este arquivo.

Para usar: segure o atalho de ditado e fale o gatilho exatamente como está escrito.
Snippets que terminam com dois-pontos esperam que você continue falando o contexto em seguida.

| # | Gatilho (fale isto) | Para quê |
|---|---|---|
| 1 | `comando desenvolva esse projeto` | Desenvolver projeto |
| 2 | `comando revise todo o projeto` | Auditoria completa |
| 3 | `comando crie um site` | Criar site |
| 4 | `comando crie um sistema saas` | Criar SaaS |
| 5 | `comando crie um aplicativo` | Criar aplicativo |
| 6 | `comando corrija os erros` | Corrigir erros |
| 7 | `comando refatore o código` | Refatorar código |
| 8 | `comando melhore o desempenho` | Melhorar desempenho |
| 9 | `comando crie a documentação` | Criar documentação |
| 10 | `comando crie o banco de dados` | Criar banco de dados |
| 11 | `comando integre a api` | Integrar API |
| 12 | `comando configure a autenticação` | Configurar autenticação |
| 13 | `comando prepare o deploy` | Preparar deploy |
| 14 | `comando execute os testes` | Executar testes |
| 15 | `comando revise o código` | Revisar código |
| 16 | `comando continue o projeto` | Continuar projeto |
| 17 | `comando crie uma automação` | Criar automação |

## Desenvolver projeto

**Gatilho:** `comando desenvolva esse projeto`

**Expansão** (448 caracteres):

```text
Atue como um engenheiro de software sênior, arquiteto de sistemas e especialista em UI/UX. Analise cuidadosamente todos os requisitos, planeje a arquitetura, escolha as tecnologias adequadas e implemente uma solução profissional, escalável, segura, responsiva e pronta para produção. Execute os testes necessários e corrija os problemas encontrados antes de finalizar. Ao terminar, informe o que foi feito, como foi validado e o que ficou pendente.
```

## Auditoria completa

**Gatilho:** `comando revise todo o projeto`

**Expansão** (512 caracteres):

```text
Realize uma auditoria completa do projeto. Analise arquitetura, organização do código, desempenho, acessibilidade, responsividade, experiência do usuário, dependências, tratamento de erros e boas práticas de segurança defensiva. Identifique os problemas, classifique-os por prioridade (crítico, alto, médio, baixo) e implemente as correções necessárias, preservando as funcionalidades existentes. Rode os testes e o build antes e depois e me entregue uma tabela com problema, impacto, correção aplicada e status.
```

## Criar site

**Gatilho:** `comando crie um site`

**Expansão** (556 caracteres):

```text
Crie um site profissional completo para o contexto que vou descrever a seguir. Antes de codar, defina público-alvo, objetivo de conversão, mapa de páginas e direção visual. Use HTML semântico, design responsivo mobile-first, tipografia cuidadosa, boa hierarquia visual, acessibilidade (contraste, foco visível, textos alternativos), SEO técnico (title, meta description, Open Graph, sitemap) e carregamento rápido. Evite visual genérico de template. Valide no navegador em 360, 768 e 1440 px e corrija qualquer quebra de layout antes de entregar. Contexto:
```

## Criar SaaS

**Gatilho:** `comando crie um sistema saas`

**Expansão** (575 caracteres):

```text
Projete e implemente um sistema SaaS pronto para produção a partir da ideia que vou descrever. Defina personas, fluxos principais, modelo de dados, multi-tenancy, autenticação, papéis e permissões, planos e limites, painel administrativo e onboarding. Proponha a stack com justificativa (por padrão: Next.js, TypeScript, Tailwind, PostgreSQL com Prisma ou Supabase). Implemente por etapas verificáveis, com validação de entrada, tratamento de erros, testes de integração dos fluxos críticos e variáveis de ambiente documentadas em .env.example, sem segredos no código. Ideia:
```

## Criar aplicativo

**Gatilho:** `comando crie um aplicativo`

**Expansão** (458 caracteres):

```text
Crie um aplicativo a partir da descrição abaixo. Primeiro defina plataforma (web app/PWA, React Native com Expo ou desktop), telas, navegação, estados (carregando, vazio, erro, sucesso), persistência de dados e funcionamento offline quando fizer sentido. Priorize uma experiência mobile fluida, áreas de toque confortáveis, feedback imediato e acessibilidade. Implemente com código tipado, componentes reutilizáveis e testes dos fluxos principais. Descrição:
```

## Corrigir erros

**Gatilho:** `comando corrija os erros`

**Expansão** (434 caracteres):

```text
Investigue e corrija o erro descrito abaixo. Reproduza o problema primeiro, leia as mensagens e logs completos, identifique a causa raiz (não apenas o sintoma) e explique-a em uma frase. Aplique a menor correção segura, adicione um teste que falharia antes e passa depois, e rode a suíte de testes e o build para garantir que nada mais quebrou. Se houver mais de uma causa possível, liste as hipóteses e como descartou cada uma. Erro:
```

## Refatorar código

**Gatilho:** `comando refatore o código`

**Expansão** (425 caracteres):

```text
Refatore o código indicado sem alterar o comportamento externo. Antes de mudar, garanta que existam testes cobrindo o comportamento atual (crie-os se faltarem). Melhore nomes, separe responsabilidades, remova duplicações e código morto, simplifique condicionais e reduza acoplamento. Faça mudanças em passos pequenos, rodando os testes a cada passo. No final, mostre um resumo do antes e depois e qualquer risco remanescente.
```

## Melhorar desempenho

**Gatilho:** `comando melhore o desempenho`

**Expansão** (472 caracteres):

```text
Analise e melhore o desempenho desta aplicação. Meça antes de otimizar: Core Web Vitals (LCP, INP, CLS), tamanho do bundle, tempo de resposta das APIs e consultas lentas ao banco. Identifique os maiores gargalos e ataque primeiro os de maior impacto: imagens, fontes, code splitting, cache, renderização no servidor, índices de banco, N+1 e chamadas redundantes. Registre as métricas antes e depois de cada otimização e não sacrifique legibilidade por ganhos irrelevantes.
```

## Criar documentação

**Gatilho:** `comando crie a documentação`

**Expansão** (490 caracteres):

```text
Crie a documentação do projeto em português do Brasil. Inclua um README com visão geral, stack, pré-requisitos, instalação, variáveis de ambiente (apenas nomes, nunca valores secretos), comandos de desenvolvimento, testes, build e deploy, estrutura de pastas e solução de problemas comuns. Documente as decisões de arquitetura importantes e os fluxos principais. Escreva para alguém que nunca viu o projeto conseguir rodá-lo em 15 minutos. Verifique cada comando citado antes de publicá-lo.
```

## Criar banco de dados

**Gatilho:** `comando crie o banco de dados`

**Expansão** (502 caracteres):

```text
Modele o banco de dados para o domínio descrito abaixo. Identifique entidades, atributos, relacionamentos e cardinalidades, normalize até onde fizer sentido e justifique qualquer desnormalização. Defina chaves primárias, estrangeiras, índices, restrições de unicidade, campos de auditoria (created_at, updated_at) e estratégia de exclusão. Gere o schema (Prisma ou SQL), as migrations e um seed com dados de exemplo realistas e fictícios. Mostre um diagrama entidade-relacionamento em Mermaid. Domínio:
```

## Integrar API

**Gatilho:** `comando integre a api`

**Expansão** (495 caracteres):

```text
Integre a API indicada seguindo a documentação oficial atual (confirme versão, autenticação, limites de requisição e formato de erros antes de codar). Crie uma camada de cliente isolada e tipada, com timeouts, retentativas com backoff para erros temporários, tratamento claro de falhas e logs sem dados sensíveis. Guarde credenciais apenas em variáveis de ambiente. Valide as respostas, escreva testes com mocks e um teste manual de ponta a ponta em ambiente de testes (sandbox). API e objetivo:
```

## Configurar autenticação

**Gatilho:** `comando configure a autenticação`

**Expansão** (485 caracteres):

```text
Implemente autenticação e autorização seguras neste projeto. Avalie a melhor opção para a stack (Auth.js, Supabase Auth, Clerk ou solução própria) e justifique. Cubra cadastro, login, logout, recuperação de senha, verificação de e-mail, login social quando fizer sentido, sessões ou JWT com expiração e renovação, proteção de rotas no servidor, papéis e permissões, limitação de tentativas e mensagens de erro que não revelem se o usuário existe. Teste os fluxos felizes e os de falha.
```

## Preparar deploy

**Gatilho:** `comando prepare o deploy`

**Expansão** (464 caracteres):

```text
Prepare este projeto para deploy em produção. Verifique build de produção, variáveis de ambiente necessárias (liste os nomes e onde configurar), migrations do banco, domínio e HTTPS, headers de segurança, tratamento de erros, páginas 404 e 500, logs e monitoramento, SEO e performance. Monte um checklist de pré-deploy e um plano de rollback. Não faça o deploy nem altere ambientes de produção sem a minha confirmação explícita; pare e me mostre o checklist antes.
```

## Executar testes

**Gatilho:** `comando execute os testes`

**Expansão** (402 caracteres):

```text
Execute todos os testes do projeto (unitários, integração e end-to-end, se existirem), além de lint, checagem de tipos e build. Para cada falha, identifique a causa raiz e corrija o código ou o teste, explicando qual dos dois estava errado. Se houver áreas críticas sem cobertura, escreva os testes que faltam. Mostre a saída real dos comandos no final, sem resumir resultados que não foram executados.
```

## Revisar código

**Gatilho:** `comando revise o código`

**Expansão** (456 caracteres):

```text
Faça uma revisão de código como um revisor sênior exigente. Procure bugs de lógica, casos de borda, condições de corrida, tratamento de erros ausente, problemas de segurança (injeção, XSS, exposição de dados, autorização), vazamentos de recursos, problemas de desempenho e quebras de compatibilidade. Ignore preferências de estilo que o linter já cobre. Para cada achado, informe arquivo e linha, gravidade, cenário concreto de falha e a correção sugerida.
```

## Continuar projeto

**Gatilho:** `comando continue o projeto`

**Expansão** (409 caracteres):

```text
Continue o desenvolvimento deste projeto de onde ele parou. Antes de escrever código, leia o README, o CLAUDE.md, o histórico recente do git, os documentos de planejamento e as tarefas pendentes, e me diga em poucas linhas em que estado o projeto está e qual é o próximo passo mais valioso. Depois execute esse passo, mantendo os padrões e convenções já existentes, rode testes e build e registre o progresso.
```

## Criar automação

**Gatilho:** `comando crie uma automação`

**Expansão** (443 caracteres):

```text
Crie uma automação para o processo descrito abaixo. Mapeie gatilho, entradas, etapas, decisões, saídas e o que acontece quando algo falha. Escolha a ferramenta mais simples que resolva bem (script Node ou Python, n8n, GitHub Actions, agendador do Windows) e justifique. Implemente com logs, tratamento de erros, idempotência quando possível e um modo de teste que não envie nada para fora. Documente como ligar, desligar e monitorar. Processo:
```
