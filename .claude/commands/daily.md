---
description: Daily Lock-In brief - today's starts, pending locks with thresholds, and swaps
argument-hint: [YYYY-MM-DD]
---

Daily brief for today (or the date given: $ARGUMENTS, passed as `--date YYYY-MM-DD`). Answer in under 15 lines; only what's actionable or new.

1. Run `./gm.py changes`, `./gm.py roster`, `./gm.py lock` (pending calls from box scores) and `./gm.py week`, adding `--date YYYY-MM-DD` before the command if a date was given. Stop if any prints `REFUSING`.
2. If a starter or today's feeder has a status tag, a rest-risk back-to-back, or news since yesterday, call `scout` with that player list. Rerun `./gm.py lock "<player>" <score> --play P` if the scout's evidence changes a play probability.
3. Report, in this order:
   - **Lock now:** each pending `DECISION: LOCK` (pooled week, slots re-chosen daily), with score vs its lane line (the matchup line in the live week). List each HOLD with its deadline and each RELEASE (his slot is worth more open). The `Pooled plan` row of `./gm.py week` is the next game day's lineup. Deadline: the one `gm.py` prints, the slot's next tip in CT (date-level when tip times are missing: check the tip time in Sleeper). For a LOCK via, give the move (who goes into which slot, who goes to the bench) and its deadline. Also list WAITs with the threshold. Sleeper's `starters_points` reveal a lock only after the player plays again (a starter showing an earlier game this week is locked at it), so ask the Owner which locks they made since the last brief, and record each with `./gm.py lock "<player>" <score> --commit` before planning, so `week` and `fa` stop feeding those slots.
   - **Tonight's lock lines:** the `Lock lines` row of `./gm.py week` (score that should be locked for each slot playing today). Say plainly that a line is for tonight's new score: a current score left unlocked is lost at his next tip, and its call is the WAIT above. Bench players' "via" lines are shared: the best bench score takes the lowest line it reaches.
   - **Before tip today:** players who must be in a starting slot (starters playing today plus the rotation plan's feeds for today, as "move X into SLOT for Y").
   - **Fix:** any `Out` player on the bench, IR-eligible player not on IR, empty slot, or league move that matters.
   If nothing is actionable, say "Nothing actionable today."
4. Log any material recommendation in `private/notes/recommendations.md`. For a lock call, log the matchup line and the EV line, since `review` judges locks on EV lines only.

Stream check: `./gm.py fa`'s "Stream this week" block gives ΔTeam (whole-team gain this week, rotation included) per add/drop. Consider a stream when ΔTeam ≥ ~5 FP and the season ΔV/wk cost is small. A rolling-waiver claim costs our priority. A free agent is an instant add only until his team tips this week; after that he is a waiver claim (`fa` tags him).

Close calls (score within ~2 FP of its line): `./gm.py lock "<player>" <score>` also prints the lane-model whole-team total and the pooled week's lock / hold / give-up totals; the `DECISION` line decides. It assumes the score is from his latest game that has tipped; pass `--game YYYY-MM-DD` otherwise.

Lock lines are matchup lines in the live week: `lock` and `week` already lower them as a favourite and raise them as an underdog, from every team's current state. Before the lock calls, ask the Owner which opponent locks Sleeper's matchup view shows and record each with `./gm.py lock "<their player>" <score> --commit`. Quote the matchup line. `week` adds the EV line when they differ by 0.5 FP or more, and `lock` always prints both. Call a 1–2 FP gap a lean, since the win model is overconfident.
