---
name: set-up-project
description: Set up or re-type a project's working agreement, its type and slot values, in the owner's private instructions, and create its local workspace.
disable-model-invocation: true
---

# Set up a project

A project's **working agreement** is its type plus the slot values the other skills read: the `work-on-<type>` skill loads from it, and shared skills take their values from it. This skill explores the project, proposes the agreement, confirms it with the owner one section at a time, and writes it where the owner keeps project setup.

The agreement is the owner's private layer. It never goes in the project's repo: tracked files are public, and the agreement names the owner's tools, hosts and habits.

## 1. Find where setup lives

1. Look in the owner's global instructions (already in context) for project setup: a referenced projects file, or per-project sections.
2. Found: read it and look for an entry matching this project's path. A match makes this a re-run: start from that entry (see Re-typing).
3. Not found: ask the owner where project setup should live. Recommend a private projects file beside their global instructions, referenced from them, with one entry per project matched by path. A path match also covers worktrees inside the repo, such as `.local/worktrees/`.

Done when you know the file to write and whether this project already has an entry.

## 2. Explore

Read what exists rather than assuming. Each finding is evidence for a type or a slot:

- **Remotes:** `git remote -v`. The owner's own repo, a fork with an `upstream` remote, or no remote at all.
- **Instructions:** the repo's `AGENTS.md` / `CLAUDE.md`, `CONTRIBUTING`, the pull request template.
- **Standards:** a tracked file of code and design rules, under any name.
- **Memory and old notes:** the agent's memory for this project, old handoffs, plan folders. Treat each as a dated claim. Contradictions go to the owner as questions.
- **Tracker:** projects in a connected tracker, local tracker files, issues on the git host. Note the key and whether the board runs kanban or Shape Up.
- **Landing history:** merged pull requests versus direct pushes on the default branch, branch protection, commit style.
- **Running it:** task runner, dev server and its ports, containers, any lock or nice wrapper for heavy jobs, the owner's own running instances and data.
- **Kind of code:** infrastructure declarations (cluster manifests, deploy configs), system and dotfile config, exercises and experiments.

Done when every slot has a proposed value with its evidence, or is marked "ask".

## 3. Propose the type

- **product:** the owner's own software with users or releases, led by the owner as product owner.
- **upstream:** someone else's project the owner contributes to: a fork, an `upstream` remote, maintainers who aren't the owner.
- **infra:** code that declares and runs live services the owner depends on.
- **machine:** the owner's own computer: system config, desktop, dotfiles.
- **sandbox:** puzzles, exercises, prototypes, experiments. Nothing ships to users.

Lead with one type and the evidence in a line. When two fit, name both and why you chose. Then read that `work-on-<type>` skill: its defaults are the starting values for step 4.

## 4. Confirm one section at a time

One section, one answer, then the next. Lead each with the recommendation so the owner can accept it in a word, and add a one-line explainer only where the choice genuinely branches. Skip sections the type doesn't use (a sandbox has no tracker or review environment unless the owner asks for one).

- **A. Type.**
- **B. Tracker:** tool, project key, board mode (kanban | shape-up). Setting up the tracker's own project belongs to the tracker's skill.
- **C. Owner reviews and landing** (`owner-reviews`, `landing`): the type default first, then any evidence against it ("the last 20 merges were direct pushes").
- **D. Machine budget** (`machine-budget`): how many heavy jobs at once, and the lock or wrapper.
- **E. Standards file** (`standards-file`): its path. When none exists, propose one: tracked and public, one line per rule with its reason, seeded from the code and design rules found in memory and repo instructions.
- **F. Review environment** (`review-env`): how the owner tries work and how it's rebuilt.
- **G. Local values** (`local-values`): ports, task and tool names, the dev URL pattern, and the owner's running instances and data that are off-limits.

Record the type, every value that differs from the type's default, and every value with no default (tracker key, ports). Values equal to the default stay in the type skill, so a changed default reaches every project.

Done when every section the type uses has an answer.

## 5. Write

1. **Show the entry** drafted from [ENTRY.md](ENTRY.md) and let the owner edit it. Then write it to the setup location, updating an existing entry in place.
2. **Reference it:** if the global instructions don't yet point at the setup location, propose the line from [ENTRY.md](ENTRY.md) and add it once the owner agrees.
3. **Create the local workspace:** `.local/` at the main checkout's root, ignored through `.git/info/exclude` (shared by every worktree). Tracked files never name local folders, so `.local/` stays out of a tracked `.gitignore`. If a tracked `.gitignore` already lists it, tell the owner.
4. **Standards file:** when the owner agreed to a new one, create it on a branch and land it per `landing`.

Done when the entry is written and referenced, `git check-ignore -q .local` succeeds, `git status` shows no change to tracked files from this step, and any new standards file is on its way per `landing`.

Then tell the owner which `work-on-<type>` skill now loads here, where the entry is, and that they can edit it directly later.

## Re-typing

A project can change kind: a sandbox grows up, a fork becomes the owner's own product, a product winds down. Re-run from step 2 with the existing entry as the starting point. Show what the new type's defaults change (sandbox to product adds a tracker, owner review and pull requests), keep overrides that still apply, and ask about the ones that don't. The entry is replaced in place, and the handoff and local workspace stay as they are.
