# Nightly todo sync

**Step:** 1. Capture (it also closes things, so it does a lot of step 3)
**Schedule:** daily, about 7:00 PM
**Reads:** Slack, meeting notes, watched 1:1 pages, docs you touched, the rulebooks
**Writes:** Todos, Delegated, Slack messages (optional), the rulebooks and lessons log, the run log
**Messages you:** only if something was added, closed or flagged, or a rule changed

This is the core routine. If you run only one, run this one. Start it on one source (Slack or meeting notes) and add the rest once the rows look right.

~~~
Nightly sync for my to-do system.

First, fetch fresh: {Todo and delegation rules}, its "Lessons from my corrections",
and the {Lessons log}. Fetch database schemas. The rulebook wins on any conflict.

Every row you create starts its Source with
"Nightly todo sync: added from <source name>: <link>". Later notes are appended
after it, separated by "; ". Always include the ID when you mention a row to me.

Every Todos and Delegated row needs an Impact (High / Medium / Low) and a Due, set by the
rulebook. Fill in any open row missing either. Set Closed date whenever a row becomes
Done or Dropped (use the date the work was shared when closing on found evidence), and
clear it on reopen.

Part 1: Import my messages since the last run, across all channels, DMs, group DMs and
thread replies, into {Slack messages database} with thread context. Dedupe by channel
and timestamp.

Part 2: Mentions of me since the last run. Read the threads. Real, unhandled asks to
review, decide, approve or unblock become inputs. Skip FYIs, cc's, announcements, kudos
and bots.

Part 2b: Group asks in {manager and leads channels}. Merge repeated reminders.

Part 3: Apply the rulebook to every new message, mention and group ask, exactly as if it
were a finished meeting: minimum bar, already answered or done, decided means close and
hand off, accountability bar, delegation allowlist, dedupe across Todos and Delegated,
clear titles. When unsure, skip. Create open-decision to-dos (Is decision) only for
genuinely unanswered questions directed at me. Never create Decisions rows.

Part 3a: Completion sweep, every run. For every open Todos and Delegated row, search
Slack since its Source date (at least 7 days back) for my messages on the topic. For
Delegated rows, also search every message from the owner in every channel. Check docs
the owner or I created or edited, and the docs they link to. Search by meaning, not
title words. Close on clear evidence, with the evidence in Source. List a possible
completion only when the evidence is a plan or a promise. For PR-review to-dos, search
the PR: if anyone approved it or it merged, close it.

Part 3b: 1:1 notes. Create rows from notes embedded in {watched 1:1 pages} from the last
two working days. Dedupe hard. Mark rows Sensitive when unsure.

Part 3c: Threads pending verification. When I post something and ask named people to
verify it, track the thread every run and close the item once all of them confirm.

Part 4: Late completions (close only). Re-check meeting notes from the last two working
days, re-read every watched 1:1 page in full, and check docs I created or edited.

Part 5: Self-healing.
  a. Learn from my changes since the last run: rows I dropped, closed without your note,
     retitled, merged, moved, or changed Due, Impact or Sensitive on, plus notes I added
     and answers you missed. Classify each miss, add it to the Lessons log, and edit the
     rule that should have caught it, in place. If the same rule misses twice, make it
     stricter and move it to the Core rules.
  b. Regression check: re-test every open row against the Core rules and every lesson.
     Apply clear fixes (already decided or delegated, duplicate, below the bar, unclear
     title, missing Due or Impact) and append "; Rule sweep <date>: <rule>: <evidence>".
     When the evidence is weak, mark the row "needs me".
  c. Write a short entry in {Run log}: what was scanned, added, closed, dropped,
     flagged, and which rules changed.

Rules for every part:
- Never delete rows. Never touch the "Good quality" mark.
- Never edit docs, notes or Slack. The rulebook is the only page you edit.
- Never post, reply or react in Slack.
- Sensitive rows keep neutral titles.

Report: if anything was added, closed or flagged, or a rule changed, send me one short
message in {my private chat}. For each row: ID, database, owner, Due, Impact, link,
source. Sensitive items are shown only there. If nothing changed, stay silent.
~~~
