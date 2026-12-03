"""Agent B — v2 recipes written to the #User UPDATE of 2026-12-03:
- Meals are at most 3 g fat, counting everything on the plate.
- Snacks, desserts and drinks are at most 1 g fat.
- Produce is scrub-clean only, or canned. Lean meat, fish, eggs and dairy are now allowed.

Format: same tuples as the earlier batches, (SR28 description, grams as purchased, household
measure), plus a `kind` key: meal, snack, dessert or drink.
- Grams are as purchased: raw meat and fish, dry pasta, rice and lentils, canned items with the
  liquid described.
- Every listed gram is used and nothing else is added. No oil, butter or spray: water-sauté, bake
  on parchment, or use a nonstick pan.
- Batches are divided into equal shares.

Food-safety temperatures (USDA FSIS, safe minimum internal temperatures):
- poultry 165 °F
- fish and shellfish 145 °F, or until opaque and flaky
- pork 145 °F plus a 3-minute rest
- egg dishes 160 °F

Leftovers: chill within 2 h and follow the care team's limit; the swarm standard was 2 days.
Scrub-clean produce is washed under running water and scrubbed with a clean brush before cutting.
"""

W = "Beverages, water, tap, municipal"
SKIM = "Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim)"
GREEK = "Yogurt, Greek, plain, nonfat"
EW = "Egg, white, raw, fresh"
SALT = "Salt, table"
PEP = "Spices, pepper, black"
ONION = "Onions, raw"
GARLIC = "Garlic, raw"
RED_PEP = "Peppers, sweet, red, raw"
TOMATO = "Tomatoes, red, ripe, raw, year round average"
ZUC = "Squash, summer, zucchini, includes skin, raw"
RUSSET = "Potatoes, russet, flesh and skin, raw"
RICE = "Rice, white, long-grain, regular, raw, enriched"
PASTA = "Pasta, dry, enriched"
LEMON = "Lemon juice from concentrate, canned or bottled"
LIME = "Lime juice, canned or bottled, unsweetened"
BROTH = "Soup, chicken broth, less/reduced sodium, ready to serve"
GBEANS = "Beans, snap, green, canned, regular pack, drained solids"
CORN = "Corn, sweet, yellow, canned, no salt added, solids and liquids"
BLACKB = "Beans, black turtle, mature seeds, canned"
SALSA = "Sauce, salsa, ready-to-serve"
FFSC = "Sour cream, fat free"
MOZZ = "Cheese, mozzarella, nonfat"
CHICKEN = "Chicken, broiler or fryers, breast, skinless, boneless, meat only, raw"
SCRUBN = "Scrub the produce under running water with a clean brush. "

V2 = [
    # =============================================================== MEALS (≤ 3 g, whole plate)
    {
        "kind": "meal", "name": "Lemon-Dill Baked Cod with Roasted Potatoes & Green Beans",
        "serves": 1, "serving": "whole plate",
        "method": [SCRUBN + "Cut the potato into 1-inch cubes, toss with the paprika, garlic powder and half the salt, and roast on parchment at 425 °F for 30–35 min, turning once.",
                   "For the last 15 min, put the cod on a parchment-lined pan. Pour on the lemon juice and sprinkle with the dill, pepper and the rest of the salt. Bake at 425 °F for 12–15 min, until it flakes and reaches 145 °F.",
                   "Heat the drained green beans in a small pan with 2 Tbsp of the water, then plate everything together."],
        "ingredients": [("Fish, cod, Atlantic, raw", 170, "6 oz cod fillet"), (RUSSET, 250, "1 large russet"),
                        (GBEANS, 120, "3/4 cup canned, drained"), (LEMON, 15, "1 Tbsp bottled"),
                        ("Spices, dill weed, dried", 0.5, "1/2 tsp"), ("Spices, paprika", 0.3, "1/8 tsp"),
                        ("Spices, garlic powder", 0.5, "scant 1/4 tsp"), (PEP, 0.2, "pinch"), (SALT, 1, "scant 1/4 tsp"),
                        (W, 30, "2 Tbsp")],
    },
    {
        "kind": "meal", "name": "Chicken Fajita Rice Bowl",
        "serves": 1, "serving": "1 large bowl",
        "method": ["Simmer the rice in 2/3 cup of the water, covered, 18 min.",
                   SCRUBN + "Slice the chicken, pepper and onion into strips. Toss the chicken with the chili powder, garlic powder and salt.",
                   "Cook the chicken in a hot nonstick skillet with 2 Tbsp of the water, turning, until it reaches 165 °F (6–8 min). Add the pepper, onion and the last 2 Tbsp of water and cook 4 min until tender-crisp.",
                   "Spoon over the rice and top with the salsa and lime juice."],
        "ingredients": [(CHICKEN, 75, "2.6 oz raw chicken breast"), (RICE, 55, "1/4 cup raw"), (RED_PEP, 80, "1/2 large red pepper"),
                        (ONION, 60, "1/2 small onion"), (SALSA, 60, "1/4 cup jarred salsa"), (LIME, 10, "2 tsp bottled"),
                        ("Spices, chili powder", 0.4, "scant 1/4 tsp"), ("Spices, garlic powder", 0.5, "scant 1/4 tsp"),
                        (SALT, 0.8, "pinch"), (W, 220, "2/3 cup + 4 Tbsp")],
    },
    {
        "kind": "meal", "name": "Turkey Breast & Sweet Potato Sheet-Pan Supper",
        "serves": 1, "serving": "whole plate",
        "method": [SCRUBN + "Cube the sweet potato and zucchini. Toss the sweet potato with half the paprika and salt and roast on parchment at 425 °F for 15 min.",
                   "Rub the turkey with the thyme, garlic powder, pepper and the rest of the paprika and salt. Add it and the zucchini to the pan and roast 15–20 min more, until the turkey reaches 165 °F. Rest 3 min, then slice."],
        "ingredients": [("Turkey, retail parts, breast, meat only, raw", 90, "3 oz raw turkey breast"),
                        ("Sweet potato, raw, unprepared", 250, "1 medium-large"), (ZUC, 120, "1 small zucchini"),
                        ("Spices, paprika", 0.3, "1/8 tsp"), ("Spices, thyme, dried", 0.3, "1/4 tsp"),
                        ("Spices, garlic powder", 0.5, "scant 1/4 tsp"), (PEP, 0.2, "pinch"), (SALT, 1, "scant 1/4 tsp")],
    },
    {
        "kind": "meal", "name": "Garlic Shrimp Marinara Spaghetti",
        "serves": 1, "serving": "1 large plate",
        "method": ["Boil the spaghetti in plenty of salted water per the package; drain (the cooking water is poured off and not counted).",
                   "Water-sauté the onion and garlic in 2 Tbsp of the water 3 min. Add the crushed tomatoes, basil, oregano and cayenne and simmer 10 min.",
                   "Add the peeled shrimp and simmer 3–4 min, until pink, opaque and 145 °F. Toss with the spaghetti."],
        "ingredients": [("Crustaceans, shrimp, mixed species, raw (may have been previously frozen)", 85, "3 oz peeled raw shrimp"),
                        (PASTA, 55, "2 oz dry spaghetti"), ("Tomatoes, crushed, canned", 200, "3/4 cup"),
                        (ONION, 50, "1/3 cup chopped"), (GARLIC, 6, "2 cloves"), ("Spices, basil, dried", 0.5, "1/2 tsp"),
                        ("Spices, oregano, dried", 0.3, "1/4 tsp"), ("Spices, pepper, red or cayenne", 0.1, "pinch"),
                        (SALT, 0.5, "pinch"), (W, 30, "2 Tbsp")],
    },
    {
        "kind": "meal", "name": "Tuna Pasta Salad with Lemon-Dill Greek Yogurt Dressing",
        "serves": 1, "serving": "~2 cups",
        "method": ["Boil the pasta per the package, drain (the cooking water is not counted), and rinse cold.",
                   SCRUBN + "Dice the cucumber, red pepper and onion.",
                   "Stir the yogurt, lemon juice, mustard, dill, salt and pepper together. Fold in the pasta, drained tuna and vegetables. Keep cold and eat the same day."],
        "ingredients": [("Fish, tuna, light, canned in water, drained solids", 120, "1 can (5 oz), drained"),
                        (PASTA, 45, "1/2 cup dry rotini (1.6 oz)"), (GREEK, 60, "1/4 cup nonfat Greek yogurt"),
                        ("Cucumber, with peel, raw", 60, "1/2 small"), (RED_PEP, 40, "1/4 pepper"), (ONION, 20, "2 Tbsp"),
                        (LEMON, 10, "2 tsp bottled"), ("Mustard, prepared, yellow", 5, "1 tsp"),
                        ("Spices, dill weed, dried", 0.5, "1/2 tsp"), (SALT, 0.5, "pinch"), (PEP, 0.2, "pinch")],
    },
    {
        "kind": "meal", "name": "Veggie Egg-White Omelet with English Muffin, Jam & an Orange",
        "serves": 1, "serving": "whole plate",
        "method": [SCRUBN + "Dice the tomato, red pepper and onion. Cook them with the drained canned mushrooms in a nonstick pan with 2 Tbsp of the water, 4 min.",
                   "Pour in the egg whites with the basil, salt and pepper. Cook gently, lifting the edges, until set with no liquid left (160 °F). Add the mozzarella and fold.",
                   "Toast the English muffin and spread it with the jam. Peel the orange."],
        "ingredients": [(EW, 200, "6 large egg whites"), (TOMATO, 60, "1/2 tomato"), (RED_PEP, 40, "1/4 pepper"),
                        (ONION, 30, "3 Tbsp"), ("Mushrooms, canned, drained solids", 50, "1/3 cup canned"),
                        (MOZZ, 28, "1 oz nonfat mozzarella"), ("Spices, basil, dried", 0.3, "1/4 tsp"),
                        ("English muffins, plain, enriched, with ca prop (includes sourdough)", 57, "1 muffin"),
                        ("Jams and preserves", 15, "1 Tbsp"), ("Oranges, raw, all commercial varieties", 140, "1 medium"),
                        (SALT, 0.5, "pinch"), (PEP, 0.1, "pinch"), (W, 30, "2 Tbsp")],
    },
    {
        "kind": "meal", "name": "Black Bean & Sweet Potato Corn-Tortilla Tacos",
        "serves": 1, "serving": "2 tacos",
        "method": [SCRUBN + "Dice the sweet potato and simmer it in the water, covered, 10 min until tender. Add the black beans with their liquid and the chili powder and simmer 3 min, mashing lightly.",
                   "Warm the tortillas in a dry skillet. Fill with the bean mix, diced tomato and onion, mozzarella, salsa and sour cream, then squeeze on the lime."],
        "ingredients": [("Tortillas, ready-to-bake or -fry, corn", 52, "2 corn tortillas (6-inch)"), (BLACKB, 130, "1/2 cup canned, with liquid"),
                        ("Sweet potato, raw, unprepared", 150, "1 small"), (TOMATO, 60, "1/2 tomato"), (ONION, 20, "2 Tbsp"),
                        (SALSA, 60, "1/4 cup jarred"), (FFSC, 30, "2 Tbsp fat-free sour cream"), (MOZZ, 20, "2 Tbsp shredded nonfat mozzarella"),
                        ("Spices, chili powder", 0.5, "1/4 tsp"), (LIME, 10, "2 tsp bottled"), (W, 120, "1/2 cup")],
    },
    {
        "kind": "meal", "name": "Pork Tenderloin with Cinnamon Apples & Roasted Red Potatoes",
        "serves": 1, "serving": "whole plate",
        "method": [SCRUBN + "Halve the potatoes, toss with half the salt and the garlic powder, and roast on parchment at 425 °F for 30 min.",
                   "Rub the pork with the thyme, pepper and the rest of the salt. Roast it alongside for the last 18–22 min, until 145 °F, then rest 3 min.",
                   "Meanwhile simmer the sliced apple with the brown sugar, cinnamon and water, covered, 8 min until soft. Spoon over the sliced pork."],
        "ingredients": [("Pork, fresh, loin, tenderloin, separable lean only, raw", 100, "3.5 oz raw tenderloin"),
                        ("Potatoes, red, flesh and skin, raw", 200, "3 small red potatoes"), ("Apples, raw, with skin", 150, "1 small apple"),
                        ("Sugars, brown", 5, "1 tsp"), ("Spices, cinnamon, ground", 0.3, "1/8 tsp"), ("Spices, thyme, dried", 0.3, "1/4 tsp"),
                        ("Spices, garlic powder", 0.5, "scant 1/4 tsp"), (PEP, 0.2, "pinch"), (SALT, 1, "scant 1/4 tsp"), (W, 60, "1/4 cup")],
    },
    {
        "kind": "meal", "name": "Blackened Pollock with Rice & Sweet Corn",
        "serves": 1, "serving": "whole plate",
        "method": ["Simmer the rice in 3/4 cup of the water, covered, 18 min.",
                   "Mix the paprika, garlic powder, onion powder, thyme, cayenne and salt and press them onto the pollock. Sear in a very hot dry nonstick skillet, 3–4 min per side, until it flakes and reaches 145 °F. Sprinkle with the lemon juice.",
                   "Heat the canned corn in its liquid and serve everything together."],
        "ingredients": [("Fish, pollock, Alaska, raw (may have been previously frozen)", 150, "5 oz pollock fillet"),
                        (RICE, 60, "1/3 cup raw"), (CORN, 125, "1/2 cup canned, with liquid"), ("Spices, paprika", 0.8, "1/3 tsp"),
                        ("Spices, garlic powder", 0.5, "scant 1/4 tsp"), ("Spices, onion powder", 0.5, "scant 1/4 tsp"),
                        ("Spices, thyme, dried", 0.2, "pinch"), ("Spices, pepper, red or cayenne", 0.1, "pinch"),
                        (SALT, 0.8, "pinch"), (LEMON, 10, "2 tsp bottled"), (W, 180, "3/4 cup")],
    },
    {
        "kind": "meal", "name": "Hearty Lentil-Vegetable Soup with French Bread",
        "serves": 4, "serving": "~2 cups soup + 1 slice bread (1/4 of batch)",
        "method": [SCRUBN + "Dice the carrots, potatoes and onion. Soften the onion and garlic in 1/4 cup of the listed broth for 4 min (no oil).",
                   "Add the rinsed dry lentils, carrots, potatoes, canned tomatoes with juice, cumin, thyme, salt and the rest of the broth. Simmer, covered, 30–35 min until the lentils are soft.",
                   "Stir in the drained canned spinach and heat 3 min. Serve each bowl with one 50 g slice of the bread."],
        "ingredients": [("Lentils, raw", 200, "1 cup dry"), ("Carrots, raw", 150, "2 medium"), (RUSSET, 300, "2 small"),
                        (ONION, 150, "1 medium"), (GARLIC, 12, "4 cloves"),
                        ("Tomatoes, red, ripe, canned, packed in tomato juice, no salt added", 411, "1 can (14.5 oz)"),
                        ("Spinach, canned, regular pack, drained solids", 150, "1 can (13.5 oz), drained"),
                        ("Spices, cumin seed", 1, "1/2 tsp ground cumin"), ("Spices, thyme, dried", 0.5, "1/2 tsp"),
                        (SALT, 2, "1/3 tsp"), (BROTH, 1000, "4 cups reduced-sodium chicken broth"),
                        ("Bread, french or vienna (includes sourdough)", 200, "4 slices (50 g each)")],
    },
    {
        "kind": "meal", "name": "Chicken & White Bean Chili",
        "serves": 4, "serving": "~1 3/4 cups (1/4 of pot)",
        "method": ["Soften the onion and garlic in 1/4 cup of the listed broth for 4 min (no oil).",
                   "Add the diced chicken, cumin and oregano and stir 2 min. Add the beans with their liquid, the green chiles, corn and the rest of the broth. Simmer, covered, 20 min, until the chicken reaches 165 °F.",
                   "Stir in the lime juice. Top each bowl with 2 Tbsp of the sour cream."],
        "ingredients": [(CHICKEN, 280, "10 oz raw chicken breast"), ("Beans, white, mature seeds, canned", 425, "1 can (15 oz), with liquid"),
                        (ONION, 150, "1 medium"), (GARLIC, 12, "4 cloves"),
                        ("Peppers, hot chili, green, canned, pods, excluding seeds, solids and liquids", 115, "1 can (4 oz) green chiles"),
                        (CORN, 200, "1 cup canned, with liquid"), ("Spices, cumin seed", 2, "1 tsp ground cumin"),
                        ("Spices, oregano, dried", 0.5, "1/2 tsp"), (BROTH, 720, "3 cups reduced-sodium chicken broth"),
                        (LIME, 15, "1 Tbsp bottled"), (FFSC, 120, "1/2 cup fat-free sour cream")],
    },
    {
        "kind": "meal", "name": "Lentil Bolognese Spaghetti",
        "serves": 4, "serving": "~2 cups (1/4 of batch)",
        "method": [SCRUBN + "Finely dice the carrot and onion and water-sauté them with the garlic in 1/4 cup of the water for 5 min.",
                   "Add the dry lentils, crushed tomatoes, oregano, basil, sugar, salt and the rest of the water. Simmer, partly covered, 30 min, stirring, until the lentils are tender and the sauce is thick.",
                   "Boil the spaghetti per the package and drain (that water is not counted). Divide it into 4, top with the sauce and 20 g mozzarella each."],
        "ingredients": [("Lentils, raw", 150, "3/4 cup dry"), (PASTA, 300, "10.5 oz dry spaghetti"),
                        ("Tomatoes, crushed, canned", 800, "1 can (28 oz)"), ("Carrots, raw", 100, "1 large"),
                        (ONION, 150, "1 medium"), (GARLIC, 12, "4 cloves"), ("Spices, oregano, dried", 1, "1 tsp"),
                        ("Spices, basil, dried", 1, "1 tsp"), ("Sugars, granulated", 4, "1 tsp"), (SALT, 2, "1/3 tsp"),
                        (W, 480, "2 cups"), (MOZZ, 80, "3/4 cup shredded nonfat mozzarella")],
    },
    {
        "kind": "meal", "name": "Ginger Scallop & Vegetable Rice (no oil)",
        "serves": 1, "serving": "1 large bowl",
        "method": ["Simmer the rice in 3/4 cup of the water, covered, 18 min.",
                   SCRUBN + "Slice the red pepper, carrot and zucchini. Water-sauté them with the ginger and garlic and the drained bamboo shoots in 2 Tbsp of the water, 4 min.",
                   "Add the scallops and cook 2 min per side, until opaque and 145 °F. Stir the shoyu, sugar, cornstarch and the last 2 Tbsp of water together, pour it in, and boil 1 min until glossy. Serve over the rice."],
        "ingredients": [("Mollusks, scallop, mixed species, raw", 150, "5 oz sea scallops"), (RICE, 70, "1/3 cup + 1 Tbsp raw"),
                        (RED_PEP, 80, "1/2 pepper"), ("Carrots, raw", 60, "1 small"), (ZUC, 80, "1/2 small"),
                        ("Bamboo shoots, canned, drained solids", 60, "1/3 cup canned"), ("Ginger root, raw", 6, "1 Tbsp grated"),
                        (GARLIC, 6, "2 cloves"), ("Soy sauce made from soy and wheat (shoyu), low sodium", 16, "1 Tbsp low-sodium"),
                        ("Sugars, granulated", 4, "1 tsp"), ("Cornstarch", 6, "2 tsp"), (W, 240, "3/4 cup + 4 Tbsp")],
    },
    {
        "kind": "meal", "name": "Banana-Cinnamon Oatmeal with Skim Milk (breakfast)",
        "serves": 1, "serving": "1 bowl",
        "method": ["Bring the skim milk, water and salt to a simmer. Stir in the oats and cook 5 min (old-fashioned) or 1–2 min (quick), stirring.",
                   "Stir in the cinnamon and brown sugar and top with the sliced banana."],
        "ingredients": [("Cereals, oats, regular and quick, not fortified, dry", 25, "1/3 cup dry oats (25 g)"), (SKIM, 240, "1 cup"),
                        (W, 60, "1/4 cup"), ("Bananas, raw", 100, "1 small banana"), ("Spices, cinnamon, ground", 0.5, "1/4 tsp"),
                        ("Sugars, brown", 6, "1 1/2 tsp"), (SALT, 0.3, "pinch")],
    },
    {
        "kind": "meal", "name": "Egg-White & Tomato Breakfast Bagel with a Pear",
        "serves": 1, "serving": "1 bagel + 1 pear",
        "method": ["Scramble the egg whites with the diced onion, salt and pepper in a nonstick pan until fully set (160 °F).",
                   SCRUBN + "Toast the bagel, spread it with the cream cheese, and fill with the eggs and sliced tomato. Serve with the whole pear."],
        "ingredients": [("Bagels, plain, enriched, with calcium propionate (includes onion, poppy, sesame)", 95, "1 medium plain bagel"),
                        ("Cheese, cream, fat free", 30, "2 Tbsp fat-free cream cheese"), (EW, 100, "3 large egg whites"),
                        (TOMATO, 50, "2 slices"), (ONION, 15, "1 Tbsp"), (SALT, 0.3, "pinch"), (PEP, 0.1, "pinch"),
                        ("Pears, raw", 170, "1 medium pear")],
    },
    {
        "kind": "meal", "name": "Loaded Baked Potato Dinner",
        "serves": 1, "serving": "1 large potato + toppings + green beans",
        "method": [SCRUBN + "Pierce the potato and bake at 425 °F for 50–60 min until soft.",
                   "Heat the black beans and the corn, each with its canning liquid (both are counted with liquid), and the chili powder for 4–5 min, until most of the liquid cooks off. Heat the green beans separately.",
                   "Split the potato and top it with the beans, salsa, mozzarella and sour cream. Serve the green beans on the side."],
        "ingredients": [(RUSSET, 300, "1 large russet"), (BLACKB, 130, "1/2 cup canned, with liquid"), (CORN, 60, "1/4 cup canned, with its liquid"),
                        (SALSA, 60, "1/4 cup jarred"), (MOZZ, 30, "1/4 cup shredded nonfat mozzarella"), (FFSC, 40, "2 1/2 Tbsp fat-free sour cream"),
                        ("Spices, chili powder", 0.3, "1/8 tsp"), (GBEANS, 100, "2/3 cup canned, drained")],
    },
    {
        "kind": "meal", "name": "Chicken Noodle Soup",
        "serves": 4, "serving": "~2 cups (1/4 of pot)",
        "method": [SCRUBN + "Dice the carrots, celery and onion. Simmer them with the garlic, thyme and pepper in the broth, covered, 10 min.",
                   "Add the diced chicken and simmer 10 min, until it reaches 165 °F. Add the dry pasta and simmer 8–10 min until tender. Stir in the parsley."],
        "ingredients": [(CHICKEN, 280, "10 oz raw chicken breast"), (PASTA, 120, "1 1/2 cups dry egg-free noodles or rotini (120 g)"),
                        ("Carrots, raw", 150, "2 medium"), ("Celery, raw", 100, "2 stalks"), (ONION, 150, "1 medium"),
                        (GARLIC, 8, "3 cloves"), ("Spices, thyme, dried", 0.5, "1/2 tsp"), ("Spices, parsley, dried", 1, "1 Tbsp"),
                        (PEP, 0.3, "1/8 tsp"), (BROTH, 1440, "6 cups reduced-sodium chicken broth")],
    },
    {
        "kind": "meal", "name": "Oven 'Fish & Chips' with Peas and Yogurt Tartar Sauce",
        "serves": 1, "serving": "whole plate",
        "method": [SCRUBN + "Cut the potato into wedges, toss with the paprika and half the salt, and bake on parchment at 425 °F for 30–35 min, turning once.",
                   "Dip the haddock in the beaten egg white, then press on the crushed corn flakes. Bake on parchment for the last 12–15 min, until it flakes and reaches 145 °F.",
                   "Stir the yogurt, relish and lemon juice together for the tartar sauce. Heat the drained peas with the rest of the salt."],
        "ingredients": [("Fish, haddock, raw", 170, "6 oz haddock fillet"), (EW, 33, "1 large egg white"),
                        ("Cereals ready-to-eat, KELLOGG, KELLOGG'S Corn Flakes", 20, "3/4 cup, crushed"), (RUSSET, 300, "1 large russet"),
                        ("Spices, paprika", 0.3, "1/8 tsp"), (SALT, 1, "scant 1/4 tsp"), (GREEK, 40, "2 1/2 Tbsp nonfat Greek yogurt"),
                        ("Pickle relish, sweet", 15, "1 Tbsp"), (LEMON, 5, "1 tsp bottled"),
                        ("Peas, green, canned, drained solids, rinsed in tap water", 80, "1/2 cup canned, drained")],
    },
    # =============================================================== SNACKS / DESSERTS / DRINKS (≤ 1 g)
    {
        "kind": "snack", "name": "Cinnamon-Sugar Air-Popped Popcorn",
        "serves": 1, "serving": "~2 1/2 cups popped",
        "method": ["Air-pop the kernels (no oil). Mist with the water from a clean spray bottle while tossing, then toss with the sugar, cinnamon and salt."],
        "ingredients": [("Snacks, popcorn, air-popped", 18, "~2 1/2 cups popped"), ("Sugars, granulated", 4, "1 tsp"),
                        ("Spices, cinnamon, ground", 0.3, "1/8 tsp"), (SALT, 0.3, "pinch"), (W, 5, "1 tsp, misted")],
    },
    {
        "kind": "snack", "name": "Pretzels with Honey-Mustard Yogurt Dip",
        "serves": 1, "serving": "~3/4 oz pretzels + 3 Tbsp dip",
        "method": ["Stir the yogurt, mustard and honey together. Serve with the pretzels."],
        "ingredients": [("Snacks, pretzels, hard, plain, salted", 22, "~3/4 oz (about 10 small twists)"), (GREEK, 40, "2 1/2 Tbsp nonfat Greek yogurt"),
                        ("Mustard, prepared, yellow", 3, "1/2 tsp"), ("Honey", 7, "1 tsp pasteurized honey")],
    },
    {
        "kind": "snack", "name": "Apple Slices with Maple-Cinnamon Yogurt Dip",
        "serves": 1, "serving": "1 apple + 1/3 cup dip",
        "method": [SCRUBN + "Slice the apple. Stir the yogurt, maple syrup and cinnamon together for dipping."],
        "ingredients": [("Apples, raw, with skin", 180, "1 medium apple"), (GREEK, 85, "1/3 cup nonfat Greek yogurt"),
                        ("Syrups, maple", 10, "2 tsp"), ("Spices, cinnamon, ground", 0.3, "1/8 tsp")],
    },
    {
        "kind": "snack", "name": "Rice Cakes with Fat-Free Cream Cheese & Jam",
        "serves": 1, "serving": "2 rice cakes",
        "method": ["Spread the rice cakes with the cream cheese, then the jam."],
        "ingredients": [("Snacks, rice cakes, brown rice, plain, unsalted", 18, "2 plain rice cakes"),
                        ("Cheese, cream, fat free", 20, "4 tsp fat-free cream cheese"), ("Jams and preserves", 15, "1 Tbsp")],
    },
    {
        "kind": "snack", "name": "Tomato & Dried-Basil Bruschetta",
        "serves": 1, "serving": "2 small toasts",
        "method": [SCRUBN + "Dice the tomato and mix it with the minced garlic, basil, balsamic and salt. Toast the bread slices and spoon the tomato on top."],
        "ingredients": [("Bread, french or vienna (includes sourdough)", 30, "2 thin baguette slices"), (TOMATO, 80, "1 small tomato"),
                        (GARLIC, 2, "1/2 clove"), ("Spices, basil, dried", 0.2, "pinch"), ("Vinegar, balsamic", 5, "1 tsp"), (SALT, 0.2, "pinch")],
    },
    {
        "kind": "snack", "name": "Baked Corn-Tortilla Chips with Salsa",
        "serves": 1, "serving": "8 chips + 1/4 cup salsa",
        "method": ["Cut the tortilla into 8 wedges, mist with the lime juice, sprinkle with the salt, and bake on parchment at 375 °F for 8–10 min until crisp. Serve with the salsa."],
        "ingredients": [("Tortillas, ready-to-bake or -fry, corn", 26, "1 corn tortilla (6-inch)"), (SALSA, 60, "1/4 cup jarred"),
                        (LIME, 3, "1/2 tsp bottled"), (SALT, 0.2, "pinch")],
    },
    {
        "kind": "snack", "name": "Mandarin Cottage-Cheese Cup",
        "serves": 1, "serving": "1 cup",
        "method": ["Spoon the cottage cheese into a bowl and top with the mandarins and a little of their juice."],
        "ingredients": [("Cheese, cottage, nonfat, uncreamed, dry, large or small curd", 113, "1/2 cup nonfat cottage cheese"),
                        ("Tangerines, (mandarin oranges), canned, juice pack", 90, "1/2 cup canned, with juice")],
    },
    {
        "kind": "snack", "name": "Cucumber-Tomato Salad with Fat-Free Italian",
        "serves": 1, "serving": "~1 1/2 cups",
        "method": [SCRUBN + "Slice the cucumber, tomato and onion and toss with the dressing and oregano."],
        "ingredients": [("Cucumber, with peel, raw", 150, "1 small cucumber"), (TOMATO, 120, "1 medium tomato"), (ONION, 20, "2 Tbsp"),
                        ("Salad dressing, italian dressing, fat-free", 30, "2 Tbsp fat-free Italian"), ("Spices, oregano, dried", 0.2, "pinch")],
    },
    {
        "kind": "dessert", "name": "Chocolate Pudding Parfait with Strawberries",
        "serves": 1, "serving": "1 parfait",
        "method": ["Layer the pudding with the canned strawberries, weighed and eaten WITH their syrup (fruit and syrup are counted together; do not drain)."],
        "ingredients": [("Puddings, chocolate, ready-to-eat, fat free", 113, "1 fat-free chocolate pudding cup (4 oz)"),
                        ("Strawberries, canned, heavy syrup pack, solids and liquids", 80, "1/3 cup canned")],
    },
    {
        "kind": "dessert", "name": "Banana Split with Fat-Free Ice Cream",
        "serves": 1, "serving": "1 banana split",
        "method": ["Split the peeled banana lengthwise. Top with the ice cream (a sealed commercial carton, not soft-serve) and the crushed pineapple with its juice, and drizzle with the syrup."],
        "ingredients": [("Ice creams, vanilla, fat free", 66, "1/2 cup fat-free vanilla"), ("Bananas, raw", 100, "1 small banana"),
                        ("Pineapple, canned, juice pack, solids and liquids", 60, "1/4 cup crushed, with juice"),
                        ("Syrups, chocolate, HERSHEY'S Genuine Chocolate Flavored Lite Syrup", 15, "1 Tbsp lite chocolate syrup")],
    },
    {
        "kind": "dessert", "name": "Angel Food Cake with Peaches & Vanilla Yogurt Cream",
        "serves": 1, "serving": "1 slice + topping",
        "method": ["Stir the yogurt, sugar and vanilla together. Top the cake slice with the peaches and the yogurt cream."],
        "ingredients": [("Cake, angelfood, dry mix, prepared", 50, "1/12 of a cake"), ("Peaches, canned, juice pack, solids and liquids", 120, "1/2 cup canned"),
                        (GREEK, 40, "2 1/2 Tbsp nonfat Greek yogurt"), ("Sugars, granulated", 4, "1 tsp"), ("Vanilla extract", 1, "1/4 tsp")],
    },
    {
        "kind": "dessert", "name": "Frozen Banana-Cocoa 'Nice Cream'",
        "serves": 1, "serving": "~3/4 cup",
        "method": ["Peel and slice the banana and freeze it 3 h. Blend with the cocoa, skim milk and maple syrup until creamy."],
        "ingredients": [("Bananas, raw", 120, "1 medium banana"), ("Cocoa, dry powder, unsweetened", 3, "1 1/2 tsp"),
                        (SKIM, 30, "2 Tbsp"), ("Syrups, maple", 10, "2 tsp")],
    },
    {
        "kind": "dessert", "name": "Warm Cinnamon Baked Pear with Fat-Free Ice Cream",
        "serves": 1, "serving": "1 pear + 1/2 cup ice cream",
        "method": [SCRUBN + "Halve and core the pear, sprinkle it with the brown sugar and cinnamon, and bake covered at 375 °F for 25–30 min. Serve warm with the ice cream."],
        "ingredients": [("Pears, raw", 170, "1 medium pear"), ("Sugars, brown", 5, "1 tsp"), ("Spices, cinnamon, ground", 0.5, "1/4 tsp"),
                        ("Ice creams, vanilla, fat free", 66, "1/2 cup fat-free vanilla")],
    },
    {
        "kind": "drink", "name": "Skim Hot Cocoa", "e_status": "NOT IMPORTED (E skip): same ingredients as single-serve-cocoa-vanilla-milk (Agent D, D33, posted first); see E audit/specs/batch10_B_v2.py line 798. Not a published page.",
        "serves": 1, "serving": "1 mug (1 cup)",
        "method": ["Whisk the cocoa and sugar with 2 Tbsp of the milk to a paste, add the rest of the milk and heat until steaming. Stir in the vanilla."],
        "ingredients": [("Cocoa, dry powder, unsweetened", 5, "1 Tbsp (level)"), (SKIM, 240, "1 cup"), ("Sugars, granulated", 12, "1 Tbsp"),
                        ("Vanilla extract", 1, "1/4 tsp")],
    },
    {
        "kind": "drink", "name": "Peach-Banana Yogurt Smoothie",
        "serves": 1, "serving": "~1 1/2 cups",
        "method": ["Blend the peaches with their juice, the peeled banana, skim milk, yogurt and ice until smooth."],
        "ingredients": [("Peaches, canned, juice pack, solids and liquids", 120, "1/2 cup canned, with juice"), ("Bananas, raw", 60, "1/2 banana"),
                        (SKIM, 120, "1/2 cup"), (GREEK, 60, "1/4 cup nonfat Greek yogurt"), ("Beverages, water, tap, municipal", 60, "1/2 cup ice")],
    },
]
