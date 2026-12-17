# Shadow trial

How do you know your agent actually understands how you work? Test it on fresh data it has never seen, every day, without letting it grade itself.

Every hour, the agent reads new Slack messages that could prompt a response from you and **blind-predicts** what you'll do: reply (and with what), react (with which emoji), or ignore. A day later, a **separate grading pass** compares each prediction to what you actually did. It sees the candidates shuffled, with no labels, so it never knows which version wrote what. Misses feed a weekly retrain that changes the drafting rules only when a held-out test says the change helps.

Nothing is ever sent. The trial is read-only in Slack, and results are shown only to you.

## Files

| File | What it is |
|---|---|
| [harness.md](harness.md) | The drafting rules (copy it to harness_v1.md to start) |
| [rubric.md](rubric.md) | How the grader scores each candidate |
| [metrics.md](metrics.md) | What gets measured, and the data format |
| [weekly-retrain.md](weekly-retrain.md) | How the harness improves, with a promotion test |
| [scripts/summarize.py](scripts/summarize.py) | Computes the metrics from scored.jsonl |

The prompts that run it are in [routines/4-review/shadow-trial.md](../routines/4-review/shadow-trial.md).

## Working folder

Keep the trial's files somewhere durable that your agent can read and write (not a build or cache folder):

~~~
shadow/
├── harness_v1.md, harness_v2.md, ...   drafting rules; highest number is primary
├── harness_changelog.md                 one entry per retrain
├── principles.md                        a copy of your principles, for voice and stance
├── rubric.md
├── drafts.jsonl                         one row per trigger per arm
├── scored.jsonl                         one row per trigger per arm, after grading
├── summary.md                           written by summarize.py
└── retrain/<date>/                      frozen weekly data and candidates
~~~

## Why it works

- **Blind by construction.** The drafter only sees what existed before the message arrived.
- **Independent grading.** A separate pass grades shuffled, unlabeled candidates, so no version can favor itself.
- **Fresh data every week.** No static eval set to overfit.
- **Side by side.** When a new harness version is promoted, the previous one keeps drafting the same messages, so you can see whether the change held up on live data.

## Caveats

Same-model drafting and grading can share blind spots, and weekly samples are small. Treat the numbers as a direction, not a verdict, and read the failure patterns, not just the scores.
