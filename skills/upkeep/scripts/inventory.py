#!/usr/bin/env python3
"""Snapshot the maintenance state of a GitHub repo as JSON.

Usage: inventory.py [--repo OWNER/NAME] [--repo-dir PATH]

Collects every open PR (classified as renovate / release-please / automation /
other), its CI state, mergeability, changed files and, for Renovate PRs, the
parsed update table. Also reports the latest CI result per workflow on the
default branch, the Dependency Dashboard issue, and groups of PRs that touch
the same files (likely merge conflicts).
"""
import argparse
import json
import pathlib
import re
import subprocess
import sys
from collections import defaultdict
from datetime import datetime, timezone

FAIL = {"FAILURE", "TIMED_OUT", "CANCELLED", "ACTION_REQUIRED", "STARTUP_FAILURE", "ERROR"}
LOCKFILES = {
    "Cargo.lock", "go.sum", "package-lock.json", "pnpm-lock.yaml", "yarn.lock",
    "bun.lock", "bun.lockb", "uv.lock", "poetry.lock", "Gemfile.lock", "mise.lock",
    "flake.lock", "composer.lock",
}


def gh(*args):
    out = subprocess.run(["gh", *args], capture_output=True, text=True)
    if out.returncode != 0:
        sys.exit(f"gh {' '.join(args)} failed:\n{out.stderr}")
    return out.stdout


def summarize_checks(rollup):
    failing, pending, passing = [], [], 0
    for c in rollup or []:
        name = c.get("name") or c.get("context") or "?"
        if c.get("workflowName"):
            name = f"{c['workflowName']} / {name}"
        status = c.get("status")
        result = c.get("conclusion") or c.get("state")
        if status and status != "COMPLETED" or result in ("PENDING", "EXPECTED", "QUEUED", "IN_PROGRESS"):
            pending.append(name)
        elif result in FAIL:
            failing.append({"name": name, "url": c.get("detailsUrl") or c.get("targetUrl")})
        elif result in ("SUCCESS", "NEUTRAL", "SKIPPED"):
            passing += 1
    state = "failing" if failing else "pending" if pending else "passing" if passing else "none"
    return {"state": state, "failing": failing, "pending": pending, "passed_count": passing}


def strip_md(cell):
    cell = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", cell)
    return re.sub(r"[`*]", "", cell).strip()


def parse_renovate_table(body):
    """Return rows of Renovate's 'This PR contains the following updates' table."""
    lines = (body or "").splitlines()
    for i, line in enumerate(lines):
        if line.startswith("| Package") or line.startswith("| Update") or line.startswith("| Datasource"):
            header = [strip_md(h) for h in line.strip("|").split("|")]
            rows = []
            for row in lines[i + 2:]:
                if not row.startswith("|"):
                    break
                cells = [strip_md(c) for c in row.strip("|").split("|")]
                # package names often carry "(source, changelog)" link suffixes
                rec = dict(zip(header, cells))
                if "Package" in rec:
                    rec["Package"] = re.sub(r"\s*\(.*\)$", "", rec["Package"]).strip()
                rows.append(rec)
            return rows
    return []


def workflow_branch_refs(repo_dir):
    """Map branch-name-ish strings mentioned in workflows -> workflow file."""
    refs = {}
    wf_dir = pathlib.Path(repo_dir) / ".github" / "workflows"
    if not wf_dir.is_dir():
        return refs
    for f in wf_dir.glob("*.y*ml"):
        text = f.read_text(errors="replace")
        if re.search(r"gh pr create|create-pull-request|pulls\.create", text):
            refs[f.name] = text
    return refs


def classify(pr, wf_refs):
    branch = pr["headRefName"]
    author = (pr.get("author") or {}).get("login", "")
    if branch.startswith("renovate/"):
        return "renovate", None
    if branch.startswith("release-please--"):
        return "release-please", None
    for name, text in wf_refs.items():
        if branch in text:
            return "automation", name
    if pr.get("author", {}).get("is_bot") or author.startswith("app/") or branch.startswith(("automation/", "bot/", "auto/")):
        return "automation", None
    return "other", None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", help="OWNER/NAME (default: repo of --repo-dir)")
    ap.add_argument("--repo-dir", default=".", help="local checkout, used to find PR-creating workflows")
    args = ap.parse_args()

    repo = args.repo or json.loads(
        subprocess.run(["gh", "repo", "view", "--json", "nameWithOwner"], cwd=args.repo_dir,
                       capture_output=True, text=True, check=True).stdout)["nameWithOwner"]
    meta = json.loads(gh("repo", "view", repo, "--json", "defaultBranchRef,squashMergeAllowed,deleteBranchOnMerge"))
    default = meta["defaultBranchRef"]["name"]

    fields = "number,title,url,headRefName,headRefOid,baseRefName,author,isDraft,mergeable,mergeStateStatus,statusCheckRollup,files,body,labels,createdAt,updatedAt"
    prs = json.loads(gh("pr", "list", "-R", repo, "--state", "open", "--limit", "200", "--json", fields))
    wf_refs = workflow_branch_refs(args.repo_dir)

    out_prs = []
    by_file = defaultdict(list)
    for pr in sorted(prs, key=lambda p: p["number"]):
        kind, source_wf = classify(pr, wf_refs)
        files = [f["path"] for f in pr.get("files") or []]
        body = pr.get("body") or ""
        entry = {
            "number": pr["number"],
            "kind": kind,
            "title": pr["title"],
            "url": pr["url"],
            "branch": pr["headRefName"],
            "head_sha": pr["headRefOid"],
            "author": (pr.get("author") or {}).get("login"),
            "draft": pr["isDraft"],
            "mergeable": pr["mergeable"],
            "merge_state": pr["mergeStateStatus"],
            "checks": summarize_checks(pr.get("statusCheckRollup")),
            "files": files,
            "labels": [l["name"] for l in pr.get("labels") or []],
            "updated_at": pr["updatedAt"],
        }
        if kind == "renovate":
            entry["updates"] = parse_renovate_table(body)
            entry["renovate_rebase_checkbox"] = "<!-- rebase-check -->" in body
            entry["renovate_edited"] = "Renovate will not automatically rebase" in body or "edited/blocked" in body.lower()
        if source_wf:
            entry["created_by_workflow"] = source_wf
        out_prs.append(entry)
        for f in files:
            by_file[f].append(pr["number"])

    overlaps = [
        {"file": f, "prs": nums, "lockfile": pathlib.PurePath(f).name in LOCKFILES}
        for f, nums in sorted(by_file.items()) if len(nums) > 1
    ]

    runs = json.loads(gh("run", "list", "-R", repo, "--branch", default, "--limit", "100",
                         "--json", "workflowName,conclusion,status,createdAt,url,event"))
    latest = {}
    now = datetime.now(timezone.utc)
    for r in runs:
        if r["workflowName"] not in latest:
            created = datetime.fromisoformat(r["createdAt"].replace("Z", "+00:00"))
            r["age_days"] = round((now - created).total_seconds() / 86400, 1)
            latest[r["workflowName"]] = r
    # A push-triggered workflow that hasn't run on the default branch for a week says
    # nothing about today's state: new advisories, tool releases and expired caches since
    # then are invisible. Treat its green as stale and reproduce locally instead.
    stale = [r["workflowName"] for r in latest.values() if r["event"] == "push" and r["age_days"] > 7]

    dash = json.loads(gh("issue", "list", "-R", repo, "--state", "open", "--search", "Dependency Dashboard in:title",
                         "--json", "number,title,url"))

    print(json.dumps({
        "repo": repo,
        "default_branch": default,
        "squash_merge_allowed": meta["squashMergeAllowed"],
        "delete_branch_on_merge": meta["deleteBranchOnMerge"],
        "default_branch_ci": list(latest.values()),
        "stale_default_branch_ci": stale,
        "dependency_dashboard": dash[0] if dash else None,
        "prs": out_prs,
        "file_overlaps": overlaps,
        "pr_creating_workflows": sorted(wf_refs),
    }, indent=2))


if __name__ == "__main__":
    main()
