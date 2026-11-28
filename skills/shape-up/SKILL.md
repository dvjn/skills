---
name: shape-up
description: Shape Up planning on a Kaneo board in shape-up mode, for one owner with agents building. Use when asked where the cycle stands, to shape or pitch work, run the betting table, kick off or close a cycle, move a scope on the hill, note work for cool-down, or send the daily brief.
---

# Shape Up

Work runs in **cycles**, each followed by a **cool-down**. The owner shapes, bets and accepts; agents build. You keep the board in step with what the owner decides, guide each ritual, build scopes through the gates below, and report where the work stands. Basecamp's book is the source (https://basecamp.com/shapeup). [`deviations.md`](deviations.md) records where this skill departs from it; when the process changes, propose the edit to that file in the same change.

The book's roles (betting table, shapers, builders, QA) all collapse onto the owner. Where the book needs a second person, you supply the other side: you raise the builders' questions at kickoff and challenge each pitch at the betting table.

Every board read and write goes through the `kaneo` skill: its moves, comment shapes, whose-move assignee and sign-off checklist. The ritual sequences built from those moves are in [`rituals.md`](rituals.md); ticket bodies are in [`templates.md`](templates.md). Cycle lengths are read from the cycle tasks' dates, never assumed.

## Who decides

**The owner approves**, and you ask with a "Ready for …" comment, the ticket assigned to them, and the ask in chat with its evidence:

- **Every uphill move**, ⛰️ Top included. The owner moves the card, or says yes and you move it, quoting their words.
- **Every cut**: dropping, deferring or narrowing anything they can see, `~` items included. Ask it as its own question that names what stops working. A plan that leaves it out, an approved design that omits it, or a brief that says "assume and keep going" is not consent.
- **The design** of every user-facing scope (the designer step, under The hill).
- **Acceptance**: the owner tries the scope in the `review-env` and ticks Accepted.
- **The bet itself**: picks, dates, mode, goal; any change to a bet's problem, appetite or no-gos; the circuit breaker's exception.

**You decide**, make the move and report it in one line:

- Downhill moves (⛰️ → 🔨 → ✨) and sliding a scope left when an unknown turns up, each with a comment saying why.
- Details inside the pitch's solution and reversible technical choices, per the project's `work-on-<type>` skill.
- Which open scope goes next, and filing scopes as they show up.

## The board

Columns are the hill. Read their slugs with `kaneo`; create missing ones at Setup (rituals.md).

| Column | Mark | A scope is here when |
|---|---|---|
| Up next | ⚪ | Filed, not started. Also holds the running cycle or cool-down task, first by position, and the running cycle's bets |
| Exploring | 🔭 | Its unknowns are named and ranked by risk |
| Validated | 🧪 | The riskiest unknown is retired and the approach chosen |
| Top | ⛰️ | No unknowns left: every remaining task can be listed and is known work |
| Building | 🔨 | Carrying out known work |
| Finishing | ✨ | Built; in review and acceptance |
| Done | ✅ | Landed per `landing` |

Backlog (`planned`) holds ideas, pitches, bugs, chores, milestones and planned cycle tasks; `archived` holds dropped, expired and cleared work.

Every ticket carries one `type:` label; pitches and bets an `appetite:` label (`small`, `big`); cycle tasks a `mode:` label (`r-and-d`, `production`, `cleanup`). Labels say what a ticket is; links say what it belongs to.

| Type | Mark | What it is | Links |
|---|---|---|---|
| idea | 💡 | A raw problem or wish | `related` from its milestone |
| pitch | 📝 | Shaped work with an appetite | Its milestone; its cycle once picked |
| bet | 🎯 | A pitch bet on for a cycle | Its milestone and its cycle |
| scope | the column's mark | A part of a bet | `subtask` of its bet, nothing else |
| bug, chore | 🐛 🧹 | A defect in shipped work; small upkeep | Its milestone; its cycle if urgent; its cool-down if noted |
| milestone | 🏁 | A long-term goal served over many cycles | Its members |
| cycle, cool-down | 🔄 🛋️ | Planning tasks holding dates, goal and mode | Their members |

Planning tasks are titled with the milestone's name, `Cycle N` and `Cycle N cool-down`. Up next holds at most one planning task: the one running.

## The hill

A scope's place is set by its **unknowns**, the risks and open questions that stop anyone listing the work left, not by how much is built. It moves right as unknowns are **retired** by evidence from trying, and left when a new one turns up. Reasoning alone, or a faked or mocked risky part, leaves an unknown open. A remaining list with vague items ("polish", "edge cases") hides unknowns.

The bar for each uphill column, by what the scope is mostly made of:

| Kind | 🧪 Validated | ⛰️ Top |
|---|---|---|
| Code | A probe that exercised the riskiest part | A probe of the hardest case, with nothing faked |
| User-facing (UI, copy, flows) | A draft the owner reacted to | An approved draft (Design approved ticked) and a known approach |
| Docs | The hardest section drafted | That section followed once by a reader |
| Config, infrastructure | Applied in a test environment | Applied there with a way back, every unknown retired |
| Data migration | A dry run on a copy | A dry run on a copy of real data, every unknown retired |
| Outside answer | A fallback chosen | The answer in writing |

**The designer step.** A user-facing scope starts from rough drafts, more than one variant when the shape is open, shown at a URL per `local-values`. It needs a draft the owner reacted to before 🧪, and an approved design before 🔨. The approved final mock goes on the scope with its DECISION (`kaneo`, Comments); drafts stay in the local workspace.

A scope with no unknowns (most bugs and chores) starts at 🔨. A bet's card stays in Up next until it ships; its position is its least advanced open scope. A scope that doesn't move is a raised hand: find the unknown holding it, and split it if its parts sit at different places.

## Words

- **Appetite**: what the work is worth, review included, set before designing it. **Small batch** = part of a cycle; **Big batch** = the whole cycle. Scope bends to fit; time does not. Work bigger than a cycle is narrowed to a piece that ends in something working; the rest stays an idea.
- **Pitch**: shaped work, written from templates.md: rough, solved (no rabbit hole open) and bounded (at least one no-go, ideally three, since agents build whatever isn't ruled out).
- **Bet**: a pitch the owner picked at the betting table. Nothing else enters a cycle except urgent bugs. Code with no bet behind it is shaping input; it never skips the table.
- **Scope**: a part of a bet that can be built, landed and accepted on its own, discovered by building. Its smaller steps are a checklist in its description, growing as work reveals them, never counted as progress. A user-facing scope also carries the sign-off checklist (`kaneo`).
- **Chowder**: one scope per bet for loose tasks; more than five open items means a scope is hiding in it.
- **Baseline**: today's product. A bet is done when it beats the baseline. Nice-to-haves are marked `~` at the start of a title or checklist item; the owner confirms each one cut.
- **Urgent bug**: it hangs, loses data or breaks a journey. Fixed at once; it joins the running cycle or cool-down.
- **Circuit breaker**: a bet not shipped by the cycle's end returns to Backlog as an idea, with a note on what was unclear, and is reshaped from it. The owner's one exception: every open scope is downhill, all must-have, and it fits in the cool-down.
- **Cool-down**: no scheduled work; bugs, chores, exploring, shaping, the betting table. It has an end date or is open until the owner calls the betting table. **Cool-down notes** are bugs or chores filed during the cycle and linked to the coming cool-down as reminders.
- **Expiry**: a pitch or bug still in Backlog when a third cycle starts without it goes stale at that betting table: a pitch becomes an idea, a bug is archived. Counted in cycles. Ideas and chores don't expire.
- **Mode**, set per cycle: **production** (the default), **R&D** (spike unknown architecture; bets end in findings and pitches), **cleanup** (a directed list of fixes before a milestone launches; at most two in a row).

## During the cycle

- Start each bet with one small piece built end to end; file scopes as they show up. The riskiest scope goes uphill first.
- **One branch and one pull request per scope**, landing per `landing` (default: the pull request opens at ✨, the owner merges). The scope goes to Done on merge, with a Shipped comment. Briefs, reviews and the pull request follow `deliver-work`.
- **Ready to try**: as soon as a scope works in the `review-env`, say so in chat. At ✨, post "Ready for acceptance" and assign the owner. Changes requested sends it back to you; answer each note by number.
- **Defects**: in the bet's unshipped work, a must-have is fixed inside its scope; anything else becomes a `~` item, cut only with the owner's yes. In shipped work, a Backlog bug, joining the cycle only if urgent. A bug or chore that isn't this bet's work is a cool-down note.
- **Changing a bet**: a foreseen problem is an unknown first: slide the scope left and retire it. A change to the approach is a DECISION on the bet, with a `Changed in cycle: <date>, see DECISION` footer line and a one-line comment on each scope it slides; rewrite those scopes' descriptions. A change to the problem, appetite or no-gos is the owner's ("would I bet on this version now?"): keep the bet, or trip the breaker early.
- **Parking a scope** takes its code off the default branch too; check for landed commits and ask the owner before removing them.
- After a ship, file feedback as ideas and breakage as bugs. Nothing joins the cycle unless it's an urgent bug.

## Rituals

| Ritual | When | Output |
|---|---|---|
| Setup | Once per project | Columns, labels and milestones on the board |
| Refine | Cool-down, Setup, a migration, or on request | Tickets typed, titled, linked; folded, split or dropped |
| Shaping | Any time, mostly cool-down | Pitches |
| Betting table | End of cool-down | Stale work expired; the next cycle's dates, mode, goal and bets |
| Kickoff | The cycle's first day | Bets in Up next, questions answered, a first scope per bet |
| Ship | When a bet's last must-have scope is accepted | The bet in Done |
| Close | The cycle's last day | Unshipped bets broken or excepted; summary; process check |

Each runs as a wizard from rituals.md, one question at a time. There is no status meeting: the board and the compass show progress.

## The compass

For "where are we" or "what's next": read the board (`kaneo`), then give:

```
📍 Cycle 3 · production · day 4 of 7 · 1/3 bets shipped
🙋 Owner: <the single next decision>: Title (KEY-n)
🚨 <indicator>: Title (KEY-n)
⏭ Ritual: Close, due <date> (in 3 days)
▶ Work: Title (KEY-n): <why, in one clause>
⛔ Blocked: Title (KEY-n) by Title (KEY-m)
```

- **📍 Where we are**: the planning task in Up next says what runs; day = today − its start + 1, of its own length. A cycle past its due date is overdue: Close is due. A cool-down past its due date is a break. None running and no closed cycle: not started (Setup, then Shaping).
- **🙋 Owner queue**: of the tickets assigned to the owner, the one decision that unblocks the most work; one line, always shown when the queue isn't empty.
- **🚨** each indicator that fires, worst first; **⛔** only when something is blocked.
- **⏭ Next ritual**, first match: Setup if columns or labels are missing; Close if the cycle is on or past its last day; Ship if a bet's must-have scopes are all Done; Kickoff if a cycle's start date has come and its members are still pitches; Betting table if the cool-down is past its end, or open with 2 or more ready pitches, and no next cycle exists (Shaping first if fewer than 2 are ready, unless the next cycle is cleanup); else the next scheduled one.
- **▶ Next work**, first group with an item: urgent bugs; the least advanced open scope of a running bet, stalled ones first; in cool-down, the notes, then shaping until 2–3 pitches are ready; in a break, shaping. At most two alternatives.

For a daily brief to send, use templates.md, Daily brief.

### Indicators

| Indicator | Fires when |
|---|---|
| Breaker ahead | In the cycle's last week (last 2 days in cycles under 2 weeks), a bet has an open scope before ⛰️ |
| Uphill late | Past the cycle's midpoint, an open scope is in ⚪, 🔭 or 🧪 |
| Stalled | An open scope hasn't moved for 7 days, or a quarter of the cycle if that's shorter |
| Slid back | A scope's last move went left |
| Silent bet | A bet has no scopes after the first tenth of the cycle |
| Unsigned | A Done user-facing scope has an unticked sign-off line |
| Chowder | A Chowder scope has more than five open items |
| Over capacity | More bets open at once than the working agreement allows (default 3) |
| Interruptions | Urgent bugs on the cycle; count them |
| Blocked | An open ticket's blocker is open |
| Expiring | A pitch or bug will reach expiry at the next betting table |
| Pitches ready | Fewer than 2 before a betting table; 2 or more in an open cool-down (propose the table) |
| Hygiene | A ticket out of step with its type's labels, links or column; more than one planning task in Up next; a cycle task in Backlog past its start date |
