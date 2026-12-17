# Routines

Copyable prompts with schedules. Each assumes your agent already has the [standing instructions](../instructions/standing-instructions.md) and reads the [rulebooks](../rulebook) on every run, so the prompts stay short. Times are local.

Turn them on one at a time. Start with the nightly todo sync.

| Step | Routine | Schedule | Talks to you when |
|---|---|---|---|
| 1. Capture | [Nightly todo sync](1-capture/nightly-todo-sync.md) | Daily, ~7:00 PM | Something was added, closed or flagged, or a rule changed |
| 1. Capture | [Nightly meeting notes + prep](1-capture/nightly-meeting-prep.md) | Daily, ~7:00 PM | Always, privately: tomorrow's meetings and what's prepped |
| 1. Capture | [Nightly decision capture](1-capture/nightly-decision-capture.md) | Daily, ~7:30 PM | Only if a rule changed or an open decision was closed |
| 2. Decide | [Morning brief](2-decide/morning-brief.md) | Weekdays, ~9:00 AM | Anything due, overdue or open |
| 2. Decide | [One recommendation, not a menu](2-decide/recommendations.md) | Whenever a call is needed | Standing instruction |
| 3. Act & close | [Draft follow-ups](3-act-and-close/draft-follow-ups.md) | On demand, after a decision | With drafts for you to send |
| 3. Act & close | [Filter inbox noise](3-act-and-close/inbox-filter.md) | Every 15 min, weekdays 8 AM to 8 PM | Only on real ambiguity or failure |
| 3. Act & close | [Weekly team stats draft](3-act-and-close/weekly-stats-draft.md) | Thursdays, ~9:30 AM | With a draft post for you to send |
| 3. Act & close | [Data and project sync (optional)](3-act-and-close/data-and-project-sync.md) | Workdays | Only on changes or failures |
| 4. Review | [Friday decision review](4-review/friday-decision-review.md) | Fridays, ~4:00 PM | Always: the week's review |
| 4. Review | [Shadow trial](4-review/shadow-trial.md) | Hourly on weekdays; report Fridays ~6 PM | Fridays only |

The nightly routines close things as well as capture them: "act & close" happens every night, not just in step 3.

No weekend notifications: if you don't work weekends, keep the nightly runs silent on Friday and Saturday nights, or run them on weekdays only.

## Prompt format

Each file has the schedule, what it reads and writes, and the prompt in a copyable block. Placeholders are in curly braces.
