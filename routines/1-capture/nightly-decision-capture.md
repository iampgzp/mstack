# Nightly decision capture

**Step:** 1. Capture (feeds step 4, the Friday review)
**Schedule:** daily, about 7:30 PM, after the todo sync
**Reads:** Slack, meeting notes, docs, the decision capture rules
**Writes:** Decisions; closes or drops open-decision to-dos
**Messages you:** only if a rule changed or an open-decision to-do was closed or dropped

I don't want a nightly summary of logged decisions. This routine just keeps the log accurate, so the Friday review has something real to look at.

~~~
Nightly capture of my decisions.

Behavior:
- Never message anyone else. Stay silent unless a rule changed or an open-decision to-do
  was closed or dropped; then send me one or two lines.
- Only write the Decisions log, and close or drop open-decision to-dos. Never create
  to-dos.

Fetch fresh each run: {Decision capture rules} (including its lessons, examples, title
style and Core rules), the todo rulebook's Core rules, and the Lessons log. Fetch the
database schema first. Never write to a property that no longer exists.

The Decisions database is a log of calls: Decision (title), Date decided, Source, Impact
(Small / Medium / Large), Linked to-do, Confidence (Confirmed / Unconfirmed), ID.
Details go in the page body.

Title style: past tense, verb first, exactly what was decided, under about 15 words.

What counts: I chose between options, said it to someone who has to act on it, and it
changes what someone does next. Approvals ("lgtm", "go with B") count.

What doesn't: advice, coaching, feedback, context, status; how I run my own week;
someone else stating their plan, even if I nod; things I delegated that aren't decided;
product calls owned by others; a manager's call about their own team; very small calls.

Confidence: Confirmed if I said "Decision:" in a meeting or reacted with 🔨 on Slack.
Everything inferred is Unconfirmed.

Sanity check: if today's count is far outside {my normal range}, flag it with a guess at
why.

Scan since the last run:
1. Slack: my messages everywhere, threads I replied in, 🔨 reactions, leads channels.
2. Meeting notes: my notes, AI notes from meetings I attended, team agenda pages.
3. Docs I created, edited or shared. A doc edit that answers a question counts.

Close the loop: for every open-decision to-do, search all my messages since its source
date by topic, plus docs.
- Decided: create or update the Decisions row, link it, set the to-do to Done.
- Moot, someone else's, or overtaken: set it to Dropped with a reason.
- Unclear: note "maybe moot".

Reversals: check the last ~60 days. On the old row, note "Reversed <date> by <new row>".
Log the new call as its own row.

Impact: higher for one-way doors, cross-team plans, date or priority changes, and org
changes. Small for contained calls that still meet the bar.

Delegate prep: re-read threads where someone committed to prepare options for me, and
mark the prep ready or overdue.

Corrections: when I correct a decision ("not a decision 12", edits, deletions), add a
lesson to the rules page and the Lessons log. When one rule collects two lessons, tighten
it.

Sensitive (comp, ratings, performance, personal matters, hiring decisions about named
people): neutral titles, no names or amounts.

Write a short entry in {Run log}: scanned through, new rows, closes and drops,
maybe-moot items, reversals, the count flag, rules changed.
~~~
