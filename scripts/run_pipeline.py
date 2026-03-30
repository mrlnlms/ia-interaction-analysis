"""Roda todos os parsers e consolida em data/unified/."""

from pathlib import Path
from src.parsers.deepseek import DeepSeekParser
from src.parsers.qwen import QwenParser
from src.parsers.perplexity import PerplexityParser
from src.parsers.chatgpt import ChatGPTParser
from src.parsers.claude_ai import ClaudeAIParser
from src.parsers.gemini import GeminiParser
from src.parsers.notebooklm import NotebookLMParser
from src.merge import merge_processed

RAW = Path("data/raw")
PROCESSED = Path("data/processed")
UNIFIED = Path("data/unified")
DOCS = Path("docs/research")


def run():
    # DeepSeek
    print("Parsing DeepSeek...")
    p = DeepSeekParser()
    p.parse(RAW / "DeepSeek Data Mar 27 2026" / "conversations.json")
    p.save(PROCESSED)
    print(f"  {len(p.conversations)} conversas, {len(p.messages)} mensagens")

    # Qwen
    print("Parsing Qwen...")
    p = QwenParser()
    p.parse(RAW / "Qwen Data March 26" / "Qwen Chat Export.json")
    p.save(PROCESSED)
    print(f"  {len(p.conversations)} conversas, {len(p.messages)} mensagens")

    # Perplexity
    print("Parsing Perplexity...")
    p = PerplexityParser()
    p.parse(RAW / "Perplexity Data" / "perplexity-full-export.json")
    p.save(PROCESSED)
    print(f"  {len(p.conversations)} conversas, {len(p.messages)} mensagens")

    # ChatGPT
    print("Parsing ChatGPT...")
    p = ChatGPTParser()
    p.parse(RAW / "ChatGPT Data Mar 27 2026" / "chrome-extension" / "chatgpt_all_conversations.json")
    dalle_zip = RAW / "ChatGPT Data Mar 27 2026" / "openai-export" / "User Online Activity" / "Dall-E__319e606977a2e7571342da9ee3cacdb017e8838b80afd5b9bd1a8c105459d634-dalle-0001.zip"
    if dalle_zip.exists():
        p.parse_dalle(dalle_zip)
    p.save(PROCESSED)
    print(f"  {len(p.conversations)} conversas, {len(p.messages)} mensagens")

    # Claude.ai
    print("Parsing Claude.ai...")
    p = ClaudeAIParser()
    p.parse(RAW / "Claude Data Mar 26 2026" / "conversations.json")
    p.save(PROCESSED)
    print(f"  {len(p.conversations)} conversas, {len(p.messages)} mensagens")

    # Gemini (2 contas — parse ambas antes de salvar)
    print("Parsing Gemini (2 contas)...")
    p = GeminiParser(account="pessoal")
    p.parse(RAW / "Gemini Data" / "account-1" / "gemini-enriched.json")
    p2 = GeminiParser(account="trabalho")
    p2.parse(RAW / "Gemini Data" / "account-2" / "gemini-enriched.json")
    p.conversations.extend(p2.conversations)
    p.messages.extend(p2.messages)
    p.save(PROCESSED)
    print(f"  {len(p.conversations)} conversas, {len(p.messages)} mensagens")

    # NotebookLM (3 contas)
    print("Parsing NotebookLM (3 contas)...")
    p = NotebookLMParser(account="pessoal")
    p.parse(DOCS / "notebooklm-inventario.md")
    p2 = NotebookLMParser(account="trabalho")
    p2.parse(DOCS / "notebooklm-inventario-marloonlemes.md")
    p3 = NotebookLMParser(account="more-design")
    p3.parse(DOCS / "notebooklm-inventario-more-design.md")
    p.conversations.extend(p2.conversations)
    p.conversations.extend(p3.conversations)
    p.save(PROCESSED)
    print(f"  {len(p.conversations)} notebooks")

    # Merge
    print("\nMerging...")
    merge_processed(PROCESSED, UNIFIED)
    print("Done! Unified data in data/unified/")

    # Fase 2 (spec separado): Claude Code, Codex, Gemini CLI


if __name__ == "__main__":
    run()
