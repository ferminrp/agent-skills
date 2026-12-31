# One-page design maps

How to map a game's systems, loops, progression, economy, and levels onto a single page before (or while) building. Distilled from [@1DavidNorman](https://x.com/1DavidNorman/status/2138721824376512559) ("19 illustrated guides on how to map your game's systems… on a single page"; method by Stone Librande). Do not invent guides. Prefer Mermaid diagrams and markdown tables in agent output.

These maps answer structural questions (what owns which rule, where stock piles up, which route is unreachable). The fun tricks in [tricks.md](tricks.md) answer feel questions (risk, combos, pacing). Use maps first when planning or auditing; then pick tricks that fit the gaps the maps reveal.

## Shared workflow

1. **Index systems.** Produce Guide 0's table and overview graph. Flag gaps. Stop.
2. **Ask which IDs** to expand into one-pagers. Wait for the answer. Do not draw every system unprompted.
3. **Draw only the chosen IDs** with the shared one-pager shape below. Pick the diagram type with Guide 3.
4. **Cold-read** each page (Guide 18). Separate missing labels from broken rules.
5. **Apply tricks** from [tricks.md](tricks.md) to the weak loops the maps exposed.

### Shared one-pager shape

Every detail page needs:

| Part | Rule |
|------|------|
| Reader + date | Name who uses the page (level designer, programmer, tester) |
| Title as a question | Prefer "Can the pilot reach the lighthouse?" over "Fuel" |
| One main drawing | Map, loop, chain, matrix, or strip that answers that question |
| Two compared cases | Success vs failure, or strategy A vs B, with numbers |
| One decision | Concrete next change or verdict |

Cover a label. If the answer is still findable, cut the label. Hand the page to a teammate (or self-audit as a cold reader) without narration.

### Diagram picker

Start from the verb the reader needs:

| Need | Draw | Label |
|------|------|-------|
| Decide | Fork / flowchart | Both outcomes |
| Notice | Storyboard / sequence | Visible feedback |
| Travel | Map + time strip | Time at each stop |
| Track stock | Resource network | Units per transfer |
| Compare | Grid / matrix | What each pair does |

When unsure, sketch two views for the same question, keep the clearer one, and say which question the discarded view answers better.

---

## Guide index

### 0. Index the game systems

**Produce:** System index table (`ID`, system, rule it owns, sends to, page question) plus a small overview graph of the chain or loop.

**Reveals:** Boundaries between systems, missing owners, and which pages are worth drawing.

**How to build:** Mermaid `flowchart LR` for the overview. Markdown table for the index. Split where one system hands a result to another. Keep rules that answer the same question on one ID.

**Agent steps:**
1. List systems from the concept or codebase (modes, resources, combat, progression, UI gates).
2. Give each an ID and one owned rule. Name inputs, outputs, and the page question.
3. Flag gaps. Ask which IDs to draw. Stop until answered.

### 1. Anatomy of a game one-pager

**Produce:** One focused page for a chosen ID using the shared one-pager shape.

**Reveals:** Whether the system is decidable from one page, and what number to change next.

**How to build:** Mermaid for the main drawing. A two-row comparison table (e.g. 5 fuel blocked vs 6 fuel arrived). End with one decision sentence.

**Agent steps:**
1. Name the reader and the precise question.
2. Draw the path or rule with units on every link.
3. Show two cases. State the decision.

### 2. Map player progression

**Produce:** Branching timeline of milestones with elapsed time and player questions. Shared opening, specialty columns, late merge.

**Reveals:** Prerequisite timing conflicts (promised unlock arrives before its input exists).

**How to build:** Mermaid flowchart or timeline. Annotate each node with elapsed time and system ID. Upward/forward edges only when the higher step strictly requires the lower one.

**Agent steps:**
1. Mark shared early beats with player questions and time estimates.
2. Split specialty paths, then merge where cooperation is required.
3. Flag any prerequisite that arrives too late. Propose a move.

### 3. Which picture fits the question?

**Produce:** The diagram-type choice (and optionally two competing sketches) for a named reader and question.

**Reveals:** Whether the wrong visual is hiding the answer.

**How to build:** Use the diagram picker table. For the kept view, trace one concrete case end to end.

**Agent steps:**
1. Rewrite vague asks into a verb question ("Can I light it with an empty bag?").
2. Sketch two views. Keep the clearer. Name the better question for the other.

### 4. Interface: from sketch to screen

**Produce:** Before/after UI states for one blocked action, plus an event→state→screen table.

**Reveals:** Off-by-one limit bugs, missing preview, and missing recovery copy.

**How to build:** Two markdown mock panels (blocked vs fixed). Table columns: event, saved value, what changes on screen. Annotate Select → Preview → Confirm → Refresh.

**Agent steps:**
1. Show the control that fails and the values that make it fail.
2. Test one case below, at, and above the limit. Repeat the confirm input (idempotent).
3. Write the disabled message and the recovery action the player can take.

### 5. Show a loop that changes

**Produce:** Feedback loop with cue, check, response, and return value. Trace two turns from a start state.

**Reveals:** Soft-locks (a state with no way back) and confusion between loop state vs progression.

**How to build:** Mermaid flowchart. Label the stored value on each branch. Keep ephemeral state in the loop. Send lasting currency (bond, XP) to a progression ID.

**Agent steps:**
1. Name cue, check, both responses, and what returns to the next turn.
2. Trace two turns in a table (start → after 1 → after 2).
3. Flag any state with no recovery path.

### 6. Route every entrance and exit

**Produce:** Shared activity drawn once, with origin labels on every entry and a return table for every exit.

**Reveals:** Lost context after cancel/fail, preview modes that claim rewards, replay that forgets selection.

**How to build:** Mermaid flowchart merging entries into one activity. Table: from, after any exit, detail to keep. Separate return (from origin) from reward (from outcome).

**Agent steps:**
1. List every entry and every exit (win, fail, cancel).
2. Cross each start with each ending. Give return screen, restored state, reward.
3. Test a replay and a preview (preview must not claim).

### 7. Put the mission on the map

**Produce:** Spatial map with numbered acts matching a numbered objective list. Out path, return path, optional stops.

**Reveals:** Keys behind their own locks, return paths blocked by earlier state, optional content mistaken for required.

**How to build:** Mermaid graph of places. Matching act list. State table at critical gates (item held, lock state, can cross?).

**Agent steps:**
1. Number places and acts the same way. Draw path out and back.
2. Track keys, locks, persistent world changes, optional stops.
3. Walk backward from the goal. Flag any objective that requires itself.

### 8. Put time under the terrain

**Produce:** Route map with a time strip aligned to landmarks. One row per path.

**Reveals:** Faster routes that fail a tool requirement. Time sinks that do not buy progress.

**How to build:** Landmark columns. Per path: leg duration and cumulative total. Mark tools gained and tools required at each stop.

**Agent steps:**
1. Align map landmarks with time columns.
2. Sum each route. Stop at missing requirements.
3. Propose one repair (move a tool, shorten a leg) and re-sum.

### 9. Compare two possible futures

**Produce:** Side-by-side snapshots of two strategies from the same start at three matching times.

**Reveals:** Shortages, dead strategies, and feasible trades between specializations.

**How to build:** Table or paired Mermaid states at T0 / T1 / T2. Fix scale and constraints. Net surplus/need table at the end. One feasible trade if both paths exist in the same world.

**Agent steps:**
1. Hold the start still until the first deliberate difference.
2. Predict the consequence, then compute outputs and needs.
3. Mark shortages and show one trade that clears them, or declare the path non-viable.

### 10. Storyboard the change in play

**Produce:** Six-beat tutorial storyboard with input, visible result, and seconds per beat. Second use without the hint.

**Reveals:** Teaching that never removes the crutch. Beats that burn time without a new decision.

**How to build:** Markdown panels or a numbered list. Proportional time budget bar (totals must add up). Cut between changes only.

**Agent steps:**
1. Storyboard one skill in six beats. Write input, result, estimated seconds.
2. Repeat the critical action once with the hint removed.
3. Name one player behavior to watch on the first unguided tap.

### 11. Draw a fair attack

**Produce:** Scaled reach diagram + frame strip + clearance calculation for one attack.

**Reveals:** Whether escape after the warning is possible with stated speed and reaction delay. Complements trick #9 (Telegraphed Danger) with numbers instead of restating it.

**How to build:** Distance rule (hit radius). Frame strip at a stated FPS: warning → reaction delay → move window → hit check → recovery. Table: time to run, distance run, position at impact, clearance.

**Agent steps:**
1. Label hit rule, move speed, reaction delay, FPS, hit frame.
2. Calculate clearance. Test exact contact (clearance ≤ 0).
3. List what a playtest must verify (when players notice the warning vs when they move).

### 12. Follow one resource to its limit

**Produce:** Source → storage → transport → processing → output chain with rates on arrows and capacities on nodes.

**Reveals:** Bottlenecks, time-to-full storage, and silent stop conditions. Complements trick #8 (One Resource, Two Uses) by mapping throughput rather than player choice.

**How to build:** Mermaid `flowchart LR`. Label units/time on every edge and capacity on storages. Side effects (by-products, export/import) as optional edges.

**Agent steps:**
1. Trace one resource end to end. Account for every unit.
2. Switch off one link. Calculate time to capacity and output on each alternate route.
3. Name the binding constraint in one sentence.

### 13. Plan a roster with a matrix

**Produce:** Habitats × roles matrix. Verb (+ silhouette cue) per filled cell. Deliberate gaps vs open briefs marked differently.

**Reveals:** Missing encounter types, safe areas accidentally filled, repeated verbs across habitats.

**How to build:** Markdown table. `-` = absent by choice. `?` = design needed. Count cells: designed / deliberate gap / open brief.

**Agent steps:**
1. Name jobs (verbs) before creatures.
2. Mark deliberate gaps separately from missing designs.
3. Flag repeated behaviors down a column. Draft one missing brief.

### 14. Find missing interaction rules

**Produce:** Actions × targets matrix with resulting state in every cell.

**Reveals:** Undecided pairs, invalid targets, and asymmetric results. Complements tricks #6 and #20 (Synergy, Systems That Collide) as an audit grid, not a fun prescription.

**How to build:** Markdown table. Cells: resulting state, `-` invalid, "no change", or `?` undecided. Separate objects (no agency row) from actors.

**Agent steps:**
1. Fill one action across all targets.
2. Check same-type and reversed pairs.
3. Turn confirmed cells into tests. Ask the designer about every `?`.

### 15. Show thresholds and branches

**Produce:** Progression track with owner, earning event, thresholds, carryover rule, and exclusive branches at a slot/cost.

**Reveals:** Ambiguity between "reach total" vs "spend cost", duplicate grants, branches that fail to close alternatives.

**How to build:** Mermaid state diagram or ladder. Table testing values below / at / above each threshold. Branch list that states what choosing one makes unavailable.

**Agent steps:**
1. Name owner and earning event. Spell threshold vs spend.
2. Compare branches at equal cost.
3. Test below, at, and above each threshold. Check for duplicate grants.

### 16. When a grid gets too big

**Produce:** Full ordered-recipe list, then a compact shape (e.g. triangle) only where outcomes and future options truly match.

**Reveals:** Asset count, order-dependent exceptions, illegal merges that hide mechanical differences.

**How to build:** Ordered grid first. Group identical outcomes. Compact Mermaid/map for merges. Keep a lookup table for exceptions that must not merge.

**Agent steps:**
1. List every ordered recipe.
2. Before merging A then B with B then A, compare stored effects and legal next actions.
3. Draw the compact view. Keep exceptions in a lookup.

### 17. Give each system its own page

**Produce:** Overview verdict page plus detail pages only for selected IDs, with labeled values crossing links (including links into unselected systems).

**Reveals:** Cascade effects of a one-variable change. Duplicate rule ownership.

**How to build:** Reuse Guide 0's index. One detail block per selected ID. Overview question that reads rates from the leaves.

**Agent steps:**
1. Draw only selected IDs. One rule owner per rule.
2. Label units on every link.
3. Change one input. Trace effects to the overview verdict.

### 18. Test the page without narrating it

**Produce:** Cold-read log: question asked, first hesitation, drawing fix vs gameplay fix, dated revision.

**Reveals:** Docs that only work with a narrator. Soft-locks the drawing failed to show.

**How to build:** Checklist table. Columns: if they ask X → check Y → possible fix. Revise and retest with a fresh reader.

**Agent steps:**
1. Answer the page question using only the page. Cite label or arrow per step.
2. Stop at the first missing rule.
3. Separate drawing fixes from gameplay changes. Date the revision.

---

## Codebase audit tips

When the game already exists:

- Prefer evidence from data, configs, and UI copy over the designer's memory.
- Map what the build does, then mark surprises against the intended index.
- Turn matrix cells and clearance math into automated tests where cheap.
- Keep maps next to the systems they describe (design doc or `docs/`), not only in chat.

## Credit

Source: [@1DavidNorman on X](https://x.com/1DavidNorman/status/2138721824376512559). Method by Stone Librande. Distilled into agent instructions; examples in the guides are teaching devices, not required fiction for every project.
