---
name: kaneo
description: Kaneo board mechanics through the Kaneo MCP, for a project whose tracker is Kaneo. Use when asked for the frontier or what's next, or to file, retitle, split, fold, move, archive, link, assign or comment on a ticket.
---

# Kaneo

The board is the owner's: their context and their to-do list. You keep it in step with what is decided and done, and you write to it only what the owner needs there, once it is settled. Everything else (briefs, plans, evidence, drafts, review notes) stays in chat and the local workspace.

Values come from the working agreement: `tracker` gives the project key and the board mode (kanban or shape-up); `local-values` gives the Kaneo REST base URL and where the agent's API key lives, for the few things the MCP can't do. Anything else (ids, columns, members) is read from the board. If `tracker` is missing, ask the owner once, or offer `set-up-project`.

The exact call sequence for each move below is in [`calls.md`](calls.md). Read it before the first write in a session. A move is done when every step of its sequence is done, so columns, links, labels and assignees never disagree. The MCP tools may carry a host prefix; the names here are bare.

## The project and its board

Resolve once per session (calls.md, Find the project): the workspace and project ids from the key, the column slugs, the members, which member is the owner and which is you (`whoami`).

- **Kanban**: the board's own columns, read from it (typically an idea column, a to-do column, in progress, Done). An epic is one parent card with a `subtask` per phase; each phase lists its pieces as a checklist in its description, ticked as they merge.
- **Shape-up**: the columns are the hill, and the labels and links follow the `shape-up` skill. Use it alongside this one for anything about cycles, bets or the hill.

Off the board, Kaneo has two statuses: `planned` (its Backlog) and `archived`.

## The frontier

What's ready to work on next, plus what waits on the owner. Read the whole board (calls.md, Read the board), then:

- **Kanban**: open, unblocked tickets in the to-do column, by `position`; then the idea column for anything nearly ready. Show what's in progress first.
- **Shape-up**: the compass from `shape-up`.
- **Waiting on the owner**: every open ticket assigned to them, oldest first. This is their review queue. Name the single next decision.

Show each ticket as "Title (KEY-n)", with its column and why it's next in one clause. Recommend one, with at most two alternatives.

## Tickets

**Titles state outcomes**, in plain product words: what a user can do, or what is wrong and when. One thing per title (an "and" usually means two tickets). No ids, layer names ("backend", "UI"), branches or tool names. Retitle whenever the understanding changes.

| Ticket | Title |
|---|---|
| Work | Verb and outcome: "Send a daily digest" |
| Bug | Symptom, where, trigger: "Export fails for files over 2 GB" |
| Chore | The change and what it buys: "Resize images in a worker so uploads return at once" |
| Question to settle | The question: "Can the payment provider refund partially?" |

**In chat**, name tickets as "Title (KEY-n)", never a bare id. Ticket ids and links stay out of the repo: commits, code, docs and pull requests.

**Moves** (each a section of calls.md):

- **File**: a new ticket with a title, a short product-terms description and its links. The owner files too; take their words as given.
- **Retitle or rewrite**: whenever the understanding changes. Rewrite a description that a decision made stale, in the same change as the decision.
- **Split**: when parts of one ticket move at different speeds or one has an "and". Each part ends with a `From: KEY-n` footer.
- **Fold**: when several tickets are one piece of work. Keep the clearest, rewrite it to cover the rest with a `Folds in: KEY-a, KEY-b` footer, and archive the others.
- **Move a card**: change its column. Moving between projects is a separate tool; a column change is a status update.
- **Archive**: obsolete, duplicate, folded or dropped work goes to `archived` with a one-line comment saying why. Done means built and landed; nothing else goes there.
- **Done**: when the work lands per `landing` (default: when its pull request merges), with a Shipped comment. Before saying "shipped" anywhere, check that the merge happened and the card is in Done.

## Whose move

The assignee is whoever must act next, not who builds it.

- **The owner**: the ticket waits on them, for a decision, a design reaction, an uphill approval or acceptance.
- **You** (the agent's own member): you act next.
- **Nobody**: nothing is pending (Backlog, Done, archived).

Every reassignment carries a comment saying what the next move is, in one of the shapes below. Reassign as soon as the move changes hands; a ticket assigned to the wrong side hides it from the owner's queue.

## Comments

Post only once the content is settled and ready to leave chat. Write in product terms: what users see and do. Keep out branches, pull request links, ports, paths, commands, evidence detail, review chatter, and any mention of agents or builders. Questions for the owner go in chat; a comment states a decision or an ask. To fix a draft, edit the comment rather than posting another.

```
DECISION: <what was decided> — because <why>. Rejected: <alternatives>. Reversible: yes|no
```

For a decision the owner made, add `Owner: "<their words>"`. A cut always carries the owner's words and what stops working.

```
Ready for <acceptance | design review | the hill column>: <what is ready, in product terms>.
Check: <what to look at or click>. Decide: <the one question>.
```

```
Changes requested:
1. <note, in product terms>
2. <note>
```

The next "Ready for …" answers each note by its number.

```
Shipped: <what users can do now>. Left out: <each cut, as confirmed>.
```

A design DECISION attaches the approved final mock; acceptance may attach one screenshot of what shipped (calls.md, Attach an image). Drafts and variants stay in the local workspace.

## Sign-off checklist

Every user-facing ticket (per `owner-reviews`; in shape-up, every user-facing scope) carries this at the end of its description:

```
Sign-off
- [ ] Design approved
- [ ] Cuts confirmed
- [ ] Accepted
```

Each line is one owner tick. The owner ticks it, or you tick it on their explicit yes, with a comment quoting their words. "Cuts confirmed" with nothing cut is ticked when the owner accepts the scope as built. Reopening means unticking the line and assigning the ticket back, with a Changes requested comment. A ticket with an unticked line is not Done.

## Links

- `subtask`: parent → child (an epic's phases; in shape-up, a bet's scopes).
- `blocks`: blocker → blocked. The frontier skips a ticket whose blocker is open.
- `related`: two-way context; its meaning comes from the other end (in shape-up, membership in a milestone, cycle or cool-down).

Footers (`From:`, `Folds in:`, `Split into:`) record splits and folds in the description, so the history survives archiving.

## Many tickets at once

Twenty or more writes go as a dry run first: a table of every write in the local workspace, confirmed with one go-ahead, then written (calls.md, Bulk writes) and re-read against the table.
