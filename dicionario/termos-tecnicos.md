# Dicionário de termos técnicos para ditado por voz (Wispr Flow)

Dicionário pessoal de um desenvolvedor brasileiro que fala português do Brasil e usa muitos termos técnicos em inglês (sites, apps, SaaS, automações e produtos digitais com IA).

## Resumo

- **Termos (grafia correta, 1 coluna):** 519
- **Correções (`erro,grafia_correta`, 2 colunas):** 372
- **Total de linhas em `dicionario-wispr-flow.csv`:** 891 (limite do app: 1.000)
- **Total de linhas em `dicionario-wispr-flow-essencial.csv`:** 200 (105 termos + 95 correções)
- **Erros conhecidos que de propósito NÃO viraram correção:** 51 (marcados como *não corrigido* nas tabelas)

## Por que a pronúncia não está no CSV

O formato oficial de importação do Wispr Flow aceita só **1 coluna** (o termo com a grafia correta) ou **2 colunas** (`erro_de_reconhecimento,grafia_correta`), sem cabeçalho. Linhas com mais de 2 colunas são ignoradas. Por isso a pronúncia aproximada e as observações ficam só neste documento, como referência; o app aprende a partir do termo e das correções.

## Como importar

1. No Wispr Flow, abra **Dictionary** e use a opção de importar CSV.
2. Importe `dicionario-wispr-flow.csv` (completo). Se perceber que termos importantes não estão sendo reconhecidos, importe só `dicionario-wispr-flow-essencial.csv` (até 200 linhas, os termos e erros mais prováveis).
3. Antes de importar depois de qualquer edição, rode `python scripts\validar-dicionario.py`.

## Regras de segurança adotadas

- **Nenhuma correção usa palavra comum como "erro".** Palavras e expressões que aparecem em conversa normal (ex.: *reação*, *próximo*, *nuvem*, *cursor*, *vento*, *chamar*, *ramo*, *galho*, *empurrar*, *puxar*, *lead*, *super base*, *local host*) nunca são trocadas automaticamente, porque a correspondência do app é por palavra inteira e sem diferenciar maiúsculas: uma correção assim estragaria frases comuns.
- **Na dúvida, sem correção.** Quando um erro plausível também pode ser uma frase legítima (ex.: *o auth* = "o Auth", *o llama* = "o Llama", *vê esse code*, *check out* em hospedagem, *no code* = "no código"), ele fica só documentado aqui.
- **Exceção documentada:** `cloud code,Claude Code` é corrigido porque o usuário usa Claude Code o dia todo e quase nunca diz "cloud code" com outro sentido. Também foram revisadas e aceitas `open ai,OpenAI` e `nuvem shop,Nuvemshop` (só aparecem como nome de produto). "cloud" e "nuvem" sozinhas nunca são corrigidas.
- **Junções de palavra composta:** correções como `dash board,dashboard`, `web hook,webhook` ou `road map,roadmap` só juntam as partes de um termo em inglês, sem trocar letras; não mudam o sentido de nenhuma frase em português e são aceitas pelo validador.
- **Sem correções só de maiúsculas/minúsculas** (ex.: `vercel,Vercel`): seriam inúteis, porque o app já ignora a caixa. Para acertar a grafia basta o termo de 1 coluna.
- **Sem duplicatas:** a primeira coluna (termo ou erro) é única no arquivo, comparada sem diferenciar maiúsculas.
- **Limites do app respeitados:** UTF-8 sem BOM, fim de linha CRLF, sem cabeçalho, no máximo 2 colunas, até 60 caracteres por valor, até 1.000 linhas.
- **Prioridade:** como cada ditado usa no máximo 200 entradas por lista, os termos essenciais e seus erros mais prováveis vêm primeiro no CSV completo e formam o CSV essencial.
- **Sem dados pessoais:** nada de e-mail, telefone ou endereço; só nomes de projetos e marcas.

Legenda: **negrito** no termo = está no CSV essencial; ★ depois de um erro = essa correção também está no CSV essencial; erros sem "(não corrigido)" estão no CSV completo. Pronúncia escrita do jeito que se fala no Brasil (sílaba tônica com acento).

## Inteligência artificial (96 termos)

| Termo | Pronúncia aproximada (pt-BR) | Erros comuns de reconhecimento | Observação |
|---|---|---|---|
| **Claude** | "clóud" | `claud` ★, `cloud` (não corrigido), `Cláudio` (não corrigido) | "cloud" e "Cláudio" são palavras comuns: sem correção automática |
| **Claude Code** | "clóud côud" | `cloud code` ★, `claud code`, `clóud code` | exceção documentada: "cloud code" é corrigido porque o usuário usa Claude Code o dia todo |
| Claude Opus | "clóud ôu-pus" | — | — |
| Claude Sonnet | "clóud só-net" | — | — |
| Claude Haiku | "clóud rái-cu" | — | — |
| CLAUDE.md | "clóud ponto ême-dê" | `cloud md`, `claude md` | arquivo de instruções do Claude Code |
| **Anthropic** | "ân-thró-pic" | `antropic` ★, `antrópic` | — |
| Opus | "ôu-pus" | — | palavra latina comum: só termo |
| Sonnet | "só-net" | `soneto` (não corrigido) | "soneto" é palavra do português |
| Haiku | "rái-cu" | `haicai` (não corrigido) | "haicai" é palavra do português |
| Fable | "fêi-bol" | `fábula` (não corrigido) | — |
| **ChatGPT** | "tchét dji-pi-tí" | `chat gpt` ★, `chat g p t`, `chat jpt`, `chat gepeto` (não corrigido) | "chat gepeto" é apelido falado de propósito |
| GPT | "dji-pi-tí" | `g p t`, `gepeto` (não corrigido) | — |
| **Codex** | "cô-déks" | `códex` (não corrigido), `codecs` (não corrigido) | "codecs" é outro termo técnico |
| **OpenAI** | "ôu-pen êi-ái" | `open ai` ★, `open a i` | "open ai" revisado: não aparece em conversa comum |
| **Gemini** | "djé-mi-nai" | `gêmeos` (não corrigido) | — |
| Google AI Studio | "gú-gol êi-ái stú-dio" | — | — |
| **Cursor** | "kêr-sor" | — | palavra comum (cursor do mouse): só termo |
| Windsurf | "uínd-sârf" | `wind surf` | — |
| GitHub Copilot | "guit-râb cô-pái-lot" | — | — |
| Copilot | "cô-pái-lot" | `co pilot`, `copiloto` (não corrigido) | "copiloto" é palavra do português |
| **MCP** | "ême-cê-pê" | `m c p` ★ | Model Context Protocol |
| MCP server | "ême-cê-pê sêr-ver" | — | — |
| **LLM** | "éli-éli-ême" | `l l m` ★ | — |
| **RAG** | "rég" | `reg` (não corrigido) | — |
| **embeddings** | "im-bé-dings" | `embedings` ★, `imbeddings` | — |
| tokens | "tôu-quens" | — | — |
| skills | "squíls" | — | — |
| **subagents** | "sâb-êi-djents" | `sub agents` ★ | — |
| workflows | "uârk-flôus" | `work flows` | — |
| workflow | "uârk-flôu" | `work flow` | — |
| context window | "cón-tékst uín-dou" | — | — |
| prompt | "prómpt" | — | — |
| prompt engineering | "prómpt én-dji-ní-rin" | — | — |
| fine-tuning | "fáin tiú-nin" | `fine tuning` | — |
| **Ollama** | "ô-lá-ma" | `olama` ★, `o llama` (não corrigido) | "o llama" seria "o Llama" (artigo + modelo): sem correção |
| Llama | "lá-ma" | `lhama` (não corrigido) | "lhama" é palavra do português |
| Mistral | "mis-trál" | — | — |
| Groq | "gróc" | `grok` (não corrigido) | "Grok" é outro produto (xAI) |
| Grok | "gróc" | — | — |
| **Hugging Face** | "râ-guin fêiss" | `hugin face` ★, `haggin face` | — |
| **LangChain** | "léng-tchêin" | `lang chain` ★, `leng chain` | — |
| LangGraph | "léng-gréf" | `lang graph` | — |
| LlamaIndex | "lá-ma ín-deks" | `llama index` | — |
| vector database | "véc-tor dêi-ta-bêiss" | — | — |
| pgvector | "pê-gê véc-tor" | `pg vector` | — |
| Pinecone | "páin-côun" | `pine cone` | — |
| ChromaDB | "crô-ma dê-bê" | `chroma db` | — |
| Whisper | "uís-per" | `uisper` | — |
| **Wispr Flow** | "uís-per flôu" | `whisper flow` ★, `wisper flow`, `uisper flow` | app de ditado usado pelo usuário |
| agentes | "a-jên-tis" | — | — |
| tool use | "túl iús" | — | — |
| function calling | "fânk-shon có-lin" | — | — |
| system prompt | "sís-tem prómpt" | — | — |
| few-shot | "fiú-shót" | `few shot` | — |
| zero-shot | "zí-rou shót" | `zero shot` (não corrigido) | "zero shot" pode aparecer em outro contexto: só termo |
| chain of thought | "tchêin óv thót" | — | — |
| hallucination | "ra-lu-si-nêi-shon" | — | em pt-BR: alucinação |
| temperature | "tém-pe-ra-tchur" | `temperatura` (não corrigido) | parâmetro do modelo |
| Perplexity | "per-plé-ksi-ti" | — | — |
| **Midjourney** | "míd-djâr-ni" | `mid journey` ★, `midjorney` | — |
| **ElevenLabs** | "i-lé-ven lébs" | `eleven labs` ★ | — |
| **n8n** | "éne-ôito-éne" | `n 8 n` ★, `ene oito ene`, `n oito n` | também chamado de "nodemation" |
| Make | "mêik" | — | plataforma de automação (antigo Integromat) |
| Zapier | "zá-pi-er" | `zappier`, `zapear` (não corrigido) | "zapear" é gíria do português |
| Stable Diffusion | "stêi-bol di-fiú-jon" | — | — |
| DALL-E | "dá-li" | `dali` (não corrigido) | "dali" é palavra do português |
| Sora | "sô-ra" | — | — |
| Runway | "rân-uêi" | — | — |
| Suno | "sú-no" | — | — |
| HeyGen | "rêi-djén" | `hey gen` | — |
| Higgsfield | "rígs-fild" | `higgs field` | — |
| NotebookLM | "nôut-buk éli-éli-ême" | `notebook lm`, `notebook l m` | — |
| API key | "êi-pi-ái quí" | — | — |
| Vercel AI SDK | "vér-sel êi-ái és-dê-cá" | — | — |
| OpenRouter | "ôu-pen ráu-ter" | `open router` | — |
| DeepSeek | "díp-sík" | `deep seek`, `dip seek` | — |
| slash command | "slésh co-ménd" | — | — |
| structured output | "strâk-tchurd áut-put" | — | — |
| benchmark | "bénch-márk" | `bench mark` | — |
| evals | "i-váls" | — | — |
| guardrails | "gárd-rêils" | `guard rails` | — |
| reranking | "ri-rén-kin" | `re ranking` | — |
| chunks | "tchânks" | — | — |
| knowledge base | "nó-ledj bêiss" | — | — |
| agentic | "êi-djén-tic" | — | — |
| vibe coding | "váib cô-din" | `vaibe coding` | — |
| Lovable | "lâ-va-bol" | — | — |
| Bolt.new | "bôult ponto niú" | `bolt new` | — |
| v0 | "vi-zí-rou" | `v zero` | — |
| Replit | "ré-plit" | — | — |
| ComfyUI | "câm-fi iú-ái" | `comfy ui` | — |
| speech-to-text | "spítch tu tékst" | `speech to text` | — |
| text-to-speech | "tékst tu spítch" | `text to speech` | — |
| Artifacts | "ár-ti-féc-ts" | — | — |
| GPU | "gê-pê-ú" | — | — |

## Frontend (97 termos)

| Termo | Pronúncia aproximada (pt-BR) | Erros comuns de reconhecimento | Observação |
|---|---|---|---|
| **React** | "ri-ékt" | `riact` ★, `reação` (não corrigido) | "reação" é palavra comum: sem correção |
| React Native | "ri-ékt nêi-tiv" | — | — |
| **Next.js** | "nékst djêi-éss" | `next js` ★, `nextjs`, `next j s`, `nekst js`, `próximo` (não corrigido) | "próximo" é palavra comum: sem correção |
| **TypeScript** | "táip-scrípt" | `type script` ★, `typescripti`, `taipe script`, `taip script` | — |
| **JavaScript** | "djá-va-scrípt" | `java script` ★, `javascripti`, `java escript` | — |
| **Tailwind** | "têil-uínd" | `tail wind` ★, `taiuind`, `tailuind`, `teilwind`, `vento` (não corrigido) | — |
| Tailwind CSS | "têil-uínd cê-ésse-ésse" | — | — |
| HTML | "agá-tê-ême-éli" | `h t m l` | — |
| CSS | "cê-ésse-ésse" | `c s s` | — |
| **shadcn/ui** | "shéd-ci-ên iú-ái" | `shad cn` ★, `shad c n`, `shadcn ui`, `chad cn`, `shad ci en` | — |
| **Framer Motion** | "frêi-mer mô-shon" | `frame motion` ★, `freimer motion` | — |
| Motion | "mô-shon" | `moção` (não corrigido) | nome atual da lib Framer Motion |
| **GSAP** | "dji-sép" | `g sap` ★, `gi sap`, `dji sap` | — |
| **ScrollTrigger** | "scról-trí-guer" | `scroll trigger` ★, `escrol trigger` | — |
| **Three.js** | "thrí djêi-éss" | `three js` ★, `threejs`, `tri js` | — |
| React Three Fiber | "ri-ékt thrí fái-ber" | `react tree fiber` | — |
| **Vite** | "víti" | — | em francês "vite" = rápido; só termo |
| Astro | "ás-tro" | — | "astro" é palavra do português: só termo |
| Vue | "viú" | `view` (não corrigido) | — |
| Vue.js | "viú djêi-éss" | `vue js` | — |
| Nuxt | "nâkst" | `nuxt js`, `naxt` | — |
| **Svelte** | "svélt" | `svelt` ★, `svelti`, `esvelte` | — |
| SvelteKit | "svélt-kit" | `svelte kit`, `svelt kit` | — |
| Remix | "ri-míks" | — | palavra comum em música: só termo |
| **Zustand** | "tsú-shtant" | `zus tand` ★ | — |
| Redux | "ri-dâks" | `ri dux`, `redax` | — |
| **TanStack** | "tén-stéc" | `tan stack` ★, `ten stack` | — |
| TanStack Query | "tén-stéc quí-ri" | — | — |
| React Query | "ri-ékt quí-ri" | — | — |
| React Hook Form | "ri-ékt rúk fórm" | — | — |
| Zod | "zód" | — | — |
| Radix UI | "rá-diks iú-ái" | — | — |
| Lucide | "lu-sáid" | — | — |
| **ESLint** | "í-és-lint" | `es lint` ★, `e s lint`, `eslinte` | — |
| Prettier | "pré-ti-er" | `pretier` | — |
| Storybook | "stó-ri-buk" | `story book` | — |
| PostCSS | "pôust cê-ésse-ésse" | `post css` | — |
| Sass | "sás" | — | — |
| hooks | "rúks" | — | — |
| **useState** | "iús stêit" | `use state` ★ | — |
| **useEffect** | "iús i-fékt" | `use effect` ★ | — |
| useMemo | "iús mé-mou" | `use memo` | — |
| useCallback | "iús cól-bék" | `use callback` | — |
| useRef | "iús réf" | `use ref` | — |
| useContext | "iús cón-tekst" | `use context` | — |
| useRouter | "iús ráu-ter" | `use router` | — |
| props | "próps" | — | — |
| **JSX** | "djêi-ésse-éks" | `j s x` ★ | — |
| TSX | "tê-ésse-éks" | `t s x` | — |
| **SSR** | "ésse-ésse-érre" | `s s r` ★ | Server-Side Rendering |
| SSG | "ésse-ésse-gê" | `s s g` | Static Site Generation |
| ISR | "í-ésse-érre" | `i s r` | Incremental Static Regeneration |
| hydration | "rai-drêi-shon" | — | em pt-BR: hidratação |
| Server Components | "sêr-ver com-pôu-nents" | — | — |
| Server Actions | "sêr-ver ék-shons" | — | — |
| use client | "iús clái-ent" | — | diretiva do Next.js |
| use server | "iús sêr-ver" | — | diretiva do Next.js |
| App Router | "ép ráu-ter" | — | — |
| page.tsx | "pêidj ponto tê-ésse-éks" | — | — |
| layout.tsx | "lêi-áut ponto tê-ésse-éks" | — | — |
| next.config.ts | "nékst con-fig ponto tê-ésse" | — | — |
| package.json | "pé-quedj ponto djêi-son" | `package json` | — |
| tsconfig.json | "tê-ésse con-fig ponto djêi-son" | `ts config` | — |
| .env | "ponto énv" | `ponto env` | — |
| .env.local | "ponto énv ponto lô-cal" | — | — |
| README | "rid-mí" | `ridmi` | — |
| Suspense | "sâs-péns" | — | — |
| DOM | "dóm" | — | — |
| Lighthouse | "láit-ráus" | `light house` | — |
| Core Web Vitals | "cór uéb vái-tals" | — | — |
| Turbopack | "târ-bo-pék" | `turbo pack` | — |
| Webpack | "uéb-pék" | `web pack` | — |
| Turborepo | "târ-bo-ré-pou" | `turbo repo` | — |
| monorepo | "mô-no-ré-pou" | `mono repo` | — |
| esbuild | "í-és-bild" | `es build` | — |
| Lenis | "lé-nis" | — | smooth scroll |
| Swiper | "suái-per" | — | — |
| Recharts | "ri-tchárts" | `re charts` | — |
| Chart.js | "tchárt djêi-éss" | `chart js` | — |
| D3.js | "dê-três djêi-éss" | `d3 js` | — |
| Mapbox | "mép-bóks" | `map box` | — |
| next/image | "nékst ímedj" | — | — |
| next-themes | "nékst thíms" | — | — |
| React Router | "ri-ékt ráu-ter" | — | — |
| Expo | "éks-pou" | — | — |
| Capacitor | "ca-pá-si-tor" | — | — |
| PWA | "pê-dáblio-á" | `p w a` | Progressive Web App |
| Service Worker | "sêr-vis uâr-quer" | — | — |
| WebGL | "uéb dji-éli" | `web gl` | — |
| shaders | "shêi-ders" | — | — |
| SVG | "ésse-vê-gê" | `s v g` | — |
| DaisyUI | "dêi-zi iú-ái" | `daisy ui` | — |
| Bootstrap | "bút-stréap" | — | — |
| styled-components | "stái-old com-pôu-nents" | `styled components` | — |
| clsx | "cê-éli-ésse-éks" | — | — |
| Sonner | "sô-ner" | — | — |
| TipTap | "tip-tép" | `tip tap` | — |

## Backend (91 termos)

| Termo | Pronúncia aproximada (pt-BR) | Erros comuns de reconhecimento | Observação |
|---|---|---|---|
| **Node.js** | "nôud djêi-éss" | `node js` ★, `nodejs`, `nodi js` | — |
| **Python** | "pái-thon" | `paiton` ★, `paython`, `píton` (não corrigido) | "píton" é palavra do português (a cobra) |
| **FastAPI** | "fést êi-pi-ái" | `fast api` ★, `fest api` | — |
| Django | "djén-gou" | `jango` (não corrigido) | "Jango" é apelido histórico (João Goulart): sem correção |
| Express | "iks-prés" | `express js`, `expresso` (não corrigido) | — |
| **NestJS** | "nést djêi-éss" | `nest js` ★, `nesti js` | — |
| **Hono** | "rôu-no" | — | — |
| **Bun** | "bân" | — | — |
| Deno | "dê-nou" | — | — |
| API | "êi-pi-ái" | `a p i` | — |
| API REST | "êi-pi-ái rést" | — | — |
| RESTful | "rést-ful" | `rest full` | — |
| **GraphQL** | "gréf quiú-éli" | `graph ql` ★, `graph q l`, `graf ql` | — |
| **tRPC** | "tí-ár-pi-cí" | `t rpc` ★, `t r p c` | — |
| gRPC | "dji-ár-pi-cí" | `g rpc` | — |
| **Prisma** | "prís-ma" | — | "prisma" é palavra do português: só termo |
| **Drizzle** | "drí-zol" | — | — |
| **PostgreSQL** | "pôust-grés quiú-éli" | `post gres` ★, `postgre sql`, `post gre sql`, `postgres sql`, `postgree` | — |
| Postgres | "pôust-grés" | — | — |
| **MySQL** | "mái és-quiú-éli" | `my sql` ★, `mai sql` | — |
| **SQLite** | "és-quiú-láit" | `sql lite` ★, `sequel lite`, `s q lite` | — |
| SQL | "és-quiú-éli" | — | — |
| **MongoDB** | "món-gou dê-bê" | `mongo db` ★, `mongo d b` | — |
| **Supabase** | "súpa-bêiss" | `superbase` ★, `supa base`, `supabeis`, `super base` (não corrigido) | "super base" pode ser "super base de clientes": sem correção |
| Supabase Auth | "súpa-bêiss óth" | — | — |
| Supabase Storage | "súpa-bêiss stó-redj" | — | — |
| Edge Functions | "édj fânk-shons" | — | — |
| RLS | "érre-éli-ésse" | `r l s` | Row Level Security |
| **Firebase** | "fáir-bêiss" | `fire base` ★ | — |
| Firestore | "fáir-stór" | `fire store` | — |
| **Redis** | "ré-dis" | `rédis` ★ | — |
| Upstash | "âp-stésh" | `up stash` | — |
| **Docker** | "dó-quer" | `doquer` ★, `dóquer` | — |
| Docker Compose | "dó-quer com-pôuz" | — | — |
| **Dockerfile** | "dó-quer-fáil" | `docker file` ★ | — |
| **webhook** | "uéb-ruk" | `web hook` ★ | — |
| webhooks | "uéb-ruks" | `web hooks` | — |
| **JWT** | "djêi-dáblio-tí" | `j w t` ★ | — |
| OAuth | "ôu-óth" | `o auth` (não corrigido) | "o auth" seria "o Auth" (artigo + módulo): sem correção |
| NextAuth | "nékst óth" | `next auth` | — |
| Auth.js | "óth djêi-éss" | `auth js` | — |
| Clerk | "clârk" | — | — |
| middleware | "míd-ol-uér" | `middle ware` | — |
| endpoint | "énd-póint" | `end point` | — |
| endpoints | "énd-póints" | `end points` | — |
| CRUD | "crâd" | — | — |
| ORM | "ô-érre-ême" | `o r m` | — |
| migration | "mai-grêi-shon" | — | — |
| seed | "síd" | — | — |
| schema | "squí-ma" | `esquema` (não corrigido) | "esquema" é palavra do português |
| queue | "quiú" | — | — |
| cron | "crón" | — | — |
| cron job | "crón djób" | — | — |
| WebSocket | "uéb-só-quet" | `web socket` | — |
| Socket.IO | "só-quet ái-ôu" | `socket io` | — |
| **Stripe** | "stráip" | `straipe` ★ | — |
| Mercado Pago | "mer-cá-do pá-go" | — | — |
| Pix | "píks" | — | — |
| Asaas | "a-sás" | — | — |
| Resend | "ri-sénd" | — | — |
| SendGrid | "sénd-grid" | `send grid` | — |
| Nodemailer | "nôud-mêi-ler" | `node mailer` | — |
| Twilio | "tuí-li-ou" | `tuilio` | — |
| Evolution API | "é-vo-lú-shon êi-pi-ái" | — | — |
| Z-API | "zê êi-pi-ái" | — | — |
| WhatsApp Cloud API | "uóts-ép cláud êi-pi-ái" | — | — |
| HTTP | "agá-tê-tê-pê" | `h t t p` | — |
| CORS | "córs" | — | — |
| JSON | "djêi-son" | `jason` (não corrigido), `jeison` (não corrigido) | "Jason" e "Jeison" são nomes próprios |
| UUID | "iú-iú-ái-dí" | `u u i d` | — |
| payload | "pêi-lôud" | `pay load` | — |
| rate limit | "rêit lí-mit" | — | — |
| cache | "quésh" | — | — |
| CDN | "cê-dê-éne" | `c d n` | — |
| TypeORM | "táip ô-érre-ême" | `type orm` | — |
| Laravel | "lá-ra-vél" | — | — |
| PHP | "pê-agá-pê" | — | — |
| Golang | "gô-léng" | `go lang` | — |
| Trigger.dev | "trí-guer ponto dév" | `trigger dev` | — |
| Cloudinary | "clau-dí-na-ri" | — | — |
| UploadThing | "âp-lôud thing" | `upload thing` | — |
| PostHog | "pôust-róg" | `post hog` | — |
| Google Analytics | "gú-gol é-na-lí-tics" | — | — |
| OpenAPI | "ôu-pen êi-pi-ái" | `open api` | — |
| Swagger | "suá-guer" | — | — |
| Postman | "pôust-man" | — | — |
| Pydantic | "pai-dén-tic" | `paidantic` | — |
| pandas | "pén-das" | — | — |
| Jupyter | "djú-pi-ter" | `jupiter` (não corrigido) | "Júpiter" é palavra comum |
| venv | "vê-énv" | `v env` | — |
| async/await | "êi-sínc a-uêit" | — | — |

## Infraestrutura e DevOps (94 termos)

| Termo | Pronúncia aproximada (pt-BR) | Erros comuns de reconhecimento | Observação |
|---|---|---|---|
| **Git** | "guit" | `guit` ★, `guiti` | — |
| **GitHub** | "guit-râb" | `git hub` ★, `guit hub`, `guitirub` | — |
| GitHub Actions | "guit-râb ék-shons" | — | — |
| GitHub Pages | "guit-râb pêi-djes" | — | — |
| GitLab | "guit-léb" | `git lab`, `guit lab` | — |
| **Vercel** | "vér-sel" | `versel` ★, `vercell`, `versell` | — |
| **Netlify** | "nét-li-fai" | `net lify` ★, `netlifai`, `netlifly` | — |
| **Cloudflare** | "cláud-flér" | `cloud flare` ★, `cloudfler`, `claud fler` | — |
| Cloudflare Workers | "cláud-flér uâr-quers" | — | — |
| Wrangler | "rén-gler" | — | — |
| **AWS** | "êi-dáblio-ésse" | `a w s` ★ | — |
| S3 | "ésse-três / és-thrí" | `s three` | — |
| Lambda | "lám-da" | — | — |
| EC2 | "í-ci-tú" | `ec 2` | — |
| CloudFront | "cláud-frônt" | `cloud front` | — |
| Google Cloud | "gú-gol cláud" | — | — |
| GCP | "gê-cê-pê" | `g c p` | — |
| **Azure** | "ájur" | `ajur` ★, `asure` | — |
| Neon | "ní-on" | — | banco Postgres serverless |
| **Railway** | "rêil-uêi" | `rail way` ★ | — |
| Render | "rén-der" | — | "render" também é verbo comum: só termo |
| Fly.io | "flái ponto ái-ôu" | `fly io` | — |
| DigitalOcean | "dí-dji-tal ôu-shan" | `digital ocean` | — |
| Docker Desktop | "dó-quer dés-ki-tóp" | — | — |
| **localhost** | "lô-cal-rôust" | `localrost` ★, `local host` (não corrigido) | "local host" pode aparecer em frase comum: sem correção |
| **deploy** | "di-plói" | `deploi` ★, `diploi` | — |
| deployment | "di-plói-ment" | — | — |
| deployar | "di-plo-iár" | `deploiar`, `diploiar` | gíria dev pt-BR |
| commit | "co-mít" | — | — |
| **commitar** | "co-mi-tár" | `comitar` ★ | gíria dev pt-BR |
| push | "púsh" | `empurrar` (não corrigido) | "empurrar" é palavra comum |
| pull | "púl" | `puxar` (não corrigido) | "puxar" é palavra comum |
| **pull request** | "púl ri-quést" | `pul request` ★, `pull riquest`, `pool request` | — |
| code review | "côud ri-viú" | — | — |
| branch | "brénch" | `brench`, `ramo` (não corrigido), `galho` (não corrigido) | "ramo" e "galho" são palavras comuns |
| merge | "mêrdj" | `mergi` | — |
| mergear | "mer-dji-ár" | `mergiar` | gíria dev pt-BR |
| rebase | "ri-bêiss" | `re base`, `ribeis` | — |
| checkout | "tchéc-áut" | `check out` (não corrigido) | "check-out" é usado em hospedagem: sem correção |
| stash | "stésh" | — | — |
| cherry-pick | "tché-ri pic" | `cherry pick` | — |
| git push | "guit púsh" | — | — |
| git pull | "guit púl" | — | — |
| git status | "guit stêi-tus" | — | — |
| git diff | "guit díf" | — | — |
| git stash | "guit stésh" | — | — |
| git rebase | "guit ri-bêiss" | — | — |
| .gitignore | "ponto guit-ig-nór" | `git ignore` | — |
| release | "ri-líss" | — | — |
| buildar | "bil-dár" | `bildar` | gíria dev pt-BR |
| build | "bíld" | — | — |
| debugar | "di-bu-gár" | — | — |
| terminal | "ter-mi-nál" | — | — |
| **PowerShell** | "páu-er-shél" | `power shell` ★ | — |
| **WSL** | "dáblio-ésse-éle" | `w s l` ★ | Windows Subsystem for Linux |
| Bash | "bésh" | — | — |
| Git Bash | "guit bésh" | — | — |
| **CI/CD** | "ci-ái ci-dí" | `ci cd` ★, `c i c d` | — |
| pipeline | "páip-láin" | `pipe line` | — |
| DNS | "dê-éne-ésse" | `d n s` | — |
| SSL | "ésse-ésse-éle" | `s s l` | — |
| HTTPS | "agá-tê-tê-pê-ésse" | `h t t p s` | — |
| CNAME | "ci-nêim" | `c name` | — |
| Registro.br | "re-gís-tro bê-érre" | `registro br` | — |
| **nginx** | "éndjin-éks" | `engine x` ★, `enginex` | — |
| **Kubernetes** | "cu-ber-né-tis" | `kubernets` ★, `cubernetes`, `kubernetis` | — |
| **npm** | "éne-pê-ême" | `n p m` ★ | — |
| **pnpm** | "pê-éne-pê-ême" | `p n p m` ★ | — |
| yarn | "iárn" | — | — |
| npx | "éne-pê-éks" | `n p x` | — |
| npm run dev | "éne-pê-ême rân dév" | — | — |
| npm run build | "éne-pê-ême rân bíld" | — | — |
| winget | "uín-guét" | `win get` | — |
| **Playwright** | "plêi-ráit" | `playwrite` ★, `play write` | — |
| Vitest | "vái-tést" | `vi test` (não corrigido), `vai test` (não corrigido) | "vi"/"vai" são verbos comuns: sem correção |
| Jest | "djést" | — | — |
| Cypress | "sái-prés" | `saipress` | — |
| Sentry | "sén-tri" | `sentri` | — |
| E2E | "í-tú-í" | — | — |
| end-to-end | "énd tu énd" | `end to end` | — |
| dev server | "dév sêr-ver" | — | — |
| hot reload | "rót ri-lôud" | — | — |
| environment variables | "en-vái-ron-ment vé-ria-bols" | — | — |
| SSH | "ésse-ésse-agá" | `s s h` | — |
| VPS | "vê-pê-ésse" | `v p s` | — |
| VS Code | "vi-és côud" | `v s code`, `vê esse code` (não corrigido) | "vê esse code" é frase comum ("olha esse código"): sem correção |
| Visual Studio Code | "ví-jual stú-dio côud" | — | — |
| Obsidian | "ob-sí-dian" | — | — |
| Notion | "nôu-shon" | — | — |
| Slack | "slék" | — | — |
| Discord | "dís-córd" | — | — |
| Tauri | "táu-ri" | — | — |
| serverless | "sêr-ver-léss" | `server less` | — |
| ngrok | "éne-grók" | `n grok` | — |

## Design e UX (55 termos)

| Termo | Pronúncia aproximada (pt-BR) | Erros comuns de reconhecimento | Observação |
|---|---|---|---|
| **UI** | "iú-ái" | `u i` ★ | — |
| **UX** | "iú-éks" | `u x` ★ | — |
| UI/UX | "iú-ái iú-éks" | — | — |
| **Figma** | "fíg-ma" | `figuima` ★, `fig ma` | — |
| FigJam | "fíg-djém" | `fig jam` | — |
| design system | "di-záin sís-tem" | — | — |
| **wireframe** | "uáir-frêim" | `wire frame` ★ | — |
| mockup | "mó-câp" | `mock up` | — |
| protótipo | "pro-tó-ti-po" | — | — |
| **landing page** | "lén-din pêidj" | `lending page` ★, `lendin page` | — |
| **dashboard** | "désh-bórd" | `dash board` ★, `dashbord` | — |
| **SaaS** | "sás" | `sass` (não corrigido) | "Sass" é o pré-processador CSS |
| responsividade | "res-pon-si-vi-dá-de" | — | — |
| typography | "tai-pó-gra-fi" | — | em pt-BR: tipografia |
| layout | "lêi-áut" | — | — |
| **navbar** | "név-bar" | `nav bar` ★ | — |
| sidebar | "sáid-bar" | `side bar` | — |
| hero section | "rí-rou sék-shon" | — | — |
| **CTA** | "ci-tí-êi" | `c t a` ★ | call to action |
| call to action | "cól tu ék-shon" | — | — |
| onboarding | "ón-bór-din" | `on boarding` | — |
| grid | "grid" | — | — |
| flexbox | "fléks-bóks" | `flex box` | — |
| breakpoint | "brêik-póint" | `break point` | — |
| dark mode | "dárk môud" | — | — |
| light mode | "láit môud" | — | — |
| design tokens | "di-záin tôu-quens" | — | — |
| glassmorphism | "glés-mór-fi-zum" | `glass morphism` | — |
| bento grid | "bén-tou grid" | — | — |
| microinteração | "mí-cro-in-te-ra-sãu" | `micro interação` (não corrigido) | forma separada é português válido: sem correção |
| microinterações | "mí-cro-in-te-ra-sõis" | — | — |
| Dribbble | "drí-bol" | `drible` (não corrigido), `dribble` (não corrigido) | "drible" é palavra comum (futebol) |
| Behance | "bi-réns" | — | — |
| Framer | "frêi-mer" | `freimer` | — |
| Webflow | "uéb-flôu" | `web flow` | — |
| **Lottie** | "ló-ti" | `loti` ★ | — |
| Spline | "spláin" | `splaine` | — |
| Rive | "ráiv" | — | — |
| Canva | "cân-va" | — | — |
| Photoshop | "fô-tou-shóp" | — | — |
| After Effects | "áf-ter i-fécts" | — | — |
| CapCut | "cáp-cât" | `cap cut` | — |
| Blender | "blén-der" | — | — |
| heatmap | "rít-mép" | `heat map` | — |
| WCAG | "dáblio-cê-êi-gê" | `w c a g` | — |
| moodboard | "múd-bórd" | `mood board` | — |
| skeleton | "squé-le-ton" | — | — |
| toast | "tôust" | — | — |
| dropdown | "dróp-dáun" | `drop down` | — |
| tooltip | "túl-tip" | `tool tip` | — |
| keyframes | "quí-frêims" | `key frames` | — |
| viewport | "viú-pórt" | `view port` | — |
| favicon | "fá-vi-con" | — | — |
| Open Graph | "ôu-pen gréf" | — | — |
| Google Fonts | "gú-gol fónts" | — | — |

## Negócios e marketing (68 termos)

| Termo | Pronúncia aproximada (pt-BR) | Erros comuns de reconhecimento | Observação |
|---|---|---|---|
| branding | "brén-din" | — | — |
| copywriting | "có-pi-rái-tin" | `copy writing` | — |
| copy | "có-pi" | — | — |
| **SEO** | "ésse-é-ó" | `s e o` ★ | — |
| leads | "líds" | `lead` (não corrigido) | "lead" sozinho é comum: só termo |
| tráfego pago | "trá-fe-go pá-go" | — | — |
| conversão | "con-ver-são" | — | — |
| **CRM** | "cê-érre-ême" | `c r m` ★ | — |
| e-commerce | "i-cô-mers" | `ecommerce` | — |
| marketplace | "már-quet-plêis" | `market place` | — |
| **MVP** | "ême-vê-pê" | `m v p` ★ | — |
| B2B | "bí-tu-bí" | `b to b`, `bi tu bi` | — |
| B2C | "bí-tu-cí" | `b to c` | — |
| funil de vendas | "fu-níl de vên-das" | — | — |
| ROI | "rói" | — | — |
| CAC | "cáqui" | — | — |
| LTV | "éle-tê-vê" | `l t v` | — |
| churn | "tchârn" | `tchurn` | — |
| MRR | "ême-érre-érre" | — | — |
| KPI | "cá-pê-í" | `k p i` | — |
| OKR | "ô-cá-érre" | — | — |
| Meta Ads | "mé-ta éds" | — | — |
| Google Ads | "gú-gol éds" | — | — |
| Instagram | "ins-ta-grém" | — | — |
| **LinkedIn** | "lín-que-din" | `linked in` ★, `linkedim` | — |
| TikTok | "tík-tók" | `tik tok` | — |
| YouTube | "iú-tchúbi" | `you tube` | — |
| **WhatsApp** | "uóts-ép" | `whats app` ★, `zap` (não corrigido) | "zap" é gíria comum |
| WhatsApp Business | "uóts-ép bíz-ness" | — | — |
| **Hotmart** | "rót-márt" | `hot mart` ★ | — |
| **Kiwify** | "quí-ui-fai" | `kiwi fy` ★, `kiwifai` | — |
| Shopify | "shó-pi-fai" | `shopifai` | — |
| **Nuvemshop** | "nú-vem shóp" | `nuvem shop` ★, `nuvem` (não corrigido) | "nuvem" sozinha é palavra comum; só "nuvem shop" é corrigido |
| freelancer | "frí-lén-cer" | `free lancer` | — |
| freela | "frí-la" | `frila` (não corrigido) | "frila" é gíria comum |
| Upwork | "âp-uârk" | `up work` | — |
| Fiverr | "fái-ver" | `fiver`, `faiver` | — |
| proposta comercial | "pro-pós-ta co-mer-ci-ál" | — | — |
| briefing | "brí-fin" | `brifing` | — |
| MEI | "mêi" | — | microempreendedor individual |
| CNPJ | "cê-éne-pê-jóta" | `c n p j`, `cê ene pê jota` | — |
| CPF | "cê-pê-éfe" | `c p f` | — |
| nota fiscal | "nó-ta fis-cál" | — | — |
| pitch | "pítch" | — | — |
| pitch deck | "pítch déc" | — | — |
| storytelling | "stó-ri-té-lin" | `story telling` | — |
| headline | "réd-láin" | `head line` | — |
| social media | "sô-shal mí-dia" | — | — |
| Reels | "ríls" | — | — |
| Stories | "stó-ris" | — | — |
| follow-up | "fó-lou âp" | `follow up` | — |
| upsell | "âp-sél" | `up sell` | — |
| cross-sell | "crós-sél" | `cross sell` | — |
| Google Search Console | "gú-gol sârtch cón-sôul" | — | — |
| Meta Pixel | "mé-ta pík-sel" | — | — |
| UTM | "iú-tê-ême" | `u t m` | — |
| Calendly | "ca-lén-dli" | — | — |
| Linktree | "línk-trí" | `link tree` | — |
| stakeholder | "stêik-rôul-der" | `stake holder` | — |
| deadline | "déd-láin" | `dead line` | — |
| roadmap | "rôud-mép" | `road map` | — |
| backlog | "béc-lóg" | `back log` | — |
| Scrum | "scrâm" | — | — |
| Kanban | "cân-ban" | — | — |
| low-code | "lôu côud" | `low code` | — |
| no-code | "nôu côud" | `no code` (não corrigido) | "no code" pode ser "no código": sem correção |
| check-in | "tchéc-ín" | — | usado em hospedagem |
| check-out | "tchéc-áut" | — | usado em hospedagem |

## Projetos e nomes próprios (19 termos)

| Termo | Pronúncia aproximada (pt-BR) | Erros comuns de reconhecimento | Observação |
|---|---|---|---|
| Viver Amazônia | "vi-vêr a-ma-zô-nia" | — | — |
| **Vibe Hub** | "váib râb" | `vaib hub` ★ | — |
| Conecta Escola | "co-néc-ta es-có-la" | — | — |
| **Royal Barbershop** | "rói-al bár-ber-shóp" | `royal barber shop` ★ | — |
| **devluisam** | "dév lu-i-zâm" | `dev luisam` ★, `dev luis am` | identidade profissional do usuário |
| **BellaFlow** | "bé-la flôu" | `bella flow` ★, `bela flow` | — |
| **Retayna** | "re-tái-na" | `retaina` ★, `retaína` | — |
| **MEDATLAS** | "méd-át-las" | `med atlas` ★ | — |
| BODY OS | "bó-di ô-ésse" | — | — |
| Manaus | "ma-náus" | — | — |
| Amazonas | "a-ma-zô-nas" | — | — |
| Amazônia | "a-ma-zô-nia" | — | — |
| LuckyDraw | "lâ-qui dró" | `lucky draw` | — |
| Clutch Club | "clâtch clâb" | — | — |
| Jarvis | "djár-vis" | — | — |
| OpenJarvis | "ôu-pen djár-vis" | `open jarvis` | — |
| HyperFrames | "rái-per frêims" | `hyper frames` | — |
| claude-mem | "clóud mém" | `claude mem` | — |

