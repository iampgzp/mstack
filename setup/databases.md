# Database reference

All properties in one place for wiring up prompts. The [setup guide](README.md) explains why each one exists.

## Context Layer

### Meeting notes
Name (title), Date (date), Type (Daily / 1:1 / Team / Other), Attendees (person), Event (link to the calendar event)

### Messages (Slack sync)
Message (title), Channel (text), Timestamp (date), Thread link (URL), Thread context (text)

## Action Layer

### Tasks (or Todos)
Item (title), ID (unique ID), Due (date), Status (To do / Done / Dropped), Impact (High / Medium / Low), Is decision (checkbox), Source (text), Closed date (date), Sensitive (checkbox), Good quality (checkbox, set only by you)

### Delegations (or Delegated)
Same as Tasks, plus Owner (person, from the allowlist)

### Decisions
Decision (title), ID (unique ID), Date decided (date), Source (text), Impact (Small / Medium / Large), Linked to-do (relation to Tasks), Confidence (Confirmed / Unconfirmed), Sensitive (checkbox), Review (Right / Wrong / Too slow / Too early to tell), Review notes (text)

## Source format
Every new row starts its Source with exactly:

~~~
<routine name>: added from <source name>: <link>
~~~

Later notes are appended after it, separated by "; ", in the same shape. For example: "; Nightly todo sync: closed from Slack DM with <person>: <link>", "; (default due)", "; (Sensitive? ask me)", "; Rule sweep <date>: <rule>: <evidence>".

## Status rules
- Never delete a row. Use Dropped, with a note in Source.
- Done or Dropped sets Closed date. Reopening clears it.
- Don't rename rows unless I ask.
