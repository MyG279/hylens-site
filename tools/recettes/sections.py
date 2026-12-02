"""Page Recettes : la roue des moments, le bar à recettes (recherche, puces, filtres, tri) et les cartes rondes."""
import json
from data import CAT_COLORS, CAT_ORDER, SERVES, PAGE
from meta import UI, FAQ, MOMENT_PHOTO, nutrition
from content import REC, REC2, BAR
from pages import (e, ARROW, ICON, DATA, ORDER, CAT_OF, head, header, footer, card, install, rel, other, plural, num,
                   p_hub, p_rec, tonicity, fold)

def img_of(rid): return "assets/r/hero.jpg" if rid == "concombre" else f"assets/r/{rid}.jpg"

ANIM_JS = """
(function () {
  var els = [].slice.call(document.querySelectorAll("[data-anim]"));
  if (!("IntersectionObserver" in window)) { els.forEach(function (el) { el.classList.add("in"); }); return; }
  var io = new IntersectionObserver(function (es) { es.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } }); }, { threshold: 0.2 });
  els.forEach(function (el) { io.observe(el); });
})();
"""

# =====================================================================
# Page Recettes
# =====================================================================
HUB_JS = """
(function () {
  var CFG = __CFG__;
  /* ---- liste : filtres et tri ---- */
  var FAM = ["moment", "sport", "time", "diet", "season"];
  var grid = document.getElementById("grid"), panel = document.getElementById("fPanel"), openB = document.getElementById("fOpen");
  var heads = {}; [].slice.call(grid.querySelectorAll(".g-head")).forEach(function (h) { heads[h.dataset.head] = h; });
  var items = [].slice.call(grid.querySelectorAll("li:not(.g-head)")), boxes = [].slice.call(panel.querySelectorAll("input")), sortS = document.getElementById("sort");
  function state() { var s = {}; FAM.forEach(function (f) { s[f] = []; }); boxes.forEach(function (b) { if (b.checked) s[b.name].push(b.value); }); return s; }
  function ok(li, s) { return FAM.every(function (f) { if (!s[f].length) return true; var have = (li.getAttribute("data-" + f) || "").split(" "); return s[f].some(function (v) { return have.indexOf(v) >= 0; }); }); }
  var SORT = {
    reco: function (a, b) { return a.dataset.order - b.dataset.order; },
    fast: function (a, b) { return (a.dataset.prep - b.dataset.prep) || (a.dataset.order - b.dataset.order); },
    sugar: function (a, b) { return (a.dataset.sugar - b.dataset.sugar) || (a.dataset.order - b.dataset.order); },
    sodium: function (a, b) { return (b.dataset.na - a.dataset.na) || (a.dataset.order - b.dataset.order); }
  };
  var qIn = document.getElementById("q"), pills = [].slice.call(document.querySelectorAll(".pill"));
  function fold(t) { return (t || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, ""); }
  function apply(save) {
    var s = state(), n = 0, words = fold(qIn.value).split(/\s+/).filter(Boolean), act = document.getElementById("fActive"), k = 0;
    var sorted = items.slice().sort(SORT[sortS.value] || SORT.reco);
    CFG.cats.forEach(function (c) {
      var h = heads[c], k = 0; grid.appendChild(h);
      sorted.forEach(function (li) { if (li.dataset.moment !== c) return; grid.appendChild(li); var y = ok(li, s) && words.every(function (w) { return li.dataset.q.indexOf(w) >= 0; }); li.hidden = !y; if (y) { n++; k++; } });
      h.hidden = !k;
    });
    var p = CFG.results.split("|"); document.getElementById("rCount").textContent = (n === 1 ? p[0] : p[1]).replace("{n}", n);
    document.getElementById("empty").hidden = n > 0;
    act.textContent = "";
    boxes.forEach(function (b) {
      if (!b.checked) return; k++;
      var c = document.createElement("button"); c.type = "button"; c.className = "chip"; c.textContent = b.parentNode.textContent.trim() + " ×";
      c.setAttribute("aria-label", CFG.remove + " " + b.parentNode.textContent.trim());
      c.onclick = function () { b.checked = false; apply(true); }; act.appendChild(c);
    });
    pills.forEach(function (p) {
      var v = p.dataset.pill, on = v === "all" ? !s.moment.length && !s.time.length : v === "quick" ? s.time.indexOf("quick") >= 0 : s.moment.indexOf(v) >= 0;
      p.setAttribute("aria-pressed", on ? "true" : "false");
    });
    var fc = document.getElementById("fCount"); fc.hidden = !k; fc.textContent = k;
    if (window.__sync) window.__sync();
    if (save) {
      var q = []; FAM.forEach(function (f) { if (s[f].length) q.push(f + "=" + s[f].join(",")); });
      if (sortS.value !== "reco") q.push("sort=" + sortS.value);
      try { history.replaceState(null, "", location.pathname + (q.length ? "?" + q.join("&") : "")); } catch (e) {}
    }
  }
  function clear() { boxes.forEach(function (b) { b.checked = false; }); apply(true); }
  function show(open) { panel.hidden = !open; openB.setAttribute("aria-expanded", open ? "true" : "false"); if (open) boxes[0].focus(); }
  openB.onclick = function () { show(panel.hidden); };
  document.getElementById("fDone").onclick = function () { show(false); openB.focus(); };
  document.getElementById("fClear").onclick = clear; document.getElementById("fClear2").onclick = clear;
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !panel.hidden) { show(false); openB.focus(); } });
  boxes.forEach(function (b) { b.addEventListener("change", function () { apply(true); }); });
  sortS.addEventListener("change", function () { apply(true); });
  qIn.addEventListener("input", function () { apply(false); });
  pills.forEach(function (p) {
    p.onclick = function () {
      var v = p.dataset.pill;
      boxes.forEach(function (b) {
        if (v === "all") { if (b.name === "moment" || b.name === "time") b.checked = false; }
        else if (v === "quick") { if (b.name === "time" && b.value === "quick") b.checked = !b.checked; }
        else if (b.name === "moment") b.checked = b.value === v ? !b.checked : false;
      });
      apply(true);
    };
  });

  /* ---- roue des moments : tourne seule, sert de tri ---- */
  var sel = document.getElementById("sel");
  var wheel = document.getElementById("wheel"), btns = [].slice.call(wheel.querySelectorAll(".w-item")), mbox = boxes.filter(function (b) { return b.name === "moment"; });
  var still = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var step = 360 / btns.length, rot = 0, speed = 0, hover = false, raf = 0, x0 = null, dragged = false, last = -2;
  var nameEl = document.getElementById("wName"), ruleEl = document.getElementById("wRule");
  function setRot() { wheel.style.setProperty("--rot", rot.toFixed(2) + "deg"); }
  function loop() { var goal = hover ? 0.02 : 0.14; speed += (goal - speed) * 0.04; rot += speed; setRot(); raf = requestAnimationFrame(loop); }
  function spin(on) {
    if (still) on = false;
    wheel.classList.toggle("spin", on);
    if (on && !raf) raf = requestAnimationFrame(loop);
    if (!on && raf) { cancelAnimationFrame(raf); raf = 0; speed = 0; }
  }
  function selected() { for (var k = 0; k < mbox.length; k++) if (mbox[k].checked) return CFG.cats.indexOf(mbox[k].value); return -1; }
  function center(i) { nameEl.textContent = i >= 0 ? CFG.names[i] : CFG.total; ruleEl.textContent = i >= 0 ? CFG.rules[i] : CFG.choose; }
  function syncWheel() {
    var i = selected();
    btns.forEach(function (b, k) { b.setAttribute("aria-pressed", k === i ? "true" : "false"); });
    wheel.style.setProperty("--c", i >= 0 ? CFG.colors[i] : "#3DD6D0"); wheel.classList.toggle("none", i < 0);
    center(i);
    if (i >= 0) { spin(false); rot += ((-i * step - rot) % 360 + 540) % 360 - 180; setRot(); } else spin(true);
    if (i === last || !sel) return; last = i;
    sel.style.setProperty("--c", i >= 0 ? CFG.colors[i] : "#3DD6D0");
    document.getElementById("selName").textContent = i >= 0 ? CFG.names[i] : CFG.allName;
    document.getElementById("selRule").textContent = i >= 0 ? CFG.rules[i] + " · " + CFG.counts[i] : CFG.allRule;
    document.getElementById("selText").textContent = i >= 0 ? CFG.texts[i] : CFG.allText;
    document.getElementById("selImg").src = i >= 0 ? CFG.imgs[i] : CFG.allImg;
    document.getElementById("selReset").hidden = i < 0;
    sel.classList.remove("flash"); void sel.offsetWidth; sel.classList.add("flash");
  }
  function down() { setTimeout(function () { document.getElementById("liste").scrollIntoView({ behavior: still ? "auto" : "smooth" }); }, still ? 0 : 750); }
  function pick(i) { var c = CFG.cats[i]; mbox.forEach(function (b) { b.checked = b.value === c; }); apply(true); down(); }
  function none() { mbox.forEach(function (b) { b.checked = false; }); apply(true); }
  btns.forEach(function (b, k) {
    b.onclick = function () { if (dragged) { dragged = false; return; } pick(k); };
    b.onmouseenter = b.onfocus = function () { center(k); };
    b.onmouseleave = b.onblur = function () { center(selected()); };
  });
  wheel.addEventListener("mouseenter", function () { hover = true; });
  wheel.addEventListener("mouseleave", function () { hover = false; center(selected()); });
  document.getElementById("wAll").onclick = none;

  /* lancer la roue d'un geste */
  wheel.addEventListener("pointerdown", function (ev) { x0 = ev.clientX; });
  wheel.addEventListener("pointerup", function (ev) {
    if (x0 === null) return; var dx = ev.clientX - x0; x0 = null;
    if (Math.abs(dx) > 30) { dragged = true; setTimeout(function () { dragged = false; }, 60); if (selected() < 0 && !still) speed += dx * 0.02; }
  });

  /* ---- état de départ : adresse filtrée, anciens liens ---- */
  var q = {}; location.search.replace(/^\\?/, "").split("&").forEach(function (kv) { var p = kv.split("="); if (p[0]) q[decodeURIComponent(p[0])] = decodeURIComponent(p[1] || ""); });
  boxes.forEach(function (b) { if (q[b.name] && q[b.name].split(",").indexOf(b.value) >= 0) b.checked = true; });
  if (q.sort && SORT[q.sort]) sortS.value = q.sort;
  var h = location.hash.slice(1);
  if (CFG.old[h]) { location.replace(CFG.old[h]); return; }
  var hm = CFG.cats.indexOf(h);
  if (hm >= 0) { boxes.forEach(function (b) { if (b.name === "moment" && b.value === h) b.checked = true; }); }
  window.__sync = syncWheel;
  /* ---- envoyer une recette / une demande : messagerie prête à envoyer ---- */
  function send(subject, body) {
    var q = encodeURIComponent(CFG.mail), desk = window.matchMedia && matchMedia("(hover: hover) and (pointer: fine)").matches;
    if (desk) window.open("https://mail.google.com/mail/?view=cm&fs=1&to=" + q + "&su=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body), "_blank", "noopener");
    else location.href = "mailto:" + CFG.mail + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
  }
  var fs = document.getElementById("fShare"), fm = document.getElementById("fMiss");
  if (fs) fs.addEventListener("submit", function (ev) { ev.preventDefault(); var f = fs.elements;
    send(CFG.subjRec + f.name.value, ["name", "ing", "steps", "when", "who"].map(function (k) { return CFG.lab[k] + " :\\n" + f[k].value; }).join("\\n\\n")); });
  if (fm) fm.addEventListener("submit", function (ev) { ev.preventDefault(); send(CFG.subjMiss, fm.elements.msg.value); });
  apply(false);
  if (FAM.some(function (f) { return q[f]; }) || hm >= 0) document.getElementById("liste").scrollIntoView();

  /* ---- mix du jour ---- */
  var now = new Date(), day = Math.floor((now - new Date(now.getFullYear(), 0, 0)) / 864e5), m = CFG.mix[day % CFG.mix.length];
  if (m && document.getElementById("mix")) { var img = document.getElementById("mixImg"); img.src = m.i; img.alt = ""; document.getElementById("mixName").textContent = m.n; document.getElementById("mix").href = m.h; }
})();
"""

def wheel(l, src):
    d, R2 = DATA[l], REC2[l]; N = len(CAT_ORDER); step = 360 / N
    conic = ", ".join(f"color-mix(in srgb, {CAT_COLORS[c]} 46%, #06182B) {i * step:.0f}deg {(i + 1) * step:.0f}deg" for i, c in enumerate(CAT_ORDER))
    items = "".join(f'<button type="button" class="w-item" style="--i:{i};--c:{CAT_COLORS[c]}" aria-pressed="false" aria-label="{e(d["cats"][c]["name"])}">'
                    f'<span class="w-in"><img src="{rel(src, f"assets/r/{MOMENT_PHOTO[c]}.jpg")}" alt=""><span>{e(d["cats"][c]["name"])}</span></span></button>' for i, c in enumerate(CAT_ORDER))
    return f"""<div class="wheel none spin" id="wheel" style="--rot:0deg;--step:{step}deg;--c:#3DD6D0">
            <div class="w-ring" style="background:conic-gradient(from {-step / 2:.0f}deg, {conic})"></div>
            {items}
            <button type="button" class="w-center" id="wAll"><small id="wRule">{e(R2["choose"])}</small><b id="wName">{e(plural(UI[l]["results"], len(ORDER)))}</b></button>
          </div>"""

def recipes_hub(l, SITE):
    src, alt = p_hub(l), p_hub(other(l))
    d, U, P, R = DATA[l], UI[l], PAGE[l], REC[l]
    count = {c: sum(1 for rid in ORDER if CAT_OF[rid] == c) for c in CAT_ORDER}
    def fam(name, values):
        opts = "".join(f'<label class="ck"><input type="checkbox" name="{name}" value="{v}"><span>{e(lab)}</span></label>' for v, lab in values)
        return f'<fieldset><legend>{e(U["fam"][name])}</legend>{opts}</fieldset>'
    moment = fam("moment", [(c, d["cats"][c]["name"]) for c in CAT_ORDER]).replace("<fieldset>", "<fieldset hidden>")
    panel = "".join([moment, fam("sport", list(U["sport"].items())),
                     fam("time", list(U["time"].items())), fam("diet", list(U["diet"].items())), fam("season", list(U["season"].items()))])
    sorts = "".join(f'<option value="{k}">{e(v)}</option>' for k, v in U["sorts"].items())
    heads = "\n".join(f'        <li class="g-head" data-head="{c}" style="--c:{CAT_COLORS[c]}"><img src="{rel(src, f"assets/r/{MOMENT_PHOTO[c]}.jpg")}" alt=""><div><b>{e(d["cats"][c]["name"])}</b><small>{e(d["cats"][c]["rule"])} · {e(d["cats"][c]["label"])}</small></div><i></i></li>' for c in CAT_ORDER)
    cards = heads + "\n" + "\n".join(card(l, src, rid, i) for i, rid in enumerate(ORDER))
    mix = [{"n": d["recipes"][rid]["name"], "h": rel(src, p_rec(l, rid)), "i": rel(src, img_of(rid))} for rid in ORDER]
    old = {f"r-{rid}": rel(src, p_rec(l, rid)) for rid in ORDER}
    cfg = {"results": U["results"], "remove": U["clear"], "mix": mix, "old": old, "cats": CAT_ORDER, "all": R["all"],
           "counts": [plural(U["results"], count[c]) for c in CAT_ORDER], "total": plural(U["results"], len(ORDER))}
    R2 = REC2[l]; B = BAR[l]
    cfg.update({"mail": "contact@hectorone.fr", "subjRec": B["subj_rec"], "subjMiss": B["subj_miss"],
                "lab": {"name": B["f_name"], "ing": B["f_ing"], "steps": B["f_steps"], "when": B["f_when"], "who": B["f_who"]}})
    cfg.update({"names": [d["cats"][c]["name"] for c in CAT_ORDER], "rules": [f'{d["cats"][c]["rule"]} · {d["cats"][c]["label"]}' for c in CAT_ORDER],
                "texts": [d["cats"][c]["short"] for c in CAT_ORDER], "colors": [CAT_COLORS[c] for c in CAT_ORDER],
                "imgs": [rel(src, f"assets/r/{MOMENT_PHOTO[c]}.jpg") for c in CAT_ORDER], "choose": R2["choose"],
                "allName": R2["all"], "allRule": R2["all_rule"], "allText": R2["all_text"], "allImg": rel(src, img_of("concombre"))})
    page = head(l, src, alt, R["title"], R["desc"], "assets/r/pasteque.jpg") + header(l, src, alt, "rec") + f"""
<main>
  <section class="whero" id="roue">
    <img class="wh-bg" src="{rel(src, "assets/r/pasteque.jpg")}" alt="" fetchpriority="high">
    <div class="wrap wh-grid">
      <div class="wh-copy">
        <span class="eyebrow">{e(R["eyebrow"])}</span>
        <h1>{"".join(f"<span>{e(x)}</span>" for x in R2["h1"])}</h1>
        <p>{e(R2["lede"])}</p>
      </div>
      <div class="wh-wheel">
        {wheel(l, src)}
      </div>
    </div>
  </section>

  <section class="sec lsec" id="liste">
    <div class="wrap">
      <div class="bar-head">
        <div><span class="eyebrow">{e(B["eyebrow"])}</span><h2>{e(B["title"])}</h2></div>
        <label class="search"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" stroke-width="2"/><path d="m20 20-4-4" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg><span class="sr">{e(B["search_label"])}</span><input type="search" id="q" placeholder="{e(B["search"])}" autocomplete="off"></label>
      </div>
      <div class="toolbar">
        <button type="button" class="tb-btn" id="fOpen" aria-expanded="false" aria-controls="fPanel">{ICON["filter"]}{e(U["filter"])} <span class="fcount" id="fCount" hidden></span></button>
        <p class="rcount" id="rCount" aria-live="polite">{e(plural(U["results"], len(ORDER)))}</p>
        <label class="sortl">{e(U["sort"])}<select id="sort">{sorts}</select></label>
      </div>
      <div class="fpanel" id="fPanel" hidden>
        <div class="fp-grid">{panel}</div>
        <div class="fp-actions"><button type="button" class="btn ghost small" id="fClear">{e(U["clear"])}</button><button type="button" class="btn small" id="fDone">{e(U["done"])}</button></div>
      </div>
      <div class="active" id="fActive"></div>
      <ul class="grid" id="grid">
{cards}
      </ul>
      <p class="empty" id="empty" hidden>{e(U["empty"])} <button type="button" class="btn ghost small" id="fClear2">{e(U["clear"])}</button></p>
    </div>
  </section>
  <section class="sec contrib" id="partager">
    <div class="wrap ct-grid">
      <form class="ct-card ct-share" id="fShare" data-anim>
        <span class="ct-ic">{ICON["share"]}</span>
        <h2>{e(B["share_t"])}</h2>
        <p>{e(B["share_p"])}</p>
        <label>{e(B["f_name"])}<input name="name" required maxlength="80"></label>
        <label>{e(B["f_ing"])}<textarea name="ing" rows="3" required maxlength="800"></textarea></label>
        <label>{e(B["f_steps"])}<textarea name="steps" rows="2" maxlength="800"></textarea></label>
        <div class="ct-row"><label>{e(B["f_when"])}<select name="when"><option>{e(B["any"])}</option>{"".join(f'<option>{e(d["cats"][c]["name"])}</option>' for c in CAT_ORDER)}</select></label>
        <label>{e(B["f_who"])}<input name="who" maxlength="40"></label></div>
        <button class="btn" type="submit">{e(B["f_send"])} {ARROW}</button>
        <small>{e(B["f_note"])}</small>
      </form>
      <div class="ct-side">
        <form class="ct-card ct-miss" id="fMiss" data-anim>
          <span class="ct-ic">?</span>
          <h2>{e(B["miss_t"])}</h2>
          <p>{e(B["miss_p"])}</p>
          <textarea name="msg" rows="3" required maxlength="600" placeholder="{e(B["miss_ph"])}" aria-label="{e(B["miss_t"])}"></textarea>
          <button class="btn ghost" type="submit">{e(B["miss_send"])}</button>
        </form>
        <div class="ct-card ct-soon" data-anim aria-disabled="true">
          <span class="soon-tag">{e(B["soon_tag"])}</span>
          <h2>{e(B["soon_t"])}</h2>
          <p>{e(B["soon_p"])}</p>
          <div class="soon-vis" aria-hidden="true"><i style="--h:40%"></i><i style="--h:70%"></i><i style="--h:30%"></i><i style="--h:85%"></i><i style="--h:55%"></i></div>
        </div>
      </div>
    </div>
  </section>
  <section class="ritual">
    <div class="wrap"><div class="rit" data-anim>
      <div><span class="rit-tag">{e(B["rit_tag"])}</span><h2>{"".join(f"<span>{e(x)}</span>" for x in B["rit_title"])}</h2></div>
      <p>{e(B["rit_text"])}</p>
    </div></div>
  </section>
{install(l, src)}
</main>""" + footer(l, src, HUB_JS.replace("__CFG__", json.dumps(cfg, ensure_ascii=False)))
    (SITE / src).write_text(page)


# =====================================================================
# Styles
# =====================================================================
CSS = r"""
.small.note { margin-top: 18px; font-size: 13px; color: var(--faint); max-width: 80ch; }
.sec.alt { background: var(--night); border-block: 1px solid var(--line); }

/* ===== Image pleine largeur ===== */
@keyframes kb { from { transform: scale(1.09); opacity: .3; } }
.fh-mix { display: flex; align-items: center; gap: 14px; padding: 8px 18px 8px 8px; border-radius: 999px; background: rgba(6, 24, 43, .82); border: 1px solid var(--line); backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px); color: var(--ink); text-decoration: none; animation: in .9s .5s var(--ease) both; transition: border-color .25s; }
.fh-mix:hover { border-color: var(--aqua); }
.fh-mix img { width: 54px; height: 54px; border-radius: 50%; object-fit: cover; }
.fh-mix small { display: block; font: 600 11px/1.2 var(--body); letter-spacing: .1em; text-transform: uppercase; color: var(--aqua); }
.fh-mix b { font: 600 16px/1.3 var(--body); }
.fh-mix svg { width: 20px; height: 20px; color: var(--aqua); }

/* ===== Recettes : la roue en grand ===== */
.whero { position: relative; isolation: isolate; overflow: hidden; display: flex; align-items: center; min-height: calc(100vh - 77px); padding-block: clamp(40px, 6vw, 80px); }
.wh-bg { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; z-index: -2; transform: scale(1.06); filter: blur(3px) saturate(1.1); animation: kb 2.2s var(--ease) both; }
.whero::before { content: ""; position: absolute; inset: 0; z-index: -1; background: radial-gradient(60% 70% at 72% 50%, rgba(61, 214, 208, .18), transparent 70%), linear-gradient(90deg, rgba(3, 12, 24, .96) 0%, rgba(3, 12, 24, .84) 45%, rgba(3, 12, 24, .7) 100%), linear-gradient(0deg, var(--deep) 0%, transparent 30%); }
.wh-grid { width: 100%; display: grid; grid-template-columns: minmax(0, .85fr) minmax(0, 1.15fr); gap: clamp(24px, 4vw, 60px); align-items: center; }
.wh-copy { display: flex; flex-direction: column; align-items: flex-start; gap: 18px; animation: in .9s .15s var(--ease) both; }
.wh-copy h1 { font-size: clamp(44px, 6vw, 88px); line-height: .98; letter-spacing: -0.055em; }
.wh-copy h1 span { display: block; } .wh-copy h1 span:nth-child(2) { color: var(--aqua); }
.wh-copy > p { font-size: clamp(17px, 1.5vw, 21px); color: var(--soft); max-width: 40ch; }
.wh-hint { display: flex; align-items: center; gap: 10px; font-size: 15px !important; color: var(--ink) !important; }
.wh-hint i { width: 10px; height: 10px; border-radius: 50%; background: var(--aqua); box-shadow: 0 0 0 0 rgba(61, 214, 208, .6); animation: ping 1.8s infinite; }
@keyframes ping { 70% { box-shadow: 0 0 0 12px rgba(61, 214, 208, 0); } 100% { box-shadow: 0 0 0 0 rgba(61, 214, 208, 0); } }
.wh-wheel { display: grid; place-items: center; padding: 20px 0; animation: in 1s .3s var(--ease) both; }
.wheel { --S: min(580px, calc(100vw - 40px)); --d: calc(var(--S) * .25); --R: calc(var(--S) * .37); position: relative; width: var(--S); height: var(--S); touch-action: pan-y; user-select: none; }
.wheel::after { content: ""; position: absolute; inset: -16px; border-radius: 50%; border: 1px solid rgba(61, 214, 208, .3); animation: halo 3.2s ease-in-out infinite; pointer-events: none; }
@keyframes halo { 50% { transform: scale(1.035); opacity: .35; } }
.w-ring { position: absolute; inset: 0; border-radius: 50%; border: 1px solid var(--line); transform: rotate(var(--rot)); transition: transform 1s var(--ease), box-shadow .5s; box-shadow: inset 0 0 0 calc(var(--S) * .11) rgba(3, 12, 24, .4), 0 0 80px -30px var(--c); }
.w-ring::after { content: ""; position: absolute; inset: 22%; border-radius: 50%; border: 1px dashed rgba(150, 205, 235, .3); }
.wheel:hover .w-ring { box-shadow: inset 0 0 0 calc(var(--S) * .11) rgba(3, 12, 24, .4), 0 0 120px -20px var(--c); }
.wheel::before { content: ""; position: absolute; z-index: 3; left: 50%; top: -18px; margin-left: -13px; border: 13px solid transparent; border-top: 17px solid var(--c); transition: border-color .5s, opacity .3s, transform .4s var(--ease); }
.wheel.none::before { opacity: 0; transform: translateY(-8px); }
.w-item { position: absolute; z-index: 2; left: 50%; top: 50%; width: var(--d); height: var(--d); margin: calc(var(--d) / -2) 0 0 calc(var(--d) / -2); padding: 0; border: 0; border-radius: 50%; background: none; cursor: pointer;
  transform: rotate(calc(var(--i) * var(--step))) translateY(calc(var(--R) * -1)) rotate(calc(var(--i) * var(--step) * -1 - var(--rot))); transition: transform 1s var(--ease); }
.spin .w-ring, .spin .w-item { transition: none; }
.w-in { position: relative; display: block; width: 100%; height: 100%; border-radius: 50%; overflow: hidden; border: 4px solid var(--c); background: var(--panel-2); transition: transform .35s var(--ease), filter .3s, box-shadow .35s; }
.w-in img { width: 100%; height: 100%; object-fit: cover; display: block; pointer-events: none; transition: transform .5s var(--ease); }
.w-in span { position: absolute; inset: auto 0 0; padding: 16px 4px 10px; background: linear-gradient(transparent, rgba(3, 12, 24, .92)); font: 700 clamp(11px, 1.2vw, 14px)/1.1 var(--body); color: #fff; }
.wheel:not(.none) .w-item .w-in { filter: saturate(.55) brightness(.75); }
.wheel:hover .w-item:not(:hover) .w-in { filter: saturate(.6) brightness(.7); }
.w-item:hover .w-in, .w-item:focus-visible .w-in { filter: none !important; transform: scale(1.18); box-shadow: 0 0 0 6px color-mix(in srgb, var(--c) 35%, transparent), 0 22px 44px -12px var(--c); }
.w-item:hover img { transform: scale(1.1); }
.w-item[aria-pressed="true"] .w-in { filter: none !important; transform: scale(1.16); box-shadow: 0 0 0 7px color-mix(in srgb, var(--c) 35%, transparent), 0 22px 44px -12px var(--c); }
.w-center { position: absolute; z-index: 1; inset: 30%; border-radius: 50%; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 6px; text-align: center; padding: 10px; cursor: pointer; color: var(--ink);
  background: radial-gradient(circle at 50% 30%, var(--panel-2), var(--deep)); border: 2px solid var(--c); transition: border-color .5s, transform .3s var(--ease); box-shadow: 0 0 60px -16px var(--c); }
.w-center:hover { transform: scale(1.04); }
.w-center small { font: 500 clamp(11px, 1.1vw, 13px)/1.25 var(--mono); color: var(--soft); }
.w-center b { font: 800 clamp(20px, 2.4vw, 30px)/1.05 var(--display); letter-spacing: -0.03em; }
@media (max-width: 900px) { .whero { min-height: 0; } .wh-grid { grid-template-columns: minmax(0, 1fr); } .wh-copy { align-items: center; text-align: center; } .wh-copy > p { margin-inline: auto; } }

/* Sélection affichée sous la roue */
.sel { display: grid; grid-template-columns: auto minmax(0, 1fr) auto; gap: clamp(16px, 3vw, 30px); align-items: center; padding: clamp(18px, 3vw, 28px); margin-bottom: 22px; border-radius: 30px;
  background: linear-gradient(115deg, color-mix(in srgb, var(--c) 18%, var(--panel)), var(--panel) 70%); border: 1px solid color-mix(in srgb, var(--c) 45%, transparent); transition: background .5s, border-color .5s; }
.sel.flash .sel-ring { animation: pop .7s var(--ease); } .sel.flash .sel-copy { animation: in .6s var(--ease); }
@keyframes pop { from { transform: scale(.6) rotate(-40deg); opacity: 0; } }
.sel-ring { width: clamp(84px, 10vw, 120px); aspect-ratio: 1; border-radius: 50%; overflow: hidden; border: 4px solid var(--c); box-shadow: 0 0 0 8px color-mix(in srgb, var(--c) 20%, transparent); }
.sel-ring img { width: 100%; height: 100%; object-fit: cover; display: block; }
.sel-copy { display: flex; flex-direction: column; gap: 6px; }
.sel-copy small { font: 500 14px/1.2 var(--mono); color: var(--c); }
.sel-copy h2 { font-size: clamp(32px, 4.4vw, 56px); line-height: 1; }
.sel-copy p { color: var(--soft); max-width: 60ch; }
.sel-act { display: flex; flex-direction: column; gap: 8px; }
.h-touch { display: none; }
@media (hover: none) { .h-mouse { display: none; } .h-touch { display: inline; } }
@media (max-width: 760px) {
  .sel { grid-template-columns: auto minmax(0, 1fr); gap: 6px 14px; padding: 14px; border-radius: 22px; text-align: left; }
  .sel-ring { width: 64px; border-width: 3px; box-shadow: 0 0 0 5px color-mix(in srgb, var(--c) 20%, transparent); }
  .sel-copy h2 { font-size: 22px; }
  .sel-copy p { display: none; }
  .sel-act { grid-column: 1 / -1; flex-direction: row; }
  .sel-act .btn { flex: 1; min-height: 40px; }
}

/* Bar à recettes (maquette) */
.bar-head { display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: 18px 30px; margin-bottom: 22px; }
.bar-head h2 { font-size: clamp(28px, 3.6vw, 44px); letter-spacing: -0.04em; margin-top: 8px; }
.search { position: relative; display: flex; align-items: center; width: min(100%, 380px); }
.search svg { position: absolute; left: 18px; width: 18px; height: 18px; color: var(--faint); pointer-events: none; }
.search input { width: 100%; min-height: 52px; padding: 0 20px 0 48px; border-radius: 999px; border: 1px solid var(--line); background: var(--panel); color: var(--ink); font: 500 15px/1 var(--body); }
.search input::placeholder { color: var(--faint); }
.search input:focus { outline: none; border-color: var(--aqua); box-shadow: 0 0 0 4px rgba(61, 214, 208, .15); }
.sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }
.pills { display: flex; gap: 10px; overflow-x: auto; padding: 2px 2px 14px; margin-bottom: 14px; scrollbar-width: none; }
.pills::-webkit-scrollbar { display: none; }
.pill { flex: none; display: inline-flex; align-items: center; gap: 8px; min-height: 46px; padding: 0 22px; border-radius: 999px; border: 1px solid var(--line); background: rgba(255, 255, 255, .04); color: var(--soft); font: 600 14px/1 var(--body); cursor: pointer; transition: background .25s, color .25s, border-color .25s; }
.pill i { width: 9px; height: 9px; border-radius: 50%; background: var(--c); }
.pill:hover { color: var(--ink); border-color: var(--c, var(--aqua)); }
.pill[aria-pressed="true"] { background: var(--c, var(--aqua)); border-color: var(--c, var(--aqua)); color: var(--on-accent); }
.pill[aria-pressed="true"] i { background: var(--on-accent); }
.ritual { padding: clamp(30px, 4vw, 50px) 0 0; }
.rit { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); align-items: center; gap: 24px clamp(24px, 5vw, 80px); padding: clamp(26px, 4vw, 44px); border-radius: 28px; background: radial-gradient(80% 140% at 0% 0%, rgba(61, 214, 208, .22), transparent 60%), var(--panel); border: 1px solid var(--line); }
.rit-tag { display: inline-block; padding: 8px 16px; border-radius: 999px; background: var(--gold); color: #2B2100; font: 700 12px/1 var(--body); letter-spacing: .08em; text-transform: uppercase; margin-bottom: 16px; }
.rit h2 { font-size: clamp(24px, 3vw, 34px); letter-spacing: -0.03em; line-height: 1.15; }
.rit h2 span { display: block; }
.rit p { color: var(--soft); font-size: 17px; max-width: 46ch; }
@media (max-width: 760px) { .rit { grid-template-columns: minmax(0, 1fr); } }
ul.grid { grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)); gap: 44px 28px; padding-top: 10px; }
.rc { height: 100%; display: flex; flex-direction: column; align-items: center; gap: 6px; text-align: center; color: var(--ink); text-decoration: none; animation: in .5s var(--ease) both; }
.rc-ph { position: relative; display: block; width: 100%; aspect-ratio: 1; border-radius: 50%; border: 4px solid var(--c); background: var(--panel-2); box-shadow: 0 0 0 6px color-mix(in srgb, var(--c) 14%, transparent); margin-bottom: 22px; transition: transform .45s var(--ease), box-shadow .45s; }
.rc-ph img { width: 100%; height: 100%; object-fit: cover; display: block; border-radius: 50%; transition: transform .7s var(--ease); }
.rc:hover .rc-ph, .rc:focus-visible .rc-ph { transform: translateY(-8px); box-shadow: 0 0 0 10px color-mix(in srgb, var(--c) 28%, transparent), 0 26px 44px -22px var(--c); }
.rc:hover .rc-ph img { transform: rotate(6deg); }
.rc-tag { position: absolute; left: 50%; bottom: -14px; transform: translateX(-50%); white-space: nowrap; padding: 6px 12px; border-radius: 999px; background: var(--deep); border: 1px solid var(--c); font: 600 11px/1 var(--body); letter-spacing: .06em; text-transform: uppercase; color: var(--c); }
.rc b { font: 800 19px/1.15 var(--display); letter-spacing: -0.02em; }
.rc-when { font-size: 13px; line-height: 1.35; color: var(--soft); }
.rc-foot { margin-top: auto; padding-top: 8px; width: 100%; display: flex; justify-content: space-between; align-items: center; gap: 10px; border-top: 1px solid var(--line); }
.rc-foot small { font: 500 13px/1 var(--mono); color: var(--faint); }
.rc-see { display: inline-flex; align-items: center; gap: 4px; font: 600 13px/1 var(--body); color: var(--c); }
.rc-see svg { width: 14px; height: 14px; transition: transform .3s var(--ease); }
.rc:hover .rc-see svg { transform: translate(2px, -2px); }
@media (max-width: 640px) { ul.grid { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 34px 16px; } .rc b { font-size: 16px; } .rc-when { font-size: 12px; } .rc-see { font-size: 0; } .rc-see svg { width: 16px; height: 16px; } .rc-tag { font-size: 10px; padding: 5px 9px; } }

/* Bandeau d'installation */
.install { padding-block: clamp(40px, 6vw, 80px); }
.ins { display: grid; grid-template-columns: auto minmax(0, 1fr) auto; gap: clamp(20px, 3vw, 40px); align-items: center; padding: clamp(24px, 4vw, 48px); border-radius: 34px;
  background: radial-gradient(90% 140% at 0% 0%, rgba(61, 214, 208, .3), transparent 55%), linear-gradient(120deg, #0E2F45, #0A1C33); border: 1px solid rgba(61, 214, 208, .45); box-shadow: 0 40px 80px -50px rgba(61, 214, 208, .6); }
.ins-logo { width: clamp(72px, 8vw, 104px); height: auto; border-radius: 24px; box-shadow: 0 18px 40px -14px rgba(61, 214, 208, .7); animation: float 4s ease-in-out infinite; }
@keyframes float { 50% { transform: translateY(-8px) rotate(-3deg); } }
.ins-copy { display: flex; flex-direction: column; gap: 10px; }
.ins h2 { font-size: clamp(28px, 3.4vw, 44px); line-height: 1.05; } .ins h2 span { display: block; } .ins h2 span:nth-child(2) { color: var(--aqua); }
.ins-copy p { color: var(--soft); max-width: 52ch; }
.ins-cta { display: flex; flex-direction: column; align-items: center; gap: 10px; }
.ins-cta small { font-size: 13px; color: var(--faint); }
@media (max-width: 860px) { .ins { grid-template-columns: minmax(0, 1fr); justify-items: center; text-align: center; } .ins-copy p { margin-inline: auto; } }

/* ===== Hydratation : l'essentiel en 4 blocs ===== */
@keyframes bob { 50% { transform: translateY(-5px); } }

/* Hypo / iso / hyper */
@keyframes fizz { 50% { transform: translateY(-6px); } }

/* ===== Animations au défilement (seulement si JS) ===== */
.js .profile:not(.in) .g-bar i { width: 0; }
@media (prefers-reduced-motion: reduce) {
  .fh-mix, .wh-bg, .wh-copy, .wh-wheel, .rc { animation: none; }
  .w-ring, .w-item, .wheel::after, .ins-logo, .wh-hint i { transition: none; animation: none !important; }
  .js [data-anim], .js [data-anim] * { transition: none !important; }
}

/* ===== Hydratation : la goutte ===== */
.drop { position: relative; max-width: 360px; width: 100%; margin: 0 auto; }
.drop svg { width: 100%; display: block; overflow: visible; filter: drop-shadow(0 30px 50px rgba(61, 214, 208, .25)); }
@keyframes wave { to { transform: translateX(100px); } }
@media (max-width: 860px) { .drop { max-width: 260px; } }

/* ===== Page recette : profil ===== */
.profile { margin-bottom: 18px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px 40px; }
.profile h2, .profile .small { grid-column: 1 / -1; }
.profile h2 { margin-bottom: 0 !important; }
.gauge { display: flex; flex-direction: column; gap: 10px; }
.g-head { display: flex; justify-content: space-between; align-items: baseline; gap: 10px; }
.g-head b { font: 600 13px/1 var(--body); letter-spacing: .08em; text-transform: uppercase; color: var(--faint); }
.g-head span { font-size: 14px; color: var(--soft); }
.g-head em { font: 500 20px/1 var(--mono); font-style: normal; color: var(--c); }
.g-bar { height: 14px; border-radius: 99px; background: rgba(255, 255, 255, .06); overflow: hidden; }
.g-bar i { display: block; height: 100%; width: var(--x); border-radius: 99px; background: linear-gradient(90deg, color-mix(in srgb, var(--c) 40%, transparent), var(--c)); transition: width 1.2s var(--ease); }
.g-z { display: flex; gap: 3px; }
.g-z .z { padding-top: 6px; border-top: 3px solid rgba(255, 255, 255, .12); font: 500 11px/1.2 var(--body); color: var(--faint); min-width: 0; }
.g-z .z.on { border-color: var(--c); color: var(--ink); font-weight: 700; }
.profile .small { font-size: 13px; color: var(--faint); }
@media (max-width: 700px) { .profile { grid-template-columns: minmax(0, 1fr); } }
/* ===== Roue, version roulette : jante à lumières, secteurs francs, séparateurs, moyeu ===== */
.wheel::after { inset: -22px; border: 0; border-radius: 50%; animation: bulbs 2.4s steps(2) infinite;
  background: radial-gradient(circle, transparent calc(50% - 16px), #0A1C33 calc(50% - 15px), #0A1C33 calc(50% - 1px), transparent 50%),
              repeating-conic-gradient(from 0deg, rgba(255, 214, 107, .95) 0 1.6deg, transparent 1.6deg 12deg);
  -webkit-mask: radial-gradient(circle, transparent calc(50% - 16px), #000 calc(50% - 15px), #000 calc(50% - 1px), transparent 50%);
          mask: radial-gradient(circle, transparent calc(50% - 16px), #000 calc(50% - 15px), #000 calc(50% - 1px), transparent 50%);
  box-shadow: 0 0 0 2px rgba(61, 214, 208, .35), 0 30px 80px -30px rgba(0, 0, 0, .9); }
@keyframes bulbs { 50% { filter: brightness(.55); } }
.w-ring { border: 3px solid rgba(255, 255, 255, .12); }
.w-ring::before { content: ""; position: absolute; inset: 0; border-radius: 50%; pointer-events: none;
  background: repeating-conic-gradient(from calc(var(--step) / -2), rgba(255, 255, 255, .55) 0 .7deg, transparent .7deg var(--step));
  -webkit-mask: radial-gradient(circle, transparent 29%, #000 29.5%); mask: radial-gradient(circle, transparent 29%, #000 29.5%); }
.w-ring::after { inset: 0; border: 0; background: radial-gradient(circle, transparent 28%, rgba(3, 12, 24, .35) 29%, transparent 62%, rgba(3, 12, 24, .45) 100%); }
.wheel::before { top: -30px; margin-left: -16px; border: 16px solid transparent; border-top: 24px solid #FFD66B; filter: drop-shadow(0 4px 8px rgba(0, 0, 0, .6)); z-index: 4; }
.wheel.none::before { opacity: 1; transform: none; border-top-color: #FFD66B; }
.w-in { border-width: 3px; box-shadow: 0 10px 24px -10px rgba(0, 0, 0, .8); }
.w-in span { font-size: clamp(10px, 1.1vw, 13px); letter-spacing: .02em; }
.w-center { inset: 31%; background: radial-gradient(circle at 35% 30%, #12304D, #06182B 70%); border: 3px solid rgba(255, 214, 107, .8); box-shadow: 0 0 0 8px rgba(3, 12, 24, .6), 0 0 40px -8px rgba(255, 214, 107, .5), inset 0 2px 12px rgba(255, 255, 255, .08); }
@media (prefers-reduced-motion: reduce) { .wheel::after { animation: none; } }
/* ===== Boissons rangées par moment ===== */
ul.grid .g-head { grid-column: 1 / -1; display: flex; align-items: center; gap: 16px; margin-top: 18px; padding-bottom: 14px; border-bottom: 1px solid var(--line); }
ul.grid .g-head:first-child { margin-top: 0; }
.g-head img { width: 56px; height: 56px; border-radius: 50%; object-fit: cover; border: 3px solid var(--c); flex: none; }
.g-head b { display: block; font: 800 clamp(22px, 2.4vw, 28px)/1.1 var(--display); letter-spacing: -0.02em; }
.g-head small { font: 500 13px/1.3 var(--mono); color: var(--c); }
.g-head i { flex: 1; height: 2px; margin-left: 12px; border-radius: 2px; background: linear-gradient(90deg, var(--c), transparent); opacity: .6; }
/* ===== Partager / vous ne trouvez pas / bientôt ===== */
.ct-grid { display: grid; grid-template-columns: minmax(0, 1.15fr) minmax(0, .85fr); gap: 18px; align-items: stretch; }
.ct-side { display: grid; gap: 18px; }
.ct-card { position: relative; display: flex; flex-direction: column; gap: 12px; padding: clamp(22px, 3vw, 32px); border-radius: 26px; background: var(--panel); border: 1px solid var(--line); }
.ct-card h2 { font-size: clamp(22px, 2.4vw, 28px); letter-spacing: -0.02em; }
.ct-card > p { color: var(--soft); font-size: 15px; max-width: 52ch; }
.ct-ic { width: 46px; height: 46px; border-radius: 14px; display: grid; place-items: center; background: rgba(61, 214, 208, .12); border: 1px solid rgba(61, 214, 208, .35); color: var(--aqua); font: 800 22px/1 var(--display); }
.ct-ic svg { width: 22px; height: 22px; }
.ct-card label { display: flex; flex-direction: column; gap: 6px; font-size: 13px; font-weight: 600; color: var(--soft); }
.ct-card input, .ct-card textarea, .ct-card select { width: 100%; padding: 12px 14px; border-radius: 14px; border: 1px solid var(--line); background: rgba(3, 12, 24, .6); color: var(--ink); font: 500 15px/1.4 var(--body); resize: vertical; }
.ct-card input:focus, .ct-card textarea:focus, .ct-card select:focus { outline: none; border-color: var(--aqua); box-shadow: 0 0 0 3px rgba(61, 214, 208, .15); }
.ct-row { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
.ct-card .btn { align-self: flex-start; margin-top: 4px; }
.ct-card small { font-size: 12px; color: var(--faint); }
.ct-share { background: radial-gradient(80% 60% at 0% 0%, rgba(61, 214, 208, .12), transparent 70%), var(--panel); border-color: rgba(61, 214, 208, .35); }
.ct-soon { overflow: hidden; border-style: dashed; }
.soon-tag { align-self: flex-start; padding: 6px 12px; border-radius: 999px; background: var(--gold); color: #2B2100; font: 700 11px/1 var(--body); letter-spacing: .08em; text-transform: uppercase; }
.soon-vis { display: flex; align-items: flex-end; gap: 8px; height: 60px; margin-top: 4px; opacity: .55; }
.soon-vis i { flex: 1; height: var(--h); border-radius: 6px 6px 2px 2px; background: linear-gradient(var(--aqua), rgba(61, 214, 208, .15)); animation: soonPulse 2.4s ease-in-out infinite; }
.soon-vis i:nth-child(2) { animation-delay: .2s; } .soon-vis i:nth-child(3) { animation-delay: .4s; } .soon-vis i:nth-child(4) { animation-delay: .6s; } .soon-vis i:nth-child(5) { animation-delay: .8s; }
@keyframes soonPulse { 50% { transform: scaleY(.7); } }
.soon-vis i { transform-origin: bottom; }
@media (max-width: 860px) { .ct-grid { grid-template-columns: minmax(0, 1fr); } .ct-row { grid-template-columns: minmax(0, 1fr); } }
@media (prefers-reduced-motion: reduce) { .soon-vis i { animation: none; } }
/* Dans les groupes, la catégorie est déjà dans l'en-tête */
#grid .rc-tag { display: none; }
#grid .rc-ph { margin-bottom: 10px; }
ul.grid .g-head b { color: var(--ink); text-transform: none; }
.g-head small { text-transform: none; }
/* Cercles toujours ronds (Chrome Android : une photo en portrait étirait le cadre) */
.rc-ph { height: auto; min-height: 0; }
.rc-ph img { position: absolute; inset: 0; width: 100%; height: 100%; }
.w-in img { position: absolute; inset: 0; }
"""
