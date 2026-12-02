#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
scripts/export_xlsx.py — 横沙观察物候台账 Excel 导出脚本

用途:
  把多个 CSV 记录文件 (符合 templates/observation-log.csv 表头规范) 合并为一个
  Excel 物候台账,生成以下工作表:
    - Records       原始记录表 (一记录一行)
    - BySpecies     按鸟种聚合 (确认次数 / 累计观察 / 最早最晚日期)
    - ByDate        按日期聚合 (当日种数 / 当日记录条数)
    - ByHabitat     按生境聚合
    - ByObserver    按记录人聚合

调用:
  python scripts/export_xlsx.py --input ./team_logs/*.csv --output ./team_logs/pheno-2026-04.xlsx

字段口径 (v1.4.0):
  CSV 表头为扁平镜像,与 references/birds-schema.json 的嵌套字段对应;
  REQUIRED_FIELDS 为判定「这是一份有效台账」的最小字段集,
  protection_national / iucn / coordinates_public / tide_phase 等为可选列,
  缺失不影响导出,但会让 species_card.py 的保护级别与脱敏判定失去依据。

依赖:
  - openpyxl (用 managed python venv 安装: pip install openpyxl)
"""

from __future__ import annotations

import argparse
import csv
import io
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Dict, Iterable, List


# Windows 控制台默认 GBK;重配 utf-8 防止中文 print 报错
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


REQUIRED_FIELDS = {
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


def read_csv(file_path: Path) -> List[Dict[str, str]]:
    """读 CSV,缺关键字段则抛错.使用 utf-8-sig 自动消化 Excel / Windows 写入的 BOM."""
    rows: List[Dict[str, str]] = []
    with open(file_path, "r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None:
            return rows
        missing = REQUIRED_FIELDS - set(reader.fieldnames)
        if missing:
            raise ValueError(
                "CSV {0} 缺少字段: {1}".format(file_path, ", ".join(sorted(missing)))
            )
        for row in reader:
            if any((v or "").strip() for v in row.values()):
                rows.append({k: (v or "").strip() for k, v in row.items()})
    return rows


def aggregate_by_species(records: Iterable[Dict[str, str]]) -> Dict[str, Dict[str, object]]:
    agg: Dict[str, Dict[str, object]] = defaultdict(
        lambda: {
            "count_records": 0,
            "dates": set(),
            "confirms": 0,
            "habitats": Counter(),
        }
    )
    for r in records:
        key = (r.get("species_scientific") or "?").strip() + "|" + (r.get("species_zh") or "?").strip()
        agg[key]["count_records"] = int(agg[key]["count_records"]) + 1  # type: ignore[arg-type]
        agg[key]["dates"].add(r.get("date", ""))  # type: ignore[attr-defined]
        if r.get("confidence") == "confirmed":
            agg[key]["confirms"] = int(agg[key]["confirms"]) + 1  # type: ignore[arg-type]
        agg[key]["habitats"][r.get("habitat", "")] += 1  # type: ignore[index]
    return agg


def aggregate_by_date(records: Iterable[Dict[str, str]]) -> Dict[str, Dict[str, int]]:
    agg: Dict[str, Dict[str, int]] = defaultdict(
        lambda: {"records": 0, "species": set(), "confirms": 0}  # type: ignore[dict-item]
    )
    for r in records:
        d = r.get("date", "") or "(未填)"
        slot = agg[d]
        slot["records"] = slot.get("records", 0) + 1
        slot["species"].add(r.get("species_scientific", ""))  # type: ignore[attr-defined]
        if r.get("confidence") == "confirmed":
            slot["confirms"] = slot.get("confirms", 0) + 1
    return {k: {"records": v["records"], "species_count": len(v["species"]), "confirms": v["confirms"]} for k, v in agg.items()}


def write_xlsx(records: List[Dict[str, str]], output_path: Path) -> None:
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill
    from openpyxl.utils import get_column_letter

    wb = Workbook()

    # Sheet 1: Records
    ws = wb.active
    ws.title = "Records"
    if records:
        headers = list(records[0].keys())
        ws.append(headers)
        header_font = Font(bold=True, color="FFFFFF")
        header_fill = PatternFill("solid", fgColor="1F2937")
        for col_idx, _ in enumerate(headers, start=1):
            cell = ws.cell(row=1, column=col_idx)
            cell.font = header_font
            cell.fill = header_fill
        for r in records:
            ws.append([r.get(h, "") for h in headers])
        for col_idx, h in enumerate(headers, start=1):
            ws.column_dimensions[get_column_letter(col_idx)].width = max(12, len(h) + 4)

    # Sheet 2: BySpecies
    ws2 = wb.create_sheet("BySpecies")
    ws2.append(["scientific_name", "common_zh", "records", "confirmed_records", "first_date", "last_date", "top_habitat"])
    if records:
        by_sp = aggregate_by_species(records)
        for key, v in by_sp.items():
            sci, zh = key.split("|", 1)
            dates = sorted(v["dates"])  # type: ignore[arg-defined]
            top_hab = v["habitats"].most_common(1)[0][0] if v["habitats"] else ""  # type: ignore[index]
            ws2.append([sci, zh, v["count_records"], v["confirms"], dates[0] if dates else "", dates[-1] if dates else "", top_hab])  # type: ignore[arg-defined]

    # Sheet 3: ByDate
    ws3 = wb.create_sheet("ByDate")
    ws3.append(["date", "records", "species_count", "confirmed_records"])
    if records:
        by_date = aggregate_by_date(records)
        for d in sorted(by_date.keys()):
            v = by_date[d]
            ws3.append([d, v["records"], v["species_count"], v["confirms"]])

    # Sheet 4: ByHabitat
    ws4 = wb.create_sheet("ByHabitat")
    ws4.append(["habitat", "records"])
    habitat_counter = Counter(r.get("habitat", "") for r in records)
    for h, n in habitat_counter.most_common():
        ws4.append([h, n])

    # Sheet 5: ByObserver
    ws5 = wb.create_sheet("ByObserver")
    ws5.append(["observer_name", "records", "confirmed_records"])
    obs_counter: Counter[str] = Counter(r.get("observer_name", "") for r in records)
    obs_confirms: Counter[str] = Counter(
        r.get("observer_name", "") for r in records if r.get("confidence") == "confirmed"
    )
    for name, n in obs_counter.most_common():
        ws5.append([name, n, obs_confirms.get(name, 0)])

    output_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(output_path)


def main() -> int:
    parser = argparse.ArgumentParser(description="横沙观察物候台账 Excel 导出")
    parser.add_argument("--input", nargs="+", required=True, help="输入 CSV (一个或多个)")
    parser.add_argument("--output", required=True, help="输出 xlsx 路径")
    args = parser.parse_args()

    # 展开输入:支持目录(取目录下全部 csv)与 shell 未展开的通配符
    resolved: List[Path] = []
    for raw in args.input:
        p = Path(raw)
        if p.is_dir():
            resolved.extend(sorted(p.glob('*.csv')))
        elif any(ch in raw for ch in '*?['):
            matches = sorted(Path(raw).parent.glob(Path(raw).name))
            if not matches:
                print("[WARN] 通配符未匹配到文件(cmd/PowerShell 不会自动展开 glob): {0}".format(raw))
            resolved.extend(matches)
        else:
            resolved.append(p)

    all_records: List[Dict[str, str]] = []
    for p in resolved:
        if not p.exists():
            print("[WARN] 跳过不存在的文件: {0}".format(p))
            continue
        try:
            rows = read_csv(p)
        except Exception as exc:
            print("[ERR]  解析失败: {0} -> {1}".format(p, exc))
            return 2
        print("[OK]   已读取 {0} 条: {1}".format(len(rows), p))
        all_records.extend(rows)

    if not all_records:
        print("无有效记录,中止导出。")
        return 1

    output = Path(args.output)
    write_xlsx(all_records, output)
    print("[OK]   已生成 Excel: {0}".format(output))
    print("       共 {0} 条记录".format(len(all_records)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
