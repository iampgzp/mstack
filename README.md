# mstack

Two agent instruction files for the **agentic engineering manager**.

Companion repo to **"How I manage an engineering org with AI agents"**: [Article link]

## The stack

Engineers have git: a full record of decisions made as code. A manager's output is decisions made in **meetings, messages and documents**. Put that record in one Notion hub, and two agents can run on top of it:

1. **Context Layer (Notion):** Meeting notes (transcribed), Messages (Slack synced nightly), Documents.
2. **Action Layer ([Capture Agent](capture-agent.md)):** Reads the Context Layer every night to add and close **Tasks**, **Delegations** and **Decisions**, preps tomorrow's meetings, and updates the shared rulebooks from your corrections.
3. **Acting & Drafting ([Manager Agent](manager-agent.md)):** Reads the Action Layer to run your morning brief, propose **options with pros and cons**, draft **meeting agenda points, Slack messages and Notion strategy docs** in your voice, filter inbox noise, and run a blind shadow trial.

## Files

| File | What it is |
|---|---|
| [capture-agent.md](capture-agent.md) | Full instructions, hub schema, rulebooks and all routines for **Capture Agent** |
| [manager-agent.md](manager-agent.md) | Full instructions, principles, shadow-trial method and all routines for **Manager Agent** |
| [LICENSE](LICENSE) | MIT license |

## Quick start

1. Create the Notion hub described at the top of [capture-agent.md](capture-agent.md) (Meeting notes, Messages, Tasks, Delegations, Decisions, Rulebooks, Principles).
2. Paste [capture-agent.md](capture-agent.md) into your Capture Agent and turn on the **Nightly task sync** on one source first.
3. Paste [manager-agent.md](manager-agent.md) into your Manager Agent and turn on the **Morning task brief**.
4. Expect about **4 weeks of tuning**: whenever an agent adds a wrong task, misses a close, proposes weak options or misses your voice, correct it and let it update the rulebook.

## Ground rules

- **Draft-first:** Nothing goes out under your name without your approval and click.
- **Close only on proof:** Merged PRs, rollouts, launch threads, shared docs. Never a status field alone.
- **Sensitive stays private:** People, performance, comp, hiring and health items get neutral titles and appear only in your private chat.
- **Reversible:** Never delete rows. Use "Dropped" with a note.

## License

MIT. See [LICENSE](LICENSE).
