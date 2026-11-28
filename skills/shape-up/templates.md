# Templates

Ticket bodies and the daily brief. Titles follow `kaneo`, Tickets; a pitch or bet takes a short name the owner will say all cycle.

## Idea

Only the problem is required; Refine and Shaping fill in the rest. No acceptance criteria.

```markdown
The problem in one or two sentences, and who has it.

Direction (when known):
- Two or three rough bullets.

No-go (when known): one thing this is not.
```

## Pitch

The first line dates it for expiry; reshaping rewrites the date.

```markdown
Shaped: YYYY-MM-DD

## Problem
One real story of what hurts today, and who it hurts.

## Existing work
Branches, prototypes, partial work and earlier tickets on this problem, each with its state; or "None".

## Appetite
Why it's worth this much and no more, review included. The size itself is the `appetite:` label.

## Solution
A breadboard: each place (screen, page, email), its affordances in brackets, and where each leads.

Invite list → "Pending" tab
  Pending tab: invite rows, [Resend], [Revoke]
  [Resend] → toast "Invite sent" → Pending tab

Key decisions: the one or two choices that shape the rest.

## Rabbit holes
Each risky unknown, settled: "we do X, not Y", "we assume Z", or "a spike showed Z".

## No-gos
What is out, so the build can say no. At least one, ideally three.
```

## Scope

```markdown
<One or two sentences: what a user can do once this lands.>

Approach: <filled in at ⛰️ Top: the chosen approach in product terms>

- [ ] <step>
- [ ] ~ <nice-to-have step>

Sign-off
- [ ] Design approved
- [ ] Cuts confirmed
- [ ] Accepted
```

The sign-off block only on user-facing scopes. Steps grow as the work reveals them.

## Footer

The last lines of a bet changed during its cycle, after `kaneo`'s split and fold footer lines when there are any:

```markdown
---
Changed in cycle: YYYY-MM-DD, see DECISION
```

## Daily brief

For a status sent as a message. Dense, in this order, empty parts left out. Headings bold, each led by its mark.

- **📍 Headline**: one line, parts joined by ` · `: period and mode, day of total, bets shipped, next ritual and date.
- **🙋 Owner**: the single next decision, then the rest of their queue, one line each.
- **🚨 Alerts**, **🎯 Bets**, **⛔ Blocked**, **⏭️ Coming up**: one line per item, `<marks> Title (KEY-n) — facts`. Under each open bet, its open scopes, least advanced first, `<hill mark> Title (KEY-n)`, with `— moved <when>` if it moved since the last brief. Coming up holds the next ritual, what expires before the next betting table, and the cool-down notes.
- **🛋️ Cool-down** (during one): untaken notes, taken work, pitches ready.

Marks lead the line without spaces between them, in this order: type (🐛 🧹 📝; none for bets and scopes), appetite (🍰 small, 🎂 big), hill state (a bet shows its least advanced scope's), then 🔥 urgent or ⛔ blocked.
