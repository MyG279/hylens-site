# Données de la stratégie recettes (étape 1) : adresses, filtres, nutrition, FAQ, textes d'interface.

SITE_URL = "https://www.hylensia.fr/"

# Adresse de chaque recette, par langue
SLUGS = {
  "citron-miel": ("citron-miel", "lemon-honey"),
  "orange": ("orange-coupee", "cut-orange"),
  "citron-vert": ("pre-seance-citron-vert", "lime-pre-workout"),
  "coco": ("coco-agrumes", "coconut-citrus"),
  "pasteque": ("rose-tonique", "pink-tonic"),
  "chocolat": ("lait-chocolate", "chocolate-milk"),
  "smoothie": ("smoothie-banane", "banana-smoothie"),
  "concombre": ("green-refresh", "green-refresh"),
  "the-peche": ("the-glace-peche", "peach-iced-tea"),
  "petillante": ("petillante-agrumes-framboise", "sparkling-citrus-raspberry"),
  "carotte": ("carotte-orange", "carrot-orange"),
  "betterave": ("betterave-orange", "beet-orange"),
  "limonade": ("limonade-salee", "salted-lemonade"),
  "hibiscus": ("hibiscus-glace", "iced-hibiscus"),
  "citron-chaud": ("citron-chaud-gingembre", "hot-lemon-ginger"),
}
MOMENT_SLUGS = {"endurance": ("endurance", "endurance"), "intense": ("intense", "intense"), "chaleur": ("chaleur", "heat"),
                "recup": ("recuperation", "recovery"), "quotidien": ("quotidien", "everyday")}
MOMENT_PHOTO = {"endurance": "m-endurance", "intense": "m-intense", "chaleur": "m-chaleur", "recup": "m-recup", "quotidien": "m-quotidien"}

# Filtres : sport, régime, saison, minutes actives, infusion (minutes d'attente)
TAGS = {
  "citron-miel": dict(sport=["run", "bike", "hike"], diet=["nolactose", "nocaffeine"], season="year", prep=5, wait=0),
  "orange": dict(sport=["run", "bike", "hike"], diet=["nosugar", "vegan", "nolactose", "nocaffeine"], season="year", prep=2, wait=0),
  "citron-vert": dict(sport=["gym", "team", "run"], diet=["nosugar", "vegan", "nolactose", "nocaffeine"], season="year", prep=2, wait=0),
  "coco": dict(sport=["run", "team", "gym"], diet=["nosugar", "vegan", "nolactose", "nocaffeine"], season="summer", prep=3, wait=0),
  "pasteque": dict(sport=["run", "bike", "hike"], diet=["nosugar", "vegan", "nolactose", "nocaffeine"], season="summer", prep=5, wait=0),
  "chocolat": dict(sport=["gym", "run", "team"], diet=[], season="year", prep=3, wait=0),
  "smoothie": dict(sport=["gym", "run", "bike"], diet=["nosugar", "nocaffeine"], season="year", prep=5, wait=0),
  "concombre": dict(sport=[], diet=["nosugar", "vegan", "nolactose", "nocaffeine"], season="year", prep=5, wait=15),
  "the-peche": dict(sport=[], diet=["nolactose", "nocaffeine"], season="summer", prep=10, wait=120),
  "petillante": dict(sport=[], diet=["nosugar", "vegan", "nolactose", "nocaffeine"], season="year", prep=3, wait=0),
  "carotte": dict(sport=["run", "bike", "hike"], diet=["nosugar", "vegan", "nolactose", "nocaffeine"], season="year", prep=3, wait=0),
  "betterave": dict(sport=["run", "bike", "team", "gym"], diet=["nosugar", "vegan", "nolactose", "nocaffeine"], season="year", prep=3, wait=0),
  "limonade": dict(sport=["run", "bike", "hike", "team"], diet=["vegan", "nolactose", "nocaffeine"], season="summer", prep=5, wait=0),
  "hibiscus": dict(sport=[], diet=["nosugar", "vegan", "nolactose", "nocaffeine"], season="summer", prep=5, wait=120),
  "citron-chaud": dict(sport=[], diet=["nolactose", "nocaffeine"], season="winter", prep=5, wait=5),
}

# Valeurs pour 100 g ou 100 ml (repères table CIQUAL / USDA) : kcal, glucides, sucres, protéines, sodium mg, potassium mg
NUTRI = {
  "eau": (0, 0, 0, 0, 1, 0), "eau-gazeuse": (0, 0, 0, 0, 2, 0), "sel": (0, 0, 0, 0, 39300, 8),
  "miel": (327, 81, 81, 0.4, 4, 52), "jus-citron": (22, 2.4, 2.4, 0.3, 1, 103), "jus-citron-vert": (25, 1.7, 1.7, 0.4, 2, 117),
  "jus-orange": (44, 9.5, 9, 0.7, 1, 190), "eau-coco": (19, 4, 3.5, 0.7, 40, 200), "pasteque": (30, 7.5, 6.2, 0.6, 1, 112),
  "lait-demi": (46, 4.8, 4.8, 3.3, 44, 160), "cacao": (380, 13, 1, 20, 20, 1500), "banane": (90, 20, 17, 1.1, 1, 360),
  "jus-betterave": (35, 8, 7.5, 1, 65, 290), "jus-carotte": (40, 9.3, 3.9, 0.9, 66, 292), "sucre": (400, 100, 100, 0, 0, 0),
}
# Quantités qui comptent dans la boisson (les fruits et herbes qui infusent seulement ne sont pas comptés)
QTY = {
  "citron-miel": [("eau", 1000), ("miel", 60), ("jus-citron", 40), ("sel", 1.5)],
  "orange": [("jus-orange", 500), ("eau", 500), ("sel", 1.5)],
  "citron-vert": [("eau", 450), ("jus-citron-vert", 15), ("sel", 0.3)],
  "coco": [("eau-coco", 300), ("eau", 200), ("jus-orange", 80), ("jus-citron", 20)],
  "pasteque": [("pasteque", 300), ("eau", 200), ("jus-citron-vert", 15), ("sel", 0.7)],
  "chocolat": [("lait-demi", 300), ("cacao", 6), ("miel", 7)],
  "smoothie": [("lait-demi", 250), ("banane", 120), ("sel", 0.3)],
  "concombre": [("eau", 500)],
  "the-peche": [("eau", 1000), ("miel", 20)],
  "petillante": [("eau-gazeuse", 1000)],
  "carotte": [("jus-carotte", 250), ("jus-orange", 250), ("eau", 500), ("sel", 1)],
  "betterave": [("jus-betterave", 150), ("jus-orange", 150), ("eau", 100)],
  "limonade": [("eau", 1000), ("jus-citron", 80), ("sucre", 30), ("sel", 2)],
  "hibiscus": [("eau", 1000)],
  "citron-chaud": [("eau", 300), ("jus-citron", 20), ("miel", 7)],
}
NO_VOLUME = {"sel", "cacao", "miel", "sucre"}

def nutrition(rid):
    tot = [0.0] * 6; vol = 0.0
    for key, q in QTY[rid]:
        v = NUTRI[key]
        for i in range(6): tot[i] += v[i] * q / 100
        if key not in NO_VOLUME: vol += q
    per = [x * 250 / vol for x in tot]
    return {"vol": vol, "total": tot, "per250": per}

INTRO = {
  "citron-miel": ("La boisson d’effort la plus simple : trois ingrédients du placard pour tenir au-delà d’une heure.", "The simplest sports drink: three pantry ingredients to keep you going past the one-hour mark."),
  "orange": ("Votre jus d’orange du matin, coupé d’eau et salé, devient une vraie boisson isotonique.", "Your morning orange juice, diluted and salted, turns into a real isotonic drink."),
  "citron-vert": ("Un grand verre à boire quelques heures avant la séance, pour arriver bien hydraté.", "A large glass a few hours before your session, so you start well hydrated."),
  "coco": ("Doux et acidulé, à boire après l’effort avec une collation.", "Sweet and tangy, to drink after exercise with a snack."),
  "pasteque": ("Pastèque, citron vert et basilic : un jus rose très frais pour les journées chaudes.", "Watermelon, lime and basil: a very fresh pink juice for hot days."),
  "chocolat": ("Le classique de la récupération, fait maison et moins sucré que les versions du commerce.", "The recovery classic, homemade and less sweet than store-bought versions."),
  "smoothie": ("Un verre complet après la séance : eau, énergie, protéines et potassium.", "A complete glass after training: water, energy, protein and potassium."),
  "concombre": ("L’eau parfumée qui donne envie de boire toute la journée, sans sucre.", "Flavoured water that makes you want to drink all day, with no sugar."),
  "the-peche": ("Le goût du thé glacé, sans caféine et bien moins sucré.", "The taste of iced tea, caffeine-free and far less sweet."),
  "petillante": ("Des bulles et des fruits pour remplacer le soda à table.", "Bubbles and fruit to replace soda at the table."),
  "carotte": ("Deux jus du quotidien coupés d’eau et salés : une boisson d’effort riche en potassium.", "Two everyday juices, diluted and salted: a sports drink rich in potassium."),
  "betterave": ("Le verre à boire avant une séance importante, pour aider les muscles à utiliser l’oxygène.", "The glass to drink before a big session, to help your muscles use oxygen."),
  "limonade": ("La limonade de grand-mère, moins sucrée et salée, pour les journées de forte chaleur.", "Old-fashioned lemonade, less sweet and salted, for very hot days."),
  "hibiscus": ("Une infusion rouge, acidulée et glacée, sans sucre ni caféine.", "A red, tangy, iced infusion with no sugar or caffeine."),
  "citron-chaud": ("La boisson chaude qui aide à continuer de boire quand il fait froid.", "The hot drink that keeps you drinking when it’s cold."),
}

MOMENTS = {
 "fr": {
  "endurance": ("Boissons d’endurance", "Course, vélo, rando : au-delà d’une heure, l’eau seule ne suffit plus. Un peu de sucre donne de l’énergie, un peu de sel aide l’eau à passer dans le corps et compense la sueur. Visez 400 à 800 ml par heure."),
  "intense": ("Boissons pour séance intense", "Muscu, fractionné, sport collectif : sur moins d’une heure, vos réserves suffisent. L’important est d’arriver bien hydraté et de boire régulièrement pendant la séance."),
  "chaleur": ("Boissons pour la chaleur", "Quand il fait chaud ou que vous transpirez beaucoup, vous perdez surtout du sel. Boire uniquement de l’eau en grande quantité peut diluer le sodium du corps : on sale un peu plus et on boit frais."),
  "recup": ("Boissons de récupération", "Après l’effort, on reboit environ 1,5 fois le poids perdu, sur 2 à 4 heures. Une boisson qui apporte protéines, sucre et sel est mieux retenue que l’eau seule."),
  "quotidien": ("Boissons du quotidien", "Repère courant : environ 2 L par jour pour une femme et 2,5 L pour un homme, dont près d’un cinquième vient de l’assiette. Le but : rendre l’eau plus agréable pour en boire sans y penser."),
 },
 "en": {
  "endurance": ("Endurance drinks", "Running, cycling, hiking: past one hour, water alone is no longer enough. A little sugar gives energy, a little salt helps water get into your body and replaces sweat. Aim for 400 to 800 ml an hour."),
  "intense": ("Drinks for intense sessions", "Weights, intervals, team sports: under an hour, your reserves are enough. What matters is starting well hydrated and drinking regularly during the session."),
  "chaleur": ("Drinks for hot weather", "When it’s hot or you sweat a lot, you mostly lose salt. Drinking large amounts of plain water can dilute your body’s sodium: add a bit more salt and drink it cool."),
  "recup": ("Recovery drinks", "After exercise, drink back about 1.5 times the weight you lost, over 2 to 4 hours. A drink with protein, sugar and salt is retained better than water alone."),
  "quotidien": ("Everyday drinks", "A common benchmark: about 2 L a day for women and 2.5 L for men, with roughly a fifth coming from food. The goal: make water nicer so you drink it without thinking."),
 },
}

FAQ = {
 "fr": [
  ("Le café déshydrate-t-il ?", "Pas aux doses habituelles. Jusqu’à 3 à 4 tasses par jour, le café hydrate presque autant que l’eau chez les personnes qui en boivent régulièrement. Au-delà, l’effet de la caféine sur les urines devient plus net."),
  ("Faut-il des électrolytes au quotidien ?", "En général, non : l’eau et une alimentation variée suffisent. Ils deviennent utiles pour un effort de plus d’une heure, par forte chaleur ou quand vous transpirez beaucoup."),
  ("Combien boire pendant une séance ?", "Repère courant : 400 à 800 ml par heure, par petites prises, selon votre soif, la chaleur et votre transpiration. L’objectif est de ne pas perdre plus de 2 % de votre poids, sans boire plus que ce que vous perdez."),
  ("Les boissons sucrées hydratent-elles ?", "Oui, elles apportent de l’eau. Mais trop sucrées, comme les sodas ou les jus purs, elles passent moins vite et apportent beaucoup de calories. Pour l’effort, visez 4 à 8 % de sucre ; au quotidien, préférez l’eau ou les eaux parfumées sans sucre."),
  ("Comment savoir si je suis bien hydraté ?", "Le repère le plus simple : une urine jaune pâle. Une urine foncée, la soif, la fatigue ou un mal de tête sont des signes qu’il faut boire. Après le sport, la pesée avant et après indique ce que vous avez perdu."),
 ],
 "en": [
  ("Does coffee dehydrate you?", "Not at usual amounts. Up to 3 to 4 cups a day, coffee hydrates almost as well as water for regular drinkers. Beyond that, caffeine’s effect on urine becomes clearer."),
  ("Do I need electrolytes every day?", "Usually not: water and a varied diet are enough. They become useful for exercise over an hour, in strong heat, or when you sweat a lot."),
  ("How much should I drink during a session?", "A common benchmark: 400 to 800 ml an hour, in small sips, depending on thirst, heat and how much you sweat. The aim is to lose no more than 2 % of your body weight, without drinking more than you lose."),
  ("Do sugary drinks hydrate?", "Yes, they provide water. But very sweet drinks like soda or straight juice are absorbed more slowly and bring a lot of calories. For exercise, aim for 4 to 8 % sugar; day to day, prefer water or sugar-free flavoured water."),
  ("How do I know I’m well hydrated?", "The simplest check: pale yellow urine. Dark urine, thirst, tiredness or a headache are signs you should drink. After exercise, weighing yourself before and after shows what you lost."),
 ],
}

UI = {
 "fr": {
  "filter": "Filtrer", "sort": "Trier", "results": "{n} recette|{n} recettes", "clear": "Effacer les filtres", "done": "Voir les recettes",
  "empty": "Aucune recette ne correspond à ces filtres.", "by_moment": "Par moment",
  "fam": {"moment": "Moment", "sport": "Sport", "time": "Temps de préparation", "diet": "Régime", "season": "Saison"},
  "sport": {"run": "Course", "bike": "Vélo", "gym": "Muscu", "team": "Sports co", "hike": "Rando"},
  "time": {"quick": "5 min ou moins", "mid": "6 à 15 min", "infusion": "Avec infusion"},
  "diet": {"nosugar": "Sans sucre ajouté", "vegan": "Vegan", "nolactose": "Sans lactose", "nocaffeine": "Sans caféine"},
  "season": {"summer": "Été et canicule", "winter": "Hiver", "year": "Toute l’année"},
  "sorts": {"reco": "Recommandées", "fast": "Les plus rapides", "sugar": "Les moins sucrées", "sodium": "Les plus riches en sodium"},
  "recipes": "Recettes", "copy": "Copier les ingrédients", "copied": "Liste des ingrédients copiée.", "share": "Partager", "link": "Lien copié.", "print": "Imprimer",
  "nutri": "Nutrition", "per250": "Pour 250 ml", "whole": "Recette entière (≈ {v} ml)",
  "rows": ["Énergie", "Glucides", "dont sucres", "Protéines", "Sodium", "Potassium"],
  "nutri_note": "Valeurs estimées d’après les tables de composition (CIQUAL). Les fruits et herbes qui infusent seulement ne sont pas comptés.",
  "with": "Avec Hylens", "with_text": "Notez ce verre dans Hylens et suivez votre hydratation au fil de la journée, avec vos repas et vos séances.",
  "related": "Pour le même moment", "others": "Les autres moments", "see_all": "Toutes les recettes", "total": "Temps total",
  "faq_eyebrow": "Questions fréquentes", "faq_title": "Vos questions sur l’hydratation.",
  "title_recipe": "{name} : boisson maison pour le sport | Hylens IA", "title_moment": "{t} : recettes maison et hydratation | Hylens IA",
  "infusion": "dont {n} d’infusion", "moment_count": "{n} recette|{n} recettes",
 },
 "en": {
  "filter": "Filter", "sort": "Sort", "results": "{n} recipe|{n} recipes", "clear": "Clear filters", "done": "Show recipes",
  "empty": "No recipe matches these filters.", "by_moment": "By moment",
  "fam": {"moment": "Moment", "sport": "Sport", "time": "Prep time", "diet": "Diet", "season": "Season"},
  "sport": {"run": "Running", "bike": "Cycling", "gym": "Gym", "team": "Team sports", "hike": "Hiking"},
  "time": {"quick": "5 min or less", "mid": "6 to 15 min", "infusion": "With infusion"},
  "diet": {"nosugar": "No added sugar", "vegan": "Vegan", "nolactose": "Lactose-free", "nocaffeine": "Caffeine-free"},
  "season": {"summer": "Summer and heatwaves", "winter": "Winter", "year": "All year"},
  "sorts": {"reco": "Recommended", "fast": "Quickest", "sugar": "Least sugar", "sodium": "Most sodium"},
  "recipes": "Recipes", "copy": "Copy ingredients", "copied": "Ingredient list copied.", "share": "Share", "link": "Link copied.", "print": "Print",
  "nutri": "Nutrition", "per250": "Per 250 ml", "whole": "Whole recipe (≈ {v} ml)",
  "rows": ["Energy", "Carbs", "of which sugars", "Protein", "Sodium", "Potassium"],
  "nutri_note": "Estimated from food composition tables (CIQUAL). Fruit and herbs that only infuse are not counted.",
  "with": "With Hylens", "with_text": "Log this glass in Hylens and follow your hydration through the day, alongside your meals and workouts.",
  "related": "For the same moment", "others": "Other moments", "see_all": "All recipes", "total": "Total time",
  "faq_eyebrow": "FAQ", "faq_title": "Your hydration questions.",
  "title_recipe": "{name}: homemade sports drink | Hylens IA", "title_moment": "{t}: homemade recipes and hydration | Hylens IA",
  "infusion": "incl. {n} infusion", "moment_count": "{n} recipe|{n} recipes",
 },
}

# ---- « Le petit plus » de chaque recette (variante ou astuce)
TIPS = {
  "citron-miel": ("Remplacez le miel par du sirop d’érable pour une version vegan, même dose.", "Swap the honey for maple syrup for a vegan version, same amount."),
  "orange": ("Essayez avec du jus de pomme ou de raisin : le principe reste le même, moitié jus, moitié eau.", "Try it with apple or grape juice: same rule, half juice, half water."),
  "citron-vert": ("Ajoutez quelques rondelles de concombre pour plus de fraîcheur, sans rien changer au reste.", "Add a few cucumber slices for extra freshness, nothing else changes."),
  "coco": ("Passez-le au mixeur avec quelques glaçons pour une texture de granité.", "Blend it with a few ice cubes for a slushy texture."),
  "pasteque": ("Congelez des cubes de pastèque et utilisez-les à la place des glaçons.", "Freeze watermelon cubes and use them instead of ice."),
  "chocolat": ("Une pincée de cannelle ou un peu de café soluble pour varier le goût.", "A pinch of cinnamon or a little instant coffee for a different flavour."),
  "smoothie": ("Ajoutez une cuillère de flocons d’avoine pour un verre plus rassasiant.", "Add a spoonful of oats for a more filling glass."),
  "concombre": ("Variez avec du gingembre ou quelques baies pour plus de goût.", "Vary it with ginger or a few berries for more flavour."),
  "the-peche": ("Hors saison, une poignée de pêches surgelées fait très bien l’affaire.", "Out of season, a handful of frozen peaches works just as well."),
  "petillante": ("Préparez la carafe d’eau plate le matin et ajoutez les bulles au moment de servir.", "Prepare the fruit in still water in the morning and add the bubbles just before serving."),
  "betterave": ("Un trait de jus de citron atténue le goût de terre de la betterave.", "A dash of lemon juice softens the earthy taste of the beet."),
  "limonade": ("Remplacez la moitié de l’eau par de l’eau gazeuse pour une limonade pétillante.", "Replace half the water with sparkling water for a fizzy lemonade."),
  "hibiscus": ("Servie chaude, elle devient une infusion d’hiver tout aussi agréable.", "Served hot, it becomes an equally pleasant winter infusion."),
  "citron-chaud": ("Une branche de thym ou de romarin apporte une note herbacée.", "A sprig of thyme or rosemary adds an herbal note."),
  "carotte": ("Une pointe de gingembre râpé réveille le mélange.", "A little grated ginger livens up the mix."),
}
