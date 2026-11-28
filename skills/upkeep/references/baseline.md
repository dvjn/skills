# Maintenance baseline

A repo that meets this baseline mostly maintains itself, and upkeep comes down to: check it's
green, prove the order, merge. `scripts/baseline_check.py` reports which items are missing.

**For each gap:**
- **One PR** on `upkeep/<slug>`, off the default branch.
- **One commit** whose message equals the PR title (see B1).
- **A `ci(...)` or `build(...)` title.** These are tooling changes and mustn't cut a release.
- **Merge before working the Renovate queue.** Several items change which PRs Renovate opens.

Contents: B1 squash title · B2 GitHub Apps · B3 weekly run · B4 grouping · B5 indirect deps ·
B6 release notes · B7 CI cache · B8 pinned mise · B9 security alerts · Migrating to the apps ·
Authoring notes

---

## B1. Squash merges use the PR title

```bash
gh api -X PATCH repos/OWNER/REPO -f squash_merge_commit_title=PR_TITLE -f squash_merge_commit_message=COMMIT_MESSAGES
```

- **The default is wrong for single-commit PRs.** With `COMMIT_OR_PR_TITLE`, they merge under
  the commit message. Retitling such a PR does nothing, and Renovate retitles PRs without
  rewriting their commits.
- **`COMMIT_MESSAGES` keeps the body short.** `PR_BODY` would dump Renovate's release notes into
  history.
- **It's a repo setting:** ask before changing it.

## B2. Automation runs as GitHub Apps

- **Why:** personal access tokens expire, they make bot PRs look like the owner's, and they act
  with the owner's full rights.

- **Two apps,** named in the owner's instructions. If the owner has none yet, they create them
  (an owner-only step: GitHub settings → Developer settings → GitHub Apps) and install them on
  the repo.

| App | Repo variable | Repo secret |
|---|---|---|
| The owner's Renovate app: Renovate and any workflow that opens PRs | `RENOVATE_APP_CLIENT_ID` | `RENOVATE_APP_PRIVATE_KEY` |
| The owner's release-please app | `RELEASE_APP_CLIENT_ID` | `RELEASE_APP_PRIVATE_KEY` |

```yaml
permissions:
  contents: read

    steps:
      - name: 🔑 Create App Token
        id: app-token
        uses: actions/create-github-app-token@64ab729a6294000f5aa4a4bc0b73d1f32bc45510 # v3.3.0
        with:
          client-id: ${{ vars.RENOVATE_APP_CLIENT_ID }}
          private-key: ${{ secrets.RENOVATE_APP_PRIVATE_KEY }}
      - name: 🤖 Run Renovate
        uses: renovatebot/github-action@<sha> # vX
        with:
          token: ${{ steps.app-token.outputs.token }}
```

- **release-please:** the same, with `RELEASE_APP_*`.
- **Keep the token step minimal:** no `permission-*` inputs, no `RENOVATE_GIT_AUTHOR`. Renovate
  detects the bot identity from an app token.
- **Workflows that commit can't use `gh api user` any more,** because installation tokens can't
  call `/user`. Commit as the bot instead:

  ```bash
  bot="${APP_SLUG}[bot]"   # APP_SLUG: ${{ steps.app-token.outputs.app-slug }}
  git config user.name "$bot"
  git config user.email "$(gh api "/users/${APP_SLUG}%5Bbot%5D" --jq .id)+${bot}@users.noreply.github.com"
  ```

- **An existing repo needs the migration steps too.** See "Migrating to the apps" below.

## B3. Renovate runs weekly, from the workflow cron

- **Suggest the owner's schedule** from their instructions, converted to UTC. With none, suggest
  a weekly evening at the end of their week (Friday 18:00 in their timezone) and confirm.
- **Schedule only in the workflow,** not in `renovate.json` as well. With both, the two windows
  have to overlap or nothing runs.
- **Urgent security fixes:** `gh workflow run renovate.yml`.

```yaml
on:
  schedule:
    # Fridays at 18:00 in the owner's timezone, written in UTC
    - cron: "<min> <hour> * * 5"
  workflow_dispatch:
```

## B4. Grouped updates

- **One PR per area,** instead of one per dependency.
- **Majors stay separate,** so a risky upgrade never blocks a group.
- **0.x minor bumps stay separate:** Cargo semver treats them as breaking.

```json
"packageRules": [
  { "description": "Crate patches share one PR",
    "matchManagers": ["cargo"], "matchUpdateTypes": ["patch"], "groupName": "rust crates" },
  { "description": "So do minor bumps of 1.x+ crates; 0.x minors are breaking in Cargo semver and stay separate",
    "matchManagers": ["cargo"], "matchUpdateTypes": ["minor"], "matchCurrentVersion": "!/^0\\./",
    "groupName": "rust crates" },
  { "description": "Actions and container digests share one PR",
    "matchManagers": ["github-actions", "dockerfile"],
    "matchUpdateTypes": ["minor", "patch", "digest", "pinDigest"], "groupName": "github actions" },
  { "description": "Dev tools share one PR; the Rust toolchain stays separate because new releases bring new lints",
    "matchManagers": ["mise"], "matchUpdateTypes": ["minor", "patch"],
    "matchPackageNames": ["!rust"], "groupName": "mise tools" }
]
```

- **`dockerfile` also reads a file named `Containerfile`.**
- **Go:** `{"matchManagers": ["gomod"], "matchDatasources": ["go"], "groupName": "go modules"}`.

## B5. Indirect dependencies refresh inside the crates group

- **Why:** Renovate only updates the crates `Cargo.toml` names directly, and advisories pile up in
  the crates those pull in.
- **Not lockfile maintenance:** it duplicates the crates group every week, and its PR just says
  "All locks refreshed".
- **Instead, add this to both rust crates rules,** and leave `lockFileMaintenance` off:

```json
"postUpgradeTasks": {
  "commands": ["cargo update"],
  "fileFilters": ["Cargo.lock"],
  "executionMode": "branch",
  "installTools": { "rust": {} }
}
```

- **Allow the command in the Renovate workflow.** Self-hosted Renovate blocks commands by
  default:

```yaml
          RENOVATE_ALLOWED_COMMANDS: '["^cargo update$"]'
```

- **Go:** use `"postUpdateOptions": ["gomodTidy"]` instead.
- **Limitation:** indirect crates refresh only in weeks with a direct crate update. Security
  updates still arrive separately (B9).

## B6. Dependency updates show up in release notes

- **Why:** `config:recommended` makes every lockfile-only update `chore(deps)`
  (`isLockfileUpdate`), and release-please hides `chore`. So users never see dependency updates,
  and a dependency-only week proposes no release.

`renovate.json`:

```json
{ "description": "What ships in the binary gets the deps type, which release-please lists under Dependencies",
  "matchManagers": ["cargo"], "semanticCommitType": "deps", "semanticCommitScope": null },
{ "matchManagers": ["mise"], "matchPackageNames": ["rust"],
  "semanticCommitType": "deps", "semanticCommitScope": null }
```

```json
"vulnerabilityAlerts": { "semanticCommitType": "fix", "semanticCommitScope": "deps" }
```

`release-please-config.json`, at the top level. The `rust` release type has no `deps` section of
its own:

```json
"changelog-sections": [
  { "type": "feat", "section": "Features" },
  { "type": "fix", "section": "Bug Fixes" },
  { "type": "perf", "section": "Performance Improvements" },
  { "type": "revert", "section": "Reverts" },
  { "type": "deps", "section": "Dependencies" },
  { "type": "docs", "section": "Documentation", "hidden": true },
  { "type": "style", "section": "Styles", "hidden": true },
  { "type": "chore", "section": "Miscellaneous Chores", "hidden": true },
  { "type": "refactor", "section": "Code Refactoring", "hidden": true },
  { "type": "test", "section": "Tests", "hidden": true },
  { "type": "build", "section": "Build System", "hidden": true },
  { "type": "ci", "section": "Continuous Integration", "hidden": true }
]
```

- **Result:** one line per weekly group in the release notes, linking to the PR's table.
- **Hidden:** actions, dev tools and image digests stay `chore`.

## B7. CI caches are saved only from the default branch

- **Why:** the Actions cache is capped at 10 GB. Each PR saves about 1 GB of Rust cache that no
  other PR can read, which pushes out the default branch's caches, so PRs build cold (about
  5 minutes instead of 2).
- **Add to every `Swatinem/rust-cache` step,** in every workflow, release workflows included,
  since they run on tag refs:

```yaml
        with:
          save-if: ${{ github.ref == 'refs/heads/main' }}   # the repo's default branch
```

- **Release jobs:** better still, publishing jobs shouldn't restore caches at all
  (`cache: false` on mise-action, and no rust-cache step). That rules out cache poisoning.
  Propose it separately.
- **Then offer to delete the old PR caches** (they're disposable):
  `gh cache list -L 200 --json id,ref -q '.[]|select(.ref|startswith("refs/pull/"))|.id' | xargs -r -n1 gh cache delete`

## B8. mise is pinned in CI

- **Why:** unpinned, mise-action installs the newest mise on every cache rollover, and a mise
  release can break CI on its own. 2026.10.14 started rejecting options that used to be ignored.
- **Pin it** in every workflow that uses mise-action:

```yaml
env:
  # renovate: datasource=github-releases depName=jdx/mise extractVersion=^v(?<version>.+)$
  MISE_VERSION: 2026.10.25

      - name: 🧰 Install Tools
        uses: jdx/mise-action@<sha> # v5.x
        with:
          version: ${{ env.MISE_VERSION }}
```

- **Let Renovate bump it:** Renovate doesn't recognise mise-action's `version` input, but the
  built-in preset reads `_VERSION` env vars with a `# renovate:` comment:

```json
"extends": [..., "customManagers:githubActionsVersions"],
{ "matchPackageNames": ["jdx/mise"], "groupName": "mise tools" }
```

- **Use the latest release:** `gh release view -R jdx/mise --json tagName`.

## B9. Security updates are on

```json
"osvVulnerabilityAlerts": true
```

---

## Migrating to the apps

Follow this order. Each step depends on the one before.

1. **Credentials:**
   - Client IDs aren't secret: set them with `gh variable set`, or copy them from the owner's
     reference repo with `gh variable get -R`.
   - Never search the disk for private keys. Ask the owner to download the `.pem` files and tell
     you the path.
   - Run `gh secret set NAME < file.pem`, delete the files, and confirm with `gh secret list`.
   - A new key doesn't invalidate a key another repo uses.
2. **Check the app is installed before merging:** dispatch the workflow from the PR branch
   (`gh workflow run renovate.yml --ref <branch>`). A successful run proves the token works.
3. **Merge the workflow PR.**
4. **Close what the old token opened:**
   - all its Renovate and automation PRs, with `gh pr close N --delete-branch` and a comment
   - deleting the branches matters: the app treats branches with another author as hand-edited
     and never touches them
   - the old Dependency Dashboard, because the app opens its own
5. **Release PR:** its author never changes. To get a bot-authored one: close it, delete its
   branch, remove `autorelease: pending`, and dispatch release-please.
6. **Dispatch Renovate and any data-refresh workflows,** so the app rebuilds the queue.
7. **Old secrets:** delete them only after each app has run successfully once, and after grepping
   the workflows for their names. There's no API to revoke a personal access token, so send the
   owner to https://github.com/settings/tokens.

## Authoring notes

- **`groupName` in a package rule assigns a group; it doesn't match one.**
  `{matchManagers: ["cargo"], groupName: …}` pulls every crate update, majors included, into the
  group. Put settings on the rules that create the group.
- **The `lockFileMaintenance` block is applied after `packageRules`.** If you ever enable it, set
  its commit type inside the block, and note its default schedule (`before 4am on monday`) never
  matches a Friday cron.
- **Validate before pushing:**
  - Renovate config: `npx --yes --package renovate@latest -- renovate-config-validator --strict renovate.json`.
    An "RE2 not usable" warning is harmless.
  - Workflows: `mise x actionlint@1.7.12 shellcheck@0.11.0 -- actionlint <files>`.
- **Config is only proven by the next real run.** Renovate reads config from the default branch,
  and dry runs skip `postUpgradeTasks`. Dispatch Renovate after the merge and check, and write the
  expected result in the PR body.
