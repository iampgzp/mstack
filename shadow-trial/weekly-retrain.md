# Weekly retrain

Fridays, after the report. The goal: improve the harness with small, evidence-backed changes, and only promote a change that wins on data it wasn't tuned on.

## Steps

1. **Freeze the week.** Copy this week's scored rows and their trigger inputs into retrain/<date>/. You need at least 40 rows; otherwise log "skipped: n too small" and stop.
2. **Time split.** Oldest 60% = tune, newest 40% = check. Don't look at check-row gold until the backtest.
3. **Miss analysis (tune rows only).**
   - decision confusion per channel type
   - predicted vs actual emoji, and reacts with no react option
   - reply rows with no text at closeness 4+, grouped by intent and cause: missing fact, wrong stance, too long, generic ack, invented fact
   - over-replies by channel and trigger type

   Counts only. Never quote sensitive rows.
4. **Candidate.** harness v(N+1) = the current harness plus **at most 3** targeted rule changes, each tied to a counted miss pattern. Prefer drafting rules, emoji rules, thresholds or option layout over new features. Stay inside the blindness rules.
5. **Tune check.** Choose any numeric changes on tune rows only.
6. **Backtest on check rows.** Re-draft with the candidate using pre-trigger context only, keep the current harness's drafts, grade all distinct texts from both in a separate shuffled, unlabeled pass by the rubric, and score both.
7. **Promote only if,** on check rows, all of these hold:
   - decision match is at least current + 2 points
   - M2 is at least current
   - M1 is at least current - 2 points
   - no channel type loses more than 5 points of decision match

   If all pass, copy the candidate to harness_v(N+1).md (the hourly run picks it up) and keep the previous version as the side-by-side arm. Otherwise keep it in the retrain folder and record why.
8. **Log** in harness_changelog.md: date, versions, n tune / n check, the changes in plain words, the metrics for both, the decision and why, and caveats (same-model drafting and grading, small n).
9. **Report** one line in the Friday report: "Retrain: promoted vN+1 (...)" or "Retrain: kept vN (reason)".

## Guardrails

- At most one promotion per week.
- If the last two promotions both lost on the next week's live data, pause promotions and flag it.
- Never change the grading rules and the harness in the same week.
- Keep candidates and grading files in a durable folder.
