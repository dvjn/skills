---
name: upkeep
description: 'Maintenance routine for the owner''s repos that use Renovate and release-please. Use it whenever the request is about a repo''s open Renovate, automation or release-please PRs (what''s pending, why they''re all red, merge order, fixing the broken ones, merging them, cutting the release after), for weekly or monthly repo chores, and to bring a repo up to the hands-off baseline (GitHub Apps, grouped weekly updates, deps in release notes, warm CI caches, pinned mise), including "set it up like the other repo". Load it before touching anything, even for short or casual asks ("/upkeep <repo>", "deal with the deps", "you know the drill"): the approval steps, merge rules and scripts live only here. Not for one-off work outside the PR queue: a new project''s first renovate.json, bumping one library for a feature, one branch''s failing CI, runner migrations, or changelog prose.'
---

# Upkeep

**Goal:** the owner approves one list, and everything else is handled.

- **The repo meets the baseline** (`references/baseline.md`), so Renovate's weekly output is
  small, grouped, correctly typed and quick to test.
- **You hand back an ordered list of PRs:** green, conflict-free in that order, and with no
  surprises after merge.
- **After the owner approves it, you merge and babysit.** The release ships last, on its own
  go-ahead.

## Owner values

Read these from the owner's instructions (`local-values`). If one is missing when a step needs it, ask once and carry on:

- **Where repos are checked out**, so a bare name (`/upkeep <repo>`) resolves to a directory.
- **The two GitHub Apps** for baseline B2: the one Renovate and PR-opening workflows run as, and the one release-please runs as.
- **The Renovate schedule:** the weekly cron and the owner's timezone (B3).
- **A reference repo** that already meets the baseline, to copy app client IDs and config from.

## Ground rules

- **No go-ahead needed:** fetching, worktrees, local checks, the inventory, the baseline check,
  simulations.
- **Plan first:** show a few lines of plan and wait for a go-ahead before the first change on
  GitHub: pushing, opening PRs, ticking rebase boxes, dispatching workflows, re-running CI,
  setting variables, secrets or repo settings, deleting caches.
- **Merging** needs explicit approval of the final list. After that, don't ask again per PR. The
  release PR needs its own go-ahead.
- **Closing PRs or issues:** ask first, unless it's part of an approved step (the app migration, a
  superseded PR the owner agreed to drop).
- **While the owner merges by hand,** never push to, rebase or update the PRs on their list.
- **Dry run** means no changes on GitHub at all.
- **Read `references/gotchas.md` once per session,** before opening PRs or merging. It covers
  commit types, Renovate and release-please behaviour, and how to wait without blocked sleeps.

## 1. Orient

- **Repo:** from the argument (`/upkeep <repo>`, resolved through the owner's checkout
  location), the current directory, or by asking. The GitHub repo is `origin`.
- **Update the checkout:** `git fetch`, then `git pull --ff-only` if the checkout is clean and on
  the default branch. Otherwise leave it and say so.
- **Worktrees:** do all work in throwaway worktrees off `origin/<default>`, and remove them at the
  end.
- **Checks:** learn how CI checks the project, so you can reproduce it locally. Read
  `.github/workflows/ci.yml`, the `mise.toml` tasks, any `Makefile`/`justfile`, and
  `CLAUDE.md`/`AGENTS.md`.

## 2. Baseline

- **Run** `python3 <skill-dir>/scripts/baseline_check.py --repo-dir <worktree of origin/default>`.
  Pass `--suggest-cron "<cron>"` (or set `UPKEEP_RENOVATE_CRON`) with the owner's schedule so a
  B3 gap names it.
- **Each `missing` item is a PR in the plan,** with one line on what it changes for the owner.
  `references/baseline.md` has the snippets and the validation steps. Note any the owner declines,
  and go on without them.
- **Merge baseline PRs before working the queue.** Config changes alter which PRs Renovate opens,
  so dispatch Renovate afterwards and inventory the rebuilt queue.
- **Moving to GitHub Apps (B2) has a required order:** follow "Migrating to the apps" in the
  baseline.
- **Stay quiet about items that pass.**

## 3. Inventory

- **Run** `python3 <skill-dir>/scripts/inventory.py --repo-dir . > "$TMP/inventory.json"`.
- **What you get:**
  - each open PR, classified as `renovate`, `release-please`, `automation` (with
    `created_by_workflow`) or `other`; human PRs are out of scope, just mention them
  - per PR: checks, mergeability, files, and Renovate's update table
  - default-branch CI per workflow, with its age
  - `stale_default_branch_ci`
  - the Dependency Dashboard
  - files touched by more than one PR
- **`CONFLICTING` PRs** are stale: refresh them through Renovate, don't fix them by hand.
- **Dependency Dashboard:** anything waiting for its schedule, pending approval or errored gets a
  line in the report, not action.
- **Branches:** after `git fetch --prune`, run
  `python3 <skill-dir>/scripts/branches.py --repo-dir . --inventory "$TMP/inventory.json"`.
  - Delete local branches marked `delete` without asking.
  - Remote `delete` rows go under "Branches" in the report, and are deleted after approval.
  - `review` rows go in the report with their reason. The owner decides; leave them in place.

## 4. Shared failures first

When most PRs fail, the cause is usually beneath all of them: a new advisory, a tool manager that
got stricter (hidden by caches), a dead link, a new lint, an expired credential. Fixing it once
unblocks everything.

- **Compare** `gh run view <id> --log-failed` across a few red PRs. Same check, same error?
- **Reproduce** on a fresh default-branch worktree, and always do so when the inventory flags
  `stale_default_branch_ci`: last week's green says nothing about today.
- **Fix** it on `upkeep/<slug>` as one PR, with one commit whose message equals the PR title.
- **Don't duplicate:** if one Renovate PR already contains the whole fix, put it first. If the fix
  is spread over several Renovate PRs, open one combined PR.
- **No real fix** (no patched version, a link gone for good)? Lay out the options and ask:
  ignore with a reason and an expiry, replace the dependency, or drop the link.
- **Playbook:** `references/shared-failures.md`. Once the fix merges, refresh the stale PRs as in
  `references/fixing-prs.md`.

## 5. Fix individual PRs

For PRs still red for their own reasons, usually breaking upgrades, follow
`references/fixing-prs.md`. If a change is risky or large, leave the PR off the list and explain
why.

## 6. Order, then prove it

**Default order:**
1. unblocking PRs
2. toolchain and runtime
3. PRs you pushed to (Renovate won't rebase them)
4. CI-only updates
5. library groups
6. majors
7. automation and data PRs

The release PR is never in this list.

**Simulate:**
```bash
python3 <skill-dir>/scripts/simulate_merges.py --repo-dir . --base <default> \
  --integration-branch upkeep/integration 130 103 105 ...
```

- **Trust the simulation, not the file-overlap list:** lockfile edits to different packages
  usually merge cleanly.
- **A PR conflicts:** move it elsewhere in the order.
- **It conflicts even when first:** it's stale, so refresh it.
- **Two lockfile PRs where one contains the other:** keep the larger. Use the superset test in
  `references/gotchas.md`.
- **Run the full checks on `upkeep/integration`** with the project's mise tasks, including the
  build or package task: a toolchain bump plus a build-tool bump is the classic combination that
  breaks. If it fails, bisect by simulating fewer PRs.
- **Combined mode:** use it only when reordering can't fix the conflicts, or the owner asks for it
  (`references/fixing-prs.md`).

## 7. Make sure it's green

- **Every PR on the list** needs a completed, passing CI run on its current head, newer than any
  shared cause.
- **Watch in the background** (`gh pr checks <n> --watch`). Never chain sleeps.
- **A PR that can't get there** goes under "Not ready", with the reason. Don't list a PR because
  you expect it to pass.

## 8. Report and ask for approval

Write every PR as a full URL, one per line and in order: the owner opens them straight from the
list.

```markdown
# Upkeep: <repo> (<date>)

<one or two sentences: overall state>

## Baseline
<only if something is missing or was just added: one line per item, and what it changes for the owner>

## Merge order (squash)
1. [ ] #130 fix(deps): bump rustls-webpki for RUSTSEC-2026-0385: https://github.com/<repo>/pull/130 *(opened by upkeep)*
2. [ ] #103 deps: update dependency rust to v1.99.1: https://github.com/<repo>/pull/103
<Simulated in this order: applies cleanly, combined checks pass.>

## What's being upgraded
- **Security**: …
- **Toolchain**: Rust 1.99, with a new allow-by-default lint, nothing that affects us
- **Libraries**: tokio, serde_json, … (patch/minor, no API changes)
- **CI** / **Data**: …

## Not ready
- #120 cargo-zigbuild 0.24: …; left open

## Branches
<only if branches.py found any: remote `delete` rows to remove on approval, `review` rows with their reason>

## Release
#6 proposes **v0.4.1**: <sections after these merges>. Shipped last, on your go-ahead.

**Approve and I'll merge these in order, watching CI after each.**
```

- **Group the summary by area,** with one line per group.
- **Spend detail only** on majors, security fixes and behaviour changes. Take the substance from
  the release notes in the PR bodies, not just the version numbers.

## 9. Merge and babysit (after approval)

Run every wait in the background, and post one short progress line per PR.

- **Each PR:** CI passing on its current head, and `mergeable` is `MERGEABLE` (re-query if
  `UNKNOWN`). Then `gh pr merge <n> --squash`. Without baseline B1, add
  `--subject "<title> (#<n>)"`.
- **After a toolchain, tool or CI change, and after the last PR:** wait for default-branch CI on
  the merge commit. If it's red, stop, find the cause and report. Never merge on top of a red
  default branch.
- **The next PR conflicts or is behind:** refresh it (`references/fixing-prs.md`), and wait for
  CI.
- **When the list is done:** dispatch Renovate once. It closes the superseded PRs and confirms
  nothing new is pending.
- **Release:** show the release PR's notes as they now stand, and merge it only on the owner's
  go-ahead. Then watch the release workflow and confirm what was published: tag, assets, image.
- **Approved branch deletions:** `git push origin --delete <branch> ...` for the remote `delete`
  rows only.
- **Cleanup:** remove the worktrees, the `refs/upkeep/*` refs and the integration branch.

## Handing off to a handyman

The steps are scripted and gated, so a subagent on a smaller model can run them. Hand it this
skill, the repo and the owner values above, and say which gate it stops at:

- **Inventory run:** steps 1–3 plus the baseline check. It changes nothing on GitHub and returns
  the step 8 report.
- **Approved run:** it receives the approved list and runs step 9 exactly as written. It stops and
  reports at the first red check, conflict or surprise.

Keep these with the agent: shared-failure fixes with no clean fix, breaking upgrades, order
changes the simulation forces, and anything marked `review`.
