// Say what a choice revealed. Some steps show a result when you pick an option; the page
// does the showing with CSS alone, so a screen reader isn't told anything appeared
// (WCAG 4.1.3). For a group marked data-announce="look-", picking value "x" announces
// the headline of #look-x, briefly ("NGC 1068. The result is below."), not the whole
// result. It stores nothing. Without it, the page works as before: the result still shows.
document.addEventListener("DOMContentLoaded", () => {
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
      const line = (head ? head.textContent : "").trim().replace(/[.:!]+$/, "");
      say.textContent = `${line ? line + ". " : ""}The result is below.`;
    });
  }
});
