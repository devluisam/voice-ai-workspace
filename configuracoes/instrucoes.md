# Instruções de configuração

Fontes oficiais consultadas em 14/12/2026: docs.wisprflow.ai, wisprflow.ai/pricing, code.claude.com/docs/en/voice-dictation, code.claude.com/docs/en/keybindings, code.claude.com/docs/en/skills e github.com/cjpais/Handy.

## 1. Wispr Flow (ferramenta principal)

**Instalada** em 14/12/2026 pelo winget (`WisprFlow.WisprFlow` 1.6.1818, lançada em 13/12/2026), em `%LOCALAPPDATA%\WisprFlow`. O winget verificou o hash SHA256 do instalador, que veio de dl.wisprflow.com, e a assinatura digital "Wispr AI, Inc." é válida. Ocupa cerca de 1 GB.

A Wispr não tem arquivo de configuração documentado nem linha de comando, e o computer use não estava disponível nesta sessão. Por isso, os passos abaixo são feitos na janela do app, uma única vez (cerca de 10 minutos).

### Passo a passo

1. Abra **Wispr Flow** pelo menu Iniciar e entre com Google, Microsoft ou e-mail. O login é obrigatório para ditar.
2. Conceda a permissão de microfone quando pedir.
3. **Settings → General → Microphone → Change:** escolha **Microfone (fifine Microphone)**. Se usar o notebook sem o fifine, escolha **Auto-detect**.
4. **Settings → General → Languages → Change:** desligue o Auto-detect e selecione **Portuguese**. Só adicione **English** se você ditar frases inteiras em inglês.
   - Motivo: a Wispr detecta **um idioma por ditado**. Com o auto-detect, uma frase cheia de termos técnicos pode ser lida como inglês. Os termos em inglês ficam corretos pelo dicionário.
   - A variante (Brasil × Portugal) não é configurável nem documentada.
5. **Settings → General → Shortcuts:** confira se estão Ctrl+Win (push to talk), Ctrl+Win+Space (hands-free) e Alt+Shift+Z (paste last transcript). Já são o padrão.
6. **Settings → Data and Privacy** (em Account):
   - Desligue **"Improve the model for everyone"**. É o "Privacy Mode" que o vídeo recomenda: suas falas deixam de ser usadas para treino.
   - **"Dictation cloud storage"**: desligue se não quiser histórico na nuvem. Com ele desligado, você perde a sincronização do histórico com o celular.
   - Os interruptores vêm **ligados por padrão** e salvam na hora. Desligar não apaga o que já foi compartilhado.
7. **Personalization → Style:** deixe o **Smart Formatting** ligado (pontuação e maiúsculas). Os "Styles" (Formal, Casual) **só funcionam em inglês**, então não mudam nada em português.
8. **Dictionary → Import:** importe `dicionario\dicionario-wispr-flow.csv` (891 entradas, dentro do limite de 1.000). Anote quantas entradas o app diz ter importado.
   - Se o app recusar o arquivo completo, importe `dicionario\dicionario-wispr-flow-essencial.csv` (200 entradas).
   - Nomes de clientes ficam fora do repositório, em `dicionario\privado\termos-privados.csv` (só no seu PC). Adicione-os à mão em Dictionary → Add new.
9. **Snippets:** a Wispr **não tem importação de snippets**. Para cadastrar os 34 sem digitar nada, abra um PowerShell e rode:
   ```powershell
   powershell -ExecutionPolicy Bypass -File "$env:USERPROFILE\Documents\Voice-AI-Workspace\scripts\copiar-snippets.ps1"
   ```
   O script copia o gatilho e a expansão de cada snippet, um por vez, para você só colar em Snippets → Add new. Retome de onde parou com `-Inicio N`.
10. **Settings → System → App settings:** confirme que "Launch app at login" está ligado. A Wispr ativa isso sozinha no primeiro uso.

### Limites do plano gratuito

| Item | Free | Pro |
|---|---|---|
| Ditado | Limite **semanal** de palavras (o número não é publicado; o app mostra em Settings → Plans and Billing). Zera no domingo e não acumula | Ilimitado |
| Dicionário e snippets pessoais | Sim | Sim |
| Command Mode (editar texto por voz) | **Não** | Sim |
| Preço | R$ 0 | US$ 15/mês ou US$ 144/ano |
| Teste | 14 dias de Pro (30 dias por indicação) | |

Nenhuma assinatura foi feita. Quando o teste acabar, a conta volta sozinha para o plano Free, sem cobrança, a menos que você cadastre um cartão.

### Requisitos e o seu PC

A Wispr recomenda 8 GB de RAM e o seu PC tem 7,7 GB. Funciona, mas com jogo, Docker e navegador abertos juntos a memória acaba (veja o relatório). O app ocupa cerca de 1 GB em disco.

## 2. Claude Code: ditado nativo

Aplicado em `%USERPROFILE%\.claude\settings.json`, com backup em `backups\claude-settings.20261214-180046.json`:

```json
"language": "pt",
"voice": { "enabled": true, "mode": "hold" }
```

- Todas as outras configurações foram preservadas (verificado por comparação: só essas duas chaves mudaram).
- `language: "pt"` está na lista oficial de idiomas do ditado. "pt-BR" e "Brazilian Portuguese" **não** estão na lista e fariam o ditado voltar para o inglês. A mesma chave define o idioma das respostas do Claude, e o teste confirmou respostas em português do Brasil.
- **Por que `hold` e não `tap`:** a sua configuração pedia `tap`, que é válida e documentada. Só que, no modo tap, o segundo toque **envia o prompt automaticamente** quando ele tem 3 ou mais palavras. Isso contraria a sua regra "não executar automaticamente comandos reconhecidos por voz". No modo hold, o texto só é inserido e você revisa antes do Enter. Para usar tap mesmo assim, rode `/voice tap` (fica salvo).
- Requisitos: login com conta claude.ai (não funciona com chave de API). O áudio vai para os servidores da Anthropic e **não gasta mensagens nem tokens**.
- Não existe vocabulário personalizado documentado. O Claude Code já usa o nome do projeto e da branch como dica automaticamente.
- **Atenção:** o login atual do Claude Code expira até 17/12/2026. Rode `claude auth login` quando avisar.

### Skill voice-to-prompt

Instalada em `%USERPROFILE%\.claude\skills\voice-to-prompt\SKILL.md` e testada (veja `prompts\voice-to-prompt.md`).

## 3. Handy (reserva gratuita e offline)

**Instalado** pelo winget (`cjpais.Handy` 0.10.3), em `%LOCALAPPDATA%\Handy`. Assinatura digital válida e código aberto (MIT, cerca de 42 mil estrelas no GitHub, atualizado em 09/12/2026). A dependência Vulkan foi pulada porque o driver NVIDIA já instala o Vulkan 1.4.321.

Para ativar:

1. Abra **Handy** pelo menu Iniciar e siga o onboarding (microfone fifine).
2. Escolha o modelo **Parakeet V3**: roda na CPU, detecta o idioma sozinho, é leve e tem cerca de 0,5 GB (o app mostra o tamanho exato antes de baixar). Com mais de 2 GB livres no disco, o **Whisper Turbo** usa a RTX 3050 e costuma ser mais preciso em português.
3. Feche o Handy pela bandeja e rode:
   ```powershell
   python "$env:USERPROFILE\Documents\Voice-AI-Workspace\scripts\configurar-handy.py"
   ```
   Isso muda o atalho para **Ctrl+Alt+Espaço** (sem conflito com a Wispr nem com o VS Code), define o idioma `pt`, acrescenta 68 palavras personalizadas e mantém desligados a inicialização automática, o Enter automático e o pós-processamento por IA. O arquivo atual é copiado para `backups\` antes da mudança.
4. Use só quando precisar. O Handy não abre com o Windows, para não ocupar RAM ao lado da Wispr.

## 4. Win + H (Windows)

Já vem no Windows e não precisa instalar nada. Para melhorar:

- Win + H → ícone de engrenagem → ligue **Pontuação automática**.
- O idioma segue o layout de teclado ativo: deixe o **pt-BR** ativo ao ditar.
- Não tem dicionário personalizado e erra muito termo técnico (o vídeo de referência mostra exatamente isso).

## 5. Comparativo das alternativas

Avaliação feita para **este PC**: i5-13420H, 7,7 GB de RAM, RTX 3050 6 GB e disco C com 0,7 a 4 GB livres durante a configuração.

| Ferramenta | Português | Termos técnicos | Velocidade | RAM | CPU/GPU | Privacidade | Offline | Facilidade | Limite gratuito | Neste PC |
|---|---|---|---|---|---|---|---|---|---|---|
| **Wispr Flow** | Muito boa, com limpeza de fala | Muito boa (dicionário de 891 itens + correções) | Alta | ~200 a 400 MB (estimativa; 8 GB recomendados no total) | Baixa (processa na nuvem) | Nuvem; dá para desligar o treino | Não | Alta, funciona em qualquer app | Limite semanal de palavras | **Principal** |
| **Claude Code /voice** | Boa (`pt`) | Boa em código, sem dicionário | Alta | Nenhuma extra | Nuvem | Nuvem da Anthropic | Não | Alta, mas só no Claude Code | Grátis, sem gastar tokens | **Ativo no Claude Code** |
| **Win + H** | Razoável | Fraca, sem dicionário | Alta | Nenhuma extra | Nuvem | Nuvem da Microsoft | Não verificado | Alta | Grátis | **Reserva imediata** |
| **Handy (Parakeet/Whisper)** | Boa (Parakeet V3 detecta português; Whisper Turbo é melhor) | Média, com 68 palavras personalizadas | Média (CPU) ou alta (GPU) | ~0,5 a 2 GB enquanto o modelo está carregado; descarrega após 5 min | CPU ou Vulkan na RTX 3050 | **100% local** | **Sim** | Média, com app e atalho globais | Ilimitado | **Reserva offline instalada** |
| Whisper (OpenAI, Python) | Boa | Média | Baixa sem CUDA | Alta | Precisa de PyTorch + CUDA (vários GB) | Local | Sim | Baixa, só linha de comando | Ilimitado | Descartado: não cabe no disco |
| whisper.cpp | Boa | Média | Alta | Baixa a média | Vulkan/CUDA | Local | Sim | Baixa: sem atalho nem colagem automática | Ilimitado | Descartado: o Handy já usa o mesmo motor, com interface |
| Faster Whisper | Boa | Média | Alta em GPU | Média | Exige cuBLAS e cuDNN (~1 GB ou mais) | Local | Sim | Baixa, só linha de comando | Ilimitado | Descartado: redundante com o Handy e pesado no disco |

Escolhas: a **Wispr Flow** como principal, pela qualidade em português, pelo dicionário e pelos snippets. O **ditado nativo do Claude Code** como padrão dentro do terminal do Claude. E o **Handy** como única instalação extra, porque cobre offline, privacidade e uso ilimitado sem instalar Python, CUDA nem PyTorch. Whisper, whisper.cpp e Faster Whisper foram descartados para evitar instalações redundantes.
