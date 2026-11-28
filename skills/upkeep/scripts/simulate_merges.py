#!/usr/bin/env python3
"""Simulate squash-merging PRs one by one, in order, without touching any remote.

Usage: simulate_merges.py [--repo-dir PATH] [--remote origin] [--base main]
                          [--integration-branch NAME] PR [PR ...]

For each PR in the given order, three-way merges its head onto the result of
all previous merges (what GitHub's squash merge does) using `git merge-tree`.
Reports, per PR, whether it applies cleanly and which files conflict. A PR that
conflicts is skipped, so later PRs are still evaluated against a realistic tree.

With --integration-branch, writes a local branch whose history is one commit
per cleanly-applied PR (titled after the PR, with "Closes #N"), so you can run
the project's full checks against the combined result, or push it as a single
combined upkeep PR.

Only local refs are written (refs/upkeep/pr/* and the optional branch).
"""
import argparse
import json
import subprocess
import sys


def git(*args, cwd, check=True):
    r = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
    if check and r.returncode != 0:
        sys.exit(f"git {' '.join(args)} failed:\n{r.stderr}")
    return r


def pr_title(n, cwd):
    r = subprocess.run(["gh", "pr", "view", str(n), "--json", "title", "--jq", ".title"],
                       cwd=cwd, capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("prs", nargs="+", type=int)
    ap.add_argument("--repo-dir", default=".")
    ap.add_argument("--remote", default="origin")
    ap.add_argument("--base", default="main")
    ap.add_argument("--integration-branch")
    a = ap.parse_args()
    d = a.repo_dir

    specs = [f"+refs/heads/{a.base}:refs/upkeep/base"] + [f"+refs/pull/{n}/head:refs/upkeep/pr/{n}" for n in a.prs]
    git("fetch", "--quiet", a.remote, *specs, cwd=d)

    cur = git("rev-parse", "refs/upkeep/base", cwd=d).stdout.strip()
    results = []
    for n in a.prs:
        head = f"refs/upkeep/pr/{n}"
        r = git("merge-tree", "--write-tree", "--name-only", "--no-messages", cur, head, cwd=d, check=False)
        lines = r.stdout.strip().splitlines()
        if r.returncode == 0:
            tree = lines[0]
            title = pr_title(n, d) or f"squash #{n}"
            # "Closes #n" lets a combined upkeep PR close the originals when it lands
            msg = f"{title} (#{n})\n\nCloses #{n}"
            cur = git("commit-tree", tree, "-p", cur, "-m", msg, cwd=d).stdout.strip()
            results.append({"pr": n, "applies": True})
        elif r.returncode == 1:
            results.append({"pr": n, "applies": False, "conflicts": lines[1:]})
        else:
            sys.exit(f"merge-tree failed for #{n}:\n{r.stderr}")

    out = {"base": a.base, "order": a.prs, "results": results,
           "clean": all(x["applies"] for x in results), "final_commit": cur}
    if a.integration_branch:
        git("branch", "--force", a.integration_branch, cur, cwd=d)
        out["integration_branch"] = a.integration_branch
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
