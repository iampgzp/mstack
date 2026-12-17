# Shadow trial

**Step:** 4. Review
**Schedule:** hourly on weekdays, 9 AM to 7 PM; report and retrain on Fridays, about 6 PM
**Reads:** your incoming Slack (read-only), the hub
**Writes:** local files only (drafts, scores, summaries)
**Messages you:** Fridays only, with the weekly report

Every hour, your agent reads your incoming Slack and blind-predicts what you'll do with each message: reply (and what you'd say), react (with which emoji), or ignore. A day later, a separate grading pass compares the predictions to what you actually did, without knowing which version wrote them. The misses show up in the Friday report and turn into better rules. Nothing is ever sent.

The full method is in [shadow-trial/](../../shadow-trial). These are the two prompts.

## Hourly run

~~~
Run one hour of the reply shadow trial. NOTHING is ever sent, posted, scheduled, drafted
or reacted in Slack. You are read-only there. Results are shown only to me. Count
sensitive items; never quote them.

1. Draft first, blind. Find new messages since the last run that could prompt a
   response from me: DMs, group DMs, @-mentions, replies in threads I'm in. Skip bots,
   my own messages and anything already drafted. Draft right away, before I'm likely
   to respond. Use the highest-numbered harness_vN.md as the primary and follow it
   exactly, and the previous version as the side-by-side arm. Read my principles as
   voice and stance guidance. Use pre-trigger context only: never look at anything I
   wrote afterwards, and skip the trigger if my real reply surfaced. Save the triggers
   and write the drafts with the helper script.

2. Score matured drafts (at least 24 hours old, unscored). Record what I actually did:
   replied (text), reacted (which emoji), or nothing. Grade every distinct candidate
   text from both versions in a separate, shuffled pass with no version labels, using
   rubric.md. Then score and run summarize.py.

3. Never change the harness or principles in an hourly run.

Stay silent.
~~~

## Friday report and retrain

~~~
Friday shadow trial report, then the weekly retrain.

Report (one message to me):
- This week's scores: text best-of-3, best-of-3 including the action option,
  option-1 would-send, decision match, no-reply recall, and the sample size.
- A side-by-side table of the current and previous harness versions: decision match,
  best-of-3 incl. action, text best-of-3, react recall, emoji match.
- The top 2 failure patterns, described without quoting anyone.
- Sensitive examples as counts only.

Then run the retrain in weekly_retrain.md. Promote harness v(N+1) only if its promotion
test passes. Log it in harness_changelog.md, and end the report with one line:
"Retrain: promoted vN+1 (reason)" or "Retrain: kept vN (reason)".
~~~
