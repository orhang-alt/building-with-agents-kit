# Building Software with Agents — Companion Starter Kit

The working rig for the book **_Building Software with Agents_** by Orhan Gökçöl.
The book explains the discipline; this repo hands you the artifacts: a
tool-neutral agent constitution, a context map, ADRs, a runnable gate, and a
small reference-app skeleton — copy them into your own project and adapt.

> Versioned to track the book: the kit will be tagged `v1.0` when the First
> Edition ships, so a printed reference always resolves to a matching snapshot.

## Use it with any coding agent

The constitution lives in **[`AGENTS.md`](AGENTS.md)** (the cross-tool
convention). Keep that as your single source of truth and make each tool's file
a one-line pointer to it. Where each agent looks for project rules:

| Coding agent        | File it loads                         |
|---------------------|---------------------------------------|
| Claude Code         | `CLAUDE.md`                           |
| OpenAI Codex / convention | `AGENTS.md`                     |
| Cursor              | `.cursor/rules/` (legacy `.cursorrules`) |
| GitHub Copilot      | `.github/copilot-instructions.md`     |
| Aider               | `CONVENTIONS.md` (named in its config)|
| Windsurf            | `.windsurf/rules/`                    |
| Gemini CLI          | `GEMINI.md`                           |

This repo ships `AGENTS.md`, plus `CLAUDE.md` and `.cursorrules` as pointers —
mirror that pattern in your project.

## What's inside

```
AGENTS.md                 the agent constitution (canonical)
REVIEW.md                 the AI reviewer policy and finding levels
context-map.md            bounded contexts, invariants, relationships
gates/ratchet.py          a runnable size ratchet  (python gates/ratchet.py)
docs/
  adr/                    Architecture Decision Records + TEMPLATE.md
  definition-of-done.md   the DoD checklist
  risk-register.md        risk register template
  debt-ledger.md          debt ledger template
reference-app/            illustrative skeletons (composition roots, signal bus, schemas)
.github/workflows/        CI that runs the gate — the kit eats its own dog food
```

## It practises what the book preaches

The gate is real: `python gates/ratchet.py` fails if a tracked file grows past
its budget, and CI runs it on every push. The commit history and `docs/adr/`
are themselves a teaching artifact — read them to see the discipline in action.

## Map to the book

| Book artifact | Here |
|---|---|
| The agent constitution (Appendix D) | `AGENTS.md` |
| Review policy (Appendix D)           | `REVIEW.md` |
| Context map (Ch. DDD / Appendix D)  | `context-map.md` |
| ADR template + examples             | `docs/adr/` |
| Definition of Done / risk register / debt ledger | `docs/` |
| Size ratchet (Ch. guardrails)       | `gates/ratchet.py` |
| Composition root, signal bus, schemas | `reference-app/` |

## License

MIT — see [LICENSE](LICENSE). Lift anything you find useful. See
[PROVENANCE.md](PROVENANCE.md) for how the kit was made.
