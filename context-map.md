# Context map

One block per bounded context. Write invariants **verbatim** — each becomes a
named regression test. (Template from *Building Software with Agents*; filled in
here with the recipe-manager contexts the book uses.) The illustrative roles
below identify the model approver first and the operational owner second.
Replace them with accountable people before use. Recipes, Pantry and Shopping
jointly own the small unit and quantity kernel.

## 1. Recipes
- Owners: Recipes domain lead / Recipes service owner
Own the definition of a recipe and its ingredients.
- UI:        `ui/recipe*`
- Backend:   `backend/recipes_*`
- Views:     recipe list, recipe editor
- State:     `recipes` slice; emits `RECIPE_CHANGED`
- Invariants (verbatim, do not weaken):
    * a recipe always has a non-empty title
    * deleting a recipe is refused while a plan day references it
- Relationships: supplier to Meal Plan (Recipes owns the summary)
- Translation: Meal Plan uses the published recipe summary unchanged.
- Straddles / notes: —

## 2. Pantry
- Owners: Pantry domain lead / Pantry service owner
Track what is on hand.
- UI:        `ui/pantry*`
- Backend:   `backend/pantry_*`
- State:     `pantry` slice; emits `PANTRY_CHANGED`
- Invariants (verbatim, do not weaken):
    * pantry quantities are always >= 0 after a merge
- Relationships: supplier to Shopping (Pantry owns the stock feed)
- Translation: Shopping maps stock to quantities available for purchase planning.

## 3. Meal Plan
- Owners: Meal Plan domain lead / Meal Plan service owner
Assign recipes to days.
- State:     `plan` slice; emits `PLAN_CHANGED`
- Invariants (verbatim, do not weaken):
    * every newly accepted plan entry references a live recipe; deletion is refused while referenced
- Relationships: customer of Recipes; supplier to Shopping (Meal Plan owns the confirmed plan)
- Translation: recipe identifiers retain their meaning. Shopping converts the confirmed plan into purchase requirements.

## 4. Shopping
- Owners: Shopping domain lead / Shopping service owner
Derive a shopping list from the plan minus the pantry.
- Invariants (verbatim, do not weaken):
    * shopping quantities are always >= 0 after merge
- Relationships: customer of Meal Plan and Pantry. Shopping owns the translation boundary for the optional grocery API.
- Translation: planned requirements and physical stock map to purchasable lines; the grocery adapter maps vendor packs to local units.
