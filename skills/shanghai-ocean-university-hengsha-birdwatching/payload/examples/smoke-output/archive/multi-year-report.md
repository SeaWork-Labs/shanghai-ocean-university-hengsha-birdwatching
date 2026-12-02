# 横沙 / 长江口多年物候趋势报告

> 由 `scripts/multi_year_trend.py` v1.4.0 自动产出,源数据为 `export_xlsx.py` 生成的物候台账
>
> 本报告为**概率性参考**:迁徙节律存在年际波动,参考中位 DOY 用于对照,不构成物候预测。

## 一、年度汇总

| 年份 | 记录条数 | 鸟类数 | confirmed_rate | 数据质量提示 |
|---|---|---|---|---|
| 2024 | 5 | 5 | 80.0% | - |
| 2025 | 5 | 5 | 80.0% | - |
| 2026 | 5 | 5 | 80.0% | - |

## 二、年度 Top 10 (观测频次)

### 2024

| 排名 | 学名 | 中文名 | 频次 |
|---|---|---|---|
| 1 | Calidris tenuirostris | 大滨鹬 | 1 |
| 2 | Limosa lapponica | 斑尾塍鹬 | 1 |
| 3 | Ardea cinerea | 苍鹭 | 1 |
| 4 | Phoenicurus auroreus | 北红尾鸲 | 1 |
| 5 | Chlidonias hybrida | 须浮鸥 | 1 |

### 2025

| 排名 | 学名 | 中文名 | 频次 |
|---|---|---|---|
| 1 | Calidris tenuirostris | 大滨鹬 | 1 |
| 2 | Limosa lapponica | 斑尾塍鹬 | 1 |
| 3 | Ardea cinerea | 苍鹭 | 1 |
| 4 | Phoenicurus auroreus | 北红尾鸲 | 1 |
| 5 | Chlidonias hybrida | 须浮鸥 | 1 |

### 2026

| 排名 | 学名 | 中文名 | 频次 |
|---|---|---|---|
| 1 | Calidris tenuirostris | 大滨鹬 | 1 |
| 2 | Limosa lapponica | 斑尾塍鹬 | 1 |
| 3 | Ardea cinerea | 苍鹭 | 1 |
| 4 | Phoenicurus auroreus | 北红尾鸲 | 1 |
| 5 | Chlidonias hybrida | 须浮鸥 | 1 |

## 三、迁徙物候 (关注种春季首见 / 秋季末见)

| 学名 | 中文名 | 参考春季中位 | 首见 DOY | 首见日期 | 参考秋季中位 | 末见 DOY | 末见日期 | 异常标记 |
|---|---|---|---|---|---|---|---|---|
| Calidris tenuirostris | 大滨鹬 | 108 | 110 | 2025-04-20 | 275 | - | - | - |
| Limosa lapponica | 斑尾塍鹬 | 105 | 110 | 2025-04-20 | 280 | - | - | - |
| Calidris ferruginea | Curlew Sandpiper / 本地无记录 | 130 | - | - | 260 | - | - | - |
| Calidris ruficollis | Red-necked Stint / 本地无记录 | 115 | - | - | 280 | - | - | - |
| Xenus cinereus | Terek Sandpiper / 本地无记录 | 120 | - | - | 268 | - | - | - |
| Calidris pygmaea | Spoon-billed Sandpiper / 本地无记录 | 115 | - | - | 265 | - | - | - |
| Anarhynchus mongolus | Siberian Sand Plover / 本地无记录 | 112 | - | - | 270 | - | - | - |
| Anarhynchus leschenaultii | Greater Sand Plover / 本地无记录 | 116 | - | - | 272 | - | - | - |

> 异常标记:春季首见 DOY 与参考中位偏差 > 21 天,需人工复核。
> 春季窗口 = DOY ≤ 180;秋季窗口 = DOY > 180。春秋分开统计,避免同一物种的春秋两次过境被混算。

## 四、数据质量与样本说明

- 参与统计记录数:15
- 已排除 `unconfirmed` 记录数:0(如需纳入请加 `--include-unconfirmed`,纳入会显著拉低结论可信度)
- 参考中位 DOY 来源:`references/migration-curve.md`(文档驱动)
- 建议:单年样本少于 3 年时,本报告只作现场台账对照,不宜作为趋势结论对外发表。

## 五、原始数据与引用

- Skill:`shanghai-ocean-university-hengsha-birdwatching v1.4.0`
- Schema:`references/birds-schema.json`
- 静态参考:`references/hengsha-birds-data.md`
- DOY 中位参考:`references/migration-curve.md`
- 引用方式:`@user_a730098d/shanghai-ocean-university-hengsha-birdwatching v1.4.0`