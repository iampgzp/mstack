# Routines

Copyable prompts with schedules. Each assumes your agent already has the [standing instructions](../instructions/standing-instructions.md) and reads the [rulebooks](../rulebook) on every run, so the prompts stay short. Times are local.

Turn them on one at a time. Start with the nightly todo sync.

| Layer | Routine | Schedule | Talks to you when |
|---|---|---|---|
| Action Layer | [Nightly todo sync](1-capture/nightly-todo-sync.md) | Daily, ~7:00 PM | Something was added, closed or flagged, or a rule changed |
| Action Layer | [Nightly meeting notes + prep](1-capture/nightly-meeting-prep.md) | Daily, ~7:00 PM | Always, privately: tomorrow's meetings and what's prepped |
| Action Layer | [Nightly decision capture](1-capture/nightly-decision-capture.md) | Daily, ~7:30 PM | Only if a rule changed or an open decision was closed |
| Manager Agent | [Morning brief](2-decide/morning-brief.md) | Weekdays, ~9:00 AM | Anything due, overdue or open |
| Manager Agent | [Options, pros and cons](2-decide/recommendations.md) | Whenever a task needs a call | Standing instruction |
| Manager Agent | [Draft follow-ups](3-act-and-close/draft-follow-ups.md) | On demand, after you pick an option | With drafts for you to approve and send |
| Manager Agent | [Filter inbox noise](3-act-and-close/inbox-filter.md) | Every 15 min, weekdays 8 AM to 8 PM | Only on real ambiguity or failure |
| Manager Agent | [Weekly team stats draft](3-act-and-close/weekly-stats-draft.md) | Thursdays, ~9:30 AM | With a draft post for you to send |
| Action Layer | [Data and project sync (optional)](3-act-and-close/data-and-project-sync.md) | Workdays | Only on changes or failures |
| Tuning & Review | [Friday decision review](4-review/friday-decision-review.md) | Fridays, ~4:00 PM | Always: the week's review |
| Tuning & Review | [Shadow trial](4-review/shadow-trial.md) | Hourly on weekdays; report Fridays ~6 PM | Fridays only |

The nightly routines close tasks as well as add them, so the Action Layer stays up to date automatically.

No weekend notifications: if you don't work weekends, keep the nightly runs silent on Friday and Saturday nights, or run them on weekdays only.

## Prompt format

Each file has the schedule, what it reads and writes, and the prompt in a copyable block. Placeholders are in curly braces.
