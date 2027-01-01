# R5 — Third-person omniscient narration and source-matched content level

- **Plan:** Charter amendment under `01-story-bible-plan.md` §6 R5 (update the source of truth first, then propagate).
- **Date:** 2027-01-01
- **Result:** Complete. The project charter now locks **third-person omniscient** narration instead of third-person limited with one POV character per chapter, and locks a **source-matched content and description level** instead of restricting graphic torture/sexual violence. Propagated to the charter, Story Bible, story-bible plan, chapter outline, and map comment. No plot canon, C/Q/G register count, timeline row, map node, or map edge changed.

## 1. Narration change

- **Charter:** `00-project-charter.md` § Form and Voice and § Constraints and Non-Negotiables now lock third-person omniscient, past tense. The narrator may enter any character's mind, move freely among places and scenes within a chapter, and stage divine scenes directly, including on Olympus. The named Book 1–3 anchors (Achilles/Helen/Briseis; Cassandra/Neoptolemus/Hecuba; Odysseus/Penelope/Orestes) remain principal through-lines for bookkeeping only, not exclusive POVs.
- **Reliability:** The narrator is reliable and omniscient; characters keep limited knowledge and may be mistaken, so dramatic irony is permitted.
- **Story Bible:** § Form and Voice updated; § Continuity Watchlist Locked Decisions and the R4 crosswalk rows 3 and 12 updated; Style Sheet updated. The former Tier 0 ban on direct divine scenes (World Rules W-001, Q-014) is removed; divine action may be staged directly as the sources present it.
- **Story-bible plan:** References to anchor POVs and POV knowledge are updated to narrative anchors and character knowledge; the wave gate adds a content-level check.
- **Chapter outline:** Added § Narration and Content Level (all books); replaced all 90 `POV character` card fields with `Narrative focus`; renamed the overview tables' `POV` column to `Narrative focus`; replaced all 6 `POV mediation` fields with `Staging note` permissions; rewrote all 53 chapter `Divine mediation` fields (plus the three book-level audits) so no scene is barred from Olympus or from a character's non-perception; removed the POV-only restrictions from route notes, beat descriptions, and book audits; renamed the information-plan "Limited POVs" sections to omniscient narration; renamed "Offstage / non-POV movements" headings to "Additional cited movements" and marked those routes as stageable directly.

## 2. Content and description level

The charter's new § Content and Description Level and the Story Bible's identical § Content and Description Level (locked) now specify:

- **Violence:** direct, sustained, and graphic on the page — a hard R / TV-MA level matching the *Iliad*, *Odyssey*, and Epic Cycle: anatomical battle wounds and named deaths, desecration of Hector's corpse, human sacrifice (Polyxena; the twelve Trojan youths), the sack's atrocities (Astyanax, Priam, the assault on Cassandra), the suitors' slaughter, the hanging of the twelve maids, and Melanthius's mutilation. No moving canonical violence into consequence-only aftermath or summary.
- **Sex:** non-explicit and euphemistic in the ancient epic manner ("going to bed", "mingling in love"), with grounded, physical, emotionally raw intimacy for Hector/Andromache and Odysseus/Penelope; no pornographic or anatomically explicit description.
- **Sexual violence and coercion:** confronted directly, including the war-prize system, concubinage, Cassandra's assault, and the captives' vulnerability; never eroticized or presented as titillation.
- **Rating benchmark:** hard R / TV-MA for extreme violence and sexual assault; sex itself non-explicit. The prose model is modern grimdark fantasy (Martin / Abercrombie) rather than sanitized myth.

The old forbidden-element wording ("No gratuitous or graphic torture or sexual violence; war, captivity, rape, and murder are shown through consequence and aftermath, never titillation.") was removed from the charter, Story Bible watchlist, crosswalk, and outline guardrails. The outline's Book 3 Ch. 25 sanitization was removed: the suitors' killing, the maids' hanging with twitching feet, and Melanthius's mutilation are now specified as direct and graphic. Book 2 Ch. 24 now names Aias the Lesser's sexual assault on Cassandra directly.

## 3. Superseded historical notes

`notes/source-passes/P00-project-charter.md`, the source-pass charter checks, `notes/R2-contradiction-and-clarification-sweep.md`, `notes/R4-charter-watchlist-and-read-through.md`, and `notes/book2-gate.md` remain as records of the state when they were written; their pre-2027-01-01 "anchor POV" / "third-person limited" wording is superseded by this amendment and is not live canon. P00, P07 (Q-014), and R2 now carry explicit supersession pointers to this note. The live rules are `00-project-charter.md`, `01-story-bible.md` (Form and Voice, Content and Description Level, World Rules, Continuity Watchlist), and `03-chapter-outline.md` (Narration and Content Level).

## 4. Validation

- `cd epic_cycle && dot -Tsvg 02-story-map.dot -o /tmp/epic_cycle-map.svg` — exit 0; 50 nodes / 95 directed edges unchanged.
- `git diff --check` — exit 0.
- Story Bible structural checks: 46 C / 24 Q / 8 G unchanged; 240 Character rows, 56 Objects rows, 181 Master Timeline rows unchanged; 50 gazetteer headings = 50 DOT nodes; all tables have consistent column counts.
- Outline checks: 90 chapter cards, 90 `Narrative focus` fields, 0 `POV character` fields; 3 overview tables with 30 rows each; no remaining live "third-person limited", "one POV per chapter", "no omniscient god-POV", "no graphic violence", or consequence-only content limit in the charter, Story Bible, story-bible plan, or chapter outline.
