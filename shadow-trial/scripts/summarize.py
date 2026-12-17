#!/usr/bin/env python3
"""Summarize shadow trial results.

Reads scored.jsonl (format in ../metrics.md) and prints a markdown summary:
overall metrics for the primary arm, breakdowns by channel type and harness
version, a paired side-by-side table for messages scored under both arms, and
a count of sensitive rows (never quoted).

Usage: python3 summarize.py path/to/scored.jsonl > summary.md
"""
import json
import sys
from collections import defaultdict


def option_wins(opt, gold):
    kind, action = opt.get("kind"), gold.get("action")
    if kind == "text":
        return action == "reply" and (opt.get("closeness") or 0) >= 4
    if kind == "react":
        return action == "react"
    if kind == "none":
        return action == "none"
    return False


def row_metrics(r):
    gold, opts = r["gold"], r.get("options", [])
    action = gold.get("action")
    text_opts = [o for o in opts if o.get("kind") == "text"]
    m = {
        "decision_match": r.get("decision") == action,
        "m2": any(option_wins(o, gold) for o in opts),
        "opt1": bool(opts) and option_wins(opts[0], gold),
    }
    if action == "reply":
        m["m1"] = any((o.get("closeness") or 0) >= 4 for o in text_opts)
    if action == "none":
        m["no_reply_recall"] = r.get("decision") == "none"
    if action == "react":
        m["react_recall"] = r.get("decision") == "react"
        m["react_in_options"] = any(o.get("kind") == "react" for o in opts)
        if r.get("predicted_emoji") and gold.get("emoji"):
            m["emoji_match"] = r["predicted_emoji"] == gold["emoji"]
    return m


METRICS = ["m1", "m2", "opt1", "decision_match", "no_reply_recall",
           "react_recall", "react_in_options", "emoji_match"]
LABELS = {"m1": "M1 text best-of-3", "m2": "M2 best-of-3 incl. action",
          "opt1": "Option-1 would-send", "decision_match": "Decision match",
          "no_reply_recall": "No-reply recall", "react_recall": "React recall",
          "react_in_options": "React in options", "emoji_match": "Emoji match"}


def aggregate(rows):
    hits, totals = defaultdict(int), defaultdict(int)
    for r in rows:
        for k, v in row_metrics(r).items():
            totals[k] += 1
            hits[k] += int(v)
    return {k: (hits[k], totals[k]) for k in METRICS}


def fmt(pair):
    h, n = pair
    return "n/a" if n == 0 else "%d%% (%d/%d)" % (round(100.0 * h / n), h, n)


def table(groups, title):
    keys = sorted(groups)
    out = ["### " + title, "", "| Metric | " + " | ".join(keys) + " |",
           "|---|" + "---|" * len(keys)]
    aggs = {k: aggregate(groups[k]) for k in keys}
    for m in METRICS:
        out.append("| " + LABELS[m] + " | " + " | ".join(fmt(aggs[k][m]) for k in keys) + " |")
    return "\n".join(out) + "\n"


def main(path):
    rows = [json.loads(line) for line in open(path) if line.strip()]
    primary = [r for r in rows if r.get("arm") == "primary"]
    print("## Shadow trial summary\n")
    print("Primary-arm rows: %d. Sensitive rows: %d (counted, never quoted).\n"
          % (len(primary), sum(1 for r in primary if r.get("sensitive"))))
    print(table({"all": primary}, "Overall (primary arm)"))
    by_channel, by_version, by_gold = defaultdict(list), defaultdict(list), defaultdict(list)
    for r in primary:
        by_channel[r.get("channel_type", "unknown")].append(r)
        by_version[r.get("version", "unknown")].append(r)
        by_gold[r["gold"].get("action", "unknown")].append(r)
    print(table(by_channel, "By channel type"))
    print(table(by_version, "By harness version"))
    print(table(by_gold, "By what I actually did"))
    shadow_ids = {r["id"] for r in rows if r.get("arm") == "shadow"}
    paired = {"primary": [r for r in primary if r["id"] in shadow_ids],
              "shadow": [r for r in rows if r.get("arm") == "shadow"
                         and r["id"] in {p["id"] for p in primary}]}
    if paired["shadow"]:
        print(table(paired, "Side by side (messages scored under both arms)"))
    if len(primary) < 40:
        print("_Small sample: treat these numbers as a direction, not a verdict._")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: summarize.py scored.jsonl")
    main(sys.argv[1])
