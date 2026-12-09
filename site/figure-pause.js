// Pause and play a moving figure: swaps its picture for the last frame, drawn still, and back.
// Moving content that lasts more than five seconds needs a way to stop it (WCAG 2.2.2).
// Each button's name says which picture it stops ("Pause the black-hole picture"), so a
// screen reader doesn't read out a row of identical "Pause" buttons (WCAG 2.4.6). The name
// starts with the visible word, so speech control still finds it (WCAG 2.5.3).
// The words follow the page's language (<html lang>), so one file serves English and Spanish.
// It stores nothing. With reduced motion, the figure is already still and the button stays hidden.
document.addEventListener("DOMContentLoaded", () => {
  const es = document.documentElement.lang.startsWith("es");
  const word = es ? { pause: "Pausar", play: "Reproducir" } : { pause: "Pause", play: "Play" };
  for (const fig of document.querySelectorAll(".fig--motion")) {
    const img = fig.querySelector("img[data-still]");
    const button = fig.querySelector(".fig__pause");
    if (!img || !button) continue;
    const moving = img.getAttribute("src");
    const still = img.dataset.still;
    const what = button.dataset.what;
    const name = () => { if (what) button.setAttribute("aria-label", `${button.textContent} ${what}`); };
    let plays = 0;
    let paused = false;
    button.textContent = word.pause;
    button.hidden = false;
    name();
    button.addEventListener("click", () => {
      // a fresh address each time, so the animation starts again from the beginning
      img.src = paused ? `${moving}#play${++plays}` : still;
      paused = !paused;
      button.textContent = paused ? word.play : word.pause;
      name();
    });
  }
});
