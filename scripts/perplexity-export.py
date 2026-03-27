"""Exporta todas as conversas do Perplexity via Playwright + API REST.

Uso: python scripts/perplexity-export.py
Requer login previo: python scripts/perplexity-login.py

Salva em data/raw/Perplexity Data/:
  - perplexity-full-export.json (metadados + mensagens extraidas)
  - threads-index.json (so metadados da API)
"""

import asyncio
import json
from pathlib import Path
from playwright.async_api import async_playwright

PROFILE_DIR = ".storage/perplexity-profile"
EXPORT_DIR = Path("data/raw/Perplexity Data")


async def discover_threads(page) -> list[dict]:
    """Pagina pela API REST descobrindo todos os threads."""
    all_threads = []
    offset = 0
    limit = 20

    while True:
        batch = await page.evaluate(
            """async ({ offset, limit }) => {
                const res = await fetch(
                    `/rest/thread/list_ask_threads?version=2.18&source=default`,
                    {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({
                            limit, ascending: false, offset,
                            search_term: '', exclude_asi: false
                        }),
                    }
                );
                if (!res.ok) throw new Error(`API error: ${res.status}`);
                return res.json();
            }""",
            {"offset": offset, "limit": limit},
        )

        if not batch or not isinstance(batch, list) or len(batch) == 0:
            break

        all_threads.extend(batch)
        print(f"  Fetched {len(batch)} threads (offset {offset}, total {len(all_threads)})")
        offset += limit

    return all_threads


async def extract_messages(page) -> list[dict]:
    """Extrai mensagens user/assistant do DOM da pagina atual."""
    return await page.evaluate(
        """() => {
            const messages = [];

            document.querySelectorAll('[class*="query"], [class*="Question"]').forEach(el => {
                const text = el.innerText?.trim();
                if (text) messages.push({ role: 'user', text });
            });

            document.querySelectorAll('[class*="answer"], [class*="Answer"], .prose').forEach(el => {
                const text = el.innerText?.trim();
                if (text) messages.push({ role: 'assistant', text });
            });

            if (messages.length === 0) {
                const main = document.querySelector('main')?.innerText?.trim();
                if (main) messages.push({ role: 'unknown', text: main });
            }

            return messages;
        }"""
    )


async def export_all():
    EXPORT_DIR.mkdir(parents=True, exist_ok=True)

    if not Path(PROFILE_DIR).exists():
        print("Perfil nao encontrado. Rode primeiro: python scripts/perplexity-login.py")
        return

    print("Abrindo browser...")

    async with async_playwright() as p:
        context = await p.chromium.launch_persistent_context(
            PROFILE_DIR,
            headless=False,
            args=["--disable-blink-features=AutomationControlled"],
        )
        page = await context.new_page()
        await page.goto(
            "https://www.perplexity.ai/library",
            timeout=60000,
            wait_until="networkidle",
        )

        # Fase 1: descoberta
        print("\n=== Discovering threads ===")
        all_threads = await discover_threads(page)
        print(f"\nTotal threads discovered: {len(all_threads)}")

        # Salvar indice
        index_path = EXPORT_DIR / "threads-index.json"
        index_path.write_text(json.dumps(all_threads, indent=2, ensure_ascii=False))
        print(f"Saved thread index to {index_path}")

        # Fase 2: extracao de conteudo
        print("\n=== Extracting thread contents ===")
        full_threads = []
        success = 0
        failed = 0

        for i, thread in enumerate(all_threads):
            slug = thread.get("slug", "")
            title = (thread.get("title") or "Untitled")[:60]

            try:
                await page.goto(
                    f"https://www.perplexity.ai/search/{slug}",
                    timeout=60000,
                    wait_until="domcontentloaded",
                )
                await page.wait_for_timeout(4000)

                messages = await extract_messages(page)
                full_threads.append({**thread, "extracted_messages": messages})
                success += 1
                print(f"  [{i+1}/{len(all_threads)}] ✓ {title}")

            except Exception as err:
                failed += 1
                print(f"  [{i+1}/{len(all_threads)}] ✗ {title} — {err}")
                full_threads.append({**thread, "extracted_messages": [], "error": str(err)})

        # Salvar export completo
        export_path = EXPORT_DIR / "perplexity-full-export.json"
        export_path.write_text(json.dumps(full_threads, indent=2, ensure_ascii=False))

        print(f"\n=== Done ===")
        print(f"Success: {success}, Failed: {failed}, Total: {len(all_threads)}")
        print(f"Saved to {export_path}")

        await context.close()


if __name__ == "__main__":
    asyncio.run(export_all())
