"""Agent B — v2 batch 3 (B20), answering the E14/E17 wish list:
- breakfasts without oats;
- dinners ≤ 2.5 g screened;
- non-dairy desserts ≤ 1 g.

Conventions are the same as the other v2 files:
- as-purchased grams, everything counted, no oil;
- canned items are used in the stated form (with liquid / drained);
- preparation water that is drained off is said to be discarded and is not counted.

Cooking temperatures: fish and shellfish 145 °F; poultry 165 °F; egg dishes 160 °F; cured ham heated to 165 °F.
Dropped as duplicates or close variants of published pages (index @2ccfb5f): cream of rice with pears,
poached pears, gelatin fruit cups, and angel food cake with cherry sauce.
"""
from agent_b_v2_recipes import (BROTH, EW, GARLIC, GREEK, LEMON, LIME, ONION, PEP, RED_PEP, SALSA, SALT, SCRUBN, SKIM,
                                TOMATO, W, ZUC, MOZZ)

CTOM = "Tomatoes, red, ripe, canned, packed in tomato juice"
REDPOT = "Potatoes, red, flesh and skin, raw"
RUSSET = "Potatoes, russet, flesh and skin, raw"
CARROT = "Carrots, raw"
CUKE = "Cucumber, with peel, raw"
RICE = "Rice, white, long-grain, regular, raw, enriched"
SOY = "Soy sauce made from soy and wheat (shoyu)"
PAPR = "Spices, paprika"
CIN = "Spices, cinnamon, ground"
VAN = "Vanilla extract"
MAPLE = "Syrups, maple"
SUGAR = "Sugars, granulated"
BROWN = "Sugars, brown"
CORNST = "Cornstarch"
CORN_TORT = "Tortillas, ready-to-bake or -fry, corn"
BAKING = "Leavening agents, baking powder, double-acting, straight phosphate"
PINE_D = "Pineapple, canned, juice pack, drained"
OVEN = "Heat the oven to 425 °F and line a sheet pan with parchment (no oil or spray). "

BATCH3 = [
    # ================================================================ breakfasts without oats (≤ 3 g)
    {
        "kind": "meal", "category": "breakfast", "name": "Sweet Potato Toasts Two Ways (cottage cheese & cinnamon; egg white & salsa)",
        "serves": 1, "serving": "4 toasts",
        "method": [SCRUBN + "Cut the sweet potato lengthwise into four 1/4-inch slabs. Toast them in a toaster on high 2–3 cycles (or bake at 425 °F on parchment for 15–20 min) until tender.",
                   "Scramble the egg whites in a nonstick pan until fully set (160 °F).",
                   "Top two slabs with the cottage cheese, maple syrup and cinnamon, and two with the egg whites and salsa."],
        "ingredients": [("Sweet potato, raw, unprepared", 200, "1 medium-large sweet potato"),
                        ("Cheese, cottage, nonfat, uncreamed, dry, large or small curd", 85, "1/3 cup nonfat cottage cheese"),
                        (MAPLE, 5, "1 tsp"), (CIN, 0.3, "pinch"), (EW, 99, "3 large egg whites"), (SALSA, 30, "2 Tbsp jarred")],
    },
    {
        "kind": "meal", "category": "breakfast", "name": "Whole-Wheat Pita Egg-White Pocket with Cucumber-Yogurt Sauce",
        "serves": 1, "serving": "1 stuffed pita + 1 orange",
        "method": ["Scramble the egg whites with the onion and oregano in a nonstick pan until fully set (160 °F).",
                   SCRUBN + "Dice the tomato and cucumber. Stir the yogurt with the lemon juice, dill and salt.",
                   "Warm the pita, open the pocket, and fill it with the eggs, vegetables and sauce. Peel the orange to serve alongside."],
        "ingredients": [("Bread, pita, whole-wheat", 64, "1 large whole-wheat pita (6.5-inch)"), (EW, 132, "4 large egg whites"),
                        (ONION, 20, "2 Tbsp"), ("Spices, oregano, dried", 0.3, "1/4 tsp"), (TOMATO, 60, "1/2 tomato"),
                        (CUKE, 60, "1/3 cucumber"), (GREEK, 40, "2 1/2 Tbsp nonfat Greek yogurt"), (LEMON, 5, "1 tsp bottled"),
                        ("Spices, dill weed, dried", 0.2, "pinch"), (SALT, 0.3, "pinch"), ("Oranges, raw, all commercial varieties", 140, "1 medium orange")],
    },
    {
        "kind": "meal", "category": "breakfast", "name": "Egg-White Dutch Baby with Warm Peaches & a Glass of Skim Milk",
        "serves": 1, "serving": "1 small Dutch baby + 1 cup milk",
        "method": ["Heat the oven to 425 °F with a 6–8-inch ovenproof nonstick skillet inside for 10 min.",
                   "Whisk the flour, egg whites, 1/2 cup of the skim milk, sugar, vanilla and salt until smooth. Pour into the hot pan (no butter or oil) and bake 15–18 min, until puffed and golden; check the thickest part with a thermometer for 160 °F (do not judge by color).",
                   "Warm the peaches with their juice and spoon them into the center; dust with the powdered sugar. Drink the rest of the milk alongside."],
        "ingredients": [("Wheat flour, white, all-purpose, enriched, bleached", 30, "1/4 cup flour"), (EW, 99, "3 large egg whites"),
                        (SKIM, 365, "1 1/2 cups (1/2 cup in the batter, 1 cup to drink)"), (SUGAR, 4, "1 tsp"), (VAN, 2, "1/2 tsp"),
                        (SALT, 0.3, "pinch"), ("Peaches, canned, juice pack, solids and liquids", 124, "1/2 cup canned, with juice"),
                        ("Sugars, powdered", 5, "2 tsp")],
    },
    {
        "kind": "meal", "category": "breakfast", "name": "Breakfast 'Fried' Rice with Egg Whites & Lean Ham (no oil)",
        "serves": 1, "serving": "1 bowl",
        "method": ["Cook the rice in 1/2 cup of the water, covered, 18 min (or use freshly cooked rice).",
                   SCRUBN + "Cook the diced ham, carrot and onion in a nonstick pan with the remaining 2 Tbsp water, 4 min, until the ham is steaming (165 °F). Add the rice and the peas (drained and rinsed with tap water, weighed after rinsing).",
                   "In a separate clean nonstick pan (no oil), scramble the egg whites until fully set (160 °F). Fold them into the rice with the soy sauce and heat until steaming (165 °F)."],
        "ingredients": [(RICE, 45, "1/4 cup dry rice"), (W, 150, "1/2 cup + 2 Tbsp"), ("Ham, smoked, extra lean, low sodium", 30, "1 oz extra-lean ham"),
                        (EW, 132, "4 large egg whites"), ("Peas, green, canned, drained solids, rinsed in tap water", 40, "1/4 cup, drained and rinsed (weigh after rinsing)"),
                        (CARROT, 40, "1/2 carrot"), (ONION, 30, "3 Tbsp"), (SOY, 5, "1 tsp")],
    },
    {
        "kind": "meal", "category": "breakfast", "name": "Banana Whole-Wheat Mug Muffin with a Skim Latte",
        "serves": 1, "serving": "1 mug muffin + 1 latte",
        "method": ["Mash the banana in a large microwave-safe mug. Whisk in the egg white, 2 Tbsp of the milk, the maple syrup and vanilla, then stir in the flour, baking powder, cinnamon and salt.",
                   "Microwave on high 90 seconds to 2 min, let it stand 1 min, then check the center with a thermometer: it must read 160 °F. If not, microwave in 15-second bursts and check again.",
                   "Heat the rest of the milk until steaming, froth it, and pour it over the coffee."],
        "ingredients": [("Bananas, raw", 70, "1/2 large banana"), (EW, 33, "1 large egg white"), ("Wheat flour, whole-grain", 30, "1/4 cup whole-wheat flour"),
                        (BAKING, 2, "1/2 tsp"), (MAPLE, 10, "2 tsp"), (VAN, 1, "1/4 tsp"), (CIN, 0.3, "pinch"), (SALT, 0.2, "pinch"),
                        (SKIM, 270, "1 cup + 2 Tbsp"), ("Beverages, coffee, brewed, prepared with tap water", 120, "1/2 cup brewed coffee")],
    },
    # ================================================================ dinners (≤ 2.5 g screened)
    {
        "kind": "meal", "category": "mains", "name": "Sheet-Pan Lemon-Garlic Shrimp with Red Potatoes & Zucchini",
        "serves": 1, "serving": "whole pan",
        "method": [SCRUBN + OVEN + "Cut the potatoes into 3/4-inch pieces, toss with half the paprika and salt, and roast 20 min.",
                   "Add the zucchini half-moons to the pan and roast 8 min.",
                   "Toss the shrimp with the garlic, lemon juice, the rest of the paprika and salt, and the pepper. Roast them on a SECOND parchment-lined pan, kept apart from the vegetables, 6–8 min, until pink, opaque and 145 °F. Combine only after the shrimp are cooked."],
        "ingredients": [("Crustaceans, shrimp, mixed species, raw (may have been previously frozen)", 100, "3.5 oz peeled raw shrimp"),
                        (REDPOT, 250, "2 medium red potatoes"), (ZUC, 150, "1 small zucchini"), (GARLIC, 6, "2 cloves, minced"),
                        (LEMON, 15, "1 Tbsp bottled"), (PAPR, 0.5, "1/4 tsp"), (SALT, 0.6, "pinch"), (PEP, 0.1, "pinch")],
    },
    {
        "kind": "meal", "category": "mains", "name": "Pollock Piccata with Skim Mashed Potatoes & Green Beans",
        "serves": 1, "serving": "whole plate",
        "method": [SCRUBN + "Cube the scrubbed potato, skin on (it is weighed raw with skin, matching the USDA item), and boil it in a separate pot of plain water until tender, 12–15 min. Drain (that water is discarded), then mash with the hot skim milk and half the salt.",
                   "Dust the pollock with the flour and cook in a hot nonstick skillet (no oil) 3 min per side. Add the broth, lemon juice and capers, cover, and simmer 3–4 min, until the fish flakes and reaches 145 °F and the sauce thickens.",
                   "Heat the drained green beans and plate everything, spooning the sauce over the fish."],
        "ingredients": [("Fish, pollock, Alaska, raw (may have been previously frozen)", 170, "6 oz pollock fillet"),
                        ("Wheat flour, white, all-purpose, enriched, bleached", 6, "2 tsp"), (BROTH, 80, "1/3 cup reduced-sodium broth"),
                        (LEMON, 15, "1 Tbsp bottled"), ("Capers, canned", 9, "1 Tbsp, drained"), (RUSSET, 250, "1 large russet"),
                        (SKIM, 60, "1/4 cup"), ("Beans, snap, green, canned, regular pack, drained solids", 100, "2/3 cup canned, drained"),
                        (SALT, 0.5, "pinch"), (PEP, 0.1, "pinch")],
    },
    {
        "kind": "meal", "category": "mains", "name": "Teriyaki Chicken & Pineapple Rice Bowl",
        "serves": 1, "serving": "1 bowl",
        "method": ["Cook the rice in 1/2 cup of the water, covered, 18 min.",
                   SCRUBN + "Cut the chicken into bite-size pieces. Cook in a nonstick skillet with the remaining 2 Tbsp water, 5–6 min, until 165 °F.",
                   "Add the red pepper, onion and ginger and cook 3 min, then the drained pineapple and teriyaki sauce, and simmer 1 min to glaze. Serve over the rice."],
        "ingredients": [("Chicken, broiler or fryers, breast, skinless, boneless, meat only, raw", 60, "2 oz raw chicken breast"),
                        (RICE, 45, "1/4 cup dry rice"), (W, 140, "1/2 cup + 2 Tbsp"), (RED_PEP, 60, "1/2 pepper"), (ONION, 40, "1/4 onion"),
                        ("Ginger root, raw", 4, "1 tsp grated"), (PINE_D, 80, "1/2 cup chunks, drained"),
                        ("Sauce, teriyaki, ready-to-serve", 18, "1 Tbsp")],
    },
    {
        "kind": "meal", "category": "mains", "name": "Baked Cod & Potato Cakes with Yogurt Tartar Sauce and Beets",
        "serves": 2, "serving": "2 cakes + sauce + beets",
        "method": [SCRUBN + "Cube the scrubbed potatoes, skin on (weighed raw with skin, matching the USDA item), and boil them in a separate pot of plain water until tender. Drain (discarded) and mash.",
                   "Poach the cod in barely simmering water (a separate pan, discarded) for 6–8 min, until it flakes and reaches 145 °F. Flake it into the potatoes.",
                   "Mix in the egg whites, half the corn flakes (crushed), the onion, lemon juice, parsley, paprika and salt. Shape into 4 cakes, press into the rest of the crushed corn flakes, and bake on parchment at 425 °F for 18–20 min, turning once, until 160 °F inside.",
                   "Stir the yogurt with the relish for the tartar sauce. Serve with the drained canned beets."],
        "ingredients": [("Fish, cod, Pacific, raw (may have been previously frozen)", 280, "10 oz Pacific cod"), (RUSSET, 300, "2 small russets"),
                        (EW, 66, "2 large egg whites"), ("Cereals ready-to-eat, KELLOGG, KELLOGG'S Corn Flakes", 30, "1 1/4 cups (crushed)"),
                        (ONION, 40, "1/4 cup, minced"), (LEMON, 10, "2 tsp bottled"), ("Spices, parsley, dried", 0.5, "1 tsp"),
                        (PAPR, 0.5, "1/4 tsp"), (SALT, 1, "1/8 tsp"), (GREEK, 120, "1/2 cup nonfat Greek yogurt"),
                        ("Pickle relish, sweet", 30, "2 Tbsp sweet relish"), ("Beets, canned, drained solids", 240, "1 1/2 cups canned, drained")],
    },
    {
        "kind": "meal", "category": "soups-and-stews", "name": "Chicken Tortilla Soup with Baked Tortilla Strips (meal bowl)",
        "serves": 2, "serving": "about 2 cups + strips",
        "method": ["Cut the tortillas into strips and bake on parchment at 400 °F for 8–10 min, until crisp.",
                   SCRUBN + "Soften the onion, red pepper and garlic in 1/4 cup of the broth, 5 min. Add the rest of the broth, the tomatoes with their juice, the chiles with their liquid, the corn with its liquid, the cumin and the chili powder.",
                   "Add the chicken in small pieces and simmer 12 min, until it reaches 165 °F. Stir in the lime juice and top each bowl with the strips."],
        "ingredients": [("Chicken, broiler or fryers, breast, skinless, boneless, meat only, raw", 80, "about 3 oz raw chicken breast"),
                        (BROTH, 720, "3 cups reduced-sodium broth"), (CTOM, 300, "1 1/4 cups canned tomatoes in juice"),
                        ("Peppers, hot chili, green, canned, pods, excluding seeds, solids and liquids", 60, "1/4 cup canned, with liquid"),
                        ("Corn, sweet, yellow, canned, no salt added, solids and liquids", 60, "1/4 cup, with liquid"),
                        (ONION, 80, "1/2 onion"), (RED_PEP, 80, "2/3 pepper"), (GARLIC, 6, "2 cloves"),
                        ("Spices, cumin seed", 0.5, "1/4 tsp ground"), ("Spices, chili powder", 0.5, "1/4 tsp"), (LIME, 15, "1 Tbsp bottled"),
                        (CORN_TORT, 26, "1 corn tortilla (6-inch)")],
    },
    {
        "kind": "meal", "category": "mains", "name": "Black Bean & Egg-White Enchilada Bake",
        "serves": 4, "serving": "1/4 of the dish",
        "method": ["Simmer the tomato sauce with the chili powder, garlic powder and water for 5 min.",
                   "Scramble the egg whites in a nonstick pan until just set (160 °F) and mix them with the drained, rinsed black beans (weighed after draining; cooked-bean proxy 16015) and the green chiles with their liquid.",
                   "Spread a little sauce in an 8-inch baking dish. Layer the tortillas, the bean filling and the sauce in 3 layers, finishing with sauce and the mozzarella.",
                   "Cover and bake at 375 °F for 20 min, then uncovered for 5 min, until bubbling and 165 °F in the center."],
        "ingredients": [(CORN_TORT, 182, "7 corn tortillas (6-inch), torn to fit"), ("Beans, black, mature seeds, cooked, boiled, without salt", 260, "1 1/2 cups (canned, drained and rinsed)"),
                        (EW, 264, "8 large egg whites"), ("Tomato products, canned, sauce", 425, "1 can (15 oz) tomato sauce"),
                        ("Peppers, hot chili, green, canned, pods, excluding seeds, solids and liquids", 113, "1 can (4 oz), with liquid"),
                        ("Spices, chili powder", 2, "1 tsp"), ("Spices, garlic powder", 1, "1/2 tsp"), (W, 60, "1/4 cup"),
                        (MOZZ, 80, "3/4 cup shredded nonfat mozzarella")],
    },
    # ================================================================ non-dairy desserts (≤ 1 g)
    {
        "kind": "dessert", "category": "desserts", "name": "Butter-Free Bananas Foster",
        "serves": 1, "serving": "1 banana with sauce",
        "method": ["Simmer the brown sugar, water, cinnamon and vanilla in a small nonstick pan until syrupy, 1–2 min.",
                   "Add the peeled banana, sliced lengthwise, and cook 1 min per side, spooning the syrup over. Serve warm."],
        "ingredients": [("Bananas, raw", 118, "1 medium banana"), (BROWN, 12, "1 Tbsp packed"), (W, 20, "4 tsp"), (CIN, 0.3, "pinch"),
                        (VAN, 2, "1/2 tsp")],
    },
    {
        "kind": "dessert", "category": "desserts", "name": "Frozen Cocoa-Glazed Banana Coins",
        "serves": 1, "serving": "about 12 coins",
        "method": ["Simmer the cocoa, sugar and water in a small pan for 1 min, stirring, to make a thick glaze.",
                   "Dip the peeled banana coins in the warm glaze, set them on parchment, and freeze 1 h."],
        "ingredients": [("Bananas, raw", 100, "1 small banana"), ("Cocoa, dry powder, unsweetened", 2, "1 tsp (regular cocoa, ≤ 0.5 g fat per Tbsp on the label)"), (SUGAR, 8, "2 tsp"),
                        (W, 10, "2 tsp")],
    },
    {
        "kind": "dessert", "category": "desserts", "name": "Dairy-Free Baked Pumpkin Custard Cups",
        "serves": 4, "serving": "1 ramekin",
        "method": ["Whisk the pumpkin, egg whites, maple syrup, pineapple juice, cornstarch, cinnamon, ginger, vanilla and salt until smooth.",
                   "Divide among 4 ramekins, set them in a pan of hot water, and bake at 350 °F for 35–40 min, until set; the center of each cup must read 160 °F on a thermometer. (The water bath is preparation water, not food, and is not counted.) Serve warm or chilled."],
        "ingredients": [("Pumpkin, canned, without salt", 425, "1 can (15 oz) pumpkin"), (EW, 132, "4 large egg whites"),
                        (MAPLE, 80, "1/4 cup"), ("Pineapple juice, canned or bottled, unsweetened, without added ascorbic acid", 120, "1/2 cup"),
                        (CORNST, 8, "1 Tbsp"), (CIN, 2, "3/4 tsp"), ("Spices, ginger, ground", 0.5, "1/4 tsp"), (VAN, 4, "1 tsp"),
                        (SALT, 1, "1/8 tsp")],
    },
]
