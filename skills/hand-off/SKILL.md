---
name: hand-off
description: The project's rolling handoff, `.local/handoff.md`. Use when resuming at the start of a session, before a session ends or compacts or the owner steps away, or when choosing between continuing, compacting and handing off.
---

# Hand off

A fresh session rebuilds most of its state from live sources: the tracker holds decisions and status, git holds the code, open pull requests hold the technical record. The handoff holds only what those three can't, and points at them for everything else. It is a dated snapshot, so the next session verifies it before trusting it.

## The file

- One per project, at `.local/handoff.md` in the main checkout: the parent of `git rev-parse --path-format=absolute --git-common-dir`. Worktrees share it. A project whose `local-values` name another location uses that.
- Overwritten whole each time, so every line in it was true when it was written.
- It lives in the local workspace, which outlasts sessions. /tmp, scratchpads and memory don't, so the handoff never goes there.

## What it holds

Only state the tracker, git and open pull requests can't show:

- **Review environment:** what it runs (which branches or pull requests, at which sha), whether it's up, how it was last rebuilt.
- **Running processes:** what you started and left running, where (terminal, port), and how to stop it.
- **Owner queue:** tickets waiting on the owner, as "Title (KEY-n)", with the one question each.
- **Pending promises:** what you told the owner you'd do and haven't yet, and when you said it.
- **In flight:** work started and not landed: ticket, branch, worktree, last commit, next step.

Everything else is a pointer:

- **Decisions** point to where they're recorded: the ticket comment or the pull request. A decision recorded nowhere is unsettled and goes in the owner queue. A cut, deferral or revert is written as approved only with a pointer to the owner's yes.
- **Rules** belong in the `standards-file` or the owner's instructions, and **to-dos** on the tracker. Put them there before writing the handoff, so the handoff never becomes a second source of truth.
- **Consequences** travel with state. A cut, park or revert says what stops working for users and whether its code is on the default branch.

## Dated claims

- Date every claim, and tie each code claim to a commit: "2026-11-28, at `abc1234`: the export branch passes its tests." Write "as of <date>" where you'd reach for "currently", "now" or "still".
- "Shipped" means the pull request is merged and the ticket is Done. Check both before writing it. Otherwise name the exact state: "PR open, approved", "on the default branch, ticket in review".

## Shape

```markdown
# Handoff: <project>, <date time>, default branch at <sha>

## Verify first
- Open pull requests: <#n title (branch)>, ...
- Branches with unlanded work: <branch at sha>, ...
- Tracker: <Title (KEY-n)> in <column>, ... (the tickets this file relies on)

## Review environment
## Running
## Waiting on the owner
## Promised
## In flight
```

Write "None, checked <date>." under an empty heading, so the reader knows it was looked at.

## Writing it

Write it before the session ends, before a compaction, and when the owner steps away. A compaction summary flattens decisions; the file keeps them checkable.

1. **Observe live state:** `git status` in each worktree in play, branches with unmerged commits, open pull requests, the tracker columns of the tickets in play, the review environment, the processes you started.
2. **Record elsewhere first:** settled decisions not yet on their ticket go there now, within the tracker boundary (settled, needed, in product terms). Proposed rules go to the owner as a proposed `standards-file` line. Untracked to-dos become tickets or owner-queue questions.
3. **Overwrite the file** in the shape above.
4. **Read it as a stranger:** every line names live state to check, or points at where the record is.

Done when a fresh session could resume from the file plus live state alone, without this chat. Tell the owner in one line that it's written. The next session finds it on its own.

## Resuming from it

1. Read `.local/handoff.md` and note its date and sha. With no file, resume from the tracker and git alone.
2. Check every line of the verify-first block against live state: open pull requests, branches, tracker columns, the default branch's sha.
3. Where they differ, live state wins. A difference usually means the owner or another session acted (merged, moved, answered on a ticket). Ask the owner only when a difference changes what you'd do next.
4. Check the review environment and processes it names: up, and running what the file says.
5. Check the owner queue and promises against the tracker. Answers may already be on the tickets.

Done when you can name what's in flight, what waits on the owner, and what's next, each confirmed against live state. Leave the file as it is; the next write replaces it.

## Continue, compact or hand off

Decide at a phase boundary, when a chunk of work is done. Mid-phase, continue, or split what's left into subagents. Take the first yes:

1. **Continue** when the next phase needs this one as a primary source (grilling into building), or the context has room for it. It costs nothing and loses nothing, so rule it out first.
2. **Clear** when nothing in this session matters to what's next. Write the handoff first if anything is in flight.
3. **Hand off** to a fresh session when the work travels: another harness, another directory or repo, another person, or the owner away long enough that this context will go stale.
4. **Dispatch a subagent** when the next task is scoped tightly enough to run without steering. This session stays as it is.
5. **Otherwise compact**, with an instruction naming the next phase. Write the handoff first.

Every move but continue swaps the session for a summary of it, so take that loss only when staying costs more.
