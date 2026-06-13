# Context map

One block per bounded context. Write invariants **verbatim** — each becomes a
named regression test. (Template from *Building Software with Agents*; filled in
here with the recipe-manager contexts the book uses.)

## 1. Recipes
Own the definition of a recipe and its ingredients.
- UI:        `ui/recipe*`
- Backend:   `backend/recipes_*`
- Views:     recipe list, recipe editor
- State:     `recipes` slice; emits `RECIPE_CHANGED`
- Invariants (verbatim, do not weaken):
    * a recipe always has a non-empty title
    * deleting a recipe is refused while a plan day references it
- Relationships: supplier to Meal Plan and Shopping
- Straddles / notes: —

## 2. Pantry
Track what is on hand.
- UI:        `ui/pantry*`
- Backend:   `backend/pantry_*`
- State:     `pantry` slice; emits `PANTRY_CHANGED`
- Invariants (verbatim, do not weaken):
    * pantry quantities are always >= 0 after a merge
- Relationships: supplier to Meal Plan and Shopping

## 3. Meal Plan
Assign recipes to days.
- State:     `plan` slice; emits `PLAN_CHANGED`
- Invariants (verbatim, do not weaken):
    * a plan day never references a deleted recipe
- Relationships: customer of Recipes; supplier to Shopping

## 4. Shopping
Derive a shopping list from the plan minus the pantry.
- Invariants (verbatim, do not weaken):
    * shopping quantities are always >= 0 after merge
- Relationships: customer of Meal Plan and Pantry
