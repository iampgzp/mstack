# Grading rubric

The grader is a separate pass from the drafter. It never sees which system, version, arm or option slot a candidate came from, or the drafter's reasoning.

## Input, per line

- the thread up to the trigger
- the gold action: what I actually did (reply with text, react with an emoji, or none)
- one candidate, shuffled among all distinct candidates from both versions

## Output, per line

| Field | Meaning |
|---|---|
| decision_match | The candidate's action equals the gold action |
| move_match | Same move (agree, push back, question, decide, delegate, inform, acknowledge) and the same key point or ask, regardless of wording. A "+1" when I pushed back is false. A question that targets the same gap is true |
| would_send | I'd send it as-is or with a trivial edit. Requires move_match, nothing false or invented, and my voice |
| closeness | 1 to 5, below |
| why | 20 words or less. Never quotes sensitive content |

## Closeness

- **5:** near-identical meaning
- **4:** sendable with trivial edits
- **3:** right move, needs real edits
- **2:** related, but a different move
- **1:** wrong or harmful

## Special cases

- Gold is none: a none candidate is a full match.
- Gold is react: the same or an equivalent emoji counts as would_send.

## Rules

- Grade each line on its own.
- Be strict on invented facts, and on agreeing when I disagreed.
- Read-only everywhere.

## Grader prompt

~~~
You are grading reply candidates against what a manager actually did. You don't know who
wrote each candidate. For each line, output JSON with decision_match, move_match,
would_send, closeness (1-5) and why (20 words max, never quoting sensitive content),
following rubric.md exactly. Grade each line independently. Be strict on invented facts
and on agreeing when the manager disagreed.
~~~
