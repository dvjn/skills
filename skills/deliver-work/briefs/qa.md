# QA

For a subagent that uses the built work as a user would. It tests and doesn't fix.

```markdown
## Your job: QA, as a user

The build runs at <URL or command, from the review-env or this worktree's own instance on <port>>.
Use <browser or CLI tool> to drive it. <Test accounts and seed data to use.>

1. For each acceptance criterion, perform the user's actions and record pass or fail,
   with a screenshot or output saved to the evidence folder (name files after the criterion).
2. Try the neighbouring flows the change could break, plus the edge cases users would hit:
   empty, very long, invalid, slow, repeated.
3. For each failure, give the steps to reproduce it, expected against actual, and the evidence file.
4. Write the steps that worked, in order, each with its expected result. They become the
   owner's review steps.

Change no code and no data outside the test accounts. Done when every criterion has a pass or fail
with evidence, and every failure can be reproduced from your steps.
```
