# Styles communs des pages recettes (identité Hylens, structure de la maquette Figma).
BASE_CSS = """
:root {
  --deep: #030C18; --night: #06182B; --panel: #0A1C33; --panel-2: #0E2540; --glass: rgba(9, 25, 45, 0.6); --line: rgba(150, 205, 235, 0.17);
  --ink: #EFF7FC; --soft: #BCD0E0; --faint: #8DA6BB; --aqua: #3DD6D0; --violet: #B9A4FF; --gold: #FFD66B; --coral: #FF8A7D; --on-accent: #04302F;
  --display: "Manrope", "Segoe UI", system-ui, sans-serif; --body: "Figtree", "Segoe UI", system-ui, sans-serif; --mono: "DM Mono", ui-monospace, Menlo, monospace;
  --ease: cubic-bezier(0.22, 1, 0.36, 1); --pad: clamp(16px, 4.4vw, 64px); color-scheme: dark;
}
* { box-sizing: border-box; }
[hidden] { display: none !important; }
html { background: var(--deep); scroll-behavior: smooth; scroll-padding-top: 90px; }
@media (prefers-reduced-motion: reduce) { html { scroll-behavior: auto; } }
body { margin: 0; color: var(--ink); background: var(--deep); font: 400 17px/1.6 var(--body); -webkit-font-smoothing: antialiased; overflow-x: hidden; }
h1, h2, h3 { font-family: var(--display); font-weight: 800; letter-spacing: -0.035em; margin: 0; text-wrap: balance; }
p { margin: 0; } ul, ol { margin: 0; padding: 0; list-style: none; }
a { color: var(--aqua); }
button { font: inherit; color: inherit; }
a:focus-visible, button:focus-visible { outline: 2px solid var(--aqua); outline-offset: 3px; border-radius: 10px; }
.wrap { max-width: 1440px; margin: 0 auto; padding-inline: var(--pad); }
.eyebrow { display: block; font: 600 13px/1.3 var(--body); letter-spacing: .1em; text-transform: uppercase; color: var(--aqua); }
.btn { display: inline-flex; align-items: center; justify-content: center; gap: 10px; min-height: 52px; padding: 0 24px; border-radius: 999px; border: 0; background: var(--aqua); color: var(--on-accent); font: 700 15px/1 var(--body); text-decoration: none; cursor: pointer; transition: transform .25s var(--ease), box-shadow .25s var(--ease); }
.btn:hover { transform: translateY(-2px); box-shadow: 0 14px 34px -12px rgba(61, 214, 208, .7); }
.btn svg { width: 18px; height: 18px; flex: none; }
.btn.small { min-height: 44px; padding: 0 20px; font-size: 14px; }

/* Navigation */
.top { position: sticky; top: 0; z-index: 20; background: rgba(3, 12, 24, .84); backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px); border-bottom: 1px solid var(--line); }
.top .wrap { display: flex; align-items: center; justify-content: space-between; gap: 18px; min-height: 76px; }
.brand { display: inline-flex; align-items: center; gap: 10px; color: var(--ink); text-decoration: none; font: 800 22px/1 var(--display); letter-spacing: -0.03em; }
.brand img { width: 34px; height: 34px; border-radius: 9px; }
.menu { display: flex; gap: clamp(16px, 2.6vw, 38px); }
.menu a { color: var(--soft); text-decoration: none; font: 500 15px/1 var(--body); }
.menu a:hover { color: var(--ink); }
.top-r { display: flex; align-items: center; gap: 10px; }
/* Barre « Télécharger » fixe sur mobile */
.mcta { display: none; }
@media (max-width: 760px) {
  .mcta { position: fixed; left: 12px; right: 12px; bottom: calc(12px + env(safe-area-inset-bottom)); z-index: 30; display: flex; align-items: center; gap: 12px; padding: 10px 10px 10px 12px; border-radius: 20px; background: rgba(6, 24, 43, .92); border: 1px solid rgba(61, 214, 208, .45); box-shadow: 0 18px 40px -12px rgba(0, 0, 0, .8), 0 0 30px -10px rgba(61, 214, 208, .5); backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px); transform: translateY(140%); opacity: 0; transition: transform .45s var(--ease), opacity .45s; pointer-events: none; }
  .mcta.on { transform: none; opacity: 1; pointer-events: auto; }
  .mcta img { width: 40px; height: 40px; border-radius: 11px; flex: none; }
  .mcta-t { display: flex; flex-direction: column; gap: 2px; min-width: 0; margin-right: auto; }
  .mcta-t b { font: 800 15px/1.1 var(--display); }
  .mcta-t small { font-size: 12px; color: var(--soft); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  .mcta .btn { flex: none; min-height: 42px; padding: 0 16px; }
}
@media (max-width: 760px) and (prefers-reduced-motion: reduce) { .mcta { transition: none; } }
.top-cta { min-height: 40px; padding: 0 18px; font-size: 14px; }
/* Navigation des pages Recettes / Hydratation, comme l'accueil */
.snav { display: flex; gap: clamp(18px, 2.6vw, 34px); margin-left: auto; margin-right: clamp(10px, 2vw, 24px); }
.snav a { position: relative; padding: 8px 0; color: var(--soft); text-decoration: none; font: 600 15px/1 var(--body); transition: color .2s; }
.snav a:hover { color: var(--ink); }
.snav a[aria-current] { color: var(--ink); }
.snav a[aria-current]::after { content: ""; position: absolute; left: 0; right: 0; bottom: -2px; height: 2px; border-radius: 2px; background: var(--aqua); }
.lang { display: inline-grid; place-items: center; width: 42px; height: 42px; padding: 0 !important; border-radius: 50%; border: 1px solid var(--line); }
@media (max-width: 640px) {
  .top .wrap { gap: 10px; }
  .top .brand { font-size: 0; gap: 0; }
  .snav { margin: 0 auto; gap: 18px; }
  .snav a { font-size: 14px; }
  .lang { width: 36px; height: 36px; font-size: 13px; }
}
@media (max-width: 640px) { .top-cta { display: none; } }
.lang { padding: 8px; color: var(--soft); text-decoration: none; font: 600 14px/1 var(--body); }
@media (max-width: 1000px) { .menu { display: none; } }
@media (max-width: 520px) { .top .btn { padding: 0 14px; } .top .btn span { display: none; } }

/* Accueil */
.hero { position: relative; padding-block: clamp(28px, 4vw, 40px) clamp(36px, 5vw, 56px); background: radial-gradient(70% 90% at 80% 10%, rgba(13, 53, 80, .9), transparent 70%); }
.hero .wrap { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: clamp(28px, 4vw, 60px); align-items: center; }
.hero-copy { display: flex; flex-direction: column; align-items: flex-start; gap: 22px; }
.hero h1 { font-size: clamp(54px, 7.4vw, 104px); line-height: 1.02; letter-spacing: -0.055em; }
.hero h1 span { display: block; }
.hero h1 span:nth-child(2) { color: var(--aqua); }
.hero-copy > p { max-width: 36ch; font-size: clamp(17px, 1.5vw, 20px); color: var(--soft); }
.hero-note { font-size: 14px !important; color: var(--faint) !important; }
.hero-media { position: relative; aspect-ratio: 636 / 616; border-radius: 28px; overflow: hidden; border: 1px solid rgba(150, 205, 235, .28); box-shadow: 0 0 80px -20px rgba(61, 214, 208, .45), 0 40px 80px -40px #000; }
.hero-media img { width: 100%; height: 100%; object-fit: cover; display: block; }
.hero-media::after { content: ""; position: absolute; inset: 0; background: linear-gradient(transparent 55%, rgba(3, 12, 24, .55)); pointer-events: none; }
.mix { position: absolute; z-index: 1; left: 24px; right: 24px; bottom: 24px; display: flex; align-items: center; justify-content: space-between; gap: 12px; padding: 14px 18px; border-radius: 16px; background: rgba(6, 24, 43, .86); border: 1px solid var(--line); backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px); color: var(--ink); text-decoration: none; transition: border-color .25s; }
.mix:hover { border-color: var(--aqua); }
.mix small { display: block; font: 600 11px/1.2 var(--body); letter-spacing: .1em; text-transform: uppercase; color: var(--aqua); }
.mix b { font: 600 17px/1.3 var(--body); }
.mix svg { width: 24px; height: 24px; flex: none; color: var(--aqua); }
.badge-round { position: absolute; z-index: 1; top: 24px; right: 24px; width: 124px; height: 124px; border-radius: 50%; display: grid; place-content: center; text-align: center; background: var(--aqua); color: var(--on-accent); font: 800 20px/1.12 var(--display); letter-spacing: -0.02em; box-shadow: 0 10px 40px -8px rgba(61, 214, 208, .8); transform: rotate(-8deg); }
@media (max-width: 900px) {
  .hero .wrap { grid-template-columns: minmax(0, 1fr); }
  .hero-media { aspect-ratio: 4 / 3.4; }
  .badge-round { width: 96px; height: 96px; font-size: 16px; top: 16px; right: 16px; }
  .mix { left: 14px; right: 14px; bottom: 14px; }
}

/* Manifeste */
.band { background: var(--aqua); color: var(--on-accent); }
.manifesto { display: flex; flex-wrap: wrap; align-items: center; gap: 10px 28px; min-height: 76px; padding-block: 20px; font: 700 16px/1.3 var(--body); letter-spacing: .04em; text-transform: uppercase; }
.manifesto i { width: 7px; height: 7px; border-radius: 50%; background: var(--on-accent); opacity: .45; }

/* Sections */
.sec { padding-block: clamp(56px, 7vw, 96px); }
.sec-head { display: flex; flex-direction: column; gap: 12px; margin-bottom: 28px; }
.sec-head h2 { font-size: clamp(34px, 4vw, 50px); line-height: 1.05; }
.sec-head p { color: var(--soft); font-size: 18px; max-width: 60ch; }

/* Recettes */
.filters { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 30px; }
.filters button { display: inline-flex; align-items: center; gap: 8px; min-height: 40px; padding: 0 18px; border-radius: 999px; border: 1px solid var(--line); background: rgba(255, 255, 255, .05); color: var(--soft); font: 600 14px/1 var(--body); cursor: pointer; transition: background .2s, color .2s, border-color .2s; }
.filters button i { width: 8px; height: 8px; border-radius: 50%; background: var(--c, var(--aqua)); }
.filters button small { font: 500 12px/1 var(--mono); opacity: .7; }
.filters button:hover { color: var(--ink); }
.filters button[aria-pressed="true"] { background: var(--c, var(--aqua)); border-color: var(--c, var(--aqua)); color: var(--on-accent); }
.filters button[aria-pressed="true"] i { background: var(--on-accent); }
.grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 22px; }
@media (max-width: 1080px) { .grid { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
@media (max-width: 640px) { .grid { grid-template-columns: minmax(0, 1fr); } }
.card { height: 100%; display: flex; flex-direction: column; border-radius: 22px; overflow: hidden; background: var(--panel); border: 1px solid var(--line); cursor: pointer; transition: transform .3s var(--ease), border-color .3s, box-shadow .3s; animation: in .4s var(--ease) both; }
.card:hover { transform: translateY(-4px); border-color: var(--c); box-shadow: 0 30px 60px -36px #000; }
@keyframes in { from { opacity: 0; transform: translateY(10px); } }
.ph { aspect-ratio: 422 / 208; overflow: hidden; background: var(--panel-2); }
.ph img { width: 100%; height: 100%; object-fit: cover; display: block; transition: transform .6s var(--ease); }
.card:hover .ph img { transform: scale(1.04); }
.cb { display: flex; flex-direction: column; gap: 8px; padding: 22px 24px 20px; flex: 1; }
.tag { font: 600 11px/1.3 var(--body); letter-spacing: .1em; text-transform: uppercase; color: var(--c); }
.cb h3 { font-size: 26px; line-height: 1.12; letter-spacing: -0.03em; }
.meta { font: 400 13px/1.3 var(--mono); color: var(--faint); }
.ing-line { margin-top: 6px; font: 500 15px/1.45 var(--body); color: var(--ink); display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
.how { font-size: 14px; line-height: 1.5; color: var(--soft); display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
.cf { margin-top: auto; padding-top: 14px; border-top: 1px solid var(--line); display: flex; align-items: center; justify-content: space-between; gap: 10px; }
.cf .hl1 { font: 500 13px/1 var(--mono); color: var(--soft); }
.cf .hl1 b { color: var(--c); font-weight: 500; }
.open { display: inline-flex; align-items: center; gap: 6px; padding: 6px 0; border: 0; background: none; color: var(--c); font: 600 14px/1 var(--body); cursor: pointer; }
.open svg { width: 16px; height: 16px; }

/* Électrolytes */
.ele { background: linear-gradient(180deg, var(--night), var(--panel)); border-block: 1px solid var(--line); }
.ele .wrap { display: grid; grid-template-columns: minmax(0, .9fr) minmax(0, 1.6fr); gap: clamp(28px, 4vw, 48px); align-items: start; }
.ele-copy { display: flex; flex-direction: column; gap: 18px; }
.ele-copy h2 { font-size: clamp(36px, 4.2vw, 52px); line-height: 1.05; }
.ele-copy h2 span { display: block; }
.ele-copy p { color: var(--soft); font-size: 18px; max-width: 38ch; }
.ele-copy p.small { font-size: 15px; color: var(--faint); }
.minerals { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; }
.mineral { display: flex; flex-direction: column; gap: 8px; padding: 24px 22px; border-radius: 20px; background: var(--glass); border: 1px solid var(--line); }
.mineral .sym { font: 800 64px/1 var(--display); letter-spacing: -0.04em; color: var(--c); }
.mineral h3 { margin-top: 10px; font-size: 24px; letter-spacing: -0.02em; }
.mineral p { font-size: 14px; line-height: 1.5; color: var(--soft); }
.mineral hr { width: 100%; margin: 14px 0 6px; border: 0; border-top: 1px solid var(--line); }
.mineral small { font: 600 11px/1.2 var(--body); letter-spacing: .1em; text-transform: uppercase; color: var(--c); }
.mineral .use { color: var(--ink); font-size: 15px; }
@media (max-width: 1000px) { .ele .wrap { grid-template-columns: minmax(0, 1fr); } }
@media (max-width: 640px) { .minerals { grid-template-columns: minmax(0, 1fr); } .mineral .sym { font-size: 52px; } }

/* Sport */
.sport .wrap { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.15fr); gap: clamp(28px, 5vw, 80px); align-items: center; }
.sport-ph { aspect-ratio: 566 / 422; border-radius: 24px; overflow: hidden; border: 1px solid var(--line); }
.sport-ph img { width: 100%; height: 100%; object-fit: cover; display: block; }
.sport-copy { display: flex; flex-direction: column; gap: 14px; }
.sport-copy h2 { font-size: clamp(36px, 4vw, 50px); line-height: 1.05; margin-bottom: 14px; }
.sport-copy h2 span { display: block; }
.steps { display: flex; flex-direction: column; }
.steps li { display: grid; grid-template-columns: 44px 110px minmax(0, 1fr); gap: 12px; align-items: baseline; padding-block: 18px; border-top: 1px solid var(--line); }
.steps li:last-child { border-bottom: 1px solid var(--line); }
.steps em { font: 500 13px/1 var(--mono); font-style: normal; color: var(--faint); }
.steps b { font: 700 19px/1.2 var(--display); letter-spacing: -0.02em; }
.steps span { color: var(--soft); font-size: 15px; line-height: 1.5; }
.sport-note { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 10px 20px; margin-top: 8px; font-size: 14px; color: var(--soft); }
.sport-note strong { color: var(--gold); font-weight: 600; text-transform: uppercase; letter-spacing: .06em; font-size: 12px; margin-right: 6px; }
.sport-note a { font-weight: 600; text-decoration: none; display: inline-flex; align-items: center; gap: 6px; }
.sport-note a svg { width: 16px; height: 16px; }
@media (max-width: 900px) { .sport .wrap { grid-template-columns: minmax(0, 1fr); } }
@media (max-width: 520px) { .steps li { grid-template-columns: 34px minmax(0, 1fr); } .steps span { grid-column: 2; } }

/* Rituel */
.ritual { background: var(--night); border-top: 1px solid var(--line); }
.rituals { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: clamp(20px, 3vw, 36px); }
.rituals li { display: flex; flex-direction: column; gap: 10px; padding-top: 18px; border-top: 2px solid var(--aqua); }
.rituals small { font: 500 12px/1.2 var(--mono); letter-spacing: .06em; text-transform: uppercase; color: var(--faint); }
.rituals h3 { font-size: 24px; letter-spacing: -0.02em; }
.rituals p { color: var(--soft); font-size: 15px; line-height: 1.55; }
@media (max-width: 820px) { .rituals { grid-template-columns: minmax(0, 1fr); } }

/* Invitation */
.invite .wrap { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 24px 40px; padding-block: clamp(44px, 5vw, 60px); }
.invite .eyebrow { color: var(--on-accent); opacity: .75; margin-bottom: 12px; }
.invite h2 { font-size: clamp(32px, 3.8vw, 48px); line-height: 1.08; color: var(--on-accent); }
.invite h2 span { display: block; }
.invite-cta { display: flex; flex-wrap: wrap; gap: 12px; }
.invite .btn { background: var(--on-accent); color: var(--ink); }
.invite .btn:hover { box-shadow: 0 14px 34px -14px rgba(4, 48, 47, .8); }
.invite .btn.ghost { background: transparent; color: var(--on-accent); border: 1.5px solid rgba(4, 48, 47, .45); }

/* Pied de page */
footer { padding-block: 34px 40px; }
.f-top { display: flex; flex-wrap: wrap; align-items: flex-start; justify-content: space-between; gap: 20px; padding-bottom: 22px; border-bottom: 1px solid var(--line); }
.f-top p { margin-top: 10px; color: var(--faint); font-size: 14px; }
.f-links { display: flex; flex-wrap: wrap; gap: 14px 32px; }
.f-links a { color: var(--soft); text-decoration: none; font: 500 14px/1 var(--body); }
.f-links a:hover { color: var(--ink); }
.f-bot { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 8px 24px; padding-top: 18px; font-size: 12px; line-height: 1.5; color: var(--faint); }
.f-bot p:last-child { max-width: 74ch; }

@media (prefers-reduced-motion: reduce) { .card { animation: none; } .card, .ph img, .btn { transition: none; } }
"""
