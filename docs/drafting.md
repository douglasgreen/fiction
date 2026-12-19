# Drafting: Writing Chapters from the Outline

*Part of the [Fiction Writing System](writing-system.md). Use this guide for Step 4: draft `chapters/chXX.md` with momentum, scene craft, and graph-aware movement. For prose voice and style control, pair it with [Voice & Style](voice-and-style.md).*

Drafting is where discovery happens. The outline gives you a causal map, a route, and a target, but scenes will surprise you—characters will say better things, obstacles will prove harder, and new canon will emerge. The drafting method here protects momentum while keeping the story bible, story map, and outline from drifting into contradiction.

## 1. Set Up the Drafting Workspace

Write each chapter in `chapters/chXX.md` using clean, minimal Markdown:

```markdown
# Chapter 12 — The Cellar Door

The brass key turned with a dry click...

***

Two flights down, the damp air smelled of lime...
```

- Use `# Chapter Title` for chapter headings, `***` for scene breaks, and `*italics*` for emphasis or internal thought when your style sheet allows it.
- Keep one chapter per file; consistent filenames (`ch01.md`, `ch02.md`) make Pandoc assembly automatic.
- Keep `00-project-charter.md`, `01-story-bible.md`, `02-story-map.dot`, and `03-chapter-outline.md` open or easily reachable.
- Use inline flags such as `[VERIFY: carriage speed in mud]` for uncertain details. Do not stop drafting to research; collect the flags and resolve them before or during revision.
- Back up or version the project before starting—and after every productive session.

## 2. Pre-Chapter Briefing

Before writing a chapter, spend five to ten minutes reading:

- [ ] The chapter's outline card: target words, timeline stamp, POV, graph route, objective, beats, turn, continuity links.
- [ ] The closing paragraph (or scene) of the previous chapter so voice, time, and motion connect.
- [ ] The POV character's profile: want, stress response, voice, knowledge boundaries, current physical state.
- [ ] Relevant gazetteer entries for every `node_id` in the route.
- [ ] Custody log and map attributes for any key, weapon, battery, or vehicle the chapter uses.
- [ ] The last chapter's drift-log entries and any `[VERIFY]` flags that affect this chapter.
- [ ] One image, question, or conflict to start the first scene.

## 3. Scene and Sequel Rhythm

A scene is a unit of active conflict; a sequel is the aftermath that turns consequence into the next decision.

### Scene: Goal → Conflict → Outcome / Disaster

- **Goal:** What does the POV character want *in this scene*? It should be concrete and immediate—get past the guard, hide the ledger, learn the name.
- **Conflict:** What opposes them? A person with a counter-goal, a physical obstacle, a social rule, an internal fear, a time limit.
- **Outcome / Disaster:** The scene should end with a change. Common shapes: *"Yes, but..."* (they get what they wanted, at a cost or with a new problem); *"No, and furthermore..."* (they fail and things get worse); a reveal that changes the question; a decision that forces the next step. Avoid scenes where the character gets exactly what they wanted with no cost or complication.

### Sequel: Reaction → Dilemma → Decision

- **Reaction:** The emotional and physical aftermath, filtered through the character's flaws, values, and body. Do not skip the shake after the fight or the sting after the betrayal.
- **Dilemma:** The character weighs options. Make the choice genuinely hard; let their flaws and values shape which options they even see.
- **Decision:** The choice that becomes the goal of the next scene.

Not every scene needs a full sequel. Summarize routine travel along long graph edges in a sentence or two; dramatize the turns. A chapter can contain several scenes; the final scene should leave the reader with a changed situation or a live question.

### Scene Purpose Test

If you removed the scene, what would change? If the answer is "nothing," cut it or merge its useful information into a neighboring scene. If the answer is "the reader learns X," ask whether X can be dramatized through conflict rather than explained.

## 4. From Graph Route to Prose

Before writing any scene in which a character moves, a message travels, or an object changes hands, run the **6-step Graph Traversal Protocol** from [Story Map](story-map.md#the-graph-traversal-protocol). Record the result in a quick worksheet or in the scene notes:

| From node | To node | Path (edges/modes) | Access / cost / limits | Total time | Depart / arrive | Prose cues |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `manor_foyer_1892` | `manor_cellar_1892` | DOWN stone steps | `brass_key`; 1 min | 1 min | 11:20 → 11:21 | Cold stairwell, lime smell, iron door, key turning |

### Turning Graph Logic into Verbal Prose

Never dump raw coordinates, edge labels, or node IDs into the narrative. Give readers orientation through the POV character's senses and purposes:

- **2D:** sightlines, sun or wind bearing, road slope, landmarks, terrain. *"She rode west past the soaked market stalls, the harbor breeze at her back."*
- **3D:** vertical cues, stair counts, air pressure, temperature shifts, echoes. *"Two flights down, the damp cellar air smelled of lime and coal ash."*
- **4D:** sensory discontinuity, environmental decay, light or calendar markers. *"The brass arch hummed once; the oil lanterns vanished, replaced by cold LED shadows and crumbled stone."*

### Movement Checklist

- [ ] Start node and target node match the previous scene's ending and the outline.
- [ ] Every edge is listed on the map and has the right `dir_axis`; reverse directions flip correctly.
- [ ] Mode and duration are plausible for era, terrain, weather, load, injury, and fatigue.
- [ ] Access, cost, and limit requirements are met—or the failure to meet them is the scene.
- [ ] Messages and objects travel at the right speed and are received only by someone at the destination.
- [ ] Elapsed time is shown or implied, and arrival time fits the timeline.
- [ ] Blocking and spatial transitions are clear in prose: where characters enter, stand, turn, and leave.
- [ ] Sensory details from the gazetteer are filtered through POV, not copied as a list.

## 5. Scene Craft During Drafting

### POV and Interiority

Filter everything through the POV character: what they notice, what they want, what they fear, what they misread. Avoid head-hopping. Interiority is thinking that thinks—a mind arguing, revising, distrusting itself—not an inventory of sensations. Cut filter words (*he saw, she felt, it seemed*) when they put a pane of glass between the reader and the experience.

### Dialogue

- Give each speaker an **objective** in the exchange and a reason not to state it openly.
- Use **subtext**: characters answer the adjacent question, evade, joke, deflect, or say the opposite of what they mean. Litmus test: if both parties leave an exchange with exactly what they came for, sharpen or cut it.
- Differentiate voices through rhythm, diction, formality, and what a character refuses to say—not just verbal tics.
- Use action beats and white space; avoid over-tagging and emotional adverbs. Read dialogue aloud.
- Keep exposition out of speeches unless the speaker has a reason to explain it to *this* listener *now*.

### Description and Blocking

- Use concrete, specific nouns; favor one precise detail over three vague adjectives.
- Orient the reader in space and motion, especially at scene openings, fights, and movement-heavy passages. A few clear details of light, exits, distance, and obstacles are enough; over-description slows scene.
- Use the POV character's purposes to select detail: a thief notices locks and exits; a grieving daughter notices the teacup; a soldier notices cover.
- Let objects and settings carry meaning through use, cost, and maintenance—not through author commentary.

### Action and Physical Stakes

- Use short sentences and clear cause-effect for blows and decisions; longer sentences for aftermath.
- Make costs real: injury, fatigue, fear, lost equipment, damaged relationships. See the [Physical Stakes Reference](physical-stakes-reference.md) for fight, injury, and creature grammar.
- Let preparation pay and improvisation cost.
- Show the aftermath and residue—physical and emotional.

### Genre Promise and Voice

Keep the genre's engine alive in every chapter: detection, dread, momentum, recognition, wonder, consequence. When the prose feels flat, check whether the chapter's promise is being delivered and whether the narrative voice matches the genre baseline in [Voice Reference](voice-reference.md).

## 6. Drafting Rhythm, Momentum, and Drift Control

### Maintain Forward Momentum

- Write forward. Do not polish the chapter you just finished while drafting the next one.
- Flag unknowns with `[VERIFY: ...]`; timebox any research burst and return to the draft.
- If a scene stalls, ask: *What does the POV character want right now? Who or what is standing in the way? What are they afraid will happen?* If the answer is unclear, reread the outline card or write the scene's goal in one sentence above it.
- If you run past the chapter target, keep going only if the scene is doing necessary work; otherwise note where to cut or split.
- If you run short, add conflict, complication, or consequence—not description or padding.

### The Drift Log: Canon Control During Drafting

When drafting produces a stronger idea that changes character traits, routes, items, rules, or events:

1. **Decide whether it is worth the ripple.** Check whether it breaks earlier chapters or the ending.
2. **Update the source of truth immediately:** story bible, story map, character profile, setting notes, outline.
3. **Propagate downstream:** timeline, custody log, gazetteer, setup/payoff ledger, watchlist, previous chapters.
4. **Record the change in the drift log** with date, chapter, change, reason, files updated, and what canon it supersedes.
5. **Resolve or flag affected `[VERIFY]` items.**

Never let a new route, ability, or object live only in the draft. If it matters once, it is canon; put it in the map or bible before it matters twice.

### End-of-Session Closeout

- Update the word count and note the next chapter's opening situation.
- Record any drift-log changes.
- Move unresolved questions to a running `[VERIFY]` list.
- Back up or commit the day's work.

## 7. Common Drafting Problems and Fixes

| Symptom | Likely cause | Fix |
| :--- | :--- | :--- |
| Scene feels flat | No clear goal or opposition; characters just talk about plot | Name the POV's immediate want; add an obstacle with a counter-goal; let the scene turn. |
| Talking heads | No physical presence, subtext, or action | Add blocking, objects, and what characters do with their hands; let them evade or act instead of explaining. |
| Blocking is confusing | Too many bodies moving without anchors | Sketch entry/exit points, distances, and key actions; describe only what matters; check the route. |
| Timeline or travel doubt | Unchecked route or time skip | Stop, trace `02-story-map.dot`, sum durations, check timeline, fix map or scene, log drift. |
| Chapter runs long | Too many beats, over-description, repetition | Cut or split; summarize routine travel; cut explanation after action; move a beat to the next chapter. |
| Chapter runs short | Missing complication, reaction, or consequence | Add a sequel beat, an obstacle, a cost, or a new decision—not padding. |
| Voice drifts | Lost contact with POV and genre baseline | Reread the character's voice sample or a passage you trust; check [Voice & Style](voice-and-style.md). |
| Continuity anxiety | Too many open details | Write `[VERIFY]` flags; resolve in batches; use the story bible and drift log rather than holding it all in your head. |
| New idea contradicts canon | Discovery outran the bible | Run the drift log process now; either revise canon everywhere or park the idea in a notes file. |

## 8. Draft Completion Checklist

### Per-Chapter Closeout

- [ ] Chapter target and turn are met; the final line leaves a question, decision, consequence, or image that pulls forward.
- [ ] Scene/sequel rhythm has aftermath where the chapter needs it.
- [ ] Route, timeline, items, and access rules are checked against the map and bible.
- [ ] Any new canon is written into the story bible, map, outline, and drift log.
- [ ] `[VERIFY]` flags are recorded.
- [ ] POV and tense are consistent.
- [ ] File saved in `chapters/` with correct numbering.

### Full Draft Ready for Revision

- [ ] Every planned chapter exists in `chapters/`; missing or merged chapters are accounted for in the outline.
- [ ] The story reaches its planned climax and resolution.
- [ ] All `[VERIFY]` flags are collected in one place (or resolved).
- [ ] The story bible and story map reflect the draft as written, including drift-log entries.
- [ ] You have resisted polishing during drafting; structural and line revision come next.
- [ ] The draft is backed up before revision begins.

**Next:** [Revision](revision.md) for Step 5. **Related:** [Story Map](story-map.md) · [Voice & Style](voice-and-style.md) · [Plot & Outline](plot-and-outline.md) · [Story Bible](story-bible.md) · [Physical Stakes Reference](physical-stakes-reference.md)
