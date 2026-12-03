"""Agent B — v2 batch 2, answering E12's three asks:
- protein-forward dinners with margin (≤ 2.5 g screened);
- non-dairy snacks (≤ 1 g);
- vegetable sides made only from scrub-clean produce (≤ 1 g).

Conventions are the same as agent_b_v2_recipes.py:
- as-purchased grams, everything counted, no oil;
- roast on parchment, water-sauté in a nonstick pan.

Cooking temperatures: fish and shellfish 145 °F; poultry and ground turkey 165 °F; egg dishes 160 °F;
cured ham heated until steaming (165 °F).
Removed as duplicates of published pages (approved-recipes index @a3929f9): no-oil ratatouille and
microwave salt & vinegar chips.
"""
from agent_b_v2_recipes import (BROTH, EW, GARLIC, LEMON, LIME, ONION, PEP, RED_PEP, SALSA, SALT, SCRUBN, TOMATO,
                                W, ZUC, SKIM, MOZZ)

CTOM = "Tomatoes, red, ripe, canned, packed in tomato juice"
REDPOT = "Potatoes, red, flesh and skin, raw"
GREEN_PEP = "Peppers, sweet, green, raw"
CARROT = "Carrots, raw"
CUKE = "Cucumber, with peel, raw"
RICE = "Rice, white, long-grain, regular, raw, enriched"
SOY = "Soy sauce made from soy and wheat (shoyu)"
OREG = "Spices, oregano, dried"
PAPR = "Spices, paprika"
CHILI = "Spices, chili powder"
CORN_TORT = "Tortillas, ready-to-bake or -fry, corn"
VINEGAR = "Vinegar, cider"
SUGAR = "Sugars, granulated"
MAPLE = "Syrups, maple"
PINE_C = "Pineapple, canned, juice pack, solids and liquids"
OVEN = "Heat the oven to 425 °F and line a sheet pan with parchment (no oil or spray). "

BATCH2 = [
    # ======================================================= protein-forward dinners (target ≤ 2.5 g screened)
    {
        "kind": "meal", "category": "mains", "name": "Mediterranean Haddock with Tomatoes, Capers & Red Potatoes",
        "serves": 1, "serving": "whole plate",
        "method": [SCRUBN + OVEN + "Cut the potatoes into wedges and roast 20 min.",
                   "Meanwhile simmer the canned tomatoes, sliced garlic, capers, oregano and half-moon zucchini slices in a skillet for 8 min.",
                   "Nestle the haddock into the sauce, cover, and simmer 8–10 min until it flakes and reaches 145 °F. Finish with the lemon juice and pepper and serve with the potatoes."],
        "ingredients": [("Fish, haddock, raw", 170, "6 oz haddock fillet"), (REDPOT, 250, "2 medium red potatoes"),
                        (CTOM, 200, "3/4 cup canned tomatoes in juice"), ("Capers, canned", 9, "1 Tbsp, drained"),
                        (GARLIC, 6, "2 cloves"), (OREG, 0.5, "1/2 tsp"), (ZUC, 150, "1 small zucchini"),
                        (LEMON, 10, "2 tsp bottled"), (SALT, 0.5, "pinch"), (PEP, 0.1, "pinch")],
    },
    {
        "kind": "meal", "category": "mains", "name": "Baked Cod Tacos with Cucumber-Tomato Salsa",
        "serves": 1, "serving": "2 tacos",
        "method": [OVEN + "Season the cod with the chili powder, paprika and salt and bake 10–12 min, until it flakes and reaches 145 °F.",
                   SCRUBN + "Dice the tomato, cucumber and onion and toss with the lime juice.",
                   "Warm the tortillas in a dry pan, then fill them with the flaked cod, the salsa and the sour cream."],
        "ingredients": [("Fish, cod, Pacific, raw (may have been previously frozen)", 140, "5 oz Pacific cod"),
                        (CORN_TORT, 52, "2 corn tortillas (6-inch)"), (TOMATO, 80, "1 small tomato"), (CUKE, 50, "1/3 cup diced"),
                        (ONION, 20, "2 Tbsp"), (LIME, 10, "2 tsp bottled"), (CHILI, 0.3, "1/8 tsp"), (PAPR, 0.3, "1/8 tsp"),
                        ("Sour cream, fat free", 20, "4 tsp fat-free sour cream"), (SALT, 0.4, "pinch")],
    },
    {
        "kind": "meal", "category": "mains", "name": "Turkey & Rice Stuffed Green Peppers",
        "serves": 1, "serving": "2 pepper halves",
        "method": ["Simmer the rice in the water, covered, 18 min.",
                   "Brown the ground turkey with the onion and garlic in a dry nonstick pan until no pink remains (165 °F). Stir in the rice, half the tomatoes and the oregano.",
                   SCRUBN + "Halve the peppers, remove the seeds, fill with the turkey mixture and top with the remaining tomatoes and the mozzarella.",
                   "Cover with foil and bake at 375 °F for 30 min, then uncovered for 10 min, until the peppers are tender."],
        "ingredients": [("Ground turkey, fat free, raw", 75, "2.6 oz 99%-fat-free ground turkey"), (RICE, 25, "2 Tbsp dry rice"),
                        (W, 75, "1/3 cup"), (GREEN_PEP, 240, "2 medium green peppers"), (CTOM, 120, "1/2 cup canned tomatoes"),
                        (ONION, 40, "1/4 cup"), (GARLIC, 3, "1 clove"), (OREG, 0.5, "1/2 tsp"), (MOZZ, 20, "3 Tbsp nonfat mozzarella"),
                        (SALT, 0.5, "pinch")],
    },
    {
        "kind": "meal", "category": "soups-and-stews", "name": "Alaska Pollock & Sweet Corn Chowder (meal bowl)",
        "serves": 2, "serving": "about 2 cups",
        "method": [SCRUBN + "Dice the potatoes, carrot and onion. Simmer them in the broth with the thyme for 12 min, until the potatoes are tender.",
                   "Whisk the flour into the cold skim milk, stir it into the pot with the corn and its liquid, and simmer 3 min until thickened.",
                   "Add the pollock in 1-inch pieces and simmer gently 5–6 min, until opaque and 145 °F. Season with the salt and pepper."],
        "ingredients": [("Fish, pollock, Alaska, raw (may have been previously frozen)", 300, "10.5 oz pollock fillets"),
                        ("Potatoes, russet, flesh and skin, raw", 400, "2 medium russets"), (SKIM, 480, "2 cups"),
                        ("Corn, sweet, yellow, canned, no salt added, solids and liquids", 250, "1 cup canned with liquid"),
                        (ONION, 100, "1 small onion"), (CARROT, 120, "2 small carrots"),
                        ("Wheat flour, white, all-purpose, enriched, bleached", 16, "2 Tbsp"), (BROTH, 480, "2 cups reduced-sodium broth"),
                        ("Spices, thyme, dried", 0.6, "1/2 tsp"), (SALT, 1, "1/8 tsp"), (PEP, 0.2, "pinch")],
    },
    {
        "kind": "meal", "category": "mains", "name": "Crab & Pea 'Fried' Rice (no oil)",
        "serves": 1, "serving": "1 large bowl",
        "method": ["Cook the rice in 2/3 cup of the water; spread it out to cool slightly (or use freshly cooked rice).",
                   SCRUBN + "Cook the diced carrot, onion and grated ginger in a nonstick pan with 2 Tbsp of the listed water, 4 min. Add the rice and the drained peas.",
                   "In a separate clean nonstick pan (no oil), scramble the egg whites until fully set (160 °F). Fold them into the rice with the crab and soy sauce and heat until steaming (165 °F)."],
        "ingredients": [("Crustaceans, crab, blue, canned", 100, "1 can (about 3.5 oz), drained"), (RICE, 60, "1/3 cup dry rice"),
                        (W, 180, "3/4 cup (2/3 cup for the rice, 2 Tbsp for the vegetables)"), (EW, 66, "2 large egg whites"),
                        ("Peas, green, canned, drained solids, rinsed in tap water", 60, "scant 1/2 cup"), (CARROT, 50, "1 small carrot"),
                        (ONION, 30, "3 Tbsp"), ("Ginger root, raw", 5, "1 tsp grated"), (SOY, 10, "2 tsp")],
    },
    {
        "kind": "meal", "category": "mains", "name": "Egg-White Shakshuka with Whole-Wheat French Bread",
        "serves": 1, "serving": "1 skillet + bread",
        "method": [SCRUBN + "Soften the onion, red pepper and garlic in a small nonstick skillet with the 3 Tbsp listed water, 5 min. Add the paprika, cumin and canned tomatoes and simmer 10 min until thick.",
                   "Make 3 wells and pour in the egg whites. Cover and cook on low 6–8 min, until the whites are fully set (160 °F).",
                   "Serve with the bread for dipping."],
        "ingredients": [(EW, 198, "6 large egg whites (or 3/4 cup carton whites)"), (CTOM, 300, "1 1/4 cups canned tomatoes in juice"),
                        (RED_PEP, 100, "1 small red pepper"), (ONION, 60, "1/2 small onion"), (GARLIC, 6, "2 cloves"),
                        (PAPR, 0.5, "1/4 tsp"), ("Spices, cumin seed", 0.3, "1/8 tsp ground"), (SALT, 0.5, "pinch"), (W, 45, "3 Tbsp water"),
                        ("Bread, french or vienna, whole wheat", 50, "2-inch piece whole-wheat baguette")],
    },
    {
        "kind": "meal", "category": "mains", "name": "Cajun Red Beans & Rice with Lean Smoked Ham",
        "serves": 1, "serving": "1 bowl",
        "method": ["Cook the rice in 1/2 cup of the water, covered, 18 min.",
                   SCRUBN + "Cook the diced ham, green pepper, onion and garlic with the remaining 2 Tbsp water in a nonstick pan, 5 min. Add the beans with their liquid, the canned tomatoes and the spices.",
                   "Simmer 12 min, mashing a few beans to thicken, until steaming hot (165 °F). Serve over the rice."],
        "ingredients": [("Beans, kidney, red, mature seeds, canned, solids and liquids", 130, "1/2 cup with liquid"),
                        (RICE, 45, "1/4 cup dry rice"), (W, 140, "1/2 cup + 2 Tbsp"), ("Ham, smoked, extra lean, low sodium", 40, "1.4 oz extra-lean ham"),
                        (GREEN_PEP, 60, "1/2 pepper"), (ONION, 50, "1/3 cup"), (GARLIC, 3, "1 clove"), (CTOM, 60, "1/4 cup"),
                        (PAPR, 0.3, "1/8 tsp"), ("Spices, pepper, red or cayenne", 0.1, "pinch"), ("Spices, thyme, dried", 0.2, "pinch")],
    },
    {
        "kind": "meal", "category": "mains", "name": "Lemon-Pepper Pacific Cod with Couscous & Maple Carrots",
        "e_status": "NOT IMPORTED (E skip, E69): near-duplicate of A66 cod-with-couscous-carrot-and-red-pepper; see E batch12_B18.py line 145 and audit/SUPERSEDED.md row 29. Not a published page.",
        "serves": 1, "serving": "whole plate",
        "method": [SCRUBN + "Slice the carrots and simmer in a covered pan with the 3 Tbsp listed water and the maple syrup for 8–10 min, uncovering at the end to glaze.",
                   "Bring the broth to a boil, stir in the couscous, cover, and let stand 5 min off the heat. Fluff with the parsley.",
                   "Bake the cod on parchment at 425 °F with the lemon juice and pepper for 12 min, until it flakes and reaches 145 °F. Heat the green beans and plate everything."],
        "ingredients": [("Fish, cod, Pacific, raw (may have been previously frozen)", 170, "6 oz Pacific cod"), ("Couscous, dry", 45, "1/4 cup dry"),
                        (BROTH, 90, "6 Tbsp reduced-sodium broth"), (CARROT, 150, "2 medium carrots"), (W, 45, "3 Tbsp water"), (MAPLE, 8, "1 1/2 tsp"),
                        (LEMON, 15, "1 Tbsp bottled"), (PEP, 0.2, "1/8 tsp"), ("Spices, parsley, dried", 0.3, "1/2 tsp"),
                        ("Beans, snap, green, canned, regular pack, drained solids", 100, "2/3 cup canned, drained"), (SALT, 0.4, "pinch")],
    },
    # ======================================================= non-dairy snacks (≤ 1 g)
    {
        "kind": "snack", "category": "snacks", "name": "Black Bean Dip with Carrot, Cucumber & Pepper Sticks",
        "serves": 1, "serving": "1/3 cup dip + 1 1/2 cups vegetables",
        "method": ["Mash the beans with their canning liquid (counted) with the salsa, lime juice, garlic powder and cumin. Warm it if you like.",
                   SCRUBN + "Cut the carrot, cucumber and red pepper into sticks for dipping."],
        "ingredients": [("Beans, black turtle, mature seeds, canned", 90, "1/3 cup, with liquid"), (SALSA, 30, "2 Tbsp jarred"),
                        (LIME, 5, "1 tsp bottled"), ("Spices, garlic powder", 0.3, "1/8 tsp"), ("Spices, cumin seed", 0.2, "pinch ground"),
                        (CARROT, 60, "1 medium carrot"), (CUKE, 100, "1/2 cucumber"), (RED_PEP, 50, "1/3 pepper")],
    },
    {
        "kind": "snack", "category": "snacks", "name": "Warm Chili-Lime Pineapple Spears",
        "serves": 1, "serving": "about 1 cup",
        "method": ["Weigh the drained spears (the juice is discarded and not counted). Sprinkle with the chili powder and salt.", "Warm them in a dry nonstick skillet 2–3 min per side so the spice is heated, then squeeze over the lime juice."],
        "ingredients": [("Pineapple, canned, juice pack, drained", 140, "about 6 canned spears, drained"), (LIME, 5, "1 tsp bottled"), (CHILI, 0.3, "1/8 tsp"), (SALT, 0.2, "pinch")],
    },
    {
        "kind": "snack", "category": "snacks", "name": "Quick-Pickled Cucumber & Carrot Ribbons",
        "serves": 2, "serving": "about 3/4 cup",
        "method": [SCRUBN + "Shave the cucumber and carrot into ribbons with a vegetable peeler.",
                   "Stir the vinegar, water, sugar, salt and dill until the sugar dissolves. Pour over the ribbons and chill 30 min. Eat the same day."],
        "ingredients": [(CUKE, 200, "1 medium cucumber"), (CARROT, 80, "1 large carrot"), (VINEGAR, 60, "1/4 cup"), (W, 60, "1/4 cup"),
                        (SUGAR, 8, "2 tsp"), (SALT, 1, "1/8 tsp"), ("Spices, dill weed, dried", 0.3, "1/4 tsp")],
    },
    {
        "kind": "dessert", "category": "desserts", "name": "Frozen Banana-Pineapple Pops (dairy-free)",
        "serves": 4, "serving": "1 pop",
        "method": ["Blend the peeled bananas, canned pineapple and pineapple juice until smooth. Pour into 4 pop molds and freeze at least 4 h."],
        "ingredients": [("Bananas, raw", 236, "2 medium bananas"), (PINE_C, 240, "1 cup canned in juice"),
                        ("Pineapple juice, canned or bottled, unsweetened, without added ascorbic acid", 120, "1/2 cup")],
    },
    {
        "kind": "snack", "category": "snacks", "name": "Garlic-Tomato Matzo",
        "serves": 1, "serving": "1 board",
        "method": [SCRUBN + "Dice the tomato and toss it with the grated garlic, balsamic, oregano and salt.",
                   "Spoon onto the matzo right before eating."],
        "ingredients": [("Crackers, matzo, plain", 28, "1 matzo board"), (TOMATO, 80, "1 small tomato"), (GARLIC, 3, "1 small clove"),
                        ("Vinegar, balsamic", 5, "1 tsp"), (OREG, 0.2, "pinch"), (SALT, 0.2, "pinch")],
    },
    {
        "kind": "snack", "category": "snacks", "name": "Sweet-and-Sour Beet & Orange Cup",
        "serves": 1, "serving": "about 1 cup",
        "method": ["Drain and slice the canned beets. Peel and segment the orange and toss both with the vinegar and sugar."],
        "ingredients": [("Beets, canned, drained solids", 120, "3/4 cup canned, drained"), ("Oranges, raw, all commercial varieties", 70, "1/2 orange"),
                        (VINEGAR, 15, "1 Tbsp"), (SUGAR, 4, "1 tsp")],
    },
    {
        "kind": "snack", "category": "snacks", "name": "Corn Flake, Pretzel & Raisin Crunch Mix",
        "serves": 1, "serving": "about 1 cup",
        "method": ["Toss the cereal, broken pretzels, raisins and cinnamon together. Store sealed."],
        "ingredients": [("Cereals ready-to-eat, KELLOGG, KELLOGG'S Corn Flakes", 15, "2/3 cup"), ("Snacks, pretzels, hard, plain, salted", 10, "5 small twists"),
                        ("Raisins, seedless", 15, "1 1/2 Tbsp"), ("Spices, cinnamon, ground", 0.3, "pinch")],
    },
    # ======================================================= scrub-clean vegetable sides (≤ 1 g)
    {
        "kind": "snack", "category": "sides-and-salads", "name": "Maple-Thyme Roasted Carrots & Parsnips",
        "serves": 2, "serving": "about 1 cup",
        "method": [SCRUBN + OVEN + "Peel the parsnips. Cut both vegetables into sticks and toss with the maple syrup, thyme and salt.",
                   "Roast 25–30 min, turning once, until tender and browned at the edges."],
        "ingredients": [(CARROT, 200, "3 medium carrots"), ("Parsnips, raw", 200, "2 medium parsnips"), (MAPLE, 15, "1 Tbsp"),
                        ("Spices, thyme, dried", 0.5, "1/2 tsp"), (SALT, 0.6, "pinch")],
    },
    {
        "kind": "snack", "category": "sides-and-salads", "name": "Balsamic Roasted Beets & Red Onion",
        "serves": 2, "serving": "about 3/4 cup",
        "method": [SCRUBN + OVEN + "Peel the beets and cut them into wedges. Cut the onion into wedges.",
                   "Roast on parchment, covered with foil, 25 min; uncover, drizzle with the balsamic, and roast 10 min more."],
        "ingredients": [("Beets, raw", 300, "3 medium beets"), (ONION, 100, "1 small red onion"), ("Vinegar, balsamic", 30, "2 Tbsp"),
                        (SALT, 0.5, "pinch")],
    },
    {
        "kind": "snack", "category": "sides-and-salads", "name": "Cinnamon-Roasted Butternut Squash",
        "serves": 4, "serving": "about 3/4 cup",
        "method": [SCRUBN + OVEN + "Peel and seed the squash and cut it into 1-inch cubes. Toss with the maple syrup, cinnamon and salt.",
                   "Roast 25–30 min, until tender."],
        "ingredients": [("Squash, winter, butternut, raw", 600, "1 small butternut squash, peeled"), (MAPLE, 20, "1 Tbsp + 1 tsp"),
                        ("Spices, cinnamon, ground", 1, "1/2 tsp"), (SALT, 0.8, "pinch")],
    },
    {
        "kind": "snack", "category": "sides-and-salads", "name": "Cucumber-Radish Salad with Cider Vinegar",
        "serves": 2, "serving": "about 1 cup",
        "method": [SCRUBN + "Thinly slice the cucumber and radishes. Toss with the vinegar, sugar, salt and dill. Eat the same day."],
        "ingredients": [(CUKE, 200, "1 medium cucumber"), ("Radishes, raw", 100, "8 radishes"), (VINEGAR, 30, "2 Tbsp"),
                        (SUGAR, 4, "1 tsp"), (SALT, 0.5, "pinch"), ("Spices, dill weed, dried", 0.3, "1/4 tsp")],
    },
    {
        "kind": "snack", "category": "sides-and-salads", "name": "Garlic Smashed Red Potatoes (broth, no butter)",
        "serves": 2, "serving": "about 1 cup",
        "method": [SCRUBN + "Simmer the whole potatoes and garlic cloves in a pot of plain water until tender, 15–18 min. Drain (the water is discarded and not counted).",
                   "Smash with the hot broth, parsley and pepper."],
        "ingredients": [(REDPOT, 400, "4 medium red potatoes"), (GARLIC, 10, "3 cloves"), (BROTH, 120, "1/2 cup reduced-sodium broth"),
                        ("Spices, parsley, dried", 0.5, "1 tsp"), (PEP, 0.1, "pinch"), (SALT, 0.5, "pinch")],
    },
    {
        "kind": "snack", "category": "sides-and-salads", "name": "Lemon-Pepper Roasted Turnips & Carrots",
        "serves": 2, "serving": "about 1 cup",
        "method": [SCRUBN + OVEN + "Peel the turnips and cut them and the carrots into 1-inch pieces. Toss with the lemon juice, pepper and salt.",
                   "Roast 25–30 min, turning once."],
        "ingredients": [("Turnips, raw", 300, "2 medium turnips"), (CARROT, 150, "2 medium carrots"), (LEMON, 15, "1 Tbsp bottled"),
                        (PEP, 0.3, "1/8 tsp"), (SALT, 0.6, "pinch")],
    },
    {
        "kind": "snack", "category": "sides-and-salads", "name": "Zucchini & Tomato Tian with Dried Basil",
        "serves": 3, "serving": "1/3 of the dish",
        "method": [SCRUBN + "Thinly slice the zucchini, tomatoes and onion. Spread the onion and garlic in a small baking dish.",
                   "Shingle the zucchini and tomato slices upright on top and sprinkle with the basil, salt and pepper.",
                   "Cover and bake at 375 °F for 30 min, then uncovered for 15 min, until tender."],
        "ingredients": [(ZUC, 300, "2 small zucchini"), (TOMATO, 250, "2 medium tomatoes"), (ONION, 80, "1/2 onion"), (GARLIC, 6, "2 cloves"),
                        ("Spices, basil, dried", 0.5, "1 tsp"), (SALT, 0.8, "pinch"), (PEP, 0.1, "pinch")],
    },
]
