# Changelog

本文件记录「上海海洋大学—候鸟湿地观察 Skill」的版本变更。所有日期以 ISO 8601 (YYYY-MM-DD) 记录。

## [1.4.0] — 2026-09-12

### 一致性修复 (Consistency Fix Release)

> 本次为**缺陷修复版本**,依据对 v1.0.1 发行包的逐文件核对与脚本冒烟测试。所有改动均为向后兼容。

#### 修复 (Fixed)

**发布阻断**
- `SKILL.md` frontmatter 缺 `slug` / `displayName` / `summary`,`skillhub publish --dry-run` 直接报「SKILL.md 缺少 slug」→ 已补齐,预检通过
- 版本口径三处不一致(`SKILL.md` = 1.3.0 / `_meta.json` = 1.0.1 / 发行包名 = 1.0.1)→ 统一为 1.4.0

**物种名与保护级别(涉合规)**
- `Calidris tenuirostris` 中文名口径混乱(大滨鹬 / 细嘴滨鹬)且错字「浜」共 16 处 → 统一规范名「大滨鹬」,别名保留
- 示例误标大滨鹬为「三有 / IUCN NT」→ 更正为「国家二级 / IUCN EN」,并补脱敏要求
- 勺嘴鹬学名 `Eurynorhynchus pygmeus` → `Calidris pygmaea`,脚本侧做同物异名归一
- `templates/observation-log.csv` 示例行含欧亚鸲 `Erithacus rubecula`(上海无分布)→ 换为北红尾鸲

**字段口径**
- CSV 扁平表头 / JSON Schema 嵌套字段 / 脚本字段常量三方不一致 → `SKILL.md` 增字段口径映射段
- Schema `protection_national` 枚举缺「三有」(最常用档位,会导致校验失败)→ 已补
- CSV 缺 `protection_national` / `iucn` / `coordinates_public`,无法表达 SKILL.md 强制的脱敏状态 → 已补 3 列

**脚本行为与文档对齐**
- `species_card.py` 声称读取 `templates/species-card-template.md`,实际用脚本内联模板(改模板无效),且输出的卡缺保护级别 → 改为真正读模板
- 图鉴卡「是否需要保护点位脱敏」由「英文名是否为空」决定 → 改为按保护级别判定
- `season_cal_gen.py` 输出缺 SKILL.md 自检清单要求的「概率性参考」声明与动态数据未抓取声明 → 已补
- `multi_year_trend.py` DOY 参考硬编码,与 `migration-curve.md` 形成双真值源 → 改为运行时解析文档,文档为唯一真值源
- 首见 / 末见 DOY 把春秋两次过境混算成一个极值 → 拆为春季首见(DOY ≤ 180)与秋季末见(DOY > 180)
- 缺数据单元格输出 `None` → 输出 `-`
- `migration-curve.md` 声称的 `--include-unconfirmed` 参数不存在 → 已实现,默认排除未确认记录
- `export_xlsx.py` 通配符在 cmd / PowerShell 不展开导致静默跳过 → 支持目录输入与未展开告警

**文档与资产**
- README 目录树停留在 v1.1、`_meta.json` 版本注释错误、路线图把已交付项重复列入未来计划 → 已更新
- `assets/cover.svg` / `ethics-codeposter.svg` 内嵌版本标识仍为 v1.1.0 → 更新为 v1.4.0
- 合作模板域名 `soou.edu.cn` → `shou.edu.cn`;`university-research-agreement.md` 引用了不存在的 §11 → 改 §2
- `data-use-authorization.md` 尾注「keep original sheet numbering per schema」与 schema 无关 → 改为字段口径说明
- `SKILL.en.md` 引用不存在的 `examples/04-public-article.md`;中英触发词不同步 → 已修正

#### 新增 (Added)

- `SKILL.md` 新增「触发范围约束」段:触发词只作召回线索,须叠加地理 / 通道 / 场景限定,并列出不加载情形
- `SKILL.md` 新增「输出裁剪规则」段:七段为行程类请求的完整形态,单点提问 / 识别 / 台账类按需裁剪,并明确不可裁剪项
- `templates/university-research-agreement.md` 新增「个人信息与数据出境」「适用法律与争议解决」两节
- `templates/data-use-authorization.md` 新增 PIPL 跨境传输检查项
- `references/birds-photo-catalog.json` 新增用途红线(禁真实照片风 / 禁无人机视角 / 禁作识别取证)与规范名注记
- `examples/smoke-input/` 冒烟输入夹具,使 `examples/smoke-output/` 可复现

#### 兼容 (Compat)

- 完全向后兼容 v1.0.0 — v1.3.0:CSV 新增列均为可选,旧台账仍可导出;新增 CLI 参数均有默认值
- `references/migration-curve.md` §2.1 表格为趋势脚本的解析目标,增行即可扩展关注种

## [1.3.0] — 2026-09-06

### 科研与国际化 (Scientific & International Release)

#### 新增 (Added)

**`SKILL.en.md`** — 英文完整镜像,与 SKILL.md 平移风格更接近国际读者
- frontmatter 标识 `language.primary = en`,双语 triggers 增广至含 17 个英文关键词
- 含国际合作 / 多年趋势章节,与中文主入口互补

**`references/`**
- `migration-curve.md` — EAAF 候鸟 DOY 中位参考与年际波动说明 (5 大类群:shorebirds / terns / herons / waterfowl / reed-and-bush)
- `birds-photo-catalog.json` — 6 个旗舰种的插画 prompt 库 (Great Knot / Bar-tailed Godwit / Spoon-billed Sandpiper / Saunders's Gull / Reed Parrotbill / Whiskered Tern),统一禁止真实照片风

**`templates/`**
- `species-card-en.md` — 英文版新种图鉴卡
- `university-research-agreement.md` — EAAF 协作基础协议 (12 条:scope / IP / sensitive embargo / compliance / 失效)
- `data-use-authorization.md` — 单次数据外发授权单 (含 sensitive precision 选项 + 24 月默认 embargo)

**`scripts/`**
- `multi_year_trend.py` — 多年 xlsx 台账 → Markdown 多年趋势报告 + JSON,含:
  - 年度记录条数 / 物种数 / `confirmed` 比例
  - 每年 Top10 鸟种频次
  - 选定迁徙鸟种首见 / 末见 DOY,与中位参考对比
  - 异常波动 (首见 DOY 偏离 > 21 天) 加 `⚠ yes` 标记

#### 优化 (Changed)
- `SKILL.md` 加 v1.3.0 章节「国际合作与多年趋势」+ 引用文件扩展 6 行
- 三类新模板与 `SKILL.en.md` 互为镜像,中文主入口保持 v1.2+ 内容
- `_meta.json` 版本字段 `1.2.0` → `1.3.0`

#### 约束 (Constraints)
- 数据外发须经 `data-use-authorization.md` 流程
- 稀有 / 敏感鸟种精确坐标 24 月默认封存
- 海报图生成严禁真实照片风,只用插画 / 水彩 / 图鉴风

#### 兼容 (Compat)
- 完全向后兼容 v1.2.0 / v1.1.0 / v1.0.0
- 现有数据格式无破坏性改动
- `SKILL.en.md` 与 `SKILL.md` 是平移镜像,可独立维护

---

## [1.2.0] — 2026-09-06

### 数据动态化与功能扩展 (Historical — backfilled 2026-09-12)

#### 新增 (Added)
- `references/dynamic-sources.md` 动态数据源接入规范(天气 / 潮汐 / 管控 / 鸟情)
- `references/birds-schema.json` 鸟种记录 JSON Schema(Draft 2020-12)
- `examples/` 4 个标准答复示例(亲子 / 现场辨识 / 研学 / 公众号)
- `templates/` 可打印与可填写模板(CSV / 任务卡 / 图鉴卡)
- `scripts/` 3 个脚本(季节日历 / Excel 物候台账 / 新种卡生成)
- `SKILL.md` 增「数据获取工作流」「工具与外部依赖」两章

#### 备注 (Note)
- 本节为 v1.4.0 补记:原 v1.2.0 发布时未在 CHANGELOG 建节,内容依据 v1.3.0 条目的「兼容」说明与仓库文件反推。

---

## [1.1.0] — 2026-09-06

### 工程化与外观升级（Professionalization Release）

#### 新增 (Added)
- **结构化 YAML frontmatter**：
  - `metadata` 字段：`version`、`emoji`、`author`、`category`、`tags`、`license`、`allowed-tools`
  - 双语 `triggers`：`zh` (15 项) + `en` (12 项) 关键词，覆盖中外用户检索
  - `tags` 扩展至 11 个（birdwatching / wetland / shanghai / hengsha-island / eyaaf / migratory-birds / citizen-science / nature-journaling / phenology / yangtze-estuary / chongming）
- **`assets/` 完整可视资源套件**：
  - `icon.svg` — 技能标识（横沙岛 + 候鸟 + 望远镜合成图）
  - `cover.svg` — SkillHub 详情页封面（1200×630 等比矢量）
  - `season-calendar-template.svg` — 四季观鸟日历模板
  - `hengsha-points-map.svg` — 横沙岛点位示意图（公开脱敏版）
  - `ethics-codeposter.svg` — 观鸟行为守则信息图
- **`README.md`**：项目简介、目录结构、安装方式、快速使用、路线图、贡献指南、致谢
- **`CHANGELOG.md`**：本文件
- **SKILL.md 内嵌目录锚链 + 术语表 + 模块快速跳转**

#### 优化 (Changed)
- `SKILL.md` 重新排版：
  - 加目录与锚链
  - 升级「简介 / 适用场景」为表格化呈现
  - 「适用场景」扩展为 7 个细分场景 × 适配角色 × 交付物三维表
  - 新增「术语表」章节（中英文对照 13 项）
  - 新增「工作流程」流程图 + 最小问句集
  - 「伦理章节」标记为默认不可关闭输出
  - 加「版本与变更」与「引用文件」索引
- `_meta.json` 版本字段从 `1.0.0` → `1.1.0`

#### 兼容 (Compat)
- 完全向后兼容 `v1.0.0`：保留 `references/hengsha-birds-data.md` 全部静态数据
- 触发关键词完全涵盖 v1.0.0 原文，新增双触发词群

#### 未变更 (Unchanged)
- 季节鸟单、点位类型、潮位策略、伦理守则原文
- 学科叙事与"母校江海情"叙事素材
- 整体字段、数据口径与表述规范

---

## [1.0.0] — 2025-XX-XX（首发）

### Initial Release

#### 新增 (Added)
- `SKILL.md` 主入口：
  - 简介与核心理念（观察优先 / 记录规范 / 保护至上）
  - 适用场景 × 6
  - 六大核心能力：季节日历、识别辅助、物候打卡、笔记生成、点位规划、伦理内置
  - 工作流程 + 输出格式 + 边界免责
- `references/hengsha-birds-data.md`：
  - 生境与区位价值
  - 季节观鸟日历（春夏秋冬四节）
  - 观察点位类型库
  - 潮位与观察策略
  - 观鸟行为守则 6 条
  - 记录表模板（物候打卡）
  - 学科与叙事素材
- 触发关键词：横沙 / 候鸟 / 湿地观察 / 鸟类识别等

---

## 未来计划（Roadmap）

> 尚未发布,仅供规划参考。已交付项不再重复列入。

- **[1.5.0]** 平台化扩展
  - 多语种扩展(日语 / 韩语)与 `SKILL.<lang>.md`
  - 季节海报模板套件
  - 联动 eBird / Observation.org 公共数据集交叉校验
  - 多场地扩展模板(崇明东滩 / 浦东沿海 / 南汇东滩)

---

变更日志格式参考 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)。
