// The Alert Desk: adds up the chances of the alerts you pick. It only does sums on this page:
// it stores nothing and sends nothing. Without it, the page tells you how to add them yourself.
(() => {
  const LIMIT = 4;
  document.addEventListener("DOMContentLoaded", () => {
    const desk = document.getElementById("desk");
    if (!desk) return;
    const boxes = [...desk.querySelectorAll('input[name="send"]')];
    const $ = (id) => document.getElementById(id);
    const count = $("desk-count"), sum = $("tally-sum"), all = $("tally-all"), say = $("tally-say");
    $("tally").hidden = false;
    $("desk-nojs").hidden = true;

    const pct = (x) => (x < 0.005 ? "under 1%" : x > 0.99 ? `${(x * 100).toFixed(1)}%` : `${Math.round(x * 100)}%`);
    const one = (x) => x.toFixed(1);
    const chanceOf = (box) => Number(box.closest(".alert-card").dataset.signal);

    function update(changed) {
      let picked = boxes.filter((b) => b.checked);
      if (picked.length > LIMIT && changed) {
        changed.checked = false;
        picked = boxes.filter((b) => b.checked);
        say.textContent = `The telescopes have time for ${LIMIT}. Uncheck one to swap it.`;
        return;
      }
      boxes.forEach((b) => b.closest(".alert-card").classList.toggle("is-picked", b.checked));
      const chances = picked.map(chanceOf);
      const total = chances.reduce((a, b) => a + b, 0);
      const every = chances.reduce((a, b) => a * b, 1);
      const n = picked.length;
      count.textContent = `You've picked ${n} of ${LIMIT}.`;
      if (n === 0) {
        // words, not a dash: a screen reader may read "—" aloud as "em dash"
        sum.textContent = "None yet";
        all.textContent = "None yet";
        say.textContent = `Pick ${LIMIT} alerts to see your total.`;
        return;
      }
      sum.textContent = `about ${one(total)} of ${n}`;
      all.textContent = pct(every);
      say.textContent = n < LIMIT
        ? `Picked ${n}. Pick ${LIMIT - n} more.`
        : `You can expect about ${one(total)} of your four to have been made in deep space, and about ${one(LIMIT - total)} in our air. ` +
          `The chance that all four were made in deep space is ${pct(every)}.`;
    }

    desk.addEventListener("change", (e) => {
      if (e.target.matches('input[name="send"]')) update(e.target);
    });
    $("desk-reset").addEventListener("click", () => {
      boxes.forEach((b) => { b.checked = false; });
      update();
      say.textContent = "Cleared. Pick four alerts to start again.";
      boxes[0].focus();
    });
    update();
  });
})();
