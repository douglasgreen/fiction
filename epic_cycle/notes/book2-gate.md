# Book 2 wave gate — *The Burning of Ilium*

- **Gate:** Book 2 wave gate (plan §5), run after Pass 9 (*Hecuba*)
- **Date:** 2026-12-26
- **Checkpoint tag:** `book2-lock`
- **Bible version at lock:** v0.9
- **Sources in the wave:** P05 `the-fall-of-troy.md` (*Fall of Troy*, Tier 2), P06 `the-seven-plays-of-sophocles.md` (*Ajax*, Tier 3), P07 `the-seven-plays-of-sophocles.md` (*Philoctetes*, Tier 3), P08 `the-trojan-women.md` (*Trojan Women*, Tier 3), P09 `hecuba-and-other-plays.md` (*Hecuba*, Tier 3)

## Plan §5 checklist

- [x] **All wave passes are closed, cited, and committed.**
  - P05 (*Fall of Troy*) → `0859852`, pass note `notes/source-passes/P05-the-fall-of-troy.md` with closeout. 142 ledger rows (`FT01-01`–`FT14-14`).
  - P06 (*Ajax*) → `88a374f`, pass note `notes/source-passes/P06-ajax.md` with closeout. 49 ledger rows (`AJ-01`–`AJ-49`).
  - P07 (*Philoctetes*) → `3b372ff`, pass note `notes/source-passes/P07-philoctetes.md` with closeout. 54 ledger rows (`PH-01`–`PH-54`).
  - P08 (*Trojan Women*) → `9dbc670`, pass note `notes/source-passes/P08-trojan-women.md` with closeout. 59 ledger rows (`TW-01`–`TW-59`).
  - P09 (*Hecuba*) → `ec761ad`, pass note `notes/source-passes/P09-hecuba.md` with closeout. 48 ledger rows (`HE-01`–`HE-48`).
  - Every Book 2 ledger row has a Tier, Category, Citation, and Action; the five pass notes are present and committed.
- [x] **Every open contradiction affecting the wave is ruled and propagated; provisional rulings name the confirming pass.**
  - C-001–C-032 are all in status "Ruled"; no Book 2 contradiction remains open or provisional.
  - Book 2 rulings: C-001 (confirmed P05), C-002 (confirmed P05; P08/P09 evidence), C-013–C-021 (P05), C-022–C-023 (P06; C-014 confirmed), C-024–C-027 (P07), C-028–C-029 (P08), C-030–C-032 (P09).
  - Every C entry records a Ruling, Rationale / tie-breaker, Superseded entry, and Propagation list.
- [x] **Every clarification blocking the wave is resolved or explicitly deferred with a default.**
  - Book 2 clarifications resolved: Q-002 (C-020), Q-011, Q-012, Q-013, Q-014, Q-015, Q-016, Q-017 (completed for *Hecuba* in P09), Q-018 (default P11), Q-019.
  - Not blocking Book 2: Q-006 (deferred to P15; Aulis/Iphigenia/Tauris), Q-008 (deferred to P10; Acusilaus).
  - Gap G-004 (captive allocation and fates at the sack) is closed in P09 after the P05/P08/P09 cross-check.
- [x] **Every wave event has a timeline row with cause, impact, and `node_id`.**
  - 58 Book 2 timeline rows `T24.01`–`T50.05`; all seven columns (World Time, Subjective Time, Event, Characters & `node_id`, Source Basis, Cause, Long-Term Impact) are populated.
  - Every backticked `node_id` in the Master Timeline matches a DOT node. The only DOT nodes not used in timeline rows are `pylos`, `salamis`, and `thebe_placia`, which belong to the Book 1 *Iliad* source and are correctly connected in the graph (`pylos -> troy`, `salamis -> troy`, `achaean_camp -> thebe_placia`).
- [x] **Every named place has a gazetteer entry and appears in `02-story-map.dot`.**
  - DOT node set (37) equals the Node Gazetteer heading set (37) exactly.
  - Every DOT node has at least one incident edge (no isolated nodes). DOT renders: `dot -Tsvg 02-story-map.dot -o /tmp/epic_cycle-map.svg` exits 0.
  - Book 2 routes are recorded: `achaean_camp -> scyros`, `achaean_camp -> lemnos`, `troy -> tenedos`, `tenedos -> troy`, `troy -> capherides`, `troy -> thrace`; all durations "unstated" unless the source states one.
- [x] **Object custody, relationships, and faction control are consistent with the timeline.**
  - Objects table checked: Palladium (original/copy), Wooden Horse, Arms of Achilles, Philoctetes's bow, Aias's shield/sword/arms, Priam's treasure entrusted with Polydore, Penthesileia's battle-gear, etc. Custody chains match the timeline (e.g., Polydore's treasure: Priam → Polydore/Polymestor → kept by Polymestor → fate after his condemnation not stated, consistent with HE-03, HE-34, HE-42).
  - Relationships checked against C-001–C-032: Neoptolemus kills Priam and Eurypylus, takes Andromache, sacrifices Polyxena; Odysseus kills Astyanax and takes Hecuba; Antenor buries Polyxena at Troy; Hecuba is changed to a hound and then stone.
- [x] **Anchor POVs have canonical profiles, knowledge limits, and hard boundaries.**
  - Book 2 anchors: **Cassandra**, **Neoptolemus**, **Hecuba**.
  - Added explicit **Knowledge limits** bullets to Cassandra, Neoptolemus, and Hecuba (from P01–P09 evidence), and updated their **Hard boundaries** to their final Book 2 state.
  - Existing profiles retained with P01/P02/P05/P07/P08/P09 facts.
- [x] **Later-wave facts already encountered do not silently alter the lock; changes go through the drift log.**
  - Book 3 references in the Book 2 sources (e.g., Polymestor's prophecy of Clytemnestra, Cassandra's prophecies, Neoptolemus's route to the Molossi) are recorded with the source citations and routed to P11–P15 (Q-006, Q-018, G-005). The drift log records every change.
- [x] **Read the wave's entries in chronological order once, not source order.**
  - Master Timeline read in order from T24.01 (Penthesileia) through T50.05 (Achaean wall destroyed), using the C-029 ordering for the sack aftermath: T48.05 burning → T49.02 Polyxena → T47.01 Astyanax/Andromache → T48.06 captives → T49.03 Hecuba's transformation → T50.01–T50.05 departure/storm. No remaining gap row in the Book 2 span.
- [x] **Tag the checkpoint (`book2-lock`) with any provisional rulings listed.**
  - No provisional Book 2 rulings remain; all are ruled. The only cross-wave deferred item is Q-006 (Iphigenia/Iphianassa/Tauris), which belongs to Book 1/Book 3 and is deferred to P15 with a default.

## Repairs made during the gate

These are structural consistency fixes only; no canon fact was changed:

- Merged the duplicate Material Culture rows "Guest-gifts" and "Feasts, hospitality, and guest-gifts" into one row, preserving all citations and P09 *Hecuba* content.
- Merged the duplicate Material Culture rows "Armour, weapons, crafted objects" and "Armour, weapons, and crafted objects" into one row, preserving all citations.
- Removed two blank lines inside the Material Culture table that split it into separate tables.
- Fixed missing column separators in the citation cells of World Rules W-001, W-003, W-010, W-011, and W-012 (e.g., `TW-54 HE-06` → `TW-54; HE-06`), the malformed `PH-26,; PH-45`, and a duplicated phrase in the "Thracians of Rhesus" faction row.
- Fixed two missing spaces before a table separator in timeline rows T31.01 and T32.01.
- Updated stale "deferred / remains open" wording in the profiles of Cassandra, Neoptolemus, and Hecuba to the final Book 2 state.

## Provisional rulings carried out of Book 2

- None in the Book 2 lock. Q-006 remains deferred to P15 (not a Book 2 item).
