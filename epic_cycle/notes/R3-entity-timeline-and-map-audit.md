# R3 — Entity, timeline, and map audit

- **Plan:** `epic_cycle/01-story-bible-plan.md` §6, R3 — Entity, timeline, and map audit
- **Date:** 2026-12-28
- **Bible version:** v0.21 (R3)
- **Result:** Complete. Same-name Character entries were split and canonical spellings normalized; all 181 Master Timeline rows were read from first to last, with ordering, cause/consequence, node, and Book 3 strand repairs; the story map was rendered and audited (50 nodes / 89 directed edges, with the missing `aulis -> tauris` edge added); and object sizes, weights, limits, and custody were checked. No `C`, `Q`, or `G` register entry was added, removed, or changed: **46 C / 24 Q / 8 G**.

## 1. Entity and alias normalization

**Scope checked:** 236 Character rows before R3 → **241** after the splits, plus the Style Sheet alias and same-name notes.

| Finding | Evidence | Repair |
| :--- | :--- | :--- |
| The **Admetus** row merged three distinct or unconnected referents: (1) father of Eumelus; (2) Admetus son of Augeias, who wounds Meges; (3) Admetus killed by Philoctetes. | *Iliad* II, line 262 (`IL02-09`) names Eumelus son of Admetus and Alcestis; *Little Iliad* Fr. 12 (`LIL-23`, markdown lines 2386–2392) names Admetus son of Augeias as wounding Meges and, separately, Admetus killed by Philoctetes. The source does not identify the last two or either with Eumelus's father. | Split into three Character rows: **Admetus (father of Eumelus)**, **Admetus (son of Augeias)**, and **Admetus (killed by Philoctetes)**. The Style Sheet now lists the three rows separately. |
| The **Lycomedes** row merged three distinct or unconnected referents: (1) the Achaean son of Creon; (2) the sack warrior wounded in the wrist by Agenor; (3) the king of Scyros, father of Deidameia and foster-father of Neoptolemus. | *Iliad* IX, line 874 (`IL09-01`), XII line 1180 (`IL12-05`), XVII line 1656 (`IL17-05`), and XIX line 1852 (`IL19-05`) name Lycomedes son of Creon; *Little Iliad* Fr. 12 (`LIL-23`) names a Lycomedes wounded by Agenor; *Cypria* Fr. 1 (`CYP-24`) names the king of Scyros, and *Fall of Troy* VII (`FT07-05`) and *Philoctetes* line 9956 (`PH-14`) identify the Scyros king as Deidameia's father and Neoptolemus's foster-father. The source does not identify these figures across works. The old row also cited `IL13-08` for fighting beside Aias son of Oileus; that statement is in `IL12-05` (*Iliad* XII, line 1180), not `IL13-08`. | Split into three Character rows: **Lycomedes (son of Creon, Iliad)** (with the citation corrected to `IL09-01`, `IL12-05`, `IL17-05`, `IL19-05`), **Lycomedes (sack warrior)**, and **Lycomedes (king of Scyros)**. Timeline T13 and T35.02 name the Scyros king; T46.01 names the sack warrior. |
| The **Agenor** row merged the *Iliad*'s Agenor son of Antenor with the sack warrior who wounds Lycomedes. | *Iliad* IV, line 478 (`IL04-06`) and XXI, lines 2028–2038 (`IL21-07`) identify Agenor son of Antenor; *Little Iliad* Fr. 12 (`LIL-23`) names an Agenor who wounds Lycomedes and is butchered by Neoptolemus. The source does not identify them. | Split into **Agenor (son of Antenor)** and **Agenor (sack warrior)**. The Style Sheet note now says they are kept as two rows. |
| The builder is displayed as **Epeus**, while P01/Little Iliad and *Fall of Troy* call him **Epeius** and *Trojan Women* calls him **Epeios**. | P01 `LIL-12`; *Iliad* XXIII, lines 2206–2210 (`IL23-08`) calls the boxer Epeus son of Panopeus without mentioning the Horse; *Fall of Troy* IV (`FT04-05`, lines 3304–3555) explicitly calls Epeius son of Panopeus "the man who framed the Horse" and has him box Acamas; *Trojan Women* lines 139–143 (`TW-03`) calls him Epeios. *Fall of Troy* identifies the builder and the boxer, so one canonical figure is retained with aliases, not split. | Renamed the live row **Epeius (Epeus)**; updated the Style Sheet to map *Epeius* (P01 / *Fall of Troy*), *Epeus* (*Iliad* boxer), and *Epeios* (*Trojan Women*). Updated live prose in the Euryalus row and T23.28 to the canonical **Epeius**. |
| The **Iphigeneia** row displayed the alias first (`Iphigenia (Iphigeneia)`) although the Style Sheet and profile heading use P01's canonical **Iphigeneia**. | Style Sheet spelling rule; profile heading `### Iphigeneia`; P03/P11/P15 print *Iphigenia* as an alias. | Row display changed to **Iphigeneia (Iphigenia)**; `Iphigenia` remains an explicit alias and play-title spelling. |
| **Chiron** (P02) was used in live prose alongside P01's canonical **Cheiron** without an alias entry. | `CYP-05` and T03 use **Cheiron**; `IL04-04`, `IL11-08`, and `IL16-14` use the *Iliad*'s **Chiron**. | Added the alias note **Cheiron** (P01; P02 prints *Chiron*). Updated live Peleus row, Pelian-spear object row, Material Culture "Medicine and healing", and W-006 to **Cheiron**; Source Ledger source names are retained. |
| P09 alias note still called *Tyndarus* Helen's "human father" without the C-005 qualification. | C-005 rules Helen's mother Nemesis and father Zeus (`CYP-43`); R2 clarified Tyndareus as mortal/foster father. | Reworded the P09 alias note to say Tyndareus is Helen's mortal/foster father in the play's genealogy, with C-005's Zeus/Nemesis parentage canonical. |

**Checked and retained:** **Eurypylus** (two rows), **Aias** (two rows), **Polypoetes** (two rows), **Thoas** (two rows), **Polymestor** (two rows), **Polydorus / Polydore** (two rows), **Polydora** (two rows), **Acamas** (two rows), and the explicit same-name notes for **Xanthus**, **Idaeus**, **Pisander**, **Laodice**, **Antiphus**, **Astynous**, **Orestes**, **Phoenix**, **Eetion**, **Nestor**, **Leonteus**, **Asius**, **Dymas**, **Megapenthes**, **Tisiphone**, and **Electra the Pleiad** remain distinct or explicitly cross-referenced.

## 2. Master Timeline read-through

**Scope checked:** all 182 rows before R3, read in file order from T01 to T67; **181** rows remain after removing the duplicate T56 row.

| # | Finding | Evidence | Repair |
| :--- | :--- | :--- | :--- |
| 1 | **T24.04 buried Thersites before T25.01 killed him.** T24.04 said the Greeks "bury Podarces apart and Thersites in a separate pit"; T25.01 was the later row in which Achilles kills Thersites. | *Fall of Troy* I, lines 1109–1189 (`FT01-11`) kills Thersites; lines 1191–1258 (`FT01-12`) buries him. | Moved **T24.04** immediately after **T25.01** (and before T25.02). T24.04's cause now reads "Penthesileia's and Thersites's deaths" and its character cell includes Podarces and Thersites. |
| 2 | **The Returns sequence was out of order and Aias died twice.** T50.02–T50.04 (storm, death of Aias, Nauplius's false beacon) stood before the T51–T55 quarrel, departures, Calchas, and Achilles's ghost; T56 then repeated "Storm at the rocks called Capherides; end of Locrian Aias." T50.05 still said "proceeds to the Returns (T51–T59)." | *Returns* Fr. 1 (line 2418): quarrel between Agamemnon and Menelaus (T51), then Diomedes/Nestor (T52), Menelaus to Egypt (T53), Calchas and companions to Colophon (T54), Achilles's ghost (T55), storm at Capherides and the end of Locrian Aias (`RET-07`), then Neoptolemus overland (T57). T50.03 already cited `RET-07`; T56 added no unique fact. | Reordered the Returns rows as **T51, T50.01, T52, T53, T54, T55, T50.02, T50.03, T50.04, T50.05, T57**. Removed duplicate **T56**. Updated T50.05's impact to point to T57 and T58–T59. |
| 3 | **T21 still marked Hypoplacian Thebes "off-map"** although `thebe_placia` is a live DOT node and the row has a source for the place. | `CYP-38`, `CYP-39`, `Q-004`; the existing `achaean_camp -> thebe_placia` edge (`IL01-15`, `IL06-08`). | Replaced `off-map: Hypoplacian Thebes` with the node id `thebe_placia` in T21's character/place cell. |
| 4 | **T52 said "no node stated" and omitted Idomeneus**, although the same row names Nestor reaching Pylos, Diomedes reaching Argos, and Idomeneus reaching Crete. | *Returns* Fr. 1; *Odyssey* III, lines 285–289 (`OD03-03`–`OD03-04`); DOT edges `troy -> pylos`, `troy -> argos`, `troy -> crete`. | T52 now lists **Diomedes, Nestor, Idomeneus** and nodes `` `pylos`, `argos`, `crete` ``; impact changed from "two heroes" to "Diomedes, Nestor, and Idomeneus." |
| 5 | **T60.03 listed `ithaca`** although nothing in the Cyclops episode occurs at or sights Ithaca; the first sighting is T60.04 ("sighted only"). | *Odyssey* IX, lines 815–891 (`OD09-05`–`OD09-10`); *Odyssey* X, line 901 for the sighting. | Removed `ithaca` from T60.03's node cell; T60.04 retains `` `ithaca` (sighted only) ``. |
| 6 | **Book 3 strands were blocked out of chronological order.** T60.01–T60.09 (including Calypso's release in the eighth year) stood before T58.01–T58.14 and T59; yet T58.01 (Agamemnon's return and murder) is year 10 after Troy, while T60.09's release is in the twentieth year. | *Odyssey* III, line 305 (`OD03-07`): Aegisthus rules seven years after the murder and in the eighth year Orestes returns from Athens and kills him, and Menelaus comes home the same day. *Odyssey* V, line 681 (`OD05-01`): seven years with Calypso, release in the eighth. *Odyssey* II, line 203 and XXIV, line 2209: the twentieth year after departure. *Iphigenia in Tauris*, lines 1628–1673 (`IT01-35`–`IT01-36`): trial at Athens before the Tauris journey. | Reordered the Book 3 rows to: **T58.01–T58.04** (Agamemnon, year 10); **T60.01–T60.08** (Odysseus's first wanderings through arrival at Ogygia); **T58.05–T58.08** (Orestes's return and vengeance, eighth year after the murder); **T59** (Menelaus's homecoming on the same day as T58.08); **T58.09–T58.12** (Furies, Delphi, Athens trial); **T58.13–T58.14** (Tauris after the trial, timing unstated); **T60.10** (Athena's council; Zeus sends Hermes), **T60.09** (Calypso's release in year 20), and **T60.11–T60.20** (the Odyssey frame in year 20); **T61–T67** (*Telegony*). World Time cells now name the Argos, Menelaus, and Ithaca strands and the synchronization year. |

The Master Timeline intro now states the Book 3 synchronization explicitly. Cause/consequence, travel gaps, and parallel strands were checked for all 181 rows; no remaining row places an effect before its cause, and no travel duration was invented. Where the sources give no duration, the DOT `time` attribute remains `unstated`.

## 3. Story Map audit

**Command run (from `epic_cycle/`):**

```text
$ dot -Tsvg 02-story-map.dot -o /tmp/epic_cycle-map.svg
exit 0
```

**Result:** **50 nodes / 89 directed edges**. The 50 DOT nodes are one connected component; no node is isolated. All 50 Node Gazetteer headings match the DOT node ids exactly. Every timeline backticked node id exists in the DOT, and every object holder node id that is named exists in the DOT.

| Check | Result / repair |
| :--- | :--- |
| **Missing required route edge** | **Added `aulis -> tauris`** (`mode="divine"`, `time="unstated"`). Timeline T15.13 is at `aulis`; T15.14 is at `tauris`, where Artemis transports Iphigeneia and makes her immortal (`CYP-28`, *Cypria* Fr. 1 line 2278; `IT01-01`–`IT01-04`, lines 56–109). The prior graph had no edge carrying Iphigeneia from Aulis to Tauris; it only had `scyros -> aulis` with a label mentioning the transport, and `delphi`/`athens` routes added in P15. The new edge label also records the stag substitution and C-045/Q-006 resolution. `scyros -> aulis` now describes only the second muster. Gazetteer entries `aulis` and `tauris` name the route. |
| **Gazetteer / DOT parity** | 50 headings = 50 DOT nodes; exact set equality. `node_id (template)` excluded as a template. |
| **Connected / isolated nodes** | 1 component of 50 nodes; isolated nodes `[]`. Nodes with no incoming edge (`aphidna`, `chalkis`, `olympus`, `salamis`) and no outgoing edge (`capherides`, `colophon`, `lyrnessus`, `molossi`, `pedasus`, `thebe_placia`, `white_island`) are intentionally source endpoints/starting points and are connected. |
| **Timeline node consistency** | All 181 timeline rows have unique event IDs; all backticked timeline node ids are valid DOT nodes after the T21 and T60.03 fixes. T52's Pylos, Argos, and Crete now match existing edges `troy -> pylos`, `troy -> argos`, `troy -> crete`. |
| **Route intermediates — checked and retained** | `troy -> argos` and `troy -> pylos` include their source-stated sea course text (via Tenedos, Lesbos, Euboea, Geraestus) in the labels; Tenedos and Lesbos are passing landmarks, not staged landings, so no extra intermediate nodes are required. `troy -> maronea -> molossi` (T57) has both legs. `athens -> mycenae -> delphi -> athens` covers the Oresteia and Odyssey Argos movements; `athens -> delphi` and `tauris -> athens` cover the post-trial P15 expansion. T58.13's "sails from Argolis" is recorded in the `delphi -> tauris` label and gazetteer; there is no `argos -> tauris` shortcut (the oracle at Delphi is the stated intermediate), matching the P15 non-edge decision. `sparta -> troy` remains the dashed, gray **SUPERSEDED for chronology (C-004)** edge, not a live route. |
| **Stale map count** | Story Map live section updated from 88 to 89 edges, "Current state (R3)", C-001–C-046; DOT comments record the R3 addition and retain earlier pass counts as historical. |

## 4. Object sizes, weights, limits, and custody

**Scope checked:** all **56** rows in Objects and Custody. The object-table rule is that "Current holder" is the last holder established in canon; where the source stops, the row says so.

| Finding | Evidence | Repair |
| :--- | :--- | :--- |
| **Pelian spear** was left with Achilles and its post-*Iliad* custody omitted. *Fall of Troy* V lays it among Achilles's arms (FT05-01); the captives award the arms to Odysseus (FT05-05); Odysseus gives them to Neoptolemus (FT07-07); Neoptolemus wields the Pelian spear to kill Eurypylus (FT08-04). | `IL16-14`, `IL19-09`; `FT05-01`, `FT05-05`, `FT07-07`, `FT08-04`. | Current holder changed to **Neoptolemus (`achaean_camp`), with the arms awarded through Odysseus**; custody chain extended through the award and FT08-04. Size/limit note remains: long and heavy, none other of the Achaeans could wield it in the *Iliad*; Neoptolemus's later use is recorded as the *Fall of Troy* development, not a contradiction. |
| **Arms of Achilles (second set)** described the Pelian spear as if it were part of the Hephaestus-made second set. | `FT05-01` includes the Pelian spear in the display; `IL18-06`–`IL18-07` describe the second set as armour and shield made by Hephaestus. | Clarified that *Fall of Troy* V additionally lays the Pelian spear among the arms, with a cross-reference to the separate Pelian-spear row. |
| **Boar's-tooth helmet** listed Meriones as current holder even though the last established custody is Meriones lending it to Odysseus for the night raid, with no return stated. | *Iliad* X, line 978 (`IL10-02`): Meriones sets the helmet on Ulysses's head; the chain has no later transfer back. | Current holder changed to **Odysseus (`achaean_camp`)**, wearing it on the night raid; Meriones remains the owner; return not stated. |
| **Aeolus's bag of winds** said "Lost with the winds" while its own history said "later custody not stated." | *Odyssey* X, lines 899–903 (`OD10-01`–`OD10-02`): Aeolus gives the bag to Odysseus; the crew opens it and the winds blow the fleet back; the bag itself is not mentioned again. | Current holder changed to **Odysseus's ship at `aeolus` when the crew opens it; later custody not stated**; removed the unsupported "lost with the winds" statement. |
| **Philoctetes's bow and arrows** showed `achaean_camp` although the last canonical use is at Troy, when Philoctetes kills Alexandrus. | `FT09-07`, `FT10-04`, `LIL-07`–`LIL-08`; T33.04 at `troy`. | Current holder changed to **Philoctetes (`troy` after the canonical return; on `lemnos` in Sophocles's play)**. |
| Several object holder cells named places in prose rather than node ids (`Troy`, `Elis`, `Mycenae`, Thracian Chersonesus). | Object holder/node column convention; DOT node keys. | Normalized to code-font node ids (`troy`, `elis`, `mycenae`, `thrace`) for the Golden vine, both Palladia, Image of Athena, Wooden horse, Mixing bowl, Helen's treasures, Priam's treasure, and Cassandra's wreath. |

**Size/weight/limit against routes:**

- **Pelian spear** — long and heavy; carried and wielded by Achilles, then part of the arms transfer to Neoptolemus by ship from Scyros and the award at `achaean_camp`; no transport limit.
- **Wooden horse** — large enough to hold the best men; built in three days (`FT12-04`), placed before Troy and dragged inside on rollers by the Trojans, breaking part of the wall (`FT12-07`). Its action remains within `troy`; no node move is required.
- **Priam's ransom** — loaded on a mule-waggon (`IL24-05`); Priam travels `troy -> achaean_camp` by chariot and returns (`IL24-05`–`IL24-09`; DOT edges T23.29–T23.31), so the load and vehicle agree.
- **Nestor's cup** — heavy enough that only Nestor lifts it easily when full (`IL11-10`); it is brought from Pylos to Troy by Nestor's ships (`pylos -> troy`), no contradiction.
- **Helen's treasures** — "very great treasures" (`CYP-12`); carried by ship `sparta -> sidon -> troy` in the C-004 sequence; fits.
- **Image of Artemis** — only Iphigenia may touch it; she carries it in the pretended purification and it is taken aboard the fifty-oared ship from `tauris` toward `athens` (`IT01-46`–`IT01-57`); the route and custody match.
- **Bed of Odysseus** — immovable without divine help (XXIII, line 2145); it remains at `ithaca` and has no route.
- **Golden cup of Dardanus and Priam** — deep and wide, large enough to be a marvel; it remains at `troy` through Priam's feast (`FT02-02`), with no travel demand.
- **Shield of Achilles / Shield of Aias / Arms of Aias / Arms of Memnon, Troilus, Cycnus** — wearable or carried battle gear; their holders and burial or prize locations are consistent with the map nodes (`achaean_camp`, `troy`) and no route requires a size exception.

## 5. Validation commands and results

```text
$ cd epic_cycle && dot -Tsvg 02-story-map.dot -o /tmp/epic_cycle-map.svg
dot exit=0
```

Python audit after repairs:

```text
working_version v0.21
last_updated 2026-12-28 (R3)
canonical_ledger_rows 1310 all_6_fields True unknown_source_ids []
pass_note_row_diffs 0
registers_C_Q_G 46 24 8
characters_rows 241 objects_rows 56 timeline_rows 181
DOT_nodes 50 DOT_edges 89
all_edges_have_label_mode_time True
all_edge_endpoints_are_nodes True
graph_components 1 component_sizes [50] isolated_nodes []
gazetteer_nodes 50 gazetteer_equals_DOT True
timeline_ids_unique True timeline_bad_node_ids []
aulis_to_tauris True
object_holder_bad_node_ids []
dot exit=0
git diff --check exit=0
```

## 6. Files changed

- `epic_cycle/01-story-bible.md` — R3 entity splits and spelling normalization; Style Sheet updates; Master Timeline repairs and Book 3 interleaving; object-custody and node-id fixes; Story Map count; Drift Log and Pass Log; version `v0.21`.
- `epic_cycle/02-story-map.dot` — added `aulis -> tauris`; adjusted `scyros -> aulis` label; R3 audit comment.
- `epic_cycle/notes/R3-entity-timeline-and-map-audit.md` (this file).
