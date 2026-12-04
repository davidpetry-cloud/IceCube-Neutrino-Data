// Theme: follow the device's light or dark setting; the button switches it for this visit.
// Nothing is stored. Loaded in <head> so the page never flashes the wrong theme.
(() => {
  const root = document.documentElement;
  const dark = window.matchMedia("(prefers-color-scheme: dark)");
  root.dataset.theme = dark.matches ? "dark" : "light";
  document.addEventListener("DOMContentLoaded", () => {
    const button = document.getElementById("theme-toggle");
    if (!button) return;
    const sync = () => button.setAttribute("aria-pressed", String(root.dataset.theme === "dark"));
    button.hidden = false;
    sync();
    button.addEventListener("click", () => {
      const next = root.dataset.theme === "dark" ? "light" : "dark";
      const swap = () => { root.dataset.theme = next; sync(); };
      if (document.startViewTransition) document.startViewTransition(swap); else swap();
    });
  });
})();
