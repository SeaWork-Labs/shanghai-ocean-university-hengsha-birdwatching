# 示例索引 (examples/)

> **优先读本文件,不要一次读多个示例。** 一次回答最多读 1 个示例(≈1.2K – 1.7K tokens),本索引仅 ≈0.4K。
> 示例是**格式范本**,不是内容来源;内容一律来自 `references/` 与脚本。

| 文件 | 场景 | ≈tokens | 何时读 |
|---|---|---|---|
| `01-入门单日行.md` | 亲子 / 上岛游客单日行程 | 1.2K | 用户是入门者、需要完整七段行程时 |
| `02-进阶春季迁徙.md` | 现场辨识鹬类 | 1.5K | 用户给照片或形态描述求识别时 |
| `03-研学任务卡.md` | 大学生社会实践 / 研学 | 1.3K | 团队出行 + 需要任务卡或流程表时 |
| `04-公众号科普稿.md` | 公众号 / 校园媒体投稿 | 1.7K | 用户要科普文稿或海报时 |
| `smoke-input/` | 脚本冒烟输入夹具(3 年 CSV + xlsx) | — | 复现脚本输出时,不必读内容 |
| `smoke-output/` | 脚本冒烟产物(图鉴卡 / 多年趋势报告) | 0.9K | 需要展示交付物样式时 |

复现命令:

```bash
python scripts/export_xlsx.py --input examples/smoke-input --output examples/smoke-input/pheno-all.xlsx
python scripts/multi_year_trend.py -i examples/smoke-input/pheno-all.xlsx -o examples/smoke-output/archive/multi-year-report.md
python scripts/species_card.py --record examples/smoke-input/team-log-2026-04.csv --output-dir examples/smoke-output --all
```
