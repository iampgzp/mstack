# Setup guide: build the Notion side

This builds the Context Layer and Action Layer your agent works from: a few databases, a few pages and one daily template. Plan on about an hour for the basics. Everything uses generic examples, so rename things to fit how you work. Just keep the names consistent with what your prompts say.

## What you're building

~~~
Hub (one page)
├── Context Layer
│   ├── Meeting notes     every meeting, transcribed, plus a daily note
│   ├── Messages          Slack messages sent from and to you, synced nightly
│   └── Documents & Org   your docs, team list, allowlist, watched 1:1 pages, projects
├── Action Layer
│   ├── Tasks (Todos)     what I owe, by when (open decisions live here too)
│   ├── Delegations       what I handed to whom, by when
│   └── Decisions         what I decided, when and why (merged PRs for managers)
└── Instructions & Tuning
    ├── Rulebooks         the rules every routine follows
    │   └── Lessons log   every correction and the rule it changed
    ├── Principles        how I make calls and my communication style
    ├── Routines          a copy of every routine prompt
    └── Run log           one short entry per nightly run
~~~

## Step 1: The hub page

1. Create a page called **Hub** (or "Operating system"). This is the one page you point agents at.
2. Put a short callout at the top:

   > Agents read this page first. The rulebooks override any routine prompt. Nothing goes out under my name without my click.

3. Add a section for each layer in the tree above.

Keep the hub as structured data, not loose notes. Agents are good at tables with clear properties and bad at guessing what a wall of text means.

## Step 2: Context Layer (Meeting notes, Messages, Documents)

### Meeting notes and the daily note
Create **Meeting notes** with Name, Date, Type (Daily, 1:1, Team, Other), Attendees and a link to the calendar event. Turn on transcription or AI notes so every meeting is transcribed into its row.

Add a database template called **Daily note** using [daily-note-template.md](daily-note-template.md). It opens with **Todo from last time**: everything unchecked in the last daily note carries over, so nothing quietly disappears. Create it each morning with a repeating database template or a small automation. If something already creates the note, your agent builds on it and never makes a second one.

The nightly prep routine creates one note per real meeting tomorrow and adds a prep section. See [nightly-meeting-prep.md](../routines/1-capture/nightly-meeting-prep.md).

### Messages (Slack sync)
Create a **Messages** (or **Slack messages**) database with Message, Channel, Timestamp, Thread link and Thread context. The nightly sync stores Slack messages sent from and to you, actionable mentions and group asks to managers here. Keeping them in Notion gives your agent one searchable record of your decisions and commitments.

### Documents and org context
Organize your strategy docs under the hub and add a short **Org context** page of things the agent reads but never edits:
- **Delegation allowlist:** your direct reports plus a short list of named partners. Only these people can own a Delegations row. This one list removes most delegation noise.
- **Watched 1:1 pages:** shared 1:1 docs to read in full on every run, including the other person's updates and the docs they link to.
- **Team list and project list.**
- **Where shipping shows up:** the repo, release notes, launch channels, dashboards.

## Step 3: Action Layer (Tasks, Delegations, Decisions)

### Tasks (or Todos)
Work **you** must do. There's no Owner field, because you're always the owner. (The full rulebooks below use "Todos" and "Delegated"; rename them to "Tasks" and "Delegations" or keep whichever you prefer.)

| Property | Type | Notes |
|---|---|---|
| Item | Title | Plain English, understandable cold: "Figure out how to increase testing of Windows updates" |
| ID | Unique ID | Auto-increments. Lets you correct things in two words: "drop 243". Give each database its own prefix so numbers never collide |
| Due | Date | Every row has one |
| Status | Status | To do, Done, Dropped |
| Impact | Select | High, Medium, Low |
| Is decision | Checkbox | An open question waiting on your call |
| Source | Text | Where it came from, with a link. Later notes are appended, never replaced |
| Closed date | Date | Set on Done or Dropped, cleared on reopen |
| Sensitive | Checkbox | People, performance, comp, hiring, health. Neutral title, no details |
| Good quality | Checkbox | **Only you set this.** Agents copy the style of rows you mark |

Views: **Open** (To do, sorted by Due then Impact), **Open decisions** (To do and Is decision), **Closed this week**.

### Delegations (or Delegated)
Work you handed to someone and would personally hold them accountable for. Same properties as Tasks, plus:

| Property | Type | Notes |
|---|---|---|
| Owner | Person | Must be on your allowlist |

A passing mention or a small ask is not a delegation. If you can't say what you'll hold them to, don't create the row.

### Decisions
A log of calls you've **already made**, like merged PRs for engineers. No stages. Open questions live in Tasks with Is decision checked.

| Property | Type | Notes |
|---|---|---|
| Decision | Title | Past tense, verb first, under about 15 words: "Moved the pilot date back one week" |
| ID | Unique ID | |
| Date decided | Date | The day you made the call |
| Source | Text | Link to where you made it. Reversals are noted here |
| Impact | Select | Small, Medium, Large |
| Linked to-do | Relation (to Tasks) | Set when the call resolves an open decision |
| Confidence | Select | Confirmed, Unconfirmed |
| Sensitive | Checkbox | |
| Review | Select | Right, Wrong, Too slow, Too early to tell. Filled in on Fridays |
| Review notes | Text | What you'd do differently |

**Tip:** pick an explicit signal for "this is a decision". I say "Decision:" in a meeting or react to a Slack message with 🔨. Those rows are Confirmed. Everything the agent infers is Unconfirmed until you confirm it.

## Step 4: Rulebooks and the lessons log

1. Create a page called **Rulebook**. Start with [starter-rulebook.md](../rulebook/starter-rulebook.md).
2. As it grows during your first month of tuning, split it into the two pages I use: [todo and delegation rules](../rulebook/todo-and-delegation-rules.md) and [decision capture rules](../rulebook/decision-capture-rules.md).
3. Under it, create a **Lessons log** page or database. See [lessons-log.md](../rulebook/lessons-log.md).

The rulebook is the single source of truth for every routine. Nobody edits individual prompts. When you correct the agent, it edits the rule in place, adds a lesson and tells you in one line what changed.

## Step 5: Principles

Create a **Principles** page from [principles-template.md](../principles/principles-template.md). Five real principles beat thirty aspirational ones. [example-principles.md](../principles/example-principles.md) shows mine. Talk them through with your agent now and then; it's the fastest way for it to learn how you weigh options and how you write.

## Step 6: Connect your agent

| Access | Why |
|---|---|
| Notion: read and write, scoped to the hub | Context Layer, Action Layer, rulebook updates, draft docs |
| Slack: read only (or draft only) | Context sync. Drafts come to you; you approve and send |
| Calendar: read | Due dates and meeting prep |
| Code host: read (optional) | Evidence for closing: merged PRs, approvals |
| A private chat with you | Briefs, options, drafts, sensitive items |

Then paste [standing-instructions.md](../instructions/standing-instructions.md) into its instructions, add routines one at a time from [routines/](../routines), and keep a copy of every routine prompt on the hub's **Routines** page. That copy is what makes switching agents a one-prompt job.

## Checklist

- [ ] Hub page with the callout
- [ ] Context Layer: Meeting notes (with Daily note template), Messages (Slack sync), Documents & Org context
- [ ] Action Layer: Tasks, Delegations and Decisions, each with an ID
- [ ] Rulebook page and lessons log
- [ ] Principles page with five principles and your voice notes
- [ ] Agent connected with draft-first Slack access
- [ ] Nightly capture running on one source
