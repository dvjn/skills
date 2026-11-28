# Fixing PRs and combined mode

## A PR that's red for its own reasons

This is usually a major or breaking upgrade.

- **Read up first:** the release notes in the PR body, then the upstream changelog or migration
  guide.
- **Make the minimal change** on the PR branch in a worktree. Run the relevant checks with the
  project's mise tasks until they pass.
- **Commit** as `fix: adapt to <pkg> <ver>` (or match the repo's style), and push to the PR
  branch.
- **You now own its conflicts.** Pushing to a Renovate branch stops Renovate rebasing it, so
  order it early, before anything it could conflict with, and note it in the report.
- **Large or risky changes:** an API redesign, or behaviour users would notice. Don't push these.
  Leave the PR off the list and explain what's involved.
- **Red automation PRs:** re-dispatch their workflow (`gh workflow run <file>`). Never hand-edit
  generated data.

## Refreshing stale PRs after an unblocking fix

The other PRs' CI ran against the old default branch, so they stay red until rebased.

- **Renovate PRs:** edit each body, replacing `- [ ] <!-- rebase-check -->` with
  `- [x] <!-- rebase-check -->`. Then run `gh workflow run renovate.yml`.
- **Your own PRs:** `gh pr update-branch <n> --rebase`.
- **Then watch CI** in the background.

## Combined mode

Use this when conflicts remain that reordering can't fix, or when the owner asks for one PR.

- **Branch** `upkeep/<YYYY-MM-DD>` from the integration branch's commits. Each commit is titled
  after its PR and carries `Closes #N`.
- **Resolve conflicts by regenerating, not hand-merging:**
  - Rust: `cargo update -p <crate> --precise <ver>`
  - Go: `go mod tidy`
  - otherwise the package manager's install command
- **Run the full checks,** push, and open the PR.
- **Title it after the most significant change:** `fix(deps): …` if it carries a security fix,
  otherwise `deps: …`. List every included PR in the body.
- **Report** the unblocking PR(s), then the combined PR, plus any PRs deliberately kept separate.
  Risky majors are often better on their own.
