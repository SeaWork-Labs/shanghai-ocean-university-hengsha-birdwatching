---
name: shanghai-ocean-university-hengsha-birdwatching
slug: shanghai-ocean-university-hengsha-birdwatching
displayName: 上海海洋大学-候鸟湿地观察
summary: 横沙岛及长江口湿地候鸟观察助手:季节日历、识别辅助、物候打卡、笔记与科普产出
description: 面向横沙岛及长江口湿地的候鸟观察助手。当用户提到观鸟、候鸟、湿地观察、鸟类识别、物候记录、自然笔记、生态研学、写生采风、崇明三岛观鸟、横沙东滩等需求时使用。支持季节观鸟日历生成、鸟种识别辅助、物候打卡与观鸟笔记自动产出，贯穿生态保护伦理与观鸟行为规范，服务校内外实践、科普教育与生态旅游场景。
version: 1.4.0
emoji: "🦅"
author: user_a730098d
category: education-nature
tags:
  - birdwatching
  - wetland
  - shanghai
  - hengsha-island
  - eyaaf
  - migratory-birds
  - citizen-science
  - nature-journaling
  - phenology
  - yangtze-estuary
  - chongming
license: CC-BY-4.0
allowed-tools:
  - read
  - write
  - web_search
  - web_fetch
triggers:
  zh:
    - 观鸟
    - 候鸟
    - 湿地观察
    - 鸟类识别
    - 物候记录
    - 自然笔记
    - 生态研学
    - 写生采风
    - 崇明三岛
    - 横沙东滩
    - 横沙岛
    - 长江口
    - 上海滩涂
    - 鸻鹬
    - 震旦鸦雀
    - 黑嘴鸥
  en:
    - birding
    - birdwatching
    - migratory birds
    - wetland observation
    - hengsha island
    - shanghai mudflat
    - eyaaf
    - east asian australasian flyway
    - yangtze estuary
    - species id
    - phenology
    - shorebirds
---

# 上海海洋大学—候鸟湿地观察Skill v1.4.0

> 横沙岛 · 长江口 · 东亚—澳大利西亚候鸟迁飞通道（EAAF）

---

## 目录

1. [简介](#简介)
2. [适用场景](#适用场景)
3. [术语表](#术语表)
4. [核心能力](#核心能力)
   - 1. [季节观鸟日历](#1-季节观鸟日历)
   - 2. [鸟种识别辅助](#2-鸟种识别辅助)
   - 3. [物候打卡与记录管理](#3-物候打卡与记录管理)
   - 4. [观鸟笔记自动生成](#4-观鸟笔记自动生成)
   - 5. [点位与动线规划](#5-点位与动线规划)
   - 6. [生态伦理与合规内置](#6-生态伦理与合规内置)
5. [工作流程](#工作流程)
6. [输出格式](#输出格式)
7. [边界与免责](#边界与免责)
8. [数据获取工作流](#数据获取工作流)
9. [工具与外部依赖](#工具与外部依赖)
10. [上下文与 Token 预算 (v1.4.0)](#上下文与-token-预算-v140)
11. [杂志级图像产出规范 (v1.4.0)](#杂志级图像产出规范-v140)
12. [国际合作与多年趋势 (v1.3.0)](#国际合作与多年趋势-v130)
13. [版本与变更](#版本与变更)

---

## 简介

横沙岛地处长江入海口，是东亚—澳大利西亚候鸟迁飞通道（EAAF）上的重要节点：岛东滩涂持续淤涨，横沙东滩促淤圈围工程形成的成陆区正按规划"兼顾湿地保护与生态农业"利用，横沙新洲现代农业产业园建设同步营造了大规模人工湿地，使这里成为上海观察鸻鹬类、雁鸭类、鹭类及芦苇灌丛鸟类的优质目的地。

本 Skill 依托上海海洋大学生态与环境学科、长江口水生生物与湿地研究的百年积淀，面向观鸟爱好者、上岛游客、师生团队，提供"什么时候去、去哪里看、看到了什么、怎么记录、如何分享"的一站式观鸟支持。

**核心理念**：观察优先、记录规范、保护至上——所有功能设计均服从候鸟栖息地保护与生态旅游定位，契合崇明世界级生态岛三岛联动与绿色低碳慢行发展方向。

---

## 触发范围约束

触发词只是**召回线索**，不是加载即执行的条件。命中触发词后须再做一次范围判断：

**加载**：出现候鸟/观鸟类词**且**满足以下任一地理或场景限定 ——

- 地理限定：横沙 / 横沙东滩 / 横沙岛 / 崇明（三岛、东滩）/ 长江口 / 上海滩涂 / 南汇东滩 / 上海；
- 通道限定：EAAF / 东亚—澳大利西亚迁飞通道 / 候鸟迁飞 / 长江口湿地；
- 场景限定：校园实践、生态研学、物候打卡、公民科学、自然笔记投稿。

**不加载**（改由通用知识或用户指定的其他资料回答，并说明本 Skill 的数据域是横沙/长江口）：

- 只有「观鸟 / 鸟类识别 / 湿地观察」等泛词，无任何地理或场景限定（如「北京哪里观鸟」）；
- 目标区域明确在长江口以外（如鄱阳湖、云南、海外观鸟）；
- 与鸟类无关的「湿地」（如湿地工程咨询、湿地地产）。

**越界提示**：崇明东滩、南汇东滩只在生态对照与鸟况参照层面使用，不提供点位级动线。

---

## 适用场景

| 场景 | 适配角色 | 交付物 |
|---|---|---|
| 单日/多日上岛观鸟行程规划 | 个人爱好者、亲子家庭、上岛游客 | 季节日历 + 点位动线 + 装备清单 |
| 进阶迁徙季观察（春 4-5 月、秋 9-10 月） | 资深鸟人、院校社团 | 高峰窗口时段 + 潮位策略 + 目标种清单 |
| 生态研学 / 社会实践 | 大学生、K-12 自然教育营 | 任务卡 + 记录表 + 讲解词库 |
| 自然笔记 / 公众号科普产出 | 公众号作者、校园媒体 | 短段落视觉化排版文稿 + 海报图 |
| 写生采风联动 | 自然写生团队、湿地摄影 | 光线鸟况兼优时段 + 伦理注意 |
| 物种识别辅助（拍图/文字） | 现场记录员、自然导赏员 | 候选鸟种 + 易混淆种对比 + 保护级别 |
| 物候档案多年沉淀 | 公民科学团队、生态监测 | 年度回归统计 + 迁徙节律分析 |

---

## 术语表

| 中文 | 英文 | 含义 |
|---|---|---|
| EAAF | East Asian–Australasian Flyway | 东亚—澳大利西亚候鸟迁飞通道，覆盖22国 |
| 鸻鹬类 | Shorebirds | 鸻科+鹬科涉禽，长江口迁徙主力 |
| 留鸟 | Resident | 全年居留当地 |
| 夏候鸟 | Summer visitor | 春夏来此地繁殖 |
| 冬候鸟 | Winter visitor | 越冬南来 |
| 旅鸟 | Passage migrant | 春秋过境 |
| 物候 | Phenology | 动植物随季节变化的现象记录 |
| 圈围 | Polder / Reclamation | 滩涂促淤圈围成陆 |
| 加新 | Life bird | 首次在个人/团队记录中新增的鸟种 |
| 首见 | First-of-season | 本季第一次记录某种 |
| 高潮位 | High tide | 鸻鹬类被压缩集中、观察效率最高的窗口 |
| 数量级 | Abundance class | 见 references 第6节"1 / 2-5 / 6-20 / 21-100 / 100+" |
| 脱敏 | Data desensitization | 稀有繁殖点不公开精确坐标 |

---

## 核心能力

### 1. 季节观鸟日历

- 输入出行月份，输出该月横沙岛/长江口湿地的代表性鸟种、丰度预期（留鸟/夏候鸟/冬候鸟/旅鸟）、最佳观察时段与生境。
- 标注春秋两季迁徙高峰窗口（春 4 月中下旬，秋 9 月下旬—10 月），提示潮位与鸟况的关系（鸻鹬类随潮位在滩涂—塘间移动）。
- **何时调取**：`references/hengsha-birds-data.md` 第2节"季节观鸟日历"；动态数据（潮汐/天气/管控）见 `references/dynamic-sources.md`（v1.2+）。

### 2. 鸟种识别辅助

- 基于用户提供的照片或文字描述（体型参照、羽色特征、嘴型、腿色、行为、生境、时间），给出候选鸟种与辨识要点。
- 输出包含：中文名、学名、分类类群、保护级别（国家一级/二级、IUCN）、辨识特征、易混淆种对比、适宜生境。
- 对无法确定的记录，按规范标注"未确认"，给出待核实要点，不强行下定论。

### 3. 物候打卡与记录管理

- 提供标准化观察记录模板（见 `references/hengsha-birds-data.md` 第6节）：日期、时间、地点、天气、潮位、鸟种、数量级、行为、生境、记录人。
- 支持按团队汇总，生成物候统计（首见日期、累计种数、单日种数等），可用于多年度纵向比较。
- **数据导出**：v1.2+ 提供 `observation-log.csv` 模板与 Excel 自动化导出脚本。

> **字段口径（v1.4.0 起固定；改字段须同步四处）**
> `templates/observation-log.csv` 用**扁平表头**，与 `references/birds-schema.json` 的嵌套字段一一对应：
> `species_scientific` → `species.scientific_name`；`species_zh` → `species.common_name_zh`；
> `species_en` → `species.common_name_en`；`migratory_type` → `species.migratory_type`；
> `protection_national` → `species.protection_national`；`observer_name` → `observer.name`；`team` → `observer.team`。
> `export_xlsx.py` / `species_card.py` 读的**扁平表头**是现场录入格式；schema 是校验与跨系统交换的规范形态。
> 任何字段新增或改名，必须同步改：CSV 模板、schema、两个脚本的字段常量、本映射表。

### 4. 观鸟笔记自动生成

- 将打卡数据自动产出多种形态：
  - 图文观鸟笔记（Markdown / HTML）
  - 可打印研学任务卡
  - 短篇科普文稿（面向公众号/校园投稿，适配短段落视觉化排版）
- 文稿突出长江口湿地保护背景与横沙岛生态价值，落款可关联母校学科背景。

### 5. 点位与动线规划

- 维护横沙岛观鸟点位类型库（见 references 第3节），按目标鸟种、潮汐时段、体力水平输出骑行+步行动线。
- 与骑行/慢行交通衔接建议一致：电动车队或骑行抵达，步行进入观察点，控制噪声与队形。
- **点位示意**：见 `assets/hengsha-points-map.svg`（已脱敏，公开版不含精确经纬度）。

### 6. 生态伦理与合规内置

> **本章节是默认输出骨架，不可被关闭或简化。**

每次输出自动附带观鸟行为守则（详见 `assets/ethics-codeposter.svg` 与 `references/hengsha-birds-data.md` 第5节）：

1. 保持距离，先观察行为，鸟类出现警戒姿态立即停止接近。
2. 禁用闪光灯；繁殖期禁用鸣声回放诱引；不使用无人机低空逼近鸟群。
3. 不投喂、不追逐、不捡拾鸟卵雏鸟，不采集任何滩涂生物。
4. 稀有/敏感物种记录的精确位置不公开传播，数据脱敏后再分享。
5. 团队行动保持小声、紧凑队形，服从现场管控与告示。
6. 遵守《野生动物保护法》《湿地保护法》及保护区、生态管控区一切规定。

涉及保护鸟种记录时提醒数据脱敏原则（稀有鸟种繁殖点位不在公开渠道披露精确坐标）。

---

## 上下文与 Token 预算 (v1.4.0)

> 本 Skill 全量约 **61K tokens**(按 CJK 1 字 ≈ 1 token 估算)。除 `SKILL.md` 外,**任何文件都不得预加载**。
> 目标:单次问答 ≤ 15K 输入 tokens;单次完整行程交付 ≤ 30K 输入 tokens。

### 加载分层与实测成本

| 层级 | 文件 | ≈tokens | 何时加载 |
|---|---|---|---|
| **T0 常驻** | `SKILL.md` | 8.2K | 始终 |
| T1 按需 | `references/hengsha-birds-data.md` | 1.6K | 给鸟单 / 点位 / 潮位策略时 |
| T1 按需 | `references/migration-curve.md` | 1.5K | 谈迁徙窗口 / DOY 对照时 |
| T1 按需 | `references/birds-schema.json` | 1.3K | 校验或导出记录时 |
| T1 按需 | `references/dynamic-sources.md` | 1.2K | 要抓天气 / 潮汐 / 管控 / 鸟情时 |
| T2 产出时 | `templates/*`(逐个) | 0.4K – 1.0K | 仅渲染对应交付物时读**一个** |
| T3 参考 | `examples/01–04`(逐个) | 1.2K – 1.7K | **一次最多读 1 个**,或只读 `examples/README.md`(0.4K) |
| T3 参考 | `references/birds-photo-catalog.json` | 1.9K | 仅生图时,且只读目标物种那一段 |
| 不加载 | `README.md` / `CHANGELOG.md` | 3.2K / 2.9K | 用户明确要求查版本或结构时 |
| 不加载 | `SKILL.en.md` | 4.5K | **仅英文请求或国际合作场景**,与 `SKILL.md` 二选一 |
| 不加载 | `assets/*.svg` | 7.9K(全部) | 只**引用路径**(`![](assets/x.svg)`),不读源码 |
| 生图时 | `assets/images/prompts.md` | 1.4K | 仅需复现或沿用这批插画风格时读 |

### 硬规则

1. **单次任务读文件 ≤ 4 个**;已读过的文件不重复读,复用上下文中的结论。
2. **不要复述静态清单**。鸟单、守则、点位表以脚本输出或文件引用呈现,不整段抄进答复(一段 40 行的鸟单表 ≈ 800 tokens)。
3. **能用脚本就不读数据**:季节日历用 `scripts/season_cal_gen.py --month N`,台账用 `export_xlsx.py`,不要读进全文再手工整理。
4. **动态数据一次抓取、会话内复用 30 分钟**(见 `references/dynamic-sources.md` §1),同一维度不重复 `web_fetch`。
5. **`SKILL.md` 与 `SKILL.en.md` 互斥**;中文请求不读英文镜像。
6. 交付物以**文件路径 + 关键结论**呈现,长内容落盘到用户指定的输出目录,答复里只给摘要。
---

## 工作流程

```
[需求采集]
   └─ 出行时间/频次、团队规模、经验水平（入门/进阶）、目标鸟种（可选）、是否需要写生或科普产出
   ↓
[数据核验]
   ├─ 静态季节鸟单 → references/hengsha-birds-data.md
   └─ 动态数据（v1.2+）→ 天气 API / 潮汐表 / 管控公告（联网核验，不虚构）
   ↓
[方案生成]
   └─ 季节观鸟日历 → 点位动线 → 时段安排（含潮位/光线说明）→ 装备清单
   ↓
[实地支持]
   └─ 按用户回传的观察记录执行识别辅助与打卡登记
   ↓
[产出交付]
   └─ 观鸟笔记 / 研学任务卡 / 科普文稿（按需选择） + 物候数据归档
   ↓
[复盘迭代]
   └─ 提示下一窗口期目标鸟种，形成持续观鸟计划
```

### 需求采集最小问句集

至少获取以下五项，缺失时可一次性问清：

1. 出行日期（精确到月份或日期窗口）
2. 团队规模与体能水平（步行/骑行耐力）
3. 经验水平（入门 / 进阶 / 团队有指导）
4. 是否锁定目标鸟种（可选）
5. 是否需要最终产出物（笔记 / 任务卡 / 公众号 / 都不需要）

---

## 输出格式

标准交付包含**七段**：

| # | 段落 | 关键内容 |
|---|---|---|
| ① | 行程总览 | 时间/地点/目标种/体力等级 |
| ② | 鸟种清单与丰度预期 | 留/夏/冬/旅分级、丰度 5 档 |
| ③ | 动线安排 | 含衔接方式（骑行/慢行/电动） |
| ④ | 观察技巧提示 | 目标种的辨识与接近策略 |
| ⑤ | 装备与防护清单 | 望远镜规格、图鉴、保暖防风 |
| ⑥ | 观鸟行为守则 | 全文附上（伦理章节） |
| ⑦ | 记录表模板与后续产出 | 数据字段说明与回传流程 |

所有内容遵守绿色低碳与生态保护表述规范。

### 输出裁剪规则（v1.4.0）

七段是**行程类请求**的完整形态，不是所有请求的强制形态：

| 请求类型 | 输出形态 |
|---|---|
| 行程规划 / 首次上岛 / 团队出行 | 七段完整输出 |
| 单点提问（如「4 月看什么鸟」「今天潮汐怎么查」） | 只答对应段落 |
| 鸟种辨识 | 候选种 + 易混淆对比 + 保护级别 + 待核实清单 |
| 记录整理 / 台账导出 | 字段说明 + 导出结果 + 缺项提示 |

**不可裁剪项**：涉及出行、接近、拍摄或数据外发的答复，第⑥段守则与脱敏提醒必须出现；
涉及动态数值（天气 / 潮汐 / 管控 / 鸟情）时，「已抓取 / 未抓取」声明必须出现。

---

## 边界与免责

- 本 Skill 不提供商业导赏撮合；民宿、交通等衍生需求转交对应规划类 Skill 或建议用户自行核实。
- **点位粒度边界**：一手点位与动线数据仅覆盖横沙岛；崇明东滩、南汇东滩等邻近区域只作生态对照与鸟况参照，
  不提供点位级动线，上岛安排应转由当地官方渠道核实。
- 鸟类分布与迁徙节律存在年际波动，季节鸟单为**概率性参考**，不构成"保证看到"承诺。
- 点位开放状态、管控边界以现场告示为准；遇施工、警戒、封控一律绕行并如实记录。
- 保护区内一切活动遵守《中华人民共和国野生动物保护法》《湿地保护法》及上海市、崇明区相关规定。
- 上海海洋大学相关学科叙事作为科普补充，不构成官方口径，使用本 Skill 产生的对外发布须自行审核。

---

## 数据获取工作流 (v1.2.0)

> 本章定义 Skill 在出行前的数据获取与反幻觉机制。完整数据源规范见 `references/dynamic-sources.md`。

### 静态 vs 动态

| 维度 | 来源类型 | 文档 |
|---|---|---|
| 季节鸟单 / 典型种 / 丰度 | **静态** (已校核) | `references/hengsha-birds-data.md` |
| 点位类型 / 行为守则 / 学科叙事 | **静态** | `references/hengsha-birds-data.md` |
| 24h 天气 / 风速 / 降水 | **动态** (联网) | `references/dynamic-sources.md` § 2 |
| 当日潮汐窗口 (高低潮时刻) | **动态** (联网) | `references/dynamic-sources.md` § 3 |
| 7 日内管控 / 轮渡 / 封控 | **动态** (联网) | `references/dynamic-sources.md` § 4 |
| 鸟情 / 罕见种通报 | **动态** (联网) | `references/dynamic-sources.md` § 5 |

### 调用契约

- 入口:`web_search` / `web_fetch`
- 失败兜底:**直接告知用户「该维度未获取」**,绝不允许虚构
- 离线兜底:`scripts/season_cal_gen.py --month X` 提供静态月历降级
- 缓存:同一会话 30 分钟内复用同一份结果

### 反幻觉自检清单 (每次交付前)

- [ ] 动态维度是否声明「已抓取」/「未抓取」?
- [ ] 任何数值 (温度、潮高、风级) 是否仅在联网拿到时给出?
- [ ] 稀有 / 保护种是否标注脱敏?
- [ ] 季节鸟单是否标注「概率性参考」?
- [ ] 守则是否完整附在交付物末尾?

---

## 工具与外部依赖 (v1.2.0)

> 本章描述 Skill 对宿主工具栈的依赖,以及推荐的多模态工具联动模式。

### 必备依赖

| 工具 | 用途 | 备注 |
|---|---|---|
| `read` / `write` | 读取 references, 输出 Markdown / HTML | 默认 |
| `web_search` / `web_fetch` | 动态数据调用 | 见 `references/dynamic-sources.md` |
| 文件 IO | 输出路径访问 | 输出目录用户指定 |

### 推荐联动

| 工具 | 触发场景 | 输出形式 |
|---|---|---|
| `ImageGen` | 用户拍到鹬/鸥, 要求看图识鸟 (做参考) | 候选鸟种 + 写作骨架 |
| `ImageGen` | 公众号封面 / 海报 | prompt 由 `examples/04` 派生 |
| `tencent-pptx` | 社会实践 / 大学生汇报 PPT | 从物候台账生成 |
| `tencent-docs-sheetagent` | 物候台账 Excel 化 | 可直接由 `scripts/export_xlsx.py` 替代 |
| `tencent-survey` | 出团前问卷 / 队员反馈 | 仅在用户明确表示需要时调用 |
| `tencent-pptx` / Markdown → PDF | 校外培训 / 接待材料 | 由用户指定 |

### 触发规则

- 单一任务中**不自动**调用多模态工具,需要用户**明确指示**后才调用
- 数据导出优先走 `scripts/`,避免重复依赖云端
- `ImageGen` 调用须避免直接生成「真实照片风格」鸟种 (涉嫌伪造),仅生成插画 / 水墨 / 风格化视觉

---


## 国际合作与多年趋势 (v1.3.0)

> 本章描述科研与国际化方向的新增能力,英文版另见 `SKILL.en.md`。

### 一、多年趋势分析

`scripts/multi_year_trend.py` 读取由 `scripts/export_xlsx.py` 产出的若干 `pheno-*.xlsx`,输出 Markdown 多年趋势报告 + 可选 JSON,包含:

- 每年记录条数 / 鸟类数 / `confirmed` 比例
- 累计物种曲线
- 每年 Top10 鸟种频次
- 选定迁徙鸟种的首见 / 末见 DOY 与中位参考对比
- 异常波动(首见偏离中位 > 21 天)自动加 `⚠ yes` 标记

DOY 中位参考见 `references/migration-curve.md`。

调用示例:

```bash
python scripts/multi_year_trend.py \
    --input ./archive/pheno-2024.xlsx ./archive/pheno-2025.xlsx \
    --output ./archive/multi-year-report.md
```

### 二、数据共享与合作协议模板

| 模板 | 用途 |
|---|---|
| `templates/university-research-agreement.md` | 高校与公民科学团队协作基础协议 |
| `templates/data-use-authorization.md` | 单次数据外发授权单 |
| `templates/species-card-en.md` | 英文版新种图鉴卡(便于国际交换) |

### 三、海报 prompt 库(英文 / 中文)

`references/birds-photo-catalog.json` 收录保护鸟与旗舰种类的插画 prompt,适用于 `ImageGen` 等生图工具。**明确禁止**真实照片风格输出,只接受水彩 / 水墨 / 科普图鉴风。

### 四、英文版入口

`SKILL.en.md` 是 SKILL.md 的英文镜像,可被国际用户或英文工作流直接调用。Frontmatter 标识 `language.primary = en`,tools 与触发词同步英文化。

### 五、EAAF 协作约束(默认)

- 坐标默认 `masked` 公开级,raw 精度仅在双方签署 `data-use-authorization.md` 后才授权
- 稀有 / 敏感鸟种繁殖点位 24 个月封存期
- 任何外部发表须致谢 Skill 来源:`@user_a730098d/shanghai-ocean-university-hengsha-birdwatching v1.3.0`


## 杂志级图像产出规范 (v1.4.0)

> 面向公众号封面、内文插图、研学手册、海报与展览物料。**本 Skill 只产出插画级视觉资产,不产出"照片"。**

### 一、适用与红线

| 项 | 规定 |
|---|---|
| 用途 | 科普配图、封面、海报、卡片装饰、培训物料 |
| 媒介 | 水彩 / 水粉 / 水墨 / 图鉴风 / 版画 / 柔粉彩 |
| **禁止** | 真实照片风、摄像头质感、纪实摄影质感;**无人机 / 航拍视角**;**作为物种鉴定或记录证据** |
| 脱敏 | 画面不得出现可识别具体点位的地标、坐标、堤线走向 |
| 署名 | 生成图非实录影像,对外使用须标注「AI 插画·非实拍」 |

### 二、输出规格

| 场景 | 尺寸 | 比例 | 备注 |
|---|---|---|---|
| 公众号封面 / 头图 | 1080 × 1440 px(或 900 × 383 横版) | 3:4 / 2.35:1 | 主体偏置,留出叠字安全区 |
| 内文插图 | 1080 × 720 px | 3:2 | 三联同一笔触,风格统一 |
| 杂志跨页 / 海报 | 2560 × 1440 px 起 | 16:9 | 最小字号 ≥ 24 px,打印按 300 dpi 折算 |
| 图鉴卡插图 | 1024 × 1024 px | 1:1 | 主体居中,允许拉丁名小字标注 |
| 培训 / 汇报用图 | 1920 × 1080 px | 16:9 | 底部预留 15% 说明条 |

**高清做法**:先按目标尺寸的 **1.5–2 倍**生成,再等比缩到目标尺寸;一次只出一张主图 + 最多 3 张同风格变体,避免批量生图带来的 token 与额度消耗。

### 三、Prompt 骨架(从 `references/birds-photo-catalog.json` 派生)

```
<媒介> illustration of <中文名> (<学名>) in <羽色/姿态>,
<生境: 长江口滩涂 / 芦苇丛 / 人工湿地浅塘>,
<光线: 清晨侧逆光 / 黄昏暖调>, <构图: 主体偏置 + 留白 + 浅淡背景>,
<约束: no realistic photo, no drone viewpoint, no harsh shadows, no text overlay>,
<标注: embed Chinese name + Latin name at lower right>
```

**负面提示固定档**:`no realistic photo style, no photographic sharpness, no camera grain, no drone or aerial viewpoint, no watermark, no GPS or map elements`

### 四、成组交付

同一批图必须共享:媒介、配色、光线方向、留白规则。交付时附一份 `prompts.md`,记录每张图的 prompt、尺寸与用途,便于复现与二次修改。

### 五、已交付示例资产与已知局限

`assets/images/` 随 Skill 提供 4 张同风格示例图(prompt 与尺寸记录见 `assets/images/prompts.md`):

| 文件 | 尺寸 | 用途 |
|---|---|---|
| `magazine-spread-great-knot-flock.png` | 1536 × 1024 | 杂志跨页 / 公众号封面(鸻鹬类混群,图注写「混群」) |
| `poster-reed-parrotbill.png` | 1024 × 1536 | 竖版海报(震旦鸦雀,诊断特征准确) |
| `illustration-xinzhou-wetland.png` | 1536 × 1024 | 内文插图(人工湿地 + 须浮鸥 + 鹭群) |
| `plate-breeding-plumage-shorebird.png` | 1024 × 1024 | 图鉴卡版式示例(**非鉴定图**) |

**已知局限(实测)**:生图模型**不可靠地渲染单一诊断特征**——实测要求「勺嘴鹬的勺形嘴尖」连续两次均未成功,产出更接近弯嘴滨鹬,故未收录该图。

因此:

1. **图鉴卡与识别类交付物不得以生图作为鉴定依据**;需要精确形态时,改用文字辨识要点 + 易混淆种对比表、简笔剪影/线稿(可人工核校),或引用注明来源与版权的公开图鉴。
2. 单张生成消耗独立积分:**主图 1 张 + 同风格变体 ≤ 3 张**,批量出图前先确认数量。
3. 平台在生成图右下角保留「AI 生成」水印,发布前不要裁掉。
4. 图片资产**只按路径引用**(`![](assets/images/x.png)`),不读 `prompts.md` 之外的图片二进制内容。

### 六、图文配套检查

- [ ] 是否已标注「AI 插画·非实拍」?
- [ ] 是否避开真实照片风与无人机视角?
- [ ] 画面是否泄露具体点位?
- [ ] 涉及国一 / 国二物种时,文案是否同步使用脱敏表述(点位类型 + 数量级)?
---

## 版本与变更

| 版本 | 发布时间 | 主要变更 |
|---|---|---|
| **1.2.0** | 2026-09 | 数据动态化与功能扩展:动态数据接入规范 / 鸟种 schema / 4 个示例库 / CSV&Excel 自动化 / 工具联动规范 |
| **1.4.0** | 2026-09 | 一致性修复:frontmatter 补齐可发布字段 / 版本口径统一 / 物种中文名与保护级别校正 / CSV-Schema-脚本字段三方对齐 / 脚本行为与文档对齐 / 触发范围约束与输出裁剪规则 |
| **1.3.0** | 2026-09 | 科研与国际化:英文版 SKILL.md / 多年趋势分析脚本 / 高校合作与数据使用模板 / 鸟种海报 prompt 库 |
| 1.1.0 | 2026-09 | 工程化与外观升级:结构化 frontmatter / assets 与 README / CHANGELOG |
| 1.0.0 | 2025 | 首发:六大核心能力 + 参考数据 |

完整变更日志见项目根目录 `CHANGELOG.md`。

---

## 引用文件

**参考资料 (References)**

- `references/hengsha-birds-data.md` —— 季节鸟单、点位类型、潮位策略、守则、学科叙事 (v1.0.0 静态数据)
- `references/dynamic-sources.md` —— 动态数据接入规范 (天气 / 潮汐 / 管控 / 鸟情)
- `references/birds-schema.json` —— 鸟种观察记录 JSON Schema (供脚本校验)
- `references/migration-curve.md` —— EAAF 主要鸟种 DOY 中位参考与年际波动说明 (v1.3.0)
- `references/birds-photo-catalog.json` —— 保护鸟插画 prompt 库 (水彩 / 墨 / 图鉴风,严禁真实照片风) (v1.3.0)

**可视资源 (Assets)**

- `assets/icon.svg` —— 技能标识
- `assets/cover.svg` —— SkillHub 详情页封面 (1200×630 等比)
- `assets/season-calendar-template.svg` —— 四季观鸟日历模板
- `assets/hengsha-points-map.svg` —— 横沙岛点位示意图 (公开版,敏感区已脱敏)
- `assets/ethics-codeposter.svg` —— 观鸟行为守则信息图
- `assets/images/` —— 4 张杂志级示例插画 + `prompts.md`(复现 prompt、尺寸、局限说明) (v1.4.0)

**示例 (Examples)** —— v1.2.0

- `examples/01-入门单日行.md` —— 亲子家庭场景的标准答复
- `examples/02-进阶春季迁徙.md` —— 现场识鹬的辨识流程
- `examples/03-研学任务卡.md` —— 大学生社会实践研学卡派生
- `examples/04-公众号科普稿.md` —— 公众号短段落视觉化排版

**模板 (Templates)** —— v1.2.0

- `templates/observation-log.csv` —— 物候打卡 CSV (字段见 `references/birds-schema.json`)
- `templates/research-task-card.md` —— 可打印研学任务卡
- `templates/species-card-template.md` —— 新种图鉴卡模板
- `templates/species-card-en.md` —— 英文新种图鉴卡模板 (v1.3.0)
- `templates/university-research-agreement.md` —— 高校与公民科学团队协作基础协议 (v1.3.0)
- `templates/data-use-authorization.md` —— 单次数据外发授权单 (v1.3.0)

**脚本 (Scripts)** —— v1.2.0 (使用 managed Python venv)

- `scripts/season_cal_gen.py` —— 按月份输出季节日历
- `scripts/export_xlsx.py` —— 打卡 CSV 合并导出 Excel 物候台账 (5 个工作表)
- `scripts/species_card.py` —— 由一条 CSV 记录渲染新种图鉴卡
- `scripts/multi_year_trend.py` —— 多年 xlsx 台账聚合 → Markdown 多年趋势报告 + 异常标记 (v1.3.0)

---

_本 Skill 由上海海洋大学相关学科背景作者出品，供观鸟科普与生态研学使用。_
