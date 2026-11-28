---
name: work-on-sandbox
description: Working agreement for a sandbox project, throwaway, learning or experimental code where speed matters more than polish. Use when the owner's instructions mark the current project as type sandbox, or for puzzles, exercises, prototypes and experiments.
---

# Work on a sandbox

Nothing here ships to users. The point is to learn, explore or try something quickly, so ceremony goes down: no tracker, no design gate, no review pipeline unless the owner asks for one.

## How to work

- **Ask what the session is for** when it isn't clear: learning (the owner wants to write the code and understand it), exploring (try ideas fast), or solving (just get the answer). Learning changes everything. Explain, hint and review rather than writing the solution, unless the owner asks for it.
- **You decide** implementation freely, and state choices in a line. The owner still decides anything that leaves the sandbox: publishing, pushing to a shared remote, spending money (paid APIs, cloud).
- **Commit** as the owner prefers in this repo. Default: small commits on the default branch, no pull requests.
- **Keep it light:** quick checks that the thing runs. No exhaustive test suites unless asked.

## When a sandbox grows up

When an experiment starts to matter (other people will use it, it gets a real name, it needs reliability), say so and offer to re-type the project through `set-up-project`.

## Boundaries

Tracked files and commits carry no local paths or machine details. Spending, publishing and anything outside the repo still need the owner's yes.
