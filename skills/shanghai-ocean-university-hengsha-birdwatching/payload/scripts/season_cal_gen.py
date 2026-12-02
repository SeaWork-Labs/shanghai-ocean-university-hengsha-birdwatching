#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
scripts/season_cal_gen.py — 横沙岛季节观鸟日历生成器

用途:
  输入月份 (1-12),输出该月典型鸟种 / 丰度 / 适宜时段 / 守则提示。
  数据来源:references/hengsha-birds-data.md 第 2 节 (静态)。
  动态数据 (天气 / 潮汐) 请调用 references/dynamic-sources.md 中的 web_fetch。

调用:
  python scripts/season_cal_gen.py --month 4
  python scripts/season_cal_gen.py --month 4 --json
"""

from __future__ import annotations

import argparse
import json
import sys


if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


SEASON_DATA = {
    1: {
        "season": "冬 (越冬高峰延续)",
        "groups": [
            {"group": "雁鸭类", "level": "常见", "examples": "豆雁 / 绿翅鸭 / 琵嘴鸭 / 斑嘴鸭"},
            {"group": "鸥类", "level": "常见", "examples": "黑嘴鸥 / 银鸥"},
            {"group": "越冬鸻鹬类", "level": "常见", "examples": "黑腹滨鹬 越冬群"},
            {"group": "陆鸟 (越冬)", "level": "概率", "examples": "太平鸟 / 田鹀 / 文须雀"},
        ],
        "best_window": "早晨 06:30 - 09:30 高潮位前 2 小时",
        "notes": "气温低,装备防风;1 月底为越冬高峰。",
    },
    2: {
        "season": "冬 (越冬末期)",
        "groups": [
            {"group": "雁鸭类", "level": "常见", "examples": "同上月,数量略减"},
            {"group": "鸥类", "level": "易见", "examples": "银鸥 / 黑嘴鸥"},
        ],
        "best_window": "早晨 06:30 - 09:30",
        "notes": "下旬开始有零星春迁先头。",
    },
    3: {
        "season": "春迁早段",
        "groups": [
            {"group": "鸻鹬类", "level": "易见", "examples": "斑尾塍鹬 / 大滨鹬(国二) / 红腹滨鹬 早期"},
            {"group": "鹭类", "level": "易见", "examples": "大白鹭 / 苍鹭 / 池鹭"},
        ],
        "best_window": "早晨 07:00 - 10:00 高潮位前 2 小时",
        "notes": "3 月中旬进入春迁活跃期。",
    },
    4: {
        "season": "春迁高峰 (4 月中下旬)",
        "groups": [
            {"group": "鸻鹬类", "level": "常见", "examples": "斑尾塍鹬 / 大滨鹬(国二,别名 细嘴滨鹬) / 红腹滨鹬 / 翘嘴鹬 / 红颈滨鹬 / 蒙古沙鸻 / 灰斑鸻 / 反嘴鹬 / 黑翅长脚鹬"},
            {"group": "燕鸥 / 鸥类", "level": "易见", "examples": "白额燕鸥 / 普通燕鸥 早期 / 黑尾鸥"},
            {"group": "鹭类", "level": "易见", "examples": "大白鹭 / 中白鹭 / 池鹭"},
            {"group": "灌丛 / 林鸟", "level": "概率", "examples": "东亚石䳭 / 北红尾鸲 / 黄鹡鸰 / 灰头鹀"},
        ],
        "best_window": "早晨 06:30 - 10:00 高潮位前 2 小时",
        "notes": "全年最佳观鸟月。需用单筒扫集群。",
    },
    5: {
        "season": "春迁末段",
        "groups": [
            {"group": "鸻鹬类", "level": "易见", "examples": "5 月上旬仍有主流过境"},
            {"group": "燕鸥", "level": "常见", "examples": "普通燕鸥 大量 / 白额燕鸥"},
            {"group": "林鸟", "level": "易见", "examples": "灰纹鹟 / 北灰鹟 / 红尾歌鸲"},
        ],
        "best_window": "早晨 06:00 - 09:30",
        "notes": "下旬进入夏季前夕。",
    },
    6: {
        "season": "夏 (湿热)",
        "groups": [
            {"group": "夏候鸟", "level": "常见", "examples": "须浮鸥 (湿地繁殖群)"},
            {"group": "留鸟", "level": "常见", "examples": "白鹭 / 夜鹭 / 黑水鸡 / 珠颈斑鸠 / 棕背伯劳 / 八哥 / 大山雀"},
            {"group": "特殊目标", "level": "稀有", "examples": "震旦鸦雀 (芦苇专食)"},
        ],
        "best_window": "早晨 05:30 - 08:30 (避开正午高温)",
        "notes": "梅雨季节雨水多,装备防雨。",
    },
    7: {
        "season": "夏",
        "groups": [
            {"group": "夏候鸟", "level": "常见", "examples": "须浮鸥 育雏 / 四声杜鹃 / 大杜鹃"},
            {"group": "留鸟", "level": "常见", "examples": "同 6 月,黄腹山鹪莺可见"},
        ],
        "best_window": "早晨 05:30 - 08:30",
        "notes": "防中暑,水必备。",
    },
    8: {
        "season": "夏 (末)",
        "groups": [
            {"group": "夏候鸟", "level": "易见", "examples": "须浮鸥 集群 / 部分水雉"},
            {"group": "秋迁先头", "level": "概率", "examples": "8 月下旬偶见燕鸥南迁"},
        ],
        "best_window": "早晨 05:30 - 08:30",
        "notes": "下旬开始有秋迁预告。",
    },
    9: {
        "season": "秋迁高峰前段",
        "groups": [
            {"group": "鸻鹬类", "level": "常见", "examples": "灰鸻 / 阔嘴鹬 / 翻石鹬"},
            {"group": "猛禽", "level": "概率", "examples": "日本松雀鹰 / 灰脸鵟鹰"},
            {"group": "燕鸥", "level": "易见", "examples": "大群南迁"},
        ],
        "best_window": "早晨 06:00 - 09:30",
        "notes": "9 月下旬进入峰期。",
    },
    10: {
        "season": "秋迁高峰",
        "groups": [
            {"group": "鸻鹬类", "level": "常见", "examples": "数量常大于春季,留意勺嘴鹬"},
            {"group": "猛禽", "level": "易见", "examples": "南迁主力"},
            {"group": "雁鸭先头", "level": "易见", "examples": "11 月初先头部队"},
        ],
        "best_window": "早晨 06:30 - 10:00",
        "notes": "全年第二个最佳月。",
    },
    11: {
        "season": "秋迁末段 / 越冬前段",
        "groups": [
            {"group": "雁鸭类", "level": "常见", "examples": "豆雁 / 绿头鸭 / 斑嘴鸭"},
            {"group": "鸻鹬类", "level": "易见", "examples": "越冬群逐步稳定"},
            {"group": "陆鸟", "level": "概率", "examples": "太平鸟 / 芦鹀"},
        ],
        "best_window": "早晨 06:30 - 10:00",
        "notes": "下旬开始有明显越冬种。",
    },
    12: {
        "season": "冬 (越冬高峰建立)",
        "groups": [
            {"group": "雁鸭类", "level": "常见", "examples": "豆雁 / 绿头鸭 / 凤头潜鸭 / 琵嘴鸭"},
            {"group": "鸻鹬越冬", "level": "常见", "examples": "黑腹滨鹬 大批"},
            {"group": "鹤 / 鹳", "level": "概率", "examples": "小天鹅 / 白头鹤 (崇明东滩主力,横沙游荡)"},
            {"group": "鸥类", "level": "易见", "examples": "黑嘴鸥 (国 I) 概率"},
        ],
        "best_window": "早晨 06:30 - 10:00",
        "notes": "装备防风保暖。",
    },
}


def render_month(month: int, as_json: bool) -> str:
    if month < 1 or month > 12:
        raise ValueError("month 必须在 1..12 之间")
    info = SEASON_DATA[month]
    if as_json:
        return json.dumps({"month": month, **info}, ensure_ascii=False, indent=2)

    lines = []
    lines.append("# 横沙岛 {0} 月观鸟日历 / Hengsha Birding Calendar".format(month))
    lines.append("")
    lines.append("**季节定位 / Season**: {0}".format(info["season"]))
    lines.append("**最佳观察时段 / Best Window**: {0}".format(info["best_window"]))
    lines.append("")
    lines.append("## 典型鸟种 / Typical Species")
    lines.append("")
    lines.append("| 类群 / Group | 丰度 / Abundance | 典型种 / Examples |")
    lines.append("|---|---|---|")
    for g in info["groups"]:
        lines.append("| {0} | {1} | {2} |".format(g["group"], g["level"], g["examples"]))
    lines.append("")
    lines.append("## 备注 / Notes")
    lines.append("")
    lines.append("- {0}".format(info["notes"]))
    lines.append("- 高潮位前 2 小时为鸻鹬类压缩集中期,效率最高")
    lines.append("- 引用:`references/hengsha-birds-data.md` 第 2 节")
    lines.append("- 动态数据请调 `references/dynamic-sources.md`")
    lines.append("")
    lines.append("## 观鸟行为守则 (输出必附)")
    lines.append("")
    lines.append("1. 保持距离,鸟类警戒立即停止接近")
    lines.append("2. 禁用闪光灯 / 鸣声回放 / 无人机")
    lines.append("3. 不投喂 / 不追逐 / 不捡拾")
    lines.append("4. 稀有物种精确位置脱敏后再分享")
    lines.append("5. 紧凑队形,小声,服从现场管控")
    lines.append("6. 遵守《野生动物保护法》《湿地保护法》")
    lines.append("")
    lines.append("## 免责与数据状态 (必附)")
    lines.append("")
    lines.append("- 本日历为**静态概率性参考**,不构成「保证看到」承诺;迁徙节律存在年际波动。")
    lines.append("- 动态数据(当日天气 / 潮汐窗口 / 管控公告 / 鸟情)**本次未抓取**,出行前请按 `references/dynamic-sources.md` 联网核验。")
    lines.append("- 标注国一 / 国二的物种:记录须脱敏,精确点位不进入公开渠道;不追拍、不使用鸣声回引。")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="横沙岛季节观鸟日历生成器")
    parser.add_argument("--month", type=int, required=True, help="月份 1-12")
    parser.add_argument("--json", action="store_true", help="输出 JSON 格式")
    args = parser.parse_args()
    sys.stdout.write(render_month(args.month, args.json))
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
