# Story Map: Building and Traversing the Graph

*Part of the [Fiction Writing System](writing-system.md). Use this guide for Step 2 and Step 4: create `02-story-map.dot`, keep it current, and traverse it before writing every movement, message, floor change, or time jump.*

The story map is a plain-text graph that enforces spatial and temporal consistency. It is **not** a replacement for prose, and readers never see it unless you choose to include a reference drawing in an editorial copy. Its job is to make the world's travel logic explicit enough that you—or an AI assistant—can check it without parsing pixels or coordinates.

## Why a Text Graph?

- **The prose stays primary.** Readers navigate by concrete, body-anchored description, not coordinates.
- **The graph catches contradictions.** Impossible journeys, flipped compass directions, wrong durations, missing return edges, locked doors opened without keys, and characters who teleport between floors all become visible.
- **It is readable by humans and machines.** Plain-text DOT can be inspected, searched, diffed, and traversed step by step.
- **It can be rendered when useful.** Graphviz turns the same file into a visual reference for author sanity checks.

### Why Graphviz DOT?

Graphviz DOT (`dot`) is natively packaged on Linux, handles multigraphs and nested clusters, renders cleanly via CLI or Pandoc, ignores custom attributes without throwing errors—so machine-readable metadata can live right on an edge—and reads clearly as plain text. Mermaid works as an alternative if you already use it, but DOT layouts handle dense weighted multigraphs better.

## What Kind of Graph

Use a **weighted, labeled, directed multigraph**:

- **Directed (`->`):** Travel is often asymmetric. Uphill takes longer than downhill; sailing upstream is slower than downstream; a cliff, security gate, or time rift may be one-way. Return direction labels flip: *North* becomes *South*, *UP* becomes *DOWN*, *PAST* becomes *FUTURE*.
- **Multigraph:** Two places can have multiple edges between them: London to Paris by ferry/carriage, steamship, or plane; a building's floors linked by main stairs, elevator, or service dumbwaiter.
- **Weighted and labeled:** Every edge carries structured route metadata—direction, mode, distance, speed or duration, and conditions or access restrictions.

## Graph Schema

### Node IDs and Naming

Use lowercase, underscore-separated IDs that encode place plus era or level when needed:

- `harbor_1892`, `manor_foyer_1892`, `manor_cellar_1892`
- `airport_2028`, `capital_2028`, `manor_ruins_2028`
- For a non-time-travel story, `manor_attic`, `manor_cellar`, or `harbor_district` is enough.

Rules:

1. Every node has exactly one meaning. Never reuse `manor` for both an intact 1815 house and 1995 ruins.
2. For multi-floor buildings, give each floor or room its own node and group them in a cluster.
3. For 4D stories, group nodes by era in `subgraph cluster_<era>`; the cluster label states the era.
4. Use node attributes such as `label`, `level`, `elev`, `era`, `kind`, or `node_id` for machine-readable checks. Graphviz ignores attributes it does not need for layout.

### Edge Metadata

Use a readable label pattern and keep the machine-readable fields in sync:

```dot
city_1892 -> manor_foyer_1892 [
    label="E | horse | 6 mi | 60 min (muddy road)",
    dir_axis="E", mode="horse", dist="6 mi", speed="6 mph", time="60 min"
];
```

| Attribute | Meaning | Examples |
| :--- | :--- | :--- |
| `label` | Human-readable summary: `direction | mode | distance | time (condition)` | `"UP | stairs | 2 floors | 2 min"` |
| `dir_axis` | Exact direction or temporal axis for this directed edge | `N`, `SE`, `upriver`, `UP`, `DOWN`, `PAST`, `FUTURE` |
| `mode` | Transport or traversal method | `foot`, `horse`, `carriage`, `car`, `rail`, `ship`, `plane`, `stairs`, `elevator`, `time_gate`, `letter` |
| `dist` | Distance, floors, or temporal delta in human terms | `"1.5 mi"`, `"2 floors"`, `"+136y"` |
| `speed` | Assumed speed when useful | `"3 mph"`, `"390 mph"` |
| `time` | Typical duration for the edge | `"30 min"`, `"instant"` |
| `access` | Required key, clearance, or condition | `brass_key`, `night_only`, `tide_low` |
| `cost` | Energy, money, battery, or resource cost | `1_cell`, `2_rations` |
| `limit` | Weight, capacity, or other constraint | `150kg`, `one_rider` |
| `delta` | Temporal displacement for 4D edges | `+136y`, `-136y` |
| `note` | Extra condition or exception | `muddy_road`, `patrolled` |

### 2D, 3D, and 4D Modeling

| Dimension | Nodes | Edges | Optional render style |
| :--- | :--- | :--- | :--- |
| **2D (Planar surface)** | Regions, cities, streets, ports, islands; use relative position or region clusters. | Directions: `N`, `NE`, `E`, `SE`, `S`, `SW`, `W`, `NW`, `upriver`, `downriver`. Modes: `foot`, `horse`, `carriage`, `car`, `rail`, `ship`, `plane`. | Solid edge, black/slate (`style=solid`). |
| **3D (Vertical / altitude)** | Add elevation/level tags (`level=-1`, `level=0`, `level=3`, `orbit`); group rooms or strata in `subgraph cluster_...`. | Directions: `UP`, `DOWN`, `ASCEND`, `DESCEND`. Modes: `stairs`, `ladder`, `elevator`, `rope`, `helicopter`, `shuttle`. | Dashed edge, blue (`style=dashed, color=blue`). |
| **4D (Time travel / eras)** | Give every place-plus-era its own node. Group each era in `subgraph cluster_year_...`. | Directions: `PAST`, `FUTURE`. Modes: `time_gate`, `chrono_jump`, `cryosleep`. Record temporal delta, energy cost, paradox lock, or one-way status. | Dotted/bold edge, crimson (`style=dotted, color=crimson, penwidth=2`). |

**Critical 4D rule:** Never reuse a single node for a place across two time periods when time travel occurs. `manor_cellar_1892` and `manor_ruins_2028` must be separate nodes so no one can accidentally walk from burned ruins into an intact library without traversing a temporal edge.

For 4D stories, coordinate the map with the bible's **World Time** and **Subjective Time** clocks. An edge with `time="0 min"` still crosses `delta="+136y"`; the traveler arrives in a different era even though the trip feels instantaneous.

## Working Example

This example shows two eras, a multigraph with two modes for the same route, asymmetric 2D travel, 3D vertical travel, and 4D time travel.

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

### Companion Node Gazetteer

Keep the sensory detail out of the DOT file. In `01-story-bible.md`, add an entry keyed by each exact `node_id`:

```markdown
### manor_cellar_1892
- **Display name / era:** Blackwood Manor Cellar (1892)
- **Elevation / level:** Level -1
- **Sight:** Low stone vaults, wine racks, iron door behind the coal bin
- **Sound:** Dripping, boiler tick, muffled footsteps above
- **Smell / air:** Lime, coal ash, damp earth
- **Light:** One oil lantern; brass arch casts cold light when active
- **Architecture / landmarks:** Chrono arch set into the east wall
- **Access / security:** Locked; requires `brass_key`
- **Story function:** 4D crossing point; first demonstrated in Chapter 4
```

## Messages, Objects, and Non-Character Travel

If a letter, courier, signal, radio message, or artifact moves between nodes without a character, check its travel separately from character travel. You can model recurring message routes as edges with a non-person mode:

```dot
harbor_1892 -> city_1892 [
    label="N | courier | 1.5 mi | 25 min",
    dir_axis="N", mode="courier", dist="1.5 mi", time="25 min", info="true"
];
```

For simpler needs, keep a communication table in the story bible instead. Either way, information must obey the setting's communication speed and reliability. A message cannot arrive before it was sent, and a character cannot react to news that has not reached their node.

## Optional Rendering and Validation

Even if the final book contains no illustrations, rendering the graph is a fast sanity check for syntax errors, orphan nodes, and missing returns.

**Standalone Linux command:**

```bash
dot -Tsvg 02-story-map.dot -o working-map.svg
```

Use `-Tpng` or `-Tpdf` for other formats. For very large, dense 2D geographic networks, try `neato` or `sfdp` instead of `dot`.

**Option A — include a pre-rendered map in an author/editorial copy:** Put `![Working Route Map](working-map.svg)` in a separate appendix Markdown file and include it only in the editorial build.

**Option B — embed DOT directly in Markdown via Pandoc Lua filter:** Add `diagram.lua` from `pandoc-ext/diagram`, place the DOT block in a fenced block such as ```` ```{.dot caption="Story Route Graph"} ````, and pass `--lua-filter=diagram.lua` during conversion.

For the reader-facing novel, exclude the map and appendix from the Pandoc input list. The prose must stand alone.

**Visual scan checklist:**

- [ ] No isolated orphan nodes unless intentionally unreachable.
- [ ] Every one-way route is deliberate; every expected return has a matching directed edge with the opposite `dir_axis`.
- [ ] Every multigraph mode has a plausible era/technology fit.
- [ ] Access, cost, and limit attributes are attached to the right direction (e.g., the locked door may be locked going down but not coming up, if that is the intent).
- [ ] Era clusters do not mix nodes; 4D edges connect only explicit temporal gateways.

## The Graph Traversal Protocol

Run this **6-step check** whenever a character moves—or sends a message or object—between places, before writing the scene.

### Step 1: Locate State

Confirm the character's exact current `node_id` (including era and floor/elevation) and the target `node_id`. If the previous scene ended in `manor_cellar_1892`, a character cannot begin the next scene in `manor_cellar_1892` if the paragraph before said they fled to `harbor_1892`—unless the route is written.

### Step 2: Find a Valid Path

Identify a connected sequence of directed edges (`A -> B -> C`). Do not invent unlisted shortcuts in prose. If a new route is truly needed, add it to `02-story-map.dot` first and check whether it affects earlier chapters.

### Step 3: Check Mode, Access, and Constraints

Confirm the character actually has the required transport mode, key or clearance (`access`), energy or battery (`cost`), and stays within weight and era limits (`limit`). A route that exists on the map is not automatically available to the character.

### Step 4: Sum Duration and Flip Conditions

Add up every edge's `time` attribute along the path. Factor in weather, injuries, fatigue, darkness, and terrain conditions. Use the exact `dir_axis` printed on the traversed edge (e.g., `E`, `DOWN`, `PAST`). When reversing a route later, verify the opposite edge's direction and duration (`N` ↔ `S`, `UP` ↔ `DOWN`, `PAST` ↔ `FUTURE`). Upstream and downstream, uphill and downhill, and laden and unladen travel may all differ.

### Step 5: Check Information Speed Separately

If a letter, courier, signal, or radio message crosses nodes instead of a character, check whether it obeys the setting's communication speed. Also check whether the recipient is at the destination node when it arrives.

### Step 6: Translate Graph Logic into Verbal Prose

Give readers concrete, body-anchored orientation—never dump raw coordinates or edge labels.

- **2D:** Sightlines, wind, sun bearing, road slope, landmarks. *"She rode west past the soaked market stalls, the harbor breeze at her back."*
- **3D:** Vertical cues, stair counts, air pressure, temperature shifts. *"Two flights down, the damp cellar air smelled of lime and coal ash."*
- **4D:** Sensory discontinuity, environmental decay, light or calendar markers. *"The brass arch hummed once; the oil lanterns vanished, replaced by cold LED shadows and crumbled stone."*

### Route Worksheet

Before drafting a movement-heavy scene, fill a row like this:

| From node | To node | Path (edges/modes) | Access / cost / limit checked | Total time | Depart / arrive | Prose cues |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `city_1892` | `manor_foyer_1892` | `E horse 6 mi` | Horse hired; no key needed; muddy road | 60 min + 10 min mud | 14:00 → 15:10 | Rain-soaked road, manor chimneys, tired horse |

## Updating the Map Safely

1. **Add or change the map first** when a new place, mode, or shortcut is needed. Never smuggle a path into prose and promise to update later.
2. **Check earlier chapters** for contradictions before accepting the change. A newly added bridge in Chapter 12 may make an earlier barricade impossible.
3. **Check return paths.** If travel is possible, is the reverse possible? If not, why not? Mark one-way edges explicitly so the restriction is visible.
4. **Update every companion record:** gazetteer entry for new nodes, timeline for travel times, chapter outline for routes, custody log for carried items, drift log for the change.
5. **Re-validate syntax:** run `dot -Tsvg 02-story-map.dot -o working-map.svg` after edits.

## Map Audit Checklist

- [ ] The DOT file parses without error (`dot -Tsvg` succeeds).
- [ ] Every chapter's Graph Route traces to a valid directed path.
- [ ] Every travelled edge's `mode` fits the era, technology, and character's access.
- [ ] Duration sums fit between timeline stamps, including stated delays and conditions.
- [ ] Directions on the page flip correctly when a route is reversed; asymmetric durations are deliberate.
- [ ] Required keys, batteries, weight limits, and one-way rules are respected.
- [ ] Message and object travel obey separate communication/custody rules.
- [ ] Every node used in prose has a matching gazetteer entry.
- [ ] The map is kept in sync with the story bible, outline, and drift log.

**Related:** [Story Bible](story-bible.md) · [Drafting](drafting.md) · [Revision](revision.md) · [Fiction Writing System](writing-system.md)
