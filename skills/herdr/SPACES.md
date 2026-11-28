# Dormant spaces

A dormant space is a saved or planned space: its tabs, split tree, sizes and what each terminal runs (a command, a Claude session). Specs live in each machine's herdr-core as the document `herdr-dormant`, so every screen connected to that machine sees the same ones. The owner sees them in the Spaces list as hollow tiles; what you save or `put` shows up there within 30 seconds.

You work them with `hspace`, which comes with the Herdr app's dormant-spaces mod. If `command -v hspace` finds nothing, tell the owner dormant spaces aren't set up on this machine and stop. `hspace --help` is the full reference.

```sh
hspace here                          # {machine, space, space_name, tab, tab_name, pane, terminal}
hspace ls                            # dormant spaces on every reachable machine
hspace save [SPACE] [--note "..."]   # snapshot, keep running (default: your space)
hspace sleep SPACE                   # snapshot, then close it
hspace wake NAME [--on M]            # build it in the background; --show switches to it
hspace show NAME | ... | hspace put -   # edit a spec
hspace rm NAME                       # delete a spec
```

## Saving and sleeping

- `sleep` on your own space ends you with it: `save` yours, and sleep only other spaces.
- Every open space autosaves (the Spaces list re-saves it on change). Closing a space normally deletes its copy; sleeping keeps it.
- After setting up a space worth returning to, tidy its spec. `show` it, then for each terminal: replace the captured `run` (raw argv like `node .../vite`) with the command the owner would type (`npm run dev`), and set `"start": false` on anything that should wait for Enter. `put` it back. Later saves keep those written commands.
- Captured `run` lines are argv as the process saw it, secrets included: read them before saving a spec that other machines can see.

## Planning a space

To plan a space that has never run, write a spec and `put` it. `hspace put` validates it, keys it by `name` (case-insensitive) and replaces a spec of the same name.

```json
{
  "name": "Shop",
  "folder": "~/code/shop",
  "note": "Checkout redesign",
  "tabs": [
    { "name": "agent", "root": { "type": "row", "children": [
        { "type": "block", "size": { "weight": 2 }, "cwd": "/home/me/code/shop",
          "claude": { "resume": "<session id>" } },
        { "type": "column", "children": [
            { "type": "block", "run": "npm run dev" },
            { "type": "block", "run": "npm run db:migrate", "start": false } ] } ] } },
    { "name": "files", "root": { "type": "block", "mod": "files" } }
  ]
}
```

### Nodes

- `row` (children side by side) and `column` (stacked): `children` required.
- `block`, one of:
  - a **terminal**: the machine's shell, in `cwd` (else the spec's `folder`), optionally with
    - `run`: a shell line typed in. `start` (default `true`) presses Enter; `false` leaves it at the prompt (fish: preloaded; other shells: in history, press up).
    - `claude`: `{}` fresh; `{"task": "..."}` fresh with a first message; `{"resume": "<session id>"}` resumes; `"args": [...]` extra flags. A `resume` whose transcript is missing on the target machine starts fresh and says so in the wake notes. A Claude transcript is tied to its `cwd`: keep `cwd` on resumed blocks.
    - `name`: kept for reference.
  - a **mod** pane: `"mod": "<folder in the Herdr app's mods directory>"`, optional `props`.
  - neither: a plain shell.
- `size` on any node: `{"weight": n}` (share among siblings) or `{"px": n}`.

## Waking

- Wake builds by adoption: no focus change, no parent. Tabs in order; within a container, siblings split off the first child's pane, then each child builds inside its slot. Sizes are copied onto the new tree afterwards.
- Wake refuses when a live space of the same name runs on that machine; `--force` starts another.
- Waking a spec twice resumes the same Claude session twice: two agents, one transcript. Check `herdr-app ls` before a second wake.

## What a snapshot captures

`save` and `sleep` read the space's tree from the core and each terminal's foreground program. Claude (its session from the `agent-resume` label or `--resume`) becomes `claude`; anything else but a shell becomes `run`. Sub-agents without panes are left out. Re-saving over a spec with the same panes per tab keeps that spec's written `run`, `start`, terminal names and tab names.
