# Definition of Done

A change is done when:

- [ ] the behaviour matches its one-sentence acceptance check
- [ ] tests cover the new behaviour (and the bug it fixes, if any)
- [ ] all gates are green: format, lint, types, tests, ratchet, boundaries
- [ ] public contracts unchanged, or changed via an ADR + version bump
- [ ] docs touched: context-map / ADR / debt-ledger as needed
- [ ] the diff is small enough to review in one sitting

Mark which lines a machine already checks; aim to move more under the gates over time.
