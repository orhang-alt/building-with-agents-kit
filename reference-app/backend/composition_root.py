# Extracted from "Building Software with Agents", Listing (composition root).
# Illustrative skeleton: it shows the SHAPE (wire everything in one place,
# own nothing) rather than being a runnable app on its own.

# entry point: constructs everything, wires everything, owns nothing
def main(argv):
    config   = load_config(argv)                 # adapter: environment
    db       = Database(config.db_path)          # adapter: storage
    recipes  = RecipeStore(db)                   # adapter owned by Recipes
    pantry   = PantryStore(db)                   # adapter owned by Pantry
    planner  = MealPlanner(recipes.summary)       # read-only recipe port
    shopping = ShoppingList(planner.confirmed, pantry.stock)
    return dispatch(argv.action,                 # expose only the actions
                    planner.add, shopping.add)   # one JSON document out
