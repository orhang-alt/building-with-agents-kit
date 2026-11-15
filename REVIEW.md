# REVIEW.md — policy for the AI reviewer

Owner: <technical authority>  Review: monthly / after escape
Loaded by: AGENTS.md route
Authority: findings inform the code owner; they do not approve.

## Passes — run in order

1. Intent: brief, contracts, non-goals, declared scope.
2. Invariants: logic, edge/error/retry paths, regressions.
3. Boundaries: security, data, authority, dependencies.
4. Blast radius: affected users, state, recovery, complexity.
5. Evidence: tests, provenance, gaps, governing ADR.
6. Style last: only issues not already owned by format/lint.

## Finding levels

Important: could break a promise, expose data, cross authority, or violate
policy. State consequence, location, and evidence.
Nit: optional naming, style, or local clarity improvement.
Return every Important. Return at most five Nits; group the rest.

## Skip direct comments on

- `generated/**` — inspect source, generator, provenance instead.
- Formatting or lint already reported by CI on this revision.

Never skip a security, dependency, provenance, or authority duty.

## Calibration

Monthly, sample accepted/dismissed findings, later escapes, CI duplicates,
and review time. Changes need code-owner review; the reviewer may propose a
change but may not edit this file.
