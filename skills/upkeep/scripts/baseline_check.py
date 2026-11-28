#!/usr/bin/env python3
"""Check a repo against the maintenance baseline (references/baseline.md).

Usage: baseline_check.py [--repo-dir PATH] [--repo OWNER/NAME] [--suggest-cron CRON]

Reads the local checkout (pull the default branch first) plus the repo's
squash-merge setting, and prints JSON: one entry per baseline item with status
ok / missing / n/a / unknown and a short detail. Read-only; changes nothing.

--suggest-cron (default: $UPKEEP_RENOVATE_CRON) is the weekly Renovate cron, in UTC,
named in a B3 gap; without it the gap just asks for a weekly cron.
"""
import argparse
import os
import json
import pathlib
import re
import subprocess

RENOVATE_CONFIGS = ["renovate.json", ".github/renovate.json", ".renovaterc.json", ".renovaterc",
                    "renovate.json5", ".github/renovate.json5"]


def gh(*args, cwd="."):
    r = subprocess.run(["gh", *args], cwd=cwd, capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else None


def load_json(path):
    text = path.read_text()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        # tolerate json5-style line comments and trailing commas
        text = re.sub(r"^\s*//.*$", "", text, flags=re.M)
        text = re.sub(r",(\s*[}\]])", r"\1", text)
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            return None


def step_blocks(text, action):
    """Yield the text of each workflow step that uses `action` (up to the next step)."""
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if f"uses: {action}@" in line:
            block = [line]
            for nxt in lines[i + 1:]:
                if re.match(r"\s*- (name|uses|run|id):", nxt):
                    break
                block.append(nxt)
            yield "\n".join(block)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo-dir", default=".")
    ap.add_argument("--repo")
    ap.add_argument("--suggest-cron", default=os.environ.get("UPKEEP_RENOVATE_CRON"),
                    help="weekly Renovate cron (UTC) to suggest for B3")
    a = ap.parse_args()
    root = pathlib.Path(a.repo_dir)
    repo = a.repo or gh("repo", "view", "--json", "nameWithOwner", "-q", ".nameWithOwner", cwd=root)

    wfs = {f.name: f.read_text(errors="replace")
           for d in [root / ".github" / "workflows"] if d.is_dir() for f in sorted(d.glob("*.y*ml"))}
    rcfg_path = next((root / p for p in RENOVATE_CONFIGS if (root / p).is_file()), None)
    rcfg = load_json(rcfg_path) if rcfg_path else None
    rules = (rcfg or {}).get("packageRules", [])
    rp_path = root / "release-please-config.json"
    rp = load_json(rp_path) if rp_path.is_file() else None
    is_cargo = (root / "Cargo.toml").is_file()
    renovate_wf = next((n for n, t in wfs.items() if "renovatebot/github-action@" in t), None)

    checks = []

    def add(cid, title, status, detail=""):
        checks.append({"id": cid, "title": title, "status": status, "detail": detail})

    def need_rcfg(cid, title):
        if rcfg_path is None:
            add(cid, title, "n/a", "no Renovate config")
            return False
        if rcfg is None:
            add(cid, title, "unknown", f"could not parse {rcfg_path.name}")
            return False
        return True

    # B1 squash title
    title = gh("api", f"repos/{repo}", "--jq", ".squash_merge_commit_title") if repo else None
    if title is None:
        add("B1", "squash merges use the PR title", "unknown", "could not read repo settings")
    else:
        add("B1", "squash merges use the PR title", "ok" if title == "PR_TITLE" else "missing",
            f"squash_merge_commit_title={title}")

    # B2 apps instead of personal tokens
    bad = []
    for name, text in wfs.items():
        opens_prs = re.search(r"renovatebot/github-action@|release-please-action@|gh pr create|create-pull-request@", text)
        if not opens_prs:
            continue
        pats = sorted(set(re.findall(r"secrets\.(\w*TOKEN\w*)", text)) - {"GITHUB_TOKEN"})
        if "create-github-app-token@" not in text or pats:
            bad.append(f"{name}: " + (f"uses {', '.join(pats)}" if pats else "no app token"))
    add("B2", "automation runs as GitHub Apps", "missing" if bad else "ok", "; ".join(bad))

    # B3 weekly cron, no Renovate-side schedule
    if renovate_wf is None:
        add("B3", "Renovate runs weekly from the workflow cron", "n/a", "no Renovate workflow")
    else:
        crons = re.findall(r"cron:\s*[\"']([^\"']+)[\"']", wfs[renovate_wf])
        weekly = bool(crons) and all(c.split()[4] != "*" for c in crons if len(c.split()) == 5)
        sched = rcfg.get("schedule") if rcfg else None
        ok = weekly and not sched
        detail = f"cron={crons or 'none'}" + (f"; renovate.json schedule={sched}" if sched else "")
        add("B3", "Renovate runs weekly from the workflow cron", "ok" if ok else "missing",
            detail + ("" if ok else f"; suggest cron \"{a.suggest_cron}\"" if a.suggest_cron else "; suggest a weekly cron"))

    # B4 grouping
    if need_rcfg("B4", "updates are grouped"):
        groups = sorted({r["groupName"] for r in rules if r.get("groupName")})
        add("B4", "updates are grouped", "ok" if groups else "missing", ", ".join(groups) or "no groupName rules")

    # B5 indirect deps refresh in the crates group
    if not is_cargo:
        add("B5", "indirect crates refresh in the crates group", "n/a", "not a Cargo project")
    elif need_rcfg("B5", "indirect crates refresh in the crates group"):
        cargo_groups = [r for r in rules if r.get("groupName") and "cargo" in r.get("matchManagers", [])]
        with_task = [r for r in cargo_groups
                     if any("cargo update" in c for c in (r.get("postUpgradeTasks") or {}).get("commands", []))]
        lfm = (rcfg.get("lockFileMaintenance") or {}).get("enabled", False)
        allowed = renovate_wf and "RENOVATE_ALLOWED_COMMANDS" in wfs[renovate_wf] and "cargo update" in wfs[renovate_wf]
        problems = []
        if not cargo_groups:
            problems.append("no cargo group")
        elif len(with_task) < len(cargo_groups):
            problems.append(f"{len(cargo_groups) - len(with_task)} cargo group rule(s) without cargo update task")
        if lfm:
            problems.append("lockFileMaintenance enabled (duplicates the crates group)")
        if not allowed:
            problems.append("workflow does not allow cargo update via RENOVATE_ALLOWED_COMMANDS")
        add("B5", "indirect crates refresh in the crates group", "missing" if problems else "ok", "; ".join(problems))

    # B6 release-note commit types
    if need_rcfg("B6", "dependency updates appear in release notes"):
        problems = []
        if not any(r.get("semanticCommitType") == "deps" for r in rules):
            problems.append("no packageRule with semanticCommitType deps")
        if (rcfg.get("vulnerabilityAlerts") or {}).get("semanticCommitType") != "fix":
            problems.append("vulnerabilityAlerts not fix(deps)")
        if rp is not None:
            secs = rp.get("changelog-sections") or []
            if not any(s.get("type") == "deps" and not s.get("hidden") for s in secs):
                problems.append("release-please-config has no visible deps section")
        add("B6", "dependency updates appear in release notes", "missing" if problems else "ok", "; ".join(problems))

    # B7 CI caches saved only from the default branch
    unsaved = [n for n, t in wfs.items() for b in step_blocks(t, "Swatinem/rust-cache") if "save-if" not in b]
    has_cache = any("Swatinem/rust-cache@" in t for t in wfs.values())
    add("B7", "CI caches are saved only from the default branch",
        "n/a" if not has_cache else ("missing" if unsaved else "ok"),
        f"rust-cache without save-if in: {', '.join(sorted(set(unsaved)))}" if unsaved else "")

    # B8 mise pinned in CI and updated by Renovate
    unpinned = [n for n, t in wfs.items() for b in step_blocks(t, "jdx/mise-action") if "version:" not in b]
    uses_mise = any("jdx/mise-action@" in t for t in wfs.values())
    if not uses_mise:
        add("B8", "mise is pinned in CI", "n/a", "no mise-action")
    else:
        problems = []
        if unpinned:
            problems.append(f"mise-action without version in: {', '.join(sorted(set(unpinned)))}")
        if rcfg is not None and "customManagers:githubActionsVersions" not in rcfg.get("extends", []):
            problems.append("renovate.json does not extend customManagers:githubActionsVersions")
        add("B8", "mise is pinned in CI", "missing" if problems else "ok", "; ".join(problems))

    # B9 security alerts
    if need_rcfg("B9", "OSV security alerts on"):
        add("B9", "OSV security alerts on", "ok" if rcfg.get("osvVulnerabilityAlerts") else "missing")

    missing = [c["id"] for c in checks if c["status"] == "missing"]
    print(json.dumps({"repo": repo, "missing": missing, "checks": checks}, indent=2))


if __name__ == "__main__":
    main()
