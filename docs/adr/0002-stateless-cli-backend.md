# ADR-007: Stateless CLI backend instead of sidecar server
Status: accepted (2026-03-14)
Context: backend needs Python (docx/xlsx generation); UI
  actions tolerate ~200ms; agents must be able to test the
  backend without process orchestration.
Decision: re-invoke backend per action; stdout = one JSON doc.
Consequences: + trivial pytest, crash isolation, no protocol
  versioning; - 100-300ms per call, state must live on disk.
Revisit-if: an interactive feature needs <50ms round trips.
