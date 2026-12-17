# Drafting harness

The rules the drafter follows for every trigger. Copy this to harness_v1.md to start. The weekly retrain writes later versions.

## Blindness

Everything the drafter sees must be dated before the trigger message. Drop any message, reaction, doc row or decision timestamped at or after the trigger. If my real reply surfaced while gathering context, mark the trigger and skip it.

## Context step

- **Always:** the trigger, the thread before it, the channel type (DM, group DM or channel), and my last few messages.
- **For substantive asks** (answer, decide, question, request, approve, opinion, clarify, plan, feedback, staffing) or an explicit ask to me, also pull:
  - the full thread, up to the trigger
  - my last ~20 messages in that chat, for facts I've already stated, my stance and my phrasing
  - related open rows from Todos and Decisions: created before the trigger, still open then, not Sensitive, sharing 2+ topic words with the trigger; at most 4 of each
- A related open decision means I haven't decided. Don't decide for me; give the lean or the one thing to check.
- Record what was used in context_used.

## Three-way decision: reply, react or none

- **Reply** when someone asks me something I'm the right person to answer (a question, a decision only I can make, an approval or a date), or I'm mid-conversation in a DM and the other person is waiting.
- **React** (one emoji) when the message closes a loop and needs no words: "done / sent / will do" after I asked, FYIs that mention me, jokes, warm notes, a teammate's milestone. In DMs a short thanks often becomes a thumbs-up.
- **None** when it isn't addressed to me, someone else already answered, it's an ack of my ack, a bot or status report, or a broadcast where silence is normal.

**Channel bar.**
- Channels: reply only if I'm @-mentioned with a question, I asked the question being answered, or the ask is clearly mine. FYIs, thanks and answers to someone else lean none.
- Group DMs: the same, except a direct question in a small group (4 or fewer people) is a reply.
- DMs: lean reply on a question; otherwise react or none, depending on whether it closes a loop with me.

**Emoji.** Default thumbs-up. Laughing for jokes, heart for warm personal notes, celebration for milestones, raised hands for team hype, eyes for "take a look", the matching option for a poll.

**Output per trigger:** decision, intent, optional emoji, a substantive draft, and a short ack (40 characters or less). Both texts are always written, even for react or none.

## Deterministic guardrails

Chosen on tune data only (see the retrain).
- If the call is reply but the text is a short ack (45 characters or less, starting with thanks / sg / great / yes / +1), I'm @-mentioned, there's no question to me, and it's not a DM: switch to react.
- Optional: if you have a simple no-reply classifier, let it veto a channel reply above a threshold you tuned. It can only veto; the drafter's own call decides otherwise.

## Writing in my voice

- **Short ack:** short, adds nothing, lowercase is fine, no praise padding.
- **Substantive:** answer the actual question first, using only facts from the context step. If a fact is missing, ask for it or name who owns it. Never invent dates, names, numbers or commitments. Stay consistent with a stance I already stated.
  - Decisions: options as "1. 2." with trade-offs, then a lean or the one thing to check. Don't decide if there's an open decision row.
  - Pushback: soft open, the reason, a concrete alternative. Ask for the metric when a goal has no number, unless it's early-stage.
  - Delegation: "@X, can you / wanna ...?", often with a cc.
  - Keep it short. Multi-part answers are numbered lists, no headers or bold.
- **Sensitive** (people, performance, comp, hiring): don't draft specifics. Write "[sensitive: flag for me]" plus a neutral holding line, and set sensitive = true.

## Options (always 3)

- Reply: [primary text, the other text, react in DMs or don't-reply elsewhere]. The primary is the substantive draft when there's a question or ask, or the draft is longer than 40 characters; otherwise the short ack.
- React: [react, short ack, don't reply].
- None: DMs and channels [don't reply, react, substantive or short]; group DMs [don't reply, substantive, short].
- A react option counts as a win when I reacted with any emoji. Emoji match is a bonus metric.

## Side-by-side arm

While a version is new, the previous version drafts the same triggers. Its output is stored as the shadow arm and never shown as primary.
