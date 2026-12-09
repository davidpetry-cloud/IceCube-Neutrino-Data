// Say what a choice revealed. Some steps show a result when you pick an option; the page
// does the showing with CSS alone, so a screen reader isn't told anything appeared
// (WCAG 4.1.3). For a group marked data-announce="look-", picking value "x" announces
// the headline of #look-x, briefly ("NGC 1068. The result is below."), not the whole
// result. The words follow the page's language (<html lang>): English or Spanish.
// It stores nothing. Without it, the page works as before: the result still shows.
document.addEventListener("DOMContentLoaded", () => {
  const below = document.documentElement.lang.startsWith("es") ? "El resultado está abajo." : "The result is below.";
  for (const group of document.querySelectorAll("fieldset[data-announce]")) {
    const prefix = group.dataset.announce;
    const say = document.createElement("p");
    say.className = "sr";
    say.setAttribute("aria-live", "polite");
    group.append(say);
    group.addEventListener("change", (e) => {
      const result = document.getElementById(prefix + e.target.value);
      if (!result) return;
      const head = result.querySelector("h3, h4, strong");
      const line = (head ? head.textContent : "").trim().replace(/[.:!¡¿?]+$/, "").replace(/^[¡¿]/, "");
      say.textContent = `${line ? line + ". " : ""}${below}`;
    });
  }
});
