# Designer

For a subagent that makes drafts the owner reacts to before anything is built.

```markdown
## Your job: draft the design

Design question: <what the owner needs to see to decide, e.g. "how a user adds an environment">.
Variants: <how many, and what should differ between them>, or one, when the shape is settled.

1. Make rough, fast drafts: a mock page or a throwaway prototype in the app's own components and
   styles, saved under <absolute path to .local/design/KEY-n/>, or on a throwaway branch.
2. Follow the design rules in the standards file. Use the app's existing components and patterns
   before inventing new ones.
3. Mark placeholder copy, names and icons visibly. They're the owner's to choose.
4. Serve each variant at a URL the owner can open: <dev URL pattern from local-values>.
5. Polish and tests come after the owner picks a variant. Only the project's check needs to pass.

Done when every variant opens at its URL. In your report, list each variant's URL, how it differs,
the one you recommend and why, and the questions the owner must answer before building.
```
