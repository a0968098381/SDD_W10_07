from SDD_W10_07.tests.conftest import sample_db
import pytest
import service
import repository


def test_report_found_normal(db):
    result = service.report_found(db, "雨傘", "圖書館")
    assert result["ok"] is True


@pytest.mark.parametrize("item_id, claimer, expected_ok", [
    (1, "小明", True),
    (99, "小明", False),
])
def test_claim(sample_db, item_id, claimer, expected_ok):
    result = service.claim(sample_db, item_id, claimer)
    assert result["ok"] is expected_ok


def test_search_without_conditions_returns_failure(sample_db):
    result = service.search(sample_db)
    assert result["ok"] is False


def test_claim_without_name_returns_failure(sample_db):
    result = service.claim(sample_db, 1, "")
    assert result["ok"] is False


def test_claim_already_claimed_item_returns_failure(sample_db):
    repository.mark_claimed(sample_db, 1, "小明")
    result = service.claim(sample_db, 1, "小華")
    assert result["ok"] is False


def test_search_nonexistent_category_returns_no_items(sample_db):
    result = service.search(sample_db, category="不存在的分類")
    assert result["ok"] is True
    assert result["data"]["items"] == []

# ---------------- W12 第⼀輪 ----------------
def test_w12_count_waiting(sample_db):
    assert service.count_waiting(sample_db) == 3