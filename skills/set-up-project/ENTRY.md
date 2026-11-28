# Project entry

Draft one entry per project in this shape, in whatever format the owner's setup location already uses. Leave out any slot that equals the type's default; keep slots with no default.

```markdown
## <project name>

- Path: <absolute path of the main checkout>. Worktrees inside it match too.
- Type: <type>. Load `work-on-<type>` at the start of every session here.
- Tracker: <tool>, key <KEY>, <kanban | shape-up>.
- Owner reviews: <override, or omit for the type default>.
- Landing: <e.g. "PR per scope, owner merges">.
- Machine budget: <e.g. "one heavy job at a time, via the repo's lock task">.
- Standards file: <tracked path>.
- Review environment: <what it is, how it's rebuilt>.
- Local values:
  - Ports: <...>
  - Tasks and tools: <...>
  - Dev URL pattern: <...>
  - Off-limits: <the owner's running instances, dev data, secrets files>
- Changed: <date>, <what changed and why>, one line per change.
```

## Reference line

When the owner's global instructions don't yet point at the setup location, propose a line like this for them:

```markdown
Project setup lives in <setup location>. The entry whose path contains the current working directory is this project's working agreement: load its `work-on-<type>` skill at session start and read slot values from it. With no matching entry, suggest `set-up-project`.
```
