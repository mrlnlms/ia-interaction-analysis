"""Exporta todas as conversas do Gemini via Playwright.

Uso: python scripts/gemini-export.py [--account 1]
Requer login previo: python scripts/gemini-login.py --account 1

Estrategia:
  1. Abre sidebar, scrolla ate carregar todas as conversas
  2. Coleta links e titulos de cada conversa
  3. Navega em cada conversa e extrai mensagens user/model do DOM
  4. Salva JSON em data/raw/Gemini Data/

Para 2 contas Gmail:
  python scripts/gemini-export.py --account 1
  python scripts/gemini-export.py --account 2
"""

import argparse
import asyncio
import json
from pathlib import Path
from playwright.async_api import async_playwright

EXPORT_DIR = Path("data/raw/Gemini Data")


def get_profile_dir(account: int) -> str:
    return f".storage/gemini-profile-{account}"


async def discover_conversations(page) -> list[dict]:
    """Scrolla sidebar ate carregar todas as conversas, coleta links e titulos."""

    print("  Abrindo sidebar e carregando conversas...")
    await page.goto(
        "https://gemini.google.com/app",
        timeout=60000,
        wait_until="domcontentloaded",
    )
    # Espera sidebar carregar com conversas visiveis
    try:
        await page.wait_for_selector(
            'a[data-test-id="conversation"]', timeout=30000
        )
    except Exception:
        print("    Aguardando sidebar...")
    await page.wait_for_timeout(8000)  # Espera extra pro titulo renderizar

    # Scroll no sidebar ate o spinner desaparecer
    max_scrolls = 50
    previous_count = 0

    for i in range(max_scrolls):
        # Coleta conversas atuais
        conversations = await page.evaluate(
            """() => {
                const items = document.querySelectorAll('a[data-test-id="conversation"]');
                return Array.from(items).map(a => ({
                    href: a.getAttribute('href'),
                    title: a.querySelector('.conversation-title')?.innerText?.trim() || 'Untitled'
                }));
            }"""
        )

        current_count = len(conversations)
        print(f"    Scroll {i+1}: {current_count} conversas encontradas")

        if current_count == previous_count and current_count > 0:
            # Espera um pouco mais e tenta de novo antes de desistir
            await page.wait_for_timeout(2000)
            recheck = await page.evaluate(
                """() => {
                    const items = document.querySelectorAll('a[data-test-id="conversation"]');
                    return items.length;
                }"""
            )
            if recheck == current_count:
                # Verifica se spinner ainda existe
                spinner_visible = await page.evaluate(
                    """() => {
                        const spinner = document.querySelector(
                            'mat-progress-spinner[data-test-id="loading-history-spinner"]'
                        );
                        if (!spinner) return false;
                        return spinner.offsetParent !== null;
                    }"""
                )
                if not spinner_visible:
                    print(f"    Todas as conversas carregadas!")
                    break

        previous_count = current_count

        # Scrolla o container da sidebar — tenta varios metodos
        await page.evaluate(
            """() => {
                // Metodo 1: scroll o ultimo item into view
                const items = document.querySelectorAll('a[data-test-id="conversation"]');
                if (items.length > 0) {
                    items[items.length - 1].scrollIntoView({ behavior: 'smooth', block: 'end' });
                }

                // Metodo 2: scroll containers possiveis
                const containers = [
                    document.querySelector('.conversations-container'),
                    document.querySelector('conversations-list'),
                    document.querySelector('.chat-history-list'),
                    document.querySelector('.chat-history'),
                ];
                for (const c of containers) {
                    if (c && c.scrollHeight > c.clientHeight) {
                        c.scrollTop = c.scrollHeight;
                    }
                }
            }"""
        )
        await page.wait_for_timeout(3000)

    # Coleta final
    conversations = await page.evaluate(
        """() => {
            const items = document.querySelectorAll('a[data-test-id="conversation"]');
            return Array.from(items).map((a, idx) => ({
                index: idx,
                href: a.getAttribute('href'),
                title: (
                    a.querySelector('.conversation-title')?.innerText?.trim()
                    || a.getAttribute('aria-label')?.replace('More options for ', '')?.trim()
                    || a.closest('.conversation-items-container')
                        ?.querySelector('.conversation-actions-container button')
                        ?.getAttribute('aria-label')?.replace('More options for ', '')?.trim()
                    || 'Untitled'
                )
            }));
        }"""
    )

    return conversations


async def extract_messages(page) -> list[dict]:
    """Extrai pares user/model de uma conversa aberta."""

    # Espera o conteudo carregar
    await page.wait_for_timeout(3000)

    # Scrolla ate o topo repetidamente pra carregar todas as mensagens lazy-loaded
    for scroll_attempt in range(30):
        prev_count = await page.evaluate(
            "() => document.querySelectorAll('.conversation-container').length"
        )

        # Scrolla pro topo da conversa
        await page.evaluate(
            """() => {
                // Tenta scrollar a area principal da conversa
                const scrollTargets = [
                    document.querySelector('.conversation-scroll-container'),
                    document.querySelector('.chat-history'),
                    document.querySelector('[class*="infinite-scroller"]'),
                    document.querySelector('main'),
                    document.querySelector('.conversation-container')?.parentElement,
                ];
                for (const el of scrollTargets) {
                    if (el && el.scrollHeight > el.clientHeight) {
                        el.scrollTop = 0;
                        return;
                    }
                }
                // Fallback: keyboard
                window.scrollTo(0, 0);
            }"""
        )
        await page.wait_for_timeout(1500)

        new_count = await page.evaluate(
            "() => document.querySelectorAll('.conversation-container').length"
        )

        if new_count == prev_count and scroll_attempt > 0:
            break  # Nao carregou mais mensagens

    await page.wait_for_timeout(1000)

    messages = await page.evaluate(
        """() => {
            const messages = [];
            const containers = document.querySelectorAll('.conversation-container');

            containers.forEach(container => {
                const turnId = container.id || null;

                // User query
                const queryEl = container.querySelector('.query-text-line');
                const queryText = queryEl?.innerText?.trim() || '';

                // Model response
                const responseEl = container.querySelector('.markdown.markdown-main-panel');
                const responseText = responseEl?.innerText?.trim() || '';
                const responseHtml = responseEl?.innerHTML || '';

                if (queryText || responseText) {
                    messages.push({
                        turn_id: turnId,
                        user: queryText,
                        model: responseText,
                        model_html: responseHtml,
                    });
                }
            });

            return messages;
        }"""
    )

    return messages


async def export_all(account: int):
    profile_dir = get_profile_dir(account)
    export_dir = EXPORT_DIR / f"account-{account}"
    export_dir.mkdir(parents=True, exist_ok=True)

    if not Path(profile_dir).exists():
        print(f"Perfil nao encontrado. Rode primeiro:")
        print(f"  python scripts/gemini-login.py --account {account}")
        return

    print(f"Abrindo browser (conta {account})...")

    async with async_playwright() as p:
        context = await p.chromium.launch_persistent_context(
            profile_dir,
            headless=False,
            args=["--disable-blink-features=AutomationControlled"],
        )
        page = await context.new_page()

        # Fase 1: descoberta
        print("\n=== Discovering conversations ===")
        conversations = await discover_conversations(page)
        print(f"\nTotal conversations: {len(conversations)}")

        # Salvar indice
        index_path = export_dir / "conversations-index.json"
        index_path.write_text(
            json.dumps(conversations, indent=2, ensure_ascii=False)
        )
        print(f"Saved index to {index_path}")

        # Fase 2: extracao de conteudo
        print("\n=== Extracting conversation contents ===")
        full_conversations = []
        success = 0
        failed = 0

        for i, conv in enumerate(conversations):
            href = conv.get("href", "")
            title = (conv.get("title") or "Untitled")[:60]
            url = f"https://gemini.google.com{href}"

            try:
                await page.goto(
                    url,
                    timeout=60000,
                    wait_until="domcontentloaded",
                )

                messages = await extract_messages(page)
                full_conversations.append({
                    **conv,
                    "url": url,
                    "message_count": len(messages),
                    "messages": messages,
                })
                success += 1
                print(f"  [{i+1}/{len(conversations)}] OK  {title} ({len(messages)} msgs)")

            except Exception as err:
                failed += 1
                print(f"  [{i+1}/{len(conversations)}] ERR {title} — {err}")
                full_conversations.append({
                    **conv,
                    "url": url,
                    "message_count": 0,
                    "messages": [],
                    "error": str(err),
                })

        # Salvar export completo
        export_path = export_dir / "gemini-full-export.json"
        export_path.write_text(
            json.dumps(full_conversations, indent=2, ensure_ascii=False)
        )

        print(f"\n=== Done (account {account}) ===")
        print(f"Success: {success}, Failed: {failed}, Total: {len(conversations)}")
        print(f"Saved to {export_path}")

        await context.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--account", type=int, default=1, choices=[1, 2])
    args = parser.parse_args()
    asyncio.run(export_all(args.account))
