"""Construit la feature Hydratation à partir de la version commitée du site.
Usage : python3 build.py <dossier du site>
- index.html / fr/index.html : nouveau titre, scan retiré, lien vers la page Hydratation.
- recipes.html / fr/recettes.html : page principale des recettes (ouverte dans un nouvel onglet),
  plus une page par moment et une page par recette (voir pages.py), assets/recettes.css et sitemap.xml.
Le contenu est dans data.py (textes, recettes) et meta.py (adresses, filtres, nutrition, FAQ).
"""
import re, sys, subprocess, pathlib, html
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import json
import pages
from data import FR, EN, CAT_COLORS, CAT_ORDER, FEATURED, RECIPE_META

SITE = pathlib.Path(sys.argv[1]).resolve()
e = lambda s: html.escape(s, quote=True)

LANGS = {
  "en": dict(d=EN, page="index.html", recipes="recipes.html", other_recipes="fr/recettes.html", prefix="",
             title="Hylens IA · Hydration, sport and nutrition app",
             desc="Hylens links hydration, sport and nutrition: water and electrolytes, workouts and recovery, meal scan and drink recipes. Free during the Android beta.",
             h1=None, h1_lines=["Hylens,", "hydrate better,", "perform better."],
             lede="The AI-powered hydration app. Snap your drink or your plate: you instantly see the water, sodium and sugar, and how much you still need to drink today.",
             nav_hy="Hydration", foot_scan='<a href="#scan">Meal scan</a>'),
  "fr": dict(d=FR, page="fr/index.html", recipes="fr/recettes.html", other_recipes="../recipes.html", prefix="../",
             title="Hylens IA · App hydratation, sport et alimentation",
             desc="Hylens relie hydratation, sport et alimentation : eau et électrolytes, séances et récupération, scan des repas et recettes de boissons. Gratuit en bêta Android.",
             h1=None, h1_lines=["Hylens,", "mieux s’hydrater,", "mieux performer."],
             lede="L’app d’hydratation avec IA. Prenez en photo votre boisson ou votre assiette : vous voyez aussitôt l’eau, le sodium et le sucre, et ce qu’il vous reste à boire aujourd’hui.",
             nav_hy="Hydratation", foot_scan='<a href="#scan">Scan repas</a>'),
}
ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def plural(tpl, n):
    one, many = tpl.split("|"); return (one if n == 1 else many).replace("{n}", str(n))

def git_head(rel):
    # accueil d’origine (commit ebcc9d4), avant les ajouts du générateur : la reconstruction reste identique
    return subprocess.run(["git", "-C", str(SITE), "show", f"ebcc9d4:{rel}"], capture_output=True, text=True, check=True).stdout

def sub_once(pattern, repl, s, flags=re.S):
    new, n = re.subn(pattern, lambda m: repl, s, count=1, flags=flags)
    assert n == 1, pattern
    return new

def rep_once(old, new, s):
    assert s.count(old) == 1, (old[:70], s.count(old)); return s.replace(old, new)

# ---------- Section de l'accueil ----------

EAU = {
 "fr": {"eyebrow": "Hydratation", "title": ("Votre eau,", "vos électrolytes."), "text": "Hylens suit aussi ce que vous buvez et ce que vous perdez en transpirant.", "els_label": "Électrolytes suivis",
        "today": "Aujourd’hui", "goal": "sur 2,5 L", "val": "1,8 L", "more": "En savoir plus",
        "els": [("Na", "Sodium", 72), ("K", "Potassium", 58), ("Mg", "Magnésium", 80), ("Ca", "Calcium", 64)]},
 "en": {"eyebrow": "Hydration", "title": ("Your water,", "your electrolytes."), "text": "Hylens also tracks what you drink and what you lose through sweat.", "els_label": "Tracked electrolytes",
        "today": "Today", "goal": "of 2.5 L", "val": "1.8 L", "more": "Learn more",
        "els": [("Na", "Sodium", 72), ("K", "Potassium", 58), ("Mg", "Magnesium", 80), ("Ca", "Calcium", 64)]},
}
EAU_CSS = """
<style>
/* Zone Hydratation : une zone à part, entre l'ouverture et la zone sport */
#eau { position: relative; z-index: 2; min-height: 100vh; display: flex; align-items: center; padding-block: clamp(70px, 9vw, 120px); --o: 0; --ty: 60px; }
/* pas de fond : les carpes animées restent visibles ; une lueur d'eau suit l'entrée et la sortie */
#eau::before { content: ""; position: absolute; inset: 0; pointer-events: none; opacity: var(--o);
  background: radial-gradient(55% 60% at 72% 50%, rgba(40, 140, 255, .20), transparent 70%), radial-gradient(45% 55% at 20% 40%, rgba(61, 214, 208, .10), transparent 70%); }
#eau > .wrap { width: 100%; opacity: var(--o); transform: translateY(var(--ty)) scale(calc(.94 + var(--o) * .06)); }
.eau-gap { height: 100vh; }
.eau-row { position: relative; display: grid; grid-template-columns: minmax(0, 1.1fr) minmax(0, .9fr); gap: clamp(30px, 5vw, 80px); align-items: center; }
.eau-t h2 { font-size: clamp(34px, 4.4vw, 56px); line-height: 1.04; margin: 12px 0 14px; }
.eau-t h2 em { display: block; font-style: normal; color: var(--aqua); }
.eau-t p { color: var(--soft); font-size: 19px; max-width: 40ch; }
.eau-t h2, .eau-t p { text-shadow: 0 2px 18px rgba(3, 12, 24, .8); }
.eau-els { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 10px; margin: 28px 0 22px; padding: 0; list-style: none; max-width: 520px; }
.eau-els li { display: flex; flex-direction: column; gap: 7px; padding: 12px; border-radius: 16px; background: rgba(9, 25, 45, .7); border: 1px solid var(--line); }
.eau-els b { font: 800 20px/1 var(--display); color: var(--aqua); }
.eau-els small { font-size: 12px; color: var(--faint); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.eau-els i { display: block; align-self: stretch; height: 4px; border-radius: 2px; background: rgba(255, 255, 255, .08); overflow: hidden; }
.eau-els i::after { content: ""; display: block; height: 100%; width: 0; border-radius: 2px; background: linear-gradient(90deg, var(--aqua), #5FC2FF); transition: width 1.2s cubic-bezier(.22, 1, .36, 1) .6s; }
#eau.on .eau-els i::after { width: var(--w); }
.eau-els li:nth-child(2) i::after { transition-delay: .75s; } .eau-els li:nth-child(3) i::after { transition-delay: .9s; } .eau-els li:nth-child(4) i::after { transition-delay: 1.05s; }
.eau-more { display: inline-flex; align-items: center; gap: 6px; font: 600 15px/1 var(--body); text-decoration: none; }
.eau-more svg { width: 16px; height: 16px; transition: transform .3s; }
.eau-more:hover svg { transform: translate(2px, -2px); }
.eau-vis { position: relative; justify-self: center; width: min(100%, 360px); aspect-ratio: 1; }
.eau-vis::before { content: ""; position: absolute; inset: -12%; border-radius: 50%; background: radial-gradient(circle, rgba(61, 214, 208, .25), transparent 65%); animation: eauGlow 4s ease-in-out infinite alternate; }
@keyframes eauGlow { to { transform: scale(1.08); opacity: .6; } }
.eau-vis > svg { position: absolute; inset: 0; width: 100%; height: 100%; transform: rotate(-90deg); }
.eau-vis circle { fill: none; stroke-width: 7; }
.eau-vis .bg { stroke: rgba(61, 214, 208, .14); }
.eau-vis .fg { stroke: url(#eauGrad); stroke-linecap: round; stroke-dasharray: 0 100; transition: stroke-dasharray 2s cubic-bezier(.22, 1, .36, 1) .2s; }
/* lueur de l'anneau en CSS (le filtre SVG dessinait un carré sur Chrome Android) */
.eau-vis::after { content: ""; position: absolute; inset: 3%; border-radius: 50%; box-shadow: 0 0 22px 2px rgba(61, 214, 208, .35), inset 0 0 18px rgba(61, 214, 208, .25); pointer-events: none; }
#eau.on .eau-vis .fg { stroke-dasharray: 72 100; }
.eau-in { position: absolute; inset: 9%; border-radius: 50%; overflow: hidden; clip-path: circle(50% at 50% 50%); -webkit-mask-image: -webkit-radial-gradient(white, black); isolation: isolate; display: grid; place-content: center; text-align: center; background: rgba(3, 12, 24, .75); box-shadow: inset 0 0 40px rgba(61, 214, 208, .15); }
.eau-in::before, .eau-in::after { content: ""; position: absolute; left: -50%; right: -50%; top: 100%; height: 200%; border-radius: 42%; transition: top 2s cubic-bezier(.22, 1, .36, 1) .2s; }
.eau-in::before { background: rgba(61, 214, 208, .28); animation: eauSpin 8s linear infinite; }
.eau-in::after { background: rgba(40, 140, 255, .22); animation: eauSpin 11s linear infinite reverse; }
#eau.on .eau-in::before { top: 30%; } #eau.on .eau-in::after { top: 33%; }
@keyframes eauSpin { to { transform: rotate(360deg); } }
.eau-in > * { position: relative; z-index: 1; }
.eau-in small { font: 600 12px/1 var(--body); letter-spacing: .1em; text-transform: uppercase; color: var(--soft); }
.eau-in b { font: 800 clamp(44px, 5vw, 60px)/1.05 var(--display); color: var(--ink); letter-spacing: -0.03em; }
.eau-in span { font-size: 14px; color: var(--soft); }
.eau-in .drop { width: 26px; height: 26px; margin: 0 auto 6px; color: var(--aqua); }
.eau-t, .eau-vis { transition: opacity .9s cubic-bezier(.22, 1, .36, 1), transform .9s cubic-bezier(.22, 1, .36, 1); }
@media (max-width: 820px) {
  .eau-row { grid-template-columns: minmax(0, 1fr); text-align: center; }
  .eau-vis { order: -1; width: min(70vw, 260px); }
  .eau-t p { margin-inline: auto; font-size: 17px; }
  .eau-els { margin-inline: auto; gap: 6px; } .eau-els li { padding: 10px 6px; align-items: center; }
}
@media (prefers-reduced-motion: reduce) {
  .eau-vis::before, .eau-in::before, .eau-in::after { animation: none; }
  .eau-vis .fg, .eau-in::before, .eau-in::after, .eau-els i::after, .eau-t, .eau-vis { transition: none; }
}
</style>
"""
EAU_JS = """<script>(function(){function m(){if(location.hash==="#mentions"){var d=document.getElementById("mentions");if(d){d.open=true;d.scrollIntoView();}}}addEventListener("hashchange",m);addEventListener("load",m);})();</script>
<script>(function(){
  var z=document.getElementById("eau"),g=document.getElementById("eauGap");if(!z)return;
  var still=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches;
  function c(x){return Math.max(0,Math.min(1,x));}
  function size(){if(g)g.style.height=z.offsetHeight+"px";}
  function tick(){
    var h=innerHeight,r=z.getBoundingClientRect();
    var enter=c((h*0.95-r.top)/(h*0.55)), leave=c((r.bottom-h*0.08)/(h*0.55)), o=Math.min(enter,leave);
    if(still){o=enter>0?1:0;}
    z.style.setProperty("--o",o.toFixed(3));
    z.style.setProperty("--ty",(still?0:((1-enter)*70-(1-leave)*70)).toFixed(1)+"px");
    if(o>0.6)z.classList.add("on");
  }
  var t=false;addEventListener("scroll",function(){if(t)return;t=true;requestAnimationFrame(function(){t=false;tick();});},{passive:true});
  addEventListener("resize",function(){size();tick();});size();tick();
})();</script>
"""
def eau_section(lang, L):
    T = EAU[lang]; hyd = pages.rel(L["page"], pages.p_hyd(lang))
    els = "".join(f'<li><b>{a}</b><small>{e(n)}</small><i style="--w:{w}%"></i></li>' for a, n, w in T["els"])
    t1, t2 = T["title"]
    return f"""    <section id="eau">
      <div class="wrap eau-row">
        <div class="eau-t">
          <span class="eyebrow">{e(T["eyebrow"])}</span>
          <h2>{e(t1)} <em>{e(t2)}</em></h2>
          <p>{e(T["text"])}</p>
          <ul class="eau-els" aria-label="{e(T["els_label"])}">{els}</ul>
          <a class="eau-more" href="{hyd}">{e(T["more"])} {ARROW}</a>
        </div>
        <div class="eau-vis" aria-hidden="true">
          {atoms(T)}
          <svg viewBox="0 0 120 120"><defs><linearGradient id="eauGrad" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3DD6D0"/><stop offset="1" stop-color="#5FC2FF"/></linearGradient></defs><circle class="bg" cx="60" cy="60" r="55"/><circle class="fg" cx="60" cy="60" r="55" pathLength="100"/></svg>
          <div class="eau-in"><svg class="drop" viewBox="0 0 24 24"><path d="M12 3s-6 7-6 11a6 6 0 0 0 12 0c0-4-6-11-6-11z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg><small>{e(T["today"])}</small><b>{e(T["val"])}</b><span>{e(T["goal"])}</span></div>
        </div>
      </div>
    </section>
    <div class="eau-gap" id="eauGap" aria-hidden="true"></div>

"""

# ---- Atomes autour de l'anneau d'eau
def atoms(T):
    out = []
    for i, (sym, name, _) in enumerate(T["els"]):
        dur = 2.2 + i * 0.35
        e_path = "M26 0 A26 9 0 1 1 -26 0 A26 9 0 1 1 26 0"
        orbits = "".join(f'<g transform="rotate({a})"><ellipse rx="26" ry="9"/><circle class="el" r="2.4"><animateMotion dur="{dur + k * 0.4:.2f}s" begin="-{k * 0.7:.1f}s" repeatCount="indefinite" path="{e_path}"/></circle></g>' for k, a in enumerate((0, 60, -60)))
        out.append(f'<span class="atom" style="--a:{i * 90 + 45}deg"><span class="atom-in"><svg viewBox="-32 -32 64 64" role="img" aria-label="{e(name)}"><g class="orb">{orbits}</g><circle class="nuc" r="12"/><text dy="4">{sym}</text></svg></span></span>')
    return '<div class="atoms" aria-hidden="true">' + "".join(out) + '</div>'

ATOM_CSS = """
<style>
.atoms { position: absolute; inset: -16%; animation: atomsTurn 46s linear infinite; pointer-events: none; z-index: 2; }
.atom { position: absolute; left: 50%; top: 50%; width: 76px; height: 76px; margin: -38px 0 0 -38px; transform: rotate(var(--a)) translateY(calc(-1 * min(214px, 52vw * .62))) rotate(calc(-1 * var(--a))); }
.atom-in { display: block; width: 100%; height: 100%; animation: atomsTurn 46s linear infinite reverse; }
.atom svg { width: 100%; height: 100%; overflow: visible; }
.atom .orb ellipse { fill: none; stroke: rgba(61, 214, 208, .45); stroke-width: 1; }
.atom .el { fill: #7CD8FF; }
.atom .nuc { fill: rgba(6, 24, 43, .92); stroke: var(--aqua); stroke-width: 1.6; }
.atom text { fill: var(--aqua); font: 800 11px var(--display); text-anchor: middle; }
@keyframes atomsTurn { to { transform: rotate(360deg); } }
.atoms { opacity: calc(var(--o) * 1); }
@media (max-width: 820px) { .atoms { inset: -12%; } .atom { width: 54px; height: 54px; margin: -27px 0 0 -27px; transform: rotate(var(--a)) translateY(calc(-1 * min(160px, 40vw))) rotate(calc(-1 * var(--a))); } }
@media (prefers-reduced-motion: reduce) { .atoms, .atom-in { animation: none; } }
/* Zone sport : ce que propose Hylens (sous le titre des Défis) */
.head .sp-text { margin-top: 6px; font-size: 17px; max-width: 52ch; }
.sp-list { display: flex; flex-wrap: wrap; justify-content: center; gap: 10px; margin: 8px 0 0; padding: 0; list-style: none; }
.sp-list li { display: inline-flex; align-items: center; gap: 8px; padding: 10px 16px; border-radius: 999px; background: rgba(9, 25, 45, .7); border: 1px solid var(--line); font: 600 14px/1 var(--body); }
.sp-list svg { width: 18px; height: 18px; color: var(--aqua); flex: none; }
/* Zone recettes : vidéo du scan dans le téléphone du milieu */
.phone-screen video { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.phone-screen .scan-tag { position: absolute; top: 12px; left: 50%; transform: translateX(-50%); z-index: 2; display: inline-flex; align-items: center; gap: 6px; padding: 6px 10px; border-radius: 999px; background: rgba(3, 12, 24, .75); color: var(--aqua); font: 700 11px/1 var(--body); letter-spacing: .06em; text-transform: uppercase; white-space: nowrap; }
.phone-screen .scan-tag i { width: 7px; height: 7px; border-radius: 50%; background: #FF5A5A; animation: recBlink 1.2s steps(2) infinite; }
@keyframes recBlink { 50% { opacity: 0; } }
.recipe-row > .fan { grid-column: 1; grid-row: 1; }
.recipe-row > .recipe-copy { grid-column: 2; grid-row: 1 / span 2; }
.fan-link { grid-column: 1; grid-row: 2; justify-self: center; margin-top: -6px; display: inline-flex; align-items: center; gap: 8px; padding: 12px 20px; border-radius: 999px; border: 1px solid rgba(61, 214, 208, .45); background: rgba(9, 25, 45, .7); color: var(--aqua); font: 600 15px/1 var(--body); text-decoration: none; transition: border-color .2s, transform .2s; }
.fan-link:hover { border-color: var(--aqua); transform: translateY(-2px); }
.fan-link svg { width: 16px; height: 16px; }
@media (max-width: 820px) { .recipe-row > .fan, .recipe-row > .recipe-copy, .fan-link { grid-column: auto; grid-row: auto; } .fan-link { margin-top: 0; } }
.priv-note { max-width: 720px; margin: 6px auto 14px; font-size: 12.5px; line-height: 1.55; color: var(--faint); text-align: center; }
.priv-note a { color: var(--soft); }
.rc-points { display: flex; flex-direction: column; gap: 14px; margin: 6px 0 0; padding: 0; list-style: none; }
.rc-points li { display: flex; gap: 14px; align-items: flex-start; }
.rc-points span.ic { flex: none; width: 44px; height: 44px; border-radius: 14px; display: grid; place-items: center; background: rgba(61, 214, 208, .12); border: 1px solid rgba(61, 214, 208, .35); color: var(--aqua); }
.rc-points span.ic svg { width: 22px; height: 22px; }
.rc-points b { display: block; font: 800 19px/1.2 var(--display); margin-bottom: 3px; }
.rc-points small { color: var(--soft); font-size: 16px; line-height: 1.45; }
@media (max-width: 820px) { .rc-points { text-align: left; } }
</style>
"""

SPORT = {
 "fr": {"text": "Hylens vous propose des séances à faire chez vous, suit le travail de chaque muscle et calcule votre récupération.",
        "pts": [("play", "Séances guidées"), ("muscle", "Charge par muscle"), ("moon", "Récupération : sommeil, cœur, eau")]},
 "en": {"text": "Hylens offers workouts to do at home, tracks how hard each muscle works and calculates your recovery.",
        "pts": [("play", "Guided workouts"), ("muscle", "Load per muscle"), ("moon", "Recovery: sleep, heart, water")]},
}
SVGI = {
 "play": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/><path d="m10 8.5 5 3.5-5 3.5z" fill="currentColor"/></svg>',
 "muscle": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 7v10M3 9.5v5M18 7v10M21 9.5v5M6 12h12" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
 "moon": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>',
 "book": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z M4 21V5M8 7h7" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>',
 "scan": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 8V5a1 1 0 0 1 1-1h3M16 4h3a1 1 0 0 1 1 1v3M20 16v3a1 1 0 0 1-1 1h-3M8 20H5a1 1 0 0 1-1-1v-3" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><circle cx="12" cy="12" r="3.5" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
}

RECIPES = {
 "fr": {"eyebrow": "Recettes & scan repas", "tag": "Scan repas",
        "alt": "Une femme photographie son assiette, Hylens affiche les calories et les macros",
        "pts": [("book", "Des recettes pour vous", "Plats et boissons, avec leurs valeurs, pour chaque moment de la journée."),
                ("scan", "Scannez votre repas", "Une photo de l’assiette : Hylens calcule les calories et les macros.")]},
 "en": {"eyebrow": "Recipes & meal scan", "tag": "Meal scan",
        "alt": "A woman photographs her plate, Hylens shows the calories and macros",
        "pts": [("book", "Recipes for you", "Dishes and drinks, with their values, for every moment of the day."),
                ("scan", "Scan your meal", "One photo of the plate: Hylens works out the calories and macros.")]},
}

def live_title(lines):
    """Titre vivant : chaque lettre flotte et change de couleur. Mots insécables, lecteurs d'écran : aria-label."""
    full = " ".join(lines)
    out, k = [], 0
    for li, line in enumerate(lines):
        words = []
        for w in line.split(" "):
            letters = []
            for ch in w:
                letters.append(f'<span class="lt" style="--i:{k}">{e(ch)}</span>'); k += 1
            words.append('<span class="wd">' + "".join(letters) + "</span>")
        out.append(f'<span class="ln ln{li}" aria-hidden="true">' + " ".join(words) + "</span>")
    return f'<h1 class="live" aria-label="{e(full)}">' + "".join(out) + "</h1>"

LIVE_CSS = """
<style>
.hero h1.live { display: flex; flex-direction: column; align-items: center; gap: .08em; font-size: clamp(40px, 6.6vw, 96px); line-height: 1.02; letter-spacing: -0.03em; }
.live .ln { display: block; }
.live .ln0 { font-size: 1.18em; }
.live .wd { display: inline-block; white-space: nowrap; }
.live .lt { display: inline-block; color: var(--ink); animation: ltFloat 3.6s ease-in-out infinite, ltColor 7s ease-in-out infinite; animation-delay: calc(var(--i) * -0.13s), calc(var(--i) * -0.18s); will-change: transform; }
.live .ln0 .lt { color: var(--aqua); }
@keyframes ltFloat { 0%, 100% { transform: translateY(0) rotate(0); } 50% { transform: translateY(-0.07em) rotate(-1.5deg); } }
@keyframes ltColor { 0%, 100% { color: #EFF7FC; } 33% { color: #3DD6D0; } 66% { color: #7CC4FF; } }
.hero .lede { font-size: clamp(15px, 1.4vw, 18px); max-width: 48ch; color: var(--soft); }
@media (prefers-reduced-motion: reduce) { .live .lt { animation: none; } }
body.still .live .lt { animation-play-state: paused; }
</style>
"""

def build_main(lang, L):
    import json
    s = git_head(L["page"]); ui = L["d"]["ui"]
    rp = L["recipes"].split("/")[-1]
    s = sub_once(r"<title>.*?</title>", f"<title>{e(L['title'])}</title>", s)
    s = sub_once(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{e(L["desc"])}">', s)
    s = sub_once(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{e(L["title"])}">', s)
    s = sub_once(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{e(L["desc"])}">', s)
    s = sub_once(r'"description": "[^"]*"', f'"description": "{L["desc"]}"', s)
    s = sub_once(r"<h1>.*?</h1>", live_title(L["h1_lines"]), s)
    s = sub_once(r'<p class="lede">.*?</p>', f'<p class="lede">{e(L["lede"])}</p>', s)
    s = sub_once(r'<a class="btn" href="#scan">[^<]*</a>', "@@RECIPES@@", s)
    # « Devenir testeur » à gauche en bleu, « Voir les recettes » à droite en gris, même onglet
    s, n = re.subn(r'@@RECIPES@@(\s*)<a class="btn ghost" href="#beta" data-beta>([^<]*)</a>',
                   lambda m: f'<a class="btn" href="#beta" data-beta>{m.group(2)}</a>{m.group(1)}<a class="btn ghost" href="{rp}">{e(ui["see"])} {ARROW}</a>', s, count=1)
    assert n == 1
    hyd = pages.rel(L["page"], pages.p_hyd(L["lang"]))
    s = sub_once(r'\n\s*<a class="link" href="#scan">Scan</a>', f'\n        <a class="link" href="{hyd}">{e(L["nav_hy"])}</a>', s)
    s = sub_once(r'    <section id="scan">.*?</section>\n', "", s)
    s = rep_once(L["foot_scan"], f'<a href="{hyd}">{e(L["nav_hy"])}</a>', s)
    s = rep_once("function scanSync() {", "function scanSync() { if (!scanV) return;", s)
    s = rep_once('if ("IntersectionObserver" in window) new IntersectionObserver(function (es) { es.forEach(function (e) { scanSeen',
                 'if (scanV && "IntersectionObserver" in window) new IntersectionObserver(function (es) { es.forEach(function (e) { scanSeen', s)
    s = rep_once('$("tryOpen").onclick', 'if ($("tryOpen")) $("tryOpen").onclick', s)
    s = rep_once('    <div id="nuit">', eau_section(lang, L) + '    <div id="nuit">', s)
    # zone sport : texte d'introduction
    T2 = SPORT[lang]; pts2 = "".join(f'<li>{SVGI[i]}{e(x)}</li>' for i, x in T2["pts"])
    s, n = re.subn(r'(<section id="defis">\s*<div class="nuit-wrap">\s*<div class="head rise">.*?)(</div>)',
                   lambda m: m.group(1) + f'<p class="sp-text">{e(T2["text"])}</p><ul class="sp-list">{pts2}</ul>' + m.group(2), s, count=1, flags=re.S)
    assert n == 1
    # zone recettes : vidéo du scan dans le téléphone du milieu + texte recettes et scan
    R = RECIPES[lang]; vid = pages.rel(L["page"], "assets/scan.mp4"); post = pages.rel(L["page"], "assets/scan-poster.jpg")
    s = sub_once(r'<div class="phone"><div class="phone-screen"><img loading="lazy" src="[^"]*poke\.jpg"[^>]*><div>.*?</div></div></div>',
                 f'<div class="phone"><div class="phone-screen"><video id="scanVideo" muted loop playsinline preload="metadata" poster="{post}" src="{vid}" aria-label="{e(R["alt"])}"></video><span class="scan-tag"><i></i>{e(R["tag"])}</span></div></div>', s)
    pts = "".join(f'<li><span class="ic">{SVGI[i]}</span><div><b>{e(a)}</b><small>{e(b)}</small></div></li>' for i, a, b in R["pts"])
    s, n = re.subn(r'(<div class="recipe-copy rise">).*?(</div>\n      </div>\n    </section>)',
                   lambda m: m.group(1) + f'\n          <span class="eyebrow">{e(R["eyebrow"])}</span>\n          <ul class="rc-points">{pts}</ul>\n        ' + m.group(2), s, count=1, flags=re.S)
    assert n == 1
    # zone sport : le mannequin ne déborde plus de la zone (découpe à ses bords)
    s = rep_once('dusk.style.opacity = o.toFixed(3); dusk.style.visibility = o > 0 ? "visible" : "hidden";',
                 'dusk.style.opacity = o.toFixed(3); dusk.style.visibility = o > 0 ? "visible" : "hidden"; var mt = Math.max(0, rz.top), mb = Math.min(h, rz.bottom), mk = "linear-gradient(180deg, transparent " + mt.toFixed(0) + "px, #000 " + (mt + 140).toFixed(0) + "px, #000 " + (mb - 220).toFixed(0) + "px, transparent " + mb.toFixed(0) + "px)"; dusk.style.webkitMaskImage = mk; dusk.style.maskImage = mk;', s)
    s = rep_once("</head>", ATOM_CSS + LIVE_CSS + "</head>", s)
    # pas de pastille « Bêta Android · gratuite · places limitées » au-dessus du titre
    s, n = re.subn(r'\n\s*<span class="pill"><i></i>[^<]*</span>', "", s, count=1)
    assert n == 1
    # vidéo des carpes : source dès le HTML pour que la lecture auto démarre tout de suite, sans bouton lecture natif
    koi = pages.rel(L["page"], "assets/koi.mp4")
    s = rep_once('<video id="filmVideo" muted loop playsinline autoplay preload="auto"', f'<video id="filmVideo" muted loop playsinline autoplay disablepictureinpicture disableremoteplayback preload="auto" src="{koi}"', s)
    s = rep_once(f'if (!(navigator.connection && navigator.connection.saveData)) filmV.src = "{koi}";',
                 'if (navigator.connection && navigator.connection.saveData) { filmV.removeAttribute("src"); filmV.load(); }\n  else { filmV.defaultMuted = true; filmV.muted = true; ["loadedmetadata", "loadeddata"].forEach(function (t) { filmV.addEventListener(t, function () { playFilm(); }); }); document.addEventListener("visibilitychange", function () { if (!document.hidden) playFilm(); }); setTimeout(playFilm, 0); }', s)
    s = rep_once("</head>", "<style>video::-webkit-media-controls, video::-webkit-media-controls-start-playback-button, video::-webkit-media-controls-overlay-play-button { display: none !important; -webkit-appearance: none; }</style>\n</head>", s)
    # polices hébergées sur le site (plus d'appel à Google Fonts)
    fonts = pages.rel(L["page"], "assets/fonts/fonts.css")
    s = rep_once('<link rel="preconnect" href="https://fonts.googleapis.com">\n', "", s)
    s = rep_once('<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n', "", s)
    s = rep_once('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@700;800&family=Figtree:wght@400;500;600;700&family=DM+Mono:wght@400;500&display=swap">', f'<link rel="stylesheet" href="{fonts}">', s)
    s = s.replace('"image": "https://www.hylensia.fr/assets/og.jpg"', f'"image": "https://www.hylensia.fr/assets/og-{lang}.jpg"')
    # information RGPD sous l'inscription
    PRIV = {"fr": ("En vous inscrivant, vous acceptez qu’Hectorone utilise votre e-mail uniquement pour vous inviter à la bêta et vous prévenir du lancement. Il est conservé jusqu’à 6 mois après le lancement, puis supprimé. Vous pouvez y accéder, demander sa suppression ou vous désinscrire à tout moment en écrivant à contact@hectorone.fr, et saisir la CNIL en cas de litige.", "Politique de confidentialité"),
            "en": ("By signing up, you agree that Hectorone uses your email only to invite you to the beta and tell you about the launch. It is kept until 6 months after launch, then deleted. You can access it, ask for its deletion or unsubscribe at any time by writing to contact@hectorone.fr, and contact the CNIL (French data protection authority) in case of dispute.", "Privacy policy")}[lang]
    purl = "https://api.hectorone.fr/privacy" if lang == "fr" else "privacy.html"
    s = rep_once('<div class="copy-row">', f'<p class="priv-note">{e(PRIV[0])} <a href="{purl}">{e(PRIV[1])}</a></p>\n          <div class="copy-row">', s)
    if lang == "en":
        s = s.replace('<a href="https://api.hectorone.fr/privacy">Privacy policy</a>', '<a href="privacy.html">Privacy policy</a>')
    # image de partage à jour (titre hydratation / sport / alimentation), une par langue
    s = s.replace('content="https://www.hylensia.fr/assets/og.jpg"', f'content="https://www.hylensia.fr/assets/og-{lang}.jpg"')
    if 'name="twitter:image"' not in s:
        s = rep_once("</head>", f'<meta name="twitter:image" content="https://www.hylensia.fr/assets/og-{lang}.jpg">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n</head>', s)
    # SEO : nom de marque, mots clés de l'app, site
    KW = {"fr": ("hydratation, sport, alimentation, électrolytes, boissons d’effort, récupération, scan repas, calories", ["Suivi de l’hydratation et des électrolytes", "Séances de sport et charge par muscle", "Scan des repas : calories et macros", "Recettes de boissons pour le sport"]),
          "en": ("hydration, sport, nutrition, electrolytes, sports drinks, recovery, meal scan, calories", ["Hydration and electrolyte tracking", "Workouts and load per muscle", "Meal scan: calories and macros", "Drink recipes for sport"])}[lang]
    s = rep_once('"applicationCategory": "HealthApplication",', '"applicationCategory": "HealthApplication", "alternateName": ["Hylens", "Hylens IA"], "keywords": ' + json.dumps(KW[0], ensure_ascii=False) + ', "featureList": ' + json.dumps(KW[1], ensure_ascii=False) + ',', s)
    site = {"@context": "https://schema.org", "@type": "WebSite", "name": "Hylens IA", "alternateName": "Hylens", "url": "https://www.hylensia.fr/", "inLanguage": lang}
    s = rep_once("</head>", '<meta property="og:site_name" content="Hylens IA">\n<script type="application/ld+json">' + json.dumps(site, ensure_ascii=False) + "</script>\n</head>", s)
    # crédits photo détaillés dans les mentions légales
    if lang == "fr":
        s = rep_once("<p>Valeurs nutritionnelles : table Ciqual (Anses) et USDA FoodData Central. Photos : Pexels.</p>",
                     '<p>Valeurs nutritionnelles : table Ciqual (Anses) et USDA FoodData Central.</p>\n          <p>Crédits photo : les photos des recettes, des moments de la roue et de la page Hydratation &amp; sport proviennent de <a href="https://www.pexels.com/fr-fr/">Pexels</a>. Elles sont utilisées selon la <a href="https://www.pexels.com/fr-fr/license/">licence Pexels</a>, qui autorise leur usage gratuit, y compris commercial. Les droits restent à leurs photographes. Le logo et les visuels de l’application appartiennent à Hylens.</p>', s)
    else:
        s = rep_once("<p>Nutrition values: Ciqual table (ANSES) and USDA FoodData Central. Photos: Pexels.</p>",
                     '<p>Nutrition values: Ciqual table (ANSES) and USDA FoodData Central.</p>\n          <p>Photo credits: the photos of the recipes, the wheel moments and the Hydration &amp; sport page come from <a href="https://www.pexels.com/">Pexels</a>. They are used under the <a href="https://www.pexels.com/license/">Pexels license</a>, which allows free use, including commercial use. Rights remain with their photographers. The logo and app visuals belong to Hylens.</p>', s)
    # « Recettes » ouvre directement la page Recettes
    s = rep_once('<a class="link" href="#fonctions">', f'<a class="link" href="{rp}">', s)
    # lien sous les 3 téléphones vers les recettes de boissons
    LNK = {"fr": "Voir les recettes de boissons", "en": "See the drink recipes"}[lang]
    s, n = re.subn(r'(<div class="fan rise">.*?\n        </div>)', lambda m: m.group(1) + f'\n        <a class="fan-link" href="{rp}">{e(LNK)} {ARROW}</a>', s, count=1, flags=re.S)
    assert n == 1
    # mannequin détouré (PNG transparent fourni par l'utilisateur)
    s = rep_once('mannequin-" + side + ".jpg"', 'mannequin-" + side + ".png"', s)
    s = rep_once("  .body-stage { background: var(--mannequin); border-radius: 24px; padding: 16px; }", "  .body-stage { padding: 16px 0; }", s)

    s = rep_once("</head>", EAU_CSS + "</head>", s)
    s = rep_once("</body>", EAU_JS + "</body>", s)
    (SITE / L["page"]).write_text(s)

for lang, L in LANGS.items():
    L["lang"] = lang
    build_main(lang, L)
    print(lang, "accueil ok")
pages.write_all(SITE)
print("pages recettes ok")
