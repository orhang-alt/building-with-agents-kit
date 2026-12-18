PRAGMA foreign_keys = ON; -- repeat for every opened connection
PRAGMA foreign_keys;      -- expect 1
CREATE TABLE recipe (id INTEGER PRIMARY KEY, title TEXT NOT NULL);
CREATE TABLE ingredient (
  id INTEGER PRIMARY KEY,
  recipe_id INTEGER NOT NULL REFERENCES recipe(id),
  name TEXT NOT NULL, qty REAL);
-- the lookup every screen does: make it an index, not a scan
CREATE INDEX idx_ingredient_recipe ON ingredient(recipe_id);
-- N+1: 1 query for the list + 1 per recipe
--   SELECT id, title FROM recipe;          -- then, 200 times:
--   SELECT name, qty FROM ingredient WHERE recipe_id = ?;
-- one join replaces the repeated calls; compare its plan and timing
SELECT r.id, r.title, i.name, i.qty
FROM   recipe r LEFT JOIN ingredient i ON i.recipe_id = r.id
ORDER  BY r.title, r.id, i.id;
