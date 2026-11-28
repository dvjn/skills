#!/usr/bin/env python3
"""Classify every local and origin branch for cleanup. Git only; changes nothing.

verdict:
  keep    default branch, backup/*, tool-owned (release-please), an open PR's head,
          or checked out in a worktree (work in progress)
  delete  merged, squash-merged, or redundant (contained in a branch that is kept)
  review  has commits found nowhere else; a human decides

Usage: branches.py --repo-dir . [--inventory inventory.json] [--format json|md]
Fetch with --prune first. --inventory (from inventory.py) marks open PR heads as keep.
"""
import argparse
import json
import subprocess
import sys

KEEP_PREFIXES = ("backup/", "release-please--")


def git(repo, *args, check=True):
    out = subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True)
    if check and out.returncode:
        sys.exit(f"git {' '.join(args)} failed:\n{out.stderr}")
    return out


def is_ancestor(repo, a, b):
    return git(repo, "merge-base", "--is-ancestor", a, b, check=False).returncode == 0


def squash_merged(repo, ref, base):
    """True when the branch's whole diff already landed on base as one commit."""
    mb = git(repo, "merge-base", base, ref, check=False).stdout.strip()
    if not mb:
        return False
    tree = git(repo, "rev-parse", f"{ref}^{{tree}}").stdout.strip()
    synthetic = git(repo, "commit-tree", tree, "-p", mb, "-m", "squash probe").stdout.strip()
    return git(repo, "cherry", base, synthetic).stdout.startswith("-")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo-dir", default=".")
    ap.add_argument("--inventory", help="inventory.py output; open PR heads are kept")
    ap.add_argument("--format", choices=["json", "md"], default="md")
    args = ap.parse_args()
    repo = args.repo_dir

    head = git(repo, "symbolic-ref", "--short", "refs/remotes/origin/HEAD", check=False).stdout.strip()
    default = head.removeprefix("origin/") or "main"
    base = f"origin/{default}"

    pr_heads = {}
    if args.inventory:
        with open(args.inventory) as f:
            for pr in json.load(f)["prs"]:
                pr_heads[pr["branch"]] = pr["number"]

    in_worktree = {line.removeprefix("branch refs/heads/")
                   for line in git(repo, "worktree", "list", "--porcelain").stdout.splitlines()
                   if line.startswith("branch refs/heads/")}

    fmt = "%(refname)\t%(objectname)\t%(committerdate:short)"
    refs = []
    for line in git(repo, "for-each-ref", f"--format={fmt}", "refs/heads", "refs/remotes/origin").stdout.splitlines():
        ref, sha, date = line.split("\t")
        if ref == "refs/remotes/origin/HEAD":
            continue
        remote = ref.startswith("refs/remotes/")
        name = ref.removeprefix("refs/remotes/origin/").removeprefix("refs/heads/")
        refs.append({"name": name, "where": "origin" if remote else "local",
                     "ref": ref, "sha": sha, "date": date})

    def keep_reason(r):
        if r["name"] == default:
            return "default branch"
        if r["name"].startswith(KEEP_PREFIXES):
            return "backup" if r["name"].startswith("backup/") else "tool-owned"
        if r["name"] in pr_heads:
            return f"open PR #{pr_heads[r['name']]}"
        if r["where"] == "local" and r["name"] in in_worktree:
            return "checked out in a worktree"
        return None

    kept = [r for r in refs if keep_reason(r) and r["name"] != default]
    rows = []
    for r in refs:
        behind, ahead = git(repo, "rev-list", "--left-right", "--count", f"{base}...{r['ref']}").stdout.split()
        reason = keep_reason(r)
        if reason:
            verdict = "keep"
        elif is_ancestor(repo, r["ref"], base):
            verdict, reason = "delete", "merged"
        elif squash_merged(repo, r["ref"], base):
            verdict, reason = "delete", "squash-merged"
        else:
            container = next((k for k in kept if k["sha"] != r["sha"] and is_ancestor(repo, r["ref"], k["ref"]))
                             or (k for k in kept if k["sha"] == r["sha"]), None)
            if container:
                verdict, reason = "delete", f"contained in {container['where']}/{container['name']}"
            else:
                verdict, reason = "review", f"{ahead} commits not on {base}"
        rows.append({**{k: r[k] for k in ("name", "where", "date", "sha")},
                     "behind": int(behind), "ahead": int(ahead), "verdict": verdict, "reason": reason})

    rows.sort(key=lambda x: ({"delete": 0, "review": 1, "keep": 2}[x["verdict"]], x["name"], x["where"]))
    if args.format == "json":
        print(json.dumps({"default_branch": default, "branches": rows}, indent=2))
        return
    print("| Branch | Where | Last commit | Behind/ahead | Verdict | Why |")
    print("|---|---|---|---|---|---|")
    for x in rows:
        print(f"| {x['name']} | {x['where']} | {x['date']} | {x['behind']}/{x['ahead']} | {x['verdict']} | {x['reason']} |")


if __name__ == "__main__":
    main()
