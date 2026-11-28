# Ritual wizards

Each ritual runs as a wizard: you prepare each step's inputs, the owner answers one question, and the board ends up recording what they decided. Board writes are `kaneo` moves, named here by their calls.md section.

## Running a wizard

- **Open** with the ritual, why it's due now and what it produces.
- **One step at a time.** Show the step's inputs, ask its one question, wait. Questions are one-click choices where the host offers them, else numbered options: your recommendation first and marked, then the alternatives, then "something else". "Stop here" is always an answer.
- **Writes.** Before a step that writes, say in plain words what will change ("Notification digest joins Cycle 4"), get a go-ahead, then write.
- **Resume.** The board is the wizard's state. When a ritual is picked up again, run each step's check in order and continue at the first that fails; say what was already done.
- **Close** on the ritual's done line, then give a fresh compass.

## Setup

Once per project, before the first shaping.

1. Find the project (`kaneo`). Done when the ids resolve.
2. Columns: show the missing hill columns in order (SKILL.md, The board), Done marked final. With an API key, create and order them through the REST API and remove empty default columns; without one, ask the owner to create them in the project settings. Done when every column exists.
3. Labels: create each missing definition once (`type:` idea, pitch, bet, scope, bug, chore, milestone, cycle, cool-down; `appetite:` small, big; `mode:` r-and-d, production, cleanup), one colour per group. Done when each exists exactly once.
4. Cycle and cool-down lengths: recommend six and two weeks; shorter suits a fast-moving product but leaves less room to go uphill. The cool-down can be open, lasting until the betting table. Suggest recording the answer in the working agreement. Done when recorded.
5. Milestones: names, order and target dates; file each as a `type:milestone` task in Backlog, ordered by position. Done when each exists.
6. Existing tickets, or tickets from another tracker: run Refine over them. Done when Hygiene is clean.

## Refine

Going through tickets one at a time. Nothing is written until the end: each decision goes into a record in the local workspace, one row per item, which is the dry run.

1. Which set: a milestone's Backlog, tickets missing a type or milestone, the oldest N, or an export. Done when a record is started.
2. Per item, oldest first: show it, propose its type, milestone, title and, for an idea, a body from templates.md. The owner answers one word: **add**, **edit**, **move** (milestone), **fold**, **split**, **drop** (archive, with why), **skip**. Done when every item has a reply.
3. Show the record as a table of every write. Done on the go-ahead.
4. Write it (`kaneo` moves; 20 or more go by Bulk writes). Done when a re-read matches the record.

## Shaping

Any time, mostly cool-down. One idea per pass; offer the next until 2–3 pitches are ready.

1. Candidates: up to five open ideas from the earliest milestone that has any, each with why it matters now. Done when one is chosen.
2. Problem: draft one real story of what hurts and who, from the ticket and its comments (a breaker note says what went wrong last time). Done when confirmed.
3. Existing work: branches, prototypes, partial work and earlier tickets on this problem, each with its state. Fold in earlier tickets. Done when listed, or "None".
4. Appetite: recommend Small or Big, with why it's worth that much, given the existing work. Done when chosen.
5. Solution: the core elements at breadboard level, from what the owner says. Done when places, flows and key decisions are named.
6. Rabbit holes: list the risky unknowns. Each is patched (a decision), cut (a no-go), or spiked: a throwaway prototype built now by an agent, its answer kept and its code discarded. One that needs real build time becomes a Small pitch titled as the question, or an R&D bet. Done when each is settled or split off.
7. No-gos: propose what to leave out, aiming for three. Done when at least one is agreed.
8. Fit: does it fit the appetite, and is it rough, solved and bounded? Narrow it or raise the appetite; what's cut becomes new ideas. Done when the owner agrees it fits.
9. Show the full pitch with a short name. On the go-ahead: rewrite the ticket as the pitch, retitle it, swap `type:idea` → `type:pitch`, attach `appetite:`, and file each cut-off idea. Done when the ticket is a pitch with its `Shaped:` date and every section.

## Betting table

End of a cool-down, or before a break ends.

1. Expiry: list the pitches and bugs past the expiry age (below). On the go-ahead: each pitch swaps to `type:idea`, loses `appetite:`, and gets "Expired after three cycles unpicked; reshape to bet on it."; each bug is archived with "Expired after three cycles; file again if it recurs." Done when nothing in Backlog is past expiry.
2. Last cycle in three lines: shipped, broken, excepted, interruptions.
3. Dates: recommend starting the day after the cool-down, at the last cycle's length. Done when agreed.
4. Mode: recommend production; R&D when the next milestone's architecture is unknown; cleanup near a milestone launch. Done when chosen.
5. Read each ready pitch together. Challenge its problem, solution and no-gos, then weigh it: does the problem matter, is the appetite right, is the solution attractive, is now the right time? A pass is commented on the pitch with the reason. Fewer than 2 ready: offer Shaping first. Done when each is weighed.
6. Picks (cleanup: the list of fixes and cuts instead), with appetite, age and milestone each. Name it if the picks exceed the open-bet limit. Done when chosen.
7. Goal: one line for the cycle. Done when agreed.
8. On the go-ahead, write:
   - File "Cycle N" (N = the highest existing + 1): the goal as description, `planned`, start and due dates; `type:cycle` and its `mode:`.
   - File "Cycle N cool-down": `planned`, starting the day after the cycle ends, due after the cool-down length or no due date if open; `type:cool-down`.
   - Each pick: `related` from the cycle task. Cleanup: file each list item as a bug or chore linked from the cycle task.

   Done when both planning tasks exist and every pick is linked.

**Expiry age**: two of the project's cycle tasks have a start date after the ticket's date (its `Shaped:` date, else created) and on or before today, so the cycle being placed would be its third.

## Kickoff

The cycle's start date.

1. The previous cool-down: its members not Done lose the link and return to Backlog; the cool-down task goes to Done. Clear Done: the previous cycle's and cool-down's finished work, and shipped bets' scopes, go to `archived`, keeping their links. Done when Done holds nothing from earlier cycles.
2. Per bet: the pitch in brief and the questions a builder would raise from reading it. The owner answers; their answers go in one comment on the bet. Done when each is answered or left to the build.
3. On the go-ahead: each pitch swaps to `type:bet` and moves to Up next (cleanup: its bugs and chores); the cycle task moves to Up next, first by position. Done when the cycle task is the only planning task there.
4. Per bet: suggest one small piece to build end to end first; file it as the first scope. Done when every bet has a scope.

Scopes are thin slices through every layer. One that is mostly hidden work behind a small interface splits the big part out.

## Ship

When a bet's must-have scopes are all Done. One bet per pass.

1. The bet's scopes. Any open scope without `~` means not ready: name it.
2. Each open `~` scope or item: it is built now, or the owner confirms the cut (with what stops working), and it is filed as an idea or bug, or let go. Done when the owner has answered for each.
3. Baseline: is it better than what users have today? Done on yes.
4. On the go-ahead: the confirmed cuts are archived; the bet gets a Shipped comment listing what was left out and goes to Done. Done when the bet is Done.

## Close

The cycle's last day, or early once every bet has shipped.

1. Each bet: shipped or not; each unshipped bet's open scopes and columns.
2. Per unshipped bet: recommend the circuit breaker; offer the exception only when every open scope is downhill and all must-have. For a breaker, ask what was unclear. On the go-ahead: open scopes archived; the bet swaps to `type:idea`, loses `appetite:` and its cycle link, returns to Backlog, and gets "Not shipped in Cycle N; back to Backlog to reshape. What was unclear: …". Done when each has a call.
3. The cycle task goes to Done; its cool-down task to Up next, first by position.
4. Summary: shipped, returned, interruptions, what the hill showed. Post it on the cycle task once confirmed.
5. Process check, in chat:
   - Compare deviations.md with how the cycle actually ran. Each practice that departed from the skill without a row: propose a row, or a return to the rule.
   - List every rule held elsewhere (memory, notes, project instructions) that contradicts this skill or `kaneo`, with where it lives. For each, propose which side changes.
   - Stale local worktrees and review folders from the cycle, for cleanup.

   Done when the owner has answered each item; skill edits go through the skills repo's usual review.
6. The cool-down opens: show its notes. Done when shown.

Done when the cycle task is Done with its summary and the cool-down task is in Up next.
