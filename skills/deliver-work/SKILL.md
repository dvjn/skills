---
name: deliver-work
description: Deliver a ticket from ready to landed with subagents, with role briefs, reports, review, the owner's review request and the pull request. Use when building a ready ticket or scope, when dispatching a subagent to plan, build, review, QA, probe or design, or when asking the owner to review built work.
---

# Deliver work

You run the delivery and hold the context. Subagents do the planning, building, reviewing, QA, probing and design, each from a written brief. You keep your own context for coordinating: you read reports, check claims, triage findings, and prepare the owner's review. Who decides what comes from the project's `work-on-<type>` skill. This skill covers how the work moves.

Values come from the working agreement: `tracker`, `owner-reviews`, `landing`, `machine-budget`, `standards-file`, `review-env`, `local-values`. If one this delivery needs is missing, ask the owner, or offer `set-up-project`.

## The local workspace

Everything delivery makes lives in the project's git-ignored `.local/`. All of it can be thrown away: anything that must last goes on the ticket (decisions), in the pull request (technical record) or in the `standards-file` (rules), never in a scratchpad, /tmp or memory.

```
.local/
├── worktrees/<KEY-n>/   one worktree per branch
├── work/<KEY-n>/        briefs, reports, plan.md, diff files: the subagents' inbox and outbox
├── reviews/<KEY-n>/     review.md, notes.md, evidence/: the owner's review (`guide-review`)
├── design/<KEY-n>/      drafts; only the approved mock reaches the ticket
├── review-env/          the review environment and its state.md
├── db/                  database copies before risky migrations, probe data until reviewed
├── run/                 locks, pid files, server logs
└── handoff.md           owned by `hand-off`
```

Create a folder when you first need it. Brief subagents with absolute paths into this tree, so every worktree and fresh session sees the same files.

## Steps

### 1. Start the ticket

Read the ticket through the tracker's skill: description, checklist, decision notes, and any "Changes requested" note with its numbered notes in `.local/reviews/<KEY-n>/notes.md`. Check that it's ready by the type skill's gates (for user-facing work, an approved design). Cut a branch from the latest default branch into `.local/worktrees/<KEY-n>/` (see Mechanics), and move the ticket per the tracker's skill.

Done when the worktree exists on a fresh branch, `.local/work/<KEY-n>/` exists, and you can state the ticket's acceptance criteria.

### 2. Choose the roles

Every ticket gets a builder and a reviewer. Add the others when they earn their cost:

- **Designer:** user-facing work with no approved design. The draft goes to the owner before any build.
- **Prober:** the approach rests on something unproven (a model's behaviour, a library's limit, performance at real size). Probe the hardest case with nothing faked before building on it.
- **Planner:** the change crosses several areas, or the approach is open. Small, clear tickets skip it.
- **QA:** anything a user can run or click.

Done when you've named the roles for this ticket and the order they run in.

### 3. Brief and dispatch

For each subagent, write a brief to `.local/work/<KEY-n>/<role>-brief.md`. Build it from [`briefs/common.md`](briefs/common.md), then the role's file ([`planner`](briefs/planner.md), [`builder`](briefs/builder.md), [`reviewer`](briefs/reviewer.md), [`qa`](briefs/qa.md), [`prober`](briefs/prober.md), [`designer`](briefs/designer.md)), then [`briefs/ending.md`](briefs/ending.md). Fill every `<slot>`, and drop a line that would stay empty.

- Subagents can't read memory, the owner's instructions or this skill. Every rule they must keep goes into the brief: the `standards-file` path, the `machine-budget` wrapper, the off-limits parts of `local-values`, the owner's decisions word for word, and what's out of scope.
- Brief the rule the change must hold, not the one instance someone noticed.
- The dispatch message is short: one line on where the task fits, the brief path ("read this first; it's your requirements"), rulings on anything ambiguous, and the path for its reply (`<role>-out.md`). Send no pasted history and no earlier reports. Point to files.
- Pick the model by judgement: a fast one for mechanical work, the strongest for review, design, planning and anything subtle.
- Run independent tickets in parallel within `machine-budget`. Tell each builder what the others are changing and which files to leave alone.

Done when each brief is on disk with no `<slot>` left, and the dispatch names its path.

### 4. Handle the report

Every report ends with a status:

- **DONE:** go on to review.
- **DONE_WITH_CONCERNS:** read the concerns. If they touch correctness or scope, settle them before review. If they're observations, note them and go on.
- **NEEDS_CONTEXT:** give the missing context and send the same subagent on.
- **BLOCKED:** change something before you retry: more context, a stronger model, a smaller piece, or a ruling on the plan. If only the owner can unblock it, ask them.

**Verify before relaying.** Reports are claims. Before a claim reaches the owner or a decision, check it yourself: read the source, rerun the command, open the page.

User-visible assumptions go to the owner as asks, per the type skill. Internal assumptions stay in your notes.

### 5. Review

A fresh reviewer that didn't write the change reviews it. You dispatch it. A builder never spawns its own reviewer.

1. Record the base (the merge-base with the default branch), then write the diff to a file: `git log --oneline`, `git diff --stat` and `git diff -M -U10` for `<base>..<head>`, into `.local/work/<KEY-n>/diff-<round>.patch`. The diff stays out of your context.
2. Dispatch the reviewer with the diff path, the builder's brief and `builder-out.md` paths, and the `standards-file`. It reviews on two axes, **Standards** and **Spec**, plus the overbuild check. Both are in its brief.
3. Triage every finding: **fix now** (a correctness, performance, security or architecture defect in what was built), **file** (a real defect outside this ticket, or a request to build more: a new ticket through the tracker's skill), or **accept** with a one-line reason. When a finding changes what users see and isn't clear-cut, it goes to the owner.
4. Send the fix-now list to the builder that already holds the context. Review the fixes with a scoped diff (from the last reviewed head). Run a full fresh review only when the rework is large, touches security-sensitive code, or reaches code the first review didn't see.
5. If two fix rounds don't close the findings, stop looping. Change the model, the scope or the plan, or bring it to the owner.

Done when every finding has a verdict, every fix-now is fixed and checked, and the full checks are green.

### 6. QA and evidence

The QA subagent runs the build the way a user would, against the acceptance criteria. Evidence goes to `.local/reviews/<KEY-n>/evidence/`: test output, screenshots, QA pass or fail per criterion, and known gaps.

As soon as a feature works in the `review-env`, tell the owner it's **ready to try**: what to click, and what isn't done yet. Don't wait for QA to finish.

Done when every acceptance criterion has a pass or fail with evidence behind it.

### 7. Open the pull request and ask for review

1. Push the branch and open the pull request with [`templates.md`](templates.md#pull-request), as `landing` and the type skill allow (an upstream project waits for the owner's go-ahead).
2. Rebuild the `review-env` so it includes the branch (see Mechanics).
3. If `owner-reviews` covers this change: write `.local/reviews/<KEY-n>/review.md` in the format `guide-review` defines, send the owner the [review request](templates.md#review-request), post the "Ready for acceptance" note on the ticket, and assign the ticket to the owner. Otherwise land it per `landing`, with your reviewer's pass as the gate.

Done when the pull request is open, the `review-env` includes it, and either the owner holds the ticket with review.md ready, or the change has landed.

### 8. After the owner's review

- **Changes requested:** `guide-review` leaves numbered notes in `notes.md`. The next build briefs those notes word for word. The builder answers each one by number, and the next "Ready for acceptance" note and review.md do too. Repeat from step 3.
- **Accepted:** land per `landing`. The ticket goes to Done on merge, with a "Shipped" note. Before you call it shipped, check that the pull request is merged and the ticket is Done.
- **Clean up** after the ticket is Done: remove the worktree, the local branch and `.local/work/<KEY-n>/`. In Shape Up, `reviews/` and `design/` go at the cycle's close.

## Mechanics

- **Worktrees:** `git worktree add .local/worktrees/<KEY-n> -b <branch> origin/<default>`. The owner's main checkout, running instances and dev data (`local-values`) stay untouched: no edits, servers or migrations there, not even briefly. Seed build caches from the main checkout when the stack allows it (a reflink copy is instant).
- **Branches:** one per scope or ticket, cut from the default branch so it can land alone. Stack only when the code truly depends on another branch, and say so in the pull request. Branch names describe the change (`feat/import-preview`) and carry no ticket id. When the default branch moves, tell running builders what landed (migrations, renamed types) so they rebase, and renumber migrations in merge order.
- **Review environment:** rebuild it the way `review-env` says, typically from the default branch plus every pull request awaiting the owner's review. Start it from scratch whenever a branch in it is rewritten. Record its state in `.local/review-env/state.md`: the branches and head commits it includes, the data it runs on, how it was started, and the URL. `guide-review` checks against that file.
- **Database copies:** before a migration that rebuilds or drops tables, or rewrites data, copy the dev database into `.local/db/` and run the real migrator against the copy first. An app started on a copy of real data can resume queued jobs, refresh tokens, send mail or make paid calls. Disable those in the copy before you start anything on it. Keep probe databases until the owner has seen the results.
- **Machine budget:** at most `machine-budget` heavy jobs (builds, test suites, subagents running them) at once, each through its lock or nice wrapper. Iterate on focused tests, and run the full suite once per step.
- **Refusals:** when a tool or permission refuses an action, don't hand that action to another subagent. Report it, or have a subagent read instead of run.

## When the owner steps away

- **Before they go:** settle what only they can decide, in one or two rounds of questions. Agree how far work may go.
- **Default reach:** build, review, QA, open pull requests and rebuild the `review-env`. Nothing lands without them. Work that depends on an unaccepted ticket stacks on its branch and says so.
- **Pause means pause:** running subagents finish their step, and nothing new starts.
- **On their return:** the tickets now assigned to them, each with its review request; decisions a subagent stopped on; user-visible assumptions made while they were away.
