# Extracted from "Building Software with Agents", Listing (composition root).
# Illustrative skeleton: it shows the SHAPE (wire everything in one place,
# own nothing) rather than being a runnable app on its own.

# entry point: constructs everything, wires everything, owns nothing
def main(argv):
    config   = load_config(argv)                 # adapter: environment
    db       = Database(config.db_path)          # adapter: storage
    recipes  = RecipeStore(db)                   # context: Recipes
    pantry   = PantryStore(db)                   # context: Pantry
    planner  = MealPlanner(recipes, pantry)      # context: Meal Plan
    shopping = ShoppingList(planner, pantry)     # context: Shopping
    return dispatch(argv.action,                 # boundary: one action in,
                    recipes, pantry,             #   one JSON document out
                    planner, shopping)
