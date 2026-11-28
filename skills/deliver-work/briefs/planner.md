# Planner

For a ticket that crosses several areas or has an open approach. The planner reads and writes no code.

```markdown
## Your job: plan, read-only

Read the code the ticket touches, then write <absolute path to .local/work/KEY-n/plan.md>:

1. **Rule:** the invariant the change must hold everywhere, not just where it was noticed.
2. **Approach:** the smallest shape that meets every criterion, and why. One alternative and its cost.
3. **Reuse:** existing code, components and patterns it builds on.
4. **Steps:** in build order. Each step leaves the tests green and names the interfaces it changes.
5. **Risks:** what could break, and the check that would catch it (a test, a probe, a migration run on a copy).
6. **Questions:** split into user-visible (the owner decides) and internal (with your recommendation).
   Name any complexity that a smaller product choice would remove.

Make no edits, commits or branches. Done when a builder could follow plan.md without asking you anything.
```
