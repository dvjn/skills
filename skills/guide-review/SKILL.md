---
name: guide-review
description: Guide the owner through reviewing a ticket's built work, one step at a time, starting from the ticket id alone, and record the outcome. Use when the owner asks to review or accept a ticket, or when writing a ticket's review.md for a later review.
---

# Guide a review

The owner reviews built work when they have time, often in a fresh session that knows nothing but a ticket id. Everything you need is in two places: the ticket (the owner's context) and `.local/reviews/<KEY-n>/` (the agent's preparation). Your job is to make the review fast for the owner: one step at a time, their notes captured as they make them, and the outcome recorded where the next session will find it.

Values come from the working agreement: `tracker`, `review-env`, `landing`. The tracker's skill (`kaneo`, with `shape-up` on a Shape Up board) does the ticket reads and writes.

## Steps

### 1. Read the ticket

Read the description, the checklist, the latest "Ready for acceptance" note, and any earlier "Changes requested" note.

Done when you can say in one line what's offered for acceptance, and which of the owner's earlier notes it claims to answer.

### 2. Open the review

Read `.local/reviews/<KEY-n>/review.md` and `notes.md`, if it exists. When review.md is missing, or describes an older round than the ticket's latest note, tell the owner the review isn't prepared and offer to prepare it through `deliver-work`. Don't improvise a review from the diff.

Done when review.md matches the ticket's latest "Ready for acceptance" round.

### 3. Check the environment

Compare review.md's **Environment** section with the running `review-env` (its `.local/review-env/state.md`, plus a live check): the branch and head commit are included, the data is in the stated state, and the URL responds. When they differ, rebuild per `review-env`, and ask first if the owner may be using it right now.

Done when the URL loads the build that review.md describes.

### 4. Walk the owner through it

Give one step at a time: the action, where to do it, and the expected result. Wait for the owner's reaction before the next step.

- Write each note to `notes.md` the moment the owner makes it, numbered and in their words (format below). Read the note back only if it's ambiguous.
- Answer questions from review.md and the evidence folder. When you can't answer, write the question down as a note.
- Capture the owner's notes rather than defending the work. Fixing comes later, in the next build.
- For design work, comments the owner left on the design artifact count as notes. Copy each one into `notes.md` with its source.
- On a changes-requested round, go through the earlier notes first: show how each was answered, and ask whether it's settled.

Done when every step has been shown and every earlier note is marked settled or still open.

### 5. Record the outcome

Ask one question: accept, or request changes. Recommend "request changes" if any note is still open, and "accept" otherwise.

- **Accepted:** tick the acceptance line on the ticket's checklist and post the settled note ("Accepted", plus anything the owner chose to defer, in product terms). Ask the owner to approve the pull request (its link is in review.md). Then set the assignee to whoever moves next per `landing`: the owner if they merge, otherwise the agent.
- **Changes requested:** post a "Changes requested" note on the ticket that lists the open notes, numbered as in `notes.md`, in product terms. Untick the acceptance line if it was ticked, and assign the ticket to the agent. The next build answers each note by number.

A note that asks for new scope goes to the owner as its own question (file it as a ticket, or fold it in). It doesn't hold up this outcome.

Done when the ticket shows the outcome, its checklist matches, and its assignee is whoever moves next.

## review.md

`deliver-work` writes this file when it asks for the review. Since it lives in the local workspace, it may hold links, branches and commits. It contains:

```markdown
# Review: <ticket title> (<KEY-n>), round <n>

## What to try
<What changed for users, in two or three lines. What isn't done yet.>

## Answers to earlier notes
1. <the note, short>: <what changed, or why nothing did>

## Steps
1. <action, and where>. Expect: <what the owner should see>.

## Evidence
- Review: <who reviewed, what it found, what was fixed>
- Tests: <command or suite, and its result>
- QA: <pass or fail per criterion>, files in evidence/
- Known gaps: <what wasn't tested or built>

## Environment
- URL: <where to open it>
- Includes: <branches, head commits and the pull request link>
- Data: <seeded, a copy of dev data, accounts to log in with>
- Started: <how, and when it was last rebuilt>
```

Drop "Answers to earlier notes" in round 1. A step gives one action and one result. Steps the QA subagent proved come first.

## notes.md

One numbered list per ticket, kept across rounds. Numbers never change and are never reused:

```markdown
1. [open] <the owner's note, in their words> (step 3)
2. [settled] <note> (design comment). Round 2: <what changed>
```

A note is settled only when the owner says so.
