# Rulebooks and the 4-week tuning loop

Logically, the three-layer stack makes sense, so why doesn't a fresh setup work well on day one? Because an agent doesn't know your bar, your blind spots or your voice yet.

Plan on about a month of tuning: essentially human-in-the-loop labeling to improve how the system captures tasks, closes them, proposes options and writes in your style.

## The four failure modes to tune

Whenever you see one of these, tell your agent what the right answer was **and** have it add a rule so it won't make the same mistake again:

1. **Too many tasks, or the wrong tasks.** Tighten the minimum bar and accountability bar in [todo-and-delegation-rules.md](todo-and-delegation-rules.md).
2. **Finished tasks don't get closed.** Broaden where the agent looks for proof (public channels, watched 1:1 docs, doc edits) and reinforce "Delivered = Done".
3. **Options don't make sense.** Add or sharpen a principle on your [Principles](../principles) page so the agent weighs trade-offs the way you do.
4. **Messages don't sound like you.** Tighten the Voice section in Principles, update "Writing for me" in the rulebook, and (once you're ready) run the [shadow trial](../shadow-trial).

Every routine reads the rulebooks fresh on every run. Rules change here, never in a routine's own prompt. That's what keeps prompts short and makes the agent swappable.

| File | What it is |
|---|---|
| [starter-rulebook.md](starter-rulebook.md) | A one-page version to start with |
| [todo-and-delegation-rules.md](todo-and-delegation-rules.md) | My full rules for Tasks (Todos) and Delegations, after about a month of corrections |
| [decision-capture-rules.md](decision-capture-rules.md) | My full rules for the Decisions log |
| [lessons-log.md](lessons-log.md) | How the rules changed, plus a template for your own log |

The rulebooks are written in the first person ("me", "my 1:1"), as the manager talking to their agent. Paste them into Notion and edit.

## The nightly self-healing loop

As I put it to my agent at the start: "I want a self healing and improving process." Here's how it works:

1. **Learn from my edits.** Each night, the todo sync looks at what I changed by hand since the last run: rows I dropped, closed without a note, retitled, merged, moved, re-dated or re-rated.
2. **Classify the miss.** "Below the bar", "already done", "wrong owner", "duplicate", "unclear title" and so on.
3. **Fix the rule in place.** Add an entry to the lessons log and edit the rule that should have caught it. If the same rule misses twice, make it stricter and move it up to the Core rules. Out-of-date or conflicting rules get merged or removed, so the body stays current and the log keeps the history.
4. **Regression check.** Re-test every open row against the Core rules and the whole log. Apply clear fixes, and flag weak cases for me.

Direct feedback in chat takes the same path: the rule changes right away, without asking, and I get a one-line note about what changed.

The pattern to notice in [my log](lessons-log.md): the early fixes are mostly about **what not to create**. The later ones are about **closing things the moment they're delivered**, and about raising the bar for delegations.

I also tried a formal eval set for decisions. A live log of my corrections worked better.
