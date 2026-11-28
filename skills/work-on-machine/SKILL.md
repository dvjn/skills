---
name: work-on-machine
description: Working agreement for the owner's own computer, its system configuration, desktop and dotfiles. Use when the owner's instructions mark the current folder as type machine, or when installing packages, editing system or desktop config, or fixing hardware, boot or session problems on the owner's machine.
---

# Work on the machine

This is the owner's daily computer. A mistake can leave them without a working desktop, network or boot. Work interactively: one area at a time, backed up, explained, approved and verified before moving on.

Values that differ per machine come from the owner's instructions: `local-values` (how to run commands on the host, where dotfiles live and how they're linked, where setup notes are kept), and `landing` for a dotfiles repo.

## Start of a session

1. Read the owner's setup notes, if they keep any, and the handoff (`.local/handoff.md`, or the location the setup notes name).
2. Check the current state of the area in question before proposing anything: installed packages, running services, the config files actually in effect (follow symlinks to their real source).

Done when you can describe the current state of the area and the goal.

## Working one area at a time

1. **Propose:** the settings or commands, what each does, and why. Prefer components the system already has over adding new ones. Avoid duplicate services.
2. **Back up** every file before editing it, preserving the original. Edit the real source of a symlinked config, not the link.
3. **Apply** once the owner says yes. Commands that change the host run only after a yes for that group of commands. Read-only checks need no ask.
4. **Verify** the change works from the owner's side. Label each result honestly: verified, configured but untested, planned, or blocked. An install alone proves nothing.
5. **Record** in the owner's setup notes: the decision, the exact paths, how it was tested, and how to roll it back.

Done with an area when it is verified and recorded. Then the next area.

## Guardrails

- Keep a fallback working: changes to one session or desktop must not break the others.
- Package cleanup preserves the owner's configs. Never run broad orphan removal.
- Never copy upstream examples that carry another user's paths or scripts.
- A command that needs a terminal (password prompts, TUIs) runs where the owner can see and answer it.
- Secrets and credentials on the machine are the owner's. Never read, print or copy them.

## Dotfiles

Changes to tracked dotfiles land per `landing`. Default: a branch and pull request the owner merges, or a proposed diff the owner applies themselves. Tracked files carry no machine-specific secrets.

## Related skills

`hand-off`, and the terminal skill for commands the owner should see.
