"""0C 負責：AI 解讀層（ai_parser.py）的測試。

這一層不呼叫真的 AI：直接把「AI 可能的回覆」交給 parse_reply()，檢查整理出來的欄位。
上面兩個是老師的範例；請在「第一輪」「第二輪」下面加上你的測試。
"""
import pytest

import ai_parser


# ---------------- 範例（老師提供）----------------
def test_parse_standard_reply():
    result = ai_parser.parse_reply("登記|雨傘|圖書館", "我在圖書館撿到一把傘")
    assert result["action"] == "登記"
    assert result["category"] == "雨傘"


@pytest.mark.parametrize("reply, user_text, field, expected", [
    ("", "隨便說說", "action", "未知"),          # AI 沒回覆
])
def test_parse_reply_fields(reply, user_text, field, expected):
    assert ai_parser.parse_reply(reply, user_text)[field] == expected


# ---------------- 第一輪：請從這裡開始加 ----------------


# ---------------- 第二輪：邊界與錯誤情況 ----------------

def test_parse_reply_extracts_item_id():
    result = ai_parser.parse_reply("認領|雨傘|圖書館", "我要認領 3 號")
    assert result["action"] == "認領"
    assert result["item_id"] == 3


def test_parse_reply_empty_response():
    result = ai_parser.parse_reply("", "我想找東西")
    assert result["action"] == "未知"
    assert result["category"] == "未知"
    assert result["location"] == "未知"
    assert result["item_id"] is None


def test_parse_reply_ignores_unknown_values():
    result = ai_parser.parse_reply("奇怪動作|奇怪物品|奇怪地點", "我要找東西")
    assert result["action"] == "未知"
    assert result["category"] == "未知"
    assert result["location"] == "未知"


def test_make_fake_ask_returns_answer():
    ask = ai_parser.make_fake_ask({"測試": "查詢|雨傘|圖書館"})
    assert ask("測試") == "查詢|雨傘|圖書館"
    assert ask("不存在的內容") == ""
