# Builder

For the subagent that writes the change in its own worktree. For a changes-requested round, fill in the owner's notes.

```markdown
## Your job: build

<Plan: absolute path to plan.md, or "none, the ticket is small".>
<Owner's notes to answer, word for word with their numbers, from the last review, or drop this line.>

1. **Test the rule first.** Write a test that fails on every current breach of: <the rule the change must hold>.
   Then make it pass by fixing every breach, not just the one that was reported.
2. **Build only what was asked.** No extra features, settings, guards, hooks or abstractions the criteria
   don't need. Reuse what exists before you write something new.
3. **Built right.** Correct, fast at real sizes (the number of queries doesn't grow with the number of items),
   and fitting the existing architecture. Test database code on the production database engine.
4. **No broken windows.** Fix cheap, obvious defects in code you touch (a wrong name, a stale comment,
   a missing check) in the same change, and list each one in your report. Report larger or
   out-of-area defects instead of fixing them.
5. **Placeholders** for user-facing gaps the brief doesn't settle (copy, names, icons). Mark them visibly,
   and list them as user-visible assumptions.
6. **Check your own diff** before reporting. Is everything here something the ticket asked for?
   Does it reuse what exists? Is any criterion unmet?
7. Run <full check command> and commit. Done when every criterion is met by code and tests, and the checks are green.

In your report, also give the branch and its commits, what users will see, any schema change, and
an answer per owner note, by number: what changed, or why nothing did.

If review findings come back, fix them, rerun the tests that cover the changed code, append a fix
section to your full account, and reply in the same short shape.
```
