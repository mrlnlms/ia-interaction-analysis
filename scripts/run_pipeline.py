"""Roda todos os parsers e consolida em data/unified/."""

import logging
from pathlib import Path
from src.parsers.deepseek import DeepSeekParser
from src.parsers.qwen import QwenParser
from src.parsers.perplexity import PerplexityParser
from src.parsers.chatgpt import ChatGPTParser
from src.parsers.claude_ai import ClaudeAIParser
from src.parsers.gemini import GeminiParser
from src.parsers.notebooklm import NotebookLMParser
from src.parsers.gemini_cli import GeminiCLIParser
from src.parsers.codex import CodexParser
from src.parsers.claude_code import ClaudeCodeParser
from src.parsers.clippings_obsidian import ClippingsObsidianParser
from src.parsers.copypaste_web import CopypasteWebParser
from src.parsers.terminal_claude_code import TerminalClaudeCodeParser
from src.merge import merge_processed
from src.schema.models import ConversationProject, conversation_projects_to_df

logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger(__name__)

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW = PROJECT_ROOT / "data/raw"
PROCESSED = PROJECT_ROOT / "data/processed"
UNIFIED = PROJECT_ROOT / "data/unified"
DOCS = PROJECT_ROOT / "docs/research"


def run():
    errors = []

    # DeepSeek
    try:
        logger.info("Parsing DeepSeek...")
        p = DeepSeekParser()
        p.parse(RAW / "DeepSeek Data Mar 27 2026" / "conversations.json")
        p.save(PROCESSED)
        logger.info(f"  {len(p.conversations)} conversas, {len(p.messages)} mensagens")
    except Exception as e:
        logger.error(f"  ERRO: {e}")
        errors.append(("DeepSeek", e))

    # Qwen
    try:
        logger.info("Parsing Qwen...")
        p = QwenParser()
        p.parse(RAW / "Qwen Data March 26" / "Qwen Chat Export.json")
        p.save(PROCESSED)
        logger.info(f"  {len(p.conversations)} conversas, {len(p.messages)} mensagens")
    except Exception as e:
        logger.error(f"  ERRO: {e}")
        errors.append(("Qwen", e))

    # Perplexity
    try:
        logger.info("Parsing Perplexity...")
        p = PerplexityParser()
        p.parse(RAW / "Perplexity Data" / "perplexity-full-export.json")
        p.save(PROCESSED)
        logger.info(f"  {len(p.conversations)} conversas, {len(p.messages)} mensagens")
    except Exception as e:
        logger.error(f"  ERRO: {e}")
        errors.append(("Perplexity", e))

    # ChatGPT
    try:
        logger.info("Parsing ChatGPT...")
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
        logger.info(f"  {len(p.conversations)} conversas, {len(p.messages)} mensagens, {len(chatgpt_projects)} conv-project links")
    except Exception as e:
        logger.error(f"  ERRO: {e}")
        errors.append(("ChatGPT", e))

    # Claude.ai (export principal + delta + projects)
    try:
        logger.info("Parsing Claude.ai...")
        p = ClaudeAIParser()
        p.parse(RAW / "Claude Data Mar 26 2026" / "conversations.json")
        delta = RAW / "Claude Data Mar 30 2026" / "conversations.json"
        if delta.exists():
            existing_convs = {c.conversation_id: c for c in p.conversations}
            existing_msg_ids = {m.message_id for m in p.messages}
            p2 = ClaudeAIParser()
            p2.parse(delta)
            for c in p2.conversations:
                if c.conversation_id not in existing_convs:
                    p.conversations.append(c)
                elif c.updated_at > existing_convs[c.conversation_id].updated_at:
                    old = existing_convs[c.conversation_id]
                    old.updated_at = c.updated_at
                    old.title = c.title or old.title
            for m in p2.messages:
                if m.message_id not in existing_msg_ids:
                    p.messages.append(m)
            # Recontar message_count baseado nas mensagens reais
            msg_counts = {}
            for m in p.messages:
                msg_counts[m.conversation_id] = msg_counts.get(m.conversation_id, 0) + 1
            for c in p.conversations:
                if c.conversation_id in msg_counts:
                    c.message_count = msg_counts[c.conversation_id]
        # Projects (usa export mais recente)
        projects_file = RAW / "Claude Data Mar 30 2026" / "projects.json"
        if projects_file.exists():
            p.parse_projects(projects_file)
        p.save(PROCESSED)
        logger.info(f"  {len(p.conversations)} conversas, {len(p.messages)} mensagens, {len(p.projects)} projetos")
    except Exception as e:
        logger.error(f"  ERRO: {e}")
        errors.append(("Claude.ai", e))

    # Gemini (2 contas — parse ambas antes de salvar)
    try:
        logger.info("Parsing Gemini (2 contas)...")
        p = GeminiParser(account="pessoal")
        p.parse(RAW / "Gemini Data" / "account-1" / "gemini-enriched.json")
        p2 = GeminiParser(account="trabalho")
        p2.parse(RAW / "Gemini Data" / "account-2" / "gemini-enriched.json")
        p.conversations.extend(p2.conversations)
        p.messages.extend(p2.messages)
        p.save(PROCESSED)
        logger.info(f"  {len(p.conversations)} conversas, {len(p.messages)} mensagens")
    except Exception as e:
        logger.error(f"  ERRO: {e}")
        errors.append(("Gemini", e))

    # NotebookLM (3 contas — inventario + downloads)
    try:
        logger.info("Parsing NotebookLM (3 contas)...")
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
        logger.info(f"  {len(p.conversations)} notebooks, {len(p.messages)} mensagens, {len(p.guides)} guides, {len(p.sources)} sources")
    except Exception as e:
        logger.error(f"  ERRO: {e}")
        errors.append(("NotebookLM", e))

    # --- Fase 2A: CLIs ---

    # Gemini CLI
    try:
        logger.info("Parsing Gemini CLI...")
        p = GeminiCLIParser()
        p.parse(RAW / "Gemini CLI Data")
        p.save(PROCESSED)
        logger.info(f"  {len(p.conversations)} sessoes, {len(p.messages)} mensagens, {len(p.events)} tool events")
    except Exception as e:
        logger.error(f"  ERRO: {e}")
        errors.append(("Gemini CLI", e))

    # Codex
    try:
        logger.info("Parsing Codex...")
        p = CodexParser()
        p.parse(RAW / "Codex Data")
        p.save(PROCESSED)
        logger.info(f"  {len(p.conversations)} sessoes, {len(p.messages)} mensagens, {len(p.events)} tool events")
    except Exception as e:
        logger.error(f"  ERRO: {e}")
        errors.append(("Codex", e))

    # Claude Code (sessoes principais, sem subagents)
    try:
        logger.info("Parsing Claude Code...")
        p = ClaudeCodeParser()
        p.parse(RAW / "Claude Code Data")
        p.save(PROCESSED)
        logger.info(f"  {len(p.conversations)} sessoes, {len(p.messages)} mensagens, {len(p.events)} tool events")
    except Exception as e:
        logger.error(f"  ERRO: {e}")
        errors.append(("Claude Code", e))

    # --- Fase 3: Manual Saves ---

    # Clippings Obsidian
    try:
        logger.info("Parsing Clippings Obsidian...")
        p = ClippingsObsidianParser()
        p.parse(RAW / "Manual Saves" / "clippings-obsidian")
        p.save(PROCESSED)
        logger.info(f"  {len(p.conversations)} conversas, {len(p.messages)} mensagens")
    except Exception as e:
        logger.error(f"  ERRO: {e}")
        errors.append(("Clippings Obsidian", e))

    # Copypaste Web
    try:
        logger.info("Parsing Copypaste Web...")
        p = CopypasteWebParser()
        p.parse(RAW / "Manual Saves" / "copypaste-web")
        p.save(PROCESSED)
        logger.info(f"  {len(p.conversations)} conversas, {len(p.messages)} mensagens")
    except Exception as e:
        logger.error(f"  ERRO: {e}")
        errors.append(("Copypaste Web", e))

    # Terminal Claude Code
    try:
        logger.info("Parsing Terminal Claude Code...")
        p = TerminalClaudeCodeParser()
        p.parse(RAW / "Manual Saves" / "terminal-claude-code")
        p.save(PROCESSED)
        logger.info(f"  {len(p.conversations)} sessoes, {len(p.messages)} mensagens, {len(p.events)} tool events")
    except Exception as e:
        logger.error(f"  ERRO: {e}")
        errors.append(("Terminal Claude Code", e))

    # Merge
    logger.info("\nMerging...")
    merge_processed(PROCESSED, UNIFIED)
    logger.info("Done! Unified data in data/unified/")

    if errors:
        logger.warning(f"\n{len(errors)} parser(s) falharam:")
        for name, err in errors:
            logger.warning(f"  - {name}: {err}")


if __name__ == "__main__":
    run()

    # Backup DVC + push pro Google Drive (docs/dvc-runbook.md)
    import subprocess
    subprocess.run(["bash", str(Path(__file__).parent / "backup_to_dvc.sh")], check=False)
