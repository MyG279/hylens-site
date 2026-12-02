"""Page unique « Hydratation & sport » (remplace les pages Hydratation et Sport) :
1. titre + promesse + à qui ça s'adresse ; 2. le principe en 3 repères ; 3. un graphique (sodium perdu
selon la durée, repère du jour) ; 4. les facteurs au-delà du sport ; 5. passerelle Recettes + app.
Modèle du graphique = celui de l'app (apps/mobile/src/domain/sportSession.ts) : sueur 0,4 / 0,7 / 1,0 L/h,
sodium de la sueur 25 / 40 / 55 mmol/L, 1 mmol = 23 mg, au tempéré (10–20 °C), adulte de 70 kg."""
import json
from pages import e, ARROW, DATA, head, header, footer, rel, other, num, p_hyd, p_hub, p_home
from sections import ANIM_JS

SERIES = [("light", 0.4, 25, "#3DD6D0"), ("moderate", 0.7, 40, "#FFD66B"), ("intense", 1.0, 55, "#FF8A7D")]
def na_per_h(rate, mmol): return rate * mmol * 23   # mg de sodium par heure

T = {
 "fr": {
   "title": "Hydratation et sport : combien boire, électrolytes | Hylens IA",
   "desc": "Combien boire avant, pendant et après le sport, et le rôle du sodium, du potassium, du magnésium et du calcium : les repères d’hydratation de Hylens.",
   "eyebrow": "Hydratation & sport",
   "c_eyebrow": "En un graphique",
   "c_title": "Le sodium perdu, selon la durée de l’effort.",
   "series": ["Effort léger", "Effort modéré", "Effort intense"],
   "x": "Durée de l’effort",
   "y": "Sodium perdu (mg)",
   "ref": "Repère du jour : 2 000 mg",
   "anchor": "1 h modérée ≈ 640 mg",
   "h": "h",
   "caption": [
       "Plus l’effort est long et intense, plus le sodium perdu grimpe.",
       "Une heure modérée représente environ un tiers du repère du jour ; trois heures intenses le dépassent.",
       "Moyennes pour 70 kg entre 10 et 20 °C (ACSM 2007, Baker 2017). Par forte chaleur, comptez environ 30 % de plus.",
     ],
   "table": "Voir les valeurs",
   "t_dur": "Durée",
   "f_eyebrow": "Au-delà du sport",
   "f_title": "Quatre situations qui changent la donne.",
   "factors": [
       ("temp", "Chaleur, humidité… ou froid", "Plus de sueur à la chaleur. Au froid, les vêtements couvrants font transpirer sans qu’on le sente."),
       ("gut", "Pertes digestives", "Diarrhée ou vomissements font perdre eau et sel. Si cela dure plus d’une journée, demandez conseil."),
       ("pill", "Médicaments et alimentation", "Diurétiques, alcool, régime très salé ou sans sel changent vos besoins. Parlez-en à votre médecin."),
       ("glass", "Trop d’eau pure", "Boire bien plus que ce que l’on perd dilue le sodium du corps. Buvez selon votre soif."),
     ],
 },
 "en": {
   "title": "Hydration and sport: how much to drink, electrolytes | Hylens IA",
   "desc": "How much to drink before, during and after sport, and the role of sodium, potassium, magnesium and calcium: Hylens hydration benchmarks.",
   "eyebrow": "Hydration & sport",
   "c_eyebrow": "In one chart",
   "c_title": "Sodium lost, by length of effort.",
   "series": ["Light effort", "Moderate effort", "Intense effort"],
   "x": "Length of effort",
   "y": "Sodium lost (mg)",
   "ref": "Daily benchmark: 2,000 mg",
   "anchor": "1 h moderate ≈ 640 mg",
   "h": "h",
   "caption": [
       "The longer and harder the effort, the more sodium you lose.",
       "One moderate hour is about a third of the daily benchmark; three intense hours go past it.",
       "Averages for 70 kg between 10 and 20 °C (ACSM 2007, Baker 2017). In strong heat, count about 30 % more.",
     ],
   "table": "See the values",
   "t_dur": "Duration",
   "f_eyebrow": "Beyond sport",
   "f_title": "Four situations that change the picture.",
   "factors": [
       ("temp", "Heat, humidity… or cold", "More sweat in the heat. In the cold, covering clothes make you sweat without noticing."),
       ("gut", "Digestive losses", "Diarrhoea or vomiting take away water and salt. If it lasts more than a day, get advice."),
       ("pill", "Medication and diet", "Diuretics, alcohol, a very salty or salt-free diet change your needs. Ask your doctor."),
       ("glass", "Too much plain water", "Drinking far more than you lose dilutes your body’s sodium. Drink to thirst."),
     ],
 },
}

ICONS = {
  "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
  "salt": '<path d="M8 9h8l-1 11H9z"/><path d="M9 9V6a3 3 0 0 1 6 0v3"/><path d="M11 4h.01M13 4h.01"/>',
  "snow": '<path d="M12 3v18M4.2 7.5l15.6 9M4.2 16.5l15.6-9"/><path d="m9 4 3 2 3-2M9 20l3-2 3 2"/>',
  "temp": '<path d="M14 14.8V5a2 2 0 0 0-4 0v9.8a4 4 0 1 0 4 0z"/><path d="M12 9v7"/>',
  "gut": '<path d="M7 4c0 3 2 4 5 4s5 1 5 4-2 4-5 4-5 1-5 4"/>',
  "pill": '<rect x="3" y="9" width="18" height="6" rx="3" transform="rotate(-35 12 12)"/><path d="m10 8.5 4 7"/>',
  "glass": '<path d="M6 3h12l-1.5 17a1.5 1.5 0 0 1-1.5 1.4H9a1.5 1.5 0 0 1-1.5-1.4z"/><path d="M7 9h10"/>',
}
def icon(k): return f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">{ICONS[k]}</svg>'

def chart(l):
    t = T[l]; W, H, ml, mr, mt, mb = 680, 380, 64, 128, 24, 48
    pw, ph = W - ml - mr, H - mt - mb
    X = lambda h: ml + h / 3 * pw
    Y = lambda mg: mt + ph - mg / 4000 * ph
    grid = "".join(f'<line class="gl" x1="{ml}" x2="{W - mr}" y1="{Y(v):.1f}" y2="{Y(v):.1f}"/><text class="ax" x="{ml - 10}" y="{Y(v) + 4:.1f}" text-anchor="end">{f"{v:,}".replace(",", " " if l == "fr" else ",")}</text>' for v in range(0, 4001, 1000))
    xt = "".join(f'<text class="ax" x="{X(h):.1f}" y="{H - mb + 22}" text-anchor="middle">{h} {t["h"]}</text>' for h in range(4))
    lines = []
    for (k, rate, mmol, c), name in zip(SERIES, t["series"]):
        v = na_per_h(rate, mmol)
        lines.append(f'<line class="ln" x1="{X(0)}" y1="{Y(0):.1f}" x2="{X(3):.1f}" y2="{Y(3 * v):.1f}" stroke="{c}" pathLength="1"/>'
                     f'<text class="dl" x="{X(3) + 10:.1f}" y="{Y(3 * v) + 4:.1f}">{e(name.split()[-1])}</text>')
    ref = f'<line class="ref" x1="{ml}" x2="{W - mr}" y1="{Y(2000):.1f}" y2="{Y(2000):.1f}"/><text class="reft" x="{ml + 8}" y="{Y(2000) - 8:.1f}">{e(t["ref"])}</text>'
    av = na_per_h(0.7, 40)
    anchor = (f'<circle class="anc" cx="{X(1):.1f}" cy="{Y(av):.1f}" r="7"/>'
              f'<text class="anct" x="{X(1) + 12:.1f}" y="{Y(av) + 26:.1f}">{e(t["anchor"])}</text>')
    hover = f'<line class="cross" id="cross" x1="0" x2="0" y1="{mt}" y2="{mt + ph}" hidden/>' + "".join(f'<circle class="hp" id="hp{i}" r="5" fill="{c}" hidden/>' for i, (_, _, _, c) in enumerate(SERIES))
    svg = (f'<svg class="na-chart" id="naChart" viewBox="0 0 {W} {H}" role="img" aria-label="{e(t["c_title"])}">{grid}{xt}'
           f'<text class="ax" x="{ml + pw / 2:.1f}" y="{H - 6}" text-anchor="middle">{e(t["x"])}</text>{ref}{"".join(lines)}{anchor}{hover}'
           f'<rect id="hit" x="{ml}" y="{mt}" width="{pw}" height="{ph}" fill="transparent"/></svg>')
    legend = "".join(f'<li style="--c:{c}">{e(n)}</li>' for (_, _, _, c), n in zip(SERIES, t["series"]))
    rows = "".join(f"<tr><th scope=\"row\">{num(h, l) if h % 1 else int(h)} {t['h']}</th>" + "".join(f"<td>{round(h * na_per_h(r, m), -1):.0f} mg</td>" for _, r, m, _ in SERIES) + "</tr>" for h in (0.5, 1, 2, 3))
    table = f'<details class="vals"><summary>{e(t["table"])}</summary><table><thead><tr><th scope="col">{e(t["t_dur"])}</th>{"".join(f"<th scope=col>{e(n)}</th>" for n in t["series"])}</tr></thead><tbody>{rows}</tbody></table></details>'
    cfg = {"W": W, "ml": ml, "pw": pw, "mt": mt, "ph": ph, "per_h": [na_per_h(r, m) for _, r, m, _ in SERIES], "names": t["series"], "h": t["h"], "comma": l == "fr"}
    return f"""
  <section class="sec alt" id="graphique">
    <div class="wrap ch-wrap">
      <div class="sec-head"><span class="eyebrow">{e(t["c_eyebrow"])}</span><h2>{e(t["c_title"])}</h2></div>
      <div class="chart-card" data-anim>
        <div class="c-top"><span class="c-y">{e(t["y"])}</span><ul class="c-leg">{legend}</ul></div>
        <div class="c-plot">{svg}<div class="tip" id="tip" hidden></div></div>
        <ul class="caption">{"".join(f"<li>{e(x)}</li>" for x in t["caption"])}</ul>
        {table}
      </div>
    </div>
  </section>""", cfg

CHART_JS = """
(function () {
  var C = __CFG__, svg = document.getElementById("naChart"), hit = document.getElementById("hit"), tip = document.getElementById("tip"), cross = document.getElementById("cross");
  var dots = C.per_h.map(function (_, i) { return document.getElementById("hp" + i); });
  function n(x) { return (Math.round(x / 10) * 10).toLocaleString(C.comma ? "fr-FR" : "en-GB"); }
  function move(ev) {
    var r = svg.getBoundingClientRect(), k = C.W / r.width, x = (ev.clientX - r.left) * k;
    var h = Math.max(0, Math.min(3, (x - C.ml) / C.pw * 3)); h = Math.round(h * 4) / 4;
    var px = C.ml + h / 3 * C.pw;
    cross.setAttribute("x1", px); cross.setAttribute("x2", px); cross.removeAttribute("hidden");
    var html = "<b>" + (C.comma ? String(h).replace(".", ",") : h) + " " + C.h + "</b>";
    C.per_h.forEach(function (v, i) {
      var mg = v * h, py = C.mt + C.ph - mg / 4000 * C.ph;
      dots[i].setAttribute("cx", px); dots[i].setAttribute("cy", py); dots[i].removeAttribute("hidden");
      html += "<span><i style=\\"background:" + dots[i].getAttribute("fill") + "\\"></i>" + C.names[i] + " <em>" + n(mg) + " mg</em></span>";
    });
    tip.innerHTML = html; tip.hidden = false;
    var left = px / k; tip.style.left = Math.min(left + 14, r.width - tip.offsetWidth - 4) + "px";
  }
  function out() { tip.hidden = true; cross.setAttribute("hidden", ""); dots.forEach(function (d) { d.setAttribute("hidden", ""); }); }
  hit.addEventListener("pointermove", move); hit.addEventListener("pointerdown", move); hit.addEventListener("pointerleave", out);
})();
"""

V = {
 "fr": {
   "h1": ["Bien s’hydrater,", "c’est mieux performer"],
   "lede": "L’eau n’est pas qu’une boisson : elle refroidit votre corps, apporte l’énergie à vos muscles et vous aide à récupérer. Débutant ou confirmé, boire juste change vraiment vos séances.",
   "script": ["Plus d’eau,", "plus de possibilités"],
   "r_eyebrow": "Pourquoi l’hydratation compte dans le sport",
   "r_title": "Un rôle clé à chaque étape",
   "r_text": "Pendant l’effort, vous perdez de l’eau et des électrolytes en transpirant. Sans apport suffisant, le corps chauffe plus, le cœur travaille plus et l’effort paraît plus dur.",
   "roles": [
       ("drop", "Régule la température", "La sueur qui s’évapore refroidit le corps, même en plein effort."),
       ("bolt", "Maintient vos performances", "Bien hydraté, l’effort paraît moins dur et l’endurance tient plus longtemps."),
       ("muscle", "Aide la récupération", "L’eau apporte les nutriments aux muscles et aide à repartir plus vite."),
       ("shield", "Protège votre santé", "Elle limite le risque de coup de chaleur et de malaise à l’effort."),
     ],
   "n_eyebrow": "En chiffres",
   "n_title": ["Combien boire", "pendant le sport ?"],
   "nums": [
       ("drop", "Avant l’effort", "400 à 500 ml", "dans les 2 à 4 h avant"),
       ("dumbbell", "Pendant l’effort", "150 à 250 ml", "toutes les 15 à 20 minutes"),
       ("plus", "Après l’effort", "1,25 à 1,5 L", "par kg perdu pendant la séance"),
     ],
   "tl_intro": "Pour un adulte, en moyenne :",
   "tl": [
       ("drop", "Avant", "400 à 500 ml", "2 à 4 h avant la séance"),
       ("dumbbell", "Pendant", "150 à 250 ml", "toutes les 15 à 20 minutes, par petites gorgées"),
       ("plus", "Après", "1,25 à 1,5 L par kg perdu", "avec un peu de sel si la séance a duré plus d’1 h"),
     ],
   "tl_app": "Hylens adapte ces repères à votre poids, votre météo et vos séances",
   "s_title": ["Les signes d’une", "bonne hydratation"],
   "signs": [
       "Des urines claires ou jaune pâle",
       "Une énergie stable tout au long de la journée",
       "Pas de maux de tête ni de vertiges après l’effort",
     ],
   "src": "Repères : American College of Sports Medicine (2007), position conjointe ACSM, Académie de nutrition et diététique et Diététistes du Canada (2016).",
   "c_eyebrow": "Pour aller plus loin",
   "more_t": "Le sodium, la durée et les cas particuliers",
   "more_s": "Un graphique du sel perdu selon l’effort, et 4 situations qui changent vos besoins.",
   "more_open": "Afficher",
   "more_close": "Masquer",
   "a_title": ["Une hydratation sur mesure,", "pour chaque effort"],
   "a_text": "Avec Hylens, suivez ce que vous buvez, adaptez vos besoins à votre activité et atteignez vos objectifs plus facilement.",
   "a_feats": [
       ("drop", "Suivi de votre eau du jour"),
       ("chart", "Adaptation selon votre sport"),
       ("bolt", "Conseils personnalisés et rappels"),
     ],
   "ph_day": "Aujourd’hui",
   "ph_val": "1,8 L",
   "ph_goal": "sur 2,5 L",
   "ph_alt": "Aperçu de l’écran d’accueil de l’app Hylens",
 },
 "en": {
   "h1": ["Hydrate well,", "perform better"],
   "lede": "Water is more than a drink: it cools your body, carries energy to your muscles and helps you recover. Beginner or seasoned, drinking right really changes your workouts.",
   "script": ["More water,", "more possibilities"],
   "r_eyebrow": "Why hydration matters in sport",
   "r_title": "A key role at every stage",
   "r_text": "During exercise you lose water and electrolytes through sweat. Without enough intake, your body heats up, your heart works harder and the effort feels tougher.",
   "roles": [
       ("drop", "Regulates temperature", "Evaporating sweat cools the body, even mid-effort."),
       ("bolt", "Keeps you performing", "Well hydrated, effort feels easier and endurance lasts longer."),
       ("muscle", "Helps recovery", "Water carries nutrients to your muscles and helps you bounce back."),
       ("shield", "Protects your health", "It lowers the risk of heat illness and fainting during exercise."),
     ],
   "n_eyebrow": "By the numbers",
   "n_title": ["How much to drink", "during sport?"],
   "nums": [
       ("drop", "Before", "400 to 500 ml", "2 to 4 h before"),
       ("dumbbell", "During", "150 to 250 ml", "every 15 to 20 minutes"),
       ("plus", "After", "1.25 to 1.5 L", "per kg lost during the session"),
     ],
   "tl_intro": "For an adult, on average:",
   "tl": [
       ("drop", "Before", "400 to 500 ml", "2 to 4 h before the session"),
       ("dumbbell", "During", "150 to 250 ml", "every 15 to 20 minutes, in small sips"),
       ("plus", "After", "1.25 to 1.5 L per kg lost", "with a little salt if the session lasted over 1 h"),
     ],
   "tl_app": "Hylens adapts these benchmarks to your weight, weather and workouts",
   "s_title": ["Signs of", "good hydration"],
   "signs": [
       "Clear or pale yellow urine",
       "Steady energy throughout the day",
       "No headache or dizziness after exercise",
     ],
   "src": "Benchmarks: American College of Sports Medicine (2007), joint position of ACSM, Academy of Nutrition and Dietetics and Dietitians of Canada (2016).",
   "c_eyebrow": "Going further",
   "more_t": "Sodium, duration and special cases",
   "more_s": "A chart of salt lost by effort, and 4 situations that change your needs.",
   "more_open": "Show",
   "more_close": "Hide",
   "a_title": ["Hydration tailored", "to every effort"],
   "a_text": "With Hylens, track what you drink, adapt your needs to your activity and reach your goals more easily.",
   "a_feats": [
       ("drop", "Track your daily water"),
       ("chart", "Adjusted to your sport"),
       ("bolt", "Personal tips and reminders"),
     ],
   "ph_day": "Today",
   "ph_val": "1.8 L",
   "ph_goal": "of 2.5 L",
   "ph_alt": "Preview of the Hylens app home screen",
 },
}
ICONS.update({
  "drop": '<path d="M12 3s-6 7-6 11a6 6 0 0 0 12 0c0-4-6-11-6-11z"/>',
  "bolt": '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
  "muscle": '<path d="M5 19c3-1 6-1 9 0 3 1 5-1 5-4 0-4-4-6-7-4l-1-5c0-2-3-2-3 0l1 6c-2 1-4 3-4 7"/>',
  "shield": '<path d="M12 3 5 6v6c0 4.5 3 7.7 7 9 4-1.3 7-4.5 7-9V6z"/><path d="m9 12 2 2 4-4"/>',
  "dumbbell": '<path d="M6 7v10M3 9.5v5M18 7v10M21 9.5v5M6 12h12"/>',
  "plus": '<circle cx="12" cy="12" r="9"/><path d="M12 8v8M8 12h8"/>',
  "chart": '<path d="M4 20h16"/><rect x="6" y="11" width="3" height="6" rx="1"/><rect x="11" y="7" width="3" height="10" rx="1"/><rect x="16" y="4" width="3" height="13" rx="1"/>',
  "check": '<path d="m5 12 4.5 4.5L19 7"/>',
  "bulb": '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2V16h5v-.1c0-.8.4-1.5 1-2A6 6 0 0 0 12 3z"/>',
  "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>',
})

MORE_JS = """
(function () {
  var d = document.getElementById("plus"); if (!d) return;
  function check() { var h = location.hash.slice(1); if (h && d.querySelector("#" + h)) { d.open = true; document.getElementById(h).scrollIntoView(); } }
  check(); window.addEventListener("hashchange", check);
})();
"""

EL = {
 "fr": {"eyebrow": "Les électrolytes", "title": "Quatre minéraux, quatre rôles.",
        "text": "On les perd en transpirant. Le sodium compte le plus, les autres un peu moins.",
        "items": [("Na", "Sodium", "Garde l’eau dans le corps et entretient la soif.", "≈ 0,6 à 1,3 g par litre de sueur", "Sel, bouillon, pain"),
                  ("K", "Potassium", "Fait travailler les muscles et le cœur.", "≈ 0,2 g par litre de sueur", "Banane, eau de coco, orange"),
                  ("Mg", "Magnésium", "Aide les muscles à se relâcher et limite la fatigue.", "≈ 0,02 g par litre de sueur", "Fruits secs, chocolat noir, céréales complètes"),
                  ("Ca", "Calcium", "Déclenche la contraction des muscles et solidifie les os.", "≈ 0,04 g par litre de sueur", "Lait, yaourt, eaux minérales calciques")],
        "loss": "Perte", "food": "Où le trouver"},
 "en": {"eyebrow": "Electrolytes", "title": "Four minerals, four roles.",
        "text": "You lose them through sweat. Sodium matters most, the others a little less.",
        "items": [("Na", "Sodium", "Keeps water in the body and drives thirst.", "≈ 0.6 to 1.3 g per litre of sweat", "Salt, broth, bread"),
                  ("K", "Potassium", "Keeps muscles and heart working.", "≈ 0.2 g per litre of sweat", "Banana, coconut water, orange"),
                  ("Mg", "Magnesium", "Helps muscles relax and limits fatigue.", "≈ 0.02 g per litre of sweat", "Nuts, dark chocolate, whole grains"),
                  ("Ca", "Calcium", "Triggers muscle contraction and strengthens bones.", "≈ 0.04 g per litre of sweat", "Milk, yoghurt, calcium-rich mineral waters")],
        "loss": "Loss", "food": "Where to find it"},
}

def page(l, SITE):
    src, alt = p_hyd(l), p_hyd(other(l)); t, v = T[l], V[l]; ui = DATA[l]["ui"]
    roles = "".join(f'<li style="--d:{i * 120}ms"><span class="ring">{icon(ic)}</span><h3>{e(a)}</h3><p>{e(b)}</p></li>' for i, (ic, a, b) in enumerate(v["roles"]))
    signs = "".join(f'<li><span class="ck2">{icon("check")}</span>{e(x)}</li>' for x in v["signs"])
    feats = "".join(f'<li style="--d:{500 + i * 180}ms"><span class="ring sm">{icon(ic)}</span>{e(x)}</li>' for i, (ic, x) in enumerate(v["a_feats"]))
    factors = "".join(f'<li style="--d:{i * 100}ms"><span class="k-ic">{icon(ic)}</span><div><h3>{e(a)}</h3><p>{e(b)}</p></div></li>' for i, (ic, a, b) in enumerate(t["factors"]))
    steps = "".join(f'<li style="--d:{i * 150}ms"><span class="tl-dot">{icon(ic)}</span><div><small>{e(w)}</small><b>{e(n)}</b><span>{e(t2)}</span></div></li>' for i, (ic, w, n, t2) in enumerate(v["tl"]))
    E = EL[l]
    els = "".join(f'<li style="--d:{i * 110}ms"><span class="el-sym">{a}</span><h3>{e(n)}</h3><p>{e(r)}</p><dl><dt>{e(E["loss"])}</dt><dd>{e(lo)}</dd><dt>{e(E["food"])}</dt><dd>{e(fd)}</dd></dl></li>' for i, (a, n, r, lo, fd) in enumerate(E["items"]))
    chart_html, cfg = chart(l)
    chart_html = chart_html.replace('<div class="sec-head">', '<div class="sec-head rv" data-anim>', 1)
    h1 = f'<span>{e(v["h1"][0])}</span><span class="accent">{e(v["h1"][1])}</span>'
    html = head(l, src, alt, t["title"], t["desc"], "assets/r/sport.jpg") + header(l, src, alt, "hyd") + f"""
<main class="es hs">
  <section class="hs-hero">
    <div class="hs-ph"><img src="{rel(src, "assets/r/sport.jpg")}" alt="" fetchpriority="high"></div>
    <svg class="hs-arc" viewBox="0 0 600 600" aria-hidden="true"><circle cx="300" cy="300" r="270"/></svg>
    <p class="hs-script" aria-hidden="true"><span>{e(v["script"][0])}</span><span>{e(v["script"][1])}</span><svg viewBox="0 0 200 20"><path d="M4 16C60 4 130 2 196 6"/></svg></p>
    <div class="wrap hs-in">
      <div class="hs-copy">
        <span class="eyebrow">{e(t["eyebrow"])}</span>
        <h1>{h1}</h1>
        <p>{e(v["lede"])}</p>
      </div>
    </div>
  </section>

  <section class="hs-role">
    <div class="wrap hs-role-g">
      <div class="hs-role-t rv rv-left" data-anim>
        <span class="eyebrow">{e(v["r_eyebrow"])}</span>
        <h2>{e(v["r_title"])}</h2>
        <p>{e(v["r_text"])}</p>
      </div>
      <ul class="hs-roles" data-anim>{roles}</ul>
    </div>
  </section>

  <section class="hs-num" id="chiffres">
    <div class="wrap hs-num-g">
      <div class="hs-num-l rv rv-left" data-anim>
        <span class="eyebrow">{e(v["n_eyebrow"])}</span>
        <h2>{"".join(f"<span>{e(x)}</span>" for x in v["n_title"])}</h2>
        <p class="tl-intro">{e(v["tl_intro"])}</p>
        <ol class="tl rv" data-anim>{steps}</ol>
        <p class="res-app">{e(v["tl_app"])}</p>
      </div>
      <div class="hs-runner rv rv-zoom" aria-hidden="true" data-anim>
        <svg class="hs-ring" viewBox="0 0 400 400"><circle cx="200" cy="200" r="190"/></svg>
        <img src="{rel(src, "assets/r/course.jpg")}" alt="" loading="lazy">
        <i class="sp s1"></i><i class="sp s2"></i><i class="sp s3"></i><i class="sp s4"></i><i class="sp s5"></i>
      </div>
      <div class="hs-num-r rv rv-right" data-anim>
        <h2>{"".join(f"<span>{e(x)}</span>" for x in v["s_title"])}</h2>
        <ul class="hs-signs">{signs}</ul>
      </div>
    </div>
    <div class="wrap"><p class="hs-src">{e(v["src"])}</p></div>
  </section>

  <section class="hs-app-s">
    <div class="wrap">
      <div class="hs-app" data-anim>
        <span class="hs-glow" aria-hidden="true"></span>
        <div class="hs-app-t">
          <span class="ring lg">{icon("drop")}</span>
          <div>
            <h2>{"".join(f"<span>{e(x)}</span>" for x in v["a_title"])}</h2>
            <p>{e(v["a_text"])}</p>
          </div>
        </div>
        <ul class="hs-feats">{feats}</ul>
        <div class="hs-phone" role="img" aria-label="{e(v["ph_alt"])}">
          <span class="ph-day">{e(v["ph_day"])}</span>
          <svg class="ph-ring" viewBox="0 0 120 120"><circle class="bg" cx="60" cy="60" r="50"/><circle class="fg" cx="60" cy="60" r="50" pathLength="100"/></svg>
          <span class="ph-val">{icon("drop")}<b>{e(v["ph_val"])}</b><small>{e(v["ph_goal"])}</small></span>
          <span class="ph-bars"><i style="--h:30%"></i><i style="--h:55%"></i><i style="--h:40%"></i><i style="--h:75%"></i><i style="--h:60%"></i><i style="--h:90%"></i><i style="--h:50%"></i></span>
        </div>
      </div>
    </div>
  </section>
  <details class="more-d" id="plus">
    <summary><span class="wrap more-sum"><span class="more-ic" aria-hidden="true">+</span><span class="more-t"><span class="eyebrow">{e(v["c_eyebrow"])}</span><b>{e(v["more_t"])}</b><small>{e(v["more_s"])}</small></span><span class="more-btn"><span class="o">{e(v["more_open"])}</span><span class="c">{e(v["more_close"])}</span></span></span></summary>
{chart_html}
  <section class="sec" id="facteurs">
    <div class="wrap">
      <div class="sec-head rv" data-anim><span class="eyebrow">{e(t["f_eyebrow"])}</span><h2>{e(t["f_title"])}</h2></div>
      <ul class="es-fac" data-anim>{factors}</ul>
      <p class="small note">{e(ui["note"])}</p>
    </div>
  </section>
  </details>

  <section class="sec el-sec">
    <div class="wrap">
      <div class="sec-head rv" data-anim><span class="eyebrow">{e(E["eyebrow"])}</span><h2>{e(E["title"])}</h2><p class="el-lede">{e(E["text"])}</p></div>
      <ul class="el-grid" data-anim>{els}</ul>
    </div>
  </section>

</main>""" + footer(l, src, CHART_JS.replace("__CFG__", json.dumps(cfg, ensure_ascii=False)) + ANIM_JS + MORE_JS)
    (SITE / src).write_text(html)

CSS = r"""
/* ===== Page Hydratation & sport ===== */
.es .sec-head { margin-bottom: 30px; }
.k-ic { width: 52px; height: 52px; border-radius: 16px; display: grid; place-items: center; background: rgba(61, 214, 208, .12); border: 1px solid rgba(61, 214, 208, .35); color: var(--aqua); flex: none; }
.ic { width: 26px; height: 26px; fill: none; stroke: currentColor; stroke-width: 1.8; stroke-linecap: round; stroke-linejoin: round; }
/* 3 repères */
.js .es-fac:not(.in) li { opacity: 0; transform: translateY(18px); }
/* Graphique */
.ch-wrap { max-width: 1040px; }
.chart-card { padding: clamp(18px, 3vw, 30px); border-radius: 26px; background: var(--panel); border: 1px solid var(--line); }
.c-top { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px 20px; margin-bottom: 8px; }
.c-y { font: 600 12px/1.2 var(--body); letter-spacing: .08em; text-transform: uppercase; color: var(--faint); }
.c-leg { display: flex; flex-wrap: wrap; gap: 8px 18px; }
.c-leg li { display: inline-flex; align-items: center; gap: 8px; font-size: 14px; color: var(--soft); }
.c-leg li::before { content: ""; width: 18px; height: 3px; border-radius: 2px; background: var(--c); }
.c-plot { position: relative; }
.na-chart { width: 100%; height: auto; display: block; overflow: visible; touch-action: pan-y; }
.na-chart .gl { stroke: rgba(150, 205, 235, .12); stroke-width: 1; }
.na-chart .ax { fill: var(--faint); font: 400 12px var(--mono); }
.na-chart .ln { stroke-width: 2.5; stroke-linecap: round; stroke-dasharray: 1; stroke-dashoffset: 0; transition: stroke-dashoffset 1.4s var(--ease); }
.na-chart .dl { fill: var(--ink); font: 600 13px var(--body); }
.na-chart .ref { stroke: var(--soft); stroke-width: 1.5; stroke-dasharray: 6 6; }
.na-chart .reft { fill: var(--soft); font: 600 12px var(--body); }
.na-chart .anc { fill: #FFD66B; stroke: var(--panel); stroke-width: 3; }
.na-chart .anct { fill: var(--ink); font: 600 13px var(--body); }
.na-chart .cross { stroke: var(--soft); stroke-width: 1; stroke-dasharray: 3 4; }
.na-chart .hp { stroke: var(--panel); stroke-width: 2; }
.js .chart-card:not(.in) .ln { stroke-dashoffset: 1; }
.js .chart-card:not(.in) .anc, .js .chart-card:not(.in) .anct { opacity: 0; }
.na-chart .anc, .na-chart .anct { transition: opacity .5s 1.2s; }
.tip { position: absolute; top: 8px; z-index: 2; min-width: 190px; padding: 10px 12px; border-radius: 12px; background: rgba(3, 12, 24, .95); border: 1px solid var(--line); font-size: 13px; pointer-events: none; display: flex; flex-direction: column; gap: 4px; }
.tip b { font: 600 13px var(--mono); }
.tip span { display: flex; align-items: center; gap: 8px; color: var(--soft); }
.tip i { width: 10px; height: 3px; border-radius: 2px; }
.tip em { margin-left: auto; font: 500 13px var(--mono); font-style: normal; color: var(--ink); }
.caption { margin-top: 18px; display: flex; flex-direction: column; gap: 6px; }
.caption li { font-size: 15px; color: var(--soft); }
.caption li:first-child { font-weight: 600; color: var(--ink); font-size: 17px; }
.caption li:last-child { font-size: 13px; color: var(--faint); }
.vals { margin-top: 14px; }
.vals summary { cursor: pointer; font: 600 14px var(--body); color: var(--aqua); }
.vals table { width: 100%; margin-top: 10px; border-collapse: collapse; font-size: 14px; }
.vals th, .vals td { padding: 8px 6px; border-bottom: 1px solid var(--line); text-align: right; }
.vals th[scope="row"], .vals thead th:first-child { text-align: left; }
.vals td { font-family: var(--mono); }
.vals thead th { font: 600 12px var(--body); color: var(--faint); }
/* Facteurs */
.es-fac { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; }
.es-fac li { display: flex; gap: 16px; align-items: flex-start; padding: 22px; border-radius: 22px; background: var(--panel); border: 1px solid var(--line); transition: opacity .7s var(--d), transform .7s var(--ease) var(--d); }
.es-fac h3 { font-size: 19px; margin-bottom: 6px; letter-spacing: -0.02em; }
.es-fac p { color: var(--soft); font-size: 15px; }
.es-fac .k-ic { color: var(--gold); background: rgba(255, 214, 107, .1); border-color: rgba(255, 214, 107, .3); }
@media (max-width: 760px) { .es-fac { grid-template-columns: minmax(0, 1fr); } }
/* ===== Hydratation & sport, version maquette ===== */
.hs .eyebrow { color: var(--aqua); }
.ring { flex: none; width: 64px; height: 64px; border-radius: 50%; display: grid; place-items: center; border: 2px solid var(--aqua); color: var(--aqua); box-shadow: 0 0 22px -6px rgba(61, 214, 208, .7), inset 0 0 18px -8px rgba(61, 214, 208, .8); }
.ring .ic { width: 28px; height: 28px; }
.ring.sm { width: 52px; height: 52px; } .ring.sm .ic { width: 24px; height: 24px; }
.ring.lg { width: 72px; height: 72px; border: 0; box-shadow: none; } .ring.lg .ic { width: 56px; height: 56px; stroke-width: 1.4; }
/* héros */
.hs-hero { position: relative; overflow: hidden; min-height: clamp(460px, 44vw, 600px); display: flex; align-items: center; background: var(--deep); border-bottom: 1px solid var(--line); }
.hs-ph { position: absolute; inset: 0 0 0 38%; }
.hs-ph img { width: 100%; height: 100%; object-fit: cover; object-position: 60% 20%; display: block; animation: rpzoom 1.4s var(--ease) both; filter: saturate(.9) hue-rotate(-8deg); }
.hs-ph::after { content: ""; position: absolute; inset: 0; background: linear-gradient(90deg, var(--deep) 0%, rgba(3, 12, 24, .6) 28%, rgba(3, 12, 24, .05) 60%), linear-gradient(0deg, rgba(3, 12, 24, .7), transparent 35%), rgba(10, 60, 110, .25); mix-blend-mode: normal; }
.hs-arc { position: absolute; width: clamp(380px, 46vw, 640px); right: 18%; top: 50%; transform: translateY(-50%); fill: none; stroke: var(--aqua); stroke-width: 6; stroke-dasharray: 1000 700; stroke-linecap: round; opacity: .8; filter: drop-shadow(0 0 10px rgba(61, 214, 208, .7)); animation: arc 2s var(--ease) both; pointer-events: none; }
@keyframes arc { from { stroke-dasharray: 0 1700; } }
.hs-script { position: absolute; right: clamp(16px, 5vw, 70px); top: 18%; z-index: 2; transform: rotate(-9deg); font: 600 clamp(24px, 2.6vw, 38px)/1.1 "Caveat", cursive; color: #fff; text-align: right; display: flex; flex-direction: column; text-shadow: 0 2px 12px rgba(0, 0, 0, .5); }
.hs-script svg { width: 80%; align-self: flex-end; fill: none; stroke: var(--aqua); stroke-width: 3; stroke-linecap: round; }
.hs-in { position: relative; z-index: 2; width: 100%; }
.hs-copy { max-width: 560px; display: flex; flex-direction: column; align-items: flex-start; gap: 18px; padding-block: 50px; }
.hs-copy h1 { font-size: clamp(38px, 5vw, 64px); line-height: 1.04; letter-spacing: -0.04em; }
.hs-copy h1 span { display: block; } .hs-copy h1 .accent { color: var(--aqua); }
.hs-copy p { color: var(--soft); font-size: clamp(16px, 1.5vw, 18px); line-height: 1.6; }
.hs .btn svg { width: 18px; height: 18px; }
/* rôle clé */
.hs-role { padding: clamp(44px, 6vw, 70px) 0; border-bottom: 1px solid var(--line); background: linear-gradient(180deg, #061A2E, var(--deep)); }
.hs-role-g { display: grid; grid-template-columns: minmax(0, .9fr) minmax(0, 2fr); gap: clamp(24px, 4vw, 60px); align-items: center; }
.hs-role-t h2 { font-size: clamp(28px, 3vw, 38px); letter-spacing: -0.03em; margin: 10px 0 18px; }
.hs-role-t p { color: var(--soft); font-size: 16px; line-height: 1.6; }
.hs-roles { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); }
.hs-roles li { display: flex; flex-direction: column; gap: 12px; padding: 4px clamp(14px, 2vw, 26px); border-left: 1px solid var(--line); transition: opacity .7s var(--d), transform .7s var(--ease) var(--d); }
.hs-roles h3 { font-size: 17px; line-height: 1.25; margin-top: 10px; }
.hs-roles p { color: var(--soft); font-size: 14px; line-height: 1.5; }
.js .hs-roles:not(.in) li { opacity: 0; transform: translateY(18px); }
/* en chiffres */
.hs-num { position: relative; overflow: hidden; padding: clamp(44px, 6vw, 70px) 0 20px; background: radial-gradient(40% 60% at 55% 45%, rgba(20, 110, 170, .35), transparent 70%); }
.hs-num-g { display: grid; grid-template-columns: minmax(0, 1.15fr) minmax(0, .9fr) minmax(0, 1fr); gap: clamp(20px, 3vw, 40px); align-items: center; }
.hs-num h2 { font-size: clamp(26px, 2.8vw, 34px); letter-spacing: -0.03em; line-height: 1.15; margin: 8px 0 12px; }
.hs-num h2 span { display: block; }
.hs-num-l > p { color: var(--soft); font-size: 15px; }
.hs-runner { position: relative; aspect-ratio: 1; }
.hs-runner img { position: absolute; inset: 6%; width: 88%; height: 88%; object-fit: cover; object-position: 45% 50%; border-radius: 50%; filter: saturate(.8) contrast(1.05); box-shadow: 0 0 0 1px rgba(61, 214, 208, .4), 0 30px 80px -30px rgba(61, 214, 208, .6); }
.hs-ring { position: absolute; inset: 0; width: 100%; height: 100%; fill: none; stroke: var(--aqua); stroke-width: 3; stroke-dasharray: 700 500; stroke-linecap: round; filter: drop-shadow(0 0 8px rgba(61, 214, 208, .8)); animation: spin 26s linear infinite; }
@keyframes spin { to { transform: rotate(360deg); } }
.sp { position: absolute; width: 10px; height: 10px; border-radius: 50%; background: radial-gradient(circle at 35% 35%, #fff, var(--aqua) 60%, transparent 70%); opacity: .8; animation: drip 4s ease-in-out infinite; }
.s1 { left: 2%; top: 30%; } .s2 { right: 4%; top: 18%; width: 14px; height: 14px; animation-delay: -1s; } .s3 { right: 0; bottom: 28%; width: 8px; height: 8px; animation-delay: -2s; } .s4 { left: 10%; bottom: 10%; width: 12px; height: 12px; animation-delay: -3s; } .s5 { left: 46%; top: -2%; width: 7px; height: 7px; animation-delay: -1.5s; }
@keyframes drip { 50% { transform: translateY(-10px); opacity: .4; } }
.hs-num-r h2 { font-weight: 500; } .hs-num-r h2 span + span { font-weight: 800; }
.hs-signs { display: flex; flex-direction: column; gap: 14px; margin: 18px 0 26px; }
.hs-signs li { display: flex; align-items: center; gap: 12px; font-size: 15px; }
.ck2 { flex: none; width: 24px; height: 24px; border-radius: 50%; display: grid; place-items: center; background: var(--aqua); color: var(--on-accent); }
.ck2 .ic { width: 15px; height: 15px; stroke-width: 3; }
.hs-src { margin-top: 26px; font-size: 12px; color: var(--faint); }
/* bandeau app */
.hs-app-s { padding: clamp(30px, 4vw, 50px) 0 0; }
.hs-app { position: relative; display: grid; grid-template-columns: minmax(0, 1.3fr) minmax(0, 1.2fr) auto; gap: 24px clamp(20px, 3vw, 40px); align-items: center; padding: clamp(24px, 3vw, 34px) clamp(22px, 3vw, 40px); border-radius: 30px; border: 1.5px solid rgba(61, 214, 208, .55); background: radial-gradient(60% 120% at 70% 100%, rgba(30, 120, 180, .45), transparent 70%), linear-gradient(120deg, #072339, #04162A); box-shadow: 0 0 40px -18px rgba(61, 214, 208, .6); overflow: hidden; }
.hs-app-t { display: flex; gap: 18px; align-items: flex-start; }
.hs-app h2 { font-size: clamp(22px, 2.4vw, 30px); letter-spacing: -0.03em; line-height: 1.15; }
.hs-app h2 span { display: block; }
.hs-app p { color: var(--soft); font-size: 15px; margin: 10px 0 16px; max-width: 46ch; }
.hs-feats { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); }
.hs-feats li { display: flex; flex-direction: column; align-items: center; gap: 12px; text-align: center; font-size: 14px; font-weight: 600; padding: 0 10px; border-left: 1px solid var(--line); }
.hs-feats li:first-child { border-left: 0; }
.hs-phone { position: relative; width: 170px; height: 250px; margin-bottom: -60px; border-radius: 30px; border: 6px solid #1B2836; background: #050E19; box-shadow: 0 0 0 1px rgba(255, 255, 255, .12), 0 30px 60px -20px #000; display: flex; flex-direction: column; align-items: center; padding-top: 18px; transform: rotate(4deg); }
.ph-day { font-size: 11px; color: var(--soft); }
.ph-ring { width: 110px; height: 110px; margin-top: 10px; transform: rotate(-90deg); }
.ph-ring circle { fill: none; stroke-width: 9; }
.ph-ring .bg { stroke: rgba(61, 214, 208, .15); }
.ph-ring .fg { stroke: var(--aqua); stroke-linecap: round; stroke-dasharray: 72 100; filter: drop-shadow(0 0 6px rgba(61, 214, 208, .8)); animation: fill 1.6s var(--ease) both .3s; }
@keyframes fill { from { stroke-dasharray: 0 100; } }
.ph-val { position: absolute; top: 58px; display: flex; flex-direction: column; align-items: center; }
.ph-val .ic { width: 16px; height: 16px; color: var(--aqua); }
.ph-val b { font: 800 22px/1.1 var(--display); }
.ph-val small { font-size: 10px; color: var(--faint); }
.ph-bars { display: flex; align-items: flex-end; gap: 6px; height: 40px; margin-top: 18px; }
.ph-bars i { width: 9px; height: var(--h); border-radius: 3px; background: linear-gradient(var(--aqua), rgba(61, 214, 208, .3)); }
@media (max-width: 1100px) {
  .hs-role-g { grid-template-columns: minmax(0, 1fr); }
  .hs-num-g { grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); }
  .hs-num-l { grid-column: 1 / -1; }
  .hs-app { grid-template-columns: minmax(0, 1fr) auto; } .hs-feats { grid-column: 1 / -1; grid-row: 2; }
}
@media (max-width: 760px) {
  .hs-ph { inset: 0; } .hs-ph::after { background: linear-gradient(0deg, var(--deep) 30%, rgba(3, 12, 24, .5) 70%, rgba(3, 12, 24, .3)); }
  .hs-hero { align-items: flex-end; min-height: 560px; } .hs-arc { right: -30%; } .hs-script { top: 10%; }
  .hs-roles { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 26px 0; }
  .hs-roles li:nth-child(odd) { border-left: 0; padding-left: 0; }
  .hs-num-g { grid-template-columns: minmax(0, 1fr); } .hs-runner { max-width: 320px; margin-inline: auto; width: 100%; }
  .hs-app { grid-template-columns: minmax(0, 1fr); } .hs-phone { display: none; }
}
@media (prefers-reduced-motion: reduce) { .hs-ph img, .hs-arc, .hs-ring, .sp, .ph-ring .fg { animation: none; } }
/* ===== Respiration entre les blocs + animations au défilement ===== */
.hs-role { padding: clamp(70px, 9vw, 130px) 0; border-bottom: 0; }
.hs-num { padding: clamp(70px, 9vw, 130px) 0 clamp(40px, 5vw, 70px); border-top: 1px solid var(--line); }
.hs-app-s { padding: clamp(50px, 7vw, 100px) 0 clamp(30px, 4vw, 60px); }
.hs .sec { padding-block: clamp(70px, 9vw, 120px); }
.hs-num-g { row-gap: 50px; }
.hs-signs { gap: 18px; }
.rv { transition: opacity .9s var(--ease), transform .9s var(--ease), filter .9s var(--ease); }
.js .rv:not(.in) { opacity: 0; transform: translateY(40px); filter: blur(6px); }
.js .rv-left:not(.in) { transform: translateX(-40px); }
.js .rv-right:not(.in) { transform: translateX(40px); }
.js .rv-zoom:not(.in) { transform: scale(.82) rotate(-8deg); }
.hs-signs li { transition: opacity .6s var(--ease), transform .6s var(--ease); }
.hs-signs li:nth-child(2) { transition-delay: .12s; } .hs-signs li:nth-child(3) { transition-delay: .24s; } .hs-signs li:nth-child(4) { transition-delay: .36s; }
.js .hs-num-r:not(.in) .hs-signs li { opacity: 0; transform: translateX(20px); }
.hs-signs .ck2 { transition: transform .5s cubic-bezier(.3, 1.6, .5, 1) .3s; }
.js .hs-num-r:not(.in) .ck2 { transform: scale(0); }

/* ===== Bandeau app : s'illumine en bleu ===== */
@property --a { syntax: "<angle>"; inherits: false; initial-value: 0deg; }
.hs-app { isolation: isolate; transition: opacity 1s var(--ease), transform 1s var(--ease), box-shadow 1.2s var(--ease), border-color 1.2s; }
.hs-app > *:not(.hs-glow) { position: relative; z-index: 1; }
.js .hs-app:not(.in) { opacity: 0; transform: translateY(50px) scale(.96); border-color: rgba(61, 214, 208, .15); box-shadow: none; }
.hs-app::before { content: ""; position: absolute; inset: 0; z-index: 2; border-radius: inherit; padding: 2px; pointer-events: none;
  background: conic-gradient(from var(--a), transparent 0 55%, rgba(61, 214, 208, .9) 70%, #7CC4FF 80%, transparent 92%);
  -webkit-mask: linear-gradient(#000 0 0) content-box, linear-gradient(#000 0 0); -webkit-mask-composite: xor; mask-composite: exclude;
  animation: turn 5s linear infinite; opacity: 0; transition: opacity 1s .6s; }
.hs-app.in::before { opacity: 1; }
@keyframes turn { to { --a: 360deg; } }
.hs-glow { position: absolute; inset: -40%; z-index: 0; pointer-events: none; background: radial-gradient(35% 35% at 50% 50%, rgba(40, 140, 255, .45), transparent 70%); opacity: 0; transform: translateX(-40%); transition: opacity 1.2s var(--ease), transform 1.6s var(--ease); }
.hs-app.in .hs-glow { opacity: 1; transform: none; animation: breathe 5s ease-in-out 1.6s infinite alternate; }
@keyframes breathe { from { transform: translateX(0) scale(1); opacity: 1; } to { transform: translateX(18%) scale(1.15); opacity: .65; } }
.hs-app.in { animation: halo 3.5s ease-in-out 1s infinite alternate; }
@keyframes halo { from { box-shadow: 0 0 40px -18px rgba(61, 214, 208, .6); } to { box-shadow: 0 0 90px -12px rgba(50, 150, 255, .55), 0 0 0 1px rgba(124, 196, 255, .35); } }
.hs-app-t, .hs-phone, .hs-feats li { transition: opacity .8s var(--ease), transform .8s var(--ease); }
.hs-app-t { transition-delay: .3s; }
.js .hs-app:not(.in) .hs-app-t { opacity: 0; transform: translateX(-30px); }
.hs-feats li { transition-delay: var(--d); }
.js .hs-app:not(.in) .hs-feats li { opacity: 0; transform: translateY(24px); }
.hs-app.in .hs-feats .ring { animation: ringping 1s var(--ease) both; }
.hs-feats li:nth-child(1) .ring { animation-delay: .7s !important; } .hs-feats li:nth-child(2) .ring { animation-delay: .9s !important; } .hs-feats li:nth-child(3) .ring { animation-delay: 1.1s !important; }
@keyframes ringping { 0% { box-shadow: 0 0 0 0 rgba(61, 214, 208, .8); } 100% { box-shadow: 0 0 22px -6px rgba(61, 214, 208, .7), 0 0 0 18px rgba(61, 214, 208, 0); } }
.hs-phone { transition-delay: .5s; }
.js .hs-app:not(.in) .hs-phone { opacity: 0; transform: translateY(80px) rotate(12deg); }
.hs-app.in .hs-phone { animation: float 5s ease-in-out 1.6s infinite; }
@keyframes float { 50% { transform: translateY(-8px) rotate(3deg); } }
.ph-ring .fg { animation: none; }
.hs-app.in .ph-ring .fg { animation: fill 1.8s var(--ease) 1s both; }
.ph-bars i { transform-origin: bottom; transition: transform .8s var(--ease); }
.js .hs-app:not(.in) .ph-bars i { transform: scaleY(0); }
.ph-bars i:nth-child(2) { transition-delay: .1s; } .ph-bars i:nth-child(3) { transition-delay: .2s; } .ph-bars i:nth-child(4) { transition-delay: .3s; } .ph-bars i:nth-child(5) { transition-delay: .4s; } .ph-bars i:nth-child(6) { transition-delay: .5s; } .ph-bars i:nth-child(7) { transition-delay: .6s; }
/* bouton « Découvrir l'app » : reflet, onde, flèche */
@keyframes shine { 0% { left: -60%; } 35%, 100% { left: 130%; } }
@keyframes wave { 0% { box-shadow: 0 10px 30px -10px rgba(61, 180, 255, .8), 0 0 0 0 rgba(61, 214, 208, .55); } 70%, 100% { box-shadow: 0 10px 30px -10px rgba(61, 180, 255, .8), 0 0 0 16px rgba(61, 214, 208, 0); } }
@keyframes nudge { 50% { transform: translateX(4px); } }
@media (prefers-reduced-motion: reduce) {
  .rv, .hs-app, .hs-app-t, .hs-phone, .hs-feats li, .hs-signs li, .ph-bars i { transition: none; }
  .hs-app::before, .hs-app.in, .hs-app.in .hs-glow, .hs-app.in .hs-phone, .hs-app.in .hs-feats .ring, .hs-app.in .ph-ring .fg { animation: none; }
  .js .rv:not(.in), .js .hs-app:not(.in), .js .hs-app:not(.in) * { opacity: 1; transform: none; filter: none; }
}
/* ===== Bloc repliable « Pour aller plus loin » ===== */
.more-d { margin-top: clamp(20px, 3vw, 40px); border-block: 1px solid var(--line); }
.more-d > summary { list-style: none; cursor: pointer; padding-block: clamp(26px, 3.5vw, 40px); transition: background .3s; }
.more-d > summary::-webkit-details-marker { display: none; }
.more-d > summary:hover { background: rgba(61, 214, 208, .04); }
.more-d > summary:focus-visible { outline: 2px solid var(--aqua); outline-offset: -4px; }
.more-sum { display: flex; align-items: center; gap: clamp(16px, 2.5vw, 28px); }
.more-ic { flex: none; width: 52px; height: 52px; border-radius: 50%; display: grid; place-items: center; border: 2px solid var(--aqua); color: var(--aqua); font: 400 30px/1 var(--body); transition: transform .4s var(--ease), background .3s, color .3s; }
.more-d[open] .more-ic { transform: rotate(45deg); background: var(--aqua); color: var(--on-accent); }
.more-t { display: flex; flex-direction: column; gap: 6px; min-width: 0; }
.more-t b { font: 800 clamp(20px, 2.2vw, 28px)/1.2 var(--display); letter-spacing: -0.02em; }
.more-t small { color: var(--soft); font-size: 15px; }
.more-btn { margin-left: auto; flex: none; padding: 10px 18px; border-radius: 999px; border: 1px solid var(--line); font: 600 14px/1 var(--body); color: var(--soft); }
.more-d > summary:hover .more-btn { border-color: var(--aqua); color: var(--ink); }
.more-btn .c, .more-d[open] .more-btn .o { display: none; }
.more-d[open] .more-btn .c { display: inline; }
.more-d[open] > summary ~ * { animation: unfold .6s var(--ease) both; }
@keyframes unfold { from { opacity: 0; transform: translateY(-12px); } }
.more-d .sec.alt { background: transparent; }
@media (max-width: 600px) { .more-btn { display: none; } }
@media (prefers-reduced-motion: reduce) { .more-d[open] > summary ~ * { animation: none; } }
/* ===== Calculateur ===== */
.bump { animation: bump .45s var(--ease); }
@keyframes bump { 0% { transform: translateY(6px); opacity: .2; } 100% { transform: none; opacity: 1; } }
@media (min-width: 1101px) {
  .hs-num-g { align-items: start; }
  .hs-runner, .hs-num-r { position: sticky; top: 110px; }
  .hs-runner { margin-top: 120px; }
  .hs-num-r { margin-top: 90px; }
}
@media (max-width: 760px) { .hs-runner { max-width: 250px; } }

/* ===== Mobile ===== */
@media (max-width: 760px) {
  .hs-arc { display: none; }
  .hs-script { top: 6%; right: 16px; font-size: 26px; }
  .hs-copy { padding-block: 24px 36px; }
  .hs-app-t .ring.lg { display: none; }
  .hs-feats li { font-size: 13px; padding: 0 6px; }
  .hs-feats .ring.sm { width: 46px; height: 46px; }
  .hs-num-l > h2 { margin-top: 6px; }
}
/* ===== Calculateur simplifié : une question, une réponse ===== */
.res-app { justify-self: center; display: inline-flex; align-items: center; gap: 6px; color: var(--aqua); font: 600 14px/1.3 var(--body); text-decoration: none; text-align: center; }
.res-app svg { width: 15px; height: 15px; flex: none; transition: transform .3s var(--ease); }
.res-app:hover svg { transform: translate(2px, -2px); }
.hs-num-r h2 + .hs-signs { margin-bottom: 0; }
/* ===== Repères avant / pendant / après ===== */
.tl-intro { margin-top: 20px; color: var(--soft); font-size: 15px; }
.tl { position: relative; display: flex; flex-direction: column; gap: 22px; margin: 22px 0 24px; padding: 0; list-style: none; }
.tl::before { content: ""; position: absolute; left: 25px; top: 26px; bottom: 26px; width: 2px; background: linear-gradient(var(--aqua), rgba(61, 214, 208, .15)); }
.tl li { position: relative; display: flex; gap: 18px; align-items: center; transition: opacity .7s var(--ease) var(--d), transform .7s var(--ease) var(--d); }
.js .tl:not(.in) li { opacity: 0; transform: translateX(-16px); }
.tl-dot { flex: none; width: 52px; height: 52px; border-radius: 50%; display: grid; place-items: center; background: var(--deep); border: 2px solid var(--aqua); color: var(--aqua); box-shadow: 0 0 18px -6px rgba(61, 214, 208, .8); z-index: 1; }
.tl-dot .ic { width: 24px; height: 24px; }
.tl div { display: flex; flex-direction: column; gap: 3px; }
.tl small { font: 600 12px/1 var(--body); letter-spacing: .08em; text-transform: uppercase; color: var(--faint); }
.tl b { font: 800 clamp(20px, 2vw, 24px)/1.15 var(--display); color: var(--aqua); letter-spacing: -0.02em; }
.tl div > span { font-size: 14px; color: var(--soft); }
.tl ~ .res-app { text-align: left; justify-content: flex-start; }
/* ===== Électrolytes ===== */
.el-sec { padding-top: clamp(50px, 7vw, 90px); }
.el-lede { color: var(--soft); font-size: 17px; margin-top: 10px; max-width: 52ch; }
.el-grid { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 16px; }
.el-grid li { display: flex; flex-direction: column; gap: 10px; padding: 22px; border-radius: 22px; background: var(--panel); border: 1px solid var(--line); transition: opacity .7s var(--ease) var(--d), transform .7s var(--ease) var(--d); }
.js .el-grid:not(.in) li { opacity: 0; transform: translateY(20px); }
.el-grid li:first-child { border-color: rgba(61, 214, 208, .5); background: radial-gradient(90% 70% at 0% 0%, rgba(61, 214, 208, .14), transparent 70%), var(--panel); }
.el-sym { width: 54px; height: 54px; border-radius: 50%; display: grid; place-items: center; border: 2px solid var(--aqua); color: var(--aqua); font: 800 20px/1 var(--display); box-shadow: 0 0 20px -6px rgba(61, 214, 208, .8); }
.el-grid h3 { font-size: 20px; letter-spacing: -0.02em; }
.el-grid p { color: var(--soft); font-size: 15px; line-height: 1.5; }
.el-grid dl { margin: auto 0 0; padding-top: 12px; border-top: 1px solid var(--line); display: grid; gap: 4px; }
.el-grid dt { font: 600 11px/1.2 var(--body); letter-spacing: .08em; text-transform: uppercase; color: var(--faint); margin-top: 6px; }
.el-grid dd { margin: 0; font-size: 14px; color: var(--ink); }
@media (max-width: 1000px) { .el-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
@media (max-width: 560px) { .el-grid { grid-template-columns: minmax(0, 1fr); gap: 12px; } .el-grid li { display: grid; grid-template-columns: auto 1fr; column-gap: 14px; padding: 16px; } .el-sym { grid-row: span 2; width: 46px; height: 46px; font-size: 17px; } .el-grid dl { grid-column: 1 / -1; } }
"""
