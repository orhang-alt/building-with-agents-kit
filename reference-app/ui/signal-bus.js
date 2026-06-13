// signal bus: typed, frozen, unsubscribable
export const SIGNALS = Object.freeze({
  PLAN_CHANGED:   "app-state:plan-changed",
  PANTRY_CHANGED: "app-state:pantry-changed",
});
export function createSignals({ target = new EventTarget() } = {}) {
  return {
    emit: (type, detail = {}) =>
      target.dispatchEvent(new CustomEvent(type, { detail })),
    on: (type, fn) => {
      const l = (e) => fn(e.detail || {});
      target.addEventListener(type, l);
      return () => target.removeEventListener(type, l);
    },
  };
}
