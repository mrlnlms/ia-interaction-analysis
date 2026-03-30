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
from src.schema.models import ConversationProject, conversation_projects_to_df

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
    # Gerar ConversationProject a partir do campo project
    chatgpt_projects = []
    for conv in p.conversations:
        if conv.project:
            chatgpt_projects.append(ConversationProject(
                conversation_id=conv.conversation_id,
                project_tag=conv.project,
                tagged_by="chatgpt_native",
            ))
    if chatgpt_projects:
        df = conversation_projects_to_df(chatgpt_projects)
        df.to_parquet(PROCESSED / "chatgpt_conversation_projects.parquet")
    p.save(PROCESSED)
    print(f"  {len(p.conversations)} conversas, {len(p.messages)} mensagens, {len(chatgpt_projects)} conv-project links")

    # Claude.ai (export principal + delta + projects)
    print("Parsing Claude.ai...")
    p = ClaudeAIParser()
    p.parse(RAW / "Claude Data Mar 26 2026" / "conversations.json")
    delta = RAW / "Claude Data Mar 30 2026" / "conversations.json"
    if delta.exists():
        existing_ids = {c.conversation_id for c in p.conversations}
        existing_msg_ids = {m.message_id for m in p.messages}
        p2 = ClaudeAIParser()
        p2.parse(delta)
        for c in p2.conversations:
            if c.conversation_id not in existing_ids:
                p.conversations.append(c)
        for m in p2.messages:
            if m.message_id not in existing_msg_ids:
                p.messages.append(m)
    # Projects (usa export mais recente)
    projects_file = RAW / "Claude Data Mar 30 2026" / "projects.json"
    if projects_file.exists():
        p.parse_projects(projects_file)
    p.save(PROCESSED)
    print(f"  {len(p.conversations)} conversas, {len(p.messages)} mensagens, {len(p.projects)} projetos")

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

    # NotebookLM (3 contas — inventario + downloads)
    print("Parsing NotebookLM (3 contas)...")
    NBLM = RAW / "NotebookLM Data"
    p = NotebookLMParser(account="pessoal")
    p.parse(DOCS / "notebooklm-inventario.md")
    p.parse_downloads(NBLM / "hello.marlonlemes")
    p2 = NotebookLMParser(account="trabalho")
    p2.parse(DOCS / "notebooklm-inventario-marloonlemes.md")
    p2.parse_downloads(NBLM / "marloonlemes")
    p3 = NotebookLMParser(account="more-design")
    p3.parse(DOCS / "notebooklm-inventario-more-design.md")
    p3.parse_downloads(NBLM / "more.design")
    p.conversations.extend(p2.conversations)
    p.messages.extend(p2.messages)
    p.guides.extend(p2.guides)
    p.sources.extend(p2.sources)
    p.conversations.extend(p3.conversations)
    p.messages.extend(p3.messages)
    p.guides.extend(p3.guides)
    p.sources.extend(p3.sources)
    p.save(PROCESSED)
    print(f"  {len(p.conversations)} notebooks, {len(p.messages)} mensagens, {len(p.guides)} guides, {len(p.sources)} sources")

    # Merge
    print("\nMerging...")
    merge_processed(PROCESSED, UNIFIED)
    print("Done! Unified data in data/unified/")

    # Fase 2 (spec separado): Claude Code, Codex, Gemini CLI


if __name__ == "__main__":
    run()
