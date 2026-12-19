# Project Charter

## Identity
- **Working title:** The Epic Cycle Trilogy (working series title; individual book titles below)
- **Author / project:** Epic Cycle fiction project
- **Date locked:** 2026-12-19

## Source Basis
- **Starting material:** Document-based — Project Gutenberg editions of the Greek Epic Cycle and related Greek and Roman drama, converted to clean Markdown in `epic_cycle/markdown/` (original HTML retained in `epic_cycle/sources/`).
- **Source inventory:** See [Source Inventory](#source-inventory) below.
- **Fiction type:** Literary
- **Adaptation contract (one sentence):** Keep the fixed sequence and outcomes of the Trojan Epic Cycle—from the Judgment of Paris and the gathering at Aulis through the *Iliad*, the fall of Troy, the Returns, the *Odyssey*, and the *Telegony*—while inventing private dialogue, interiority, connective scenes, and minor characters consistent with those events; treat non-cyclic plays and the *Aeneid* as reference only, never as plot canon.
- **Fixed vs. invented:**
  - **Fixed (Hard Facts):** The chronology and major events/outcomes of the Epic Cycle (*Cypria*, *Iliad*, *Aethiopis*, *Little Iliad*, *Sack of Ilium*, *Returns*, *Odyssey*, *Telegony*), including canonical deaths, the sack of Troy, the homecomings, and the *Telegony* epilogue; identities and relationships of major figures; major divine actions as represented in the cycle. The *Oresteia*, *Electra* plays, *Trojan Women*, *Hecuba*, and the *Iphigenia* plays are accepted as expansions of the Returns and sack aftermath only where they do not contradict the cycle.
  - **Invented (Plausible Gaps):** Private speech and interior life; sensory, domestic, and material detail; connective scenes and travel; minor, unnamed, or invented attendants; psychological motives that do not alter canonical outcomes. Where sources contradict one another, the ruling is recorded once in `01-story-bible.md` and propagated.

## Story Goals
- **Logline:** When the Trojan War turns victory into an unending debt of blood, a chain of Greek and Trojan survivors—Achilles, Helen, and Briseis; Cassandra, Neoptolemus, and Hecuba; then Odysseus, Penelope, and Orestes—must decide whether to break the cycle of vengeance or be consumed by it before they can reach home.
- **Primary genre / subgenre:** Literary Fiction / Mythological retelling (epic-cycle literary fiction)
- **Reader promise / engine:** The pleasure of recognizing the familiar cycle while seeing its moral cost from inside the people who pay it; epic scale rendered through close, consequential human choices rather than spectacle alone.
- **Target audience:** Adult readers of literary fiction and modern classical retellings; readers who value interiority, moral complexity, and faithful engagement with Greek myth over YA romance or action-only fantasy.
- **Tone words (3):** grave, lyrical, unflinching
- **Comparable titles (2–3):** *The Song of Achilles* (Madeline Miller); *A Thousand Ships* (Natalie Haynes); *The Silence of the Girls* (Pat Barker)
- **Thematic question:** Can a person break the cycle of vengeance and war without betraying the dead—or does justice always demand another blood price?
- **Ending promise:** A costly, clear-eyed restoration rather than triumphal conquest: Troy falls and its captives are counted; Orestes is judged rather than simply pardoned; Odysseus comes home only to cleanse his house and meet the *Telegony*'s final cost; the trilogy closes with the next generation inheriting both a fragile peace and the unpaid debts of the heroes.

## Form and Voice
- **POV person & scope:** Third-person limited; one POV character per chapter; close narrative distance. Gods and divine action enter only through a POV character's perception, omen, ritual, or prophecy—never through an omniscient divine camera.
- **Tense:** Past
- **Narrative distance:** Close (body, senses, memory, and pressured thought; summary is reserved for brief transitions across long stretches of time)
- **POV rotation plan (if any):** Rotation by chapter only, signaled by the chapter heading and a clear opening; no mid-chapter switches. Anchor POVs:
  - Book 1 (*The War for Troy*): Achilles, Helen, Briseis.
  - Book 2 (*The Burning of Ilium*): Cassandra, Neoptolemus, Hecuba.
  - Book 3 (*The Returns*): Odysseus, Penelope, Orestes.
  A POV may hold consecutive chapters when its causal thread requires it; every chapter still maps to one anchor.
- **Reliability note (if any):** All POVs are honest within their limited knowledge; no unreliable-narrator twist. Gaps and misreadings come from constrained information, self-justification, ambiguous prophecy, and memory, not from withheld authorial facts.

## Scale
- **Target total words:** 270,000 total — three novels at ~90,000 words each (within the Literary/Historical 80,000–100,000 benchmark)
- **Target chapters:** 90 total — 30 chapters per novel (Book 1: ch. 1–30; Book 2: ch. 1–30; Book 3: ch. 1–30)
- **Target words per chapter:** 3,000 average (range 2,700–3,300)
- **Drafting cadence:** One chapter per drafting session; 5 chapters/week; ~6 weeks per first draft, with the relevant canon locked before each book
- **Revision buffer:** 20% schedule and word buffer; four dedicated passes per novel (structural, story-bible/continuity/graph, line edit, copyedit/proofread) plus Pandoc manuscript build

## Chronological Novel Sequence Plan
All novels and chapters follow strict in-world chronological order. Flashbacks are limited to brief POV memory or report; no chapter may reorder events for effect.

| Book | Working title | Epic Cycle span | Primary cycle / dramatic sources | Chronology rule | Ending turn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | *The War for Troy* | *Cypria* → *Iliad* (through Hector's funeral) | Hesiod *Cypria* fragment; *Iliad* (Butler); *Iphigenia in Aulis* (Aulis gathering only); *Rhesus* (Iliad X episode) | Compress pre-war and first nine years through tightly dated scenes and POV memory; then follow the *Iliad*'s ~51 days sequentially | Achilles' wrath is spent and Hector is buried, but Achilles' death and Troy's fall remain unpaid; the war is not won |
| **2** | *The Burning of Ilium* | *Aethiopis* → *Little Iliad* → *Sack of Ilium* and immediate sack aftermath | Hesiod *Aethiopis*, *Little Iliad*, *Sack of Ilium* fragments; *Fall of Troy* (Quintus, Books I–XIV); Sophocles *Ajax* and *Philoctetes*; Euripides *Trojan Women* and *Hecuba*; *Aeneid* Book II as parallel atmosphere only | Strict chronological order from Hector's funeral through Penthesilea, Memnon, Achilles' death, the arms contest, Philoctetes/Neoptolemus, the Wooden Horse, the sack, and captivity | Troy burns; the Greeks win but lose the moral peace at once; the fleet prepares to sail into the Returns |
| **3** | *The Returns* | *Returns* → *Odyssey* → *Telegony*, interleaving the House of Atreus/Argos strand | Hesiod *Returns* and *Telegony* fragments; *Odyssey* (Butler); *House of Atreus* (Aeschylus); *Electra* (Sophocles and Euripides); *Orestes*; *Iphigenia in Tauris*; *Trojan Women*/*Hecuba* only as bridge from the sack | Shared chronology interleaves Mycenae/Argos (Agamemnon's return, murder, Orestes' revenge and judgment) with Ithaca/Phaeacia (Odysseus' ten-year return); no whole-play blocks presented out of order | Orestes is judged; Odysseus restores his house; Telegonus's arrival closes the cycle with a hard-won, costly peace for the next generation |

### Cycle Source-to-Novel Map
| Chronological phase | Cycle poem / episode | Converted source(s) | Novel |
| :--- | :--- | :--- | :---: |
| 1 | *Cypria* (Judgment of Paris, Helen, Aulis, first nine years) | `hesiod-homeric-hymns-and-homerica.md` (Cypria fragments); `the-tragedies-of-euripides-volume-i.md` (*Iphigenia in Aulis* as Aulis expansion) | Book 1 |
| 2 | *Iliad* | `the-iliad.md`; `the-rhesus-of-euripides.md` (Iliad X expansion) | Book 1 |
| 3 | *Aethiopis* (Penthesilea, Memnon, death of Achilles) | `hesiod-homeric-hymns-and-homerica.md` (Aethiopis fragments); `the-fall-of-troy.md` Books I–III | Book 2 |
| 4 | *Little Iliad* (arms of Achilles, Philoctetes, Neoptolemus, Palladium, Wooden Horse) | `hesiod-homeric-hymns-and-homerica.md` (Little Iliad fragments); `the-fall-of-troy.md` Books IV–XII; `the-seven-plays-of-sophocles.md` (*Ajax*, *Philoctetes*) | Book 2 |
| 5 | *Sack of Ilium* and immediate aftermath | `hesiod-homeric-hymns-and-homerica.md` (Sack fragments); `the-fall-of-troy.md` Books XIII–XIV; `the-trojan-women.md`; `hecuba-and-other-plays.md` (*Hecuba*, *Trojan Captives*) | Book 2 |
| 6 | *Returns* (*Nostoi*) and House of Atreus | `hesiod-homeric-hymns-and-homerica.md` (Returns fragments); `the-house-of-atreus.md`; `the-electra-of-euripides.md`; `the-seven-plays-of-sophocles.md` (*Electra*); `the-tragedies-of-euripides-volume-i.md` (*Orestes*, *Iphigenia in Tauris*); `the-iphigenia-in-tauris.md` | Book 3 |
| 7 | *Odyssey* | `the-odyssey.md` | Book 3 |
| 8 | *Telegony* | `hesiod-homeric-hymns-and-homerica.md` (Telegony fragment) | Book 3 |

## Source Inventory

All files were converted from `epic_cycle/sources/*.htm` to clean Markdown in `epic_cycle/markdown/` with Project Gutenberg headers/footers, credits, transcriber notes, image markup, CSS, and page/line-number artifacts removed. Conversion is reproducible with `epic_cycle/tools/convert_gutenberg_sources.py`.

| Converted Markdown | Source / edition / rights status | Contents | Use in this project |
| :--- | :--- | :--- | :--- |
| [`hesiod-homeric-hymns-and-homerica.md`](markdown/hesiod-homeric-hymns-and-homerica.md) | Hesiod and Homer; trans. Hugh G. Evelyn-White (Loeb Classical Library, 1914); PG #348; public domain | Hesiodic works (*Works and Days*, *Theogony*, *Shield of Heracles*, *Catalogues/Eoiae*, fragments); 33 *Homeric Hymns*; *Epigrams of Homer*; **Fragments of the Epic Cycle** (*War of the Titans*, *Story of Oedipus*, *Thebaid*, *Epigoni*, *Cypria*, *Aethiopis*, *Little Iliad*, *Sack of Ilium*, *Returns*, *Telegony*); *Homerica*; *Contest of Homer and Hesiod*; endnotes | **Core cycle outline** for *Cypria*, *Aethiopis*, *Little Iliad*, *Sack of Ilium*, *Returns*, *Telegony*. *Theogony*, *Hymns*, and *Homerica* = background/reference; Theban-cycle fragments = out of scope for the trilogy |
| [`the-iliad.md`](markdown/the-iliad.md) | Homer; prose trans. Samuel Butler (1898); PG #2199; public domain | *Iliad*, Books I–XXIV | Core Book 1 |
| [`the-fall-of-troy.md`](markdown/the-fall-of-troy.md) | Quintus Smyrnaeus; verse trans. A. S. Way (Loeb Classical Library, 1913); public domain | *Fall of Troy*, Books I–XIV (Penthesilea through the sack and Greek departure) | Core Book 2 |
| [`the-odyssey.md`](markdown/the-odyssey.md) | Homer; prose trans. Samuel Butler (1900); public domain | *Odyssey*, Books I–XXIV; prefaces and footnotes | Core Book 3 |
| [`the-house-of-atreus.md`](markdown/the-house-of-atreus.md) | Aeschylus; trans. E. D. A. Morshead; public domain | *Agamemnon*, *The Libation-Bearers*, *The Furies* (Oresteia), introductory note | Book 3 Returns/Argos strand |
| [`the-electra-of-euripides.md`](markdown/the-electra-of-euripides.md) | Euripides; verse trans. Gilbert Murray (1905; later printing); public domain | Introduction, *Electra*, notes | Book 3 Returns/Argos strand |
| [`the-rhesus-of-euripides.md`](markdown/the-rhesus-of-euripides.md) | [Euripides]; verse trans. Gilbert Murray (George Allen & Co., 1913); public domain | Introduction, *Rhesus*, notes | Book 1 *Iliad* Book X expansion |
| [`the-trojan-women.md`](markdown/the-trojan-women.md) | Euripides; verse trans. Gilbert Murray (George Allen, 1905); public domain | Introductory note, *Trojan Women*, notes | Book 2 sack aftermath |
| [`the-iphigenia-in-tauris.md`](markdown/the-iphigenia-in-tauris.md) | Euripides; verse trans. Gilbert Murray; public-domain edition | Preface, *Iphigenia in Tauris*, notes | Book 3 Returns/Argos strand |
| [`hecuba-and-other-plays.md`](markdown/hecuba-and-other-plays.md) | Euripides; verse trans. Michael Wodhull (Morley's Universal Library, George Routledge & Sons, 1888); public domain | *Hecuba*, *Hercules Distracted*, *The Children of Hercules*, *Rhesus*, *The Trojan Captives* (*Trojan Women*), *The Cyclops*, *Helen*, *Andromache* | Book 2: *Hecuba*, *Rhesus* (Book 1), *Trojan Captives*. Extras/out of scope: *Hercules Distracted*, *Children of Hercules*, *Cyclops*, *Helen*, *Andromache* |
| [`the-seven-plays-of-sophocles.md`](markdown/the-seven-plays-of-sophocles.md) | Sophocles; verse trans. Lewis Campbell (Oxford University Press / World's Classics, 1906; first published 1883); public domain | *Antigone*, *Ajax* (*Aias*), *King Oedipus*, *Electra*, *The Trachinian Maidens*, *Philoctetes*, *Oedipus at Colonos*, notes | Book 2: *Ajax*, *Philoctetes*; Book 3: *Electra*. Extras/out of scope: Theban plays, *Trachinian Maidens* |
| [`the-tragedies-of-euripides-volume-i.md`](markdown/the-tragedies-of-euripides-volume-i.md) | Euripides; trans. Theodore Alois Buckley (Harper & Brothers, 1892); public domain | *Hecuba*, *Orestes*, *The Phoenician Virgins*, *Medea*, *Hippolytus*, *Alcestis*, *The Bacchae*, *The Heraclidae*, *Iphigenia in Aulis*, *Iphigenia in Tauris*, notes | Book 1/3 expansions: *Hecuba*, *Orestes*, *Iphigenia in Aulis*, *Iphigenia in Tauris*. *Phoenician Virgins* = Theban cycle; *Medea*, *Hippolytus*, *Alcestis*, *Bacchae*, *Heraclidae* = extras/out of scope |
| [`two-tragedies-of-seneca.md`](markdown/two-tragedies-of-seneca.md) | Seneca; verse trans. Ella Isabel Harris (Houghton, Mifflin, 1899); public domain | Introduction, *Medea*, *The Daughters of Troy* (*Troades*) | *Daughters of Troy* = Roman parallel/reference only; *Medea* out of scope |
| [`the-aeneid.md`](markdown/the-aeneid.md) | Virgil; verse trans. John Dryden (1697); PG #228; public domain | *Aeneid*, Books I–XII, with Dryden's argument for each book | **Reference only** — Roman continuation/parallel, not Greek Epic Cycle canon; public-domain translation may be consulted or cited as parallel texture (especially Books II–III), but its events never supply cycle plot canon |

### Out-of-Cycle Material Explicitly Excluded from Plot Canon
The collections contain extra plays and adjacent myths that are **not** events of the Trojan Epic Cycle and must not supply plot beats, major characters, or endings:

- **From *Hecuba and Other Plays*:** *Hercules Distracted*, *The Children of Hercules*, *The Cyclops*, *Helen*, *Andromache*.
- **From *The Tragedies of Euripides, Volume I*:** *Medea*, *Hippolytus*, *Alcestis*, *The Bacchae*, *The Heraclidae*; *The Phoenician Virgins* belongs to the Theban cycle, not the Trojan cycle.
- **From *The Seven Plays* of Sophocles:** *Antigone*, *King Oedipus*, *Oedipus at Colonos* (Theban cycle) and *The Trachinian Maidens*.
- **From *Two Tragedies of Seneca*:** *Medea*; *The Daughters of Troy* is a Roman adaptation/parallel only.
- **From the Hesiod/Homer volume:** *Works and Days*, *Theogony*, *Shield of Heracles*, *Homeric Hymns*, *Homerica* (background/reference only); Theban-cycle fragments are outside the trilogy.
- **From the *Aeneid*:** all Roman continuation material and Virgilian inventions not present in the Greek cycle are reference only.

## Constraints and Non-Negotiables
- **Locked decisions:**
  - Three novels in strict chronological cycle order: Book 1 *Cypria* → *Iliad*; Book 2 *Aethiopis* → *Sack of Ilium* and aftermath; Book 3 *Returns* → *Odyssey* → *Telegony*.
  - Chapter order equals in-world chronological order; no reordering for suspense; no flashback chapters beyond brief POV memory/report.
  - Third-person limited, past tense, one POV per chapter; anchor POVs fixed per book as listed above.
  - Scale locked at 3 × ~90,000 words, 3 × 30 chapters, ~3,000 words/chapter.
  - Cycle outcomes are fixed; source contradictions must be ruled on and recorded in `01-story-bible.md` before outlining.
  - Out-of-cycle plays and the *Aeneid* are reference only; they never supply canonical plot events.
  - Converted reference Markdown lives in `epic_cycle/markdown/`; original HTML remains untouched in `epic_cycle/sources/`.
- **Forbidden elements / content limits:**
  - No plot events, major characters, or endings from non-cyclic plays listed in [Out-of-Cycle Material](#out-of-cycle-material-explicitly-excluded-from-plot-canon).
  - No *Aeneid*-only events or Roman additions treated as Epic Cycle canon; the Dryden *Aeneid* is public-domain reference material only and never supplies canonical plot events.
  - No post-classical monotheistic/Christian framing, modern psychology jargon, modern slang/profanity, or modern political speeches; no anachronistic technology, medicine, food, or objects outside the setting established in the Story Bible.
  - No gratuitous or graphic torture or sexual violence; war, captivity, rape, and murder are shown through consequence and aftermath, never titillation.
  - No comic-book gods, "chosen one" prophecy mechanics, resurrection of canonical dead, or softening of fixed deaths/outcomes; no omniscient god-POV.
  - No direct borrowing of phrasing from modern translations or modern retellings; final prose must be original.
- **Format / toolchain requirements:**
  - Markdown canon and chapters. Working files live at `epic_cycle/00-project-charter.md`, `epic_cycle/01-story-bible.md`, `epic_cycle/02-story-map.dot`, and `epic_cycle/03-chapter-outline.md`; chapters live under `epic_cycle/chapters/book-1/`, `book-2/`, and `book-3/` (one Markdown file per chapter).
  - Pandoc builds the manuscripts (EPUB/PDF); Graphviz `dot` validates/renders `02-story-map.dot`.
  - Every chapter's movement must traverse `02-story-map.dot`; no invented shortcuts.
  - Charter changes are logged below and propagated to the Story Bible, timeline, map, and outline.

## Change Log
| Date | Change | Reason | Affected files |
| :--- | :--- | :--- | :--- |
| 2026-12-19 | Initial charter locked; sources converted from Project Gutenberg HTML to cleaned Markdown | Step 1 scope, type, goals, POV, scale, and chronological trilogy plan | `epic_cycle/00-project-charter.md`, `epic_cycle/markdown/*.md`, `epic_cycle/tools/convert_gutenberg_sources.py` |
| 2026-12-19 | Replaced the 1951 Rolfe Humphries *Aeneid* with John Dryden's 1697 public-domain translation; re-converted `the-aeneid.md` and updated source inventory, constraints, rights note, and converter mapping | User supplied Dryden translation as `epic_cycle/sources/The Aeneid by Virgil.htm` | `epic_cycle/sources/The Aeneid by Virgil.htm`, `epic_cycle/markdown/the-aeneid.md`, `epic_cycle/tools/convert_gutenberg_sources.py`, `epic_cycle/00-project-charter.md` |

## Step 1 Charter Gate Checklist
- [x] Starting material classified (document-based) and sources inventoried.
- [x] Rights status noted; all source translations are public domain (including Dryden's 1697 *Aeneid*, PG #228). The *Aeneid* remains reference-only because it is outside the Greek Epic Cycle.
- [x] Fiction type chosen (Literary) and adaptation contract written in one sentence.
- [x] Logline names protagonists, goal, opposition, and stakes.
- [x] Primary genre/subgenre, audience, tone words, comps, reader promise, and ending promise chosen.
- [x] POV person, tense, distance, rotation plan, and reliability note locked.
- [x] Thematic question stated as a tension, not a moral.
- [x] Total word count, chapter count, and words per chapter are realistic.
- [x] Non-negotiables and forbidden elements recorded for propagation to the Story Bible watchlist.
- [x] Source HTML converted to usable Markdown with new filenames; Project Gutenberg headers/footers, images, CSS, and page artifacts stripped.

**Next:** Step 2 — [Story Bible](../docs/story-bible.md): build `01-story-bible.md` and `02-story-map.dot` from the converted sources.
