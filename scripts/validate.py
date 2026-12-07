# -*- coding: utf-8 -*-
"""交付物自检：结构、字数、状态表、功能矩阵、来源与引用一致性。"""
import csv, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
DOCS = ROOT / "docs"

PRODUCTS = ("Nexudus", "OfficeRnD", "Cobot")
STATE_CODES = ("S1", "S2", "S3", "S4", "S5", "S6")
ALLOWED_PREFIX = ("支持", "部分", "未公开", "不支持")
MEMO = DOCS / "研究备忘录.md"


def read_csv(name):
    with (DATA / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def cjk_count(text):
    return len(re.findall(r"[\u4e00-\u9fff]", text))


def source_ids():
    return {r["source_id"] for r in read_csv("sources.csv")}


def check_required_files():
    errs = []
    for rel in ("README.md", "docs/研究备忘录.md", "docs/资源与房态状态枚举对照表.md",
                "docs/功能清单对比表.md", "data/sources.csv", "data/state_enums.csv",
                "data/feature_matrix.csv", "data/native_enums.csv",
                "scripts/validate.py", "tests/test_validate.py"):
        if not (ROOT / rel).is_file():
            errs.append(f"缺少文件: {rel}")
    return errs


def check_memo():
    errs = []
    if not MEMO.is_file():
        return ["缺少研究备忘录"]
    text = MEMO.read_text(encoding="utf-8")
    n = cjk_count(text)
    if not 3000 <= n <= 5000:
        errs.append(f"备忘录汉字数 {n} 不在 3000-5000")
    for heading in ("对象", "做法", "可借鉴点", "不适用点", "公开来源"):
        if text.count(heading) < 5:
            errs.append(f"备忘录五段结构不足: {heading} 出现 {text.count(heading)} 次")
    for kw in ("数据出境", "不接入", "海外支付", "只借鉴"):
        if kw not in text:
            errs.append(f"备忘录缺少关键论述: {kw}")
    if "2026-12-07" not in text:
        errs.append("备忘录缺少来源访问日期")
    return errs


def check_states():
    errs = []
    rows = read_csv("state_enums.csv")
    if len(rows) != 18:
        errs.append(f"状态表应为 18 行，实际 {len(rows)}")
    ids = source_ids()
    for p in PRODUCTS:
        sub = [r for r in rows if r["product"] == p]
        if {r["state_code"] for r in sub} != set(STATE_CODES):
            errs.append(f"{p} 状态码不完整: {[r['state_code'] for r in sub]}")
    for r in rows:
        for col in ("state_zh", "native_ref", "meaning", "entry_criteria", "note"):
            if not r[col].strip():
                errs.append(f"{r['product']} {r['state_code']} 字段 {col} 为空")
        nxt = [x.strip() for x in r["next_states"].split(",") if x.strip()]
        for x in nxt:
            if x not in STATE_CODES:
                errs.append(f"{r['product']} {r['state_code']} 非法下一状态 {x}")
        for sid in r["source_ids"].split("|"):
            if sid not in ids:
                errs.append(f"{r['product']} {r['state_code']} 引用未知来源 {sid}")
    return errs


def check_features():
    errs = []
    rows = read_csv("feature_matrix.csv")
    if len(rows) < 20:
        errs.append(f"功能矩阵应不少于 20 项，实际 {len(rows)}")
    ids = source_ids()
    for r in rows:
        for p in ("nexudus", "officernd", "cobot"):
            cell = r[p].strip()
            if not cell:
                errs.append(f"{r['no']} {p} 为空")
            elif not cell.startswith(ALLOWED_PREFIX):
                errs.append(f"{r['no']} {p} 结论未以 支持/部分/未公开/不支持 开头")
        for sid in r["source_ids"].split("|"):
            if sid not in ids:
                errs.append(f"{r['no']} 引用未知来源 {sid}")
    return errs


def check_sources():
    errs = []
    rows = read_csv("sources.csv")
    if len(rows) < 8:
        errs.append(f"来源应不少于 8 条，实际 {len(rows)}")
    seen = set()
    help_api = 0
    for r in rows:
        sid = r["source_id"]
        if sid in seen:
            errs.append(f"来源编号重复: {sid}")
        seen.add(sid)
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", r["access_date"]):
            errs.append(f"{sid} 访问日期格式错误")
        if not r["url"].startswith("https://"):
            errs.append(f"{sid} 非 https 链接")
        if not r["used_for"].strip():
            errs.append(f"{sid} 缺少用途说明")
        if r["source_type"] in ("帮助中心", "API文档"):
            help_api += 1
    if help_api < 5:
        errs.append(f"帮助中心/API 文档仅 {help_api} 条，少于 5")
    for p in PRODUCTS:
        if not any(r["product"] == p for r in rows):
            errs.append(f"缺少 {p} 来源")
    return errs


def check_citations():
    errs = []
    ids = source_ids()
    texts = [MEMO.read_text(encoding="utf-8")]
    for name in ("state_enums.csv", "feature_matrix.csv", "native_enums.csv"):
        texts.append((DATA / name).read_text(encoding="utf-8"))
    used = set()
    for t in texts:
        used |= set(re.findall(r"S\d{2}", t))
    unknown = sorted(used - ids)
    if unknown:
        errs.append(f"引用了未登记来源: {unknown}")
    unused = sorted(ids - used)
    if unused:
        errs.append(f"登记但未使用来源: {unused}")
    return errs


def check_json():
    errs = []
    try:
        states = json.loads((DATA / "state_enums.json").read_text(encoding="utf-8"))
        feats = json.loads((DATA / "feature_matrix.json").read_text(encoding="utf-8"))
        srcs = json.loads((DATA / "sources.json").read_text(encoding="utf-8"))
    except Exception as e:
        return [f"JSON 解析失败: {e}"]
    if sum(len(v) for v in states.values()) != len(read_csv("state_enums.csv")):
        errs.append("state_enums.json 与 CSV 行数不一致")
    if len(feats) != len(read_csv("feature_matrix.csv")):
        errs.append("feature_matrix.json 与 CSV 行数不一致")
    if len(srcs) != len(read_csv("sources.csv")):
        errs.append("sources.json 与 CSV 行数不一致")
    return errs


def check_no_local_paths():
    errs = []
    pattern = re.compile(r"[A-Za-z]:\\\\|127\.0\.0\.1|localhost")
    for path in [MEMO, ROOT / "README.md"] + list(DOCS.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        if pattern.search(text):
            errs.append(f"{path.name} 含本机路径或本地地址")
    return errs


def main():
    rows = read_csv("state_enums.csv")
    feats = read_csv("feature_matrix.csv")
    srcs = read_csv("sources.csv")
    help_api = sum(1 for r in srcs if r["source_type"] in ("帮助中心", "API文档"))
    print(f"memo CJK chars: {cjk_count(MEMO.read_text(encoding='utf-8'))}")
    print(f"state rows: {len(rows)} " + ", ".join(f"{p}={sum(1 for r in rows if r['product']==p)}" for p in PRODUCTS))
    print(f"feature rows: {len(feats)}")
    print(f"native enum rows: {len(read_csv('native_enums.csv'))}")
    print(f"sources: {len(srcs)} (help-center/API: {help_api})")
    print(f"source access dates: {sorted({r['access_date'] for r in srcs})}")
    checks = [check_required_files(), check_memo(), check_states(), check_features(),
              check_sources(), check_citations(), check_json(), check_no_local_paths()]
    errors = [e for group in checks for e in group]
    if errors:
        print("\nFAILED:")
        for e in errors:
            print(" -", e)
        return 1
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
