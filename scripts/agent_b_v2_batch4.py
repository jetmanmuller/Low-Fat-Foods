"""Agent B — v2 batch 4 (B27), answering E30: up to 4 new meals ≤ 2.5 g screened, with cod/pollock or beans as the
protein, built for cholesterol (low saturated fat, low dietary cholesterol, legume fibre).

Conventions are the same as the other v2 files:
- as-purchased grams, everything counted, no oil;
- canned items are used in the stated form (with liquid / drained);
- preparation water that is drained off is said to be discarded and is not counted.

Cooking temperatures: fish 145 °F; dishes with beans, broth or sauce reheated/served at 165 °F (boiling for soups).
Checked against the published index @30575c1 for duplicates: no split-pea soup, no cod curry, no steamed fish with
rice noodles, and no bean casserole/bake exists there.
"""
from agent_b_v2_recipes import BROTH, GARLIC, LEMON, LIME, ONION, PEP, SALT, SCRUBN, W, ZUC

CTOM = "Tomatoes, red, ripe, canned, packed in tomato juice"
REDPOT = "Potatoes, red, flesh and skin, raw"
CARROT = "Carrots, raw"
RICE = "Rice, white, long-grain, regular, raw, enriched"
PAPR = "Spices, paprika"
COD = "Fish, cod, Pacific, raw (may have been previously frozen)"
POLLOCK = "Fish, pollock, Alaska, raw (may have been previously frozen)"
GINGER = "Ginger root, raw"

BATCH4 = [
    {
        "kind": "meal", "category": "soups-and-stews",
        "name": "Smoky Split Pea & Potato Soup (no ham) with Whole-Wheat Pita",
        "serves": 2, "serving": "about 2 cups soup + 1/2 pita",
        "method": ["Rinse the dry split peas in a strainer and pick out any stones; the rinse water is poured off and not counted.",
                   SCRUBN + "Dice the potato (skin on, matching the USDA item), carrots and onion; mince the garlic.",
                   "Put the peas, vegetables, garlic, broth, the counted 720 g water, smoked paprika and pepper in a pot. Bring to a full boil, then cover and simmer 50–60 min, stirring now and then, until the peas fall apart.",
                   "Mash or blend part of the soup for a thick texture. Stir in the lemon juice and salt and bring back to a boil before serving.",
                   "Divide the cooked soup alone into 2 equal portions by weight. Warm the pita, cut it in half, and serve 32 g (half) on the side of each bowl; do not weigh it in with the soup."],
        "ingredients": [("Peas, green, split, mature seeds, raw", 140, "2/3 cup dry split peas"),
                        (REDPOT, 200, "1 medium red potato"), (CARROT, 150, "2 medium carrots"), (ONION, 120, "1 medium onion"),
                        (GARLIC, 8, "2 cloves"), (BROTH, 360, "1 1/2 cups reduced-sodium chicken broth"),
                        (W, 720, "3 cups water (simmered and eaten as part of the soup)"),
                        (PAPR, 1, "1/2 tsp smoked or sweet paprika"), (PEP, 0.3, "pinch"), (LEMON, 10, "2 tsp bottled"),
                        (SALT, 1, "scant 1/4 tsp"), ("Bread, pita, whole-wheat", 64, "1 large whole-wheat pita (6.5-inch), shared")],
    },
    {
        "kind": "meal", "category": "mains", "name": "Mild Pacific Cod & Zucchini Curry with Rice",
        "serves": 1, "serving": "1 plate",
        "method": ["Cook the rice in 150 g of the counted water until tender and all the water is absorbed (fresh, eat hot).",
                   SCRUBN + "Dice the onion and zucchini; grate the ginger and mince the garlic.",
                   "In a nonstick pan, soften the onion, ginger and garlic in the remaining 30 g of the counted water, 4 min. Stir in the curry powder for 30 seconds, then add the canned tomatoes with their juice and the zucchini. Simmer 8 min.",
                   "Cut the cod into chunks, add it with the salt, cover and simmer gently 6–8 min, until it flakes and reaches 145 °F on a thermometer.",
                   "Stir in the evaporated skim milk and heat until steaming (do not boil hard). Serve over the rice."],
        "ingredients": [(COD, 150, "5 oz Pacific cod fillet"), (RICE, 50, "1/4 cup dry long-grain rice"),
                        (W, 180, "3/4 cup water (150 g for the rice, 30 g for the vegetables)"),
                        (CTOM, 150, "2/3 cup canned tomatoes with their juice"), (ONION, 60, "1/2 small onion"),
                        (ZUC, 80, "1/2 small zucchini"), (GINGER, 5, "1 tsp grated"), (GARLIC, 5, "1 clove"),
                        ("Spices, curry powder", 1.5, "3/4 tsp mild curry powder"),
                        ("Milk, canned, evaporated, nonfat, with added vitamin A and vitamin D", 60, "1/4 cup evaporated skim milk"),
                        (SALT, 0.5, "pinch")],
    },
    {
        "kind": "meal", "category": "mains",
        "name": "Ginger-Steamed Pollock with Rice Noodles & Carrot-Zucchini Ribbons",
        "serves": 1, "serving": "1 bowl",
        "method": ["Soak or boil the rice noodles in plain water as the package directs; drain (the water is discarded and not counted).",
                   SCRUBN + "Peel the carrot, then shave the carrot and the UNPEELED zucchini into ribbons with a vegetable peeler (keep the zucchini skin; it is counted). Grate the ginger and mince the garlic.",
                   "Lay the pollock on a heatproof plate, scatter half the ginger over it, and steam over boiling water in a covered pot 8–10 min, until it flakes and reaches 145 °F on a thermometer (the steaming water is poured off and not counted).",
                   "Meanwhile simmer the broth with the rest of the ginger, the garlic, tamari, sugar and vinegar for 2 min. Add the ribbons and simmer 2–3 min until tender.",
                   "Put the noodles in a bowl, top with the vegetables and broth, lay the fish on top, and finish with the lime juice."],
        "ingredients": [(POLLOCK, 160, "about 5.5 oz Alaska pollock fillet"), ("Rice noodles, dry", 60, "2 oz dry rice noodles"),
                        (CARROT, 80, "1 medium carrot"), (ZUC, 100, "1/2 medium zucchini"), (GINGER, 8, "2 tsp grated"),
                        (GARLIC, 5, "1 clove"), (BROTH, 120, "1/2 cup reduced-sodium chicken broth"),
                        ("Soy sauce made from soy (tamari)", 5, "1 tsp tamari"), ("Sugars, granulated", 4, "1 tsp"),
                        ("Vinegar, cider", 5, "1 tsp"), (LIME, 10, "2 tsp bottled")],
    },
    {
        "kind": "meal", "category": "mains",
        "name": "White Bean & Carrot Cassoulet-Style Bake (no sausage)",
        "serves": 2, "serving": "1/2 of the dish (about 1 1/2 cups)",
        "method": ["Heat the oven to 375 °F.",
                   SCRUBN + "Dice the carrots and onion; mince the garlic.",
                   "Simmer the carrots, onion and garlic in the broth in an ovenproof pan, covered, 8 min.",
                   "Stir in the beans WITH their canning liquid, the canned tomatoes with juice, thyme, paprika and pepper. Bring to a boil.",
                   "Cover and bake 25 min. Uncover, scatter the breadcrumbs over the top, and bake 15 min more, until bubbling and 165 °F in the center.",
                   "Divide into 2 equal portions by weight, sharing the crumb topping evenly."],
        "ingredients": [("Beans, great northern, mature seeds, canned, low sodium", 600, "about 1 1/2 cans (15 oz) low-sodium great northern beans, with their liquid"),
                        (CTOM, 200, "3/4 cup canned tomatoes with their juice"), (CARROT, 200, "3 medium carrots"),
                        (ONION, 150, "1 medium onion"), (GARLIC, 10, "3 cloves"), (BROTH, 120, "1/2 cup reduced-sodium chicken broth"),
                        ("Spices, thyme, dried", 0.5, "1/2 tsp"), (PAPR, 1, "1/2 tsp smoked or sweet paprika"), (PEP, 0.3, "pinch"),
                        ("Bread crumbs, dry, grated, plain", 12, "2 Tbsp plain dry breadcrumbs")],
    },
]
