# Manager context system

Agent instructions and a Notion setup for running an engineering org with AI agents.

This is the companion repo to my Article, **"How I manage an engineering org with AI agents"**: [Article link]

## The idea

Engineers have git: a full record of every change, which is a big part of why agents are so good at code. Managers have a record too: meeting transcripts, Slack, and the decisions, to-dos and notes we keep. Put that record in one structured place, and an agent can work from it.

So the system has two parts:

- **The hub, which is the asset.** One area in Notion with everything I'm responsible for: to-dos, decisions, delegations, meeting notes, a rulebook and my principles.
- **The agent, which is swappable.** Whatever agent I'm using reads the hub, follows the rulebook and writes back to it.

I've switched agent tools four times this year. Each time, I asked the old agent for every routine and instruction it had, pasted that into the new one, and it was good to go. Build the context first. Any good agent can take it over.

Everything here is agent-agnostic. It works with any agent that can read and write Notion, read Slack and your calendar, and run prompts on a schedule.

## How the 4 steps map to files

| Step | What happens | Files |
|---|---|---|
| **1. Capture** | Every night your agent reads the day, turns real asks, commitments and decisions into rows, closes what's done, and preps tomorrow's meetings. | [routines/1-capture](routines/1-capture) |
| **2. Decide** | A short morning brief ranked by impact, often by voice. When something needs a call, you get one recommendation, not a menu. | [routines/2-decide](routines/2-decide) |
| **3. Act & close** | It drafts, you hit send. Things close only on proof: tracker status lies, artifacts don't. | [routines/3-act-and-close](routines/3-act-and-close) |
| **4. Review** | A Friday decision review, plus a shadow trial where an independent grader checks how well the agent predicts what you'd do. | [routines/4-review](routines/4-review), [shadow-trial](shadow-trial) |

What every step depends on:

| Piece | What it is | File |
|---|---|---|
| Setup guide | Build the Notion side yourself, step by step | [setup/README.md](setup/README.md) |
| Standing instructions | The "start here" prompt you give any agent | [instructions/standing-instructions.md](instructions/standing-instructions.md) |
| Rulebooks | The shared rules every routine reads on every run | [rulebook/](rulebook) |
| Lessons log | Every correction, and the rule it changed | [rulebook/lessons-log.md](rulebook/lessons-log.md) |
| Principles | How you make calls, written so an agent can apply them | [principles/](principles) |
| Switching agents | The one prompt that moves everything to a new tool | [instructions/switching-agents.md](instructions/switching-agents.md) |

## Repo layout

~~~
.
├── README.md
├── LICENSE
├── setup/                      Build the Notion hub
│   ├── README.md               Step-by-step setup guide
│   ├── databases.md            Every database and property in one place
│   └── daily-note-template.md
├── instructions/
│   ├── standing-instructions.md    Paste into any agent first
│   └── switching-agents.md
├── rulebook/
│   ├── README.md                   How the self-healing loop works
│   ├── starter-rulebook.md         Short version to start with
│   ├── todo-and-delegation-rules.md
│   ├── decision-capture-rules.md
│   └── lessons-log.md              How my rules changed, plus a template
├── principles/
│   ├── principles-template.md      Blank, fill in your own
│   └── example-principles.md       Mine, in generic form
├── routines/                   Copyable prompts with schedules
│   ├── README.md               Schedule overview
│   ├── 1-capture/
│   ├── 2-decide/
│   ├── 3-act-and-close/
│   └── 4-review/
└── shadow-trial/               Measure the agent against what you actually do
    ├── README.md
    ├── harness.md
    ├── rubric.md
    ├── metrics.md
    ├── weekly-retrain.md
    └── scripts/summarize.py
~~~

## Quick start (one week)

1. **Build the hub.** Follow [setup/README.md](setup/README.md). Start with three databases: Todos, Delegated and Decisions. About an hour.
2. **Write a rulebook.** Copy the [starter rulebook](rulebook/starter-rulebook.md) into a Notion page, and add five principles you actually use to make calls.
3. **Connect your agent.** Give it read and write access to the hub, read access to Slack and your calendar, and paste in [the standing instructions](instructions/standing-instructions.md).
4. **Turn on one routine:** the [nightly todo sync](routines/1-capture/nightly-todo-sync.md), on one source only (Slack or meeting notes, not both yet).
5. **Add the morning brief** once the nightly rows look right.
6. **Block 30 minutes on Friday** for the [decision review](routines/4-review/friday-decision-review.md). This is the step that compounds.
7. **Correct out loud.** Every fix ("not a to-do", "wrong date", "drop 12") updates the rulebook and the lessons log. That's how it gets better every week.

Grow into the rest. The full rulebooks in [rulebook/](rulebook) are what mine look like after about five weeks of corrections; don't start there. The [shadow trial](shadow-trial) is the most advanced part, so turn it on after a few weeks.

## Ground rules baked into every prompt

- **Draft-first.** Nothing goes out under your name without your click.
- **Close only on proof.** Merged PRs, rollouts, a launch thread, the shared doc. Never a status field alone.
- **One rulebook.** Nobody edits individual prompts. Corrections change the rulebook right away.
- **Sensitive stays private.** People, performance, comp, hiring and health topics get a neutral title and show up only in your private chat. Feedback is never quoted.
- **Reversible.** Never delete. "Dropped" is the reversible way to close a row.
- **Quiet by default.** Routines message you only with a result, a question or a failure.

## Placeholders

Prompts use placeholders in curly braces, like {Todos database} or {my private chat}. Replace them with your own pages, or tell your agent where they live in the standing instructions. Rulebooks and prompts are written in the first person, as the manager talking to their agent, so you can paste them as-is.

## Contributing

Ideas welcome. The question I most want answered: what's one rule you'd put in your agent's rulebook on day one?

## License

MIT. See [LICENSE](LICENSE).
