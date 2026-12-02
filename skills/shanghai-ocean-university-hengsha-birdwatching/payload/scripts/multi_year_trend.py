#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
scripts/multi_year_trend.py — 多年物候趋势分析 (v1.4.0)

用途:
  读取由 scripts/export_xlsx.py 生成的若干 xlsx 物候台账,聚合多年观测数据,
  输出 Markdown 趋势报告 (+ --json 输出机器可读数据)。

  v1.4.0 修复:
  1. DOY 中位参考改为**解析 references/migration-curve.md**(此前硬编码在脚本内,
     与文档形成双份真值源;现在文档是唯一真值源,解析失败才回落内置值并告警);
  2. 学名归一化:接受同名异名(如 Eurynorhynchus pygmeus → Calidris pygmaea),
     避免旧学名记录被静默丢弃;
  3. 首见(FOS)/末见(LOS)按迁徙季拆分:首见取春季窗口(DOY ≤ 180)内最早,
     末见取秋季窗口(DOY ≥ 180)内最晚,不再把春秋混算成一个极值;
  4. 缺数据的单元格输出 ``-`` 而非 ``None``;
  5. 实现 migration-curve.md §4 声称的 ``--include-unconfirmed``:默认排除未确认记录。

调用:
  python scripts/multi_year_trend.py --input ./archive/pheno-2024.xlsx ./archive/pheno-2025.xlsx \
      --output ./archive/multi-year-report.md
  python scripts/multi_year_trend.py -i ./archive/*.xlsx -o ./archive/report.md --json

依赖:openpyxl
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_ROOT = SCRIPT_DIR.parent
REF_CURVE = SKILL_ROOT / "references" / "migration-curve.md"

SKILL_VERSION = "1.4.0"
CITATION = "@user_a730098d/shanghai-ocean-university-hengsha-birdwatching v{0}".format(SKILL_VERSION)

# 关注种(规范学名)及其可接受的同物异名。台账里写哪种都能聚合。
FOCUS_SPECIES: Dict[str, Tuple[str, Tuple[str, ...]]] = {
    "Calidris tenuirostris": ("Great Knot", ("Totanus tenuirostris",)),
    "Limosa lapponica": ("Bar-tailed Godwit", ()),
    "Calidris ferruginea": ("Curlew Sandpiper", ()),
    "Calidris ruficollis": ("Red-necked Stint", ()),
    "Xenus cinereus": ("Terek Sandpiper", ("Tringa cinerea",)),
    "Calidris pygmaea": ("Spoon-billed Sandpiper", ("Eurynorhynchus pygmeus", "Calidris pygmeus")),
    "Anarhynchus mongolus": ("Siberian Sand Plover", ("Charadrius mongolus",)),
    "Anarhynchus leschenaultii": ("Greater Sand Plover", ("Charadrius leschenaultii",)),
}

# migration-curve.md 解析失败时的兜底中位 DOY(春季, 秋季);仅作降级,正常应走文档
FALLBACK_REFS: Dict[str, Tuple[int, int]] = {
    "Calidris tenuirostris": (108, 275),
    "Limosa lapponica": (105, 280),
    "Calidris ferruginea": (130, 260),
    "Calidris ruficollis": (115, 280),
    "Xenus cinereus": (120, 268),
    "Calidris pygmaea": (115, 265),
    "Anarhynchus mongolus": (112, 270),
    "Anarhynchus leschenaultii": (116, 272),
}

REQUIRED_RECORD_FIELDS = {
    "date",
    "time",
    "location_type",
    "species_scientific",
    "species_zh",
    "abundance",
    "behavior",
    "habitat",
    "observer_name",
    "confidence",
}

SPRING_END_DOY = 180  # 1-6 月按春季迁徙窗口处理
OUTLIER_THRESHOLD = 21  # 与参考中位偏差 > 21 天 → 需人工复核
LOW_CONFIRMED_RATE = 0.4


def normalize_species(sci: str) -> str:
    """同物异名归一到规范学名。"""
    name = (sci or "").strip()
    if not name:
        return ""
    for canonical, (_en, aliases) in FOCUS_SPECIES.items():
        if name.lower() == canonical.lower():
            return canonical
        for alias in aliases:
            if name.lower() == alias.lower():
                return canonical
    return name


def doy_from_iso(date_str: str) -> Optional[int]:
    m = re.match(r"^(\d{4})-(\d{2})-(\d{2})$", (date_str or "").strip())
    if not m:
        return None
    try:
        return int(datetime.strptime(date_str.strip(), "%Y-%m-%d").strftime("%j"))
    except ValueError:
        return None


def load_reference_curves(path: Path) -> Tuple[Dict[str, Tuple[int, int]], bool]:
    """从 references/migration-curve.md 的 §2.1 迁徙鸻鹬表解析 (春季中位 DOY, 秋季中位 DOY)。"""
    if not path.exists():
        return {}, False
    text = path.read_text(encoding="utf-8")
    start = text.find("### 2.1")
    end = text.find("### 2.2")
    if start == -1:
        return {}, False
    block = text[start : end if end != -1 else len(text)]

    refs: Dict[str, Tuple[int, int]] = {}
    row_re = re.compile(r"^\|\s*([^|]+)\(([A-Z][a-z]+ [a-z]+)\)\s*\|(.+)$")
    for line in block.splitlines():
        m = row_re.match(line.strip())
        if not m:
            continue
        sci = m.group(2).strip()
        cols = [c.strip() for c in m.group(3).split("|")]
        if len(cols) < 2:
            continue

        def first_int(cell: str) -> Optional[int]:
            found = re.search(r"\d+", cell)
            return int(found.group()) if found else None

        spring, autumn = first_int(cols[0]), first_int(cols[1])
        if spring is None or autumn is None:
            continue
        refs[normalize_species(sci)] = (spring, autumn)
    return refs, bool(refs)


def read_xlsx_records(xlsx_path: Path) -> List[Dict[str, str]]:
    from openpyxl import load_workbook  # type: ignore

    wb = load_workbook(xlsx_path, data_only=True, read_only=True)
    if "Records" not in wb.sheetnames:
        print("[WARN] {0} 缺少 Records 工作表,跳过".format(xlsx_path))
        return []
    ws = wb["Records"]
    rows_iter = ws.iter_rows(values_only=True)
    try:
        header = next(rows_iter)
    except StopIteration:
        return []
    header_list = [(h or "").strip() if isinstance(h, str) else "" for h in header]
    missing = REQUIRED_RECORD_FIELDS - set(header_list)
    if missing:
        print("[ERR]  {0} 缺字段: {1}".format(xlsx_path, ", ".join(sorted(missing))))
        return []
    out: List[Dict[str, str]] = []
    for row in rows_iter:
        record = {
            header_list[i]: (str(row[i]) if i < len(row) and row[i] is not None else "")
            for i in range(len(header_list))
        }
        if not any((v or "").strip() for v in record.values()):
            continue
        record["species_scientific"] = normalize_species(record.get("species_scientific", ""))
        out.append({k: (v or "").strip() for k, v in record.items()})
    return out


def aggregate_by_year(records: List[Dict[str, str]]) -> Dict[str, Dict[str, object]]:
    by_year: Dict[str, Dict[str, object]] = defaultdict(
        lambda: {"records_total": 0, "confirmed_total": 0, "species_counter": Counter()}
    )
    for r in records:
        date_str = r.get("date", "")
        if not date_str:
            continue
        slot = by_year[date_str[:4]]
        slot["records_total"] = int(slot["records_total"]) + 1  # type: ignore[arg-type]
        if r.get("confidence") == "confirmed":
            slot["confirmed_total"] = int(slot["confirmed_total"]) + 1  # type: ignore[arg-type]
        slot["species_counter"][r.get("species_scientific", "?")] += 1  # type: ignore[index]
    return by_year


def season_extremes(records: List[Dict[str, str]]) -> Tuple[Dict[str, Dict[str, object]], Dict[str, Dict[str, object]]]:
    """返回 (春季首见, 秋季末见)。春季窗口 DOY ≤ 180,秋季窗口 DOY > 180。"""
    spring: Dict[str, Dict[str, object]] = {}
    autumn: Dict[str, Dict[str, object]] = {}
    for r in records:
        sci = r.get("species_scientific", "")
        if sci not in FOCUS_SPECIES:
            continue
        doy = doy_from_iso(r.get("date", ""))
        if doy is None:
            continue
        if doy <= SPRING_END_DOY:
            cur = spring.get(sci)
            if cur is None or doy < int(cur["doy"]):  # type: ignore[arg-type]
                spring[sci] = {"doy": doy, "date": r.get("date", ""), "year": r.get("date", "")[:4]}
        else:
            cur = autumn.get(sci)
            if cur is None or doy > int(cur["doy"]):  # type: ignore[arg-type]
                autumn[sci] = {"doy": doy, "date": r.get("date", ""), "year": r.get("date", "")[:4]}
    return spring, autumn


def zh_name_of(sci: str, records: List[Dict[str, str]]) -> str:
    for r in records:
        if r.get("species_scientific") == sci and r.get("species_zh"):
            return r["species_zh"]
    return "-"


def render_markdown(
    records: List[Dict[str, str]],
    by_year: Dict[str, Dict[str, object]],
    spring: Dict[str, Dict[str, object]],
    autumn: Dict[str, Dict[str, object]],
    refs: Dict[str, Tuple[int, int]],
    refs_from_doc: bool,
    excluded_unconfirmed: int,
    as_json: bool,
) -> str:
    if as_json:
        return json.dumps(
            {
                "by_year": {
                    y: {**v, "species_counter": dict(v["species_counter"])}  # type: ignore[arg-defined]
                    for y, v in by_year.items()
                },
                "first_arrival_spring": spring,
                "last_departure_autumn": autumn,
                "reference_median_doy": {k: {"spring": v[0], "autumn": v[1]} for k, v in refs.items()},
                "reference_source": "references/migration-curve.md" if refs_from_doc else "builtin_fallback",
                "records_used": len(records),
                "excluded_unconfirmed": excluded_unconfirmed,
            },
            ensure_ascii=False,
            default=str,
            indent=2,
        )

    lines: List[str] = []
    lines.append("# 横沙 / 长江口多年物候趋势报告")
    lines.append("")
    lines.append("> 由 `scripts/multi_year_trend.py` v{0} 自动产出,源数据为 `export_xlsx.py` 生成的物候台账".format(SKILL_VERSION))
    lines.append(">")
    lines.append("> 本报告为**概率性参考**:迁徙节律存在年际波动,参考中位 DOY 用于对照,不构成物候预测。")
    if not refs_from_doc:
        lines.append(">")
        lines.append("> **数据状态告警**:未能从 `references/migration-curve.md` 解析参考中位,已回落脚本内置兜底值,请检查参考文档。")
    lines.append("")

    lines.append("## 一、年度汇总")
    lines.append("")
    lines.append("| 年份 | 记录条数 | 鸟类数 | confirmed_rate | 数据质量提示 |")
    lines.append("|---|---|---|---|---|")
    for y in sorted(by_year.keys()):
        slot = by_year[y]
        rec_total = int(slot["records_total"])  # type: ignore[arg-type]
        conf = int(slot["confirmed_total"])  # type: ignore[arg-type]
        species_count = len(slot["species_counter"])  # type: ignore[arg-defined]
        rate = (conf / rec_total) if rec_total else 0.0
        note = "偏低,建议复核后再对外引用" if rate < LOW_CONFIRMED_RATE else "-"
        lines.append("| {0} | {1} | {2} | {3:.1%} | {4} |".format(y, rec_total, species_count, rate, note))
    lines.append("")

    lines.append("## 二、年度 Top 10 (观测频次)")
    lines.append("")
    for y in sorted(by_year.keys()):
        top = by_year[y]["species_counter"].most_common(10)  # type: ignore[arg-defined]
        lines.append("### {0}".format(y))
        lines.append("")
        lines.append("| 排名 | 学名 | 中文名 | 频次 |")
        lines.append("|---|---|---|---|")
        for i, (sci, n) in enumerate(top, 1):
            lines.append("| {0} | {1} | {2} | {3} |".format(i, sci, zh_name_of(sci, records), n))
        lines.append("")

    lines.append("## 三、迁徙物候 (关注种春季首见 / 秋季末见)")
    lines.append("")
    lines.append("| 学名 | 中文名 | 参考春季中位 | 首见 DOY | 首见日期 | 参考秋季中位 | 末见 DOY | 末见日期 | 异常标记 |")
    lines.append("|---|---|---|---|---|---|---|---|---|")
    for sci, (en_name, _aliases) in FOCUS_SPECIES.items():
        ref_spring, ref_autumn = refs.get(sci, FALLBACK_REFS.get(sci, (None, None)))  # type: ignore[assignment]
        sp = spring.get(sci)
        au = autumn.get(sci)
        flag = "-"
        if sp is not None and ref_spring:
            if abs(int(sp["doy"]) - int(ref_spring)) > OUTLIER_THRESHOLD:  # type: ignore[arg-type]
                flag = "⚠ yes"
        lines.append(
            "| {0} | {1} | {2} | {3} | {4} | {5} | {6} | {7} | {8} |".format(
                sci,
                zh_name_of(sci, records) if zh_name_of(sci, records) != "-" else en_name + " / 本地无记录",
                ref_spring if ref_spring else "-",
                sp["doy"] if sp else "-",
                sp["date"] if sp else "-",
                ref_autumn if ref_autumn else "-",
                au["doy"] if au else "-",
                au["date"] if au else "-",
                flag,
            )
        )
    lines.append("")
    lines.append("> 异常标记:春季首见 DOY 与参考中位偏差 > {0} 天,需人工复核。".format(OUTLIER_THRESHOLD))
    lines.append("> 春季窗口 = DOY ≤ {0};秋季窗口 = DOY > {0}。春秋分开统计,避免同一物种的春秋两次过境被混算。".format(SPRING_END_DOY))
    lines.append("")

    lines.append("## 四、数据质量与样本说明")
    lines.append("")
    lines.append("- 参与统计记录数:{0}".format(len(records)))
    lines.append("- 已排除 `unconfirmed` 记录数:{0}(如需纳入请加 `--include-unconfirmed`,纳入会显著拉低结论可信度)".format(excluded_unconfirmed))
    lines.append("- 参考中位 DOY 来源:{0}".format("`references/migration-curve.md`(文档驱动)" if refs_from_doc else "脚本内置兜底值(文档解析失败)"))
    lines.append("- 建议:单年样本少于 3 年时,本报告只作现场台账对照,不宜作为趋势结论对外发表。")
    lines.append("")

    lines.append("## 五、原始数据与引用")
    lines.append("")
    lines.append("- Skill:`shanghai-ocean-university-hengsha-birdwatching v{0}`".format(SKILL_VERSION))
    lines.append("- Schema:`references/birds-schema.json`")
    lines.append("- 静态参考:`references/hengsha-birds-data.md`")
    lines.append("- DOY 中位参考:`references/migration-curve.md`")
    lines.append("- 引用方式:`{0}`".format(CITATION))
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="多年物候趋势分析 (v1.4.0)")
    parser.add_argument("--input", "-i", nargs="+", required=True, help="输入 xlsx 文件 (可多个)")
    parser.add_argument("--output", "-o", required=True, help="输出文件路径")
    parser.add_argument("--json", action="store_true", dest="as_json", help="输出 JSON 而非 Markdown")
    parser.add_argument(
        "--include-unconfirmed",
        action="store_true",
        help="纳入 confidence=unconfirmed 的记录 (默认排除,见 references/migration-curve.md §4)",
    )
    parser.add_argument("--ref-file", default=str(REF_CURVE), help="参考中位文档路径")
    args = parser.parse_args()

    all_records: List[Dict[str, str]] = []
    for raw in args.input:
        p = Path(raw)
        if not p.exists():
            print("[WARN] 跳过不存在的文件: {0}".format(p))
            continue
        rows = read_xlsx_records(p)
        print("[OK]   {0} -> {1} 条记录".format(p.name, len(rows)))
        all_records.extend(rows)

    if not all_records:
        print("[ERR]  无有效记录可分析")
        return 1

    excluded = 0
    if not args.include_unconfirmed:
        kept = [r for r in all_records if r.get("confidence") != "unconfirmed"]
        excluded = len(all_records) - len(kept)
        all_records = kept

    if not all_records:
        print("[ERR]  排除 unconfirmed 后无记录可分析;如需纳入请加 --include-unconfirmed")
        return 1

    refs, refs_from_doc = load_reference_curves(Path(args.ref_file))
    if not refs_from_doc:
        print("[WARN] 参考中位文档解析失败,改用内置兜底值: {0}".format(args.ref_file))

    by_year = aggregate_by_year(all_records)
    spring, autumn = season_extremes(all_records)

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        render_markdown(
            all_records, by_year, spring, autumn, refs, refs_from_doc, excluded, args.as_json
        ),
        encoding="utf-8",
    )
    print("[OK]   报告已生成: {0}".format(output_path))
    print("       共 {0} 条记录,跨 {1} 年,排除 unconfirmed {2} 条".format(len(all_records), len(by_year), excluded))
    return 0


if __name__ == "__main__":
    sys.exit(main())
