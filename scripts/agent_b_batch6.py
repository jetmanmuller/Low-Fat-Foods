"""Agent B — batch 6: warm breakfasts and cooked desserts, built to NFS from the start
(audit/NEUTROPENIC_STANDARD.md, E8). Same rules and checks as batch 5:

- Weights are as purchased (dry cereal and rice, canned fruit with its juice, raw produce), so the
  number shown is the dry basis.
- Every fresh or dried fruit and every dried spice is heated in the method.
- The only items eaten uncooked are SHELF products: pasteurized skim yogurt, maple syrup, and
  canned fruit with its juice. They are listed in `nfs.raw`, and the generator checks them against
  agent_b_nfs_handling.CLASS.
- Leftovers are chilled within 2 h and eaten within 2 days. Reheat hot cereals and porridges to
  steaming (165 °F). Puddings are eaten chilled, within 2 days.
- No honey, nutmeg (36 % fat), whipped topping, eggs, oats or bread.
"""

W = "Beverages, water, tap, municipal"
SKIM = "Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim)"
YOG = "Yogurt, plain, skim milk, 13 grams protein per 8 ounce"
CIN = "Spices, cinnamon, ground"
SALT = "Salt, table"
SUGAR = "Sugars, granulated"
BROWN = "Sugars, brown"
CS = "Cornstarch"
LEMON = "Lemon juice from concentrate, canned or bottled"
VAN = "Vanilla extract"
OK = {"raw": [], "verdict": "N-OK"}

BATCH6 = [
    # ------------------------------------------------------------------ warm breakfasts
    {
        "name": "Cream of Rice with Stewed Prunes",
        "serves": 1, "serving": "1 bowl (~1 1/4 cups)",
        "method": ["Simmer the chopped prunes in 1/4 cup of the water, covered, 5 min until plump.",
                   "In a second pot, bring the rest of the water, the skim milk and the salt to a boil. Whisk in the dry Cream of Rice, lower the heat and simmer, stirring, 1–2 min until thick.",
                   "Spoon the hot prunes and their liquid on top. Eat right away."],
        "ingredients": [("Cereals, CREAM OF RICE, dry", 40, "1/4 cup dry"), ("Plums, dried (prunes), uncooked", 20, "2 prunes, chopped"),
                        (W, 180, "3/4 cup, divided"), (SKIM, 60, "1/4 cup"), (SALT, 0.3, "pinch")],
        "nfs": OK,
    },
    {
        "name": "Maple-Brown-Sugar Hot Wheat Cereal with Warm Cinnamon Pears",
        "serves": 1, "serving": "1 bowl (~1 1/2 cups)",
        "method": ["Heat the diced canned pears and their juice with the cinnamon in a small pan until bubbling, 2–3 min.",
                   "Bring the water and skim milk to a boil, whisk in the dry Malt-O-Meal Maple & Brown Sugar, and simmer, stirring, 1–2 min until thick.",
                   "Top with the hot pears. Eat right away."],
        "ingredients": [("Cereals, MALT-O-MEAL, Maple & Brown Sugar Hot Wheat Cereal, dry", 35, "3 Tbsp dry"),
                        ("Pears, canned, juice pack, solids and liquids", 120, "1/2 cup, diced, with juice"),
                        (CIN, 0.3, "1/8 tsp"), (W, 180, "3/4 cup"), (SKIM, 60, "1/4 cup")],
        "nfs": OK,
    },
    {
        "name": "Pumpkin-Pie Farina",
        "serves": 1, "serving": "1 bowl (~1 1/4 cups)",
        "method": ["Whisk the canned pumpkin, brown sugar, cinnamon, ground ginger and salt into the water and skim milk in a saucepan. Bring to a boil.",
                   "Whisk in the dry farina and simmer, stirring, 2–3 min until thick and steaming. Eat right away."],
        "ingredients": [("Cereals, farina, unenriched, dry", 35, "3 Tbsp dry"), ("Pumpkin, canned, without salt", 40, "2 1/2 Tbsp"),
                        (BROWN, 8, "2 tsp packed"), (CIN, 0.3, "1/8 tsp"), ("Spices, ginger, ground", 0.2, "pinch"),
                        (SALT, 0.3, "pinch"), (W, 120, "1/2 cup"), (SKIM, 60, "1/4 cup")],
        "nfs": OK,
    },
    {
        "name": "Ginger-Scallion Congee (plain rice porridge)",
        "serves": 1, "serving": "1 large bowl (~2 cups)",
        "method": ["Rinse the RAW rice. Simmer it with the water and the sliced ginger, partly covered, 45–60 min, stirring now and then, until the grains break down into a thick porridge. Add a splash more water from the kettle only if you must; it is not counted.",
                   "Stir in the shoyu and sliced scallion and simmer 2 min more. Eat hot."],
        "ingredients": [("Rice, white, medium-grain, raw, enriched", 50, "1/4 cup raw (weighed DRY)"), (W, 720, "3 cups"),
                        ("Ginger root, raw", 6, "1 Tbsp thin slices"), ("Soy sauce made from soy and wheat (shoyu), low sodium", 6, "1 tsp low-sodium soy sauce"),
                        ("Onions, spring or scallions (includes tops and bulb), raw", 15, "2 Tbsp sliced")],
        "nfs": OK,
    },
    {
        "name": "Maple-Cinnamon Baked Sweet Potato Breakfast Bowl",
        "serves": 1, "serving": "1 sweet potato + 1/4 cup yogurt",
        "method": ["Scrub the sweet potato, pierce it and bake at 400 °F for 45–55 min until very soft (no oil).",
                   "Split it open, sprinkle the cinnamon into the flesh and return it to the oven for 5 min, so the spice is heated.",
                   "Top with the cold pasteurized skim yogurt and drizzle with the maple syrup."],
        "ingredients": [("Sweet potato, raw, unprepared", 200, "1 medium (~7 oz raw)"), (CIN, 0.3, "1/8 tsp"),
                        (YOG, 60, "1/4 cup plain skim yogurt (pasteurized)"), ("Syrups, maple", 15, "1 Tbsp pure maple syrup")],
        "nfs": {"raw": [YOG, "Syrups, maple"], "verdict": "N-OK"},
    },
    {
        "name": "Warm Skim-Milk Rice Pudding with Raisins",
        "serves": 2, "serving": "~3/4 cup (1/2 of batch)",
        "method": ["Simmer the RAW rice in the water, covered, 10 min until the water is absorbed.",
                   "Add the skim milk, sugar, raisins, cinnamon and salt. Simmer gently, uncovered, stirring often, 20–25 min until creamy and the rice is very soft.",
                   "Stir in the vanilla. Eat warm, or chill within 2 h and eat within 2 days."],
        "ingredients": [("Rice, white, medium-grain, raw, enriched", 50, "1/4 cup raw (weighed DRY)"), (W, 120, "1/2 cup"),
                        (SKIM, 360, "1 1/2 cups"), (SUGAR, 25, "2 Tbsp"), ("Raisins, seedless", 20, "2 Tbsp"),
                        (CIN, 0.3, "1/8 tsp"), (SALT, 0.3, "pinch"), (VAN, 2, "1/2 tsp")],
        "nfs": OK,
    },
    # ------------------------------------------------------------------ cooked desserts
    {
        "name": "Warm Pineapple Tapioca",
        "serves": 4, "serving": "~1/2 cup (1/4 of batch)",
        "method": ["Soak the small pearl tapioca in the water for 30 min (the water is kept and counted).",
                   "Bring it to a boil, then simmer, stirring often, 12–15 min until the pearls are clear.",
                   "Stir in the crushed canned pineapple with its juice and the sugar and simmer 3 min more. Eat warm, or chill within 2 h and eat within 2 days."],
        "ingredients": [("Tapioca, pearl, dry", 40, "1/4 cup small pearl"), (W, 360, "1 1/2 cups"),
                        ("Pineapple, canned, juice pack, solids and liquids", 225, "1 can (8 oz) crushed, with juice"),
                        (SUGAR, 30, "2 1/2 Tbsp")],
        "nfs": OK,
    },
    {
        "name": "Stewed Prune & Apricot Compote",
        "serves": 4, "serving": "~1/3 cup (1/4 of batch)",
        "method": ["Simmer the prunes, dried apricots, water, sugar and cinnamon, covered, 15 min until plump and syrupy.",
                   "Add the bottled lemon juice and simmer 2 min more. Eat warm, or chill within 2 h and eat within 2 days."],
        "ingredients": [("Plums, dried (prunes), uncooked", 60, "6 prunes"), ("Apricots, dried, sulfured, uncooked", 60, "8 halves"),
                        (W, 240, "1 cup"), (SUGAR, 12, "1 Tbsp"), (CIN, 0.3, "1/8 tsp"), (LEMON, 5, "1 tsp bottled")],
        "nfs": OK,
    },
    {
        "name": "Cranberry-Glazed Baked Pears",
        "serves": 4, "serving": "1/2 pear + glaze",
        "method": ["Wash the pears under running water, then halve and core them on a clean board. Put them cut-side up in an ungreased dish.",
                   "Stir the whole-berry cranberry sauce with the cinnamon and water and spoon it over the pears.",
                   "Cover and bake at 375 °F for 30–40 min until the pears are tender and the glaze bubbles. Eat warm, or chill within 2 h and eat within 2 days."],
        "ingredients": [("Pears, raw", 360, "2 medium"), ("Cranberry sauce, whole, canned, OCEAN SPRAY", 140, "1/2 cup whole-berry sauce"),
                        (CIN, 0.5, "1/4 tsp"), (W, 30, "2 Tbsp")],
        "nfs": OK,
    },
    {
        "name": "Sweet Cherry Kissel (cornstarch fruit pudding)",
        "serves": 4, "serving": "~1/2 cup (1/4 of batch)",
        "method": ["Bring the canned cherries with their juice, the sugar and 1/2 cup of the water to a boil.",
                   "Whisk the cornstarch into the remaining 1/4 cup of cold water and stir it in. Boil 1 min, stirring, until thick and glossy, then stir in the bottled lemon juice.",
                   "Pour into 4 cups. Eat warm, or chill within 2 h and eat within 2 days."],
        "ingredients": [("Cherries, sweet, canned, juice pack, solids and liquids", 425, "1 can (15 oz), pitted, with juice"),
                        (SUGAR, 25, "2 Tbsp"), (CS, 24, "3 Tbsp"), (W, 180, "3/4 cup, divided"), (LEMON, 5, "1 tsp bottled")],
        "nfs": OK,
    },
    {
        "name": "Apricot-Yogurt Fool (cooked apricot, cold yogurt)",
        "serves": 4, "serving": "~2/3 cup (1/4 of batch)",
        "method": ["Simmer the canned apricots with their juice and the sugar 5 min. Whisk the cornstarch into the cold water, stir it in and boil 1 min until thick. Mash smooth.",
                   "Chill the cooked apricot in a shallow covered container (within 2 h), then fold in the cold pasteurized skim yogurt. Eat within 2 days."],
        "ingredients": [("Apricots, canned, juice pack, with skin, solids and liquids", 400, "1 can (15 oz) with juice"),
                        (SUGAR, 25, "2 Tbsp"), (CS, 8, "1 Tbsp"), (W, 30, "2 Tbsp"),
                        (YOG, 227, "1 cup plain skim yogurt (pasteurized)")],
        "nfs": {"raw": [YOG], "verdict": "N-OK"},
    },
    {
        "name": "Cinnamon-Molasses Baked Apples",
        "serves": 4, "serving": "1 apple + syrup",
        "method": ["Wash the apples under running water and core them on a clean board. Stand them in an ungreased dish.",
                   "Stir the molasses, brown sugar, cinnamon, ground ginger and water together and pour some into each apple and the rest around them.",
                   "Cover and bake at 375 °F for 40–50 min, basting once, until tender. Eat warm, or chill within 2 h and eat within 2 days."],
        "ingredients": [("Apples, raw, with skin", 720, "4 medium"), ("Molasses", 20, "1 Tbsp"), (BROWN, 18, "1 1/2 Tbsp packed"),
                        (CIN, 1, "1/2 tsp"), ("Spices, ginger, ground", 0.3, "1/8 tsp"), (W, 120, "1/2 cup")],
        "nfs": OK,
    },
]
