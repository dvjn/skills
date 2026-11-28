# Skills

dvjn's own agent skills. They are installed on the host with `npx skills add dvjn/skills -g` and pulled with `npx skills update`, so the repo is the only place a skill changes.

Each skill is a folder under `skills/` holding its `SKILL.md` and reference files.

## Changing a skill

- Load `writing-for-agents` before writing a skill or this file.
- Keep skills generic and publishable. A skill never names a person, machine, account, URL, project or path from one setup. Anything specific to the owner or a project is a slot: the skill names it generically (a project's tracker, what the owner reviews, how work lands) and reads its value from the owner's own instructions for the project. Where those instructions live is the owner's business, never the skill's.
- Use the shared vocabulary: owner, agent, subagent, project type, working agreement, tracker, whose move, local workspace (`.local/`), standards file, review environment, handoff.
- Keep three boundaries. Chat and `.local/` belong to the agent, so working material stays there. The tracker belongs to the owner: only settled, needed content goes on a ticket. The repo is public, so tracked files, commits and pull requests carry no ticket ids, tracker links or local paths.
- A skill that borrows from another collection keeps a `SOURCES.md` in its folder: one row per borrowing, with what was taken, from where, its license, and whether it was copied or rewritten. Keep the source's copyright notice for anything copied. Take only ideas from GPL sources and rewrite them in our own words. `SKILL.md` never points to this file, so agents don't load it.
- One branch and one pull request per change. The owner reviews and merges; main takes pushes only from the owner.
- The pull request says what agents will do differently and why, and shows a run of the changed skill when one was tried.
