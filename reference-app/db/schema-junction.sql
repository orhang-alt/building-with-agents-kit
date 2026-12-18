-- Many-to-many variant. Run on a fresh database.
PRAGMA foreign_keys = ON; -- repeat on every connection
CREATE TABLE recipe (id TEXT PRIMARY KEY NOT NULL,
  title TEXT NOT NULL);
CREATE TABLE ingredient (id TEXT PRIMARY KEY NOT NULL,
  name TEXT NOT NULL UNIQUE);
CREATE TABLE recipe_ingredient (
  recipe_id     TEXT NOT NULL REFERENCES recipe(id),
  ingredient_id TEXT NOT NULL REFERENCES ingredient(id),
  qty REAL, unit TEXT,
  PRIMARY KEY (recipe_id, ingredient_id));
