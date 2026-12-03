"""0A 負責：資料存取層（repository.py）的測試。

上面兩個是老師的範例；請在「第一輪」「第二輪」下面加上你的測試。
提示：sample_db 裡有 1 號雨傘（圖書館）、2 號水壺（餐廳）、3 號雨傘（教室）。
"""
import pytest

import repository


# ---------------- 範例（老師提供）----------------
def test_add_item_returns_new_id(db):
    assert repository.add_item(db, "雨傘", "圖書館", "黑傘") == 1


def test_get_item_not_found_returns_none(db):
    assert repository.get_item(db, 99) is None


# ---------------- 第一輪：請從這裡開始加 ----------------


# ---------------- 第二輪：邊界與錯誤情況 ----------------

def test_get_item_returns_complete_data(sample_db):
    item = repository.get_item(sample_db, 1)
    assert item["id"] == 1
    assert item["category"] == "\u96e8\u5098"
    assert item["location"] == "\u5716\u66f8\u9928"
    assert item["status"] == "\u5f85\u8a8d\u9818"


def test_find_items_by_category(sample_db):
    items = repository.find_items(sample_db, category="\u96e8\u5098")
    assert [item["id"] for item in items] == [1, 3]


def test_find_items_by_location(sample_db):
    items = repository.find_items(sample_db, location="\u9910\u5ef3")
    assert [item["id"] for item in items] == [2]


def test_mark_claimed_updates_item(sample_db):
    assert repository.mark_claimed(sample_db, 1, "\u5c0f\u660e") is True
    item = repository.get_item(sample_db, 1)
    assert item["status"] == "\u5df2\u8a8d\u9818"
    assert item["claimer"] == "\u5c0f\u660e"


def test_count_claimed_by(sample_db):
    repository.mark_claimed(sample_db, 1, "\u5c0f\u660e")
    assert repository.count_claimed_by(sample_db, "\u5c0f\u660e") == 1


def test_category_stats(sample_db):
    stats = repository.category_stats(sample_db)
    umbrella = next(row for row in stats if row["類別"] == "\u96e8\u5098")
    assert umbrella["總件數"] == 2
    assert umbrella["待認領"] == 2

def test_find_items_excludes_claimed_items(sample_db):
    repository.mark_claimed(sample_db, 1, "小明")
    items = repository.find_items(sample_db)
    item_ids = [item["id"] for item in items]
    assert 1 not in item_ids
    assert 2 in item_ids
    assert 3 in item_ids
