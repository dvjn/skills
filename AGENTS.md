# Skills

dvjn's own agent skills. They are installed on the host with `npx skills add dvjn/skills -g` and pulled with `npx skills update`, so the repo is the only place a skill changes.

Each skill is a folder under `skills/` holding its `SKILL.md` and reference files.

## Changing a skill

- Load `writing-for-agents` before writing a skill or this file.
- Keep skills generic. A value that differs per project (ticket key, ports, tool names, local paths) lives in that project's instructions, and the skill names where to read it.
- A skill that borrows from another collection keeps a `SOURCES.md` in its folder: one row per borrowing, with what was taken, from where, its license, and whether it was copied or rewritten. Keep the source's copyright notice for anything copied. Take only ideas from GPL sources and rewrite them in our own words. `SKILL.md` never points to this file, so agents don't load it.
- One branch and one pull request per change. The owner reviews and merges; main takes pushes only from the owner.
- The pull request says what agents will do differently and why, and shows a run of the changed skill when one was tried.
