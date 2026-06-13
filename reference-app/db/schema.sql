-- One-to-many schema with the index that turns the per-screen lookup into
-- a seek, plus the N+1 trap and its one-query repair. (Building Software with Agents.)

CREATE TABLE recipe (id INTEGER PRIMARY KEY, title TEXT NOT NULL);
CREATE TABLE ingredient (
  id INTEGER PRIMARY KEY,
  recipe_id INTEGER NOT NULL REFERENCES recipe(id),
  name TEXT NOT NULL, qty REAL);

-- the lookup every screen does: make it an index, not a scan
CREATE INDEX idx_ingredient_recipe ON ingredient(recipe_id);

-- N+1 (bad): 1 query for the list + 1 per recipe
--   SELECT id, title FROM recipe;          -- then, 200 times:
--   SELECT name, qty FROM ingredient WHERE recipe_id = ?;

-- the repair: one query, the database does the assembly
SELECT r.title, i.name, i.qty
FROM   recipe r JOIN ingredient i ON i.recipe_id = r.id
ORDER  BY r.title;
