"""Busca conversas na base unified de interações AI.

Wrapper pra consumo cross-projeto. Imprime no stdout (formato compacto).

Uso:
    python scripts/search-conversations.py --query "kappa"                      # busca em todas as fontes
    python scripts/search-conversations.py --query "kappa" --source claude_ai   # filtra fonte
    python scripts/search-conversations.py --query "kappa" --limit 5
    python scripts/search-conversations.py --show <conversation_id>             # imprime conv inteira
    python scripts/search-conversations.py --entity "Obsidian Qualia Coding"    # via curated layer
    python scripts/search-conversations.py --schema                             # mostra schema das views

Combinações funcionam: --query + --source + --entity + --limit.
"""

import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.db import DuckDBManager  # noqa: E402

VALID_SOURCES = [
    "claude_ai", "chatgpt", "qwen", "deepseek", "perplexity", "gemini",
    "notebooklm", "claude_code", "codex", "gemini_cli",
]


def cmd_search(args, db):
    where_clauses = []
    if args.source:
        where_clauses.append(f"c.source = '{args.source}'")
    if args.exclude_subagents:
        where_clauses.append("(c.interaction_type = 'human_ai' OR c.interaction_type IS NULL)")
        where_clauses.append("c.title NOT LIKE '[orphan parent%'")

    if args.query:
        term = args.query.lower().replace("'", "''")
        msg_filter = (
            f"c.conversation_id IN (SELECT DISTINCT conversation_id FROM messages "
            f"WHERE LOWER(COALESCE(content, '')) LIKE '%{term}%')"
        )
        where_clauses.append(msg_filter)

    if args.entity:
        import pandas as pd
        # Usa entity_hierarchy (com multi-membership) e busca em todos os 3 niveis.
        hier_path = PROJECT_ROOT / "data/curated/entity_hierarchy.parquet"
        hier = pd.read_parquet(hier_path)
        match = (
            (hier["entity"] == args.entity)
            | (hier["sub_entity"] == args.entity)
            | (hier["sub_sub_entity"] == args.entity)
        )
        ent_ids = hier[match]["conversation_id"].unique().tolist()
        if not ent_ids:
            print(f"[no convs found for entity/sub_entity/sub_sub_entity '{args.entity}']", file=sys.stderr)
            print("[dica: rodar --list-entities pra ver valores disponiveis]", file=sys.stderr)
            return
        ids_sql = ",".join(f"'{i}'" for i in ent_ids)
        where_clauses.append(f"c.conversation_id IN ({ids_sql})")

    where = " AND ".join(where_clauses) if where_clauses else "1=1"

    sql = f"""
    SELECT c.conversation_id, c.source, c.title, c.created_at, c.message_count, c.url
    FROM conversations c
    WHERE {where}
    ORDER BY c.created_at DESC
    LIMIT {args.limit}
    """
    res = db.query(sql)
    if res.empty:
        print("[no results]")
        return
    import pandas as pd
    for _, r in res.iterrows():
        ts = r["created_at"].strftime("%Y-%m-%d") if pd.notna(r["created_at"]) else "?"
        msg_n = int(r["message_count"]) if pd.notna(r["message_count"]) else 0
        title = r["title"] if pd.notna(r["title"]) else "[no title]"
        print(f"{r['conversation_id']}  [{r['source']}, {ts}, {msg_n} msgs]  {title}")
        if pd.notna(r.get("url")):
            print(f"    {r['url']}")


def cmd_show(args, db):
    msgs = db.query(f"""
    SELECT sequence, role, LENGTH(COALESCE(content, '')) AS chars, content
    FROM messages
    WHERE conversation_id = '{args.show}'
    ORDER BY sequence
    """)
    if msgs.empty:
        print(f"[conversation {args.show} not found]", file=sys.stderr)
        return

    title = db.query(
        f"SELECT title, source, created_at FROM conversations WHERE conversation_id = '{args.show}'"
    )
    if not title.empty:
        t = title.iloc[0]
        print(f"# {t['title']}  [{t['source']}, {t['created_at']}]\n")

    for _, r in msgs.iterrows():
        print(f"\n{'='*70}")
        print(f"[{r['sequence']}] {r['role'].upper()} ({r['chars']} chars)")
        print("="*70)
        print(r["content"])


def cmd_schema():
    print("""# Schema das views DuckDB (registradas pelo DuckDBManager)

conversations:
  conversation_id, source, title, created_at, updated_at, message_count, model,
  account, mode, project, url, interaction_type, parent_session_id

messages:
  message_id, conversation_id, source, sequence, role, content, model, created_at,
  account, token_count, word_count, attachment_names, content_types, thinking, tool_results

conversation_projects:
  conversation_id, project_tag, tagged_by, confidence

events (tool calls de Claude Code/Codex/Gemini CLI):
  event_id, conversation_id, message_id, source, event_type, tool_name, file_path,
  command, duration_ms, success, metadata_json

# Sources (10):
""" + "  " + ", ".join(VALID_SOURCES) + """

# Curated layer (em data/curated/, ler com pd.read_parquet):
- enriched_projects.parquet         (conversation_id, project_group, method)
- topics_vocabulary.parquet         (topic, topic_type)
- conversation_topics.parquet       (conversation_id, topic, role)
- entity_hierarchy.parquet          (4-level hierarchy, multi-membership preservado)
- entity_hierarchy_consolidated.parquet  (single-PG, 1 row per conv)
- chatgpt_voice_candidates.parquet  (voice mode classification)

# Notas:
- Subagents Claude Code: WHERE interaction_type = 'human_ai' (ai_ai = subagent, distorce contagem)
- Stubs órfãos CC: title NOT LIKE '[orphan parent%' (352 sessões com JSONL raiz perdido)
- Use --exclude-subagents pra aplicar os dois filtros automaticamente
""")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--query", help="termo full-text em messages.content")
    parser.add_argument("--source", choices=VALID_SOURCES, help="filtrar por fonte")
    parser.add_argument("--entity", help="filtrar por entity/sub_entity/sub_sub_entity (curated layer, ex: 'Obsidian Qualia Coding')")
    parser.add_argument("--list-entities", action="store_true", help="lista valores disponiveis em entity/sub_entity")
    parser.add_argument("--limit", type=int, default=20, help="máx de resultados (default 20)")
    parser.add_argument("--exclude-subagents", action="store_true", help="filtra subagents Claude Code e stubs órfãos")
    parser.add_argument("--show", help="imprime conversa inteira (passa conversation_id)")
    parser.add_argument("--schema", action="store_true", help="mostra schema das views")
    args = parser.parse_args()

    if args.schema:
        cmd_schema()
        return

    if args.list_entities:
        import pandas as pd
        hier = pd.read_parquet(PROJECT_ROOT / "data/curated/entity_hierarchy.parquet")
        print("# entity (top-level, agrupador):")
        print(hier["entity"].value_counts().to_string())
        print("\n# sub_entity (nivel projeto, ex: 'Obsidian Qualia Coding'):")
        print(hier["sub_entity"].dropna().value_counts().head(40).to_string())
        return

    db = DuckDBManager(str(PROJECT_ROOT / "data/unified"))
    try:
        if args.show:
            cmd_show(args, db)
        else:
            cmd_search(args, db)
    finally:
        db.close()


if __name__ == "__main__":
    main()
