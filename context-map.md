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
- Translation: Meal Plan uses the published recipe summary unchanged; Shopping maps ingredient requirements to purchase quantities.
- Straddles / notes: —

## 2. Pantry
Track what is on hand.
- UI:        `ui/pantry*`
- Backend:   `backend/pantry_*`
- State:     `pantry` slice; emits `PANTRY_CHANGED`
- Invariants (verbatim, do not weaken):
    * pantry quantities are always >= 0 after a merge
- Relationships: supplier to Meal Plan and Shopping
- Translation: physical stock maps to availability for Meal Plan and remaining quantities for Shopping.

## 3. Meal Plan
Assign recipes to days.
- State:     `plan` slice; emits `PLAN_CHANGED`
- Invariants (verbatim, do not weaken):
    * every newly accepted plan entry references a live recipe; deletion is refused while referenced
- Relationships: customer of Recipes; supplier to Shopping
- Translation: recipe identifiers retain their meaning; Shopping maps planned servings to purchase requirements.

## 4. Shopping
Derive a shopping list from the plan minus the pantry.
- Invariants (verbatim, do not weaken):
    * shopping quantities are always >= 0 after merge
- Relationships: customer of Meal Plan and Pantry
- Translation: planned requirements and physical stock map to purchasable lines; the models remain distinct.
