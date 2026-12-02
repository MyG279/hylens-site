"""Pages recettes (étape 1) : page principale, pages par moment, une page par recette, plan du site.
Structure de la maquette Figma, logique de la page recettes de Schär, identité Hylens."""
import html, json, posixpath, re
from data import FR, EN, CAT_COLORS, CAT_ORDER, RECIPE_META, SERVES, PAGE
from meta import SITE_URL, SLUGS, MOMENT_SLUGS, MOMENT_PHOTO, TAGS, INTRO, MOMENTS, FAQ, UI, TIPS, nutrition
from style import BASE_CSS
from content import PROFILE, INSTALL, RP, BAR

e = lambda s: html.escape(str(s), quote=True)
ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICON = {
  "filter": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6h16M7 12h10M10 18h4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
  "copy": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="9" y="9" width="11" height="11" rx="2" fill="none" stroke="currentColor" stroke-width="2"/><path d="M5 15V5a2 2 0 0 1 2-2h8" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
  "share": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v12M7 8l5-5 5 5M5 14v5a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
  "print": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 9V3h10v6M7 17H5a2 2 0 0 1-2-2v-4a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v4a2 2 0 0 1-2 2h-2M7 14h10v7H7z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>',
}
DATA = {"fr": FR, "en": EN}
LI = {"fr": 0, "en": 1}
CAT_OF = {rid: cat for rid, cat, _ in RECIPE_META}
PEX = {rid: pex for rid, _, pex in RECIPE_META}
ORDER = [rid for rid, _, _ in RECIPE_META]

# ---------- adresses ----------
def p_home(l): return "fr/index.html" if l == "fr" else "index.html"
def p_hub(l): return "fr/recettes.html" if l == "fr" else "recipes.html"
def p_rec(l, rid): return f"fr/recettes/{SLUGS[rid][0]}.html" if l == "fr" else f"recipes/{SLUGS[rid][1]}.html"
def p_hyd(l): return "fr/hydratation-sport.html" if l == "fr" else "hydration-sport.html"
def p_mom(l, c): return f"fr/recettes/{MOMENT_SLUGS[c][0]}.html" if l == "fr" else f"recipes/{MOMENT_SLUGS[c][1]}.html"
def rel(src, dst): return posixpath.relpath(dst, posixpath.dirname(src) or ".")
def absu(path):
    if path == "index.html": return SITE_URL
    if path == "fr/index.html": return SITE_URL + "fr/"
    return SITE_URL + path
def other(l): return "en" if l == "fr" else "fr"
def plural(tpl, n): one, many = tpl.split("|"); return (one if n == 1 else many).replace("{n}", str(n))
def num(x, l, d=1):
    s = f"{x:.{d}f}"
    return s.replace(".", ",") if l == "fr" else s

def time_bucket(rid):
    t = TAGS[rid]
    return "infusion" if t["wait"] else ("quick" if t["prep"] <= 5 else "mid")

# ---------- morceaux communs ----------
def head(l, src, alt, title, desc, img=None, jsonld=()):
    fr_p, en_p = (src, alt) if l == "fr" else (alt, src)
    og_img = absu(img or f"assets/og-{l}.jpg")
    ld = "".join(f'\n<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>' for j in jsonld)
    return f"""<!doctype html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{absu(src)}">
<link rel="alternate" hreflang="fr" href="{absu(fr_p)}">
<link rel="alternate" hreflang="en" href="{absu(en_p)}">
<link rel="alternate" hreflang="x-default" href="{absu(en_p)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Hylens IA">
<meta property="og:url" content="{absu(src)}">
<meta property="og:image" content="{og_img}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{og_img}">
<meta name="theme-color" content="#030C18">
<link rel="icon" type="image/png" href="{rel(src, "assets/logo.png")}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@700;800&family=Figtree:wght@400;500;600;700&family=DM+Mono:wght@400;500&family=Caveat:wght@600&display=swap">
<link rel="stylesheet" href="{rel(src, "assets/recettes.css")}">{ld}
<script>document.documentElement.className += " js";</script>
</head>
<body>"""

NAV = {"fr": ("Accueil", "Recettes", "Hydratation", "Devenir testeur"), "en": ("Home", "Recipes", "Hydration", "Become a tester")}

def header(l, src, alt, active=None):
    ui = DATA[l]["ui"]; N = NAV[l]
    cur = ' aria-current="page"'
    links = "".join(f'<a href="{rel(src, p)}"{cur if k == active else ""}>{e(name)}</a>'
                    for k, p, name in (("home", p_home(l), N[0]), ("rec", p_hub(l), N[1]), ("hyd", p_hyd(l), N[2])))
    return f"""
<header class="top">
  <div class="wrap">
    <a class="brand" href="{rel(src, p_home(l))}"><img src="{rel(src, "assets/logo.png")}" alt="" width="34" height="34">Hylens IA</a>
    <nav class="snav" aria-label="Sections">{links}</nav>
    <div class="top-r">
      <a class="lang" href="{rel(src, alt)}" hreflang="{other(l)}" aria-label="{e(ui["lang_aria"])}">{ui["lang_label"]}</a>
      <a class="btn small top-cta" href="{rel(src, p_home(l))}#beta">{e(N[3])}</a>
    </div>
  </div>
</header>"""

MCTA_JS = """
(function () {
  var b = document.getElementById("mcta"), a = b.querySelector("a"), hide = false;
  var t = [].slice.call(document.querySelectorAll(".hs-app, .install, footer, .top-cta"));
  function u() {
    var on = window.scrollY > 480 && !hide;
    b.classList.toggle("on", on); b.setAttribute("aria-hidden", on ? "false" : "true"); a.tabIndex = on ? 0 : -1;
  }
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (en) { en.target.__v = en.isIntersecting; });
      hide = t.some(function (x) { return x.__v; }); u();
    });
    t.forEach(function (x) { io.observe(x); });
  }
  window.addEventListener("scroll", u, { passive: true }); u();
})();
"""

def footer(l, src, script=""):
    P, ui = PAGE[l], DATA[l]["ui"]
    return f"""
<footer>
  <div class="wrap">
    <div class="f-top"><div><span class="brand"><img src="{rel(src, "assets/logo.png")}" alt="" width="34" height="34">Hylens IA</span><p>{e(P["foot_tag"])}</p></div></div>
    <div class="f-bot"><p>{e(P["copyright"])} {e(ui["credits"])} <a href="{"https://www.pexels.com/fr-fr/license/" if l == "fr" else "https://www.pexels.com/license/"}">{"Licence Pexels" if l == "fr" else "Pexels license"}</a> · <a href="{rel(src, p_home(l))}#mentions">{"Mentions légales" if l == "fr" else "Legal notice"}</a></p><p>{e(ui["note"])}</p></div>
  </div>
</footer>
<div class="mcta" id="mcta" aria-hidden="true">
  <img src="{rel(src, "assets/logo.png")}" alt="" width="40" height="40">
  <span class="mcta-t"><b>Hylens IA</b><small>{"Gratuit · Android, iPhone bientôt" if l == "fr" else "Free · Android, iPhone soon"}</small></span>
  <a class="btn small" href="{rel(src, p_home(l))}#beta" tabindex="-1">{"Télécharger" if l == "fr" else "Get the app"}</a>
</div>
<script>{MCTA_JS}{script}</script>
</body>
</html>
"""

def diet_badges(l, rid, limit=None):
    ds = TAGS[rid]["diet"][:limit] if limit else TAGS[rid]["diet"]
    return "".join(f"<li>{e(UI[l]['diet'][d])}</li>" for d in ds)

def fold(s):
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")

def card(l, src, rid, order):
    d, cat = DATA[l], CAT_OF[rid]; r, t, n = d["recipes"][rid], TAGS[rid], nutrition(rid)
    img = "assets/r/hero.jpg" if rid == "concombre" else f"assets/r/{rid}.jpg"
    q = fold(" ".join([r["name"], d["cats"][cat]["name"], r["when"]] + r["ing"]))
    return f"""        <li data-moment="{cat}" data-sport="{" ".join(t["sport"])}" data-time="{time_bucket(rid)}" data-diet="{" ".join(t["diet"])}" data-season="{t["season"]}" data-prep="{t["prep"]}" data-sugar="{n["per250"][2]:.1f}" data-na="{n["total"][4] / n["vol"] * 1000:.0f}" data-order="{order}" data-q="{e(q)}">
          <a class="rc" href="{rel(src, p_rec(l, rid))}" style="--c:{CAT_COLORS[cat]}">
            <span class="rc-ph"><img loading="lazy" src="{rel(src, img)}" alt="{e(r["alt"])}"><span class="rc-tag">{e(d["cats"][cat]["name"])}</span></span>
            <b>{e(r["name"])}</b>
            <span class="rc-when">{e(r["when"])}</span>
            <span class="rc-foot"><small>{e(t["prep"])} min</small><span class="rc-see">{e(BAR[l]["see"])} {ARROW}</span></span>
          </a>
        </li>"""

def install(l, src):
    I = INSTALL[l]
    return f"""
  <section class="install">
    <div class="wrap"><div class="ins">
      <img class="ins-logo" src="{rel(src, "assets/logo.png")}" alt="" width="96" height="96">
      <div class="ins-copy">
        <span class="eyebrow">{e(I["eyebrow"])}</span>
        <h2>{"".join(f"<span>{e(x)}</span>" for x in I["title"])}</h2>
        <p>{e(I["text"])}</p>
      </div>
      <div class="ins-cta"><a class="btn" href="{rel(src, p_home(l))}#beta">{e(I["btn"])} {ARROW}</a><small>{e(I["note"])}</small></div>
    </div></div>
  </section>"""

# ---------- page d'un moment ----------
def moment_page(l, c, SITE):
    src, alt = p_mom(l, c), p_mom(other(l), c)
    d, U = DATA[l], UI[l]; title, text = MOMENTS[l][c]; cat = d["cats"][c]
    rids = [rid for rid in ORDER if CAT_OF[rid] == c]
    hub = rel(src, p_hub(l)); P = PAGE[l]
    cards = "\n".join(card(l, src, rid, i) for i, rid in enumerate(rids))
    page = head(l, src, alt, U["title_moment"].format(t=title), text, f"assets/r/{MOMENT_PHOTO[c]}.jpg") + header(l, src, alt, "rec") + f"""
<main>
  <section class="mhero" style="--c:{CAT_COLORS[c]}">
    <div class="wrap mh">
      <div class="mh-copy">
        <span class="eyebrow" style="color:var(--c)">{e(cat["name"])}</span>
        <h1>{e(title)}</h1>
        <p class="rule"><b>{e(cat["rule"])}</b><span>{e(cat["label"])}</span></p>
        <p class="lead">{e(text)}</p>
      </div>
      <div class="mh-ph"><img src="{rel(src, f"assets/r/{MOMENT_PHOTO[c]}.jpg")}" alt=""></div>
    </div>
  </section>
  <section class="sec">
    <div class="wrap">
      <div class="sec-head"><h2>{e(plural(U["moment_count"], len(rids)))}</h2></div>
      <ul class="grid">
{cards}
      </ul>
    </div>
  </section>
{install(l, src)}
</main>""" + footer(l, src)
    (SITE / src).write_text(page)

# ---------- profil de la boisson (jauges) ----------
def tonicity(carbs):
    return 0 if carbs < 4 else (1 if carbs <= 8 else 2)

def profile(l, rid):
    P = PROFILE[l]; n = nutrition(rid)
    carbs = n["total"][1] / n["vol"] * 100; na = n["total"][4] / n["vol"] * 1000
    ti = tonicity(carbs); ni = 0 if na < 200 else (1 if na < 400 else 2)
    cx = min(carbs / 12, 1) * 100; nx = min(na / 1000, 1) * 100
    def zones(labels, cuts, active):
        out = []; prev = 0
        for i, (lab, cut) in enumerate(zip(labels, cuts)):
            out.append(f'<span class="z{" on" if i == active else ""}" style="flex:{cut - prev}">{e(lab)}</span>'); prev = cut
        return "".join(out)
    return f"""    <section class="panel profile" data-anim>
      <h2>{e(P["title"])}</h2>
      <div class="gauge">
        <div class="g-head"><b>{e(P["carbs"])}</b><span><em>{num(carbs, l)} %</em> · {e(P["ton"][ti])}</span></div>
        <div class="g-bar"><i style="--x:{cx:.1f}%"></i></div>
        <div class="g-z">{zones(P["ton"], [4, 8, 12], ti)}</div>
      </div>
      <div class="gauge na">
        <div class="g-head"><b>{e(P["na"])}</b><span><em>{round(na, -1):.0f} mg</em> {e(P["per_l"])}</span></div>
        <div class="g-bar"><i style="--x:{nx:.1f}%"></i></div>
        <div class="g-z">{zones(P["na_z"], [200, 400, 1000], ni)}</div>
      </div>
      <p class="small">{e(P["note"])}</p>
    </section>
"""

# ---------- page d'une recette ----------
REC_JS = """
(function () {
  var CFG = %s, st = document.getElementById("status");
  function say(t) { st.textContent = t; clearTimeout(say.t); say.t = setTimeout(function () { st.textContent = ""; }, 3000); }
  function copy(text, done) {
    if (navigator.clipboard && navigator.clipboard.writeText) { navigator.clipboard.writeText(text).then(function () { say(done); }, function () { fallback(text, done); }); }
    else fallback(text, done);
  }
  function fallback(text, done) { var t = document.createElement("textarea"); t.value = text; t.style.position = "fixed"; t.style.opacity = "0"; document.body.appendChild(t); t.select(); try { document.execCommand("copy"); say(done); } catch (e) {} document.body.removeChild(t); }
  document.getElementById("copyIng").onclick = function () { copy(CFG.title + "\\n" + CFG.ing.map(function (x) { return "- " + x; }).join("\\n"), CFG.copied); };
  document.getElementById("share").onclick = function () {
    if (navigator.share) navigator.share({ title: CFG.title, url: location.href }).catch(function () {});
    else copy(location.href, CFG.link);
  };
  document.getElementById("print").onclick = function () { window.print(); };
  ANIM
})();
"""

EMOJI = [("citron vert", "🍋"), ("lime", "🍋"), ("pastèque", "🍉"), ("watermelon", "🍉"), ("concombre", "🥒"), ("cucumber", "🥒"),
         ("miel", "🍯"), ("honey", "🍯"), ("érable", "🍯"), ("sel", "🧂"), ("salt", "🧂"), ("glaçon", "🧊"), ("ice", "🧊"),
         ("coco", "🥥"), ("banane", "🍌"), ("banana", "🍌"), ("cacao", "🍫"), ("cocoa", "🍫"), ("lait", "🥛"), ("milk", "🥛"),
         ("pêche", "🍑"), ("peach", "🍑"), ("framboise", "🍓"), ("raspberr", "🍓"), ("carotte", "🥕"), ("carrot", "🥕"),
         ("betterave", "🥤"), ("beet", "🥤"), ("hibiscus", "🌺"), ("gingembre", "🫚"), ("ginger", "🫚"), ("rooibos", "🍵"),
         ("sucre", "🍬"), ("sugar", "🍬"), ("orange", "🍊"), ("citron", "🍋"), ("lemon", "🍋"), ("menthe", "🌿"), ("mint", "🌿"),
         ("basilic", "🌿"), ("basil", "🌿"), ("gazeuse", "🫧"), ("sparkling", "🫧"), ("eau", "💧"), ("water", "💧")]
def emoji(text):
    s = text.lower()
    return next((ch for k, ch in EMOJI if k in s), "•")

SVG = {
  "back": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19 12H5m6-6-6 6 6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
  "clock": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 7v5l3 2" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
  "flame": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3s5 4.5 5 10a5 5 0 0 1-10 0c0-2.5 1.5-4 1.5-4s.5 2 2 2.5C10 8 12 3 12 3Z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>',
  "glass": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3h12l-1.5 17a1 1 0 0 1-1 1h-7a1 1 0 0 1-1-1L6 3Zm.6 6h10.8" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>',
  "bulb": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 18h6m-5 3h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2V16h5v-.1c0-.8.4-1.5 1-2A6 6 0 0 0 12 3Z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M12 0v1M3 4l1 1m16-1-1 1M1 11h1m20 0h1" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
  "drop": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3s-6 7-6 11a6 6 0 0 0 12 0c0-4-6-11-6-11Z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>',
}

def recipe_page(l, rid, SITE):
    src, alt = p_rec(l, rid), p_rec(other(l), rid)
    d, ui, U, T = DATA[l], DATA[l]["ui"], UI[l], RP[l]; cat = CAT_OF[rid]; r, t, n = d["recipes"][rid], TAGS[rid], nutrition(rid)
    col, cname = CAT_COLORS[cat], d["cats"][cat]["name"]; hub = rel(src, p_hub(l))
    img = f"assets/r/{rid}.jpg"
    def row(i, label, unit, dec):
        a, b = n["per250"][i], n["total"][i]
        fmt = (lambda x: f"{round(x):d}") if dec == 0 else (lambda x: num(x, l, dec))
        return f"<tr><th scope=\"row\">{e(label)}</th><td>{fmt(a)} {unit}</td><td>{fmt(b)} {unit}</td></tr>"
    rows = U["rows"]
    table = "".join([row(0, rows[0], "kcal", 0), row(1, rows[1], "g", 1), row(2, rows[2], "g", 1), row(3, rows[3], "g", 1), row(4, rows[4], "mg", 0), row(5, rows[5], "mg", 0)])
    same = [x for x in ORDER if CAT_OF[x] == cat and x != rid]
    rest = [x for x in ORDER if CAT_OF[x] != cat and x != rid]
    related = "\n".join(card(l, src, x, i) for i, x in enumerate((same + rest)[:4]))
    credit = f'<span class="credit">{e(ui["photo"])}</span>' if PEX[rid] else ""
    badges = diet_badges(l, rid)
    title = U["title_recipe"].format(name=r["name"])
    desc = INTRO[rid][LI[l]] + " " + r["why"]
    p250 = n["per250"]
    tparts = r["time"].split(" + ")
    stats = [("clock", tparts[0], ("+ " + tparts[1]) if len(tparts) > 1 else T["prep"]),
             ("flame", f"{round(p250[0])} kcal", T["kcal"]),
             ("glass", SERVES[l][rid], T["serves"])]
    nb = lambda x: re.sub(r"(\d) (?=L\b|ml\b|min\b|kcal\b|h\b|verres?\b)", "\\1\u00a0", x)
    stats_html = "".join(f'<li>{SVG[i]}<span><b>{e(nb(v))}</b><small>{e(nb(s))}</small></span></li>' for i, v, s in stats)
    ings = "".join(f'<li><label><input type="checkbox"><span class="ico" aria-hidden="true">{emoji(x)}</span><span class="txt">{e(x)}</span></label></li>' for x in r["ing"])
    steps = "".join(f"<li><div><b>{e(a)}</b><span>{e(b)}</span></div></li>" for a, b in r["steps2"])
    good = "".join(f'<li><span class="gk">{e(k)}</span><span>{e(v)}</span></li>' for k, v in ((T["tools"], r["tools"]), (T["keep"], r["keep"]), (T["drink"], r["drink"])))
    ld = {"@context": "https://schema.org", "@type": "Recipe", "name": r["name"], "inLanguage": l,
          "image": [absu(img)], "description": INTRO[rid][LI[l]], "author": {"@type": "Organization", "name": "Hylens IA", "url": SITE_URL},
          "prepTime": f"PT{t['prep']}M", "totalTime": f"PT{t['prep'] + t['wait']}M", "recipeYield": SERVES[l][rid],
          "recipeCategory": "Boisson" if l == "fr" else "Drink", "keywords": ", ".join([MOMENTS[l][cat][0]] + [UI[l]["diet"][x] for x in t["diet"]]),
          "recipeIngredient": r["ing"], "recipeInstructions": [{"@type": "HowToStep", "text": s} for s in r["steps"]],
          "nutrition": {"@type": "NutritionInformation", "servingSize": "250 ml", "calories": f"{round(p250[0])} kcal",
                        "carbohydrateContent": f"{p250[1]:.1f} g", "sugarContent": f"{p250[2]:.1f} g", "proteinContent": f"{p250[3]:.1f} g", "sodiumContent": f"{round(p250[4])} mg"}}
    crumbs_ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": U["recipes"], "item": absu(p_hub(l))},
        {"@type": "ListItem", "position": 2, "name": cname, "item": absu(p_mom(l, cat))},
        {"@type": "ListItem", "position": 3, "name": r["name"], "item": absu(src)}]}
    cfg = {"title": r["name"], "ing": r["ing"], "copied": U["copied"], "link": U["link"]}
    page = head(l, src, alt, title, desc, img, [ld, crumbs_ld]) + header(l, src, alt, "rec") + f"""
<main class="rp" style="--c:{col}">
  <div class="rp-hero">
    <img src="{rel(src, img)}" alt="{e(r["alt"])}" fetchpriority="high">{credit}
    <div class="wrap rp-backw"><a class="rp-back" href="{hub}">{SVG["back"]}{e(T["back"])}</a></div>
  </div>
  <div class="wrap">
    <div class="rp-head">
      <span class="rp-chip">{SVG["drop"]}{e(cname)}</span>
      <h1>{e(r["name"])}</h1>
      <p class="rp-intro">{e(INTRO[rid][LI[l]])}</p>
      <ul class="rp-stats">{stats_html}</ul>
      {f'<ul class="diets">{badges}</ul>' if badges else ""}
    </div>
    <div class="rp-cols">
      <section class="rp-ing">
        <h2>{e(T["ing"])}</h2>
        <p class="small">{e(T["tick"])}</p>
        <ul class="ing">{ings}</ul>
        <div class="rp-actions">
          <button type="button" class="act" id="copyIng">{ICON["copy"]}{e(U["copy"])}</button>
          <button type="button" class="act" id="share">{ICON["share"]}{e(U["share"])}</button>
          <button type="button" class="act" id="print">{ICON["print"]}{e(U["print"])}</button>
        </div>
        <p class="status" id="status" role="status" aria-live="polite"></p>
      </section>
      <section class="rp-steps">
        <h2>{e(T["steps"])}</h2>
        <ol class="method">{steps}</ol>
      </section>
    </div>
    <section class="rp-good">
      <h2>{e(T["good"])}</h2>
      <ul>{good}</ul>
    </section>
    <aside class="rp-tip" data-anim>
      <span class="tip-ico">{SVG["bulb"]}</span>
      <div><h2>{e(T["tip"])}</h2><p>{e(TIPS[rid][LI[l]])}</p></div>
    </aside>
    <section class="rp-hyd">
      <h2>{e(T["hyd"])}</h2>
      <p class="rp-why">{e(r["why"])}</p>
      <div class="rp-body">
{profile(l, rid)}
        <section class="panel nutri">
          <h2>{e(U["nutri"])}</h2>
          <table><thead><tr><td></td><th scope="col">{e(U["per250"])}</th><th scope="col">{e(U["whole"].format(v=int(round(n["vol"], -1))))}</th></tr></thead><tbody>{table}</tbody></table>
          <p class="small">{e(U["nutri_note"])}</p>
        </section>
      </div>
    </section>
    <section class="related">
      <h2>{e(T["more"])}</h2>
      <ul class="grid four">
{related}
      </ul>
    </section>
  </div>
{install(l, src)}
</main>""" + footer(l, src, REC_JS.replace("ANIM", __import__("sections").ANIM_JS) % json.dumps(cfg, ensure_ascii=False))
    (SITE / src).write_text(page)

# ---------- styles ajoutés ----------
EXTRA_CSS = """
/* Barre filtre / tri */
.toolbar { display: flex; flex-wrap: wrap; align-items: center; gap: 12px 18px; padding: 14px 0; border-block: 1px solid var(--line); margin-bottom: 14px; }
.tb-btn { display: inline-flex; align-items: center; gap: 8px; min-height: 42px; padding: 0 18px; border-radius: 999px; border: 1px solid var(--line); background: rgba(255, 255, 255, .05); color: var(--ink); font: 600 14px/1 var(--body); cursor: pointer; }
.tb-btn svg { width: 18px; height: 18px; }
.tb-btn[aria-expanded="true"] { border-color: var(--aqua); }
.fcount { min-width: 20px; height: 20px; padding: 0 6px; border-radius: 999px; display: inline-grid; place-items: center; background: var(--aqua); color: var(--on-accent); font: 600 12px/1 var(--mono); }
.rcount { font: 500 14px/1 var(--mono); color: var(--soft); margin-right: auto; }
.sortl { display: inline-flex; align-items: center; gap: 10px; font: 600 14px/1 var(--body); color: var(--soft); }
.sortl select { min-height: 42px; padding: 0 34px 0 14px; border-radius: 999px; border: 1px solid var(--line); background: var(--panel) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='m6 9 6 6 6-6' fill='none' stroke='%23BCD0E0' stroke-width='2'/%3E%3C/svg%3E") no-repeat right 12px center / 16px; color: var(--ink); font: 500 14px/1 var(--body); appearance: none; -webkit-appearance: none; }
.fpanel { margin-bottom: 16px; padding: 20px; border-radius: 20px; background: var(--panel); border: 1px solid var(--line); }
.fp-grid { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 18px; }
.fpanel fieldset { margin: 0; padding: 0; border: 0; display: flex; flex-direction: column; gap: 8px; min-width: 0; }
.fpanel legend { padding: 0; margin-bottom: 10px; font: 600 12px/1.2 var(--body); letter-spacing: .1em; text-transform: uppercase; color: var(--aqua); }
.ck { display: flex; align-items: center; gap: 10px; font-size: 15px; color: var(--soft); cursor: pointer; }
.ck input { width: 18px; height: 18px; margin: 0; accent-color: var(--aqua); flex: none; }
.ck:hover { color: var(--ink); }
.fp-actions { display: flex; justify-content: flex-end; gap: 10px; margin-top: 18px; padding-top: 16px; border-top: 1px solid var(--line); }
.btn.ghost { background: rgba(255, 255, 255, .06); color: var(--ink); border: 1.5px solid rgba(255, 255, 255, .25); }
.btn.ghost:hover { box-shadow: none; border-color: var(--ink); }
.active { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 18px; }
.active:empty { display: none; }
.chip { min-height: 34px; padding: 0 14px; border-radius: 999px; border: 1px solid var(--aqua); background: rgba(61, 214, 208, .12); color: var(--ink); font: 500 13px/1 var(--body); cursor: pointer; }
.empty { display: flex; flex-wrap: wrap; align-items: center; gap: 14px; padding: 26px; border-radius: 18px; border: 1px dashed var(--line); color: var(--soft); }
@media (max-width: 1000px) { .fp-grid { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
@media (max-width: 600px) { .fp-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); } .toolbar { flex-wrap: nowrap; gap: 8px; } .rcount { order: 3; margin: 0 0 0 auto; font-size: 13px; white-space: nowrap; } .sortl { font-size: 0; gap: 0; min-width: 0; } .sortl select { font-size: 14px; max-width: 170px; } .tb-btn { padding: 0 14px; } }

/* Cartes : lien complet */
.grid > li { min-width: 0; }
.diets { display: flex; flex-wrap: wrap; gap: 6px; }
.diets li { padding: 5px 10px; border-radius: 999px; border: 1px solid var(--line); font: 500 12px/1.1 var(--body); color: var(--soft); }

/* Page moment */
.mhero { background: radial-gradient(70% 90% at 85% 0%, color-mix(in srgb, var(--c) 22%, transparent), transparent 70%); border-bottom: 1px solid var(--line); }
.mh { display: grid; grid-template-columns: minmax(0, 1.1fr) minmax(0, .9fr); gap: clamp(24px, 4vw, 60px); align-items: center; padding-bottom: clamp(36px, 5vw, 56px); }
.mh-copy { display: flex; flex-direction: column; gap: 16px; }
.mh h1 { font-size: clamp(40px, 5.4vw, 72px); line-height: 1.02; letter-spacing: -0.05em; }
.rule { display: flex; align-items: baseline; gap: 14px; }
.rule b { font: 800 clamp(34px, 4vw, 48px)/1 var(--display); letter-spacing: -0.03em; color: var(--c); }
.rule span { font: 600 13px/1.2 var(--body); letter-spacing: .08em; text-transform: uppercase; color: var(--faint); }
.lead { color: var(--soft); font-size: clamp(17px, 1.6vw, 20px); max-width: 52ch; }
.mh-ph { aspect-ratio: 4 / 3; border-radius: 24px; overflow: hidden; border: 1px solid var(--line); margin-top: 24px; }
.mh-ph img { width: 100%; height: 100%; object-fit: cover; display: block; }
@media (max-width: 860px) { .mh { grid-template-columns: minmax(0, 1fr); } }

/* Page recette (maquette : grande photo, repères, ingrédients illustrés) */
.rp-hero { position: relative; height: clamp(280px, 48vw, 560px); overflow: hidden; background: var(--panel-2); }
.rp-hero > img { width: 100%; height: 100%; object-fit: cover; display: block; animation: rpzoom 1.2s var(--ease) both; }
.rp-hero::after { content: ""; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(3, 12, 24, .55) 0%, transparent 22%, transparent 55%, var(--deep) 100%); pointer-events: none; }
@keyframes rpzoom { from { transform: scale(1.06); opacity: .4; } to { transform: none; opacity: 1; } }
.rp-backw { position: absolute; inset: 0 0 auto; z-index: 2; padding-top: 20px; }
.rp-back { display: inline-flex; align-items: center; gap: 10px; color: var(--aqua); font: 600 15px/1 var(--body); text-decoration: none; }
.rp-back svg { width: 22px; height: 22px; }
.rp-back:hover { color: var(--ink); }
.rp .credit { z-index: 2; bottom: 18%; }
.rp-head { position: relative; z-index: 2; margin-top: clamp(-120px, -9vw, -60px); display: flex; flex-direction: column; align-items: flex-start; gap: 14px; padding-bottom: 26px; border-bottom: 1px solid var(--line); }
.rp-chip { display: inline-flex; align-items: center; gap: 6px; padding: 7px 13px; border-radius: 999px; background: rgba(3, 12, 24, .7); border: 1px solid color-mix(in srgb, var(--c) 60%, transparent); color: var(--c); font: 600 13px/1 var(--body); backdrop-filter: blur(6px); }
.rp-chip svg { width: 15px; height: 15px; }
.rp-head h1 { font-size: clamp(36px, 5.4vw, 64px); line-height: 1.02; letter-spacing: -0.05em; }
.rp-intro { font-size: clamp(17px, 1.6vw, 19px); color: var(--soft); max-width: 60ch; }
.rp-stats { display: flex; flex-wrap: wrap; gap: 14px 0; margin-top: 8px; }
.rp-stats li { display: flex; align-items: center; gap: 14px; padding: 0 clamp(18px, 3vw, 44px); border-left: 1px solid var(--line); }
.rp-stats li:first-child { padding-left: 0; border-left: 0; }
.rp-stats svg { width: 34px; height: 34px; color: var(--aqua); flex: none; }
.rp-stats b { display: block; font: 700 18px/1.2 var(--display); }
.rp-stats small { font-size: 13px; color: var(--faint); }
.rp-cols { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); padding: 34px 0; }
.rp-cols > section { padding-right: clamp(20px, 4vw, 48px); }
.rp-cols > section + section { padding: 0 0 0 clamp(20px, 4vw, 48px); border-left: 1px solid var(--line); }
.rp h2 { font-size: 23px; letter-spacing: -0.02em; margin-bottom: 18px; }
.rp-ing h2 { margin-bottom: 4px; }
.rp-ing .small { font-size: 13px; color: var(--faint); margin-bottom: 16px; }
.ing { display: flex; flex-direction: column; gap: 6px; }
.ing label { position: relative; display: flex; align-items: center; gap: 16px; padding: 6px 0; cursor: pointer; font-size: 16px; }
.ing input { position: absolute; opacity: 0; pointer-events: none; }
.ing .ico { flex: none; width: 44px; height: 44px; border-radius: 50%; display: grid; place-items: center; font-size: 24px; background: var(--panel); border: 1px solid var(--line); transition: transform .3s var(--ease), border-color .3s; }
.ing label:hover .ico { transform: scale(1.08) rotate(-6deg); border-color: var(--c); }
.ing input:checked ~ .txt { text-decoration: line-through; color: var(--faint); }
.ing input:checked ~ .ico { border-color: var(--aqua); background: rgba(61, 214, 208, .14); }
.ing input:focus-visible ~ .ico { outline: 2px solid var(--aqua); outline-offset: 2px; }
.method { counter-reset: s; display: flex; flex-direction: column; gap: 20px; font-size: 16px; }
.method li { counter-increment: s; display: flex; align-items: flex-start; gap: 16px; }
.method li div { display: flex; flex-direction: column; gap: 4px; padding-top: 6px; }
.method li b { font: 700 17px/1.25 var(--display); }
.method li span { color: var(--soft); line-height: 1.55; }
.rp-good { margin-bottom: 26px; padding: clamp(20px, 3vw, 28px); border-radius: 22px; background: var(--panel); border: 1px solid var(--line); }
.rp-good ul { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 18px; }
.rp-good li { display: flex; flex-direction: column; gap: 6px; font-size: 15px; color: var(--soft); line-height: 1.5; }
.gk { font: 600 12px/1 var(--body); letter-spacing: .08em; text-transform: uppercase; color: var(--aqua); }
@media (max-width: 760px) { .rp-good ul { grid-template-columns: minmax(0, 1fr); } }
.method li::before { content: counter(s); flex: none; width: 36px; height: 36px; border-radius: 50%; display: grid; place-items: center; background: var(--aqua); color: var(--on-accent); font: 700 15px/1 var(--mono); box-shadow: 0 0 0 5px rgba(61, 214, 208, .14); }
.rp-actions { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 22px; }
.act { display: inline-flex; align-items: center; gap: 8px; min-height: 40px; padding: 0 14px; border-radius: 999px; border: 1px solid var(--line); background: rgba(255, 255, 255, .05); color: var(--ink); font: 600 13px/1 var(--body); cursor: pointer; }
.act:hover { border-color: var(--c); }
.act svg { width: 16px; height: 16px; }
.status { min-height: 20px; font-size: 14px; color: var(--c); }
.rp-tip { display: flex; align-items: center; gap: clamp(16px, 3vw, 28px); padding: clamp(20px, 3vw, 28px) clamp(20px, 3vw, 34px); border-radius: 22px; background: linear-gradient(120deg, rgba(61, 214, 208, .10), rgba(61, 214, 208, .02)); border: 1px solid rgba(61, 214, 208, .45); }
.rp-tip h2 { color: var(--aqua); font-size: 21px; margin-bottom: 6px; }
.rp-tip p { color: var(--soft); font-size: 16px; max-width: 62ch; }
.tip-ico { flex: none; width: 58px; height: 58px; border-radius: 50%; display: grid; place-items: center; border: 1px solid rgba(61, 214, 208, .45); background: rgba(3, 12, 24, .5); color: var(--ink); }
.tip-ico svg { width: 28px; height: 28px; }
.rp-hyd { padding-top: clamp(40px, 5vw, 60px); }
.rp-why { color: var(--soft); font-size: 17px; max-width: 64ch; margin: -6px 0 20px; }
.rp-body { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 18px; }
.panel { padding: clamp(20px, 3vw, 30px); border-radius: 22px; background: var(--panel); border: 1px solid var(--line); }
.nutri table { width: 100%; border-collapse: collapse; font-size: 15px; }
.nutri th, .nutri td { padding: 10px 0; text-align: right; border-bottom: 1px solid var(--line); }
.nutri th[scope="row"] { text-align: left; font-weight: 500; color: var(--soft); }
.nutri thead th { font: 600 12px/1.3 var(--body); letter-spacing: .06em; text-transform: uppercase; color: var(--faint); padding-left: 12px; }
.nutri td { font-family: var(--mono); padding-left: 12px; white-space: nowrap; }
.nutri .small { margin-top: 12px; font-size: 12px; color: var(--faint); }
.related { padding: clamp(40px, 5vw, 64px) 0 clamp(20px, 3vw, 30px); border-top: 1px solid var(--line); margin-top: clamp(40px, 5vw, 60px); }
ul.grid.four { grid-template-columns: repeat(4, minmax(0, 1fr)); }
@media (max-width: 900px) {
  .rp-cols, .rp-body { grid-template-columns: minmax(0, 1fr); }
  .rp-cols > section, .rp-cols > section + section { padding: 0; border: 0; }
  .rp-cols > section + section { margin-top: 34px; padding-top: 30px; border-top: 1px solid var(--line); }
  ul.grid.four { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
.rp-back { padding: 9px 14px 9px 10px; border-radius: 999px; background: rgba(3, 12, 24, .72); backdrop-filter: blur(8px); -webkit-backdrop-filter: blur(8px); }
@media (max-width: 560px) {
  .rp-stats { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); width: 100%; gap: 0; }
  .rp-stats li { flex-direction: column; align-items: flex-start; gap: 8px; padding: 0 10px; }
  .rp-stats svg { width: 26px; height: 26px; }
  .rp-stats b { font-size: 15px; }
  .rp-stats small { font-size: 12px; }
  .rp-actions { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); }
  .act { flex-direction: column; justify-content: center; gap: 6px; min-height: 64px; padding: 8px 4px; border-radius: 16px; font-size: 12px; text-align: center; }
  .rp-tip { align-items: flex-start; }
  .tip-ico { width: 46px; height: 46px; }
  .nutri table { font-size: 14px; }
  .nutri thead th { font-size: 11px; }
}
@media (prefers-reduced-motion: reduce) { .rp-hero > img { animation: none; } }

/* Téléphone : blocs plus compacts */
@media (max-width: 560px) {
  .rp-hero { height: 300px; }
  .rp-head { gap: 10px; padding-bottom: 20px; }
  .rp-cols { padding: 24px 0; }
  .rp h2 { font-size: 20px; margin-bottom: 12px; }
  .ing .ico { width: 36px; height: 36px; font-size: 19px; }
  .ing label { gap: 12px; font-size: 15px; padding: 3px 0; }
  .method { gap: 14px; }
  .method li::before { width: 30px; height: 30px; font-size: 13px; box-shadow: 0 0 0 4px rgba(61, 214, 208, .14); }
  .method li b { font-size: 16px; } .method li span { font-size: 15px; }
  .rp-good { padding: 18px; border-radius: 18px; margin-bottom: 16px; }
  .rp-good ul { gap: 12px; } .rp-good li { font-size: 14px; }
  .rp-tip { padding: 16px; gap: 12px; border-radius: 18px; }
  .rp-tip h2 { font-size: 17px; margin-bottom: 4px; } .rp-tip p { font-size: 14px; }
  .tip-ico { width: 38px; height: 38px; } .tip-ico svg { width: 20px; height: 20px; }
  .rp-hyd { padding-top: 34px; }
  .rp-why { font-size: 15px; margin-bottom: 14px; }
  .rp-body { gap: 12px; }
  .panel { padding: 16px; border-radius: 18px; }
  .nutri table { font-size: 13px; }
  .nutri th, .nutri td { padding: 7px 0; }
  .nutri tr > :nth-child(3) { display: none; }
  .nutri .small { font-size: 11px; }
  .related { padding: 30px 0 10px; margin-top: 30px; }
  ul.grid.four { display: flex; gap: 14px; overflow-x: auto; scroll-snap-type: x mandatory; margin: 0 -16px; padding: 4px 16px 12px; scrollbar-width: none; }
  ul.grid.four::-webkit-scrollbar { display: none; }
  ul.grid.four > li { flex: 0 0 42%; scroll-snap-align: start; }
  ul.grid.four .rc b { font-size: 15px; }
  ul.grid.four .rc-when { display: none; }
  .install { padding-block: 24px; }
  .ins { padding: 22px 18px; gap: 14px; border-radius: 24px; }
  .ins-logo { width: 56px; border-radius: 16px; }
  .ins h2 { font-size: 22px; } .ins-copy p { font-size: 14px; }
}

/* Impression */
@media print {
  .top, footer, .rp-actions, .status, .related, .credit, .install, .rp-back, .rp-hero { display: none !important; }
  body, html { background: #fff !important; color: #000 !important; }
  .rp-head { margin-top: 0; }
  .panel, .rp-tip { background: none !important; border: 1px solid #ccc !important; }
  .rp-head h1, .rp h2, .ing, .method, .rp-intro, .rp-why, .rp-tip p, .nutri td, .nutri th, .rp-stats b, .rp-stats small { color: #000 !important; }
}
"""

def write_all(SITE):
    import sections
    import essentiel
    (SITE / "assets/recettes.css").write_text(BASE_CSS + EXTRA_CSS + sections.CSS + essentiel.CSS)
    for l in ("fr", "en"):
        (SITE / ("fr/recettes" if l == "fr" else "recipes")).mkdir(parents=True, exist_ok=True)
        import sections
        import essentiel
        sections.recipes_hub(l, SITE); essentiel.page(l, SITE)
        for c in CAT_ORDER:
            if any(CAT_OF[r] == c for r in ORDER): moment_page(l, c, SITE)
        for rid in ORDER: recipe_page(l, rid, SITE)
    # plan du site
    pairs = [("index.html", "fr/index.html"), (p_hub("en"), p_hub("fr")), (p_hyd("en"), p_hyd("fr"))]
    pairs += [(p_mom("en", c), p_mom("fr", c)) for c in CAT_ORDER if any(CAT_OF[r] == c for r in ORDER)]
    pairs += [(p_rec("en", r), p_rec("fr", r)) for r in ORDER]
    import datetime; today = datetime.date.today().isoformat()
    urls = []
    for en_p, fr_p in pairs:
        alts = f'<xhtml:link rel="alternate" hreflang="en" href="{absu(en_p)}"/><xhtml:link rel="alternate" hreflang="fr" href="{absu(fr_p)}"/>'
        for p in (en_p, fr_p): urls.append(f"  <url><loc>{absu(p)}</loc><lastmod>{today}</lastmod>{alts}</url>")
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n")
