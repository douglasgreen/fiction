# Story Bible: The Single Source of Truth for Canon

*Part of the [Fiction Writing System](writing-system.md). Use this guide for Step 2: build and maintain `01-story-bible.md`. Pair it with [Characters](characters.md), [Setting & Worldbuilding](setting-and-worldbuilding.md), and [Story Map](story-map.md).*

A story bible is the project's memory. It records what is true in the story, where each fact came from, and what must never happen. Without it, small inventions made in Chapter 4 collide with Chapter 14; objects teleport; characters forget what they know; historical details drift. With it, you can hold a whole novel's canon in a plain-text file and update it when the draft teaches you something new.

## 1. Analyze Sources—or Invent with the Same Rigor

Read every source document once for the whole picture, then again for entries. For Idea-Only projects, run the same pass, but generate the facts instead of extracting them.

### The Three-Column Source Ledger

Sort everything you learn into three categories:

| Category | Meaning | How to handle it |
| :--- | :--- | :--- |
| **Hard Facts** | Verified by the source or deliberately locked as canon. Immutable unless the charter changes. | Record in the bible with a source citation or "Invented (locked)." Build routes, timelines, and rules on these. |
| **Plausible Gaps** | The source is silent, or the detail is invented but consistent with known facts. Safe for embellishment. | Mark "Invented (Gap)" or "Plausible gap." You may change these later, but log the change. |
| **Contradictions** | Sources disagree, or the story needs a fact that conflicts with established canon. | Resolve once, choose a ruling, record the reasons, and propagate the ruling everywhere. Never leave two live versions. |

For historical or documentary work, include a source citation (book, letter, page, archive, URL) for each hard fact. For Idea-Only work, record "Invented" so you can tell a deliberate decision from an unexamined assumption.

### Source Ledger Template

| Fact / Claim | Category (Hard / Gap / Contradiction) | Source Basis | Ruling / Notes |
| :--- | :--- | :--- | :--- |
| Example: Harbor market sits below the bluff | Hard fact | City survey, 1892, p. 14 | Use real street names for the lower docks only. |
| Example: Clerk carried a brass key to the cellar | Plausible gap | Invented (Gap) | Key is established in Chapter 2; track custody. |

### Inheriting the Charter's Constraints

Copy the project's forbidden elements and non-negotiables from `00-project-charter.md` into the bible's watchlist on day one. The watchlist is a living constraint list, not an afterthought (see Section 7).

## 2. The Bible's Sections

Keep `01-story-bible.md` organized into these sections. The graph map itself lives in `02-story-map.dot`, and detailed character or setting notes may live in their own working files as long as the bible links to them and holds the canonical summary.

| Section | What it holds | Detailed guide |
| :--- | :--- | :--- |
| **Source ledger** | Hard facts, plausible gaps, contradictions, rulings | This guide, Section 1 |
| **Characters** | Canonical profiles, relationships, wants/needs, boundaries, voices | [Characters](characters.md) |
| **Node gazetteer** | Sensory and physical details keyed by exact `node_id` | This guide, Section 4 |
| **Story map** | Nodes, edges, routes, durations, access rules (`02-story-map.dot`) | [Story Map](story-map.md) |
| **Objects & custody** | Artifacts, documents, weapons, keys, and their chronological holders | This guide, Section 3 |
| **Factions & institutions** | Groups, goals, resources, territory, rivalries, jurisdictions | [Setting & Worldbuilding](setting-and-worldbuilding.md) |
| **Material culture & communication** | Daily texture, technology, money, and how information travels | [Setting & Worldbuilding](setting-and-worldbuilding.md), [Setting Details Reference](setting-details-reference.md) |
| **World rules** | Magic, technology, time travel, physical laws, costs and limits | [Setting & Worldbuilding](setting-and-worldbuilding.md) |
| **Master timeline** | Events against date/time and `node_id`, with cause and impact | This guide, Section 5 |
| **Watchlist** | Forbidden anachronisms, protected elements, and story-specific "never"s | This guide, Section 7 |
| **Drift log** | Record of changes made during drafting and their propagation | This guide, Section 8 |

## 3. Objects, Factions & Material Culture

### Objects and Artifacts

For every important object, record enough that it cannot duplicate, teleport, or change weight mid-journey:

| Field | Why it matters |
| :--- | :--- |
| **Name & description** | What it looks, feels, and smells like; distinguishing marks. |
| **Weight / size** | Matters for carrying, travel limits, hiding, and transport edges (`limit`). |
| **Function & rules** | What it does, how it works, what it costs, and what it cannot do. |
| **Current holder / node** | Where it is *right now* in the story, keyed to a `node_id`. |
| **Constraints** | Who may touch it, legal status, fragility, battery/lock/condition. |
| **Custody history** | Chronological chain of hands and locations, so no item appears twice. |

**Custody log template:**

| Chapter / Date | Object | From | To | Method / Route | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Ch. 2 / Oct 14 | Brass key | Landlord; `manor_foyer_1892` | Clara | Handed over | Clara carries it thereafter. |

### Factions and Institutions

Record each group's goals, resources, territory, rivalries, and legal jurisdiction. Assign territory by `node_id` so a faction's reach can be checked against the map. Ask: who enforces what, where, and with how much power? A faction should have its own goals that would continue if the protagonist stopped acting.

| Faction | Goal | Resources | Territory (`node_id`) | Rival / Ally | Jurisdiction / limits |
| :--- | :--- | :--- | :--- | :--- | :--- |

### Material Culture and Communication

Record the concrete texture of daily life—currency, weapons, lighting, medicine, food, clothing, shelter—and the *speed of information*. Communication speed is separate from travel speed: a letter, courier, telegraph, radio, or rumor crosses the map on its own timetable. Track who can know what, and when.

| Channel | Mode | Typical speed / delay | Access / reliability | Story impact |
| :--- | :--- | :--- | :--- | :--- |
| Letter | Courier / post | 2 days harbor → capital | Public post; unreliable in storms | News arrives after the decision is made. |

## 4. The Node Gazetteer

The DOT file holds the graph's structure; the gazetteer holds its senses. Key every entry to the exact `node_id` used in `02-story-map.dot`, and keep the fields consistent.

```markdown
### harbor_1892
- **Display name / era:** Port Harbor (1892)
- **Elevation / level:** 0 m; sea level
- **Sight:** Mudflats, slate roofs, grey water beyond the breakwater
- **Sound:** Rope creak, gulls, dockhands calling numbers
- **Smell / air:** Salt, tar, coal smoke; wet wool in rain
- **Light:** Grey dawn, gas lamps along the quay
- **Architecture / landmarks:** Custom house, auction shed, crane at Pier 3
- **Climate / weather:** Coastal fog, sudden squalls
- **Access / security:** Open docks by day; night watch after 22:00
- **Social texture:** Dockhands, clerks, a few foreign crews
- **Story function:** Inciting incident; route north to city_1892
```

If a place appears in multiple eras (4D), keep a separate gazetteer entry for each era node (for example, `manor_cellar_1892` and `manor_ruins_2028`). Never merge their sensory details.

## 5. Master Timeline of Events

Record every major event against date/time, `node_id`, source basis, cause, and impact. This table is what catches impossible sequences, forgotten travel time, and consequences that vanish.

| Timestamp / Era | Event | Characters & `node_id` | Source Basis | Cause | Long-Term Impact |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1892-10-14 08:00 | Ledger stolen | Clara; `harbor_1892` | Invented (Gap) | Dock debt default | Forces flight east to `manor_foyer_1892` |
| 1892-10-14 14:30 | Arrival at manor | Clara; `manor_foyer_1892` | Invented (Gap) | Horse ride east, 6 mi | Clara meets the steward; earns cellar key |

**4D stories need two clocks.** Add a **World Time** column (the era timestamp in the place she is in) and a **Subjective Time** column (the traveler's personal elapsed age or sequence). A traveler who jumps from 1892 to 2028 and back may return minutes later in world time but years older subjectively. Record both so neither drifts.

**Travel-time check:** The timeline should agree with the graph map. A journey's departure time plus the summed edge `time` (adjusted for stated conditions) must fit before the arrival stamp.

## 6. World Rules Summary

Keep a concise rules summary in the bible and put the full testable laws in the setting notes. A useful rule entry has four fields:

- **Rule ID / name**
- **Capability:** exactly what it can do
- **Hard limits:** what it can never do
- **Cost & failure mode:** what it takes, what goes wrong
- **Seed / payoff:** where it is demonstrated before it matters at the climax

Example: *Chrono arch (4D rule): transfers one person within 150 kg across +136 years; costs one battery cell; returns instantaneously; cannot carry an object larger than a handheld case; seeded in Chapter 4, paid off in Chapter 21.* The detailed design method is in [Setting & Worldbuilding](setting-and-worldbuilding.md).

## 7. Anachronism & Continuity Watchlist

Write a short "Forbidden Elements" list. It should be specific enough to search the manuscript against.

- **Historical / Literary:** out-of-era foods, tools, medicines, concepts, slang, technologies, and modern attitudes. Example: no wristwatches, plastic buttons, or germ theory in 1892; no modern moral vocabulary in a character's dialogue unless earned.
- **Revisionist:** protected names, iconic lines, unique world terms, and plot beats from the copyrighted starting work. List them explicitly so a search can catch accidental echoes.
- **Speculative:** real-world idioms that break the secondary world; technologies or magic that exist outside the established rules; shortcuts or passages that bypass `02-story-map.dot`.
- **Project-specific:** any content or craft boundary from the charter that must not slip.

## 8. Drift Log and Change Control

Drafting will generate better ideas. That is good—but a new fact invented in a scene becomes canon only when it is recorded and propagated.

When a drafting discovery changes canon:

1. **Decide whether it is worth the ripple.** A stronger idea may still cost too much downstream. If it stays, commit to updating everything it touches.
2. **Update the source of truth first.** Change the story bible, story map, character profile, or setting notes *before* continuing to draft.
3. **Propagate downstream.** Check the chapter outline, timeline, gazetteer, custody log, watchlist, and earlier chapters for contradictions.
4. **Record the change in the drift log** with date, chapter, what changed, why, and which files were updated.

### Drift Log Template

| Date | Chapter | Change | Reason | Files updated | Superseded canon / notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 2026-01-12 | ch05 | Clara's cellar key moves to foyer hook | Stronger scene tension | `01-story-bible.md`, `03-chapter-outline.md` | Old custody log entry corrected |

## 9. Story Bible Starter Template

Copy this skeleton into `01-story-bible.md` and fill only what the project needs. Keep the headings stable; they make later audits fast.

```markdown
# Story Bible: [Working Title]

## Canon Rules
- Source basis labels: Documented / Invented (Locked) / Invented (Gap) / Contradiction Resolved
- Last updated:
- See `00-project-charter.md` for locked constraints.

## Source Ledger
| Fact / Claim | Category | Source Basis | Ruling / Notes |
| :--- | :--- | :--- | :--- |

## Characters
<!-- Canonical summary table + links to full profiles -->
| Character | Role | Want | Need | Hard Boundary | Voice in one line |
| :--- | :--- | :--- | :--- | :--- | :--- |

## Node Gazetteer
### node_id
- Display name / era:
- Elevation / level:
- Sight:
- Sound:
- Smell / air:
- Light:
- Architecture / landmarks:
- Climate / weather:
- Access / security:
- Social texture:
- Story function:

## Story Map
- Graph file: `02-story-map.dot`
- Validate with: `dot -Tsvg 02-story-map.dot -o working-map.svg`

## Objects and Custody
| Object | Description | Weight / size | Function & limits | Current holder / node | Custody history |
| :--- | :--- | :--- | :--- | :--- | :--- |

## Factions and Institutions
| Faction | Goal | Resources | Territory (`node_id`) | Rival / Ally | Jurisdiction |
| :--- | :--- | :--- | :--- | :--- | :--- |

## Material Culture and Communication
| Channel / item | Mode / detail | Speed / cost | Access | Story impact |
| :--- | :--- | :--- | :--- | :--- |

## World Rules
| Rule | Capability | Hard limits | Cost / failure | Seeded in | Paid off in |
| :--- | :--- | :--- | :--- | :--- | :--- |

## Master Timeline
| World Time | Subjective Time (4D) | Event | Characters & `node_id` | Source Basis | Cause | Long-Term Impact |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |

## Continuity Watchlist
- Historical / Literary forbidden:
- Revisionist forbidden:
- Speculative forbidden:
- Project-specific forbidden:

## Drift Log
| Date | Chapter | Change | Reason | Files updated | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |

## Style Sheet (optional working section)
- **Spelling variant:**
- **Punctuation / dialogue conventions:**
- **Names and invented terms:** <!-- keep one canonical spelling each -->
- **Italics, scene breaks, chapter headings:**
```

## 10. Story Bible Gate Checklist

- [ ] Source ledger separates Hard Facts, Plausible Gaps, and resolved Contradictions.
- [ ] Every major character has a canonical profile with boundaries, knowledge limits, and voice.
- [ ] Every named place in the outline has a `node_id` and a gazetteer entry.
- [ ] `02-story-map.dot` passes a syntax check and every node is connected or intentionally isolated.
- [ ] Objects have custody histories; important objects carry weight/size and constraints.
- [ ] Factions have goals, resources, territory, and jurisdictions.
- [ ] World rules have capabilities, hard limits, costs, and seed/payoff records.
- [ ] Timeline entries include date/time, `node_id`, source basis, cause, and impact; 4D stories track World Time and Subjective Time.
- [ ] Watchlist covers all forbidden elements for the project's type.
- [ ] Drift log is current, and every canon change has been propagated to affected files.

**Next:** [Plot & Outline](plot-and-outline.md) for Step 3. **Related:** [Story Map](story-map.md), [Characters](characters.md), [Setting & Worldbuilding](setting-and-worldbuilding.md).
