# Species Observation Card — Hengsha (EN) / 新种图鉴卡（英文版）

> English variant of `templates/species-card-template.md`. Render with:
> `python scripts/species_card.py --record <csv> --output-dir ./cards -t templates/species-card-en.md`
> Output: `./cards/<year>/<date>_<species_zh>.md` (file name uses the zh name by default)

---

## Basic Information

| Field | Value |
|---|---|
| Common name (zh) | {{common_zh}} |
| Common name (en) | {{common_en}} |
| Scientific name | {{scientific_name}} |
| Family / genus | {{family}} {{genus}} |
| Migratory type | {{Resident / Summer visitor / Winter visitor / Passage}} |

## Protection Status

| Authority | Class |
|---|---|
| China national key protected species | {{I / II / 三有 / none}} |
| IUCN Red List | {{LC / NT / VU / EN / CR}} |
| CITES | {{Appendix I / II / III / none}} |

## This Observation

| Field | Value |
|---|---|
| Date | {{YYYY-MM-DD}} |
| Time | {{HH:MM}} |
| Site class | {{east-tidalflat / xinzhou-wetland / creek-hongxing / creek-chuangjian / town-woodland / fishing-port}} |
| Abundance class | {{1 / 2-5 / 6-20 / 21-100 / 100+}} |
| Behaviour | {{feeding / roosting / flying / preening / nesting / calling}} |
| Habitat | {{intertidal-mudflat / shallow-pond / reed-bed / woodland / farmland / creek / open-water / harbor}} |
| Observer | {{Name}} |
| Team | {{Team}} |
| Confidence | {{confirmed / probable / unconfirmed}} |

## Diagnostic Features

- Size reference: {{pigeon-sized / crow-sized / duck-sized}}
- Plumage: {{}}
- Bill: {{}}
- Legs: {{}}
- Behaviour signature: {{}}

## Confusion Species

| Species | Diagnostic difference |
|---|---|
| {{A}} | {{}} |
| {{B}} | {{}} |

## Seasonal Window at Hengsha

- Year-round: {{}}
- Peak: {{}}

## Habits

- Diet: {{}}
- Gregariousness: {{}}
- Vocalisations: {{}}

## Notes / Next Step

- Is sensitive desensitisation required? {{yes / no}}
- Next revisit window: _____
- Sources: `references/hengsha-birds-data.md`, `references/birds-schema.json`
