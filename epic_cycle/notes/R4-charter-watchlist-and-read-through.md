# R4 — Charter, watchlist, and read-through

- **Plan:** `epic_cycle/01-story-bible-plan.md` §6, R4 — Charter, watchlist, and read-through
- **Date:** 2026-12-28
- **Bible version:** **v1.0** (frozen)
- **Result:** Complete. All 17 constraints in `00-project-charter.md` § Constraints and Non-Negotiables are represented in the Continuity Watchlist. The Story Bible was read through in story order and the last local/global conflicts and citation errors were repaired. No `C`, `Q`, or `G` register entry was added, removed, or changed: **46 C / 24 Q / 8 G**, with no Open `Q` entry. The story map is unchanged at **50 nodes / 89 directed edges**. The Story Bible is frozen as **v1.0**.

## 1. Charter-to-watchlist verification

**Charter source:** `epic_cycle/00-project-charter.md` § Constraints and Non-Negotiables — 7 Locked decisions, 6 Forbidden elements / content limits, and 4 Format / toolchain requirements = **17 bullets**.

**Result:** Every bullet is present in `epic_cycle/01-story-bible.md` § Continuity Watchlist (line 4085 onward), in the same sense and wording as the charter. R4 added an explicit anchor-POV list under Locked Decisions and a 17-row **Charter Coverage Crosswalk (R4)** at line 4114 so each charter bullet has a named watchlist location.

| Charter group | Bullets | Watchlist location | Result |
| :--- | :---: | :--- | :--- |
| Locked decisions | 7 | `### Locked Decisions` (three-novel cycle order; strict chronological chapter order; third-person limited/past/one POV per chapter with anchor POVs; scale; fixed outcomes and recorded contradictions; out-of-cycle plays and *Aeneid* reference only; converted Markdown and untouched original HTML) | Covered |
| Forbidden elements / content limits | 6 | Historical / Literary forbidden; Revisionist forbidden; Speculative forbidden; Graph integrity; Project-specific forbidden (non-cyclic plays; *Aeneid*-only events; gratuitous or graphic torture/sexual violence) | Covered |
| Format / toolchain requirements | 4 | `### Format / Toolchain Requirements` (Markdown canon and chapter paths; Pandoc/Graphviz; every chapter movement traverses `02-story-map.dot`; charter changes logged and propagated) | Covered |

**Anchor POVs confirmed in the watchlist:** Book 1 (*The War for Troy*) — Achilles, Helen, Briseis; Book 2 (*The Burning of Ilium*) — Cassandra, Neoptolemus, Hecuba; Book 3 (*The Returns*) — Odysseus, Penelope, Orestes.

## 2. Story-order read-through

The read-through covered `01-story-bible.md` in document order through every story-bearing section: Source Ledger and registers, Characters (240 table rows and 35 detailed profiles plus divine actors), Node Gazetteer (50 places), Story Map, Objects and Custody (56 objects), Factions and Institutions, Material Culture and Communication, World Rules, Master Timeline (181 rows), Continuity Watchlist, Style Sheet, Drift Log, and Pass Log. Repeated facts were compared across sections and against the exact source-ledger IDs. A stray blank line that split the Drift Log table between the P18 and R1 rows was also removed.

### 2.1 Findings repaired

| # | Finding | Evidence | Repair |
| :---: | :--- | :--- | :--- |
| 1 | **Duplicate same figure under two spellings: Leontes / Leonteus.** The Character table had two rows for the same Lapith leader, each repeating the Iliad and Returns facts. | *Iliad* II, line 218–278 (`IL02-09`: Leonteus leads forty ships with Polypoetes) and XII, lines 1158–1162 (`IL12-03`: Polypoetes and Leonteus defend the gate); *Fall of Troy* VII `FT07-07` and XII `FT12-06`; *Returns* Fr. 1 `RET-05` (Leontes goes by land to Colophon with Calchas and Polypoetes). | Merged into one row, **Leontes (Leonteus in the *Iliad*)** (line 2462), containing both Iliad facts, the *Fall of Troy* service (`FT07-07`, `FT12-06`), and the *Returns* journey (`RET-05`). The duplicate row was deleted. `Polypoetes (Achaean leader)` now says “with Leontes”; T23.17's character cell uses **Leontes**; the Style Sheet records the alias. Character rows: 241 → **240**. |
| 2 | **Unsupported comparison: "Megapenthes son of Proetus in the Iliad."** No Megapenthes appears in `the-iliad.md`, and no project source names a Megapenthes son of Proetus. | The only Megapenthes in the 14 converted sources is *Odyssey* IV, line 339 (`OD04-01`): Menelaus's son by a bondwoman, brother of Hermione. | Removed the clause from the Megapenthes Character row (line 2622), the Source Ledger `OD24-12` same-name note, and `notes/source-passes/P10-the-odyssey.md`. |
| 3 | **Unsupported comparison: "Thoas son of Andron in the Iliad notes."** No source contains “Andron”; the Iliad's other Thoas is Thoas of Lemnos, in whose city Hera finds Sleep. | *Iliad* XIV, line 1344 (`IL14-02`, lines 1330–1362): “Lemnos, the city of noble Thoas”; *Iliad* II/IV/XV (`IL02-09`, `IL04-06`, `IL15-03`): Thoas son of Andraemon. | Replaced with **Thoas of Lemnos** (`IL14-02`) in the Thoas, King of Tauris Character row (line 2401), his detailed profile (line 2934), the Style Sheet (line 4208), the Source Ledger `OD14-07`/`OD24-12` notes, and P10/P15 pass notes. |
| 4 | **Alexandrus mis-cited:** “shoots at Aias and is stunned by a stone” cited `FT03-11`, which is Achilles's laying-out. | The event is *Fall of Troy* III, lines 2525–2543, ledger `FT03-09` (“Paris shot at Aias; Aias threw a stone that crashed through Paris's crested helm”). | Corrected the citation to `FT03-09` in the Alexandrus Character row (line 2408). |
| 5 | **Deiphobus mis-cited and wrong wounder:** said “wounded in the hand by Menelaus (`IL13-06`)”; `IL13-06` is Helenus wounded in the hand by Menelaus. | *Iliad* XIII, line 1268 (`IL13-04`): Meriones strikes Deiphobus in the arm and Polites carries him out; line 1296 (`IL13-07`): Paris says Deiphobus and Helenus were both wounded in the hand. | Corrected to **wounded in the arm by Meriones (`IL13-04`)**, with Paris's later report of the hand wound (`IL13-07`), at line 2415. |
| 6 | **Ganymedes mis-cited:** “Zeus gave Tros horses in payment” cited `IL05-04` (Diomedes's kills). | *Iliad* V, line 534 (within `IL05-05`, lines 524–544): “great Jove gave to Tros in payment for his son Ganymede.” | Corrected to `IL05-05` at line 2421. |
| 7 | **Meges mis-cited:** the death of his son Polymnius cited `FT02-06`. | *Fall of Troy* II, `FT02-05` (lines 1626–1716): “Phereus killed Polymnius son of Meges.” `FT02-06` has Nestor killing Meneclus. | Corrected to `FT02-05` at line 2496. |
| 8 | **Sthenelus mis-cited:** “kills Abas” cited `FT10-02`. | *Fall of Troy* XI, `FT11-01` (lines 7996–8113): “Sthenelus killed Abas.” | Corrected to `FT11-01` at line 2540. |
| 9 | **Eurypylus son of Euaemon mis-cited:** “kills Hellus” cited `FT10-02`. | *Fall of Troy* XI, `FT11-01`: “the Greek Eurypylus killed Hellus.” | Corrected to `FT11-01` at line 2451. |
| 10 | **Euryalus mis-cited:** “kills foes at the sack (`FT10-02`, `FT11-01`)”; `FT10-02` has no Euryalus, and the named kill is Meles. | *Fall of Troy* XI, `FT11-01`: “Euryalus killed Meles.” | Corrected to “kills Meles at the sack (`FT11-01`)” at line 2541. |
| 11 | **Neoptolemus's taking of Andromache cited only `FT13-05`.** `FT13-05` narrates Andromache dragged into bondage but does not identify the taker; the allocation is `FT14-01`. | *Fall of Troy* XIII `FT13-05` (lines 9488–9531); XIV `FT14-01` (lines 9848–9887): “Andromache had fallen to Achilles's son.” | Character row and detailed profile now cite `FT13-05; allotted to him FT14-01` (lines 2390, 2758). |
| 12 | **Book 3 year labels were internally ambiguous:** T58.01–T58.04 said “year 10 after Troy,” while T58.05–T58.08 said “eighth year after the murder” and T59 said “eighth year after Troy; same day as T58.08.” Read literally, “year 10 after Troy” would conflict with T59. | *Odyssey* III, line 305 (`OD03-07`): Agamemnon is murdered on return; Orestes avenges him in the eighth year; Menelaus returns the same day. *Odyssey* IV, line 355: Menelaus wandered nearly eight years. *Odyssey* uses the twentieth year after Odysseus left Ithaca (`OD24-13`); the war lasted ten years. | Relabeled T58.01–T58.04 as **“year 10 after departure; immediately after Troy's fall”** (lines 4042–4045); T58.05–T58.08 as **“year 18 after departure; eighth year after the murder”** (lines 4054–4057); T59 as **“year 18 after departure; eighth year after Troy; same day as T58.08”** (line 4058); T58.09–T58.12 as **“year 18 after departure onward”** (lines 4059–4062). The Master Timeline introduction now states “tenth year of the war (year 10 after departure, immediately after Troy's fall)” and lists the Odyssey frame as `T60.10, T60.09, T60.11–T60.20`. |
| 13 | **T43.01 omitted Agenor** from Neoptolemus's kills even though the same row's character cell and `FT13-04` include him. | *Fall of Troy* XIII `FT13-04`: Neoptolemus killed Pammon, Polites, Antiphonus, and Agenor, then Priam. | Added Agenor to the event text at line 4017. |
| 14 | **Duplicated live text in three gazetteer nodes:** `lyrnessus` (“Achilles's raid and spoils.” repeated), `capherides` (“Storm and death of Locrian Aias (RET-07).” repeated), and `egypt` (trailing “before his final return to Sparta (RET-04, RET-10).” repeated). | Direct text comparison of `## Node Gazetteer` (lines 3073–3736). | Removed the duplicated fragments at lines 3268, 3357, and 3409. |
| 15 | **`troy` access seemed to contradict itself:** “the Trojans are shut inside at the end of Book XXI (IL21-07); Priam orders the gates opened for the returning army (IL21-07).” | *Iliad* XXI `IL21-07`: Priam orders the gates open for the returning army; the Trojans crowd into the city; Apollo lures Achilles away. | Rewrote as a single sequence: “at the end of Book XXI Priam orders the gates opened for the returning army and the Trojans crowd into the city (`IL21-07`)” (line 3162). |
| 16 | **`athens` gazetteer described Athena's commands to Brauron inaccurately:** “appeals are made to Brauron.” | *Iphigenia in Tauris* `IT01-58` (lines 2615–2620): Athena tells Iphigenia she shall be Key-bearer of Artemis at Brauron; under `C-045` this is an immortal cult office, not mortality. | Rewrote to “assigns Iphigenia as Key-bearer at Brauron” (line 3113). |
| 17 | **Unmarked Tier 2 variants in `mount_ida` Access and Divine factions:** Aias's pyre (`FT05-09`) and Oenone's home/pyre (`FT10-05`) appeared as ordinary events; Athena's blinding of Laocoon appeared in the Factions row without its ruling. | `C-014` rules the *Fall of Troy* V pyre/barrow a Tier 2 variant, keeping the simple coffin burial; `C-016` rules the Oenone pyre a Tier 2 variant; `C-017` rules the *Sack of Ilium* Laocoon account canonical over the blinding. | Added the `C-014`, `C-016`, and `C-017` variant labels in `mount_ida` (line 3085) and Divine factions (line 3820). |
| 18 | **Burning-city references cited `FT13-11` / `FT13-12` instead of `FT13-10`.** `FT13-11` is Aethra/Laodice/Electra the Pleiad and `FT13-12` is the Argives' continued wrath; the fireglow seen from Ida, Tenedos, and Thracian Samos is in `FT13-10`. | *Fall of Troy* XIII, lines 9675–9767 (`FT13-10`), specifically lines 9735–9737: “far as Ida's mountain-crests, / And sea-girt Tenedos, and Thracian Samos.” | Corrected `troy` Sight and Light, `mount_ida` Sight, and timeline T48.05's source basis to `FT13-10` (lines 3156, 3159, 3079, 4025). |
| 19 | **`S17-02` quarantine comparison cited `FT13-11` for Neoptolemus killing Priam**; Priam's killing is `FT13-04`. | *Fall of Troy* XIII `FT13-04`, lines 9446–9486; `FT13-11` is the Aethra/Laodice/Electra episode. | Corrected the comparison to `FT13-04` (line 1470). |
| 20 | **Factions `House of Priam` kill list omitted Agenor** while the Source Ledger and T43.01 include him. | *Fall of Troy* XIII `FT13-04`. | Added Agenor to the kill list (line 3821). |
| 21 | **Asclepius wording:** the Character row said Asclepius “is called 'Phoebus' child'” at `Philoctetes` line 11441; the verse actually calls the physicians “sons of Phoebus' child.” | `PH-44`, *Philoctetes*, lines 11441–11442: “our physicians, sons of Phoebus' child.” | Reworded to “the physicians are called 'sons of Phoebus' child' (i.e., sons of Asclepius; line 11441)” (line 2432). |
| 22 | **Apparent conflict over Achilles's body and the Hellespont barrow:** the Achilles profile said only “His body is taken by Thetis to the White Island,” while the Objects table records the bones buried in the golden vase in the Hellespont barrow. | `AET-09` (Thetis catches Achilles from the pyre and takes him to the White Island); `C-019` rules that *Fall of Troy* III's cremation and Hellespont barrow are the funeral of the mortal remains/memorial, not a substitute for `AET-09`; *Odyssey* XXIV `OD24-02` records the bones in a golden vase and the Hellespont tomb. | Aligned the Achilles Hard Boundary wording to `C-019` explicitly (line 2709): Thetis transports him to the White Island, while the Hellespont cremation and barrow are the funeral of his mortal remains/memorial (Tier 2). No custody or ruling changed. |
| 23 | **Two stale/duplicated gazetteer phrases:** `tauris` said “P15 now adds `tauris` as a route node”; Style Sheet said “Later passes will confirm or rule” after P07. | Factual state after P15/P16–R4. | Changed to “P15 added `tauris` as a route node” (line 3332) and “Later passes confirmed these forms.” (line 4206). |

### 2.2 Reviewed and retained (no conflict)

- **Fixed deaths and fates:** Achilles (Paris and Apollo, `AET-07`), Patroclus (Hector, `IL16-12`), Hector (Achilles, `IL22-05`), Priam (Neoptolemus at Zeus Herceius's altar, `C-002` / `FT13-04`), Astyanax (Odysseus, hurled from the wall, `C-001`), Polyxena (after the burning at Achilles's tomb, `C-028`), Aias (throat wound, `C-023`), Agamemnon (Clytemnestra's blows with Aegisthus's plot, `C-035`), Cassandra (Clytemnestra, `OD11-07` / `AG01-27`), Clytemnestra and Aegisthus (Orestes, `C-036`), Rhesus (Diomedes, `C-012`), Protesilaus (Hector, `C-021`), Memnon (Achilles; immortalized by Eos, `C-018`), Thersites (Achilles, `C-027`), Hecuba (hound then stone across the Hellespont, `C-030`), Odysseus (Telegonus, `TEL-07`; buried on Aeaea, `Q-007`), Iphigeneia (immortal, `C-045`).
- **Book 3 parallel strands:** Agamemnon's return and murder (`T58.01–T58.04`), Odysseus's wanderings (`T60.01–T60.08`), Orestes's eighth-year vengeance and Menelaus's same-day return (`T58.05–T58.08`, `T59`), Furies and Athenian trial (`T58.09–T58.12`), post-trial Tauris (`T58.13–T58.14`), the Ithaca frame in year 20 (`T60.10`, `T60.09`, `T60.11–T60.20`), and the *Telegony* (`T61–T67`). The year labels were corrected as finding 12 above.
- **Source maps:** 50 DOT nodes equal the 50 Node Gazetteer headings; every backticked timeline node and every object-holder node is valid; all 50 nodes are in one connected component; no isolated node exists. The only map change in the final revision sequence remains R3's `aulis -> tauris` edge.
- **Reference quarantine:** `S17-01`–`S17-11` (Seneca's *Daughters of Troy*) and `A18-01`–`A18-16` (Virgil's *Aeneid*) appear only in the Tier 5 quarantine register; no canonical entry cites them. P17 and P18 added no node or edge.
- **Question register:** all 24 `Q-###` entries are `Resolved`. The four source-undecidable defaults reported in R2 remain: Q-001 (authorship attributions), Q-004 (why Chryseis was at Hypoplacian Thebes), Q-020 (Orestes's exact route, durations, and age), Q-022 (Clytemnestra's two dreams). No new `Q` entry was raised by the R4 read-through.

## 3. Validation commands and results

Run from `/home/dsg/github/fiction` unless noted:

```text
$ cd epic_cycle && dot -Tsvg 02-story-map.dot -o /tmp/epic_cycle-map.svg
dot exit=0

$ git diff --check
git diff --check exit=0
```

Structural audit after R4:

```text
working_version v1.0
last_updated 2026-12-28 (R4; v1.0)
final_revision R4 complete (2026-12-28); frozen as Story Bible v1.0. Subsequent changes follow plan §6 R5.
canonical_ledger_rows 1310 all_6_fields True unknown_source_ids []
pass_note_row_diffs 0
registers_C_Q_G 46 24 8
characters_rows 240 objects_rows 56 timeline_rows 181
C_entries 46 non_ruled []
Q_entries 24 open []
DOT_nodes 50 DOT_edges 89
all_edges_have_label_mode_time True
all_edge_endpoints_are_nodes True
graph_components 1 component_sizes [50] isolated_nodes []
gazetteer_nodes 50 gazetteer_equals_DOT True
timeline_ids_unique True timeline_bad_node_ids []
aulis_to_tauris True
object_holder_bad_node_ids []
table_column_mismatches 0
charter_crosswalk_rows 17
markdown_source_files 14
live_Andron_or_Proetus_comparison 0
```

Additional checks:
- **Charter coverage:** 17 charter bullets = 17 rows in the Story Bible's R4 Charter Coverage Crosswalk; all map to a watchlist section.
- **Tables:** every Markdown table has a consistent column count.
- **Pass-note parity:** all 1,310 canonical ledger rows have six fields; the first five fields match the corresponding pass-note rows exactly; no unknown source ID appears in the bible.
- **Reference-only isolation:** no `S17` or `A18` row is cited in a canonical section outside the quarantine register and R4/P-history notes.

## 4. Freeze

`epic_cycle/01-story-bible.md` is frozen as **Story Bible v1.0** on 2026-12-28. Further canon changes follow plan §6 R5: record the change and propagation in the Drift Log, update the source of truth first, and propagate to the timeline, map, watchlist, outline, and affected chapters. The 46 `C` rulings, 24 `Q` clarifications, 8 `G` gaps, 240 Character rows, 56 Objects rows, 181 Master Timeline rows, 50 map nodes, and 89 directed edges above are the v1.0 state.

## 5. Files changed

- `epic_cycle/01-story-bible.md` — R4 read-through repairs (Character rows, Leontes/Leonteus merge, timeline year labels and T43.01, Node Gazetteer duplicates and variant/citation fixes, Factions and Style Sheet fixes, explicit anchor-POV list, 17-row charter crosswalk), version `v1.0`, `Final revision` status, Drift Log and Pass Log.
- `epic_cycle/02-story-map.dot` — R4 audit comment recording that the final read-through changed no node or edge (50 nodes / 89 edges); no graph change.
- `epic_cycle/notes/source-passes/P10-the-odyssey.md` — removed the unsupported Thoas son of Andron and Megapenthes son of Proetus comparisons, in parity with the Source Ledger.
- `epic_cycle/notes/source-passes/P15-iphigenia-in-tauris.md` — replaced “Thoas son of Andron in the Iliad notes” with Thoas of Lemnos (`IL14-02`).
- `epic_cycle/notes/R4-charter-watchlist-and-read-through.md` (this file).
