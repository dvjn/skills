---
name: work-on-upstream
description: Working agreement for an upstream project, someone else's codebase the owner contributes to, where its maintainers decide what lands. Use when the owner's instructions mark the current project as type upstream, or when working on a fork or patches meant for another project.
---

# Work on upstream

The project belongs to its maintainers. The owner contributes to it, so the work has two audiences: the owner, who decides what you build, and the maintainers, who decide what they accept. You build the owner's change so that it fits upstream as if a maintainer wrote it.

Values that differ per project come from the owner's instructions for this project: `tracker`, `landing`, `machine-budget`, `standards-file`, `review-env`, `local-values`. The project's own contributing guide and conventions come before both.

## Start of a session

1. Read the project's working agreement and upstream's contributing guide (CONTRIBUTING, the PR template, code style docs).
2. Read the handoff (`.local/handoff.md`) through `hand-off` and check it against the branches and the upstream discussion it names.
3. Check where upstream is now: new commits on the default branch that touch your files, and the state of the owner's open pull requests or proposals.

Done when you know which branch carries the owner's work, how far it is behind upstream, and what the next step is.

## Who decides

- **Maintainers decide** what's accepted and how it should look. Match their conventions over anything you'd choose yourself: style, commit format, file headers and licence notices, test layout, where code lives.
- **The owner decides** what to build, the scope (every cut or deferral takes their explicit yes), identity values (names, ids, domains), and everything said to upstream.
- **You decide** how to implement inside upstream's conventions, and state it in one line.

## Talking to upstream

The upstream conversation is the owner's. Draft issues, comments, pull request descriptions and replies, and show the text in chat. The owner posts them. Opening, commenting on or pushing to anything upstream happens only on the owner's explicit go-ahead for that specific action.

## Building

- Keep the owner's change small and reviewable for maintainers: one concern per branch, minimal churn in upstream files, no drive-by refactors of their code.
- When the change is a patch series or lives on a long-running branch, keep it rebased onto upstream as the owner directs, and report conflicts with upstream changes before resolving them in ways that change behaviour.
- Work in a worktree under `.local/worktrees/` when the project builds locally. When builds happen elsewhere (another checkout, CI), say what needs building and ask.
- Heavy jobs stay within `machine-budget`.
- Builds, reviews and evidence follow `deliver-work`. The reviewer checks against upstream's conventions as the standards.

## Boundaries

- Chat and the local workspace are yours. The tracker, if the project has one, is the owner's: settled, needed content only.
- Commits and pull requests carry no ticket ids, tracker links, local paths or machine details, and no mention of agents unless upstream asks for disclosure.

## Related skills

`deliver-work`, `hand-off`, and the tracker skill when the owner tracks this work.
