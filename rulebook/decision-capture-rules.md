# Decision capture rules

My rulebook for logging decisions. The nightly decision capture reads it on every run. When I correct a logged decision, the lesson goes under "Learning from corrections" and into the [lessons log](lessons-log.md).

## The system in one line

The **Decisions** database is a log of calls I've already made. It has no stages: every row is a made decision. Open questions waiting on me live in **Todos** with **Is decision** checked.

## Core rules

These mirror the [todo rulebook](todo-and-delegation-rules.md), which has the details.

- **Ownership.** Someone else's stated plan isn't my decision. Track it in Delegated if the owner is on the allowlist; otherwise just report it. Asking someone to own a new goal is a Delegated item, not a decision.
- **Minimum bar.** Don't log:
  - event, social or meeting logistics (merging or splitting syncs)
  - seating, scheduling, FYIs, or confirmations of work already done
  - small reversible calls others can make
  - small process-coordination calls that don't really change what anyone does
  - encouraging people to collaborate, unless it carries a deliverable, a date, or a call only I can make

  When unsure, skip.
- **Decided means close and hand off.** A statement already phrased as a call is a Decisions row, never an open-decision to-do. Close the to-do as Done. Execution goes to whoever acts on it.
- **Delegation isn't a decision.** "Agree / Align / Sync with X on..." where X owns the work; a manager's call about their own team (its meeting rhythm, a project assignment); delegated prep, or asking someone to propose options. These belong in Delegated.
- **No "verify" to-dos,** and never ask me for a target date.
- **Re-check open decision to-dos every run** against that day's Slack, docs I edited and docs I shared. Don't reopen a row whose title or body already states the call, even if Date decided is empty.

## What counts as a decision

All three must hold:
1. I **chose between options**: approving or rejecting a proposal, keeping the status quo, setting a go/no-go checkpoint, choosing an experiment design. Calls to stop or drop something count. So do calls that set how something recurring runs (a rotation, cadence or format).
2. I **said it to someone who has to act on it,** in a meeting or on Slack.
3. It **changes what someone does next.**

Approvals ("lgtm", "go with B") count.

## Not a decision (unless I commit to something)

- advice, coaching, feedback, recommendations, context, status, FYIs
- open questions and brainstorming (these may become a decision to-do)
- an undecided call I still own (keep it as an open-decision to-do)
- a task with no clear call (that's a to-do)
- unrecognizable items, or rows with no clearly stated call
- calls others made, even when I agreed. Me agreeing doesn't make it mine.
- handing a decision to someone else without making it
- interim judgments that put off the call ("will reassess"). The call that follows counts.
- setting a numeric target or metric for someone's work

If I commit inside any of these ("OK, let's do B"), the commitment is the decision.

## How to detect decisions

- **Confirmed:** I say "Decision:" in a meeting, react to a Slack message with 🔨, or label the row as a good decision.
- **Unconfirmed:** everything inferred. Log it if it meets the three tests, even without a signal. Implicit calls are most of the value, so keep capturing them. When I label one good, change it to Confirmed.
- **Daily sanity check:** set an expected range for a normal workday after your first couple of weeks. If a day is far outside it, flag the count so I can say whether capture is missing things or logging too much.

## Title style

Past tense, verb first, exactly what was decided, under about 15 words. Use the body for detail, and never invent facts. Sensitive titles stay neutral.

Before and after:
- "Make weekly active use the main pilot metric, with retention secondary" became "Chose weekly active use as the main pilot metric".
- "Go ahead with the pilot rollout on Monday despite the incident (wait only if more time is needed)" became "Approved the Monday pilot rollout, unless more time is needed".
- "Start a weekly member interview, rotating one recent joiner per week" became "Started a weekly member interview, rotating recent joiners".

## How to write a row

- **Decision:** per the title style.
- **Date decided:** the day I made the call.
- **Source:** link to where I made it. If I change course later, note "Reversed by <new row> on <date>" here and log the new call as its own row. Check the last ~60 days for reversals.
- **Impact:**
  - **Large:** hard to reverse or wide impact (org, roadmap, dates other teams depend on, external commitments).
  - **Medium:** matters to a workstream, goal or date, but contained or reversible.
  - **Small:** mostly local, but still changes what someone does. A product call that sets a limit, or holds something back with a reversible next step, is Small. Contained release calls and trip approvals are Small.
- **Linked to-do:** set it when the call resolves an open decision to-do.
- **Confidence:** Confirmed or Unconfirmed.
- **ID:** automatic. Don't invent or edit it.
- **Dedupe:** the same decision on the same date is one row. Append extra sources in the page body.

## Decision capture creates no to-dos

It only writes the Decisions log.
- Open-decision to-dos come from the todo rules.
- When a call resolves one, log the row, set Linked to-do, and close the to-do.
- If it goes away without a call, set it to Dropped with a note.
- Calls I make on the spot go straight to the log.
- **Each run, resolve open decision to-dos:** check each against all my messages that day by topic and keywords, and open linked docs, docs I edited and docs I shared. A doc that answers the question counts as the call. If a Decisions row already states the call, fill in its date and confidence, link it and close the to-do.
- How I'll run my own week isn't a decision unless I chose between options that change what someone else does next.

## Good examples (patterns I confirmed)

- Holding a public announcement until a later rollout wave (Small).
- Starting a small security pilot with a design partner (Medium).
- Adding product usage limits now while keeping upsells on hold (Small, corrected from Medium).
- Moving a pilot date back one week after the leads meeting.
- Approving a budget for a pilot, with someone named to expand the vendor contract (Medium).
- Pausing a team's project work for a two-week reliability sprint (Large).
- Holding a user-visible quality bar before more performance work (Large).
- Choosing weekly active use as the main pilot metric (Small).
- Starting a weekly member-interview rotation, or a rotating weekly announcement cadence (Small).
- Accepting a one-month slip on a feature so someone can support another project (Small).
- A go/no-go checkpoint after a bug bash; an experiment design (Small).

## Too small to log

- **Routine operating calls:** which dashboard to standardize on, the order of tests, a report's format, moving an update to another channel, small dogfood flags, how a tracking database is set up, who runs a recurring meeting. (Splitting a recurring post into a new cadence still counts.)
- **Status-quo calls for one person:** letting the person already in a role keep driving, said in answer to a manager's question about their own area.
- **Other examples:** inviting one customer to try the product, creating a channel, office seating, skipping a dinner, asking for an async update before 1:1s, asking someone to publish a recap.

## Learning from corrections

My corrections update this page right away. Every correction edits the rule body in place (change, merge or remove outdated rules), and the lessons log records what changed. No separate proposal step, no weekly batch of questions.

## Sensitive

- Comp, ratings, performance and personal matters never appear in briefs, lists or summaries. Log the row with the Sensitive flag and refer to it only as "(sensitive)".
- The one exception: a sensitive item may appear in a 1:1 DM draft to the person it concerns, for me to send.

## Sources

- **Slack:** my sent messages, threads I replied in, messages I reacted to with 🔨, leads channels.
- **Meeting notes:** my notes, AI notes from meetings I attended, team agenda pages.
- **Docs:** docs I created or edited that day, plus any doc linked from Slack or an open to-do.
