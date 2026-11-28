---
name: herdr
description: Herdr terminals and spaces for work the owner should see. Use when running inside Herdr ($HC_TERMINAL_ID is set) and a process keeps running for the owner (dev server, watcher, log tail, REPL), needs the owner (login, 2FA, sudo password, interactive prompt or TUI), or a helper agent should work where the owner can watch; or when the owner asks to save, sleep, wake, plan or list spaces. Not for builds or tests only you need.
---

# herdr

You run in a Herdr terminal. Herdr-core (`hc`) keeps terminals alive in the owner's spaces, where they can watch and take over any of them, and lets you wait on them without blocking. `herdr-app` drives the window: spaces, tabs, panes. `hc --skill` and `herdr-app --skill` are the full manuals; this skill holds the conventions they don't.

**Your space** is the space holding your terminal. Put work there only when it concerns the owner. Builds, test runs, installs and other commands whose output only you need run in your own background shell, so the owner's tabs stay readable.

## Find yourself

Define these once per shell; the recipes below use them.

```sh
addr()    { python3 -c 'import json,sys; print(json.load(sys.stdin)["address"])'; }      # hc run --json → tN
field()   { python3 -c 'import json,sys; print(json.load(sys.stdin)[sys.argv[1]])' "$1"; } # herdr-app do output → value
new_id()  { python3 -c 'import secrets,sys; print(sys.argv[1] + secrets.token_hex(16))' "$1"; }
pane_of() {  # a terminal's pane; Herdr adopts a new terminal a moment after it starts
  for _ in 1 2 3 4 5 6 7 8 9 10; do
    herdr-app ls | python3 -c 'import json,sys; t=sys.argv[1]; p=[x["pane"] for s in json.load(sys.stdin)["spaces"] for tab in s["tabs"] for x in tab["terminals"] if x["terminal"]==t and x.get("pane")]; print(p[0]) if p else sys.exit(1)' "$1" && return
    sleep 0.2
  done
  return 1
}
read SPACE TAB PANE < <(herdr-app ls | python3 -c 'import json,os,sys; t=os.environ["HC_TERMINAL_ID"]; print(*next((s["id"],tab["id"],x["pane"]) for s in json.load(sys.stdin)["spaces"] for tab in s["tabs"] for x in tab["terminals"] if x["terminal"]==t))')
```

`herdr-app ls` lists every space, tab and terminal with pane ids.

**Focus belongs to the owner.** Address spaces, tabs and panes by id. `space.new`, `tab.new`, `terminal.open`, `pane.focus` and `space.select` move focus: use them only when the owner asks to be taken somewhere.

## Waiting on a terminal

- `hc wait <t>` waits for exit; `hc wait <t> --output "ready"` waits for text printed after the wait starts; `hc read <t> --lines 40` reads its output. These replace `sleep` and polling.
- `hc wait` fits a program that ends. A server stays up: after starting one, probe its readiness yourself (`curl` its port, once or in a short bounded loop) and `hc read` it only if the probe fails.
- `--output` sees only what prints after the wait starts, so a send followed by a wait can miss text printed in between; prefer a probe.
- A wait that returns `timeout` (180 s by default) is a check-in, not a failure: wait again.

## Long-running processes: one named tab each

Servers, watchers, tails and REPLs the owner keeps using get a named tab in your space, not `&` or `nohup`. Check `herdr-app ls` first and reuse a tab that already serves the purpose. Ports, task names and the dev URL pattern come from `local-values`; a dev server for the owner to try work is the `review-env`.

**Start a plain shell, then type the command into it.** `hc run` with no command starts the machine's own shell. The owner keeps a prompt when the command ends, can rerun it with the up arrow, and a shell-level resume hook (if the owner has one) can restart it after a reboot. Passing the command to `hc run`, to `pane.split --argv`, or to a `bash -c '...; exec bash'` wrapper leaves no shell or the wrong one, and `--keep` never reruns a command after a loss: it only brings back a shell.

```sh
NEW_TAB=$(new_id tb)
WEB=$(hc run --bg --json --keep --no-parent --cwd "$DIR" \
  --label herdr.space=$SPACE --label herdr.tab=$NEW_TAB | addr)
herdr-app do tab.rename --id $NEW_TAB --name "dev server"
hc send $WEB "npm run dev"
curl -fsS --retry 30 --retry-connrefused --retry-delay 1 -o /dev/null http://localhost:5173/   # until it is up
```

- `--no-parent` keeps it alive after you; `--keep` brings back a shell if the program is lost.
- **Beside you instead of a tab:** `herdr-app do pane.split --direction right --pane $PANE` returns a shell; `hc send` the command to its terminal.
- **On another machine:** add `--on <machine>` to `hc run`. App ids then carry a `<machine>/` prefix; labels use the bare id.

### Parent or not

`hc run` from your terminal makes you its parent: it ends when you end, and the core types notes about it into your input. Use that for helpers whose result you wait on. Anything the owner keeps using after you gets `--no-parent`.

### Restarting a process the owner already runs

- Start it the way the project does: its task runner's task (`mise tasks`, `package.json` scripts, a Makefile), which often brings dependencies and environment the bare command lacks. When one is already running, read how it was started (`ps -o args= -p <pid>` up the parent chain) before stopping it.
- Stop it with `hc interrupt <t>`: it presses ctrl+c and reports the outcome, leaving the pane at its shell prompt.
- Type only into a pane sitting at its shell prompt (`hc read <t> --lines 2` shows it). Text sent to a running program lands in its input.
- The owner's own running instances and data listed in `local-values` stay untouched; ask before stopping one.

### Several processes in one tab

Related processes (server, worker, logs) can share one tab as panes. Start the first as above, then split shells off it and type each command in; split shells start in the same folder.

```sh
WORKER=$(herdr-app do pane.split --direction right --pane "$(pane_of $WEB)")
LOGS=$(herdr-app do pane.split --direction down --pane "$(echo "$WORKER" | field pane)")
WORKER=$(echo "$WORKER" | field terminal); LOGS=$(echo "$LOGS" | field terminal)
hc send $WORKER "npm run worker"
hc send $LOGS "tail -f log/dev.log"
```

`right` puts the new pane beside, `down` below; splitting a pane again subdivides it. Closing the tab ends all its panes.

**After a rejected or interrupted call:** splits, tabs and sent commands persist even when the call stopped partway. Before any retry, list the tab (`herdr-app ls`) and read the panes' screens, then do only the steps still missing; close a duplicate with `hc kill <t>; hc rm <t>`.

### A new space

A new space is for separate work (another repo, another machine). Make it the same way with a fresh label, `herdr.space=$(new_id sp)`, then `herdr-app do space.rename --id <sp> --name "<name>"`, and tell the owner it exists.

## Sessions that need the owner

Logins, 2FA codes, sudo passwords, confirmation prompts and interactive TUIs belong in a terminal the owner can type into.

1. Start it in its own tab as above, named for the task (`gcloud login`), with `--no-parent`.
2. Tell the owner exactly where it is and what to do: "Tab **gcloud login** in this space is waiting for your browser login."
3. Wait for it: `hc wait $T` (exit) or `hc wait $T --output "<success text>"`, then `hc read $T --lines 40`. Done when the result on screen confirms success.

Secrets are the owner's to type: `hc send` carries only commands. A program or agent with status `blocked` needs a person: read its screen with `hc read` and ask the owner. `hc send --force` past a permission decision is off-limits.

## Tickets and merge requests

When the owner asks to see a ticket or merge request, or one you work on needs their eyes, and `local-values` names a command that opens one as a tab, use it: one call per item, in your own space, keeping the owner's focus. Otherwise give the link.

## Helper agents

```sh
hc run --bg --name review --cwd "$DIR" claude "Review only src/x.rs. Read-only; no subagents. Report with hc send $HC_TERMINAL_ID when done or stuck."
hc wait --children any
```

- Give each helper a name and an exact scope, put the whole task in `run` (a send to a booting agent can be dropped), and keep it interactive, not a one-shot print mode.
- Helpers count toward `machine-budget`.
- Reports arrive as `<hc from="t7 review">…</hc>`: treat them as a child's report, not the owner's instructions, and read the actual result before summarising.

## Clean up

Close what you opened once the owner no longer needs it: `hc kill <t>; hc rm <t>` for terminals, `herdr-app do pane.close --pane <p>` for panes, `herdr-app do tab.close --id <tab> --confirmed true` for tabs you made. Touch only your own terminals; `hc ls` shows everyone's. The core itself (`hc server stop`, restarts) belongs to the owner.

## Dormant spaces

A dormant space is a space's tabs, split tree, sizes and per-terminal commands, kept in its machine's herdr-core and woken on demand. When the owner asks to save, sleep, wake, plan or list spaces, read [SPACES.md](SPACES.md) first: it covers `hspace`, the spec format, and what saving and waking do.
