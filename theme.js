(() => {
  const system = window.matchMedia("(prefers-color-scheme: dark)");
  let preference;

  function applyTheme() {
    const dark = preference ? preference === "dark" : system.matches;
    document.documentElement.dataset.theme = dark ? "dark" : "light";
    document.querySelector(".theme-switch")?.setAttribute("aria-pressed", String(dark));
  }

  function syncTheme() {
    try { preference = localStorage.getItem("theme"); } catch {}
    applyTheme();
  }

  // Read the saved palette before first paint and when restoring a cached page.
  syncTheme();
  window.addEventListener("pageshow", (event) => {
    if (event.persisted) syncTheme();
  });
  window.addEventListener("storage", (event) => {
    if (event.key === "theme" || event.key === null) syncTheme();
  });
  system.addEventListener("change", applyTheme);
  document.addEventListener("DOMContentLoaded", () => {
    const button = document.querySelector(".theme-switch");
    if (!button) return;
    applyTheme();
    button.hidden = false;
    button.addEventListener("click", () => {
      preference = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
      try { localStorage.setItem("theme", preference); } catch {}
      applyTheme();
    });
  });
})();
