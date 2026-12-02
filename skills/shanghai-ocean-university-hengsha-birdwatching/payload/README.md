# 上海海洋大学—候鸟湿地观察 Skill

> 面向横沙岛及长江口湿地的候鸟观察助手
> 东亚—澳大利西亚候鸟迁飞通道（EAAF） · 长江口节点

[![version](https://img.shields.io/badge/version-1.4.0-blue.svg)]()
[![category](https://img.shields.io/badge/category-education--nature-green.svg)]()
[![license](https://img.shields.io/badge/license-CC--BY--4.0-lightgrey.svg)]()
[![skillhub](https://img.shields.io/badge/skillhub-published-orange.svg)]()

---

## 项目简介

本 Skill 整合横沙岛及长江口湿地的季节观鸟日历、鸟种识别辅助、物候打卡与观鸟笔记自动产出，配合点位动线规划与生态伦理内置，服务校内外实践、科普教育与生态旅游场景。

- 🗺️  **覆盖区域**：上海横沙岛、崇明东滩、长江口滨海湿地
- 🦅 **核心鸟群**：鸻鹬类、雁鸭类、鹭类、芦苇灌丛鸟类
- 🌱 **理念**：观察优先、记录规范、保护至上
- 🏛️ **学科背景**：依托上海海洋大学生态与环境学科、长江口水生生物与湿地研究

---

## 目录结构

```
shanghai-ocean-university-hengsha-birdwatching/
├── SKILL.md                          主入口(触发范围约束 + 六大能力 + 工作流 + 数据获取 + 工具联动 + 输出裁剪)
├── SKILL.en.md                       英文镜像(frontmatter language.primary = en)
├── README.md                         本文件,项目总览
├── CHANGELOG.md                      版本变更历史(v1.0.0 → v1.1.0 → v1.2.0 → v1.3.0 → v1.4.0)
├── _meta.json                        SkillHub 平台元数据(version 须与 SKILL.md frontmatter 一致)
│
├── assets/                           可视化资源
│   ├── icon.svg                      技能标识(256×256)
│   ├── cover.svg                     详情页封面(1200×630 等比矢量)
│   ├── season-calendar-template.svg  四季观鸟日历模板
│   ├── hengsha-points-map.svg        横沙岛点位示意图(公开脱敏版,5 类点位)
│   ├── ethics-codeposter.svg         观鸟行为守则信息图
│   └── images/                       杂志级示例插画(4 张 PNG + prompts.md)
│
├── references/                       参考数据
│   ├── hengsha-birds-data.md         季节鸟单 / 点位类型 / 潮位策略 / 守则 / 学科叙事
│   ├── dynamic-sources.md            动态数据源接入规范(天气 / 潮汐 / 管控 / 鸟情)
│   ├── birds-schema.json             鸟种记录 JSON Schema(Draft 2020-12,含扁平表头映射)
│   ├── migration-curve.md            EAAF 迁徙 DOY 中位参考(趋势脚本的唯一真值源)
│   └── birds-photo-catalog.json      保护鸟插画 prompt 库(禁止真实照片风)
│
├── templates/                        可复用模板
│   ├── observation-log.csv           物候打卡 CSV(扁平表头,含 5 行示例)
│   ├── research-task-card.md         可打印研学任务卡(字段与 CSV 对齐)
│   ├── species-card-template.md      新种图鉴卡模板(由 species_card.py 渲染)
│   ├── species-card-en.md            英文图鉴卡模板
│   ├── university-research-agreement.md  高校与公民科学团队协作协议
│   └── data-use-authorization.md     单次数据外发授权单
│
├── examples/                         标准答复示例库
│   ├── 01-入门单日行.md              亲子家庭场景
│   ├── 02-进阶春季迁徙.md            现场辨识鹬类
│   ├── 03-研学任务卡.md              大学生社会实践
│   ├── 04-公众号科普稿.md            校园公众号短段落视觉化排版
│   └── smoke-output/                 脚本冒烟测试产物(输入夹具见 smoke-input/)
│
└── scripts/                          命令行工具(用 managed Python venv)
    ├── season_cal_gen.py             按月份输出季节日历(含强制免责声明)
    ├── export_xlsx.py                打卡 CSV → Excel 物候台账(5 工作表,支持目录输入)
    ├── species_card.py               记录 → 新种图鉴卡(读取 templates 模板)
    └── multi_year_trend.py           多年台账 → 趋势报告(文档驱动的 DOY 参考)
```
```

---

## 安装

### 通过 SkillHub CLI（推荐）

```bash
skillhub install shanghai-ocean-university-hengsha-birdwatching \
  --namespace user_a730098d
```

### 手动安装

将本目录复制到你的 skill 根目录下：

```bash
cp -r hengsha-birdwatching-skill-v1.1 \
  ~/.workbuddy/skills/@user_a730098d/shanghai-ocean-university-hengsha-birdwatching
```

---

## 快速使用

### 触发关键词

**中文**：观鸟、候鸟、湿地观鸟、鸟类识别、物候记录、自然笔记、生态研学、写生采风、崇明三岛、横沙东滩、横沙岛、长江口、上海滩涂、鸻鹬、震旦鸦雀、黑嘴鸥

**英文**：birding, birdwatching, migratory birds, wetland birding, hengsha island, shanghai mudflat, EAAF, East Asian Australasian Flyway, yangtze estuary, species id, phenology, shorebirds, chongming

> **触发约束**(v1.4.0):以上词是召回线索而非加载条件。只有候鸟/观鸟类词**且**带地理限定(横沙 / 崇明 / 长江口 / 上海)、通道限定(EAAF)或场景限定(研学 / 物候打卡 / 公民科学)时才加载;无地理或场景限定的泛观鸟问题,以及长江口以外区域,不加载。

### 示例问题

```text
4 月底带娃去横沙，怎么安排单日观鸟路线？
横沙东滩这周末看什么鸟比较好？
我拍到一只鹬，体型中等、嘴略下弯、腿灰黑，是什么鸟？
我们是大一社会实践组，想做横沙湿地物候打卡，有没有模板？
公众号要发一篇横沙秋迁科普稿，帮我整理成短段落视觉化排版。
明天上岛，今天的潮汐怎么查？
```

### 工具能力

| 工具 | 是否使用 | 用途 |
|---|---|---|
| `read` / `write` | ✅ | 读取 references，输出 Markdown / HTML |
| `web_search` | ✅ | 实时管控 / 鸟情 / 天气 / 潮汐查询 |
| `web_fetch` | ✅ | 抓取天气 API / 潮汐表 / 政府公告 |
| `ImageGen` | ⛔（按需） | 插画风海报 / 配图（须用户明确指示；禁止真实照片风，禁止用于识别取证） |
| 脚本执行（bash / PowerShell） | ✅ | 运行 `scripts/*.py`（frontmatter `allowed-tools` 需包含执行类工具，否则脚本不可用） |
| 文件 IO | ✅ | 输出路径访问 |

### 命令行脚本（依赖 managed Python venv + openpyxl）

```bash
# 1. 按月份输出季节日历
python scripts/season_cal_gen.py --month 4

# 2. 打卡 CSV 合并导出 Excel 物候台账
python scripts/export_xlsx.py \
    --input ./team_logs/*.csv \
    --output ./team_logs/pheno-2026-04.xlsx

# 3. 由一条记录生成新种图鉴卡
python scripts/species_card.py \
    --record ./team_logs/2026-04-20-EastTflat.csv \
    --output-dir ./cards
```

---

## Token 预算

全量约 **61K tokens**;`SKILL.md` 单独约 **8.2K**。所有非入口文件按需加载,规则见 `SKILL.md`「上下文与 Token 预算」章。

| 分层 | 内容 | ≈tokens |
|---|---|---|
| T0 常驻 | `SKILL.md` | 8.2K |
| T1 按需 | 4 个 `references/*` | 1.2K – 1.9K / 个 |
| T2 产出时 | `templates/*` | 0.4K – 1.0K / 个 |
| T3 参考 | `examples/*`(一次最多 1 个) | 1.2K – 1.7K |
| 不加载 | `README` / `CHANGELOG` / `SKILL.en.md`(中文请求) / `assets/*.svg`(仅引用路径) | — |

单次问答目标 ≤ 15K 输入 tokens;单次完整行程交付目标 ≤ 30K。

---

## 路线图

- [x] **v1.0.0** —— 首发六大核心能力
- [x] **v1.1.0** —— 工程化与外观升级
  - 结构化 frontmatter（中英双语触发词 + tags + 元数据）
  - 完整 assets 资源（icon / cover / 季节日历 / 点位图 / 伦理海报）
  - README + CHANGELOG + 引用索引
  - SKILL.md 排版升级（目录 / 术语表 / 模块快速跳转）
- [x] **v1.2.0** —— 数据动态化与功能扩展 (历史版本)
  - `references/dynamic-sources.md`（天气 / 潮汐 / 管控 / 鸟情 API 接入规范）
  - 鸟种结构化 JSON Schema（Draft 2020-12）
  - 4 个标准答复示例（亲子 / 现场辨识 / 研学 / 公众号）
  - 3 个可打印 / 可填写模板（CSV / 任务卡 / 图鉴卡）
  - 3 个 Python 脚本（季节日历 / Excel 物候台账 / 新种卡生成）
  - SKILL.md 加两章：数据获取工作流 + 工具与外部依赖
- [x] **v1.3.0** —— 科研与国际化
  - 英文版镜像 `SKILL.en.md`(双语 triggers + 国际读者调优)
  - 多年趋势分析:`scripts/multi_year_trend.py` + `references/migration-curve.md`
  - 高校合作与数据使用:`templates/university-research-agreement.md` + `data-use-authorization.md`
  - 海报 prompt 库:`references/birds-photo-catalog.json` (插画 / 水彩 / 图鉴风)
  - EAAF 协作约束:24 月敏感点位封存期 + 默认坐标脱敏
- [x] **v1.4.0**（当前）—— 一致性修复
  - frontmatter 补齐 `slug` / `displayName` / `summary`（此前 `skillhub publish --dry-run` 直接报错,无法发布）
  - 版本口径统一:SKILL.md / SKILL.en.md / `_meta.json` / README / 资源内嵌标识
  - 物种名与保护级别校正(大滨鹬 = 国家二级 + EN;勺嘴鹬学名 Calidris pygmaea)
  - CSV / JSON Schema / 脚本字段三方对齐,补保护级别与脱敏状态字段
  - 脚本行为与文档对齐(图鉴卡真正读模板、趋势脚本读文档参考值、首见末见按春秋拆分)
  - 触发范围约束、输出裁剪规则、示例可复现夹具
- [ ] **v1.5.0** —— 平台化扩展
  - 多语种扩展(日语 / 韩语)与 `SKILL.<lang>.md`
  - 海报模板套件(每季节 20 张)
  - 联动 eBird / Observation.org 公共数据集交叉校验
  - 多场地扩展模板(崇明东滩 / 浦东沿海 / 南汇东滩)

---

## 贡献指南

欢迎补充：

- 横沙岛及长江口点位实景与边界更新
- 季节鸟单的现场校验记录
- 引用图鉴书籍（推荐《东亚鸟类野外手册》《中国鸟类野外手册》）
- 研学任务卡与教学案例

提交前请确保：

- 引用资料提供来源链接
- 涉及保护点位须脱敏（`coordinates_public=masked`）
- **改字段须同步四处**:`templates/observation-log.csv` / `references/birds-schema.json` / `export_xlsx.py` 与 `species_card.py` 的字段常量 / `SKILL.md` 字段口径段
- **改版本号须同步五处**:`SKILL.md` frontmatter / `SKILL.en.md` frontmatter / `_meta.json` / `CHANGELOG.md` / `README.md` 徽章
- **改脚本行为须同步文档**:文档里出现的每个 CLI 参数都必须真实存在且默认值一致
- 提交前跑一遍:`skillhub publish <目录> --dry-run` + 四个脚本的冒烟命令（见 `examples/smoke-output/`）

---

## 致谢

- 上海海洋大学生态与环境学科、海洋生态与环境学院长期科研支撑
- 崇明东滩鸟类自然保护区、上海野鸟会、爱鸟网等公民科学共同体
- 横沙新洲现代农业产业园及驻岛单位的现场支持

---

## 免责声明

- 季节鸟单为概率性参考，迁徙年际波动由作者与读者共同校准
- 动态数据 (天气 / 潮汐 / 管控) 在 Skill 未抓到时须明确告知，不允许虚构具体数值
- 本 Skill 不提供商业导赏撮合
- 现场活动遵守《野生动物保护法》《湿地保护法》及上海/崇明相关管控规定
- 上海海洋大学相关学科叙事作为科普补充，不构成官方口径，对外发布须自行审核

---

_Last updated: 2026-09-12 (v1.4.0)_
