# Game Mechanics That Make Games Fun

20 game design tricks by [@gognaa](https://x.com/gognaa/status/2137959034422776174), transcribed from the images in the post.

Every trick follows the same structure: what it is, how to build it, a prompt to paste into your AI, a game where you can see it, and the most common mistake.

---

## 1. Risk and Reward

**Abstract:** Make the dangerous choice pay more than the safe one. Players scare themselves, and they enjoy it.

*Figure 1: Two ways to the same goal. The safe route is slow and gives 1 coin; the risky route is fast and gives 3 coins. Nobody is forced to be brave.*

**How to build it**
- **Give a safe option.** Anyone should be able to finish the slow way.
- **Put the prize next to the danger.** The reward and the risk belong in the same place.
- **Show both before the choice.** A risk only counts if the player saw it coming.

**Paste this into your AI**
```
Add a risky route beside every safe one. It should be faster and hold about three times the reward. Make the danger visible before the player commits.
```

**Seen in:** *Burnout*. Driving into oncoming traffic fills your boost.

**Common mistake:** Paying so much for the risk that the safe route is never worth taking.

---

## 2. Press Your Luck

**Abstract:** Let players keep what they have, or bet all of it on one more step.

*Figure 2: The pot keeps growing (10, 20, 40, 80, 160), and so does the pain of losing it. Bank now, or risk one more? A slip loses it all.*

**How to build it**
- **Grow the pot.** Each step should be worth more than the last.
- **Let them bank any time.** One button, always available.
- **Take everything on a slip.** The loss has to sting, or there is no bet.

**Paste this into your AI**
```
Add an unbanked score that grows faster with every success. Let the player bank it at any moment. If they get hit first, they lose all of it.
```

**Seen in:** *Tony Hawk's Pro Skater*. Land the combo and it counts. Bail and it is gone.

**Common mistake:** Banking automatically. You just removed the decision.

---

## 3. The Combo Meter

**Abstract:** Reward players for not stopping. A timer runs down, and every hit fills it back up.

*Figure 3: The meter turns single hits into one long streak (×1, ×2, ×3, ×4). Every hit refills the timer; with no hit, the combo dies.*

**How to build it**
- **Start a short timer.** Begin with 2 seconds and tune from there.
- **Refill it on every hit.** Raise the multiplier at the same time.
- **Make the streak loud.** Bigger numbers, brighter colours, higher notes.

**Paste this into your AI**
```
Add a combo meter. Each hit raises the multiplier and refills a 2 second timer. When it runs out, the combo ends. Raise the pitch of the hit sound with each step.
```

**Seen in:** *Devil May Cry*. Your style rank climbs with variety and falls when you get hit.

**Common mistake:** Letting one repeated move keep the combo alive forever.

---

## 4. Perfect Timing

**Abstract:** Give a much bigger reward for pressing at exactly the right moment.

*Figure 4: The same button, worth three times more inside a small window. Early: nothing. Good: 1× damage. Perfect: 3× damage. Good: 1× damage. Late: nothing.*

**How to build it**
- **Make normal timing work.** Beginners still need a good result.
- **Add a small perfect window.** Try 80 to 120 ms, then playtest.
- **Celebrate it.** A flash, a sound and a clear bonus.

**Paste this into your AI**
```
Add a perfect window of 100 ms to the main action. Hitting it gives triple the effect, a flash and its own sound. Normal timing should still work.
```

**Seen in:** *Sekiro*. Deflect just as the blade lands and the enemy loses balance.

**Common mistake:** Hiding the cue. Players can't time what they can't see or hear.

---

## 5. Pick One of Three

**Abstract:** Offer three good upgrades and let players take one. Every run becomes their own.

*Figure 5: Three upgrades, one choice, no going back. Faster (+20% speed), Stronger (+1 damage), Luckier (+1 coin per kill). Pick one; the others are gone.*

**How to build it**
- **Offer three, keep one.** More than three slows the game down.
- **Make them change the play.** Prefer new behaviour over small number bumps.
- **Pause the action.** Give them a moment to think.

**Paste this into your AI**
```
After each level, pause and show three random upgrades. The player keeps one. Each should change how they play. Never show three of the same type.
```

**Seen in:** *Slay the Spire*. Most fights end with a choice of three cards.

**Common mistake:** One option that is always the best. Then it isn't a choice.

---

## 6. Synergy

**Abstract:** Let two weak things become something ridiculous together. Players feel like they broke the game.

*Figure 6: Together they do far more than the sum of the parts. Oil only: 10 damage. Fire only: 15. Oil + fire: 80 (instead of 10 + 15).*

**How to build it**
- **Give every item a tag.** Fire, oil, coins, speed.
- **Make items react to tags.** "Fire does more to anything oily."
- **Let a few combos go wild.** The best stories come from these.

**Paste this into your AI**
```
Give every upgrade one or two tags. Make at least a third of the upgrades react to other tags. Multiply some effects instead of only adding them.
```

**Seen in:** *Balatro*. Some jokers add to your score. Others multiply it.

**Common mistake:** Balancing until nothing is ever overpowered.

---

## 7. Hard Counters

**Abstract:** Make every strong thing weak to something else, so players keep adapting.

*Figure 7: No unit wins everywhere, which keeps all three useful. Heavy survives Fast, Fast gets close to Ranged, Ranged outranges Heavy.*

**How to build it**
- **Start with three types.** Each beats one and loses to one.
- **Make the counter obvious.** Shape and colour should say it instantly.
- **Mix them together.** One type alone is solved. Two is a puzzle.

**Paste this into your AI**
```
Create three enemy types that counter each other in a loop. Give each a clear shape. Then spawn mixed groups, so no single weapon solves every fight.
```

**Seen in:** *Pokémon*. Water beats Fire, Fire beats Grass, Grass beats Water.

**Common mistake:** Counters so strong that the fight is decided before it starts.

---

## 8. One Resource, Two Uses

**Abstract:** Make players spend the same resource on two things they badly need.

*Figure 8: One tank of energy feeds both survival (heal, stay alive) and damage (attack, end it sooner). There is never enough for both.*

**How to build it**
- **Merge two resources.** Healing and special attacks work well.
- **Keep it scarce.** They should rarely afford both.
- **Earn it by playing well.** Hitting enemies is better than waiting.

**Paste this into your AI**
```
Use one energy bar for both healing and special attacks. Hitting enemies refills it. Tune it so the player can usually afford only one of the two.
```

**Seen in:** *Hollow Knight*. Soul heals you or casts spells. You earn it by attacking.

**Common mistake:** Refilling it for free over time. Players will just hide and wait.

---

## 9. Telegraphed Danger

**Abstract:** Warn players before every attack. When they get hit, they blame themselves and try again.

*Figure 9: Wind up (0.6 s), strike (0.1 s), recover (0.8 s). Each part tells the player what to do.*

**How to build it**
- **Wind up.** Show a clear pose for about half a second.
- **Strike fast.** The attack itself can be quick.
- **Leave an opening.** The recovery is the player's turn.

**Paste this into your AI**
```
Give every enemy attack three parts: a wind-up of about 0.6 s with its own pose and sound, a fast strike, then a recovery where the enemy is open to attack.
```

**Seen in:** *Punch-Out!!*. Every opponent gives away the punch before throwing it.

**Common mistake:** Using the same wind-up for two different attacks too early.

---

## 10. The Power Spike

**Abstract:** Make players feel weak, then let them be unstoppable for a few seconds.

*Figure 10: Hunted, then 10 seconds of glory as the hunter, then hunted again. The spike feels huge because the rest of the line is low.*

**How to build it**
- **Build pressure first.** Let enemies chase the player.
- **Flip the roles.** What hunted them should now run away.
- **End it on a countdown.** Warn them before it runs out.

**Paste this into your AI**
```
Add a rare power-up that makes the player unstoppable for 10 seconds. Enemies turn and run. Change the music, and flash a warning in the last 3 seconds.
```

**Seen in:** *Pac-Man*. One pellet, and the ghosts start running from you.

**Common mistake:** Handing it out so often that strong becomes normal.

---

## 11. The Comeback

**Abstract:** Help whoever is losing, so everyone believes they can still win.

*Figure 11: The further behind you are, the better your luck gets. Last: rocket. 3rd: boost. 2nd: shield. 1st: banana.*

**How to build it**
- **Measure the gap.** Use distance, score or lives.
- **Hand out a chance, not a win.** The player still has to use it well.
- **Fade it as they catch up.** No help once the race is close.

**Paste this into your AI**
```
Give better items to players who are further behind, based on distance to the leader. Reduce the help as they catch up. Never let it guarantee a win.
```

**Seen in:** *Mario Kart*. Last place gets the best items. First place gets a banana.

**Common mistake:** Slowing the leader for no visible reason. It feels like cheating.

---

## 12. The Closing Space

**Abstract:** Shrink the safe area over time. Players are pushed together, and every match builds to a finish.

*Figure 12: Minute 1: explore. Minute 5: bump into people. Minute 10: no place to hide. The map does the work; nobody can hide until the end.*

**How to build it**
- **Start wide.** Give players time to explore.
- **Shrink in steps.** Announce each one before it moves.
- **End in a tiny space.** The last minute should be chaos.

**Paste this into your AI**
```
Add a safe zone that shrinks in five steps. Show the next zone on the map 30 seconds early. Damage anyone outside, and increase it with each step.
```

**Seen in:** *Fortnite*. The storm turns a huge island into one small fight.

**Common mistake:** Closing so fast that players die to the zone and not to each other.

---

## 13. So Close

**Abstract:** Show players how near they were when they lost. "Almost" is why they press retry.

*Figure 13: A loss at 94% feels like a promise. "I nearly had it. One more go."*

**How to build it**
- **Track the progress.** Distance, boss health or time.
- **Show it when they lose.** One bar, one marker, no clutter.
- **Mark their best.** Give them a line to beat.

**Paste this into your AI**
```
On the lose screen, show one progress bar with where the player died, their best attempt and the goal. Put the retry button directly under it.
```

**Seen in:** *Cuphead*. When a boss beats you, you see how far you got.

**Common mistake:** Faking the near miss. Players notice, and they stop trusting you.

---

## 14. Instant Retry

**Abstract:** Put players back in the game in under a second. Hard games stay fun when failing is quick.

*Figure 14: Play, fail, learn something, back in under 1 second, with no menus. The shorter the loop, the more often they go around it.*

**How to build it**
- **Cut every screen.** No menu, no loading, no confirm.
- **Restart close by.** Don't make them replay the easy part.
- **Reset everything cleanly.** Same level, same start, every time.

**Paste this into your AI**
```
When the player dies, restart the attempt in under one second with a single button. Don't reload the scene. Reset positions and state in memory.
```

**Seen in:** *Super Meat Boy*. You are running again before you can get annoyed.

**Common mistake:** A slow death animation that nobody can skip.

---

## 15. The Surprise Reward

**Abstract:** Keep most rewards small and make a few of them huge. Not knowing is the fun part.

*Figure 15: Small, small, small, jackpot, small. You never know which chest it is. Most chests are fine; one of them makes the whole session.*

**How to build it**
- **Always give something.** An empty chest just feels bad.
- **Make the big one rare.** Start around 1 in 20.
- **Build up the reveal.** Two seconds of suspense before the prize.

**Paste this into your AI**
```
Make chests drop a small reward most of the time and a huge one about 5% of the time. Guarantee a huge one after 30 chests. Add a short reveal.
```

**Seen in:** *Vampire Survivors*. A chest can hold one, three or five upgrades.

**Common mistake:** Selling the surprise for real money. That is gambling, not fun.

---

## 16. Race Your Ghost

**Abstract:** Let players compete with their own best run. The opponent is always exactly good enough.

*Figure 16: You, now, versus your best run: 0.4 seconds ahead of yourself. You are racing somebody who plays just like you.*

**How to build it**
- **Record the best run.** Save position and rotation over time.
- **Play it back see-through.** It must never block or distract.
- **Show the gap live.** "0.4 s ahead" is all they need.

**Paste this into your AI**
```
Record the player's best run as position and rotation 20 times per second. Replay it as a see-through ghost with no collision. Show the time gap live.
```

**Seen in:** *Trackmania*. You restart again and again to beat a ghost by a hair.

**Common mistake:** Only offering the world record. Most players will never get near it.

---

## 17. The Hidden Shortcut

**Abstract:** Hide a faster way. Finding it makes players feel smarter than the game.

*Figure 17: The same start and finish, with the road everyone sees and one path only for the curious: the gap one player spots.*

**How to build it**
- **Leave a small clue.** A gap, a coin, a crack in the wall.
- **Make it take skill.** Finding it is step one. Using it is step two.
- **Let it save real time.** It has to be worth telling a friend.

**Paste this into your AI**
```
Add one hidden shortcut to each level. Hint at it with a small visual clue. It should take skill to use, and save 10 to 15% of the level time.
```

**Seen in:** *Super Mario Bros.* Run along the ceiling and you find the warp zone.

**Common mistake:** Hiding it so well that nobody ever finds it.

---

## 18. Tension and Release

**Abstract:** Follow every intense moment with a quiet one. Without rest, nothing feels intense.

*Figure 18: Fight, breathe, bigger fight, breathe, boss. Each peak is higher than the last, with room to breathe between.*

**How to build it**
- **Plan the peaks.** Draw the curve before you build the level.
- **Give real rest.** No enemies, softer music, a nice view.
- **Save the highest for last.** Each peak should beat the one before.

**Paste this into your AI**
```
Pace each level as peaks and rests. After a big fight, give 20 to 30 seconds with no enemies and calmer music. Make every new peak harder than the last.
```

**Seen in:** *Left 4 Dead*. A hidden director builds the pressure, then lets you breathe.

**Common mistake:** Constant action. After five minutes it is only noise.

---

## 19. Tools That Open the World

**Abstract:** Show players a place they can't reach yet. Later, give them the tool that gets them there.

*Figure 19: Hour 1, too high to reach. Hour 3, you found a grappling hook. The world didn't change; the player did.*

**How to build it**
- **Show the locked place early.** They need to remember it.
- **Give a tool, not a key.** It should also be fun everywhere else.
- **Lead them back.** Pass the old spot soon after they get it.

**Paste this into your AI**
```
Place three areas the player can see but not reach. Later, give them a movement tool that opens all three. The tool must also be useful in normal play.
```

**Seen in:** *Metroid*. The Morph Ball turns tiny gaps into new paths.

**Common mistake:** A tool that works on one door and is never used again.

---

## 20. Systems That Collide

**Abstract:** Make simple rules that affect each other. Players will invent things you never planned.

*Figure 20: Four simple parts and a dozen things that can happen. Fire burns grass, grass hides you, you glide on wind, wind spreads fire.*

**How to build it**
- **Write rules, not scripts.** "Fire burns grass", everywhere, always.
- **Connect every new thing.** Each should touch at least two others.
- **Leave the exploits in.** If it's fun and fair, it's a feature.

**Paste this into your AI**
```
Define global rules between elements: fire burns grass, wind spreads fire, water puts it out. Apply them to every object, the player and enemies too.
```

**Seen in:** *Breath of the Wild*. Burn the grass, and the rising air lifts your glider.

**Common mistake:** Blocking every clever solution so only yours works.
