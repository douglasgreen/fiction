# A Systematic Step-by-Step Guide to Writing Fiction (With Graph-Based Story Mapping)

This guide outlines a repeatable workflow for planning, drafting, and polishing a full-length novel in **Markdown** using **Pandoc**, whether you are starting from source documents or an original story idea. It stops at a finished manuscript (publication is excluded).

Instead of relying on hard-to-draw, hard-to-parse pictorial maps, spatial and temporal consistency is enforced through a **text-based graph map**—a plain-text file containing **nodes** (places), **edges** (routes and modes of transport), and **edge descriptions** (distance, direction, speed, duration, and rules). Your prose remains the primary way readers navigate the world, while both you and any AI/chatbot assistant can traverse the graph logically to prevent impossible travel or directional contradictions. Using Linux tools like **Graphviz**, the same plain-text graph can optionally be rendered into a clean reference drawing during Pandoc builds.

---

## Recommended File Layout & Toolchain

Keep the project in a single plain-text folder:

```text
my-novel/
├── 00-project-charter.md     # Type, goals, POV, tense, target word count
├── 01-story-bible.md         # Characters, objects, world rules, timeline, watchlist
├── 02-story-map.dot          # Weighted directed multigraph (nodes & edges)
├── 03-chapter-outline.md     # Chapter targets, beats, and graph route markers
├── chapters/
│   ├── ch01.md
│   ├── ch02.md
│   └── ...
└── manuscript.pdf / .epub    # Built via Pandoc
```

**Core Linux Tools:**
* **Pandoc** (`pandoc`) for converting Markdown into PDF, EPUB, DOCX, or HTML.
* **Graphviz** (`dot`, from the `graphviz` package) for optionally rendering `02-story-map.dot` into SVG, PNG, or PDF—zero heavy dependencies.
* *(Optional)* **`diagram.lua`** from `pandoc-ext/diagram` if you want fenced ```` ```dot ```` code blocks inside Markdown rendered automatically during Pandoc conversion.

---

## Step 1: Classify the Project & Define Your Goals

Record your decisions in `00-project-charter.md` before analyzing documents or building the map.

### 1.1 Determine Your Starting Material
* **Document-Based:** You begin with a specific set of source documents (historical records, literature, myths, lore notes, or copyrighted reference works).
* **Idea-Only:** You have no source documents—only a core idea or premise. *(In Step 2, you will run the exact same analytical workflow, inventing facts instead of extracting them.)*

### 1.2 Identify the Fiction Type

| Type | Source Material | Rules for Adaptation & Invention |
| :--- | :--- | :--- |
| **Historical** | Real historical records, biographies, letters, or chronicles. | Keep real people, dates, geography, and major outcomes faithful. Embellishment is allowed for private dialogue, minor connective characters, and internal motives, provided it introduces no contradictions or anachronisms. |
| **Literary** | Existing public-domain literature, folklore, or mythology. | Characters and plots are largely invented, grounded in the themes, archetypes, or moral worlds of the source texts. Decide upfront which canonical beats stay fixed and which are subverted. |
| **Speculative** | Lore notes, worldbuilding docs, or original concepts (Sci-Fi / Fantasy). | People, plots, and worlds are invented and governed by explicit physical, technological, magical, or sociological rules. Internal logic replaces real-world realism. |
| **Revisionist** | Existing copyrighted works used purely as a springboard. | Borrow only high-level genre, tone, and general conflict type. Replace **all** protected names, characters, settings, plot sequences, and distinctive phrasing with an entirely original story of the same general kind. |
| **Original (Idea-Only)** | None—just a premise or "what if?" | Build the same rigorous canon, character profiles, rules, timeline, and graph map from scratch in Step 2. |

### 1.3 Define Core Project Goals
* **Premise / Logline (1–2 sentences):** Protagonist, goal, opposition, and stakes.
* **Subgenre, Tone & Target Audience:** (e.g., grounded historical thriller, bleak gothic fantasy, brisk literary drama).
* **POV & Tense:** Lock this before outlining (e.g., third-person limited past tense, rotating POVs, first-person present).
* **Thematic Question:** The central moral or human tension explored through action.
* **Target Total Word Count:** Choose a realistic benchmark (see Step 3).

---

## Step 2: Analyze Documents & Build the Story Bible

Read every source document carefully and extract—or invent, if Idea-Only—five canonical sections in `01-story-bible.md`, plus the graph map in `02-story-map.dot`. Separate **Hard Facts** (immutable), **Plausible Gaps** (safe for embellishment), and **Contradictions** (resolve once and document).

### 2.1 Characters & Personality Profiles
Establish clear psychological boundaries so characters never contradict themselves, break voice, or exhibit anachronistic attitudes:
* **Identity:** Name, titles/aliases, age, occupation, social rank, origins.
* **Core Psychology:** *Motivation (Want)* vs. *Deeper Deficit (Need)*; 2–3 consistent *Virtues*; 2–3 consistent *Flaws/Blind Spots*.
* **Hard Boundaries:** What they will **never** do—or the exact pressure required to break them.
* **Stress Response & Habits:** Behavior under danger or conflict (withdraw, bluff, attack, calculate, deflect).
* **Knowledge & Era Boundaries:** What they know, what they wrongly assume, and what ideas/slang/ethics they *cannot* possess given their era, rank, and culture.
* **Voice:** Sentence rhythm, diction, formality, and subtle verbal habits.
* **Arc & Relationships:** Starting stance toward other major characters and intended evolution across the novel.

### 2.2 The Graph-Based Story Map (`02-story-map.dot`)

#### What Kind of Graph Should You Use?
Use a **weighted, labeled, directed multigraph** (stored as **Graphviz DOT**):
* **Directed (`->`):** Travel is frequently asymmetric. Going *uphill* takes longer than *downhill*; sailing *upstream* is slower than *downstream*; a cliffside drop, security gate, or time rift may be one-way; and the return direction label flips (*North* becomes *South*, *Up* becomes *Down*, *Future* becomes *Past*).
* **Multigraph:** Two places can have **multiple distinct edges** connecting them—for example, traveling from London to Paris by *ferry/carriage* vs. *steamship* vs. *plane*, or moving between floors via *main stairs* vs. *service dumbwaiter*.
* **Weighted & Labeled:** Every edge carries structured route metadata: **direction**, **mode**, **distance**, **speed/duration**, and **conditions/access restrictions**.

> **Why Graphviz DOT over Mermaid or YAML?**
> Graphviz DOT (`dot`) is natively packaged on Linux, handles multigraphs and nested clusters effortlessly, renders cleanly via Pandoc or CLI, ignores custom attributes without throwing errors (letting you store machine-readable metadata right on the edge), and reads clearly as plain text so a chatbot can trace routes directly without parsing coordinates or pixels. *(Mermaid works as an alternative if you already use it, though DOT layouts handle dense weighted multigraphs better.)*

#### Encoding 2D, 3D, and 4D Connections in a Flat Text Graph
Although the rendered drawing sits on a 2D sheet, you encode higher dimensions cleanly using **node IDs, cluster groupings, edge styles, and explicit axis attributes**:

| Dimension | How to Model Nodes | How to Model Edges | Visual Style (Optional Render) |
| :--- | :--- | :--- | :--- |
| **2D (Planar Surface)** | Regions, cities, streets, ports, islands (`x_rel`, `y_rel`, or region cluster). | Direction: `N`, `NE`, `E`, `SE`, `S`, `SW`, `W`, `NW`, `upriver`, `downriver`. Mode: `foot`, `horse`, `carriage`, `car`, `rail`, `ship`, `plane`. | **Solid edge**, black/slate (`style=solid`). |
| **3D (Vertical / Altitude)** | Add elevation/level tags (`level=-1`, `level=0`, `level=3`, `orbit`). Group rooms of a building or strata inside a `subgraph cluster_...` | Direction: `UP`, `DOWN`, `ASCEND`, `DESCEND`. Mode: `stairs`, `ladder`, `elevator`, `rope`, `helicopter`, `shuttle`. | **Dashed edge**, blue (`style=dashed, color=blue`). |
| **4D (Time Travel / Eras)** | Give each **Place + Era** its **own distinct node** (e.g., `london_1888` vs. `london_2045`)! Group each era inside a `subgraph cluster_year_...` | Direction: `PAST`, `FUTURE`. Mode: `time_gate`, `chrono_jump`, `cryosleep`. Record temporal delta (`delta="+157y"`), energy cost, paradox lock, or one-way status. | **Dotted/bold edge**, crimson (`style=dotted, color=crimson, penwidth=2`). |

**Critical 4D Modeling Rule:** Never reuse a single node for a city across two time periods if time travel occurs. Giving `manor_1815` and `manor_1995` separate node IDs guarantees you cannot accidentally walk from a burned-down 1995 wing into an intact 1815 library without explicitly traversing a 4D temporal edge.

#### Working Example (`02-story-map.dot`)

```dot
digraph StoryMap {
    rankdir=LR;
    node [shape=box, style=rounded, fontname="Helvetica"];
    edge [fontname="Helvetica", fontsize=9];

    // ---------- ERA: 1892 (Baseline) ----------
    subgraph cluster_1892 {
        label="ERA: 1892";
        style=filled;
        color="#e8e8e8";

        harbor_1892  [label="Port Harbor\n(1892 | Elev: 0m)"];
        city_1892    [label="Lower Market\n(1892 | Elev: 15m)"];

        subgraph cluster_manor_1892 {
            label="Blackwood Manor (1892)";
            style=dashed;
            color="#999999";

            manor_foyer_1892  [label="Manor Foyer\n(1892 | Floor 1)"];
            manor_attic_1892  [label="Manor Attic\n(1892 | Floor 3)"];
            manor_cellar_1892 [label="Manor Cellar\n(1892 | Level -1)"];
        }
    }

    // ---------- ERA: 2028 (Future) ----------
    subgraph cluster_2028 {
        label="ERA: 2028";
        style=filled;
        color="#dce6f1";

        manor_ruins_2028 [label="Blackwood Ruins\n(2028 | Level -1)"];
        airport_2028     [label="Regional Airport\n(2028 | Elev: 40m)"];
        capital_2028     [label="Capital City\n(2028 | Elev: 25m)"];
    }

    // ---------- 2D EDGES (Horizontal Travel / Multigraph) ----------
    harbor_1892 -> city_1892 [
        label="N | foot | 1.5 mi | 30 min (uphill)",
        dir_axis="N", mode="foot", dist="1.5 mi", speed="3 mph", time="30 min"
    ];
    city_1892 -> harbor_1892 [
        label="S | foot | 1.5 mi | 22 min (downhill)",
        dir_axis="S", mode="foot", dist="1.5 mi", speed="4 mph", time="22 min"
    ];
    city_1892 -> manor_foyer_1892 [
        label="E | horse | 6 mi | 60 min (muddy road)",
        dir_axis="E", mode="horse", dist="6 mi", speed="6 mph", time="60 min"
    ];
    city_1892 -> manor_foyer_1892 [
        label="E | carriage | 6 mi | 75 min",
        dir_axis="E", mode="carriage", dist="6 mi", speed="4.8 mph", time="75 min"
    ];
    manor_foyer_1892 -> city_1892 [
        label="W | horse | 6 mi | 55 min",
        dir_axis="W", mode="horse", dist="6 mi", speed="6.5 mph", time="55 min"
    ];
    manor_ruins_2028 -> airport_2028 [
        label="NW | car | 28 mi | 35 min (highway)",
        dir_axis="NW", mode="car", dist="28 mi", speed="48 mph", time="35 min"
    ];
    airport_2028 -> capital_2028 [
        label="NE | plane | 420 mi | 65 min (flight)",
        dir_axis="NE", mode="plane", dist="420 mi", speed="390 mph", time="65 min"
    ];

    // ---------- 3D EDGES (Vertical Travel) ----------
    manor_foyer_1892 -> manor_attic_1892 [
        label="UP | stairs | 2 floors | 2 min",
        style=dashed, color=blue,
        dir_axis="UP", mode="stairs", dist="2 floors", time="2 min"
    ];
    manor_attic_1892 -> manor_foyer_1892 [
        label="DOWN | stairs | 2 floors | 1 min",
        style=dashed, color=blue,
        dir_axis="DOWN", mode="stairs", dist="2 floors", time="1 min"
    ];
    manor_foyer_1892 -> manor_cellar_1892 [
        label="DOWN | stone steps | 1 level | 1 min (locked)",
        style=dashed, color=blue,
        dir_axis="DOWN", mode="stairs", dist="1 level", time="1 min", access="brass_key"
    ];
    manor_cellar_1892 -> manor_foyer_1892 [
        label="UP | stone steps | 1 level | 1 min",
        style=dashed, color=blue,
        dir_axis="UP", mode="stairs", dist="1 level", time="1 min"
    ];

    // ---------- 4D EDGES (Time Travel) ----------
    manor_cellar_1892 -> manor_ruins_2028 [
        label="FUTURE | chrono_arch | +136 yrs | instant\n(cost: 1 battery; 2-way)",
        style=dotted, color=crimson, penwidth=2,
        dir_axis="FUTURE", mode="chrono_arch", delta="+136y", time="0 min", cost="1_cell"
    ];
    manor_ruins_2028 -> manor_cellar_1892 [
        label="PAST | chrono_arch | -136 yrs | instant\n(cost: 1 battery; max 150 kg)",
        style=dotted, color=crimson, penwidth=2,
        dir_axis="PAST", mode="chrono_arch", delta="-136y", time="0 min", cost="1_cell", limit="150kg"
    ];
}
```

*(Companion Note Block: Keep a short **Node Gazetteer** in `01-story-bible.md` keyed by each exact `node_id`—e.g., `harbor_1892`—holding sensory details, lighting, architecture, climate, and landmarks so the DOT file stays concise and easy to traverse.)*

#### Optional Linux & Pandoc Rendering
Even if your final book contains no illustrations, rendering the working graph helps catch typos or orphan nodes:

* **Standalone Linux Command (Reference Image):**
  ```bash
  dot -Tsvg 02-story-map.dot -o working-map.svg
  ```
  *(Or `-Tpng` / `-Tpdf`. For very large, dense 2D geographic networks, try `neato` or `sfdp` instead of `dot`.)*

* **Option A: Include Pre-Rendered Map in Pandoc (Keep Book Flexible):**
  Put `![Working Route Map](working-map.svg)` inside a separate appendix or author-notes Markdown file so you can easily include or omit it during builds.

* **Option B: Embed DOT Directly in Markdown via Pandoc Lua Filter:**
  Download `diagram.lua` from `pandoc-ext/diagram`, place your DOT block inside a fenced block (```` ```{.dot caption="Story Route Graph"} ````), and compile with:
  ```bash
  pandoc --lua-filter=diagram.lua 03-story-map.md -o working-map.pdf
  ```
  For the final reader-facing novel, simply exclude the map file from the `pandoc` input list.

### 2.3 Important Objects, Factions & Material Culture
* **Objects/Artifacts:** Name, description, weight/size (matters for travel limits), function, current holder/node location, and constraints. Track custody chronologically so items never duplicate or teleport.
* **Factions & Institutions:** Goals, resources, territory (`node_id`s), rivalries, and legal jurisdictions.
* **Material Culture:** Currency, weapons, lighting, medicine, communication speed (letters vs. telegraph vs. radio—which dictates information travel time separately from character travel time!).

### 2.4 World Rules (Science, Magic & Time-Travel Logic)
Spell out testable laws to prevent *deus ex machina* and logical violations:
* **Capabilities:** Exactly what technology, magic, or temporal mechanics *can* do.
* **Hard Limits:** Explicit impossibilities that will never be bent for plot convenience.
* **Costs & Failure Modes:** Energy, rare materials, physical toll, cooldowns, side effects, legal risk, or paradox rules (for 4D stories: fixed timeline vs. branching vs. mutable ripple rules).
* **Anti–*Deus Ex Machina* Pact:** Any rule, object, shortcut edge, or hidden passage used to solve the climax **must** be seeded and demonstrated earlier.

### 2.5 Master Timeline of Events & Impact
Cross-reference every major event against both **date/time** and **`node_id`**:

| Timestamp / Era | Event | Characters & `node_id` | Source Basis (Doc vs. Invented) | Cause | Long-Term Impact |
| :--- | :--- | :--- | :--- | :--- | :--- |
| *1892-10-14 08:00* | *Ledger stolen* | *Clara; `harbor_1892`* | *Invented (Gap)* | *Dock debt default* | *Forces flight east to `manor_foyer_1892`* |

For **4D (time-travel)** stories, maintain **two** columns if needed: **World Time** (the era timestamp) and **Subjective Time** (each traveler's personal elapsed age/sequence).

### 2.6 Anachronism & Continuity Watchlist
Create a short "Forbidden Elements" list:
* **Historical / Literary:** Out-of-era foods, tools, medical ideas, slang, or modern attitudes.
* **Revisionist:** Names, iconic lines, unique world terms, and plot beats from the copyrighted starting work.
* **Speculative:** Real-world idioms or unapproved shortcuts bypassing `02-story-map.dot`.

---

## Step 3: Build the Chapter Outline (`03-chapter-outline.md`)

Draft a structural blueprint—**not prose yet**.

### 3.1 Choose Typical Scale & Chapter Targets

| Category | Total Words | Chapters | Words / Chapter |
| :--- | :---: | :---: | :---: |
| Thriller / Fast Mystery / Commercial | 70,000 – 90,000 | 30 – 45 | 1,800 – 2,500 |
| Historical / Literary / Revisionist | 80,000 – 100,000 | 20 – 32 | 2,500 – 4,000 |
| Sci-Fi / Fantasy (Standalone) | 85,000 – 115,000 | 25 – 38 | 2,500 – 3,800 |
| Epic Speculative / Multi-POV | 110,000 – 150,000 | 35 – 50 | 2,800 – 4,200 |

### 3.2 Anchor the Macro-Structure
Use a causal arc (such as the **Three-Act Structure**) driven by *"therefore / but"*, never *"and then"*:
* **Act I (~25%):** Status quo → **Inciting Incident** → **Plot Point 1** (protagonist commits).
* **Act II (~50%):** Rising obstacles → **Midpoint** (revelation/reversal raising stakes) → escalating counter-pressure → **All Is Lost / Dark Night**.
* **Act III (~25%):** **Plot Point 2** (plan forged from earlier setups) → **Climax** (decisive conflict using established rules) → **Resolution** (new equilibrium).

### 3.3 Chapter Outline Template
Include explicit graph tags in every chapter entry:

* **Chapter # & Working Title**
* **Target Word Count:** (e.g., `3,000` words)
* **Timeline Stamp:** Start date/time → End date/time
* **POV Character**
* **Graph Route:** `start_node -> [edge mode] -> ... -> end_node` *(cumulative travel time)*
* **Chapter Objective:** What the POV character wants right now.
* **Core Beats (3–6 bullet points):** Actions, conflicts, revelations, and dialogue *topics*.
* **Chapter Turn / Outcome:** How the situation shifts by the final line.
* **Continuity & Rule Links:** Keys/items carried, access restrictions checked, rules planted or paid off.

### 3.4 Pre-Draft Blueprint Audit
Before drafting Chapter 1:
1. Verify chapter word targets sum to your total goal and act proportions feel balanced.
2. Trace **every** chapter's `Graph Route` on `02-story-map.dot`—confirm every edge exists, mode fits the era/tech, and elapsed travel time fits between timeline stamps.
3. Confirm no hidden node, weapon, or rule appears abruptly in Act III without prior setup.
4. Check that all subplots tie back to and resolve cleanly with the main arc.

---

## Step 4: Draft Chapters Systematically (With Graph Traversal)

Draft each chapter in `chapters/chXX.md` using clean Markdown (`# Chapter Title`, `***` for scene breaks, italics for emphasis).

### 4.1 The Graph Traversal Protocol (For Author & Chatbot)
Whenever a character moves—or sends a message/object—between places, run this **6-step check** against `02-story-map.dot` before writing the scene:

1. **Locate State:** Confirm the character's exact current `node_id` (including era and floor/elevation) and target `node_id`.
2. **Find Valid Path:** Identify a connected sequence of directed edges (`A -> B -> C`). **Do not invent unlisted shortcuts.** If a new route is truly needed, add it to `02-story-map.dot` first and check whether it affects earlier chapters.
3. **Check Mode, Access & Constraints:** Confirm the character actually has the required transport mode, key/clearance (`access`), energy/battery (`cost`), and stays under weight/era limits (`limit`).
4. **Sum Duration & Flip Conditions:** Add up every edge's `time` attribute along the path; factor in weather, injuries, fatigue, or darkness. Use the exact `dir_axis` printed on the traversed edge (e.g., `E`, `DOWN`, `PAST`). When reversing a route later, verify the opposite edge's direction and duration (`N` ↔ `S`, `UP` ↔ `DOWN`, `PAST` ↔ `FUTURE`).
5. **Check Information Speed Separately:** If a letter, courier, or radio message crosses nodes instead of a character, check whether the message edge obeys historical/speculative communication speed.
6. **Translate Graph Logic Into Verbal Prose:** Give readers concrete, body-anchored orientation—never dump raw coordinates:
   * *2D:* Sightlines, wind/sun bearing, road slope, landmarks (*"She rode west past the soaked market stalls, the harbor breeze at her back"*).
   * *3D:* Vertical cues, stair counts, air pressure, temperature shifts (*"Two flights down, the damp cellar air smelled of lime and coal ash"*).
   * *4D:* Sensory discontinuity, environmental decay, light/calendar markers (*"The brass arch hummed once; the oil lanterns vanished, replaced by cold LED shadows and crumbled stone"*).

### 4.2 Drafting Rhythm
* **Pre-Chapter Briefing:** Re-read the chapter outline entry, target word count, closing paragraph of the previous chapter, relevant character profiles, and `node_id` gazetteer notes.
* **Scene / Sequel Structure:**
  * *Scene:* Goal → Conflict → Outcome/Disaster ("Yes, but…" / "No, and furthermore…").
  * *Sequel:* Reaction → Dilemma (filtered through character flaws/values) → Decision (next Scene's Goal).
* **Maintain Momentum:** Keep moving toward your chapter word target. Flag uncertain details inline (e.g., `[VERIFY: carriage speed in mud]`) rather than stalling.
* **Drift Log:** If drafting yields a stronger idea that alters a character trait, route, item, or event, immediately update `01-story-bible.md`, `02-story-map.dot`, and downstream outline entries, logging the change so contradictions never pile up.

---

## Step 5: Revise & Polish in Dedicated Passes

Execute four focused passes from largest scale to smallest:

### Pass 1: Developmental & Structural Edit
* Does Chapter 1 hook immediately and establish setting, voice, and stakes?
* Does every chapter turn meaningfully by its ending? Cut, merge, or reorder sagging stretches.
* Do stakes escalate through Act II and culminate in a character-driven, rule-compliant climax?
* Resolve all `[VERIFY]` placeholders.

### Pass 2: Story Bible, Graph Traversal & Continuity Audit
Audit the full manuscript systematically against all reference files:
* **Graph & Route Audit:** Re-trace **every** journey, chase, floor change, and time jump against `02-story-map.dot`. Catch flipped compass directions, uphill/downhill duration slips, impossible transport modes, broken weight/access limits, and teleporting characters.
* **Optional Structural Sanity Check:** Render `02-story-map.dot` to SVG (`dot -Tsvg 02-story-map.dot -o working-map.svg`) and visually scan for disconnected orphan nodes, missing return edges, or inconsistent cluster eras.
* **Character Audit:** Check personality consistency, hard boundaries, knowledge leaks, and distinct voices.
* **Timeline & Inventory Audit:** Verify dates, elapsed travel totals, healing times, object custody, and (for 4D stories) subjective vs. world time.
* **Rules, Anachronism & Source Audit:** Check for *deus ex machina*, anachronisms, historical errors, or (for Revisionist fiction) any lingering protected names, phrases, or close beats from the copyrighted starting work.

### Pass 3: Scene-Level & Line Edit (Prose Craft)
* Clarify blocking and spatial transitions so any reader can picture movement effortlessly from words alone.
* Dramatize major turns; summarize routine stretches along long graph edges concisely.
* Cut filter words (*he saw, she felt, it seemed*), redundant adverbs, repetitive phrasing, and blunt exposition.
* Strengthen sensory texture, dialogue subtext, and sentence rhythm (read key scenes aloud).

### Pass 4: Copyedit, Proofread & Pandoc Assembly
* Standardize spelling, punctuation, capitalization, names, and invented terminology with a concise style sheet.
* Eliminate POV slips, tense drift, typos, and stray Markdown syntax errors.
* Build your clean manuscript with **Pandoc**:
  ```bash
  pandoc chapters/ch*.md -o my-novel.epub --toc
  # or PDF (with LaTeX / Typst installed):
  pandoc chapters/ch*.md -o my-novel.pdf --toc
  ```
  *(If you want an author/editorial copy containing the rendered route graph, pass an appendix Markdown file referencing `working-map.svg`—or enable `--lua-filter=diagram.lua` for embedded DOT blocks—while keeping the primary novel build purely verbal.)*

---

## Quick-Reference Workflow Summary

1. **Scope:** Pick input (Documents vs. Idea-Only) → Pick Type (Historical / Literary / Speculative / Revisionist) → Write `00-project-charter.md`.
2. **Analyze & Map:** Build `01-story-bible.md` (characters, objects, rules, timeline, watchlist) + `02-story-map.dot` (weighted directed multigraph encoding 2D planar, 3D vertical, and 4D temporal nodes & edges).
3. **Architect:** Set word/chapter targets → Map Three-Act structure → Write `03-chapter-outline.md` with explicit `node_id` route tags (no prose yet) → Audit routes & timeline.
4. **Draft:** Write Markdown chapters using Scene/Sequel rhythm → Run the 6-step Graph Traversal Protocol on every movement → Keep descriptions verbal & update Drift Log.
5. **Polish & Build:** Pass 1 (Structure) → Pass 2 (Graph, Continuity, Rules & Anachronism Audit) → Pass 3 (Line Edit) → Pass 4 (Copyedit, Proofread & Pandoc build).
character-builder-handbook.md
character-personality-types.md
fiction-genres.md
fiction-voices.md
README.md
world-building.md
writing-guide.md
