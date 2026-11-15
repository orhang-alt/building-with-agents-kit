# AGENTS.md — operating rules for this repository

This is the canonical agent constitution. It is tool-neutral: `CLAUDE.md`,
`.cursorrules`, and any other tool file in this repo are one-line pointers here.
One constitution, many front doors.

## What this project is
The companion starter kit for the book *Building Software with Agents*. It ships
the durable artifacts the book teaches — a constitution, a context map, ADRs,
gates, and a small reference app — as files you can copy and run. Its
non-negotiable quality: **it must practise what the book preaches.**

## Map (read before changing anything)
- Context map:  `context-map.md`     (boundaries, invariants, relationships)
- Decisions:    `docs/adr/`          (one ADR per significant choice)
- Known debt:   `docs/debt-ledger.md`
- Review policy: `REVIEW.md`        (passes, finding levels, exclusions)
- Gates:        `gates/`             (and `.github/workflows/gates.yml`)

## How we work here
- Work in small, reversible slices: one concern, one commit.
- Every change keeps the gates green (`python gates/ratchet.py`). If a gate
  blocks you, fix the cause; never weaken the gate to pass.
- Touch one bounded context at a time. Cross-context calls go through the
  relationship declared in `context-map.md`, never a direct import.
- Adapters (files, network, UI, DB) are the only code allowed to touch the
  outside world. Domain logic stays pure and testable.

## Before you write code
1. Restate the task and its acceptance check in one sentence.
2. Name the context(s) it touches and the invariants in play.
3. If it changes a boundary or a durable decision, write an ADR first.

## Gates (all must pass before a change is "done")
- format + lint clean              - no new cross-context import
- type check clean                 - size ratchet not exceeded
- tests green
- Definition of Done satisfied (`docs/definition-of-done.md`)

## You may not, without asking
- weaken/skip a gate, delete a test, or lower a baseline
- change a published contract or API shape
- add a new dependency
- touch secrets, credentials, or CI configuration

## Reviewing your own work
State what changed, why, which invariants you preserved, and which gate proves
it. A diff a reviewer cannot explain in one breath is too big.
When acting as a reviewer, load `REVIEW.md`; its findings inform the owner but
do not approve a change.
