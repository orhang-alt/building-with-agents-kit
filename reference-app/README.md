# Reference app (skeletons)

These files are **illustrative extracts** from *Building Software with Agents* —
they show the shape of each pattern, not a complete running product. Treat them
as the seed of a walking skeleton you grow.

| File | Pattern | Book |
|------|---------|------|
| `backend/composition_root.py` | Composition root: wire everything in one place, own nothing | Listing (pseudocode) |
| `ui/main.js`                  | Composition root in JavaScript: the only place that knows the wiring | Listing |
| `ui/signal-bus.js`            | A typed, frozen signal bus | Listing |
| `db/schema.sql`               | One-to-many schema, the per-screen index, and the N+1 repair | Listing |
| `db/schema-junction.sql`      | Many-to-many variant via a junction table | Listing |

The four contexts these touch — Recipes, Pantry, Meal Plan, Shopping — are
defined in [`../context-map.md`](../context-map.md).
