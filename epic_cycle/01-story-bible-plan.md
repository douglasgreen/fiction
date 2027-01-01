# Story Bible Build and Revision Plan

**Purpose:** Build `01-story-bible.md` and its graph companion `02-story-map.dot` from the converted sources one source work at a time, resolving contradictions as each new source meets the canon already on record.

**Scope:** All in-scope Trojan Cycle material listed in `00-project-charter.md`, including accepted dramatic expansions. Non-cyclic plays, introduced commentary, Seneca's *Daughters of Troy*, and the *Aeneid* are handled as witnesses or reference only.

**Definition of done:** Every in-scope source is accounted for; every canonical entry has a source citation or an explicit `Invented` label; no contradiction remains open or has two live versions; the timeline, object custody, character profiles, and graph agree; and the whole bible has passed one chronological read-through before Step 3 begins.

---

## 1. Operating Rules

1. **One source work per pass.** Do not open or extract from a second source work during an active pass. Omnibus files may be revisited later for a different play, but each work gets its own pass.
2. **Read first, extract second.** Read the assigned work or section once for its whole arc, then reread it for ledger entries. Do not extract from memory.
3. **No decisions from unread sources.** If a conflict with a source not yet visited is suspected, log it as "watch in Pass N" rather than ruling on it.
4. **One live truth per fact.** A contradiction is resolved once, recorded once, and propagated everywhere. Old wording is marked superseded, never left as a competing live entry.
5. **Separate canon from working notes.** Raw extracts, quotations, and discarded readings stay in `notes/source-passes/`. Only reviewed entries enter `01-story-bible.md`.
6. **Never invent while extracting.** Source silence goes into the gap list. Inventions are made deliberately later and labelled `Invented (Gap)` or `Invented (Locked)`.
7. **Guard scope at every pass.** Read only the in-scope work or section. Introductions and notes may explain a variant or allusion, but they are not canon evidence.

### Source tiers and precedence

When sources disagree, the higher tier wins. Reference material never settles a canon question.

| Tier | Sources | Authority |
| :--- | :--- | :--- |
| **0. Charter** | `00-project-charter.md` | Fixed sequence, outcomes, narrative anchors, ending promise, content level, and forbidden elements outrank all plot detail. |
| **1. Cycle spine and Homeric core** | Epic Cycle fragments (*Cypria*, *Aethiopis*, *Little Iliad*, *Sack of Ilium*, *Returns*, *Telegony*); *Iliad*; *Odyssey* | Fix the cycle's sequence, outcomes, major deaths, and divine actions. Where the *Iliad* or *Odyssey* directly narrates an event, that epic is the primary witness for its span; elsewhere the fragments govern. |
| **2. Designated core narratives** | *Fall of Troy* for Book 2; *Oresteia* for the Book 3 Argos strand | Primary continuous narrative where the cycle spine is silent, provided they do not contradict Tier 0 or Tier 1. |
| **3. Accepted dramatic expansions** | *Iphigenia in Aulis*, *Rhesus*, *Ajax*, *Philoctetes*, *Trojan Women*, *Hecuba*, Sophocles' *Electra*, Euripides' *Electra*, *Orestes*, *Iphigenia in Tauris* | Canon only where they do not contradict Tiers 0–2. They expand scenes, motives, and aftermath; they do not override the spine. |
| **4. Duplicate witnesses** | Second translations of the same work | Never independent plot authorities. The designated base text controls; a variant translation is logged only if it signals a real ambiguity or ancient variant. |
| **5. Reference only** | Seneca's *Daughters of Troy*; *Aeneid*; all excluded plays, poems, and fragments | May supply atmosphere, imagery, or a comparison note only. Never supplies plot canon. |

**Designated base texts for duplicated works**

| Work | Base text | Collation only |
| :--- | :--- | :--- |
| *Rhesus* | `the-rhesus-of-euripides.md` (Murray) | Wodhull in `hecuba-and-other-plays.md` |
| *Trojan Women* | `the-trojan-women.md` (Murray) | Wodhull's *Trojan Captives*; Seneca's *Daughters of Troy* is reference only |
| *Hecuba* | `hecuba-and-other-plays.md` (Wodhull) | Buckley in `the-tragedies-of-euripides-volume-i.md` |
| *Iphigenia in Tauris* | `the-iphigenia-in-tauris.md` (Murray) | Buckley in `the-tragedies-of-euripides-volume-i.md` |

Sophocles' *Electra*, Euripides' *Electra*, and Aeschylus's *Oresteia* are distinct works, not duplicate witnesses of one text.

### Tie-breakers inside a tier

1. Prefer the source the charter assigns most directly to that phase or episode.
2. Prefer the source that actually stages the episode over one that mentions it in passing.
3. Where both are equally direct, prefer the ruling that preserves charter outcomes with the fewest changes to already locked entries and the least downstream ripple.
4. If still tied, or if the choice affects a charter-level element (a fixed death, a principal narrative anchor, or the ending promise), stop and get an author ruling. Record the interim ruling as provisional rather than silently choosing.

---

## 2. Priority Order and Pass Queue

Order rationale: seed from the charter; lock the cycle spine; then work through the three novels in drafting order, taking each wave's core narrative before its expansions; finally collate duplicate translations and inspect reference-only works. Within each wave, authority and dependency determine order, not chronology; the bible itself is always arranged chronologically.

| Pass | Wave | Source file | Work and scope | Tier / role | Main comparison points |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **0** | Seed | `00-project-charter.md` | Locked constraints, source inventory, watchlist, headings | Charter | No plot extraction; initialize the bible shell and registers |
| **1** | Spine | `hesiod-homeric-hymns-and-homerica.md` | **Fragments of the Epic Cycle** only: *Cypria*, *Aethiopis*, *Little Iliad*, *Sack of Ilium*, *Returns*, *Telegony* | Tier 1 | Internal consistency across the six fragments; establish the cycle skeleton and all gaps to be filled later |
| **2** | Book 1 | `the-iliad.md` | Books I–XXIV | Tier 1 core | *Cypria* setup vs the *Iliad*'s opening situation; day-by-day chronology |
| **3** | Book 1 | `the-tragedies-of-euripides-volume-i.md` | **Iphigenia in Aulis** only | Tier 3 expansion | Aulis cause, sacrifice, and gathering vs *Cypria*; flag Iphigenia's outcome for Pass 15 |
| **4** | Book 1 | `the-rhesus-of-euripides.md` | *Rhesus* | Tier 3 expansion | Night raid, Dolon, Rhesus, and divine action vs *Iliad* X |
| **Gate** | **Book 1** | — | Cross-source check and Book 1 lock | — | Ledger, Book 1 timeline, character/location/object entries, Book 1 subgraph |
| **5** | Book 2 | `the-fall-of-troy.md` | Books I–XIV | Tier 2 core narrative | Penthesilea through departure vs *Aethiopis*, *Little Iliad*, *Sack* fragments; armor, bow, Palladium, horse, captives |
| **6** | Book 2 | `the-seven-plays-of-sophocles.md` | **Ajax** only | Tier 3 expansion | Arms award, Ajax's death and burial vs *Little Iliad* and *Fall of Troy* |
| **7** | Book 2 | `the-seven-plays-of-sophocles.md` | **Philoctetes** only | Tier 3 expansion | Lemnos, bow, Neoptolemus, Heracles' intervention vs *Little Iliad* and *Fall of Troy* |
| **8** | Book 2 | `the-trojan-women.md` | *Trojan Women* | Tier 3 expansion | Captive allocation and fates of Hecuba, Cassandra, Andromache, Astyanax, Helen vs *Fall of Troy* XIII–XIV |
| **9** | Book 2 | `hecuba-and-other-plays.md` | **Hecuba** only | Tier 3 expansion | Polyxena, Hecuba, Polymestor, captive allocation vs *Trojan Women* and *Fall of Troy* |
| **Gate** | **Book 2** | — | Cross-source check and Book 2 lock | — | Book 2 timeline, custody chains, map, and propagation back into Book 1 |
| **10** | Book 3 | `the-odyssey.md` | Books I–XXIV | Tier 1 core | Return chronology, Ithacan figures, suitors, Telegony setup; Argos references |
| **11** | Book 3 | `the-house-of-atreus.md` | *Agamemnon*, *Libation-Bearers*, *Furies* | Tier 2 Argos core | Agamemnon's murder, Orestes' revenge and judgment vs *Returns* and *Odyssey* references |
| **12** | Book 3 | `the-seven-plays-of-sophocles.md` | **Electra** only | Tier 3 expansion | Argos household, Electra, the murders, aftermath vs *Oresteia* |
| **13** | Book 3 | `the-electra-of-euripides.md` | *Electra* | Tier 3 expansion | Same events vs *Oresteia* and Sophocles' *Electra* |
| **14** | Book 3 | `the-tragedies-of-euripides-volume-i.md` | **Orestes** only | Tier 3 expansion | Aftermath, trial/judgment, Hermione and Menelaus vs *Oresteia* and both *Electra* plays |
| **15** | Book 3 | `the-iphigenia-in-tauris.md` | *Iphigenia in Tauris* | Tier 3 expansion | Resolve Iphigenia's Aulis fate from Pass 3; Orestes' purification vs *Returns* and *Orestes* |
| **Gate** | **Book 3** | — | Cross-source check and Book 3 lock; interleave Argos and Ithaca strands | — | Parallel-strand timeline, map, custody, all Book 3 canon |
| **16a** | Witness | `hecuba-and-other-plays.md` | Wodhull's *Rhesus* | Tier 4 witness | Collate against Pass 4 only |
| **16b** | Witness | `hecuba-and-other-plays.md` | Wodhull's *Trojan Captives* | Tier 4 witness | Collate against Pass 8 only |
| **16c** | Witness | `the-tragedies-of-euripides-volume-i.md` | Buckley's *Hecuba* | Tier 4 witness | Collate against Pass 9 only |
| **16d** | Witness | `the-tragedies-of-euripides-volume-i.md` | Buckley's *Iphigenia in Tauris* | Tier 4 witness | Collate against Pass 15 only |
| **17** | Reference | `two-tragedies-of-seneca.md` | **Daughters of Troy** only | Tier 5 reference | Quarantined texture notes; no canon changes |
| **18** | Reference | `the-aeneid.md` | Books I–XII, especially II–III | Tier 5 reference | Quarantined parallel/atmosphere notes; no canon changes |

### Exclusions checked at each pass

- **Hesiod volume:** skip *Works and Days*, *Theogony*, *Shield of Heracles*, *Catalogues*, *Hymns*, *Epigrams*, *Homerica*, and the Theban-cycle fragments (*War of the Titans*, *Oedipus*, *Thebaid*, *Epigoni*).
- **Hecuba and Other Plays:** skip *Hercules Distracted*, *Children of Hercules*, *Cyclops*, *Helen*, *Andromache*.
- **Euripides Volume I:** skip *Phoenician Virgins*, *Medea*, *Hippolytus*, *Alcestis*, *Bacchae*, *Heraclidae*.
- **Sophocles:** skip *Antigone*, *King Oedipus*, *Oedipus at Colonos*, *Trachinian Maidens*.
- **Seneca:** skip *Medea*; *Daughters of Troy* stays reference only.
- **Aeneid:** all books remain reference only.

---

## 3. Standard Procedure for Every Source Pass

### Step 1 — Open the pass

- Name the pass (`P##`), source file, exact work or section, base text, and excluded material.
- List which live entries the work is expected to touch: characters, episode range, objects, places, and prior rulings.
- Read the whole assigned work first; for epics, read book-by-book within the same pass without opening another source.

### Step 2 — Extract into the pass note

Create `notes/source-passes/P##-<slug>.md` with one row per claim:

| Field | Content |
| :--- | :--- |
| Fact / claim | Short statement in neutral prose |
| Tier | Spine / Core / Core narrative / Expansion / Witness / Reference |
| Category | Hard fact / Plausible gap / Apparent contradiction / Clarification needed |
| Citation | Work, book/play/act, and a stable locator: line range if present, otherwise heading plus searchable phrase and current Markdown line |
| Action | Add / Corroborate existing entry / Gap only / Rule now / Watch in Pass N |

Group corroborating citations onto one canonical ledger row instead of creating duplicate facts.

### Step 3 — Clarify names, places, and relations

- Match every person, place, object, and group to its canonical entity before merging. Do not merge same-name figures without checking parentage, city, and context; keep separate entries where the sources distinguish them.
- Record aliases and spelling variants on one canonical entry (for example, *Aias/Ajax*, *Ilium/Troy*, *Pyrrhus/Neoptolemus*), but verify that the source actually equates them.
- Treat a difference as a **clarification** (`Q-###`), not a contradiction, when the text is ambiguous, silent, or using another name. Resolve it from the same source first; if unresolved, record a default and the pass that should settle it.

### Step 4 — Adjudicate contradictions on contact

When the new source conflicts with a live entry, pause extraction and run the contradiction protocol in Section 4. Apply the completed ruling to the bible before resuming the pass. Do not finish the pass with an open real contradiction.

### Step 5 — Merge into the Story Bible

Update only the standard sections affected:

- Source Ledger and contradiction/clarification registers
- Characters and relationships, including knowledge limits and hard boundaries
- Node gazetteer and timeline events with `node_id`, cause, and impact
- Objects, custody history, factions, material culture, and world rules where the source supplies them
- Watchlist only when the charter or a ruling adds a searchable prohibition

Keep the standard section order from the Story Bible guide. The bible is ordered chronologically, even though it is built by source priority.

### Step 6 — Update the story map

- Add nodes and edges only for events now confirmed in the timeline.
- Label edges with the actual route, time, or access rule supplied by the source; do not infer travel durations.
- Run `dot -Tsvg 02-story-map.dot -o /tmp/epic_cycle-map.svg` after every change. Every canonical node must be connected or explicitly marked isolated with a reason.

### Step 7 — Propagate

Check every section named in the ruling's propagation list, plus any earlier entry that used the superseded version. Mark old text as superseded or replace it; never leave both versions active. Update the drift log if an already locked entry changes.

### Step 8 — Close the pass

- Verify every new canonical row has a locator and a category; every gap says what is missing; every clarification has a default or an owner pass.
- Confirm no reference-only or excluded material entered canon.
- Record the closeout below, bump the working version (`v0.N`; start at `v0.0` after seeding), and commit with the pass number.

```markdown
### P## closeout — work name
- **Scope read / excluded:**
- **Added:** [# facts]
- **Corroborated:** [# existing entries]
- **Gaps / clarifications:**
- **Contradictions raised / ruled:**
- **Superseded / propagated to:**
- **Version / commit:**
```

---

## 4. Contradiction and Clarification Protocol

### Is it a real contradiction?

Rule only when two statements cannot both be true in the story's single factual canon. The following are not contradictions:

- **Translation variant of the same work:** base text controls; log only real semantic ambiguity.
- **Silence:** that is a gap (`G-###`), not a dispute.
- **Chronological separation:** both events can happen in sequence once placed on the timeline.
- **Character belief versus narrative fact:** a character may be wrong, but the narrative fact remains single; record the belief under that character's knowledge limits.
- **Difference of emphasis or motive:** both can coexist unless one explicitly denies the other.

### Ruling steps

1. Quote both claims and their tiers/citations without paraphrase.
2. State the exact conflict in one sentence: who or what, what happened, when, and where.
3. Check the charter first, then the precedence tiers and tie-breakers in Section 1.
4. If a higher-tier source decides it, rule and record the rationale.
5. If no tier decides it, choose the ruling that best protects the charter outcomes and causes the least downstream change. Mark it provisional if a later pass must confirm it.
6. If it affects a fixed outcome, a principal narrative anchor, ending promise, or another charter-level element, stop for an author ruling. Enter the conservative interim ruling as provisional rather than leaving the issue blank.
7. Record the ruling, update every affected entry, and verify by search that the superseded version no longer appears as canon.

### Contradiction register template

```markdown
### C-### — short title
- **Status:** Ruled / Provisional (confirm in P##) / Author ruling needed
- **Raised in:** P##
- **Claim A:** [claim] — [tier; citation]
- **Claim B:** [claim] — [tier; citation]
- **Exact conflict:** one sentence
- **Charter check:** fixed outcome or constraint affected?
- **Ruling:** the single canon fact
- **Rationale / tie-breaker:** why this version wins
- **Superseded:** entry/version replaced
- **Propagation:** sections, map/timeline, prior pass notes, outline impacts
```

### Clarification and gap registers

```markdown
### Q-### — question
- **Status:** Resolved / Open / Deferred to P##
- **Raised in:** P##
- **Why it matters:** timeline / custody / identity / character knowledge
- **Resolution or interim default:**
```

Log a gap (`G-###`) only when its absence blocks a character, timeline, object, or causal link. Do not inventory every detail a source leaves unstated.

### Contradiction watchpoints by pass

Verify these when the relevant pass is read; none is pre-decided here.

- **Pass 3 and 15:** Artemis's reason for detaining the fleet; whether Iphigenia dies, is substituted, or survives; who knows what at Aulis; how her Tauris escape fits the *Returns* chronology.
- **Pass 4:** participants and outcome of the night raid; Dolon's and Rhesus's fates; divine roles against *Iliad* X.
- **Passes 5–7:** award of Achilles' arms; Ajax's death and burial; Lemnos and the bow; Neoptolemus's role; Heracles' intervention.
- **Passes 5, 8, and 9:** fates of Priam, Astyanax, Polyxena, Cassandra, Andromache, and Hecuba; who receives which captive; whether *Trojan Women* and *Hecuba* can be placed in sequence or are competing versions of the same aftermath.
- **Passes 10–15:** Agamemnon's murder and Cassandra; Orestes' age and absence; Electra's household and marriage; deaths of Clytemnestra and Aegisthus; trial venue, judges, and outcome; purification and Iphigenia's recognition; Hermione, Neoptolemus, Menelaus, and Helen.
- **Across Books 2–3:** return duration and stops; which companions reach home; Telegonus's birth and arrival; the interleaving of the Argos and Ithaca strands.
- **Throughout:** same-name figures, genealogy, spelling variants, and all numbers or durations (war years, return years, ages).

---

## 5. Wave Gates: Locking Each Novel's Canon

Run a gate after Pass 4 (Book 1), Pass 9 (Book 2), and Pass 15 (Book 3).

- [ ] All wave passes are closed, cited, and committed.
- [ ] Every open contradiction affecting the wave is ruled and propagated; provisional rulings name the confirming pass.
- [ ] Every clarification blocking the wave is resolved or explicitly deferred with a default.
- [ ] Every wave event has a timeline row with cause, impact, and `node_id`.
- [ ] Every named place has a gazetteer entry and appears in `02-story-map.dot`.
- [ ] Object custody, relationships, and faction control are consistent with the timeline.
- [ ] Narrative anchor characters have canonical profiles, knowledge limits, and hard boundaries; the omniscient narrator's access is not limited by them.
- [ ] Drafted prose follows the charter's Content and Description Level (source-matched graphic violence, non-explicit consensual sex, non-eroticized direct sexual violence).
- [ ] Later-wave facts already encountered do not silently alter the lock; changes go through the drift log.
- [ ] Read the wave's entries in chronological order once, not source order.
- [ ] Tag the checkpoint (`book1-lock`, `book2-lock`, `book3-lock`) with any provisional rulings listed.

Book 1's gate is allowed to carry one provisional cross-book dependency: the final ruling on Iphigenia's Aulis fate waits for Pass 15, with one interim canon entry and one live outcome.

---

## 6. Final Revision Passes

After Pass 18, revise the whole bible before starting Step 3.

### R1 — Source coverage and evidence audit

- Confirm every in-scope work has a pass record and every excluded work is explicitly marked excluded.
- Confirm every canonical fact has a tier, category, and locator, or is labelled `Invented`.
- Look for orphan claims: entries with no source citation, citations with no corresponding entry, or facts copied from an introduction instead of the work.
- Confirm reference-only material appears only in the quarantine register.

### R2 — Contradiction and clarification sweep

- Close or resolve every `Q-###` and provisional ruling.
- Search for both sides of each ruled contradiction to ensure no superseded version remains live.
- Check every character for one death status, one parentage ruling, and one allegiance history; every object for one custody chain; every place for one set of access rules.
- Check that variant translations did not reintroduce discarded readings.

### R3 — Entity, timeline, and map audit

- Normalize aliases and canonical spellings; verify same-name figures stay distinct.
- Read the Master Timeline from the first event to the last and check every cause, consequence, travel gap, and parallel strand. For Book 3, verify the Argos and Ithaca strands interleave without contradictions.
- Run `dot -Tsvg 02-story-map.dot -o /tmp/epic_cycle-map.svg`; confirm every node is connected or intentionally isolated, every gazetteer key matches a DOT node, and no edge bypasses the route's required intermediate nodes.
- Check object sizes, weights, and limits against the routes and custody history.

### R4 — Charter, watchlist, and read-through

- Verify the watchlist covers every forbidden element and non-negotiable in `00-project-charter.md`.
- Read `01-story-bible.md` front to back in story order, watching for facts that are locally sourced but globally inconsistent.
- Resolve any last conflict, log the change, and freeze the result as Story Bible `v1.0`.

### R5 — Ongoing revision during outlining and drafting

- Treat new inventions from outlining or drafting as canon only after they are labelled and recorded in the bible.
- Update the source of truth first, then propagate to timeline, map, watchlist, outline, and affected chapters.
- Record every canon change in the drift log with date, chapter or outline section, reason, and files updated.
- Before drafting each book, rerun its wave gate. During each novel's dedicated story-bible/continuity revision pass, rerun R2 and R3.
- If a new source or edition is added later, assign it a new pass number and run the same one-source procedure; never fold it silently into an old pass.
