# The Fiction Writing System: A Repeatable Workflow

This is a repeatable workflow for planning, drafting, and polishing a full-length novel in **Markdown** using **Pandoc**, whether you start from source documents or from an original idea. It stops at a finished manuscript; publication is outside its scope.

Spatial and temporal consistency are enforced with a **text-based graph map**: a plain-text file of **nodes** (places), **edges** (routes and modes of transport), and **edge metadata** (direction, distance, speed, duration, access rules). The prose remains the primary way readers experience the world. The graph exists so that you—or an AI assistant—can trace journeys logically and catch impossible travel, flipped directions, and continuity slips before they reach the page.

**This document is the master outline.** It tells you what to do, in what order, and what each step should produce. Each step links to a standalone how-to guide that explains how to do it. Deeper reference guides are linked from those how-tos and collected at the end of this page. You do not need to read every guide in advance; open the one for the step you are doing.

---

## How the System Fits Together

| Step | What you do | Deliverable | How-to guide | Deeper references |
| :--- | :--- | :--- | :--- | :--- |
| **1. Scope** | Choose starting material and fiction type; lock goals, POV, tense, and scale | `00-project-charter.md` | [Project Charter](project-charter.md) | [Genre Reference](genre-reference.md) |
| **2. Build canon** | Extract or invent characters, setting, rules, objects, timeline, and story map | `01-story-bible.md`, `02-story-map.dot` | [Story Bible](story-bible.md), [Characters](characters.md), [Setting & Worldbuilding](setting-and-worldbuilding.md), [Story Map](story-map.md) | [Personality Reference](personality-reference.md), [Character Elements Reference](character-elements-reference.md), [Setting Details Reference](setting-details-reference.md), [Physical Stakes Reference](physical-stakes-reference.md) |
| **3. Architect** | Turn canon into a causal chapter blueprint with routes and continuity tags | `03-chapter-outline.md` | [Plot & Outline](plot-and-outline.md) | [Genre Reference](genre-reference.md) |
| **4. Draft** | Write chapters in Markdown, traversing the map for every movement | `chapters/chXX.md`, updated canon | [Drafting](drafting.md), [Voice & Style](voice-and-style.md) | [Story Map](story-map.md), [Voice Reference](voice-reference.md) |
| **5. Revise & build** | Edit in four passes from structure to copyedit, then assemble the manuscript | Final `.epub` / `.pdf` | [Revision](revision.md) | [Voice & Style](voice-and-style.md), [Story Map](story-map.md) |

### Project Layout

Keep the project in a single plain-text folder:

```text
my-novel/
├── 00-project-charter.md     # Type, goals, POV, tense, target word count
├── 01-story-bible.md         # Characters, objects, rules, timeline, watchlist, gazetteer, style sheet
├── 02-story-map.dot          # Weighted directed multigraph (nodes & edges)
├── 03-chapter-outline.md     # Chapter targets, beats, and graph route markers
├── chapters/
│   ├── ch01.md
│   ├── ch02.md
│   └── ...
└── manuscript.pdf / .epub    # Built via Pandoc
```

### Core Toolchain

- **Pandoc** (`pandoc`) converts Markdown into EPUB, PDF, DOCX, or HTML. Build commands and editorial-copy options are in the [Revision guide](revision.md#pass-4-copyedit-proofread--pandoc-assembly).
- **Graphviz** (`dot`, from the `graphviz` package) optionally renders `02-story-map.dot` into SVG, PNG, or PDF for a visual sanity check. The map is still fully usable as plain text.
- *Optional:* **`diagram.lua`** from `pandoc-ext/diagram` renders fenced DOT blocks inside Markdown during Pandoc conversion.

---

## Step 1: Classify the Project & Define Your Goals

Record your decisions in `00-project-charter.md` **before** analyzing documents or building the map. Locking POV, tense, type, and scale now prevents expensive rework later.

How to do this step: [Project Charter](project-charter.md). For market expectations and length conventions, see the [Genre Reference](genre-reference.md).

### 1.1 Determine Your Starting Material

- **Document-Based:** You begin with source documents—historical records, literature, myths, lore notes, or copyrighted reference works.
- **Idea-Only:** You have no source documents, only a premise or "what if?" In Step 2 you run the same analytical workflow, inventing facts instead of extracting them.

### 1.2 Identify the Fiction Type

| Type | Source material | Rules for adaptation and invention |
| :--- | :--- | :--- |
| **Historical** | Real historical records, biographies, letters, chronicles. | Keep real people, dates, geography, and major outcomes faithful. Embellishment is allowed for private dialogue, minor connective characters, and internal motives, provided it adds no contradictions or anachronisms. |
| **Literary** | Existing public-domain literature, folklore, or mythology. | Characters and plots are largely invented, grounded in the themes, archetypes, or moral worlds of the source texts. Decide upfront which canonical beats stay fixed and which are subverted. |
| **Speculative** | Lore notes, worldbuilding docs, or original concepts (sci-fi / fantasy). | People, plots, and worlds are invented and governed by explicit physical, technological, magical, or sociological rules. Internal logic replaces real-world realism. |
| **Revisionist** | Existing copyrighted works used purely as a springboard. | Borrow only high-level genre, tone, and general conflict type. Replace **all** protected names, characters, settings, plot sequences, and distinctive phrasing with an entirely original story of the same general kind. |
| **Original (Idea-Only)** | None—just a premise. | Build the same rigorous canon, character profiles, rules, timeline, and graph map from scratch in Step 2. |

### 1.3 Define Core Project Goals

- **Premise / Logline (1–2 sentences):** Protagonist, goal, opposition, and stakes.
- **Subgenre, Tone & Target Audience:** For example, grounded historical thriller, bleak gothic fantasy, brisk literary drama.
- **POV & Tense:** Lock these before outlining—for example, third-person limited past tense, rotating POVs, first-person present.
- **Thematic Question:** The central moral or human tension explored through action.
- **Target Total Word Count:** Choose a realistic benchmark (see Step 3).

**Step 1 deliverable:** a completed `00-project-charter.md`, with source basis, type, logline, genre/tone/audience, POV and tense plan, thematic question, target scale, and non-negotiable constraints.

---

## Step 2: Analyze Documents & Build the Story Bible

Read every source document carefully and extract—or invent, if Idea-Only—the canonical sections in `01-story-bible.md`, plus the graph map in `02-story-map.dot`. Separate **Hard Facts** (immutable), **Plausible Gaps** (safe for embellishment), and **Contradictions** (resolve once and document).

How to do this step: [Story Bible](story-bible.md). Build characters with [Characters](characters.md), setting and rules with [Setting & Worldbuilding](setting-and-worldbuilding.md), and the map with [Story Map](story-map.md).

### 2.1 Characters & Personality Profiles

Establish clear psychological boundaries so characters never contradict themselves, break voice, or exhibit anachronistic attitudes:

- **Identity:** Name, titles/aliases, age, occupation, social rank, origins.
- **Core Psychology:** *Motivation (Want)* versus *Deeper Deficit (Need)*; 2–3 consistent virtues; 2–3 consistent flaws or blind spots.
- **Hard Boundaries:** What they will **never** do—or the exact pressure required to break them.
- **Stress Response & Habits:** Behavior under danger or conflict (withdraw, bluff, attack, calculate, deflect).
- **Knowledge & Era Boundaries:** What they know, what they wrongly assume, and what ideas, slang, or ethics they cannot possess given their era, rank, and culture.
- **Voice:** Sentence rhythm, diction, formality, and subtle verbal habits.
- **Arc & Relationships:** Starting stance toward other major characters and intended evolution across the novel.

See [Characters](characters.md) for the full method and profile template. For role archetypes, advantages, limitations, flaws, and skills, see the [Character Elements Reference](character-elements-reference.md); for personality styles, see the [Personality Reference](personality-reference.md).

### 2.2 The Graph-Based Story Map (`02-story-map.dot`)

Use a **weighted, labeled, directed multigraph** stored as Graphviz DOT:

- **Directed (`->`):** Travel is frequently asymmetric. Going uphill takes longer than going downhill; sailing upstream is slower than downstream; a cliffside drop, security gate, or time rift may be one-way; return labels flip (*North* becomes *South*, *UP* becomes *DOWN*, *PAST* becomes *FUTURE*).
- **Multigraph:** Two places can have multiple distinct edges connecting them—for example, London to Paris by ferry/carriage versus steamship versus plane, or between floors by main stairs versus service dumbwaiter.
- **Weighted & Labeled:** Every edge carries structured route metadata: direction, mode, distance, speed or duration, and conditions or access restrictions.

**Encoding 2D, 3D, and 4D connections in a flat text graph:**

| Dimension | How to model nodes | How to model edges | Optional visual style |
| :--- | :--- | :--- | :--- |
| **2D (Planar Surface)** | Regions, cities, streets, ports, islands; include relative position or a region cluster. | Direction: `N`, `NE`, `E`, `SE`, `S`, `SW`, `W`, `NW`, `upriver`, `downriver`. Mode: `foot`, `horse`, `carriage`, `car`, `rail`, `ship`, `plane`. | Solid edge, black/slate (`style=solid`). |
| **3D (Vertical / Altitude)** | Add elevation or level tags (`level=-1`, `level=0`, `level=3`, `orbit`). Group rooms of a building or strata inside a `subgraph cluster_...`. | Direction: `UP`, `DOWN`, `ASCEND`, `DESCEND`. Mode: `stairs`, `ladder`, `elevator`, `rope`, `helicopter`, `shuttle`. | Dashed edge, blue (`style=dashed, color=blue`). |
| **4D (Time Travel / Eras)** | Give each **place + era** its own distinct node (e.g., `london_1888` versus `london_2045`). Group each era in a `subgraph cluster_year_...`. | Direction: `PAST`, `FUTURE`. Mode: `time_gate`, `chrono_jump`, `cryosleep`. Record temporal delta (`delta="+157y"`), energy cost, paradox lock, or one-way status. | Dotted/bold edge, crimson (`style=dotted, color=crimson, penwidth=2`). |

**Critical 4D rule:** never reuse one node for a city across two time periods when time travel occurs. Separate node IDs such as `manor_1815` and `manor_1995` guarantee you cannot accidentally walk from a burned-down wing into an intact library without explicitly traversing a temporal edge.

Keep a **Node Gazetteer** in `01-story-bible.md`, keyed by each exact `node_id`, holding sensory details, lighting, architecture, climate, and landmarks so the DOT file stays concise and easy to traverse.

See [Story Map](story-map.md) for the DOT schema, a complete working 1892/2028 example, rendering options, and the full graph traversal protocol.

### 2.3 Important Objects, Factions & Material Culture

- **Objects / Artifacts:** Name, description, weight or size (travel limits matter), function, current holder or node location, and constraints. Track custody chronologically so items never duplicate or teleport.
- **Factions & Institutions:** Goals, resources, territory (`node_id`s), rivalries, and legal jurisdictions.
- **Material Culture:** Currency, weapons, lighting, medicine, and **communication speed**. Letters, telegraph, radio, and rumor determine how fast information travels, separately from how fast characters travel.

### 2.4 World Rules (Science, Magic & Time-Travel Logic)

Spell out testable laws to prevent *deus ex machina* and logical violations:

- **Capabilities:** Exactly what technology, magic, or temporal mechanics *can* do.
- **Hard Limits:** Explicit impossibilities that will never be bent for plot convenience.
- **Costs & Failure Modes:** Energy, rare materials, physical toll, cooldowns, side effects, legal risk, or paradox rules. For 4D stories, decide whether the timeline is fixed, branching, or mutable.
- **Anti–*Deus Ex Machina* Pact:** Any rule, object, shortcut edge, or hidden passage used to solve the climax **must** be seeded and demonstrated earlier.

### 2.5 Master Timeline of Events & Impact

Cross-reference every major event against both **date/time** and **`node_id`**:

| Timestamp / Era | Event | Characters & `node_id` | Source Basis (Doc vs. Invented) | Cause | Long-Term Impact |
| :--- | :--- | :--- | :--- | :--- | :--- |
| *1892-10-14 08:00* | *Ledger stolen* | *Clara; `harbor_1892`* | *Invented (Gap)* | *Dock debt default* | *Forces flight east to `manor_foyer_1892`* |

For **4D (time-travel)** stories, maintain two clocks if needed: **World Time** (the era timestamp) and **Subjective Time** (each traveler's personal elapsed age or sequence).

### 2.6 Anachronism & Continuity Watchlist

Create a short "Forbidden Elements" list:

- **Historical / Literary:** Out-of-era foods, tools, medical ideas, slang, or modern attitudes.
- **Revisionist:** Names, iconic lines, unique world terms, and plot beats from the copyrighted starting work.
- **Speculative:** Real-world idioms or unapproved shortcuts that bypass `02-story-map.dot`.

**Step 2 deliverables:** a populated `01-story-bible.md` (characters, gazetteer, objects, factions, rules, timeline, watchlist) and a syntactically valid `02-story-map.dot` whose nodes cover every place used by the outline. Validate routes and rendering before moving on.

---

## Step 3: Build the Chapter Outline (`03-chapter-outline.md`)

Draft a structural blueprint—**not prose yet**. The outline turns canon into a causal sequence of chapters with explicit routes, POVs, word targets, and continuity links.

How to do this step: [Plot & Outline](plot-and-outline.md).

### 3.1 Choose Typical Scale & Chapter Targets

| Category | Total words | Chapters | Words / chapter |
| :--- | :---: | :---: | :---: |
| Thriller / Fast Mystery / Commercial | 70,000 – 90,000 | 30 – 45 | 1,800 – 2,500 |
| Historical / Literary / Revisionist | 80,000 – 100,000 | 20 – 32 | 2,500 – 4,000 |
| Sci-Fi / Fantasy (Standalone) | 85,000 – 115,000 | 25 – 38 | 2,500 – 3,800 |
| Epic Speculative / Multi-POV | 110,000 – 150,000 | 35 – 50 | 2,800 – 4,200 |

### 3.2 Anchor the Macro-Structure

Use a causal arc such as **Three-Act Structure**, driven by *"therefore / but"*, never *"and then"*:

- **Act I (~25%):** Status quo → **Inciting Incident** → **Plot Point 1** (protagonist commits).
- **Act II (~50%):** Rising obstacles → **Midpoint** (revelation or reversal raising stakes) → escalating counter-pressure → **All Is Lost / Dark Night**.
- **Act III (~25%):** **Plot Point 2** (plan forged from earlier setups) → **Climax** (decisive conflict using established rules) → **Resolution** (new equilibrium).

### 3.3 Chapter Outline Template

Include explicit graph tags in every chapter entry:

- **Chapter # & Working Title**
- **Target Word Count:** e.g., `3,000` words
- **Timeline Stamp:** Start date/time → end date/time
- **POV Character**
- **Graph Route:** `start_node -> [edge mode] -> ... -> end_node` *(cumulative travel time)*
- **Chapter Objective:** What the POV character wants right now.
- **Core Beats (3–6 bullets):** Actions, conflicts, revelations, and dialogue *topics*.
- **Chapter Turn / Outcome:** How the situation shifts by the final line.
- **Continuity & Rule Links:** Keys or items carried, access restrictions checked, rules planted or paid off.

### 3.4 Pre-Draft Blueprint Audit

Before drafting Chapter 1:

1. Verify chapter word targets sum to your total goal and the act proportions feel balanced.
2. Trace **every** chapter's Graph Route on `02-story-map.dot`—confirm every edge exists, the mode fits the era and technology, and elapsed travel time fits between timeline stamps.
3. Confirm no hidden node, weapon, or rule appears abruptly in Act III without prior setup.
4. Check that every subplot ties back to and resolves cleanly with the main arc.

**Step 3 deliverable:** a complete `03-chapter-outline.md` that passes the pre-draft blueprint audit.

---

## Step 4: Draft Chapters Systematically

Draft each chapter in `chapters/chXX.md` using clean Markdown (`# Chapter Title`, `***` for scene breaks, italics for emphasis).

How to do this step: [Drafting](drafting.md). For POV control, prose rhythm, dialogue, and style sheets, see [Voice & Style](voice-and-style.md); for genre-specific voice baselines, see the [Voice Reference](voice-reference.md). For credible fights, injuries, and exhaustion, see the [Physical Stakes Reference](physical-stakes-reference.md).

### 4.1 The Graph Traversal Protocol (For Author & Assistant)

Whenever a character moves—or sends a message or object—between places, run this **6-step check** against `02-story-map.dot` before writing the scene. The full protocol and worksheet are in [Story Map](story-map.md#the-graph-traversal-protocol).

1. **Locate State:** Confirm the character's exact current `node_id` (including era and floor/elevation) and target `node_id`.
2. **Find Valid Path:** Identify a connected sequence of directed edges (`A -> B -> C`). **Do not invent unlisted shortcuts.** If a new route is truly needed, add it to `02-story-map.dot` first and check whether it affects earlier chapters.
3. **Check Mode, Access & Constraints:** Confirm the character actually has the required transport mode, key or clearance (`access`), energy or battery (`cost`), and stays under weight and era limits (`limit`).
4. **Sum Duration & Flip Conditions:** Add up every edge's `time` attribute along the path; factor in weather, injuries, fatigue, or darkness. Use the exact `dir_axis` printed on the traversed edge (e.g., `E`, `DOWN`, `PAST`). When reversing a route later, verify the opposite edge's direction and duration (`N` ↔ `S`, `UP` ↔ `DOWN`, `PAST` ↔ `FUTURE`).
5. **Check Information Speed Separately:** If a letter, courier, signal, or radio message crosses nodes instead of a character, check whether the message obeys the setting's communication speed.
6. **Translate Graph Logic Into Verbal Prose:** Give readers concrete, body-anchored orientation—never dump raw coordinates. Use sightlines, weather, slope, landmarks (2D); stair counts, air pressure, temperature, vertical cues (3D); sensory discontinuity, decay, light or calendar markers (4D).

### 4.2 Drafting Rhythm

- **Pre-Chapter Briefing:** Re-read the chapter outline entry, target word count, closing paragraph of the previous chapter, relevant character profiles, and `node_id` gazetteer notes.
- **Scene / Sequel Structure:**
  - *Scene:* Goal → Conflict → Outcome/Disaster ("Yes, but…" / "No, and furthermore…").
  - *Sequel:* Reaction → Dilemma (filtered through character flaws and values) → Decision (the next scene's goal).
- **Maintain Momentum:** Keep moving toward your chapter word target. Flag uncertain details inline (e.g., `[VERIFY: carriage speed in mud]`) rather than stalling.
- **Drift Log:** If drafting yields a stronger idea that alters a character trait, route, item, or event, immediately update `01-story-bible.md`, `02-story-map.dot`, and downstream outline entries, recording the change so contradictions never pile up.

**Step 4 deliverable:** drafted chapters in `chapters/`, with every new canon decision written back to the story bible, map, outline, and drift log.

---

## Step 5: Revise & Polish in Dedicated Passes

Execute four focused passes, from largest scale to smallest. The full checklists, audit tables, and build recipes are in the [Revision guide](revision.md).

### Pass 1: Developmental & Structural Edit

- Does Chapter 1 hook immediately and establish setting, voice, and stakes?
- Does every chapter turn meaningfully by its ending? Cut, merge, or reorder sagging stretches.
- Do stakes escalate through Act II and culminate in a character-driven, rule-compliant climax?
- Resolve all `[VERIFY]` placeholders and check subplots and theme.

### Pass 2: Story Bible, Graph Traversal & Continuity Audit

Audit the full manuscript systematically against all reference files:

- **Graph & Route Audit:** Re-trace every journey, chase, floor change, and time jump against `02-story-map.dot`. Catch flipped compass directions, uphill/downhill duration slips, impossible transport modes, broken weight or access limits, and teleporting characters.
- **Optional Structural Sanity Check:** Render `02-story-map.dot` to SVG and visually scan for disconnected orphan nodes, missing return edges, or inconsistent cluster eras.
- **Character Audit:** Check personality consistency, hard boundaries, knowledge leaks, and distinct voices.
- **Timeline & Inventory Audit:** Verify dates, elapsed travel totals, healing times, object custody, and (for 4D stories) subjective versus world time.
- **Rules, Anachronism & Source Audit:** Check for *deus ex machina*, anachronisms, historical errors, and (for Revisionist fiction) lingering protected names, phrases, or close beats from the copyrighted starting work.

### Pass 3: Scene-Level & Line Edit (Prose Craft)

- Clarify blocking and spatial transitions so any reader can picture movement from words alone.
- Dramatize major turns; summarize routine stretches along long graph edges concisely.
- Cut filter words (*he saw, she felt, it seemed*), redundant adverbs, repetitive phrasing, and blunt exposition.
- Strengthen sensory texture, dialogue subtext, and sentence rhythm (read key scenes aloud).
- Check POV control, tense consistency, and distinct character voices.

### Pass 4: Copyedit, Proofread & Pandoc Assembly

- Standardize spelling, punctuation, capitalization, names, and invented terminology with a concise style sheet.
- Eliminate POV slips, tense drift, typos, and stray Markdown syntax errors.
- Build the clean manuscript with **Pandoc** (`epub` and `pdf` commands, plus optional editorial-copy graph appendices, are in the [Revision guide](revision.md#pass-4-copyedit-proofread--pandoc-assembly)).

**Step 5 deliverable:** a clean, proofread manuscript in your chosen format, built from the final chapter files.

---

## Quick-Reference Workflow Summary

1. **Scope:** Pick input (Documents vs. Idea-Only) → pick type (Historical / Literary / Speculative / Revisionist) → write `00-project-charter.md`.
2. **Analyze & map:** Build `01-story-bible.md` (characters, gazetteer, objects, rules, timeline, watchlist) + `02-story-map.dot` (weighted directed multigraph encoding 2D planar, 3D vertical, and 4D temporal nodes and edges).
3. **Architect:** Set word and chapter targets → map a causal structure → write `03-chapter-outline.md` with explicit `node_id` route tags (no prose yet) → audit routes and timeline.
4. **Draft:** Write Markdown chapters using Scene/Sequel rhythm → run the 6-step Graph Traversal Protocol on every movement → keep descriptions verbal and update the Drift Log.
5. **Polish & build:** Pass 1 (structure) → Pass 2 (graph, continuity, rules, and anachronism audit) → Pass 3 (line edit) → Pass 4 (copyedit, proofread, Pandoc build).

---

## Where to Go When You're Stuck

| Situation | Start with |
| :--- | :--- |
| Premise or goals are vague | [Project Charter](project-charter.md) |
| Genre expectations, length, or reader promises are unclear | [Genre Reference](genre-reference.md) |
| A character feels flat, inconsistent, or interchangeable | [Characters](characters.md), [Personality Reference](personality-reference.md), [Character Elements Reference](character-elements-reference.md) |
| World rules or daily-life texture feel thin | [Setting & Worldbuilding](setting-and-worldbuilding.md), [Setting Details Reference](setting-details-reference.md) |
| Travel, floors, eras, or timeline contradict each other | [Story Map](story-map.md), [Story Bible](story-bible.md) |
| The outline sags, chapters don't turn, or subplots drift | [Plot & Outline](plot-and-outline.md) |
| A scene won't move or the prose sounds flat | [Drafting](drafting.md), [Voice & Style](voice-and-style.md), [Voice Reference](voice-reference.md) |
| A fight, wound, or chase lacks credibility or cost | [Physical Stakes Reference](physical-stakes-reference.md) |
| Revision is overwhelming or the build is broken | [Revision](revision.md) |

---

## All Documents in This System

**Step guides**

- [Project Charter](project-charter.md) — how to scope the project and fill `00-project-charter.md`
- [Story Bible](story-bible.md) — how to analyze sources and maintain canon, gazetteer, timeline, watchlist, and drift log
- [Characters](characters.md) — how to build consistent, pressure-tested characters
- [Setting & Worldbuilding](setting-and-worldbuilding.md) — how to build settings, rules, factions, and material culture
- [Story Map](story-map.md) — how to write, maintain, render, and traverse `02-story-map.dot`
- [Plot & Outline](plot-and-outline.md) — how to design the causal arc and fill `03-chapter-outline.md`
- [Drafting](drafting.md) — how to draft chapters, scenes, and movement from the outline
- [Voice & Style](voice-and-style.md) — how to control POV, voice, dialogue, rhythm, and style sheets
- [Revision](revision.md) — how to run the four revision passes and assemble the manuscript

**Reference guides**

- [Genre Reference](genre-reference.md) — genres, subgenres, forms, and reader promises
- [Personality Reference](personality-reference.md) — personality styles: drives, voice tells, stress patterns, and story uses
- [Character Elements Reference](character-elements-reference.md) — archetypes, advantages, limitations, flaws, skills, kit, and capability calibration
- [Setting Details Reference](setting-details-reference.md) — era-based material-culture banks, species, and anachronism checks
- [Physical Stakes Reference](physical-stakes-reference.md) — fights, injuries, fatigue, illness, aging, beasts, and monsters
- [Voice Reference](voice-reference.md) — genre voice composites, prose variables, and voice-study exercises
