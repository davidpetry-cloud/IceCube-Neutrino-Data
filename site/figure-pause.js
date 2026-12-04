// Pause and play a moving figure: swaps its picture for the last frame, drawn still, and back.
// Moving content that lasts more than five seconds needs a way to stop it (WCAG 2.2.2).
// It stores nothing. With reduced motion, the figure is already still and the button stays hidden.
document.addEventListener("DOMContentLoaded", () => {
  for (const fig of document.querySelectorAll(".fig--motion")) {
    const img = fig.querySelector("img[data-still]");
    const button = fig.querySelector(".fig__pause");
    if (!img || !button) continue;
    const moving = img.getAttribute("src");
    const still = img.dataset.still;
    let plays = 0;
    button.hidden = false;
    button.addEventListener("click", () => {
      const paused = button.textContent === "Play";
      // a fresh address each time, so the animation starts again from the beginning
      img.src = paused ? `${moving}#play${++plays}` : still;
      button.textContent = paused ? "Pause" : "Play";
    });
  }
});
