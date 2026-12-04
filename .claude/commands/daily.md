---
description: Daily Lock-In brief - today's starts, pending locks with thresholds, and swaps
argument-hint: [YYYY-MM-DD]
---

Daily brief for today (or the date given: $ARGUMENTS, passed as `--date YYYY-MM-DD`). Answer in under 15 lines; only what's actionable or new.

1. Run `./gm.py changes`, `./gm.py roster`, `./gm.py lock` (pending calls from box scores) and `./gm.py week`, adding `--date YYYY-MM-DD` before the command if a date was given. Stop if any prints `REFUSING`.
2. If a starter or today's feeder has a status tag, a rest-risk back-to-back, or news since yesterday, call `scout` with that player list. Rerun `./gm.py lock "<player>" <score> --play P` if the scout's evidence changes a play probability.
3. Report, in this order:
   - **Lock now:** ask the Owner which locks they made since the last brief (Sleeper's `starters_points` reveal a lock only after the player plays again) and record each with `./gm.py lock "<player>" <score> --commit` before planning. Then each pending `DECISION` line (pooled week: slots re-chosen each tip window, locked players movable): LOCK with its deadline, HOLD with the tip it names, RELEASE (his slot is worth more open). Quote the lane line beside it as context. A ± after a gap is its sampling error; a gap inside it is a tie.
   - **Lineup:** the `Pooled plan` row of `./gm.py week` is the next tip window's lineup: who plays, who holds a score, and who must lock before his tip. Give it as moves from Sleeper's current lineup before that window's first tip.
   - **Lane context:** the `Lock lines` row and the base lineup changes are the lane model (one slot per starter all week). Give a lock line for a score tonight's lineup actually rolls; where a lane move contradicts the Pooled plan, follow the plan and say so.
   - **Fix:** any `Out` player on the bench, IR-eligible player not on IR, empty slot, or league move that matters.
   If nothing is actionable, say "Nothing actionable today."
4. Log any material recommendation in `private/notes/recommendations.md`. For a lock call, log the matchup line and the EV line, since `review` judges locks on EV lines only.

Stream check: `./gm.py fa`'s "Stream this week" block gives ΔTeam (whole-team gain this week, rotation included) per add/drop. Consider a stream when ΔTeam ≥ ~5 FP and the season ΔV/wk cost is small. A rolling-waiver claim costs our priority. A free agent is an instant add only until his team tips this week; after that he is a waiver claim (`fa` tags him).

Close calls (score within ~2 FP of its line): `./gm.py lock "<player>" <score>` also prints the lane-model whole-team total and the pooled week's lock / hold / give-up totals; the `DECISION` line decides, and the lane lines and `Lane plan` timing are context. It assumes the score is from his latest game that has tipped; pass `--game YYYY-MM-DD` otherwise.

Lock lines are matchup lines in the live week: `lock` and `week` already lower them as a favourite and raise them as an underdog, from every team's current state. Before the lock calls, ask the Owner which opponent locks Sleeper's matchup view shows and record each with `./gm.py lock "<their player>" <score> --commit`. Quote the matchup line. `week` adds the EV line when they differ by 0.5 FP or more, and `lock` always prints both. Call a 1–2 FP gap a lean, since the win model is overconfident.
