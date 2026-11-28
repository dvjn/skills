# Shared failure playbook

Symptoms that show up on many PRs at once, how to confirm them, and the usual fix.
Always reproduce on the default branch first. If `main` itself is broken, the fix
belongs in its own PR, not inside one of the dependency PRs.

## Security advisories (most common)

The advisory database updates daily, so an audit check can go red overnight with no
code change. Old green runs on PRs are stale once this happens.

| Ecosystem | Reproduce | Fix |
|---|---|---|
| Rust | `cargo audit` (or the mise task CI runs) | `cargo update -p <crate> --precise <patched>`. If the crate is pinned by a parent, bump the parent. `cargo tree -i <crate>` shows who pulls it in. |
| Go | `govulncheck ./...` | `go get <module>@<patched> && go mod tidy`. Also check whether the fix needs a newer Go toolchain (stdlib advisories). |
| Node | `npm audit` / `pnpm audit` | Update the direct dep. For transitive deps, use `overrides` (npm) / `pnpm.overrides`, with a comment pointing at the advisory. |
| Python | `pip-audit` / `uv pip audit` | `uv lock --upgrade-package <pkg>` |
| Containers | trivy/grype step in CI | Usually a base-image digest bump. Check whether Renovate already has one open. |

Read the advisory itself before acting. Some only apply to features or platforms the
project doesn't use. That is a reason for a documented ignore (with the advisory ID, a
one-line justification, and ideally a review date), but propose the ignore to the owner
rather than adding it silently.

Check whether a Renovate PR already bumps the vulnerable package. If it does, that PR
is the unblocker. Put it first instead of opening a duplicate.

When the advisories are spread over several packages, each one bumped by its own Renovate
PR, none of those PRs passes alone: every one is still red on the others' advisories. Open
one combined unblocking PR that bumps all of them (`cargo update -p a -p b -p c`). The
Renovate PRs it supersedes then have nothing left to change, and Renovate closes them.
Run `cargo audit --json` to get the full list with patched versions in one go, including
`unsound` warnings, so you fix them in the same pass.

## Stale green on the default branch

A green default branch only proves the state at the moment that run happened. If the
inventory reports `stale_default_branch_ci` for the CI workflow, run the full checks
locally on a fresh checkout of the default branch before trusting any "green" PR.
Advisories, tool releases and cache evictions since then are all invisible until
something runs.

## A tool manager got stricter, hidden by caches

CI installs tools through mise (or asdf, aqua, …), and the tool cache is keyed on the
config file. As long as a PR leaves the config alone, it restores the old install and
passes. A PR that changes the config or the cache key (a toolchain bump, a mise-action
upgrade) installs from scratch with the *current* tool manager, and fails before any
project code runs. Example: mise 2026.10.14 started rejecting tool options a backend
doesn't read, such as `exe =` on `github:` tools (`option 'exe' is not used by the github
backend`).

Signs: the failure is in the install step, only on PRs that touch the tool config, and
the default branch's last CI run predates the tool release.

Reproduce with an empty tool directory, so nothing local hides it:

```bash
MISE_DATA_DIR="$(mktemp -d)" MISE_CACHE_DIR="$(mktemp -d)" mise install
```

Fix the config in its own PR, with a `build(mise): …` title (it ships nothing, so not
`fix`). Then pin the tool manager in CI (baseline B8) so this can't happen without a PR.

## Two unblocking fixes, one PR each

If two shared causes each break CI, each fix PR is still red on the other cause until
that one merges. That's expected. Say so in the plan, merge the one that fixes the most
first, and then rebase the second (`gh pr update-branch N --rebase`). Never rebase a PR
while the owner is merging by hand; once they've approved you doing the merging, it's
part of that.

## Link checks (lychee, markdown-link-check)

External sites move. Confirm the link is really dead (`curl -sIL <url>`), not
rate-limiting CI (429s and 403s from GitHub or Cloudflare are common). Update dead
links to the new location, or the Wayback Machine if it's gone. For flaky hosts, add
them to the checker's exclude list and say why in the PR.

## New lints from a floating toolchain

If CI installs `stable` (not a pinned version), a new compiler or linter release can
add warnings that become errors under `-D warnings`. Confirm by comparing the toolchain
version in a passing vs failing log. Either fix the lint (usually the right call) or,
if the repo pins its toolchain via mise or `rust-toolchain.toml`, the Renovate toolchain
PR is the one that should carry the fix.

## Infrastructure and credentials

Expired tokens, a deleted secret, a registry outage, a GitHub Actions runner image
change. Signs: failure before any project code runs, `401`/`403` in logs, or the same
failure in unrelated workflows. You can't fix secrets. Report it plainly and tell the
owner what to rotate.

## Flaky tests

The same test fails intermittently across unrelated PRs. Re-run once
(`gh run rerun <id> --failed`). If it passes, note the flake in the report instead of
"fixing" a dependency PR for it.
