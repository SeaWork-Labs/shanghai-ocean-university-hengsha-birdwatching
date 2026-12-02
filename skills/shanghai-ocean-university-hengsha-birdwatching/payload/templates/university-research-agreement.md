# EAAF Yangtze Estuary Research Collaboration Agreement (Template)

> Use for any external data exchange involving phenology records collected under the Hengsha skill. Filling placeholders (`{{...}}`) yields a printable A4 contract.

---

## 1. Parties

| Party | Name | Affiliation | Role |
|---|---|---|---|
| A (Originating) | {{Shanghai Ocean University ecology team}} | {{shou.edu.cn}} | Data owner |
| B (Recipient) | {{Recipient institution / PI}} | {{}} | External user |

## 2. Scope of Collaboration

- Field sites covered: Hengsha tidalflat, Xinzhou artificial wetland, Hongxing / Chuangjian creek, town woodland, fishing port
- Time window covered: {{YYYY-MM-DD to YYYY-MM-DD}}
- Data scope: phenology CSV exports produced by `scripts/export_xlsx.py`; trends produced by `scripts/multi_year_trend.py`; references listed in §2
- Geographic precision: **masked public-only** by default (no raw coordinates shared)

## 3. Mutual Responsibilities

### Party A (Originating)
- Provide data in agreed format (CSV / XLSX / Markdown report)
- Document species ID confidence and observer attribution
- Issue a written **data use authorisation** per `templates/data-use-authorization.md`
- Pre-review any external publication that cites these data

### Party B (Recipient)
- Use data only for the agreed purpose
- Apply desensitisation before any secondary sharing
- Acknowledge data originators in publications and presentations
- Notify Party A of any significant findings for joint response

## 4. Intellectual Property & Authorship

- Originating observers retain data ownership
- Any publication citing the data must include the originating team in **acknowledgements or as co-authors**, decided by contribution magnitude:
  - Threshold for co-authorship: {{5% | 10%}} of records used in the analysis
  - Threshold for acknowledgement: any use
- The skill `shanghai-ocean-university-hengsha-birdwatching v{{1.4.0}}` should be cited as the data source

## 5. Sensitive Site Embargo

- Rare / protected breeding sites (e.g. Spoon-billed Sandpiper habitat patches) carry a **24-month embargo** by default from the date of internal publication
- The originating team may extend this window site-by-site
- All recipient materials must respect embargo boundaries

## 6. Compliance

Both parties agree to comply with:

- **Wildlife Protection Law** of the People's Republic of China
- **Wetland Protection Law** of the People's Republic of China
- Shanghai / Chongming / Hengsha local regulations
- The EAAF MOU framework (referenced if applicable)
- The **Birding Code of Conduct** (`assets/ethics-codeposter.svg`)

## 7. Duration & Termination

- Default duration: 24 months from signing, renewable
- Either party may terminate with 30-day written notice; data embargo survives termination

## 8. Limitation of Liability

The skill is provided "as is". Data is treated as best-effort scholarly output; the originating team is not liable for downstream interpretations.

## 9. Personal Data & Cross-border Transfer

- Observer personal data (name, team, contact) is shared only to the extent needed for attribution; recipients shall not publish contact details.
- Where the recipient is located outside the PRC, the parties shall complete the applicable cross-border transfer mechanism under PIPL Art. 38 before any personal data is transferred, and shall exchange a completed `templates/data-use-authorization.md`.
- Species-location data is treated as sensitive and stays masked by default regardless of the recipient's jurisdiction.

## 10. Governing Law & Dispute Resolution

- Governing law: the laws of the People's Republic of China.
- Disputes are resolved through friendly negotiation first; failing that, by the competent court at the originating party's domicile.

## 11. Signatures

| Signatory | Name | Signature | Date |
|---|---|---|---|
| Party A representative | {{}} | _____________ | __________ |
| Party B representative | {{}} | _____________ | __________ |

---

_Reference to the data source skill: `@user_a730098d/shanghai-ocean-university-hengsha-birdwatching v1.4.0`. Distribute as CC-BY-4.0 unless otherwise noted._
