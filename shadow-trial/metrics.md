# Metrics and data format

## Metrics

| Metric | What it measures |
|---|---|
| **M1, text best-of-3** | When I replied: any text option would be sent (closeness 4+) |
| **M2, best-of-3 incl. action** | Any option wins, counting don't-reply when I did nothing and react when I reacted |
| **Option-1 would-send** | The first option alone wins |
| **Decision match** | Predicted reply / react / none equals what I did |
| **No-reply recall** | Of the messages I ignored, the share predicted as none |
| **React recall** | Of the messages I reacted to, the share predicted as react |
| **React in options** | Of the messages I reacted to, the share with a react among the 3 options |
| **Emoji match** | Of the messages I reacted to with a predicted emoji, the share with the same emoji |

Report these overall and broken down by channel type (DM, group DM, channel), by harness version, and side by side for messages scored under both arms. Always show the sample size.

## drafts.jsonl

One row per trigger per arm. Idempotent per (id, arm).

~~~json
{"id": "t-0193", "ts": "2026-01-14T15:02:11Z", "channel_type": "dm",
 "arm": "primary", "version": "v3", "intent": "question", "sensitive": false,
 "decision": "reply", "emoji": null,
 "options": [{"kind": "text", "text": "..."}, {"kind": "text", "text": "..."},
             {"kind": "react", "emoji": "thumbsup"}],
 "context_used": ["thread", "last_20_msgs", "open_todos:1"]}
~~~

## scored.jsonl

One row per trigger per arm, after grading. Grades come from the blind pass, joined back by candidate.

~~~json
{"id": "t-0193", "arm": "primary", "version": "v3", "channel_type": "dm",
 "intent": "question", "sensitive": false,
 "gold": {"action": "reply", "emoji": null},
 "decision": "reply", "predicted_emoji": null,
 "options": [{"kind": "text", "closeness": 4, "would_send": true},
             {"kind": "text", "closeness": 3, "would_send": false},
             {"kind": "react", "closeness": 1, "would_send": false}]}
~~~

An option "wins" when:
- text: closeness is 4 or more and I replied
- react: I reacted with any emoji
- none: I did nothing

Run the summary with:

~~~
python3 scripts/summarize.py shadow/scored.jsonl > shadow/summary.md
~~~
