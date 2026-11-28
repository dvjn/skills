# Gotchas

Facts that cost time in past upkeep sessions and aren't covered by the baseline. Read this file
before opening PRs or merging. Anything the baseline already fixes once a repo meets it, such as
squash titles and grouping, lives in `baseline.md` instead.

## Commit types

- A PR is squash-merged under its title (once baseline B1 is in place), so the title's commit type
  decides what release-please does with it.
- **`fix`/`feat`/`perf`/`deps` mean something changed for users.** These cut a release and appear
  in its notes.
- **Tooling, CI, dev-tool config, Renovate and release-please config are `build(...)`,
  `ci(...)` or `chore(...)`.** Dropping an option from `mise.toml` is `build(mise)`, not
  `fix(mise)`, even though it fixed CI.
- **Security bumps of what ships are `fix(deps)`.**
- Make the commit message match the PR title exactly. If a repo hasn't adopted B1 yet, a
  single-commit PR lands under its commit message whatever the title says.
- Renovate updates a PR's *title* when the config changes, but not its *commit*. Without B1, tick
  the rebase checkbox so Renovate rebuilds the commit.
- **Even with B1, a stale commit leaks into the release notes.** The squash body
  (`COMMIT_MESSAGES`) carries the old commit message, and release-please reads conventional
  lines in a body as extra commits: a PR retitled `deps:` but still committed as `fix(deps):`
  appears under both Bug Fixes and Dependencies. After a commit-type change (B6), tick the
  rebase checkbox on every open Renovate PR whose title and commit differ, and wait for the
  rebuilt commit before merging. If one already merged, put
  `BEGIN_COMMIT_OVERRIDE` / `<title>` / `END_COMMIT_OVERRIDE` at the top of the merged PR's
  body and dispatch release-please.

## Renovate

- Running as an app, Renovate ignores PRs and branches created by another account. Close them and
  delete their branches when migrating (`baseline.md` → Migrating to the apps).
- The app opens a new Dependency Dashboard. Close the old one.
- Closing a Renovate PR by hand makes Renovate ignore that version, and for a major, the whole
  major. Prefer letting Renovate close superseded PRs itself on its next run. That's fine to rely
  on once the update is on the default branch.
- `osvVulnerabilityAlerts` PRs only appear when Renovate runs. With a weekly cron, dispatch
  Renovate yourself after a new advisory.
- **Two PRs that both rewrite the lockfile:** if one contains the other's updates (for example a
  lockfile refresh plus the crates group), merge only the larger and leave the other for Renovate
  to close. To check, compare resolved versions:

  ```python
  import subprocess, tomllib
  def lock(ref):
      t = tomllib.loads(subprocess.check_output(["git", "show", f"{ref}:Cargo.lock"], text=True))
      return {(p["name"], p["version"]) for p in t["package"]}
  base, a, b = lock("origin/main"), lock("refs/upkeep/pr/A"), lock("refs/upkeep/pr/B")
  print("B contains A:", (a - base) <= b)
  ```

  Ask the owner which one to keep when the smaller one has the nicer release-notes table.

## release-please

- It cuts a release only when the release notes would list something: a commit in a section that
  isn't hidden. A week of `chore` merges proposes nothing. Say so in the report instead of implying
  a release.
- It finds its PR by branch name and edits it in place, so the PR keeps whatever author opened it.
- Hold the release PR until every other PR in the session has merged, and list it last. The owner
  wants one release with everything in it, not a release per fix.

## GitHub

- **Actions cache:** the usage endpoint (`/actions/cache/usage`) lags by minutes. Check
  `gh cache list` after deleting caches.
- **Token revocation:** there's no API to revoke a personal access token. Tell the owner where to
  do it.
- **Mergeability:** `mergeable` is `UNKNOWN` for a few seconds after a push. Wait and re-query
  before calling a PR conflicted.
- **Release builds:** a release published with an app token does trigger `on: release` workflows,
  as it does with a personal token. The default `GITHUB_TOKEN` wouldn't.

## Working in this harness

- **Waiting:** foreground `sleep` is blocked, and so are chains like `sleep 30; gh …`. To wait for
  something, run an `until …; do sleep 15; done` loop with `run_in_background: true`, then act on
  the notification. The same applies to watching CI: background `gh run watch` or
  `gh pr checks --watch`.
- **Private keys:** never search the filesystem for private keys or tokens. Ask the owner to put
  the file somewhere and tell you its path.
- **Rejected tool calls:** if the owner rejects a call, it may still have partly run. Look at the
  state (`git status`, `git diff`) before retrying or moving on, and mention anything that changed
  anyway.
- **Mise tasks:** `mise run <task>` runs with the project's tool versions, but a bare `rustc` or
  `cargo` in the same shell may not. Check versions with `mise x -- rustc --version`.
- **Exit status:** piping a check through `tail` hides its exit status. Run checks bare, or use
  `cmd >/dev/null 2>&1 && echo ok || echo FAIL`, so a failure can't read as a pass.
