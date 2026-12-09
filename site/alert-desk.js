// The Alert Desk: adds up the chances of the alerts you pick. It only does sums on this page:
// it stores nothing and sends nothing. Without it, the page tells you how to add them yourself.
// The words and number style follow the page's language (<html lang>): English or Spanish.
(() => {
  const LIMIT = 4;
  const WORDS = {
    en: {
      dec: (x, d) => x.toFixed(d),
      under1: "under 1%",
      percent: (s) => `${s}%`,
      full: (n) => `The telescopes have time for ${n}. Uncheck one to swap it.`,
      count: (n, k) => `You've picked ${n} of ${k}.`,
      // words, not a dash: a screen reader may read "—" aloud as "em dash"
      none: "None yet",
      start: (k) => `Pick ${k} alerts to see your total.`,
      about: (x, n) => `about ${x} of ${n}`,
      more: (n, left) => `Picked ${n}. Pick ${left} more.`,
      done: (space, air, all) => `You can expect about ${space} of your four to have been made in deep space, and about ${air} in our air. ` +
        `The chance that all four were made in deep space is ${all}.`,
      cleared: "Cleared. Pick four alerts to start again.",
    },
    es: {
      dec: (x, d) => x.toFixed(d).replace(".", ","),          // decimal comma: 0,7
      under1: "menos de 1 %",
      percent: (s) => `${s} %`,                          // "74 %", with a space that never breaks
      full: (n) => `Los telescopios tienen tiempo para ${n}. Desmarca una para cambiarla.`,
      count: (n, k) => `Elegiste ${n} de ${k}.`,
      none: "Ninguna todavía",
      start: (k) => `Elige ${k} alertas para ver tu total.`,
      about: (x, n) => `unas ${x} de ${n}`,
      more: (n, left) => `Elegiste ${n}. Elige ${left} más.`,
      done: (space, air, all) => `Puedes esperar que unas ${space} de tus cuatro se hayan originado en el espacio profundo, y unas ${air} en nuestra atmósfera. ` +
        `La probabilidad de que las cuatro se hayan originado en el espacio profundo es de ${all}.`,
      cleared: "Listo, todo borrado. Elige cuatro alertas para empezar de nuevo.",
    },
  };
  document.addEventListener("DOMContentLoaded", () => {
    const desk = document.getElementById("desk");
    if (!desk) return;
    const w = document.documentElement.lang.startsWith("es") ? WORDS.es : WORDS.en;
    const boxes = [...desk.querySelectorAll('input[name="send"]')];
    const $ = (id) => document.getElementById(id);
    const count = $("desk-count"), sum = $("tally-sum"), all = $("tally-all"), say = $("tally-say");
    $("tally").hidden = false;
    $("desk-nojs").hidden = true;

    const pct = (x) => (x < 0.005 ? w.under1 : w.percent(x > 0.99 ? w.dec(x * 100, 1) : String(Math.round(x * 100))));
    const one = (x) => w.dec(x, 1);
    const chanceOf = (box) => Number(box.closest(".alert-card").dataset.signal);

    function update(changed) {
      let picked = boxes.filter((b) => b.checked);
      if (picked.length > LIMIT && changed) {
        changed.checked = false;
        picked = boxes.filter((b) => b.checked);
        say.textContent = w.full(LIMIT);
        return;
      }
      boxes.forEach((b) => b.closest(".alert-card").classList.toggle("is-picked", b.checked));
      const chances = picked.map(chanceOf);
      const total = chances.reduce((a, b) => a + b, 0);
      const every = chances.reduce((a, b) => a * b, 1);
      const n = picked.length;
      count.textContent = w.count(n, LIMIT);
      if (n === 0) {
        sum.textContent = w.none;
        all.textContent = w.none;
        say.textContent = w.start(LIMIT);
        return;
      }
      sum.textContent = w.about(one(total), n);
      all.textContent = pct(every);
      say.textContent = n < LIMIT ? w.more(n, LIMIT - n) : w.done(one(total), one(LIMIT - total), pct(every));
    }

    desk.addEventListener("change", (e) => {
      if (e.target.matches('input[name="send"]')) update(e.target);
    });
    $("desk-reset").addEventListener("click", () => {
      boxes.forEach((b) => { b.checked = false; });
      update();
      say.textContent = w.cleared;
      boxes[0].focus();
    });
    update();
  });
})();
