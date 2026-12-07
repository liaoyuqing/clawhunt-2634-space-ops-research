# -*- coding: utf-8 -*-
import csv, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import validate as v  # noqa: E402


def test_required_files():
    assert v.check_required_files() == []


def test_memo_cjk_range():
    n = v.cjk_count(v.MEMO.read_text(encoding="utf-8"))
    assert 3000 <= n <= 5000, n


def test_memo_structure():
    text = v.MEMO.read_text(encoding="utf-8")
    for h in ("对象", "做法", "可借鉴点", "不适用点", "公开来源"):
        assert text.count(h) >= 5, h


def test_memo_required_arguments():
    text = v.MEMO.read_text(encoding="utf-8")
    for kw in ("数据出境", "不接入", "海外支付", "只借鉴", "2026-12-07"):
        assert kw in text, kw


def test_state_table_shape():
    rows = v.read_csv("state_enums.csv")
    assert len(rows) == 18
    for p in v.PRODUCTS:
        assert {r["state_code"] for r in rows if r["product"] == p} == set(v.STATE_CODES)


def test_state_next_states_are_valid():
    rows = v.read_csv("state_enums.csv")
    for r in rows:
        for x in filter(None, (s.strip() for s in r["next_states"].split(","))):
            assert x in v.STATE_CODES, (r["product"], r["state_code"], x)


def test_state_sources_exist():
    ids = v.source_ids()
    for r in v.read_csv("state_enums.csv"):
        for sid in r["source_ids"].split("|"):
            assert sid in ids


def test_feature_matrix_size():
    assert len(v.read_csv("feature_matrix.csv")) >= 20


def test_feature_cells_have_conclusions():
    for r in v.read_csv("feature_matrix.csv"):
        for p in ("nexudus", "officernd", "cobot"):
            assert r[p].startswith(v.ALLOWED_PREFIX), (r["no"], p, r[p])


def test_sources_have_access_dates():
    rows = v.read_csv("sources.csv")
    assert len(rows) >= 8
    for r in rows:
        assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", r["access_date"]), r["source_id"]
        assert r["url"].startswith("https://")


def test_help_center_and_api_sources():
    rows = v.read_csv("sources.csv")
    n = sum(1 for r in rows if r["source_type"] in ("帮助中心", "API文档"))
    assert n >= 5, n


def test_citations_resolve():
    assert v.check_citations() == []


def test_json_mirrors_csv():
    assert v.check_json() == []


def test_no_machine_specific_paths():
    assert v.check_no_local_paths() == []
