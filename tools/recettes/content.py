# Textes des trois pages de la deuxième partie du site : Recettes, Hydratation, Sport.
# Repères : EFSA (apports en eau), ACSM (hydratation à l'effort), ISSN (glucides à l'effort).

REC = {
 "fr": {
  "title": "Recettes de boissons pour le sport et l’hydratation | Hylens IA",
  "desc": "15 boissons maison pour bien s’hydrater au sport : endurance, séance intense, chaleur, récupération et quotidien, avec leur nutrition et leurs électrolytes.",
  "eyebrow": "Recettes Hylens", "h1": ["La bonne boisson,", "au bon moment."],
  "lede": "Quinze boissons maison pour l’effort, la chaleur, la récupération et tous les jours. Choisissez votre moment sur la roue.",
  "sort_by": "Trier par moment", "all": "Toutes", "hint": "Touchez un moment pour trier, touchez le centre pour tout revoir.",
  "guide_eyebrow": "Quelle boisson, quand", "guide_title": "Chaque situation a sa boisson.",
  "guide_text": "Pour chaque moment, le type de boisson adapté, sa composition idéale et ce qu’il vaut mieux éviter.",
  "wheel_eyebrow": "La roue des moments", "wheel_title": "Chaque situation a sa boisson.",
  "wheel_text": "Faites tourner la roue : pour chaque moment, le type de boisson adapté, sa composition idéale et les recettes qui y répondent.",
  "prev": "Moment précédent", "next": "Moment suivant", "pause": "Arrêter la rotation", "play": "Relancer la rotation",
  "k_type": "Type de boisson", "k_carbs": "Glucides", "k_na": "Sodium", "k_qty": "Quantité",
  "avoid": "À éviter", "matching": "Les recettes de ce moment", "show": "Afficher dans la liste",
  "ton_eyebrow": "Classement scientifique", "ton_title": "Hypo, iso, hyper : où se place chaque boisson.",
  "ton_text": "La tonicité compare la concentration d’une boisson à celle du sang. Plus elle est proche, plus l’eau passe vite. Repère pratique : la part de glucides.",
  "ton": [("Hypotonique", "moins de 4 % de glucides", "Passe le plus vite. Quotidien et séances courtes."),
          ("Isotonique", "4 à 8 % de glucides", "Eau et énergie à la fois. Efforts de plus d’une heure."),
          ("Hypertonique", "plus de 8 % de glucides", "Recharge les réserves. Après l’effort, avec un repas.")],
  "ton_carbs": "glucides", "ton_na": "sodium",
  "ton_note": "Classement indicatif d’après les glucides calculés pour chaque recette (tables CIQUAL). La tonicité exacte dépend aussi des sels dissous.",
  "list_eyebrow": "Toutes les recettes", "list_title": "Filtrez, triez, préparez.",
 },
 "en": {
  "title": "Drink recipes for sport and hydration | Hylens IA",
  "desc": "15 homemade drinks to stay hydrated for sport: endurance, intense sessions, heat, recovery and every day, with their nutrition and electrolytes.",
  "eyebrow": "Hylens recipes", "h1": ["The right drink,", "at the right time."],
  "lede": "Fifteen homemade drinks for exercise, heat, recovery and every day. Pick your moment on the wheel.",
  "sort_by": "Sort by moment", "all": "All", "hint": "Tap a moment to sort, tap the centre to see everything again.",
  "guide_eyebrow": "Which drink, when", "guide_title": "Every situation has its drink.",
  "guide_text": "For each moment, the right type of drink, its ideal make-up and what to avoid.",
  "wheel_eyebrow": "The moment wheel", "wheel_title": "Every situation has its drink.",
  "wheel_text": "Spin the wheel: for each moment, the right type of drink, its ideal make-up and the recipes that fit.",
  "prev": "Previous moment", "next": "Next moment", "pause": "Stop rotating", "play": "Start rotating",
  "k_type": "Drink type", "k_carbs": "Carbs", "k_na": "Sodium", "k_qty": "Amount",
  "avoid": "Avoid", "matching": "Recipes for this moment", "show": "Show in the list",
  "ton_eyebrow": "Scientific ranking", "ton_title": "Hypo, iso, hyper: where each drink sits.",
  "ton_text": "Tonicity compares a drink’s concentration with your blood’s. The closer it is, the faster water gets in. A practical guide: the share of carbs.",
  "ton": [("Hypotonic", "under 4 % carbs", "Absorbed fastest. Every day and short sessions."),
          ("Isotonic", "4 to 8 % carbs", "Water and energy together. Exercise over an hour."),
          ("Hypertonic", "over 8 % carbs", "Refills your reserves. After exercise, with a meal.")],
  "ton_carbs": "carbs", "ton_na": "sodium",
  "ton_note": "Indicative ranking based on the carbs calculated for each recipe (CIQUAL tables). Exact tonicity also depends on dissolved salts.",
  "list_eyebrow": "All recipes", "list_title": "Filter, sort, make.",
 },
}

PROFILE = {
 "fr": {"title": "Profil de la boisson", "carbs": "Glucides", "na": "Sodium", "ton": ["Hypotonique", "Isotonique", "Hypertonique"],
        "na_z": ["Quotidien", "Modéré", "Effort et chaleur"], "per_l": "par litre",
        "note": "Hypotonique : moins de 4 % de glucides. Isotonique : 4 à 8 %. Hypertonique : plus de 8 %."},
 "en": {"title": "Drink profile", "carbs": "Carbs", "na": "Sodium", "ton": ["Hypotonic", "Isotonic", "Hypertonic"],
        "na_z": ["Everyday", "Moderate", "Exercise and heat"], "per_l": "per litre",
        "note": "Hypotonic: under 4 % carbs. Isotonic: 4 to 8 %. Hypertonic: over 8 %."},
}

# ---- Bandeau d'installation, en bas de chaque page
INSTALL = {
 "fr": {"eyebrow": "L’app Hylens", "title": ["Chaque verre compte.", "Hylens les compte pour vous."],
        "text": "Notez vos boissons et vos séances : Hylens vous rappelle de boire et vous dit quoi préparer.",
        "btn": "Rejoindre la bêta gratuite", "note": "Android maintenant · iPhone bientôt"},
 "en": {"eyebrow": "The Hylens app", "title": ["Every glass counts.", "Hylens counts them for you."],
        "text": "Log your drinks and workouts: Hylens reminds you to drink and tells you what to make.",
        "btn": "Join the free beta", "note": "Android now · iPhone soon"},
}

# ---- Page Recettes : la roue en haut, la sélection en dessous
REC2 = {
 "fr": {"h1": ["Tournez la roue,", "trouvez votre boisson."],
        "lede": "15 boissons maison pour l’effort, la chaleur, la récupération et tous les jours.",
        "hint": "Survolez la roue, puis cliquez sur votre moment.", "hint_touch": "Touchez un moment sur la roue.", "choose": "Votre moment ?",
        "all": "Toutes les recettes", "all_rule": "15 boissons maison",
        "all_text": "Du verre du matin à la gourde d’effort : choisissez un moment sur la roue pour affiner.",
        "reset": "Tout voir", "change": "Changer de moment"},
 "en": {"h1": ["Spin the wheel,", "find your drink."],
        "lede": "15 homemade drinks for exercise, heat, recovery and every day.",
        "hint": "Hover over the wheel, then click your moment.", "hint_touch": "Tap a moment on the wheel.", "choose": "Your moment?",
        "all": "All recipes", "all_rule": "15 homemade drinks",
        "all_text": "From the morning glass to the sports bottle: pick a moment on the wheel to narrow it down.",
        "reset": "See all", "change": "Change moment"},
}

# ---- Page d'une recette (maquette : grande photo, repères, ingrédients illustrés, petit plus)
RP = {
 "fr": {"back": "Retour aux recettes", "prep": "Préparation", "kcal": "Par verre (250 ml)", "serves": "Portion",
        "ing": "Ingrédients", "steps": "Étapes de préparation", "tick": "Cochez au fur et à mesure.",
        "tip": "Le petit plus", "good": "Bon à savoir", "tools": "Matériel", "keep": "Conservation", "drink": "Quand la boire", "hyd": "Côté hydratation", "more": "Autres recettes qui pourraient vous plaire"},
 "en": {"back": "Back to recipes", "prep": "Prep", "kcal": "Per glass (250 ml)", "serves": "Makes",
        "ing": "Ingredients", "steps": "Method", "tick": "Tick them off as you go.",
        "tip": "A little extra", "good": "Good to know", "tools": "Equipment", "keep": "Storage", "drink": "When to drink it", "hyd": "Hydration side", "more": "Other recipes you might like"},
}

# ---- Page Recettes : le « bar à recettes » sous la roue
BAR = {
 "fr": {"eyebrow": "Le bar à recettes", "title": "Votre prochaine gorgée préférée.", "search": "Un fruit, une envie…",
        "search_label": "Rechercher une recette", "all": "Tout voir", "quick": "En moins de 5 min", "fresh": "À savourer bien frais",
        "see": "Voir la recette",
        "share_t": "Partagez votre recette", "share_p": "Une boisson maison qui vous réussit ? Envoyez-la : les meilleures rejoindront le site.",
        "f_name": "Nom de la boisson", "f_ing": "Ingrédients et quantités", "f_steps": "Préparation", "f_when": "Pour quel moment ?", "f_who": "Votre prénom (facultatif)",
        "f_send": "Envoyer ma recette", "f_note": "Votre messagerie s’ouvre avec la recette prête à envoyer.",
        "miss_t": "Vous ne trouvez pas ?", "miss_p": "Dites-nous la boisson ou la situation qui vous manque, on s’en occupe.",
        "miss_ph": "Ex. : une boisson pour le vélo en hiver, sans sucre…", "miss_send": "Envoyer ma demande",
        "soon_tag": "Bientôt", "soon_t": "Les stats de votre boisson", "soon_p": "Entrez vos ingrédients et voyez le sucre, le sodium et la tonicité de votre propre boisson.",
        "subj_rec": "Recette Hylens : ", "subj_miss": "Recette recherchée sur Hylens", "any": "Peu importe", "rit_tag": "Le petit rituel", "rit_title": ["La bonne habitude ?", "Celle qui vous fait plaisir."],
        "rit_text": "Gardez une carafe à portée de main, variez les saveurs et buvez un peu tout au long de la journée. L’eau reste votre meilleure alliée."},
 "en": {"eyebrow": "The recipe bar", "title": "Your next favourite sip.", "search": "A fruit, a craving…",
        "search_label": "Search a recipe", "all": "See all", "quick": "Under 5 min", "fresh": "Best served cold",
        "see": "See the recipe",
        "share_t": "Share your recipe", "share_p": "A homemade drink that works for you? Send it in: the best ones will join the site.",
        "f_name": "Drink name", "f_ing": "Ingredients and amounts", "f_steps": "Method", "f_when": "For which moment?", "f_who": "Your first name (optional)",
        "f_send": "Send my recipe", "f_note": "Your email opens with the recipe ready to send.",
        "miss_t": "Can’t find it?", "miss_p": "Tell us the drink or the situation you’re missing, we’ll take care of it.",
        "miss_ph": "E.g. a sugar-free drink for winter cycling…", "miss_send": "Send my request",
        "soon_tag": "Coming soon", "soon_t": "Your drink’s stats", "soon_p": "Enter your ingredients and see the sugar, sodium and tonicity of your own drink.",
        "subj_rec": "Hylens recipe: ", "subj_miss": "Recipe request on Hylens", "any": "Any", "rit_tag": "The little ritual", "rit_title": ["The right habit?", "The one you enjoy."],
        "rit_text": "Keep a jug within reach, vary the flavours and drink a little throughout the day. Water is still your best ally."},
}
