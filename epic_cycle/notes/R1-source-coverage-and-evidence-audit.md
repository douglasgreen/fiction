# R1 — Source coverage and evidence audit

- **Plan:** `epic_cycle/01-story-bible-plan.md` §6, R1 — Source coverage and evidence audit
- **Date:** 2026-12-28
- **Bible version:** v0.19 (R1)
- **Result:** Complete; repairs applied, no canonical plot outcome changed, no `C`/`Q`/`G` register entry added or removed.

## 1. Source coverage

All 14 converted Markdown files in `epic_cycle/markdown/` appear in the Story Bible Source Inventory and have a corresponding pass record. No in-scope work is missing a pass record.

| Source file | Work(s) in scope | Pass record(s) | Excluded / reference-only contents |
| :--- | :--- | :--- | :--- |
| `hesiod-homeric-hymns-and-homerica.md` | *Cypria*, *Aethiopis*, *Little Iliad*, *Sack of Ilium*, *Returns*, *Telegony* | P01 | All other Hesiodic works/fragments, *Hymns*, *Epigrams*, *Homerica*, *Contest of Homer and Hesiod*, Theban-cycle fragments, editorial matter and endnotes |
| `the-iliad.md` | *Iliad* I–XXIV | P02 | Editorial contents only |
| `the-tragedies-of-euripides-volume-i.md` | *Iphigenia in Aulis*; *Orestes*; Buckley's *Hecuba* and *Iphigenia in Tauris* as Tier 4 witnesses | P03, P14, P16c, P16d | *Phoenician Virgins*, *Medea*, *Hippolytus*, *Alcestis*, *Bacchae*, *Heraclidae*, editorial matter |
| `the-rhesus-of-euripides.md` | *Rhesus* | P04 | Introduction and notes |
| `the-fall-of-troy.md` | *Fall of Troy* I–XIV | P05 | Front matter, introduction and contents |
| `the-seven-plays-of-sophocles.md` | *Ajax*; *Philoctetes*; *Electra* | P06, P07, P12 | *Antigone*, *King Oedipus*, *Oedipus at Colonos*, *Trachinian Maidens*, preface/notes |
| `the-trojan-women.md` | *Trojan Women* | P08 | Introductory note and notes |
| `hecuba-and-other-plays.md` | *Hecuba*; Wodhull's *Rhesus* and *Trojan Captives* as Tier 4 witnesses | P09, P16a, P16b | *Hercules Distracted*, *Children of Hercules*, *Cyclops*, *Helen*, *Andromache*, introduction and front matter |
| `the-odyssey.md` | *Odyssey* I–XXIV | P10 | Prefaces, contents and footnotes |
| `the-house-of-atreus.md` | *Agamemnon*, *The Libation-Bearers*, *The Furies* | P11 | Title matter and introductory note |
| `the-electra-of-euripides.md` | *Electra* | P13 | Introduction and notes |
| `the-iphigenia-in-tauris.md` | *Iphigenia in Tauris* | P15 | Preface and notes |
| `two-tragedies-of-seneca.md` | *The Daughters of Troy* as Tier 5 reference only | P17 | *Medea*, introduction and front matter |
| `the-aeneid.md` | *Aeneid* I–XII as Tier 5 reference only | P18 | All books remain reference only |

**Repair:** The Story Bible's Out-of-Cycle list now explicitly names the omitted Hesiodic works and fragments, *Catalogues/Eoiae*, *Epigrams of Homer*, *Contest of Homer and Hesiod*, and endnotes, and states that all Books I–XII of the *Aeneid* are reference only.

## 2. Canonical evidence completeness

- `01-story-bible.md` contains **1,310 canonical Source Ledger rows**, every one with all six fields populated: ID, claim, Tier, Category, Citation, and Ruling/Action.
- All Source Ledger citations include numeric line locators, and all cite lines within the current source file lengths.
- All 1,310 rows match their pass-note rows in P01–P15.
- The registers remain **45 `C` rulings, 24 `Q` clarifications, and 8 `G` gaps**.
- Every row in Characters (277), Objects and Custody (57), Factions and Institutions (30), Material Culture and Communication (33), World Rules (13), and Master Timeline (182) now contains a source citation.
- All 50 Node Gazetteer entries contain source citations.
- Every referenced Source Ledger ID exists; no unknown `C`, `Q`, `G`, or `W` IDs remain.

## 3. Orphan claims and evidence repairs

| Finding | Evidence | Repair |
| :--- | :--- | :--- |
| Three canonical table rows lacked any source citation | Eumaeus; Brygi; Funeral games and prizes | Added `OD14-01`, `OD15-08`, `OD21-09`, `OD22-04`, `OD22-06` (Eumaeus); `TEL-05` (Brygi); `FT04-05–FT04-08` (Funeral games and prizes) |
| Four malformed or nonexistent citation references | `FT05-10`; `FT11-06`; `IL23-05RH-24`; `IL02-09RH-34` | Corrected to `FT05-09`; `FT11-05`; `IL23-05, RH-24`; `IL02-09, RH-34` |
| Nonexistent `FT13-14` used for Electra the Pleiad | 10 occurrences in the Story Bible and 5 in P11/P12/P13 pass notes | Corrected to existing row `FT13-11` |
| Two quote spans fell outside their cited line ranges | RH-14 quote at lines 853–854; AJ-41 "named of the shield" at line 2672 | Extended citations: RH-14 to `798–837, 853–854`; AJ-41 to `2668–2672` |
| Four quotations omitted source words | IA-62 omitted `[we]`; TW-57 omitted "shine"; IT01-12 omitted the line's opening; IT01-30 omitted "I charge thee, say / So much." | Quoted the source text exactly |
| One profile bullet was filed under the wrong character | P13 Iphigenia evidence appeared under `### Electra` | Moved under `### Iphigeneia` |
| P12 prose-argument details were treated as verse evidence | `EL01-02` claimed every point was checked against verse; "Phanoteus, another Phocian prince and friend of Aegisthus" and "Strophius received Orestes in Phocis" appear only in the editorial argument at line 5888, and leaked into the Phanoteus row, minor figures, Style Sheet, Orestes/Old Man notes, and Q-020 | Corrected `EL01-02` and the P12 pass note; removed the argument-only claims from canon; Q-020 now uses the verse's actual evidence (Old Man's rescue at lines 5904–5909; Phocis at line 7651) and P11's `AG01-14` for Strophius |
| Stale post-P15 and post-P05 wording | Electra profile still said "with P15 to check"; C-002 rationale still said "Provisional pending … P05" | Updated to the completed P15 and P05 confirmations |

P06 (`AJ-02`) and P07 (`PH-02`) also record their plays' editorial arguments, but each is explicitly marked "Note only" and is corroborated by verse ledger rows; no argument-only fact from those summaries is used as canon. Their status is left as note-only.

## 4. Reference-only material

- P17/P18 material is quarantined in the Source Ledger's two Tier 5 sections (`S17-01`–`S17-11`, `A18-01`–`A18-16`).
- Found two reference-only naming notes and the P17/P18 duration additions outside the quarantine register, in the canonical Style Sheet. The naming notes were moved into the P17/P18 quarantine sections; the duration text was removed from the Style Sheet because it is already recorded in `S17-11` and `A18-16`.
- The Pallas alias line in P18 was corrected from lines 8628–8630 (which mention Evander's "son" generically) to the actual occurrence at lines 8622–8623.
- No Aeneid or Seneca event, character, object, place, timeline entry, or world rule appears in the canonical registers. The remaining mentions in the Story Bible are bibliographic, process records, or pass/quarantine references.

## 5. Validation commands and results

```text
$ dot -Tsvg epic_cycle/02-story-map.dot -o /tmp/epic_cycle-map.svg
exit 0

$ git diff --check
exit 0
```

Python audit after repairs:

```text
canonical_ledger_rows 1310
all_6_fields True
line_ranges_checked 1526 out_of_bounds 0
C_Q_G 45 24 8
unknown_source_ids {}
Characters rows 277 missing_citations []
Objects rows 57 missing_citations []
Factions rows 30 missing_citations []
Material Culture rows 33 missing_citations []
World Rules rows 13 missing_citations []
Timeline rows 182 missing_citations []
nodes 50 nodes_without_source []
DOT nodes 50, directed edges 88
```

## 6. Carried to R2

- `W16c-03` (Buckley's editorial footnote noting Homer's Dymas vs the play's Cisseus as Hecuba's father) remains flagged for R2's contradiction sweep and is not a source-coverage defect.
- R1 made no changes to ruled outcomes, `C`/`Q`/`G` counts, timeline events, or graph structure.
