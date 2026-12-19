# Revision: Four Focused Passes to a Finished Manuscript

*Part of the [Fiction Writing System](writing-system.md). Use this guide for Step 5: revise the completed draft from largest scale to smallest, then assemble the manuscript with Pandoc. Publication is outside this system's scope.*

Revision works best as separate passes with separate jobs. Trying to fix structure, continuity, prose, and commas at the same time produces shallow edits and missed contradictions. Finish a draft, freeze it, and work down from the largest unit—story—to the smallest—a comma or a chapter title.

## 0. Prepare for Revision

1. **Freeze the draft.** Save a copy, tag it in version control, or archive the folder. You will revise a working copy; the original draft stays recoverable.
2. **Collect all `[VERIFY]` flags.** Move them into one list with chapter references and resolve them during the appropriate pass. No placeholders survive to the final manuscript.
3. **Make a reading copy.** Read the draft through once as a reader would—preferably on paper or an e-reader—without editing. Note where you are bored, confused, moved, or pulled out.
4. **Choose the pass order and track issues.** Use a simple revision tracker:

| Pass | Scope | Status | Notes / open issues |
| :--- | :--- | :--- | :--- |
| 1. Developmental | Story, structure, arcs, stakes, pacing |  |  |
| 2. Continuity | Story bible, graph, characters, timeline, rules |  |  |
| 3. Line edit | Scenes, prose, dialogue, rhythm |  |  |
| 4. Copyedit & build | Style sheet, proof, Pandoc output |  |  |

5. **Respect the hierarchy.** If Pass 1 changes the structure, update the outline, story bible, and story map *before* Pass 2. Do not line-edit a chapter you are about to cut.

## Pass 1: Developmental & Structural Edit

**Goal:** Make the story itself right—its causal chain, character arcs, escalation, structure, pacing, theme, and ending.

### Checklist

- [ ] **Opening:** Does Chapter 1 hook quickly and establish the protagonist, world, voice, and stakes? Does the inciting incident arrive at the right moment?
- [ ] **Causality:** Can you describe the plot as *therefore / but* rather than *and then*? Does each chapter turn the situation?
- [ ] **Act shape:** Does Act I commit the protagonist? Does the midpoint change the problem or raise the stakes? Does All Is Lost genuinely force a new approach? Does Act III pay off setups with a character-driven, rule-compliant climax?
- [ ] **Pacing and turns:** Are there sagging stretches to cut, merge, or reorder? Are chapters with no turn combined with stronger neighbors? Are breathers earning their place?
- [ ] **Stakes:** Do stakes escalate in kind, not just volume? Does every victory cost something?
- [ ] **Character arcs:** Does each major character have a starting stance, pressure, turning point, and end state? Is the change earned by choices and consequences?
- [ ] **Subplots:** Does each subplot intersect the main plot, carry theme or stakes, and resolve cleanly?
- [ ] **POV plan:** Is each POV necessary, distinct, and consistent? Would a different POV choice strengthen the book?
- [ ] **Theme:** Is the thematic question explored through action and consequence rather than stated in dialogue or commentary?
- [ ] **Ending:** Does the resolution fulfill, complicate, or deliberately transform the ending promise? Is anything left dangling by accident?
- [ ] **Unresolved flags:** Are all `[VERIFY]` structural questions resolved or queued for later passes?

### Method: Reverse Outline

Write a one-line summary for every chapter: **POV / what the POV wants / what happens / how the situation changes / new question**. Mark chapters that repeat the same turn, contain no change, or could be swapped without consequence. Map major story beats against the act budget in `03-chapter-outline.md`. Revise the outline first; then revise chapters to match.

**Deliverable:** a prioritized structural revision plan, applied to the working draft, with the outline and canon updated where structure changed.

## Pass 2: Story Bible, Graph Traversal & Continuity Audit

**Goal:** Make the story *consistent* against its own canon and rules.

Work from the reference files outward. Record issues in an audit log and fix them systematically; whenever a fix changes canon, update the source of truth and log the change.

### Graph & Route Audit

Re-trace **every** journey, chase, floor change, time jump, and message against `02-story-map.dot`:

- [ ] Does every movement start from the node where the character actually is?
- [ ] Does every path use listed directed edges? Are there any unlisted shortcuts?
- [ ] Do `dir_axis` labels flip correctly on return journeys? Are asymmetric durations accounted for?
- [ ] Are modes plausible for era, technology, weather, terrain, injury, fatigue, and load?
- [ ] Are access requirements, costs, and limits (`access`, `cost`, `limit`) respected?
- [ ] Are cumulative travel times consistent between timeline stamps?
- [ ] Do messages and objects travel by plausible channels and arrive at the right time and node?
- [ ] Do characters avoid teleporting or being in two places at once?

**Optional structural sanity check:** Render the map and scan visually for disconnected orphan nodes, missing return edges, or inconsistent clusters:

```bash
dot -Tsvg 02-story-map.dot -o working-map.svg
```

If you change the map during the audit, check earlier chapters for ripple effects and update the gazetteer, timeline, and drift log.

### Character Audit

- [ ] **Consistency:** Do actions, judgments, and dialogue follow from each profile, history, and values—or from an earned change?
- [ ] **Hard boundaries:** Are boundaries respected, or broken only under established pressure?
- [ ] **Knowledge leaks:** Does any character know something before they could plausibly learn it?
- [ ] **Capability:** Is every crucial skill, weapon, or object earned by backstory or setup? Are gaps respected?
- [ ] **Voice:** Could you identify each speaker without tags? Does every major character sound distinct from the narrator and from each other?
- [ ] **Stakes and relationships:** Do allies, enemies, and dependents act from their own goals and histories? Does the character have something to lose?
- [ ] **Flaws and arc:** Does each flaw cost something on the page? Is growth paid for and visible?

### Timeline & Inventory Audit

- [ ] Dates, times of day, seasons, and durations are consistent across chapters.
- [ ] Travel times, healing times, pregnancies, recoveries, and cures match elapsed time.
- [ ] Objects are never duplicated or teleported; custody is chronological and consistent with weight/size limits.
- [ ] Keys, batteries, fuel, ammunition, and money are spent and replenished coherently.
- [ ] 4D stories track both **World Time** and **Subjective Time**; travelers arrive in the right era and sequence.
- [ ] Information moves at the setting's communication speed.

### Rules, Anachronism & Source Audit

- [ ] No *deus ex machina*: every climax solution was seeded and demonstrated earlier.
- [ ] Every world rule is applied consistently; powers, magic, and technology obey costs and hard limits.
- [ ] The **anti–deus ex machina pact** from the bible holds; no new escape route, key, or spell appears late.
- [ ] Historical and material details avoid anachronism; check the continuity watchlist for out-of-era objects, technologies, foods, medicines, idioms, and attitudes.
- [ ] Revisionist projects contain no lingering protected names, phrases, settings, or close plot sequences from the copyrighted starting work.
- [ ] Speculative projects have no real-world shortcut or rule-breaking convenience.
- [ ] Source ledger rulings are respected; contradictions were resolved once and propagated everywhere.

### Audit Log Template

| Issue | Chapter / scene | Reference file | Fix applied | Status |
| :--- | :--- | :--- | :--- | :--- |
| Entry door unlocked before key appears | Ch. 8 | `02-story-map.dot`, custody log | Added earlier handover in Ch. 5 | Done |

**Deliverable:** all continuity issues fixed, canon files updated, graph validates, audit log shows no open items.

## Pass 3: Scene-Level & Line Edit (Prose Craft)

**Goal:** Make every scene clear, alive, and well-written without changing the book's structure.

### Scene and Blocking

- [ ] Blocking and spatial transitions are clear so a reader can picture movement from words alone.
- [ ] Scene openings start at the point of change; endings land on a turn, decision, or image rather than trailing off.
- [ ] Each scene has a goal, conflict, and outcome/disaster; sequel beats give major consequences time to register.
- [ ] Major turns are dramatized; routine stretches along long graph edges are summarized concisely.
- [ ] Dialogue has objectives, subtext, and distinct voices; any exchange that changes nothing is cut or sharpened.
- [ ] POV is consistent; no head-hopping, knowledge leaks, or tense drift.
- [ ] Description is selective, sensory, and filtered through POV; no inventory dumps.
- [ ] Action and physical stakes are credible and carry costs; injuries and fatigue persist.

### Line-Level Prose

- [ ] Cut filter words (*he saw, she felt, it seemed*) that put glass between reader and experience.
- [ ] Cut redundant adverbs, intensifiers, filler transitions, and repeated sentence openings or imagery.
- [ ] Replace vague verbs and abstract nouns with concrete, specific choices.
- [ ] Remove blunt exposition; weave backstory in just in time or through conflict, dialogue, and sensory trigger.
- [ ] Strengthen dialogue subtext, gestures, and beats; remove unnecessary tags and explanatory stage directions.
- [ ] Check sentence rhythm: vary lengths, break up monotony, keep tension sequences short, and read key scenes aloud.
- [ ] Preserve the distinctive voice; do not polish away character in pursuit of generic "good prose".
- [ ] Check against the [Voice & Style](voice-and-style.md) diagnostic checklist and style sheet.

A practical rhythm: edit one chapter at a time; do quick passes for separate problems (dialogue, then description, then line-level cuts). Keep a running list of copyedit questions rather than stopping to check every comma now.

**Deliverable:** line-edited chapters with no structural changes pending and no unresolved wording decisions.

## Pass 4: Copyedit, Proofread & Pandoc Assembly

**Goal:** Produce a clean, consistent, correctly formatted final manuscript.

### Copyedit and Style Sheet

Finalize the style sheet (kept in `01-story-bible.md` or a working file) and apply it uniformly:

- [ ] Spelling variant and punctuation conventions: serial comma, quotation marks, dialogue punctuation, em dashes, ellipses.
- [ ] Capitalization and titles; chapter heading format; scene-break formatting (`***`).
- [ ] Names, places, and invented terminology: one spelling each; update the glossary/list.
- [ ] Numbers, dates, times, units, and currency.
- [ ] Italics: internal thought, emphasis, foreign words, and titles—consistent usage.
- [ ] POV slips, tense drift, typos, doubled words, and stray Markdown syntax.
- [ ] Narrative/voice consistency: nothing that violates the project's register rules.
- [ ] Chapter numbering and filenames in correct zero-padded order (`ch01.md`, `ch02.md`, …).

### Proofread

Proofread the final formatted output, not just the source files. Check:

- [ ] Title page / front matter if included; chapter headings and order; table of contents.
- [ ] Scene breaks render correctly; italics and special punctuation appear as intended.
- [ ] Paragraph spacing, line breaks, and Markdown artifacts (stray `#`, `**`, `[`, or unmatched emphasis).
- [ ] Missing or duplicated chapters; garbled characters; broken links or footnotes if used.
- [ ] Read the opening and closing pages one more time—they carry disproportionate weight.

### Build with Pandoc

Build from the ordered chapter files. Run from the project folder:

```bash
pandoc chapters/ch*.md -o my-novel.epub --toc
# or PDF (with LaTeX / Typst installed):
pandoc chapters/ch*.md -o my-novel.pdf --toc
```

The zero-padded chapter filenames keep the shell glob in reading order. For an author/editorial copy containing the route graph, add an appendix Markdown file that references `working-map.svg`, or enable `--lua-filter=diagram.lua` and embed the DOT block in a separate Markdown file; keep that appendix excluded from the reader-facing novel build. The prose must stand on its own.

### Final Delivery and Archive

- [ ] Record the build date and which Pass 4 files were used.
- [ ] Save the final `my-novel.epub` / `my-novel.pdf` alongside the project.
- [ ] Archive the final chapter files, story bible, story map, outline, and style sheet as one snapshot.
- [ ] Keep the source draft and revision notes; you may need them if a later correction is requested.

**Deliverable:** a clean, proofread manuscript built from the final chapters, with the source project archived and reproducible.

## Final Definition of Done

- [ ] Pass 1 complete: structure, arcs, pacing, and ending resolved.
- [ ] Pass 2 complete: graph, characters, timeline, objects, rules, and sources audited; audit log closed.
- [ ] Pass 3 complete: scenes, blocking, dialogue, and prose line-edited.
- [ ] Pass 4 complete: style sheet applied; manuscript proofread; Pandoc build verified.
- [ ] No unresolved `[VERIFY]` flags or placeholders remain.
- [ ] `01-story-bible.md`, `02-story-map.dot`, `03-chapter-outline.md`, and the drift log match the final manuscript.
- [ ] Final EPUB/PDF opens correctly, in order, with a working table of contents.
- [ ] The manuscript is finished. Publication—querying, formatting for a specific press, marketing—is a separate project beyond this system.

**Related:** [Writing System](writing-system.md) · [Story Map](story-map.md) · [Story Bible](story-bible.md) · [Voice & Style](voice-and-style.md) · [Drafting](drafting.md)
