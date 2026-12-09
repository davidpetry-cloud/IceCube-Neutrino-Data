"""Idea B, the alert desk: every number and generated block for site/alert-desk.html.

Reads data/raw/IceCat-1/IceCube_Gold_Bronze_Tracks.csv (run scripts/pull_data.py first).
Writes:
  - site/data/idea-b.json: every number the page quotes;
  - the blocks between <!-- cards:start/end -->, <!-- bands:start/end --> and
    <!-- sky:start/end --> in site/alert-desk.html, and the same blocks in Spanish in
    es/site/alert-desk.html (write_page_es).

The chance on each card is IceCat-1's SIGNAL ("signalness"): the share of alerts with this
energy and direction expected to be astrophysical, assuming an E^-2.19 spectrum. It describes
a kind of alert, not one event.

The twelve cards are chosen by rule, not by hand: one alert near each twelfth of the range of
chances, then three named alerts swapped in for their nearest neighbours (the 2017 TXS 0506+056
alert, the most energetic alert, and the highest chance). The order is a fixed shuffle (seed
below), checked so the chances don't simply rise or fall along the row.
Sky regions: south below -5 degrees, around the equator -5 to +30, far north above +30.
Run: .venv/bin/python -I scripts/make_idea_b.py
"""
import csv
import json
import math
import pathlib
import random
import re
import statistics

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "raw" / "IceCat-1" / "IceCube_Gold_Bronze_Tracks.csv"
PAGE = ROOT / "site" / "alert-desk.html"
PAGE_ES = ROOT / "es" / "site" / "alert-desk.html"
JSON_OUT = ROOT / "site" / "data" / "idea-b.json"
SEED = 20261204
MUST = ["IC170922A", "IC171108A"]     # TXS 0506+056's alert; the most energetic alert
BANDS = [(0, 0.2), (0.2, 0.4), (0.4, 0.6), (0.6, 0.8), (0.8, 1.0001)]
REGIONS = [("south", "The southern sky", -91, -5), ("equator", "Around the equator", -5, 30), ("north", "The far northern sky", 30, 91)]
MONTHS = "January February March April May June July August September October November December".split()
# Spanish: region names (as a label, and after "de"), and month names
REGIONS_ES = {"south": ("El cielo del sur", "del cielo del sur"), "equator": ("Alrededor del ecuador", "de alrededor del ecuador"),
              "north": ("El extremo norte del cielo", "del extremo norte del cielo")}
MESES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()
NBSP = "\u00a0"    # Spanish writes "74 %"; a space that never breaks keeps the number with its sign


def load():
    out = []
    for r in csv.DictReader(open(SRC, newline="")):
        d = r["START"][:10]
        y, m, day = (int(x) for x in d.split("-"))
        out.append({"name": r["NAME"], "date": d, "date_text": f"{day} {MONTHS[m - 1]} {y}",
                    "gold": r["I3TYPE"].endswith("gold"), "energy": float(r["ENERGY"]),
                    "dec": float(r["DEC"]), "ra": float(r["RA"]), "signal": float(r["SIGNAL"]),
                    "far": float(r["FAR"])})
    return out


def region(dec):
    for key, label, lo, hi in REGIONS:
        if lo <= dec < hi:
            return key, label


def pct(x):
    """Whole percents, but never round up to a certain-looking 100%."""
    return f"{100 * x:.1f}%" if x > 0.99 else f"{round(100 * x)}%"


def fmt_energy(e):
    return f"{e:,.0f} TeV"


def pct_es(x):
    """As pct, in Spanish style: decimal comma, and a space before the sign (74 %, 99,7 %)."""
    return (f"{100 * x:.1f}".replace(".", ",") if x > 0.99 else f"{round(100 * x)}") + NBSP + "%"


def num_es(x):
    """Spanish style: a period between thousands, a comma for decimals (20.000; 156,3)."""
    text = f"{int(x):,}" if float(x).is_integer() else f"{x:,g}"
    return text.replace(",", "\0").replace(".", ",").replace("\0", ".")


def date_es(d):
    y, m, day = (int(x) for x in d.split("-"))
    return f"{day} de {MESES[m - 1]} de {y}"


def pick_cards(alerts):
    s = sorted(alerts, key=lambda a: a["signal"])
    lo, hi = s[0]["signal"], s[-1]["signal"]
    chosen = []
    for i in range(12):
        target = lo + (hi - lo) * (i + 0.5) / 12
        best = min((a for a in s if a not in chosen), key=lambda a: abs(a["signal"] - target))
        chosen.append(best)
    named = [a for a in alerts if a["name"] in MUST] + [s[-1]]
    for a in named:
        if a in chosen:
            continue
        swap = min((c for c in chosen if c not in named), key=lambda c: abs(c["signal"] - a["signal"]))
        chosen[chosen.index(swap)] = a
    rng = random.Random(SEED)
    while True:
        rng.shuffle(chosen)
        sig = [c["signal"] for c in chosen]
        rises = sum(b > a for a, b in zip(sig, sig[1:]))
        if 4 <= rises <= 7 and abs(sig[0] - sig[-1]) < 0.5:   # no steady rise or fall, ends not extreme
            return chosen


def hexagon(cx, cy, r):
    pts = [(cx + r * math.cos(math.radians(90 + 60 * k)), cy + r * math.sin(math.radians(90 + 60 * k))) for k in range(6)]
    return "M" + "L".join(f"{x:.2f} {y:.2f}" for x, y in pts) + "Z"


def card_figs(a, i):
    """The card's two small pictures, the same in both languages."""
    hid = f"hx{i}"
    # the chance as a level: a hexagon filled from the bottom
    hx = hexagon(40, 40, 36)
    top = 40 + 36 - 72 * a["signal"]
    fill = (f'<svg class="hexfill" viewBox="0 0 80 80" aria-hidden="true" focusable="false">'
            f'<defs><clipPath id="{hid}"><path d="{hx}"/></clipPath></defs>'
            f'<rect class="hexfill__level" clip-path="url(#{hid})" x="0" y="{top:.1f}" width="80" height="{80 - top:.1f}"/>'
            f'<path class="hexfill__edge" d="{hx}"/></svg>')
    # where in the sky: a band from south (bottom) to north (top); a dashed path drifts in to the alert's height
    y = 50 - 44 * math.sin(math.radians(a["dec"]))
    sky = (f'<svg class="minisky" viewBox="0 0 120 100" aria-hidden="true" focusable="false">'
           f'<rect class="minisky__band" x="1" y="1" width="118" height="98" rx="6"/>'
           f'<path class="minisky__eq" d="M6 50H114"/>'
           f'<path class="minisky__nu" d="M6 {y:.1f}H82"/><circle class="minisky__dot" cx="88" cy="{y:.1f}" r="6"/></svg>')
    return fill + sky


def badge(gold, word):
    return (f'<span class="badge badge--gold"><svg viewBox="0 0 12 12" aria-hidden="true" focusable="false"><path d="M6 1L11 6L6 11L1 6Z"/></svg>{word}</span>'
            if gold else
            f'<span class="badge badge--bronze"><svg viewBox="0 0 12 12" aria-hidden="true" focusable="false"><circle cx="6" cy="6" r="4"/></svg>{word}</span>')


def card_html(a, i):
    key, label = region(a["dec"])
    kind = badge(a["gold"], "Gold" if a["gold"] else "Bronze")
    return f"""      <li class="alert-card" data-signal="{a['signal']}" data-name="{a['name']}">
        <label class="alert-card__pick"><input type="checkbox" name="send" value="{a['name']}" aria-describedby="ct-{a['name']} c-{a['name']}"> <span class="sr">Send telescopes to </span>{a['name']}</label>
        <p class="alert-card__meta">{a['date_text']} {kind}</p>
        <div class="alert-card__figs">{card_figs(a, i)}</div>
        <dl class="alert-card__facts">
          <div><dt id="ct-{a['name']}">Chance it was made in deep space</dt><dd class="alert-card__chance" id="c-{a['name']}">{pct(a['signal'])}</dd></div>
          <div><dt>Energy</dt><dd>{fmt_energy(a['energy'])}</dd></div>
          <div><dt>Sky</dt><dd>{label}, {a['dec']:+.0f}°</dd></div>
        </dl>
      </li>"""


def card_html_es(a, i):
    """card_html in Spanish. Keep the two in step."""
    key, _ = region(a["dec"])
    kind = badge(a["gold"], "Oro" if a["gold"] else "Bronce")
    return f"""      <li class="alert-card" data-signal="{a['signal']}" data-name="{a['name']}">
        <label class="alert-card__pick"><input type="checkbox" name="send" value="{a['name']}" aria-describedby="ct-{a['name']} c-{a['name']}"> <span class="sr">Enviar los telescopios a </span>{a['name']}</label>
        <p class="alert-card__meta">{date_es(a['date'])} {kind}</p>
        <div class="alert-card__figs">{card_figs(a, i)}</div>
        <dl class="alert-card__facts">
          <div><dt id="ct-{a['name']}">Probabilidad de origen en el espacio profundo</dt><dd class="alert-card__chance" id="c-{a['name']}">{pct_es(a['signal'])}</dd></div>
          <div><dt>Energía</dt><dd>{num_es(round(a['energy']))} TeV</dd></div>
          <div><dt>Cielo</dt><dd>{REGIONS_ES[key][0]}, {a['dec']:+.0f}°</dd></div>
        </dl>
      </li>"""


def band_svg(alerts, ident, title, desc, cols=25):
    r, gx, gy = 9, 21, 19
    rows = math.ceil(len(alerts) / cols) or 1
    w, h = cols * gx + 12, rows * gy + 14
    out = [f'<svg class="hexband" viewBox="0 0 {w} {h}" role="img" aria-labelledby="{ident}-t {ident}-d">',
           f'<title id="{ident}-t">{title}</title><desc id="{ident}-d">{desc}</desc>']
    for k, a in enumerate(sorted(alerts, key=lambda a: a["signal"])):
        cx = 6 + gx / 2 + (k % cols) * gx + (gx / 2 if (k // cols) % 2 else 0) * 0
        cy = 7 + gy / 2 + (k // cols) * gy
        hx = hexagon(cx, cy, r)
        cid = f"{ident}{k}"
        top = cy + r - 2 * r * a["signal"]
        out.append(f'<clipPath id="{cid}"><path d="{hx}"/></clipPath>'
                   f'<rect class="hexband__level" clip-path="url(#{cid})" x="{cx - r:.1f}" y="{top:.2f}" width="{2 * r}" height="{cy + r - top:.2f}"/>'
                   f'<path class="hexband__edge" d="{hx}"/>')
    out.append("</svg>")
    return "".join(out)


def replace_block(text, name, block):
    pat = re.compile(rf"(<!-- {name}:start[^>]*-->\n).*?(<!-- {name}:end -->)", re.S)
    assert pat.search(text), f"markers for {name} not found"
    return pat.sub(lambda m: m.group(1) + block + "\n" + m.group(2), text)


def main():
    alerts = load()
    sig = [a["signal"] for a in alerts]
    gold = [a for a in alerts if a["gold"]]
    bronze = [a for a in alerts if not a["gold"]]
    top_e = max(alerts, key=lambda a: a["energy"])
    loge = [math.log10(a["energy"]) for a in alerts]
    corr = statistics.correlation(loge, sig)
    stats = {
        "source": "IceCat-1 (IceCube Collaboration, ApJS 269, 25, 2023), doi:10.7910/DVN/SCRUCD, CC0 1.0",
        "alerts": len(alerts), "first": min(a["date"] for a in alerts), "last": max(a["date"] for a in alerts),
        "expected_from_space": round(sum(sig), 1), "expected_from_air": round(len(alerts) - sum(sig), 1),
        "gold": {"count": len(gold), "mean_chance": round(statistics.mean(a["signal"] for a in gold), 3)},
        "bronze": {"count": len(bronze), "mean_chance": round(statistics.mean(a["signal"] for a in bronze), 3)},
        "at_least_90": sum(s >= 0.9 for s in sig),
        "most_energetic": {"name": top_e["name"], "energy_tev": top_e["energy"], "chance": top_e["signal"]},
        "corr_log_energy_chance": round(corr, 2),
        "bands": [], "regions": [],
    }
    for lo, hi in BANDS:
        inside = [a for a in alerts if lo <= a["signal"] < hi]
        stats["bands"].append({"from": lo, "to": min(hi, 1), "count": len(inside), "expected_from_space": round(sum(a["signal"] for a in inside), 1)})
    for key, label, lo, hi in REGIONS:
        inside = [a for a in alerts if lo <= a["dec"] < hi]
        stats["regions"].append({"key": key, "label": label, "count": len(inside), "median_chance": round(statistics.median(a["signal"] for a in inside), 3),
                                 "expected_from_space": round(sum(a["signal"] for a in inside), 1)})
    cards = pick_cards(alerts)
    # Through the Earth: at the South Pole, an alert from north of the sky's equator (Dec > 0)
    # came up from below. Its path through the rock is a chord, 2 R sin(Dec), with R = 6,371 km.
    up = [a for a in alerts if a["dec"] > 0]
    chords = [2 * 6371 * math.sin(math.radians(a["dec"])) for a in up]
    stats["through_earth"] = {"count": len(up), "median_km": round(statistics.median(chords)), "max_km": round(max(chords)),
                              "expected_from_deep_space": round(sum(a["signal"] for a in up), 1)}
    # Energy: the middle chance by energy, and how many came up through the Earth (Dec > 0)
    stats["energy_bands"] = []
    for lo, hi in ((0, 150), (150, 300), (300, 1000), (1000, math.inf)):
        g = [a for a in alerts if lo <= a["energy"] < hi]
        stats["energy_bands"].append({"from_tev": lo, "to_tev": hi if hi != math.inf else None, "count": len(g),
                                      "median_chance": round(statistics.median(a["signal"] for a in g), 3),
                                      "through_earth": sum(a["dec"] > 0 for a in g)})
    stats["energy_median_tev"] = round(statistics.median(a["energy"] for a in alerts), 1)
    stats["cards"] = [{k: c[k] for k in ("name", "date", "gold", "energy", "dec", "signal")} for c in cards]
    JSON_OUT.parent.mkdir(exist_ok=True)
    JSON_OUT.write_text(json.dumps(stats, indent=2) + "\n")

    write_page(alerts, stats, cards)
    write_page_es(alerts, stats, cards)
    print(json.dumps({k: stats[k] for k in ("alerts", "expected_from_space", "gold", "bronze", "at_least_90", "most_energetic", "corr_log_energy_chance", "bands", "regions", "through_earth", "energy_bands", "energy_median_tev")}, indent=1))
    print("cards:", [(c["name"], c["signal"], "G" if c["gold"] else "B") for c in cards])


def write_page(alerts, stats, cards):
    page = PAGE.read_text()
    page = replace_block(page, "cards", "\n".join(card_html(c, i) for i, c in enumerate(cards)))
    rows = []
    for b, (lo, hi) in zip(stats["bands"], BANDS):
        inside = [a for a in alerts if lo <= a["signal"] < hi]
        span = f"{round(lo * 100)}–{round(min(hi, 1) * 100)}%"
        art = "an" if span.startswith("8") else "a"  # "an 80–100%": said "an eighty"
        title = f"Alerts with {art} {span} chance"
        desc = (f"{b['count']} hexagons, one per alert with {art} {span} chance of being made in deep space, each filled to its "
                f"own chance. Together about {b['expected_from_space']:g} of them are expected to have been made in deep space.")
        rows.append(f"""    <div class="band">
      <p class="band__label"><strong>{span}</strong> <span>{b['count']} alerts · about {b['expected_from_space']:g} made in deep space</span></p>
      {band_svg(inside, f"b{round(lo * 10)}", title, desc)}
    </div>""")
    page = replace_block(page, "bands", "\n".join(rows))
    rows = []
    for rg in stats["regions"]:
        inside = [a for a in alerts if region(a["dec"])[0] == rg["key"]]
        desc = (f"{rg['count']} hexagons, one per alert from {rg['label'].lower()}, sorted by chance and each filled to it. "
                f"The middle alert has a {pct(rg['median_chance'])} chance.")
        rows.append(f"""    <div class="band">
      <p class="band__label"><strong>{rg['label']}</strong> <span>{rg['count']} alerts · middle chance {pct(rg['median_chance'])}</span></p>
      {band_svg(inside, f"s{rg['key']}", rg['label'], desc)}
    </div>""")
    page = replace_block(page, "sky", "\n".join(rows))
    PAGE.write_text(page)


def write_page_es(alerts, stats, cards):
    """write_page in Spanish, for es/site/alert-desk.html. Keep the two in step: same pictures
    and numbers, Spanish words and number style."""
    page = PAGE_ES.read_text()
    page = replace_block(page, "cards", "\n".join(card_html_es(c, i) for i, c in enumerate(cards)))
    rows = []
    for b, (lo, hi) in zip(stats["bands"], BANDS):
        inside = [a for a in alerts if lo <= a["signal"] < hi]
        span = f"{round(lo * 100)}–{round(min(hi, 1) * 100)}{NBSP}%"
        title = f"Alertas con una probabilidad de {span}"
        desc = (f"{b['count']} hexágonos, uno por cada alerta con una probabilidad de {span} de haberse originado en el espacio "
                f"profundo, cada uno lleno hasta su propia probabilidad. En total, se espera que unas {num_es(b['expected_from_space'])} "
                f"de ellas se hayan originado en el espacio profundo.")
        rows.append(f"""    <div class="band">
      <p class="band__label"><strong>{span}</strong> <span>{b['count']} alertas · unas {num_es(b['expected_from_space'])} del espacio profundo</span></p>
      {band_svg(inside, f"b{round(lo * 10)}", title, desc)}
    </div>""")
    page = replace_block(page, "bands", "\n".join(rows))
    rows = []
    for rg in stats["regions"]:
        inside = [a for a in alerts if region(a["dec"])[0] == rg["key"]]
        label, of = REGIONS_ES[rg["key"]]
        desc = (f"{rg['count']} hexágonos, uno por cada alerta {of}, ordenados por probabilidad y cada uno lleno hasta ella. "
                f"La alerta del medio tiene una probabilidad de {pct_es(rg['median_chance'])}.")
        rows.append(f"""    <div class="band">
      <p class="band__label"><strong>{label}</strong> <span>{rg['count']} alertas · probabilidad mediana {pct_es(rg['median_chance'])}</span></p>
      {band_svg(inside, f"s{rg['key']}", label, desc)}
    </div>""")
    page = replace_block(page, "sky", "\n".join(rows))
    PAGE_ES.write_text(page)


if __name__ == "__main__":
    main()
