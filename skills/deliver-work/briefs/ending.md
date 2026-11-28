# Brief ending

The end of every brief. Every role reports in this shape, so you can read any subagent's reply the same way.

```markdown
## When you finish

Write your full account to <absolute path to .local/work/KEY-n/ROLE-out.md>: what you did, what you
checked and how, files changed, and anything the next person should know. Then reply with only this,
in under 15 lines:

Status: DONE | DONE_WITH_CONCERNS | NEEDS_CONTEXT | BLOCKED
Ready to try: <where and what to click or run, and what isn't done yet>, or "n/a"
Evidence: <each command run and its result; screenshot paths; mark each claim verified or inferred>
Proposed tracker move: <e.g. "ready for the owner's acceptance">, or "none"
Assumptions:
- User-visible: <a choice users would notice that this brief didn't settle>
- Internal: <a choice only the code sees>
Full account: <path>

Statuses:
- DONE: finished, and every claim above was checked.
- DONE_WITH_CONCERNS: finished, with a doubt about correctness or scope. Name it.
- NEEDS_CONTEXT: you need information this brief lacks. Say exactly what.
- BLOCKED: you can't finish. Say what stops you, what you tried, and what would unblock it.

For NEEDS_CONTEXT and BLOCKED, put the specifics in the reply itself.
```
