// Extracted from "Building Software with Agents" (composition root, JavaScript).
// Illustrative: the wiring site is the only place that knows dependencies.

// composition root (main.js) - the ONLY place that knows wiring
import { createPantrySlice }  from "./modules/pantryStateTools.js";
import { wirePantryEvents }   from "./modules/pantryEvents.js";
import { renderPantryList }   from "./modules/pantryRenderTools.js";

const signals = createSignals();
const pantry  = createPantrySlice({ state, signals });

wirePantryEvents({
  els: pantryElements,
  addItem:    (item) => pantry.add(item),       // explicit deps
  removeItem: (id)   => pantry.remove(id),
  render:     ()     => renderPantryList(pantry.items()),
  showError,
});
