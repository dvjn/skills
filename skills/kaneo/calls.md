# Kaneo call sequences

The MCP calls for each move in SKILL.md. Tool names are bare; the host may prefix them. A move is done when every step is done.

## Find the project

1. The project key comes from `tracker` in the working agreement.
2. `list_workspaces`, then `list_projects` per workspace until one has that key as its `slug`: the workspace and project ids. (`get_task_by_ticket_id` with any known "KEY-n" also returns them.)
3. `list_project_columns`: the slugs `create_task` and `update_task_status` take as `status`. Read them; never assume them.
4. `whoami`: your own member. `list_workspace_members`: user ids for assignees. The owner is the member the working agreement names, else the one member who isn't you; if that's unclear, ask once.

Resolve once per session and reuse.

## Read the board

1. `list_tasks` with `limit` 100, every page (`pagination.totalPages`), and for each page every `relatedPage` (`pagination.relatedTotalPages`). Without the related pages, labels, links and column metadata are incomplete. Tasks sit under `columns[].tasks`, `plannedTasks` and `archivedTasks`.
2. `get_task_relations` on each parent you need (an epic, a bet, a milestone, cycle or cool-down task): `subtask` children and `related` members.
3. `list_tasks` with `assigneeId` = the owner gives their queue directly.
4. `search` finds a ticket by words, including in comments, when the title isn't known.

## File a ticket

1. `create_task`: `projectId`, `title` (SKILL.md, Tickets), `description`, `priority` (`urgent` only for work that must jump the queue, else `no-priority`), `status` (`planned` for Backlog, or a column slug), `userId` = whose move, if anyone's.
2. Labels, if the board mode uses them: Swap a label.
3. Links: a `subtask` from its parent, or `related` from its planning task (shape-up).

## Retitle or rewrite

`update_task` with `taskId` and `title` and/or `description`. It merges fields, so pass only what changes. Keep any footer and the sign-off checklist intact.

## Swap a label

Labels are workspace-wide. A label **definition** is a `list_workspace_labels` row with `taskId: null`; `create_label` without `taskId` makes one (one colour per group).

- Attach: `attach_label_to_task` with the definition's id. This creates a per-task row.
- Detach: `detach_label_from_task` with the per-task row's id (from the task's `labels`), not the definition's.
- Swap = detach the old per-task row, then attach the new definition.

Label changes leave no entry in the task's activity.

## Link and unlink

- `create_task_relation`: `relationType` `subtask` (source = parent), `blocks` (source = blocker) or `related` (two-way; by convention the planning task is source).
- Unlink: `get_task_relations` for the relation's id, then `delete_task_relation`.

## Split

1. File a ticket per part, each copying the original's links, its description ending with a footer line `From: KEY-n`.
2. The original either becomes one of the parts, with `Split into: KEY-x, KEY-y` added to its footer (Retitle or rewrite), or, if nothing of it is left, is archived with the comment "Split into Title (KEY-x), Title (KEY-y)".

## Fold

1. Keep the clearest ticket. Rewrite its description to cover the rest, ending with `Folds in: KEY-a, KEY-b`. It keeps one set of links (in shape-up, the earliest milestone).
2. Each other ticket: Archive, with the comment "Folded into Title (KEY-n)".

Footers sit after a `---` line at the end of the description, only the lines that apply:

```
---
From: KEY-n
Split into: KEY-x, KEY-y
Folds in: KEY-a, KEY-b
```

## Move a card

`update_task_status` with the column slug. `move_task` moves a ticket to another project; use it only when the owner asks for that. Order within a column: `update_task` with `position`.

The move's date is in `list_task_activity`. If a move left no activity entry (check after the first move in a session), record moves as comments instead.

## Archive

1. `create_task_comment`: why, in one line ("Obsolete: …", "Duplicate of Title (KEY-n)", "Dropped: …", with the owner's words for a drop they decided).
2. `update_task_status` `archived`.

Deleting is not the way to remove a ticket; the agent's member may lack the permission, and every number is used once anyway.

## Done

1. Check the work landed per `landing` (the pull request merged, or the push happened).
2. For a user-facing ticket, every sign-off line is ticked.
3. `create_task_comment` with the Shipped shape.
4. `update_task_status` to the final column; `update_task_assignee` with `userId` null.

## Assign

`update_task_assignee` with the member's `userId`, or null for nobody. Then `create_task_comment` with the shape that says what the next move is (a "Ready for …" when it goes to the owner; the DECISION or Changes requested being acted on when it comes to you).

## Comment

- `create_task_comment` with `taskId` and `content` (Markdown).
- Fix a draft: `list_task_comments` for its id, then `update_task_comment`. You can edit only your own comments.

## Tick a sign-off line

1. `get_task` for the current description.
2. `update_task` with the description, the line changed from `- [ ]` to `- [x]` (or back, when reopening). Nothing else in it changes.
3. `create_task_comment`: what was approved, with `Owner: "<their words>"` when you ticked it for them.

## Attach an image

The MCP can't upload files; use the Kaneo REST API at the base URL from `local-values`, with `Authorization: Bearer <the agent's API key>`. Never print the key. The API's OpenAPI spec (under the base URL, at `/openapi`) gives the exact request bodies.

1. `PUT /task/image-upload/{taskId}`: returns an upload URL.
2. `PUT` the image bytes to that upload URL.
3. `POST` the upload's finalize endpoint, as the spec names it: returns the image's URL.
4. Embed it as `![alt](url)`: in the description (`PUT /task/description/{taskId}`, or `update_task`), or in the comment that carries the decision. Check it renders.

Upload PNG or JPEG. SVG is served as a download and doesn't render.

## Bulk writes

Twenty or more tickets take two or three calls each and hit the rate limit.

1. Dry run: a table of every write, kept in the local workspace, confirmed with one go-ahead.
2. Write through the REST API when an API key is available, else the MCP. On HTTP 429, back off and retry; after repeated failures, stop and report what was and wasn't written.
3. Re-read the board and check it against the table.

## Gotchas

- Every created ticket takes the next number, even if deleted later.
- `list_tasks` pages at 100; descriptions over 64 KiB come back deferred.
- The REST API covers what the MCP lacks, such as creating, ordering and removing columns.
