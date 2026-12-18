# mstack

Agent instructions and a Notion setup for the agentic engineering manager.

This is the companion repo to my Article, **"How I manage an engineering org with AI agents"**: [Article link]

## The idea

As engineering teams adopt agentic coding and individual throughput climbs, managers need an agentic stack too.

Engineers have git: a full record of decisions made as code. That record is why coding agents work so well. A manager's output is decisions made in **meetings, messages and documents**. Put that record in one structured place, and an agent can work from it.

The stack has three layers, plus a tuning loop:

1. **The Context Layer.** Everything you're responsible for, stored in Notion:
   - **Meeting notes:** every meeting, transcribed in Notion
   - **Messages:** Slack messages sent from and to you, synced in Notion
   - **Documents:** all your documents, organized in Notion
2. **The Action Layer.** Most people stop at the context layer, which is just storing information. Every night, your agent reads the context layer to keep three databases up to date, both adding new items and closing finished ones:
   - **Tasks** (or Todos): what I owe, and by when
   - **Delegations:** what I handed to whom, and by when
   - **Decisions:** what I decided, when and why (like merged PRs for engineers)
3. **The Manager Agent (acting & drafting).** An action layer alone is a ledger. The third layer uses it to do the work:
   - For each task, your agent writes out the **options with pros and cons** (and a clear lean tied to your principles).
   - Once you pick an option, it drafts the follow-ups: a **talking point in your next meeting agenda**, a **Slack message**, or a **strategy document in Notion**.
   - Once you approve the style and text, you hit send or share.
   - Apply the same engineering tricks here: pick the right model for the task, and give it clear skills, principles and memories.
4. **Tuning (the 4-week feedback loop).** A setup like this won't work well on day one. Expect roughly a month of human-in-the-loop tuning, correcting the agent and updating the rulebook when it:
   1. proposes too many tasks or the wrong tasks
   2. fails to close tasks you've already finished
   3. proposes options that don't make sense
   4. writes messages in a style you don't like

Everything here is agent-agnostic. The hub and rulebook are the asset; the agent is swappable. It works with any agent that can read and write Notion, read Slack and your calendar, and run prompts on a schedule.

## A real example (end to end)

1. In a 1:1 with a direct report, they mention that not enough engineers are dogfooding the Windows app. Your notetaker transcribes it into **Meeting notes**.
2. That night, the capture routine reads the note and adds a row to **Tasks**: *"Figure out how to increase testing of Windows updates."*
3. Your agent picks up the task and proposes two options with pros and cons:
   - **Option A:** Run an external Windows beta testing program.
   - **Option B:** Put more Windows laptops in each office so engineers can easily test their own features.
4. You pick Option B. It drafts a Slack message to IT asking for more laptops, and adds a talking point to your next 1:1 agenda with that report. You review and hit send.
5. The next nightly run sees the follow-through, closes the task in **Tasks**, and logs the call in **Decisions**.

## How the stack maps to files

| Layer | What happens | Files |
|---|---|---|
| **1. Context Layer** | Build the Notion hub: meeting notes, synced Slack messages, documents and org context. | [setup/](setup) |
| **2. Action Layer** | Nightly routines read the context layer, add and close Tasks, Delegations and Decisions, and prep tomorrow's meetings. | [routines/1-capture](routines/1-capture) |
| **3. Manager Agent** | Morning brief, options with pros and cons, and drafting meeting agenda points, Slack messages and strategy docs. | [routines/2-decide](routines/2-decide), [routines/3-act-and-close](routines/3-act-and-close) |
| **4. Tuning & Review** | Shared rulebooks, the corrections log, Friday decision reviews, and a blind shadow trial to test voice and judgment. | [rulebook/](rulebook), [principles/](principles), [routines/4-review](routines/4-review), [shadow-trial/](shadow-trial) |

Core pieces every routine depends on:

| Piece | What it is | File |
|---|---|---|
| Setup guide | Build the Notion hub step by step | [setup/README.md](setup/README.md) |
| Standing instructions | The "start here" prompt you give any agent | [instructions/standing-instructions.md](instructions/standing-instructions.md) |
| Rulebooks | Shared rules every routine reads on every run | [rulebook/](rulebook) |
| Lessons log | Every correction, and the rule it changed | [rulebook/lessons-log.md](rulebook/lessons-log.md) |
| Principles | How you make calls and your voice, written for an agent | [principles/](principles) |
| Switching agents | One prompt to move everything to a new tool | [instructions/switching-agents.md](instructions/switching-agents.md) |

## Repo layout

~~~
.
├── README.md
├── LICENSE
├── setup/                      Layer 1: Build the Notion hub
│   ├── README.md               Step-by-step setup guide
│   ├── databases.md            Every database and property in one place
│   └── daily-note-template.md
├── instructions/
│   ├── standing-instructions.md    Paste into any agent first
│   └── switching-agents.md
├── rulebook/                   Layer 4: Tuning & self-healing rules
│   ├── README.md                   How the 4-week tuning loop works
│   ├── starter-rulebook.md         Short version to start with
│   ├── todo-and-delegation-rules.md
│   ├── decision-capture-rules.md
│   └── lessons-log.md              How my rules changed, plus a template
├── principles/                 Skills, stance and voice for options & drafts
│   ├── principles-template.md      Blank, fill in your own
│   └── example-principles.md       Mine, in generic form
├── routines/                   Layers 2–4: Copyable prompts with schedules
│   ├── README.md               Schedule overview
│   ├── 1-capture/              Action Layer: nightly capture, closing & prep
│   ├── 2-decide/               Manager Agent: morning brief & options/pros-cons
│   ├── 3-act-and-close/        Manager Agent: drafting follow-ups & inbox/data sync
│   └── 4-review/               Tuning: Friday decision review & shadow trial
└── shadow-trial/               Measure how well drafts match what you actually do
    ├── README.md
    ├── harness.md
    ├── rubric.md
    ├── metrics.md
    ├── weekly-retrain.md
    └── scripts/summarize.py
~~~

## Quick start (first week, then 4 weeks of tuning)

1. **Build the Context and Action layers.** Follow [setup/README.md](setup/README.md): Meeting notes, Slack sync, Documents, plus Tasks, Delegations and Decisions. About an hour.
2. **Write a starter rulebook and five principles.** Copy [starter-rulebook.md](rulebook/starter-rulebook.md) and [principles-template.md](principles/principles-template.md) into Notion.
3. **Connect your agent.** Give it read and write access to the hub, read access to Slack and your calendar, and paste in [standing-instructions.md](instructions/standing-instructions.md).
4. **Turn on nightly capture** ([nightly-todo-sync.md](routines/1-capture/nightly-todo-sync.md)) on one source first (meeting notes or Slack, not both yet).
5. **Add the morning brief and options drafting** once the nightly rows look right.
6. **Block 30 minutes on Friday** for the [decision review](routines/4-review/friday-decision-review.md).
7. **Tune for 4 weeks.** Every time the agent creates a wrong task, misses a close, proposes weak options or misses your voice, tell it the right answer and have it update the rulebook.

Grow into the rest. The full rulebooks in [rulebook/](rulebook) are what mine look like after about a month of corrections; don't start there. The [shadow trial](shadow-trial) is the most advanced part, so turn it on once the basics work.

## Ground rules baked into every prompt

- **Draft-first.** Nothing goes out under your name without your approval and click.
- **Close only on proof.** Merged PRs, rollouts, a launch thread, the shared doc. Never a status field alone.
- **One rulebook.** Nobody edits individual prompts. Corrections change the rulebook right away.
- **Sensitive stays private.** People, performance, comp, hiring and health topics get a neutral title and show up only in your private chat. Feedback is never quoted.
- **Reversible.** Never delete. "Dropped" is the reversible way to close a row.
- **Quiet by default.** Routines message you only with a result, a question or a failure.

## Placeholders

Prompts use placeholders in curly braces, like {Tasks database} or {my private chat}. Replace them with your own pages, or tell your agent where they live in the standing instructions. Rulebooks and prompts are written in the first person, as the manager talking to their agent, so you can paste them as-is.

## Contributing

Ideas welcome. The question I most want answered: what's one rule you'd put in your agent's rulebook on day one?

## License

MIT. See [LICENSE](LICENSE).
