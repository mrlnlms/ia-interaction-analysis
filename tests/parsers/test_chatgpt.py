import json
import pytest
from pathlib import Path
from src.parsers.chatgpt import ChatGPTParser
import pandas as pd


FIXTURE = {
    "export_date": "2026-03-27T18:13:46.494Z",
    "tool": "GPT2Claude Migration Kit v2.7",
    "format_version": 7,
    "total_conversations": 2,
    "conversations": [
        {
            "id": "conv-gpt1",
            "title": "Simple chat",
            "create_time": "2025-08-01T10:00:00Z",
            "update_time": "2025-08-01T10:05:00Z",
            "model": "gpt-4o",
            "message_count": 2,
            "messages": [
                {"role": "user", "content": "Hello", "timestamp": 1722502800.0},
                {"role": "assistant", "content": "Hi there!", "timestamp": 1722502810.0},
            ],
        },
        {
            "id": "conv-gpt2",
            "title": "Research chat",
            "create_time": "2025-09-15T20:00:00Z",
            "update_time": "2025-09-15T20:10:00Z",
            "model": "gpt-4o",
            "message_count": 3,
            "messages": [
                {"role": "user", "content": "Search for mixed methods", "timestamp": 1726430400.0},
                {"role": "tool", "content": "{\"content_type\":\"super_widget\",\"urls\":[\"https://example.com\"]}", "timestamp": 1726430405.0, "model": "research"},
                {"role": "assistant", "content": "Here are the results...", "timestamp": 1726430410.0},
            ],
        },
    ],
}


def _write_fixture(tmp_path, data):
    p = tmp_path / "export.json"
    p.write_text(json.dumps(data))
    return p


def test_chatgpt_simple(tmp_path):
    path = _write_fixture(tmp_path, FIXTURE)
    parser = ChatGPTParser()
    parser.parse(path)
    assert len(parser.conversations) == 2
    conv = parser.conversations[0]
    assert conv.conversation_id == "conv-gpt1"
    assert conv.source == "chatgpt"
    assert conv.title == "Simple chat"
    assert conv.model == "gpt-4o"
    assert conv.mode == "chat"


def test_chatgpt_tool_message_merged(tmp_path):
    path = _write_fixture(tmp_path, FIXTURE)
    parser = ChatGPTParser()
    parser.parse(path)
    conv2_msgs = [m for m in parser.messages if m.conversation_id == "conv-gpt2"]
    assert len(conv2_msgs) == 2
    asst = conv2_msgs[1]
    assert asst.role == "assistant"
    assert asst.content == "Here are the results..."
    assert asst.tool_results is not None
    assert "super_widget" in asst.tool_results


def test_chatgpt_research_mode(tmp_path):
    path = _write_fixture(tmp_path, FIXTURE)
    parser = ChatGPTParser()
    parser.parse(path)
    conv = parser.conversations[1]
    assert conv.mode == "research"


def test_chatgpt_timestamps_from_float(tmp_path):
    path = _write_fixture(tmp_path, FIXTURE)
    parser = ChatGPTParser()
    parser.parse(path)
    msg = parser.messages[0]
    assert msg.created_at == pd.Timestamp(1722502800.0, unit="s")
