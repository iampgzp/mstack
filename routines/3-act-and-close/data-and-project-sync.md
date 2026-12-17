# Data and project sync (optional)

**Step:** 3. Act & close (these keep the artifacts current, so closing on proof works)
**Schedule:** workdays, see each routine
**Messages you:** only on changes worth knowing, or failures

These keep the raw evidence fresh: PRs, reviews and project status. They're optional and depend on your tools. Summaries rather than full prompts; adapt them to your setup.

| Routine | Schedule | What it does |
|---|---|---|
| Hourly PR sync | Hourly, weekdays 8 AM to 7 PM | Copies pull requests from your main repo into a Notion database keyed by PR number. Incremental: read the last sync time, list PRs by updated time, upsert, then save the new sync time. Silent unless it fails twice in a row or auth fails. |
| PR reviews sync | Hourly, weekdays 8 AM to 8 PM | Copies reviews and review requests into Notion, and refreshes team-level merge and review-time dashboards. Leaves API quota headroom for the PR sync. Silent on success. |
| Projects goal date sync | Weekdays, ~8:15 AM | Copies each project's timeline end into its Goal date (handy when your tool can only sort a date range by its start). Flags in-progress projects with no timeline. Changes nothing else; notes old values. |
| Projects stage sweep | Weekdays, ~7:45 AM | Archives projects untouched for 3+ months unless they're Backlog, Shipped, Done or Canceled. Changes only the stage. Writes an undo file first (id, title, link, previous stage). If more than a set number of rows would change, changes none and asks. |
| Projects key doc fill | Weekdays, ~4 PM | Links a project's spec or key doc only when exactly one doc clearly matches. Never guesses. |

Ground rules for all of them:
- Reversible: back up or write an undo file before any bulk change.
- Never delete rows. Don't edit shared databases you don't own without the owner's OK.
- On an auth failure, say so once. If it repeats, pause and say what needs reconnecting.
- Meeting-note completions are handled by Part 4 of the [nightly todo sync](../1-capture/nightly-todo-sync.md), so there's no separate routine for them.
