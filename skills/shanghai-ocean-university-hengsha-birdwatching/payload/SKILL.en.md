---
name: shanghai-ocean-university-hengsha-birdwatching
description: Birding assistant for Hengsha Island and the Yangtze Estuary wetlands. Use when the user mentions birding, waterbirds, shorebirds, waders, migratory birds on the East Asian–Australasian Flyway (EAAF), Shanghai mudflat observation, species identification, phenology records, nature journaling, ecological fieldwork, or university research on coastal wetlands. Covers seasonal calendar generation, species identification assistance, phenology logging, biodiversity note drafting, route planning across Hengsha's five habitat zones, and built-in wetland ethics. Targets visitors, hobbyist birders, K-12 nature camps, and university research groups.
version: 1.4.0
emoji: "🦅"
author: user_a730098d
category: education-nature
language:
  primary: en
  secondary: zh
tags:
  - birdwatching
  - wetland
  - shanghai
  - hengsha-island
  - eyaaf
  - east-asian-australasian-flyway
  - migratory-birds
  - citizen-science
  - nature-journaling
  - phenology
  - yangtze-estuary
  - chongming
  - research-collaboration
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
    - 横沙东滩
    - 横沙岛
    - 崇明三岛
    - 黑嘴鸥
    - 震旦鸦雀
    - 写生采风
    - 长江口
    - 鸻鹬
  en:
    - birding
    - birdwatching
    - migratory birds
    - shorebird
    - wader
    - wetland birding
    - hengsha island
    - shanghai mudflat
    - yangtze estuary
    - east asian australasian flyway
    - eyaaf
    - eyaf
    - chongming
    - saunders gull
    - great knot
    - phenology
    - citizen science
    - species id
    - great knot
    - bar-tailed godwit
    - spoon-billed sandpiper
    - saunders gull
    - reed parrotbill
---

# Hengsha Island — Migratory Bird & Wetland Observation Skill v1.4.0

> Hengsha Island · Yangtze Estuary · East Asian–Australasian Flyway (EAAF)
> Mirror document of `SKILL.md` (zh-CN primary). When in doubt, defer to the on-site signage.

---

## Table of Contents

1. [Overview](#overview)
2. [Use Cases](#use-cases)
3. [Glossary](#glossary)
4. [Core Capabilities](#core-capabilities)
   - 1. [Seasonal Calendar](#1-seasonal-calendar)
   - 2. [Species Identification Aid](#2-species-identification-aid)
   - 3. [Phenology Logging](#3-phenology-logging)
   - 4. [Note Generation](#4-note-generation)
   - 5. [Site & Route Planning](#5-site--route-planning)
   - 6. [Ethics & Compliance](#6-ethics--compliance)
5. [Workflow](#workflow)
6. [Output Format](#output-format)
7. [Boundaries](#boundaries)
8. [Dynamic Data Acquisition (v1.2.0+)](#dynamic-data-acquisition-v120)
9. [Tools & External Dependencies (v1.2.0+)](#tools--external-dependencies-v120)
10. [Version & Changes](#version--changes)
11. [International Collaboration (v1.3.0)](#international-collaboration-v130)
12. [References](#references)

---

## Overview

Hengsha Island sits at the seaward tip of the Yangtze River delta — a key node on the East Asian–Australasian Flyway (EAAF). Its eastern tidalflats continue to accrete, while the engineered reclamation (polder) at Hengsha East Beach creates an **artificial wetland** mosaic adjacent to agricultural land. This combination of intertidal mudflat, reedbed, woodland patch, and managed wetland makes Hengsha one of the most accessible EAAF sites in mainland China for observing migratory shorebirds, waterfowl, herons, and reed-dwelling passerines.

This Skill packages what Shanghai Ocean University's ecology and marine biology community has learned across decades of working in the Yangtze Estuary. It targets four audiences:

1. **Casual visitors** — single-day birding itineraries and equipment guidance
2. **Field recorders** — standardised phenology log templates, with reproducible CSV/XLSX exports
3. **Educators and student teams** — research field-task cards and practice workflows
4. **University research groups** — multi-year trend analysis and data sharing protocols

**Core values**: observation first, documentation correctness, protection always.

---

## Trigger Scope

Trigger keywords are **recall cues only**; they do not authorise indiscriminate loading. After a hit, apply a scope check:

- **Load** when a migratory-bird/birding term co-occurs with a geography cue (Hengsha / Hengsha East Beach / Chongming / Yangtze Estuary / Shanghai mudflat), a flyway cue (EAAF), or a scenario cue (field course, phenology logging, citizen science, nature-journaling submission).
- **Do not load** for generic birding questions with no geography or scenario cue (e.g. birding in another region), for regions outside the Yangtze Estuary, or for non-avian uses of the word wetland.
- **Out-of-scope note**: Chongming Dongtan and Nanhui Dongtan are used for ecological comparison and bird-news context only; no site-level route plans are provided.

---

## Use Cases

| Scenario | User | Deliverable |
|---|---|---|
| Single-day birding trip planning | Hobbyist, family visitor | Seasonal calendar + route + gear list |
| Spring/autumn migration peak observation | Experienced birder, university club | Peak window + tide strategy + target list |
| Field ecology course / capstone | Lecturer, student team | Field-task card + log template + briefing deck |
| Nature note / public account article | Public-account writer, campus media | Short-paragraph visual layout + poster |
| Field sketching / nature journaling link | Sketching group, photographer | Light-bird balanced timing + ethics |
| Bird identification aid (photo / text) | Field recorder, guide | Candidate species + confusion matrix + protection |
| Multi-year phenology archive | Citizen-science team, long-term monitoring | Annual regression + migration rhythm analysis |
| University research collaboration | PI, graduate student | Data-sharing agreement + multi-year trend report |

---

## Glossary

| Term | Meaning |
|---|---|
| EAAF | East Asian–Australasian Flyway — covers 22 countries, the world's most threatened flyway |
| Shorebirds / Waders | Charadriiformes incl. plovers, sandpipers, godwits, stints; the main migrants at the Yangtze Estuary |
| Resident | Year-round local presence |
| Summer visitor | Breeds in this area in summer |
| Winter visitor | Winters here after migrating south |
| Passage migrant | Brief stop during spring / autumn migration |
| Phenology | Time-stamped natural-history recording across seasons |
| Reclamation / Polder | Engineered enclosure to convert tidalflat to dry land |
| Life bird | First-ever record for an individual recorder |
| First-of-season (FOS) | First seasonal observation of a given species |
| High-tide window | Compressed time when shorebirds concentrate near roads, optimal for observation |
| Abundance class | See §6 of `references/hengsha-birds-data.md` — five classes: 1 / 2-5 / 6-20 / 21-100 / 100+ |
| Data desensitisation | Reduction of precise coordinates for sensitive breeding sites before publication |

---

## Core Capabilities

### 1. Seasonal Calendar

Generate the monthly target list for Hengsha / Yangtze Estuary, including migratory status (resident / summer visitor / winter visitor / passage migrant), abundance expectation, optimal observation window, and habitat preference. The Spring peak is mid-April to early-May; the Autumn peak runs late September into October. Both peaks intersect with the **high-tide window** when shorebirds compress into accessible roosts and feeding zones.

- **Static source**: `references/hengsha-birds-data.md` §2
- **Dynamic source (v1.2.0+)**: `references/dynamic-sources.md` §3 for tide tables

### 2. Species Identification Aid

Given a user-supplied photo or textual description (size reference, plumage, bill, leg colour, behaviour, habitat, time of day), return candidate species with:

- Chinese name, scientific name, taxonomic family
- National protection class (China Class I / II / N/A) and IUCN Red List status
- Diagnostic features and confusion-matrix comparison
- Suggested habitat and seasonal window

Uncertain records are labelled **unconfirmed** with explicit follow-up criteria — never asserted.

### 3. Phenology Logging

Standardised record template with the following fields (also in `references/birds-schema.json`):

`record_id, date, time, location_type, coordinates_public (masked | shared-with-team), weather (temperature_c, wind, precipitation), tide (phase, height_m, data_source), species (scientific_name, common_name_zh, common_name_en, family, migratory_type, protection_national, iucn), abundance, behavior[], habitat, observer, confidence (confirmed | probable | unconfirmed), notes, data_sources[]`

Multi-year aggregation is supported via `scripts/export_xlsx.py` (5 sheets) and `scripts/multi_year_trend.py` (v1.3.0).

### 4. Note Generation

Produce multiple deliverable formats from the same phenology log:

- Markdown / HTML observation note
- Printable field-task card
- Public-account science-popular article (short paragraph visualisation, see `examples/04-公众号科普稿.md`)

### 5. Site & Route Planning

Five habitat zone classes mapped in `assets/hengsha-points-map.svg` (public, desensitised — no precise coordinates). Routes always combine electric / cycle access with walking observation segments and avoid restricted zones.

### 6. Ethics & Compliance

> This section is a **non-optional output backbone** of the Skill. Never disable or compress it.

Full text lives in `assets/ethics-codeposter.svg`. Six rules:

1. Keep distance; stop approach at first alert posture
2. No flash; no playback in breeding season; no low drones over flocks
3. No feeding, chasing, or collecting eggs, chicks, or mudflat life
4. Sensitive species coordinates must be desensitised before sharing
5. Compact team formation, quiet voice, defer to on-site signage
6. Comply with the **Wildlife Protection Law** and the **Wetland Protection Law** of the PRC and Shanghai/Chongming local regulations

---

## Workflow

```
[Requirements gathering]
    -> date / group size / experience / target species (opt) / output type
            |
            v
[Data verification]
    -> static calendar (references/hengsha-birds-data.md)
    -> dynamic data (references/dynamic-sources.md, v1.2.0+)
            |
            v
[Plan generation]
    -> seasonal calendar -> route -> tide-aware timing -> gear
            |
            v
[Field support]
    -> identification aid on user-supplied field notes
            |
            v
[Delivery]
    -> notes / field cards / science articles as needed
            |
            v
[Iteration]
    -> next-window targets and multi-year trend (v1.3.0+)
```

---

## Output Format

A complete Hengsha birding response delivers **seven** sections:

| § | Section | Content |
|---|---|---|
| ① | Trip overview | Date / location / target species / fitness level |
| ② | Species list & abundance | Migratory status + 5-class abundance |
| ③ | Route plan | Including transport mode (cycle / e-bike / slow-mobility) |
| ④ | Observation technique tips | ID and approach strategy for target species |
| ⑤ | Equipment & protection | Optics spec, field guide, weather protection |
| ⑥ | Birding code of conduct | Full text (Ethics section) |
| ⑦ | Field log template & follow-ups | Schema link and data return flow |

---

## Boundaries

- The Skill does **not** broker commercial guiding or accommodation. Use dedicated planning tools.
- Seasonal calendars are probabilistic, not guaranteed; wildlife follows inter-annual variation.
- Site access status and controlled-area boundaries **always defer to on-site signage**.
- Compliance with the **Wildlife Protection Law** and the **Wetland Protection Law** of the PRC, plus Shanghai / Chongming / Hengsha local regulations, is mandatory.
- Shanghai Ocean University narrative material in this Skill is for science popularisation only and does not represent the university's official stance. End-users must self-review before publication.

---

## Dynamic Data Acquisition (v1.2.0+)

> Full data-source protocol: `references/dynamic-sources.md`

| Dimension | Type | Document |
|---|---|---|
| Species list & abundance | Static (curated) | `references/hengsha-birds-data.md` §2 |
| Site / conduct / narrative | Static | `references/hengsha-birds-data.md` |
| 24-hour weather | Dynamic (web) | `references/dynamic-sources.md` §2 |
| Today's tide window | Dynamic (web) | `references/dynamic-sources.md` §3 |
| 7-day access control | Dynamic (web) | `references/dynamic-sources.md` §4 |
| Bird news / rare alerts | Dynamic (web) | `references/dynamic-sources.md` §5 |

**Anti-hallucination contract**

- The skill must declare whether dynamic data was retrieved or not on every delivery.
- Numerical values (temperature, tide height, wind speed) may be reported **only** when sourced from a live fetch.
- Rare or protected species must be marked desensitised in any public share.
- The seasonal calendar must always carry the "probabilistic reference" disclaimer.

---

## Tools & External Dependencies (v1.2.0+)

| Tool | Required | Purpose |
|---|---|---|
| `read` / `write` | yes | Reference reading + Markdown / HTML output |
| `web_search` / `web_fetch` | yes | Dynamic data acquisition (per protocol) |
| File IO | yes | Output paths the user provides |
| `ImageGen` (opt-in) | no | Sketch / watercolour / stylised illustrations; never realistic photo-style of identified species |
| `tencent-pptx` (opt-in) | no | Briefing decks for practice / training |
| `tencent-docs-sheetagent` (opt-in) | no | Direct Excel generation, alternative to `scripts/export_xlsx.py` |
| `tencent-survey` (opt-in) | no | Pre-trip survey or team feedback |

Multi-modal tools are invoked **only** on explicit user instruction.

---

## Version & Changes

| Version | Release | Highlight |
|---|---|---|
| **1.3.0** | 2026-09 | English mirror / multi-year trend analysis script / research collaboration templates / bird photo prompt catalog |
| 1.2.0 | 2026-09 | Dynamic data acquisition spec / species record schema / 4-example library / CSV & XLSX automation / tools & dependencies chapter |
| 1.1.0 | 2026-09 | Structured frontmatter / assets suite / README + CHANGELOG / SKILL.md layout overhaul |
| 1.0.0 | 2025 | Initial release: six core capabilities + reference data |

Full changelog: `CHANGELOG.md`.

---

## International Collaboration (v1.3.0)

This section supports university and citizen-science partnerships across the EAAF region.

### Multi-year trend analysis

`scripts/multi_year_trend.py` reads one or more `pheno-*.xlsx` files generated by `scripts/export_xlsx.py` and emits:

- Annual species accumulation curve
- Year-on-year record count histogram
- Top-10 species by observation frequency
- Confidence distribution per year (`confirmed` vs `probable` vs `unconfirmed`)
- Optional: First-arrival / last-departure dates for selected passage migrants

Output is Markdown by default; pass `--json` for machine-readable output.

### Data sharing protocol

Use `templates/university-research-agreement.md` and `templates/data-use-authorization.md` for any external data exchange. Defaults:

- **Ownership**: phenology data originator
- **Co-authorship**: any external publication citing Hengsha data must include the original recording team in acknowledgements or as co-authors
- **Coordinate precision**: external sharing must use `coordinates_public=masked` (no raw lat/lon)
- **Embargo**: rare-breeding sensitive sites have a default 24-month embargo
- **Citation**: cite the skill publication, e.g. `@user_a730098d/shanghai-ocean-university-hengsha-birdwatching v1.3.0`

### Visual asset prompt library

`references/birds-photo-catalog.json` carries stylised-illustration prompts for protected and charismatic species observed at Hengsha. Use with `ImageGen` (or equivalent) to illustrate field cards, posters, and science-popular articles. Prompts explicitly forbid realistic-photo style.

---

## References

### References (data)

- `references/hengsha-birds-data.md` — Seasonal species list, site types, tide strategy, code of conduct, narrative
- `references/dynamic-sources.md` — Dynamic data acquisition spec (weather / tide / access / bird news)
- `references/birds-schema.json` — Structured record schema (Draft 2020-12)
- `references/migration-curve.md` — Reference migration windows and curves for EAAF shorebirds at Hengsha
- `references/birds-photo-catalog.json` — Stylised-illustration prompt library for protected species

### Assets

- `assets/icon.svg` — Skill icon
- `assets/cover.svg` — SkillHub detail-page cover (1200×630)
- `assets/season-calendar-template.svg` — Seasonal calendar template
- `assets/hengsha-points-map.svg` — Site map (public, desensitised)
- `assets/ethics-codeposter.svg` — Code of conduct poster

### Examples, Templates, Scripts

- `examples/01-入门单日行.md` — Family visitor scenario
- `examples/02-进阶春季迁徙.md` — Field identification of a stint
- `examples/03-研学任务卡.md` — University social-practice flow
- `examples/04-公众号科普稿.md` — Public-account short paragraph layout
- `templates/observation-log.csv` — Phenology CSV template
- `templates/research-task-card.md` — Printable field-task card
- `templates/species-card-template.md` — New-species card template
- `templates/species-card-en.md` — English new-species card template
- `templates/university-research-agreement.md` — EAAF research collaboration template
- `templates/data-use-authorization.md` — Data use authorisation form
- `scripts/season_cal_gen.py` — Monthly seasonal calendar generator
- `scripts/export_xlsx.py` — CSV → multi-sheet phenology XLSX
- `scripts/species_card.py` — Single-record → new-species card renderer
- `scripts/multi_year_trend.py` — Multi-year XLSX → trend report

---

_Mirror document maintained alongside the zh-CN primary `SKILL.md`. Last update: 2026-09._
