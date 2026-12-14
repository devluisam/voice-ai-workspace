"""Aplica a configuração recomendada ao Handy (ditado offline gratuito).

Rode DEPOIS de concluir o onboarding do Handy e baixar o modelo, com o Handy FECHADO:
    python scripts/configurar-handy.py           (aplica)
    python scripts/configurar-handy.py --check   (só mostra o que mudaria)

O que muda (e nada mais):
- atalho de ditado: ctrl+alt+space (Ctrl+Espaço conflita com o IntelliSense do VS Code
  e Ctrl+Win é da Wispr Flow)
- idioma: pt (o modelo Parakeet V3 detecta sozinho; o Whisper usa este valor)
- não iniciar com o Windows (é a reserva; a Wispr Flow é a principal)
- não enviar Enter automaticamente; pós-processamento por IA continua desligado
- palavras personalizadas: nomes próprios e marcas que o modelo costuma errar
Antes de gravar, faz backup em backups/handy-settings.<data>.json.
"""
import json
import os
import shutil
import sys
from datetime import datetime
from pathlib import Path

ARQ = Path(os.environ["APPDATA"]) / "com.pais.handy" / "settings_store.json"
BACKUPS = Path(__file__).resolve().parent.parent / "backups"

PALAVRAS = [
    "Claude Code", "Claude", "Anthropic", "ChatGPT", "OpenAI", "Codex", "Gemini", "Cursor",
    "MCP", "LLM", "RAG", "embeddings", "subagents", "Wispr Flow", "Ollama",
    "React", "Next.js", "TypeScript", "JavaScript", "Tailwind", "shadcn", "Framer Motion",
    "GSAP", "Three.js", "Vite", "Astro", "Node.js", "FastAPI", "NestJS", "Express",
    "GraphQL", "Prisma", "PostgreSQL", "Supabase", "Firebase", "Redis", "Docker",
    "GitHub", "Vercel", "Cloudflare", "PowerShell", "WSL", "deploy", "commit", "branch",
    "merge", "pull request", "localhost", "Figma", "dashboard", "landing page", "SaaS",
    "onboarding", "navbar", "sidebar", "hero section", "CTA", "SEO", "MVP", "CRM",
    "Viver Amazônia", "Vibe Hub", "Conecta Escola", "Royal Barbershop", "WhatsApp Business",
    "devluisam", "BellaFlow", "Retayna",
]


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    if not ARQ.exists():
        print(f"Não encontrei {ARQ}. Abra o Handy uma vez e conclua o onboarding.")
        return 1
    dados = json.loads(ARQ.read_text(encoding="utf-8"))
    s = dados["settings"]
    novo = {
        "bindings.transcribe": "ctrl+alt+space",
        "selected_language": "pt",
        "autostart_enabled": False,
        "auto_submit": False,
        "post_process_enabled": False,
        "custom_words": sorted(set(s.get("custom_words") or []) | set(PALAVRAS), key=str.lower),
    }
    atual = {
        "bindings.transcribe": s["bindings"]["transcribe"]["current_binding"],
        "selected_language": s.get("selected_language"),
        "autostart_enabled": s.get("autostart_enabled"),
        "auto_submit": s.get("auto_submit"),
        "post_process_enabled": s.get("post_process_enabled"),
        "custom_words": s.get("custom_words"),
    }
    for k in novo:
        marca = "=" if novo[k] == atual[k] else "->"
        valor = f"{len(novo[k])} palavras" if k == "custom_words" else novo[k]
        print(f"{k}: {atual[k] if k != 'custom_words' else len(atual[k] or [])} {marca} {valor}")
    if "--check" in sys.argv:
        return 0
    BACKUPS.mkdir(exist_ok=True)
    bkp = BACKUPS / f"handy-settings.{datetime.now():%Y%m%d-%H%M%S}.json"
    shutil.copy2(ARQ, bkp)
    s["bindings"]["transcribe"]["current_binding"] = novo["bindings.transcribe"]
    for k in ("selected_language", "autostart_enabled", "auto_submit", "post_process_enabled", "custom_words"):
        s[k] = novo[k]
    tmp = ARQ.with_suffix(".tmp")
    tmp.write_text(json.dumps(dados, ensure_ascii=False, indent=2), encoding="utf-8")
    json.loads(tmp.read_text(encoding="utf-8"))  # valida antes de substituir
    tmp.replace(ARQ)
    print(f"Aplicado. Backup: {bkp}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
