-- Many-to-many variant: ingredients shared across recipes via a junction table.

CREATE TABLE recipe     (id TEXT PRIMARY KEY, title TEXT NOT NULL);
CREATE TABLE ingredient (id TEXT PRIMARY KEY, name TEXT NOT NULL UNIQUE);
CREATE TABLE recipe_ingredient (
  recipe_id     TEXT NOT NULL REFERENCES recipe(id),
  ingredient_id TEXT NOT NULL REFERENCES ingredient(id),
  qty REAL, unit TEXT,
  PRIMARY KEY (recipe_id, ingredient_id));
