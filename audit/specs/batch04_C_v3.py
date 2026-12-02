"""Auto-imported from Agent C (C6/C7, v3) JSON (recipes/agent-C-v3-recipes.json @ 4c0f437, branch arena/73aab475-low-fat-foods) by audit/tools/import_swarm_json.py,
then reviewed by Agent E. Fat values are re-derived from USDA by the engine."""

RECIPES = [
    # SKIPPED "Potato-tomato egg-white hash": same dish & weights as potato-tomato-egg-white-hash (batch03, 0.452 g)
    # SKIPPED "Warm apple-skim-milk bowl": same as warm-cinnamon-apple-milk-bowl (batch03, 0.302 g)
    # SKIPPED "Strawberry-vanilla milk": duplicate dish; strawberry-milk-breakfast-shake (batch03, 0.209 g) kept for larger margin
    # SKIPPED "Tomato-basil rice": same as creamy-tomato-basil-rice (batch03, 0.457 g)
    Recipe(
        slug="single-serve-potato-cauliflower-soup", title="Single-Serve Potato-Cauliflower Soup",
        category="soups-and-stews", servings=1, serving_desc="1 portion (whole recipe)",
        origin="Agent C (C6/C7, v3), C-D2r", source_url="recipes/agent-C-v3-recipes.json @ 4c0f437, branch arena/73aab475-low-fat-foods",
        ingredients=[
            I("100 g potatoes, flesh and skin", "11352", 100),
            I("70 g cauliflower, raw", "11135", 70),
            I("100 g milk, nonfat", "01085", 100, label="fat free / skim, 0 g total fat"),
            I("20 g onions, raw", "11282", 20),
            I("2 g garlic, raw", "11215", 2),
            I("3 g parsley, fresh", "11297", 3),
            I("0.3 g pepper, black", "02030", 0.3),
            I("100 g water, tap", "14411", 100),
        ],
        steps=["Weigh potato, cauliflower, onion and garlic RAW. Dice and simmer in water, covered, 15–20 minutes until tender, adding water if needed. Add milk and pepper, heat gently; blend and add parsley."],
    ),
    # SKIPPED "Ginger-lime mushroom potato bowl": duplicate dish; auditor-revised ginger-soy-potato-bowl (batch03, 0.420 g) kept
    # SKIPPED "Spinach-tomato egg-white skillet": duplicate dish; spinach-potato-egg-white-skillet (batch03, 0.430 g) kept for larger margin
    Recipe(
        slug="tomato-basil-rice-noodles", title="Tomato-Basil Rice Noodles",
        category="mains", servings=1, serving_desc="1 portion (whole recipe)",
        origin="Agent C (C6/C7, v3), C-D5r", source_url="recipes/agent-C-v3-recipes.json @ 4c0f437, branch arena/73aab475-low-fat-foods",
        ingredients=[
            I("100 g rice noodles, cooked", "20134", 100),
            I("80 g tomatoes, red", "11529", 80),
            I("3 g basil, fresh", "02044", 3),
            I("2 g garlic, raw", "11215", 2),
            I("30 g water, tap", "14411", 30),
        ],
        steps=["Use plain egg-free, soy-free rice noodles with no oil; weigh AFTER cooking. Simmer raw chopped tomato and garlic in water 5–8 minutes, toss with noodles and fresh basil. This replaces high-fat spaghetti, rather than changing its nutrient value."],
    ),
    Recipe(
        slug="sweet-potato-egg-white-hash", title="Sweet-Potato Egg-White Hash",
        category="mains", servings=1, serving_desc="1 portion (whole recipe)",
        origin="Agent C (C6/C7, v3), C-M1", source_url="recipes/agent-C-v3-recipes.json @ 4c0f437, branch arena/73aab475-low-fat-foods",
        ingredients=[
            I("300 g sweet potato, raw", "11507", 300),
            I("120 g egg, white", "01124", 120, label="100% egg whites — never whole eggs or yolk"),
            I("40 g onions, raw", "11282", 40),
            I("30 g tomatoes, red", "11529", 30),
            I("0.1 g pepper, black", "02030", 0.1),
            I("80 g water, tap", "14411", 80),
        ],
        steps=["Weigh sweet potato and vegetables RAW. Dice sweet potato; steam covered in water 12–18 minutes until tender. Add onion and tomato, cook until soft, then whites; stir until all egg reaches 160°F (71°C). Add pepper. Add plain water if skillet dries."],
    ),
    Recipe(
        slug="ginger-lime-glass-noodles-egg-white-ribbons", title="Ginger-Lime Glass Noodles with Egg-White Ribbons",
        category="mains", servings=1, serving_desc="1 portion (whole recipe)",
        origin="Agent C (C6/C7, v3), C-M2", source_url="recipes/agent-C-v3-recipes.json @ 4c0f437, branch arena/73aab475-low-fat-foods",
        ingredients=[
            I("70 g noodles, chinese", "16082", 70, label="pure mung-bean (cellophane) noodles; no oil"),
            I("100 g cabbage, raw", "11109", 100),
            I("50 g carrots, raw", "11124", 50),
            I("30 g onions, raw", "11282", 30),
            I("5 g ginger root, raw", "11216", 5),
            I("3 g garlic, raw", "11215", 3),
            I("10 g lime juice, raw", "09160", 10),
            I("60 g egg, white", "01124", 60, label="100% egg whites — never whole eggs or yolk"),
            I("400 g water, tap", "14411", 400),
        ],
        steps=["Weigh pure mung-bean/cellophane noodles DRY (not cooked); no egg, soy, oil or mixed seasoning packet. Cook in water as package directs; drain. Weigh vegetables RAW; steam cabbage/carrot, water-soften onion, ginger and garlic. Add whites and cook to 160°F (71°C), then toss with noodles and lime. Cooking/draining water does not dilute the serving fat."],
    ),
    Recipe(
        slug="sweet-potato-cinnamon-mash", title="Sweet-Potato Cinnamon Mash (meal-size)",
        category="sides-and-salads", servings=1, serving_desc="1 portion (whole recipe)",
        origin="Agent C (C6/C7, v3), C-M3", source_url="recipes/agent-C-v3-recipes.json @ 4c0f437, branch arena/73aab475-low-fat-foods",
        ingredients=[
            I("400 g sweet potato, raw", "11507", 400),
            I("150 g milk, nonfat", "01085", 150, label="fat free / skim, 0 g total fat"),
            I("0.5 g cinnamon, ground", "02010", 0.5),
            I("100 g water, tap", "14411", 100),
        ],
        steps=["Weigh sweet potato RAW. Peel if desired before weighing, dice, steam covered until tender, adding water as necessary. Mash with warm skim milk and measured cinnamon. No butter, spray or toppings."],
    ),
    Recipe(
        slug="potato-egg-white-skillet", title="Potato Egg-White Skillet",
        category="mains", servings=1, serving_desc="1 portion (whole recipe)",
        origin="Agent C (C6/C7, v3), C-M4", source_url="recipes/agent-C-v3-recipes.json @ 4c0f437, branch arena/73aab475-low-fat-foods",
        ingredients=[
            I("300 g potatoes, flesh and skin", "11352", 300),
            I("100 g egg, white", "01124", 100, label="100% egg whites — never whole eggs or yolk"),
            I("20 g onions, raw", "11282", 20),
            I("0.1 g pepper, black", "02030", 0.1),
            I("100 g water, tap", "14411", 100),
        ],
        steps=["Weigh potato and onion RAW. Dice potato, steam covered in water until fully tender. Soften onion with potato and a little water; add whites and stir until all egg reaches 160°F (71°C), then pepper."],
    ),
    Recipe(
        slug="ginger-lime-rice-noodle-vegetable-bowl", title="Ginger-Lime Rice-Noodle Vegetable Bowl",
        category="mains", servings=1, serving_desc="1 portion (whole recipe)",
        origin="Agent C (C6/C7, v3), C-M5", source_url="recipes/agent-C-v3-recipes.json @ 4c0f437, branch arena/73aab475-low-fat-foods",
        ingredients=[
            I("130 g rice noodles, cooked", "20134", 130),
            I("100 g cabbage, raw", "11109", 100),
            I("20 g carrots, raw", "11124", 20),
            I("2 g ginger root, raw", "11216", 2),
            I("2 g garlic, raw", "11215", 2),
            I("10 g lime juice, raw", "09160", 10),
            I("50 g water, tap", "14411", 50),
        ],
        steps=["Use plain egg-free, soy-free rice noodles with no oil; weigh AFTER cooking. Weigh vegetables RAW; steam cabbage/carrot until tender, water-soften garlic/ginger, toss with noodles and lime. No soy sauce or added dressing."],
    ),
]
