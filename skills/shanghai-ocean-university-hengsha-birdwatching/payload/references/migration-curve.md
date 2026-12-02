# Hengsha / Yangtze Estuary Multi-Year Migration Reference (v1.4.0)

> Reference material used by `scripts/multi_year_trend.py` and the SKILL monthly calendar.
> **This §2.1 table is the single source of truth for median DOY** — the trend script parses it at runtime.
> Rows are matched by the scientific name in parentheses; synonyms are normalised by the script.
> Most curves are probabilistic; readers should treat them as typical windows, not bounds.

---

## 1. Why a Multi-Year Curve

Single-year observation at Hengsha is a sample of an **EAAF flyway process** whose year-to-year variation includes:

- Breeding success upstream / at Arctic breeding grounds
- Stop-over ecology at Yellow Sea tidalflats
- Local weather and wind regime during migration windows
- Tide and reclamation management
- Disturbance events (e.g. construction, predator spillovers)

Aggregating three or more years materially reduces noise around shoulder dates.

---

## 2. Reference Curves by Functional Group

### 2.1 Shorebirds (passage peak + wintering)

| Species | Spring peak (median DOY) | Autumn peak (median DOY) | Winter presence |
|---|---|---|---|
| Bar-tailed Godwit (Limosa lapponica) | 105 (mid-Apr) | 280 (early Oct) | scarce |
| Great Knot (Calidris tenuirostris) | 108 | 275 | none |
| Red Knot (Calidris canutus) | 110 | 270 | rare |
| Curlew Sandpiper (Calidris ferruginea) | 130 (early-May) | 260 (mid-Sep) | none |
| Red-necked Stint (Calidris ruficollis) | 115 | 280 | partial |
| Sanderling (Calidris alba) | 116 | 270 | partial |
| Terek Sandpiper (Xenus cinereus) | 120 | 268 | none |
| Sharp-tailed Sandpiper (Calidris acuminata) | none (rare spring) | 260 (mid-Sep dominant) | none |
| Black-tailed Godwit (Limosa limosa) | 100 | 278 | partial |
| Pied Avocet (Recurvirostra avosetta) | 100 | 280 | present |
| Black-winged Stilt (Himantopus himantopus) | 105 | 275 | present |
| Common Ringed Plover (Charadrius hiaticula) | 105 | 285 | partial |
| Spoon-billed Sandpiper (Calidris pygmaea) | 115 | 265 | none (rare passage) |
| Siberian Sand Plover (Anarhynchus mongolus) | 112 | 270 | none |
| Greater Sand Plover (Anarhynchus leschenaultii) | 116 | 272 | none |

### 2.2 Terns

| Species | Spring peak | Autumn peak |
|---|---|---|
| Little Tern (Sternula albifrons) | 110-130 | 250-275 |
| Common Tern (Sterna hirundo) | 115-135 | 245-270 |
| Whiskered Tern (Chlidonias hybrida) | breeds (May-Aug resident) | disperses 250-270 |

### 2.3 Herons

| Species | Spring peak | Autumn peak | Winter |
|---|---|---|---|
| Great Egret (Ardea alba) | 105 | 290 | present |
| Intermediate Egret (Ardea intermedia) | 110 | 290 | present (small) |
| Little Egret (Egretta garzetta) | resident | resident | resident |
| Grey Heron (Ardea cinerea) | 100 | 295 | present |
| Chinese Pond Heron (Ardeola bacchus) | breeds (May-Aug) | disperses | none |

### 2.4 Waterfowl (winter dependent)

| Species | First arrivals | Peak | Departures |
|---|---|---|---|
| Tundra Bean Goose (Anser serrirostris) | late Oct (DOY 295) | Dec (DOY 335) | late Feb (DOY 55) |
| Northern Pintail (Anas acuta) | mid-Sep (DOY 260) | Nov-Feb | mid-Mar (DOY 75) |
| Falcated Duck (Mareca falcata) | late Oct | Dec-Jan | late Feb |
| Common Pochard (Aythya ferina) | early Nov | Dec-Feb | early Mar |
| Tufted Duck (Aythya fuligula) | mid-Nov | Dec-Feb | early Mar |

### 2.5 Reed and Bush Birds (passage)

| Species | Spring | Autumn | Winter |
|---|---|---|---|
| Reed Parrotbill (Paradoxornis heudei) | resident | resident | resident |
| Chinese Penduline Tit (Remiz consobrinus) | scarce | Oct peak | partial |
| Daurian Redstart (Phoenicurus auroreus) | Mar-Apr passage | Oct peak | present |
| Yellow-billed Grosbeak (Eophona migratoria) | Apr-May passage | Sep-Oct | none |
| Yellow Wagtail (Motacilla flava) | mid-Apr (DOY 110) | mid-Sep (DOY 260) | none |
| Grey-streaked Flycatcher (Muscicapa griseisticta) | early-May (DOY 125) | early-Sep (DOY 250) | none |

---

## 3. Working With Year-to-Year Variation

For year-of-arrival / first-of-season (FOS) analysis:

- The empirical **window** typically spans ±7 to ±14 days around the median DOY
- Larger outliers (>21 days) are usually tied to:
  - Cyclonic or stable high-pressure systems at the source
  - Stop-over freeze at Yellow Sea tidalflats
  - Local water-management changes at Hengsha

For year-of-departure / last-of-season (LOS) analysis:

- Wider tails than FOS (up to ±21 days)
- Confounded by local waterbird hunting pressure on Styan's / Falcated at neighbouring provinces
- Observed via site-level abundance falling below `2-5` for two consecutive surveys

---

## 4. Confidence Levels Per Record

Trend reports should assign confidence based on `data.confidence` field of each row:

| Confidence | Counts toward | Notes |
|---|---|---|
| `confirmed` | Yes | Sight ID confirmed by reviewer + photo or audio |
| `probable` | Yes, with marker | Sight ID likely but missing photo/audio |
| `unconfirmed` | Excluded from trend, logged as `unconfirmed_noisy` | Will skew stats if included |

`scripts/multi_year_trend.py` **defaults to excluding** `unconfirmed` records; pass `--include-unconfirmed` to include them.
The excluded count is reported in §4 of the generated report, and a year with `confirmed_rate` < 0.4 is flagged for review.

---

## 5. Output Diagnostics

`scripts/multi_year_trend.py` emits a Markdown report with these diagnostics per year:

- `records_total`, `species_total`, `confirmed_rate`
- `top10_species` (sorted by descending frequency)
- `first_arrival_spring_doy` (earliest DOY in the spring window, DOY ≤ 180) and `last_departure_autumn_doy`
  (latest DOY in the autumn window, DOY > 180) for the focus species of §2.1. Spring and autumn are computed
  **separately**, so a species' two passages are never collapsed into a single extreme;
  cells with no data render as `-`.
- `outlier_flag` if FOS deviates from DOY median by > 21 days — requires manual review

For each diagnostic, a low `confirmed_rate` (<0.4) signals that year may need re-survey before publishing.

---

_Reference document maintained alongside `references/hengsha-birds-data.md`. DOY = day-of-year (Jan-01 = 1)._
