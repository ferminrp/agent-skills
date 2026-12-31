---
name: game-design-tricks
description: >
  Apply 20 proven game design tricks and one-page system maps to make gameplay
  more fun, or to plan and audit a game's systems, economy, progression, and
  loops. Use when designing or improving a game, adding mechanics, reviewing
  fun/engagement gaps, balancing risk/reward, pacing, progression, retries,
  combos, or systemic interactions. Also use when planning a game on one page,
  mapping systems/economy/progression before build, auditing an existing game
  or codebase for design surprises, or when the user asks how to make a game
  more fun, stickier, or more replayable, or mentions game feel, juice, tension
  and release, core loop, or design docs on the wall.
---

# Game Design Tricks

Two complementary toolkits:

1. **One-page design maps.** Index systems, then draw only the pages you choose (economy, progression, loops, levels, UI gates). Credit: [@1DavidNorman](https://x.com/1DavidNorman/status/2138721824376512559).
2. **20 fun tricks.** Moment-to-moment mechanics that raise engagement. Credit: [@gognaa](https://x.com/gognaa/status/2137959034422776174).

Full map instructions live in [references/design-maps.md](references/design-maps.md). Full trick write-ups live in [references/tricks.md](references/tricks.md). Do not invent maps or tricks, and do not change the numbers/values in those files.

## How to use

1. **Map before you decorate.** If the game is new, underspecified, or you are auditing an existing build, run the design-map workflow first: index systems by ID → ask which IDs to expand → wait → draw only those one-pagers → cold-read them. See [design-maps.md](references/design-maps.md).
2. **Diagnose feel.** What is weak: tension, replayability, mastery, agency, pacing, or social/competitive pull?
3. **Pick 1-3 fitting tricks** from the index below. Prefer ones that match the genre and the gaps the maps exposed. Do not stack everything at once.
4. **Implement with the build steps** in [tricks.md](references/tricks.md). Use each trick's "Paste this into your AI" prompt as a starting brief, then adapt to the project's stack.
5. **Avoid the common mistake** listed for each trick. Playtest the numbers rather than shipping example values blindly.
6. **Preserve player agency.** Safe options, visible cues, and fair counters matter as much as the reward itself.

When reviewing an existing design, map each major loop with the design-map guides, then flag missing or misapplied tricks with the matching common mistake.

## Design map index

| # | Guide | One-line idea |
|---|-------|---------------|
| 0 | [Index the game systems](references/design-maps.md#0-index-the-game-systems) | ID every system, own one rule, ask which pages to draw |
| 1 | [Anatomy of a one-pager](references/design-maps.md#1-anatomy-of-a-game-one-pager) | Reader, question title, drawing, two cases, one decision |
| 2 | [Map player progression](references/design-maps.md#2-map-player-progression) | Timeline with branches; flag late prerequisites |
| 3 | [Which picture fits](references/design-maps.md#3-which-picture-fits-the-question) | Pick flowchart, storyboard, map, network, or matrix |
| 4 | [Interface sketch to screen](references/design-maps.md#4-interface-from-sketch-to-screen) | Before/after UI with preview, limit, recovery |
| 5 | [Loop that changes](references/design-maps.md#5-show-a-loop-that-changes) | Cue → check → response → return; trace two turns |
| 6 | [Entrances and exits](references/design-maps.md#6-route-every-entrance-and-exit) | Origin label through a shared activity |
| 7 | [Mission on the map](references/design-maps.md#7-put-the-mission-on-the-map) | Numbered places and acts; verify the return |
| 8 | [Time under the terrain](references/design-maps.md#8-put-time-under-the-terrain) | Align routes with a time strip and tool gates |
| 9 | [Two possible futures](references/design-maps.md#9-compare-two-possible-futures) | Same start, two strategies, shortages and trades |
| 10 | [Storyboard the change](references/design-maps.md#10-storyboard-the-change-in-play) | Six tutorial beats; second use without the hint |
| 11 | [Draw a fair attack](references/design-maps.md#11-draw-a-fair-attack) | Reach + frames + clearance math |
| 12 | [Resource to its limit](references/design-maps.md#12-follow-one-resource-to-its-limit) | Rates, capacities, bottleneck, time-to-full |
| 13 | [Roster matrix](references/design-maps.md#13-plan-a-roster-with-a-matrix) | Habitats × roles; gaps vs missing briefs |
| 14 | [Interaction rules](references/design-maps.md#14-find-missing-interaction-rules) | Actions × targets; turn cells into tests |
| 15 | [Thresholds and branches](references/design-maps.md#15-show-thresholds-and-branches) | Reach vs spend; exclusive choices |
| 16 | [When a grid is too big](references/design-maps.md#16-when-a-grid-gets-too-big) | Collapse only when outcomes and futures match |
| 17 | [Each system its page](references/design-maps.md#17-give-each-system-its-own-page) | Overview verdict; change one input and trace |
| 18 | [Cold-read the page](references/design-maps.md#18-test-the-page-without-narrating-it) | Answer from the page alone; fix draw vs rule |

## Fun trick index

| # | Trick | One-line idea |
|---|-------|---------------|
| 1 | [Risk and Reward](references/tricks.md#1-risk-and-reward) | Dangerous choice pays more than the safe one |
| 2 | [Press Your Luck](references/tricks.md#2-press-your-luck) | Bank now, or risk the whole pot on one more step |
| 3 | [The Combo Meter](references/tricks.md#3-the-combo-meter) | Reward unbroken streaks; a timer dies without hits |
| 4 | [Perfect Timing](references/tricks.md#4-perfect-timing) | Much bigger reward for the exact moment |
| 5 | [Pick One of Three](references/tricks.md#5-pick-one-of-three) | Three good upgrades; keep one; every run diverges |
| 6 | [Synergy](references/tricks.md#6-synergy) | Two weak things become ridiculous together |
| 7 | [Hard Counters](references/tricks.md#7-hard-counters) | Every strong thing is weak to something else |
| 8 | [One Resource, Two Uses](references/tricks.md#8-one-resource-two-uses) | Same scarce resource for two needs |
| 9 | [Telegraphed Danger](references/tricks.md#9-telegraphed-danger) | Warn before every attack so hits feel fair |
| 10 | [The Power Spike](references/tricks.md#10-the-power-spike) | Feel weak, then unstoppable for a few seconds |
| 11 | [The Comeback](references/tricks.md#11-the-comeback) | Help the loser enough to believe again |
| 12 | [The Closing Space](references/tricks.md#12-the-closing-space) | Shrink the safe area so matches finish |
| 13 | [So Close](references/tricks.md#13-so-close) | Show how near they were; "almost" drives retry |
| 14 | [Instant Retry](references/tricks.md#14-instant-retry) | Back in the game in under a second |
| 15 | [The Surprise Reward](references/tricks.md#15-the-surprise-reward) | Mostly small rewards; rare huge ones |
| 16 | [Race Your Ghost](references/tricks.md#16-race-your-ghost) | Compete with your own best run |
| 17 | [The Hidden Shortcut](references/tricks.md#17-the-hidden-shortcut) | A faster path for the curious |
| 18 | [Tension and Release](references/tricks.md#18-tension-and-release) | Quiet after intensity so peaks land |
| 19 | [Tools That Open the World](references/tricks.md#19-tools-that-open-the-world) | Show locked places; later give the tool |
| 20 | [Systems That Collide](references/tricks.md#20-systems-that-collide) | Simple rules that interact; players invent |

## Credit

- Maps: [@1DavidNorman on X](https://x.com/1DavidNorman/status/2138721824376512559). One-page system maps (method by Stone Librande). Distilled into agent instructions in [design-maps.md](references/design-maps.md).
- Tricks: [@gognaa on X](https://x.com/gognaa/status/2137959034422776174). "Game Mechanics That Make Games Fun" (20-image post). Keep English wording and values in [tricks.md](references/tricks.md) faithful to that source.
