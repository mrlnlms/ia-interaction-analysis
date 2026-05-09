"""Constantes compartilhadas pelos notebooks de data-profile."""

COLORS = {
    "claude_ai": "#7C3AED",
    "chatgpt": "#10a37f",
    "qwen": "#EAB308",
    "deepseek": "#2563EB",
    "perplexity": "#DC2626",
    "gemini": "#0EA5E9",
    "notebooklm": "#F59E0B",
    "claude_code": "#C084FC",
    "codex": "#1E40AF",
    "gemini_cli": "#BE185D",
    "grok": "#18181B",
    "kimi": "#6366F1",
}

LABELS = {
    "claude_ai": "Claude.ai",
    "chatgpt": "ChatGPT",
    "qwen": "Qwen",
    "deepseek": "DeepSeek",
    "perplexity": "Perplexity",
    "gemini": "Gemini",
    "notebooklm": "NotebookLM",
    "claude_code": "Claude Code",
    "codex": "Codex",
    "gemini_cli": "Gemini CLI",
    "grok": "Grok",
    "kimi": "Kimi",
}

TYPES = {
    "claude_ai": "web-chat",
    "chatgpt": "web-chat",
    "qwen": "web-chat",
    "deepseek": "web-chat",
    "perplexity": "web-chat",
    "gemini": "web-chat",
    "notebooklm": "web-rag",
    "claude_code": "cli",
    "codex": "cli",
    "gemini_cli": "cli",
    "grok": "web-chat",
    "kimi": "web-chat",
}

WEB_CHAT_SOURCES = [k for k, v in TYPES.items() if v == "web-chat"]
WEB_RAG_SOURCES = [k for k, v in TYPES.items() if v == "web-rag"]
CLI_SOURCES = [k for k, v in TYPES.items() if v == "cli"]
