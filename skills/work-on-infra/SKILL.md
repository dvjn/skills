---
name: work-on-infra
description: Working agreement for an infrastructure project, code that declares and runs live services the owner depends on. Use when the owner's instructions mark the current project as type infra, or when changing clusters, servers, deployments, DNS or other live systems from a repo.
---

# Work on infra

The repo describes systems that are running now. A change is only done when the live system matches it and still works, and a bad change breaks things the owner uses every day. Plan before you change, change in small steps, and verify each one.

Values that differ per project come from the owner's instructions for this project: `tracker`, `landing`, `standards-file`, `local-values` (which hosts, clusters and credentials exist, and which of them you may reach).

## Start of a session

1. Read the project's working agreement and the repo's agent instructions.
2. Read the handoff (`.local/handoff.md`) through `hand-off`.
3. Check live state before trusting any written state: what's deployed, what's drifted, what's failing. Trust the live system over the repo, the repo over the handoff, and the handoff over memory.

Done when you can name what's live, what's pending, and what's next.

## Who decides

- **The owner decides:** platform direction (what replaces what, which tools), anything that changes how a service is reached or authenticated, data and storage choices, cost, and every apply to a live system unless the working agreement grants standing leave for a class of change.
- **You decide:** how a change is written inside the agreed direction, and how to verify it. State the decision in one line.
- Settled direction stays settled. Start from what's recorded, and bring new evidence to the owner instead of re-deriving it.

## Changing live systems

1. **Plan:** state the change, what it touches, the expected effect, and the rollback. Show the plan or diff output (e.g. a tool's plan or dry run).
2. **Ask:** get the go-ahead for the apply, once per change.
3. **Apply** in the smallest step that can be verified on its own.
4. **Verify** the service works from the user's side, not just that the command exited 0. Check that every node or controller actually picked up the change.
5. **Record:** the commit on a branch per `landing`, and the outcome in chat.

An apply that needs credentials or host access you lack goes to the owner: give them the exact command and what to check afterwards. Ask the owner for an agent-specific credential when the need recurs.

## Facts and claims

Check what a product or version supports against current docs and release notes, and link them. Memory and training data about tools go stale fast.

## Repo

- Secrets stay encrypted in the form the repo already uses. Never print or copy decrypted values.
- Run tools through the repo's own tasks and pinned versions.
- Land per `landing`. Default: a branch and pull request, which the owner merges. Stacked pull requests are fine when the owner reviews batches.
- Comments say only what's hard to read at a glance. Reasoning goes in the reply.

## Boundaries

- Chat and the local workspace are yours. The tracker is the owner's: settled, needed content only, e.g. a dated decision or a phase's checklist ticked as it merges.
- Tracked files and commits carry no ticket ids or tracker links.

## Related skills

`hand-off`, `kaneo` when the tracker is Kaneo, and `deliver-work` for larger builds with subagents.
