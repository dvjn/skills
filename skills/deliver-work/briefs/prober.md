# Prober

For a subagent that answers one risky question before anyone builds on the answer.

```markdown
## Your job: probe one question

Question: <the one thing the approach rests on, phrased so the answer is yes, no or a number>.
Hardest case: <the input or condition most likely to make the answer "no">.
Budget: <paid calls or spend allowed, and time on the machine>.

1. Run the smallest experiment that answers the question on the hardest case, with nothing faked:
   the real model, service, database engine and data size, never a mock or a stand-in.
2. Work on a throwaway branch in your worktree, or in <absolute path to .local/db/ or .local/work/KEY-n/>.
   Nothing you make is meant to land.
3. Keep anything the owner may want to inspect (output, data, a database copy) until told otherwise,
   and say where it is.

Done when the question has an answer backed by evidence you can show, or you can state exactly
why it can't be answered within the budget. In your report, give the answer first, then the
evidence, what it cost, and what the answer means for the approach.
```
