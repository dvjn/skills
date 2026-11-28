# Owner-facing templates

Fill every `<slot>` and drop a line that would stay empty. Write in product terms: what users see and do.

## Review request

Sent to the owner in chat when built work is ready for them. The owner reads a brief, not a draft:
they should be able to decide from this alone and open the link only to try it.

```markdown
**<Ticket title> (<KEY-n>) is ready for you.**

What it does: <one or two lines, as users meet it>.
Proved: <reviewed by a fresh reviewer: what it found and what was fixed>; <tests run, and their result>;
<QA: pass or fail per criterion>; <known gaps>.
Try it: <one link, into the review environment>
<Answers to your notes: 1. <what changed>; 2. ..., on a changes-requested round>

<One question>? I recommend <option>, because <reason>.
A yes unlocks: <what happens next, e.g. "I merge it and start the next scope">.
```

A **cut** (dropping, deferring or narrowing anything the owner can see) is its own request:

```markdown
**Cut <what> from <ticket title> (<KEY-n>)?**

What stops working: <what users lose, concretely>.
Why: <the cost of keeping it>.
I recommend <cut | keep | the smaller version>, because <reason>.
A yes unlocks: <what happens next>.
```

## Ticket notes

Short, settled and in product terms. They carry no links, branches, local paths or agent detail.

- **Ready for acceptance:** what it does, what to try, any answers to earlier notes by number, and the one question. Assign the ticket to the owner.
- **Shipped:** what users now have, in one or two lines, once the pull request is merged.

## Pull request

The words that ship. The repo is public record, so the pull request carries no ticket ids, tracker links,
local paths, local folder names or machine details.

```markdown
<title: the project's commit convention, worded for the release notes>

## What changed

<What users or callers now get, in two to five lines. Add the smallest picture that makes it clear
(a before/after, a call tree, a file tree), only when it helps.>

## How to test

1. <step>: <expected result>

## Evidence

- <test run: what it covers, and its result>
- <screenshot or output, before and after when the change is visible>
- <what was not tested, and why>
```

When the owner's notes lead to changes, update the description so it still describes the whole change.
