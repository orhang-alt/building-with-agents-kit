# ADR-007: Per-project data lives in one SQLite file

Date: 2026-03-02            Status: accepted

## Context
Settings were previously scattered across browser localStorage,
which the OS may clear without warning (see incident 2026-02-27).

## Decision
Each project folder contains `project.db` (SQLite). The WebView
holds no durable state.

## Consequences
+ survives cache clearing; trivially backed up with the folder
- requires a migration for existing users (ledger: MIG-0312)
