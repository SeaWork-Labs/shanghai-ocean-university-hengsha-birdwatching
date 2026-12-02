#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
scripts/species_card.py — 新种图鉴卡生成器 (v1.4.0)

用途:
  给定一条 observation-log CSV 记录 (表头规范见 templates/observation-log.csv),
  渲染为一张「新种」图鉴卡,写到 <output-dir>/<year>/<date>_<species_zh>.md。

  v1.4.0 修复:
  1. 真正读取 templates/species-card-template.md(此前用脚本内联模板,改模板文件无效);
  2. 「是否需要保护点位脱敏」不再由英文名是否存在决定(原逻辑恒为空),改为按保护级别判定;
  3. 输出保留模板中的保护级别 / IUCN / CITES 段,满足 SKILL.md「识别辅助须给保护级别」要求;
  4. 支持 --all 批量渲染同一 CSV 的全部记录,支持 --template 指定英文卡模板。

调用:
  python scripts/species_card.py --record ./team_logs/2026-04-20-EastFlats.csv --output-dir ./cards
  python scripts/species_card.py --record ./x.csv --output-dir ./cards --all
  python scripts/species_card.py --record ./x.csv --output-dir ./cards -t templates/species-card-en.md

依赖:无 (标准库)
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Dict, List

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_ROOT = SCRIPT_DIR.parent
DEFAULT_TEMPLATE = SKILL_ROOT / "templates" / "species-card-template.md"

# 国家一级/二级,或 IUCN VU/EN/CR → 视为敏感记录,需脱敏后再分享。
# 注意:「三有」名录覆盖面很广(含常见种),不作为敏感判定依据。
SENSITIVE_NATIONAL = {"I", "II", "一级", "二级"}
SENSITIVE_IUCN = {"VU", "EN", "CR"}

# 模板占位符 (与 templates/species-card-template.md 一致) -> CSV 字段
PLACEHOLDER_MAP = {
    "{{中文名}}": "species_zh",
    "{{英文名}}": "species_en",
    "{{学名}}": "species_scientific",
    "{{留鸟/夏候/冬候/旅鸟}}": "migratory_type",
    "{{I 级 / II 级 / 三有 / 无}}": "protection_national",
    "{{LC / NT / VU / EN / CR}}": "iucn",
    "{{附录 I/II/III / 无}}": "cites",
    "{{YYYY-MM-DD}}": "date",
    "{{HH:MM}}": "time",
    "{{east-tidalflat/xinzhou-wetland/...}}": "location_type",
    "{{1 / 2-5 / 6-20 / 21-100 / 100+}}": "abundance",
    "{{feeding / roosting / flying / nesting / ...}}": "behavior",
    "{{mudflat / reed-bed / woodland / ...}}": "habitat",
    "{{姓名}}": "observer_name",
    "{{团队}}": "team",
    "{{confirmed / probable / unconfirmed}}": "confidence",
}

MISSING_MARK = "(待补)"


def safe_filename(value: str) -> str:
    value = re.sub(r'[\\/:*?"<>|\r\n\t]', "_", value or "").strip()
    return value or "unknown"


def is_sensitive(record: Dict[str, str]) -> bool:
    """按保护级别判定是否需要点位脱敏。"""
    national = (record.get("protection_national") or "").strip().upper()
    iucn = (record.get("iucn") or "").strip().upper()
    flag = (record.get("sensitive") or "").strip().lower()
    if flag in {"yes", "true", "1", "是"}:
        return True
    return national in SENSITIVE_NATIONAL or iucn in SENSITIVE_IUCN


def load_template(template_path: Path) -> str:
    if not template_path.exists():
        raise SystemExit("[ERR]  找不到模板文件: {0}".format(template_path))
    return template_path.read_text(encoding="utf-8")


# 模板顶部的「使用说明」引用块,只在模板文件里需要,不应出现在产出的卡片中
GUIDE_MARKERS = ("PLACEHOLDER_MAP", "输出位置", "本模板由", "English variant", "Render with", "Output:")


def strip_template_guide(text: str) -> str:
    kept = [ln for ln in text.splitlines() if not (ln.startswith(">") and any(m in ln for m in GUIDE_MARKERS))]
    return "\n".join(kept)


def render(record: Dict[str, str], template: str) -> str:
    text = strip_template_guide(template)
    for token, field in PLACEHOLDER_MAP.items():
        value = (record.get(field) or "").strip() or MISSING_MARK
        text = text.replace(token, value)

    # 脱敏判定:按保护级别,而非英文名是否为空
    text = text.replace("{{是 / 否}}", "是" if is_sensitive(record) else "否")

    # 易混淆种表属人工补充项,清掉未填的占位符
    for leftover in ("{{A}}", "{{B}}", "{{如何区分}}"):
        text = text.replace(leftover, "")
    # 其余未映射的占位符(如 科名 / 属名)统一标为待补,避免出现裸 {{...}}
    text = re.sub(r"\{\{[^}]*\}\}", MISSING_MARK, text)

    lines = [text.rstrip(), "", "## 数据来源与规范", ""]
    if is_sensitive(record):
        lines.append(
            "> **需脱敏**:本种为国家重点保护或 IUCN 受胁物种,精确点位不得进入公开渠道。"
        )
        lines.append("")
    lines.extend(
        [
            "- 记录字段规范:`references/birds-schema.json`(CSV 表头为扁平镜像,映射见 `SKILL.md` 字段口径段)",
            "- 参考数据:`references/hengsha-birds-data.md`",
            "- 生成脚本:`scripts/species_card.py`",
        ]
    )
    return "\n".join(lines) + "\n"


def read_records(csv_path: Path) -> List[Dict[str, str]]:
    with open(csv_path, "r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        return [
            {k: (v or "").strip() for k, v in row.items() if k}
            for row in reader
            if any((v or "").strip() for v in row.values())
        ]


def main() -> int:
    parser = argparse.ArgumentParser(description="新种图鉴卡生成器 (v1.4.0)")
    parser.add_argument("--record", required=True, help="CSV 路径 (含表头)")
    parser.add_argument("--output-dir", required=True, help="输出目录,自动按年建子目录")
    parser.add_argument(
        "-t",
        "--template",
        default=str(DEFAULT_TEMPLATE),
        help="卡片模板路径,默认 templates/species-card-template.md",
    )
    parser.add_argument("--all", action="store_true", help="渲染 CSV 中全部记录 (默认仅第 1 条)")
    args = parser.parse_args()

    csv_path = Path(args.record)
    if not csv_path.exists():
        print("[ERR]  找不到记录文件: {0}".format(csv_path))
        return 2

    rows = read_records(csv_path)
    if not rows:
        print("[ERR]  CSV 中没有有效记录: {0}".format(csv_path))
        return 2

    template = load_template(Path(args.template))
    if not args.all and len(rows) > 1:
        print("[WARN] CSV 含 {0} 条记录,仅渲染第 1 条 (全部渲染请加 --all)。".format(len(rows)))

    out_dir = Path(args.output_dir)
    targets = rows if args.all else rows[:1]
    written = []
    for record in targets:
        date_str = record.get("date") or datetime.now().strftime("%Y-%m-%d")
        year = date_str.split("-")[0] if "-" in date_str else "unknown"
        species_zh = safe_filename(
            record.get("species_zh") or record.get("species_en") or "unknown"
        )
        target_dir = out_dir / year
        target_dir.mkdir(parents=True, exist_ok=True)
        target_file = target_dir / "{0}_{1}.md".format(date_str, species_zh)
        target_file.write_text(render(record, template), encoding="utf-8")
        written.append(target_file)
        print("[OK]   已生成图鉴卡: {0}".format(target_file))

    print("       模板: {0}".format(args.template))
    print("       共 {0} 张".format(len(written)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
