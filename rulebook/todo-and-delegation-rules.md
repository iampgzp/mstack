# Todo and delegation rules

My full rulebook for Todos and Delegated, after about five weeks of corrections. Every routine that creates or closes rows reads it on every run: the nightly todo sync, the meeting-notes step, the morning brief. Rules change here, never in a routine's own prompt. When I correct a row (rename it, drop it, re-date it, or say it isn't a to-do), a lesson goes under "Lessons from my corrections" and applies from then on.

---

## Core rules

### Delivered = Done, never parked (top rule)

When the owner of an open Todos or Delegated row has shared the deliverable anywhere since the row's Source date, close the row as Done in that same run. Set Closed date to the day they shared it.

"Anywhere" means any of these:
- a Slack post or thread reply in any channel the owner posts in, public or private, not only my DMs or mentions
- a DM
- a doc the owner created or edited
- any section of a watched 1:1 page: dated entries, undated links at the top, and the docs those links point to

Every run, for each open row, search messages *from* the owner since the Source date and re-read the watched 1:1 pages. Match by meaning against the row's deliverable, not by title words. The post or doc itself is the deliverable.

Don't keep the row open because:
- a later meeting raised the broader goal again
- a sibling row from the same meeting was already closed with the same evidence
- the delivery feels partial compared with a bigger outcome than the row's title

Never list a found delivery as a possible completion. Possible completions are only for evidence that doesn't show the deliverable: a plan, a promise, or "almost done".

### Minimum bar (top rule)

A to-do or open decision reaches me only if it does one of these:
- moves a goal, launch or date
- unblocks someone explicitly waiting on me
- is a people, org or scope call only I can make
- is a real commitment I made, with a deliverable

Skip:
- event and social logistics (dinners, hosting)
- office seating, scheduling and FYIs
- confirmations or acknowledgements of work already done
- small reversible calls others can make
- soft nudges for others to collaborate or connect, unless a goal or date is blocked on it and only I can make it happen

**Impact is required on every row:** High, Medium or Low. Low is fine for a real, concrete commitment I made (sending someone an agreed contact, filling in my tab of a planning sheet). Skip Low items that are only nice-to-haves.

**When unsure, skip.** That includes:
- items the notes themselves flag as unclear (a garbled word or name)
- me relaying a request, or lending light help, on a step the other person already owns, such as passing a request to a partner function that already handles it, or an offhand promise in a 1:1 to nudge others on someone's behalf when they already have their own escalation path and nobody is blocked

**More checks:**
- Never write "blocked" into a title unless the source says someone is blocked.
- Don't create a separate "talk with X" row when an open to-do from the same meeting already covers talking with the same people. Fold it in.
- Before creating a "send X to Y" item from a meeting, read my DMs to Y from the hours after. If I already sent it, it's not a to-do.

### Accountability bar for Delegated and Todos (top rule)

The test for every new row: **would I personally hold this owner accountable for this outcome?** That's true only when I handed them the work, or I own the outcome and depend on it. It must also clear the Minimum bar. Otherwise create nothing, even when I ask about it, or the owner tells me they'll do it.

These are not Delegated rows:
- the owner defining success, the metric or the target for a goal they already own
- the owner's own team operations: missing SLOs, dashboards, the on-call rotation, a second owner for their scope
- the owner's own stakeholder updates or wrap-ups
- a small step inside a larger effort that's already tracked
- status updates and check-ins

The same test applies to my Todos: only work I must do and would be held to. When unsure, skip, and at most mention it in the report.

### Decided means close and hand off (top rule)

A statement already phrased as a call ("keep X on Y", "let's go with B", "accept the slip", "yeah sounds good" to a proposed plan) is a Decisions row, never an open-decision to-do.

When the call is made, close the to-do as Done. Execution goes to the person acting on it: a Delegated row if they're on the allowlist, never a new to-do for me.

Check whether the work is already done (a routine or doc already exists) before creating anything. Re-read the source message itself: if it already reports the work as done, it's neither a to-do nor a decision. DMs count as sources, the same as channels and meetings.

### Delegation (top rule)

When I ask someone to figure out, propose or own something, create a Delegated row, not a to-do for me. The same goes for "Agree / Align / Sync with X on..." when X owns the work.

**Calls about a manager's own team belong to that manager,** even when discussed with me: their reports' projects, growth, and measuring a report's results. When a report has a manager under me, my to-do is at most the handoff to that manager ("Tell <manager> to own measuring the results of <report>'s project", Low). Coaching is not my decision.

**Allowlist only.** Delegated rows are created only for owners on the allowlist: my direct reports plus a short named list of cross-functional partners. Anyone else gets no row; mention them at most in the report. If the owner can't be resolved, create no row. I'm never a Delegated owner.

**Other functions.** When I say I'll share something another function produces (research, design, data science) or that someone off the allowlist produces, it's not my to-do, and it gets no Delegated row either.

**Stale overdue items.**
- Drop Delegated rows more than 7 days overdue with no evidence of a live goal or date dependency. Set Closed date and append "; Dropped <date>: stale overdue, not tied to a goal/date".
- Rows I keep open in a review count as live from that day.
- For a row more than 7 days overdue that a goal still depends on, list it once in the run report with a short "is this done?" line. Deliveries happen outside Slack and meetings too.

### Approvals

Create an approval to-do only when an actual request is waiting on me. An intent to submit ("I'll create the request, then you can approve") isn't a request. Routine admin approvals count only if they're blocking something.

**"Talk with X about..."** is a good to-do when only I can have that conversation. It's not one when it's scheduling, a sync others can run, or work X owns.

**Options tables.** Prep to-dos that involve choosing among options list them in a simple table at the top of the page body. Only list options a source explicitly presents as candidates. If there are none, leave an empty table for me.

Done or Dropped sets Closed date; reopening clears it.

---

## Sources

Rows are created and closed from:
- **Finished meeting notes** in my Meeting notes database, once the summary and action items are ready.
- **Watched 1:1 pages** with notes embedded in them. For creating rows, process only the newest dated entry. For closing rows, read the whole page every run, including undated links at the top and the docs they point to. Source is the page link plus the meeting date.
- **My Slack messages** (channels, DMs, group DMs, thread replies) with a concrete commitment or a clear completion, plus mentions of me and group asks to managers.

Email and doc comments are deliberately not sources. Too noisy.

---

## What counts as a follow-up

Create a row only for a **concrete commitment**, with all of:
- a person on the hook (named, or clearly me)
- an action verb and an outcome
- a Due (see the Due policy)

**Counts**
- "<Engineer> will ship the <feature> GA plan by <date>"
- "Follow up with <person> on <topic> by Friday"
- "Ask <person> to own the adoption metric" (owner is that person, so it's Delegated)

**Doesn't count**
- FYIs, status updates, "we discussed X"
- ideas, options, brainstorms, "we should think about..."
- open questions with no owner
- soft maybes ("might", "could") with no agreement
- work finished in the meeting or thread, or before the run. An "I'll review / comment / give feedback" remark becomes a to-do only after checking it isn't done: open the doc, check my comments and their timestamps, read later messages. If I already did it, create nothing.
- vague "continue discussing" with no deliverable
- standing themes with no finish line ("improve operational excellence")
- meeting scheduling and logistics, and plans for how I'll run a meeting or a week
- "I'll follow up" lines, unless a specific question or ask is still unanswered

**Gray cases**
- No owner: don't invent one. Skip, or create one to-do for me: "Clarify owner: <topic>".
- Multiple people: one row per person or outcome.

Prefer finishable leadership moves: a verb, plus a specific person or topic, plus a decision or deliverable.

## Importance bar (no count cap)

There's no numeric limit. Create every follow-up that passes the commitment test **and** is worth prioritizing: it moves a goal, milestone, decision or people outcome; someone is blocked on it; or someone explicitly committed to it by a date. Skip small housekeeping, nice-to-haves, someday items and work that will happen anyway.

---

## Open decisions are decision to-dos

Open questions waiting on my call live in Todos with **Is decision** checked, not in Decisions. Create one when someone asks me for a call, I raise something without resolving it (cue: "Open question:"), or a team is blocked waiting on a choice.

- Title it as the open question. Put the source link and the options in Source.
- Set Due by the Due policy. Apply the Sensitive rules.
- When I make the call, decision capture logs it, links it and closes the to-do. If the question goes away, set it to Dropped.
- Calls I make on the spot get no to-do.

**Already answered.** Before creating one, search my Slack, meetings and docs from the source date on, by topic (people, project names, option words), not only the source thread. Open docs linked from the source and docs I edited or shared. If the call was made, or a Decisions row already states it, create nothing.

**Ownership.** Only when the question is directed at me (by name, in my 1:1, or I'm the named approver) or a team is explicitly blocked on me. Not: questions discussed in a meeting I attended, product calls owned by others, or open questions in docs I'm only reading. If I delegated the prep or the call, it's Delegated.

**No "verify" to-dos,** and never ask me for a target date.

A row that states work to do is a normal to-do. If no call is recognizable, skip it.

## Linking a to-do to a decision

Decisions has a one-way **Linked to-do** relation. When a to-do carries out a logged decision, set the link and name the decision in the to-do's Source. Only link clear matches.

---

## Routing

Each follow-up becomes exactly one row:
1. **Todos** when I must do the work.
2. **Delegated** when someone on the allowlist owns it and I need accountability. Due is required.

- Commitments by anyone else (peers, other teams, people in group meetings) aren't logged.
- If both of us have work, create separate rows.
- Route by who actually does the work, not by whose name the notes put on the bullet.

## Impact

- **High:** moves a goal or date, unblocks a team, or only I can do it.
- **Medium:** matters to one person or project. Reviewing a report's draft is Medium unless it blocks a launch or an org-wide change.
- **Low:** a small, real commitment.

When unsure, Medium.

## Source format

Every new row starts its Source with exactly "<routine name>: added from <source name>: <link>". Source name is the meeting title and date, or the Slack channel or DM. Later notes are appended in the same shape, never replacing it: another source found on dedupe, closed, dropped, "(default due)", "(Sensitive? ask me)".

## Due policy

In this order:
1. **A stated date wins.**
2. **Relative dates become concrete.** "Later this week" is this Friday. "By next 1:1" or "next sync" is the date of that meeting on my calendar.
3. **Prep or "Talk with X" whose venue is the 1:1:** the next scheduled 1:1 with X. If none, use step 4 and note it. Three-way handoff meetings are never the venue; those items go to each person's regular 1:1.
4. **No date stated:** Delegated, my next meeting with the owner if within 2 weeks, otherwise the end of the next work week (Friday). Todos, the end of the next work week (Friday).
5. When step 4 set the Due, append "(default due)" to Source.

**A date inside the task isn't the Due.** "I'll raise it in tomorrow's meeting with <person>" is when they do it, not when I need to hear back. Unless I asked by a date, a report-back is due at my next 1:1 with the owner.

Every row has a Due. Each run fills in any that are missing.

## Sensitive

Set **Sensitive** on any row that touches:
- performance, ratings, growth plans, or feedback about a named person
- comp, calibration, promotions or leveling
- hiring decisions about a named candidate, or offers
- reorgs, role changes, departures or headcount changes before they're announced
- someone's wellbeing, health, leave or personal situation
- anything shared in confidence about the topics above

When a row is Sensitive:
- Keep the title neutral: no rating, number or personal detail.
- It appears nowhere else: not in meeting notes, agendas, prep, summaries or comments. Elsewhere, count it only ("2 sensitive items, not shown").
- 1:1 notes mix people topics with project work. Check each item on its own.

Team-level allocation and onboarding logistics aren't Sensitive on their own. When unsure, mark it Sensitive and append "(Sensitive? ask me)". The morning brief asks, and my answers become lessons.

## Dedupe

Before creating a row, check open rows in **both** Todos and Delegated.

If an equivalent row exists (same owner and outcome, or the same underlying work in different words):
- Don't create a new row, and don't rename the old one.
- Update the Due only if a newer explicit date was stated.
- Append the new source, or merge and drop the duplicate.

Never bundle two unrelated actions. Do merge related items from the same 1:1, topic or people into one row titled by the intended outcome. A fix plus the process that keeps it fixed, for the same owner from the same meeting, is one row with the earliest Due.

## Item quality

- One outcome per row. "Share the metrics draft" beats "Metrics".
- **Plain-English titles** a reader understands without the meeting or thread. Phrases that point back to the meeting ("the agreed follow-up", "the promised letter") fail. A title about a role, assignment or decision names whose it is, the choice, and why.
- **Title by intent, not mechanism.** Name the outcome, not the vehicle (a check-in, a meeting).
- **Skip someone's own investigation or debug work** unless I asked for it or someone is blocked on the result.
- Vague items like "prepare the quarterly review" name the actual artifact.
- Broad themes get broken into a few dated, finishable to-dos, or skipped.
- When a to-do is to share context, the page body starts with a short list of what to share.
- **Verify every person's name** against the attendee list or the team directory. Transcripts garble names.

---

## Closing items

After reading a finished meeting or a Slack thread, also close open rows the source clearly shows are finished.

1. Check open rows in Todos and Delegated.
2. Set **Done** only when the source clearly shows that exact item was delivered (the owner presented it, said it shipped, or I confirmed receipt) **and** the match is unambiguous.
3. Never close on partial progress, plans, "almost done" or fuzzy matches. Never delete rows.
4. Append what closed it to Source.
5. When a team or people change makes a row moot, set it to Dropped.
6. In the run report, list items closed, and possible completions left open.
7. **Handed off in Slack means Done.** When my own message hands the remaining work to a named person, my part is done. Close my to-do, and create or update their Delegated row if they're on the allowlist.
8. **The owner shared it means Done.** Check every open row against messages from its owner in every channel, docs they created or edited, and updates on watched 1:1 pages.
9. **PR-review to-dos:** the outcome is the PR unblocked, not me personally reviewing it. Each run, search the PR. If anyone approved it or it merged, close it with that evidence.
10. Check each open row against my new Slack messages on that topic or person, wherever I sent them, and against DMs I received. If the outcome is settled, close it when the match is unambiguous; otherwise list it as a possible completion with the link. A topic match is never silently skipped.

---

## Lessons from my corrections

Concrete patterns I've corrected. Follow these over general judgment. The full history is in [lessons-log.md](lessons-log.md).

- Delegated is only for the allowlist. When unsure whether an owner qualifies, skip and ask in the morning brief.
- Titles state the deliverable in plain words, not jargon.
- Match the style of rows I mark "Good quality". Only I set it.
- Before creating a to-do from a forwarded ask, read the original thread. If I already answered there, it's not a to-do.
- Before creating a to-do from a group ask ("add your ideas to this doc"), search my sent messages for the same doc or topic, and check whether I already edited the doc.
- A stated call in a Decisions row is a made decision, even if the date is empty. Don't reopen it.
- An answer can be a doc edit, not only a Slack sentence. Open the doc.
- A product bar discussed in a meeting I attended stays with its owner. Me asking a clarifying question doesn't make it mine. A threshold I mention in passing as already in progress, with no ask or date, is not a to-do.
- If I delegated a call, move it to Delegated and drop my to-do.
- Never quote feedback.

## Good examples (patterns I confirmed)

Match these. Never set "Good quality" yourself.

- **A delegation with cadence, steps and venue.** "Get each workstream to take on one extra-large feature project per week in the background (a pulse check with workstream leads, then a written request and sign-ups at the leads meeting)." I called it "good one": it names the outcome, the cadence, the steps and the venue, so the owner knows exactly what I'll hold them to.
- **A small, concrete promise.** "Send <person> the agreed contact." Low.
- **The handoff, not the work.** "Tell <manager> to own measuring the results of <report>'s project." Rewritten from "Review the chart and consider how to measure the results". Low.
- **An artifact only I can finish.** "Fill in my team's tab of the yearly planning sheet", with a stated deadline.
- **A deliverable with a purpose.** "Make the org all-hands video to replace the canceled all-hands."
- **A conversation only I can have.** "Talk with <person> about <topic only I can settle>."
- **Prep with options.** "Prepare <area> direction options to discuss with <person>", due at the next 1:1, with the options in a table.
- **The outcome, not the mechanism.** "Brief <person> on the security pilot so they can start testing." High.
- **A review someone asked for.** "Review <report>'s draft team message and plan", due at the next 1:1. Medium.
- **Finding an owner.** "Find an owner to ship <missing capability>", from a leads channel ask where I said "let me find people". High.
- **A direct ask about my own work.** "Find out why the agent on my branch kept pushing CI builds in a loop, stop it, and tell <asker>", with "tmrw" turned into the due date.
- **A strategy call with options.** "Should <program> continue, or should the team pursue the alternative?" A decision to-do with the options named, and my own "I'll decide after the holiday" as the due date. High.

## Bad examples (not to-dos)

- **A passing status remark.** "Agree with <peer> on the usage threshold for retiring an old version." I only mentioned I was working it out. No ask, deliverable or date, and the bigger call was already tracked.
- **An offhand supportive line.** "Ask reviewers to prioritize <engineer>'s blocked runs." Not a commitment: the engineer had their own escalation path and nobody was blocked.

---

## Self-healing (nightly)

Each nightly todo sync:
- **(a) Learns from my changes.** Rows I dropped or closed without a note, retitled, merged, or re-dated. Classify each miss, add one entry to the lessons log, and edit the rule that should have caught it. Add a rule if none exists; tighten it if the same miss hit twice.
- **(b) Runs a regression check.** Re-check every open row against all lessons and apply fixes, appending "; Rule sweep <date>: <rule>: <evidence>" to Source.
- **(c) Handles goal resets.** When goals are reset, list open rows tied to the old goals for me. Don't close them without me.

Every correction updates the rule body in place: change, merge or remove outdated or conflicting rules. The log records what changed.

---

## Meeting notes and agendas

- **Every meeting on my calendar gets a note,** even with nothing to prep. Skip declined events, all-day events, lunch, focus holds, out-of-office and solo blocks.
- **Suggested agendas (optional).** If a meeting has none, draft one from earlier meetings in the series, related Slack threads, open rows with the attendees and linked docs. Put it under "Suggested agenda (draft)" and never overwrite an existing agenda. I keep this off until the quality is right; notes are still created every night.
- **Three-way handoff meetings** get a note but no prep items.
- **Sensitive rows never appear.**

Good agenda items are concrete assignments I can say directly: "I want you to own X, and by [date] I want to see Y." For example:
1. A task with a named deliverable and a hard deadline: name a reviewer for a batch of pending test PRs by Monday, with all of them merged or closed by Thursday.
2. Ownership of a decision with a written artifact: own the pilot-to-launch criteria as a short doc with 3 to 5 pass/fail checks by Tuesday.
3. A recurring rhythm with a specific output: a daily noon post with the top pilot-user issues, the owner of each, and whether it blocks launch.

Anti-pattern: abstract items like "owns day-to-day rollout calls" with no deliverable or date.

---

## Don't

- Don't create Decisions rows. That's decision capture's job.
- Don't rewrite meeting notes or Slack messages.
- Don't invent owners or deadlines beyond the Due policy.
- Don't cap the number of follow-ups. Use the importance bar.
- Don't close on fuzzy matches or partial progress.
- Don't create a duplicate when an equivalent open row exists in either database.
