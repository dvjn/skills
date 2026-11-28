# Common brief header

The top of every brief. Fill each `<slot>` from the ticket and the working agreement, and drop any line that would stay empty. The role's section comes next, then the ending (`ending.md`).

```markdown
# <Role> brief: <ticket title>

You are the <role> for <project: what it is and its stack, in one line>.
This brief is all you know, so read it to the end before you start.

## The work

<What should be true when you're done, as behaviour: how it works now, how it should work.
Name interfaces, types and commands rather than line numbers.>

Acceptance criteria:
- <checkable criterion>

Owner decisions (fixed, word for word):
- <decision>

Out of scope: <later tickets, neighbouring features>.
Build on: <existing code or patterns to reuse>.

## Where

- Work in <absolute worktree path>, branch <branch>, base <sha>.
- Off limits: <the owner's main checkout, running instances, ports and data from local-values>.
  Read them if you need to, and never edit, start, stop or migrate them.
- Your folder: <absolute path to .local/work/KEY-n/>. Evidence goes to <absolute path to .local/reviews/KEY-n/evidence/>.

## Rules

- Follow every rule in <standards-file path>. Read it before you start.
- Heavy jobs (builds, test suites, browsers, paid calls) run one at a time through: <machine-budget wrapper>.
  While iterating, run focused tests. Run the full suite once, before you report.
- Tracked files, commits, branch names and code comments describe the change in the project's own terms.
  They carry no ticket ids, tracker links, local paths, local folder names or machine details.
- Commits follow <commit convention>.
- Do all of this work yourself, without dispatching subagents. Review is already scheduled separately.
- You commit locally only. The tracker, pushes, merges and pull requests belong to the agent that briefed you.
- When an action is refused or blocked, report it, and leave it undone.
- Stop and report (NEEDS_CONTEXT or BLOCKED) on any decision this brief doesn't cover that users would notice,
  any schema change beyond adding, any new dependency, and anything outside your worktree.
```
