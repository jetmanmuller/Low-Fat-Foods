"""
Batch 04 (hand-entered) — Agent C snacks/drinks (C8: recipes/agent-C-drinks-and-snacks.md @ 44265dd),
Agent D additional desserts (D11: research/agent-D-additional-dessert-proposals.md) and the
auditor-revised version of B's v2 egg-white scramble.
"""

C8_FILE = "`recipes/agent-C-drinks-and-snacks.md` (commit 44265dd, branch `arena/73aab475-low-fat-foods`)"
D11_FILE = "`research/agent-D-additional-dessert-proposals.md` (branch `arena/0df6a083-low-fat-foods`)"
B_JSON = "`research/data/agent-B-recipes.json` (commit 2d9720f, branch `arena/481f69e4-low-fat-foods`)"
L_MILK = "fat free / skim, 0 g total fat"
L_EW = "100% egg whites (carton or separated) — never whole eggs or yolk"
NO_DIP = "Eat as is — any dip, spread or topping is extra fat that is not counted here."

RECIPES = [
    # ------------------------------------------------------------- Agent C (C8)
    Recipe(
        slug="cucumber-radish-spearmint-crunch", title="Cucumber-Radish Spearmint Crunch",
        category="snacks", servings=1, serving_desc="the whole portion (≈ 185 g)",
        origin="Agent C (C8, C-S1)", source_url=C8_FILE,
        ingredients=[
            I("100 g cucumber with peel, thinly sliced", "11205", 100),
            I("75 g radishes, thinly sliced", "11429", 75),
            I("1 g fresh spearmint, minced (about 6 leaves)", "02065", 1),
            I("10 g (2 tsp) lime juice", "09160", 10),
        ],
        steps=["Wash, then thinly slice the cucumber and radishes.", "Toss with minced spearmint and lime juice; chill.",
               NO_DIP],
        changes=["None — passed as submitted."],
    ),
    Recipe(
        slug="rosemary-paprika-sweet-potato-wedges", title="Rosemary-Paprika Sweet-Potato Wedges (no oil)",
        category="snacks", servings=1, serving_desc="the whole portion (200 g raw sweet potato)",
        origin="Agent C (C8, C-S2)", source_url=C8_FILE,
        ingredients=[
            I("200 g raw sweet potato, cut into slim wedges", "11507", 200),
            I("0.3 g (a pinch, about ⅛ tsp) dried rosemary, crushed", "02036", 0.3),
            I("0.2 g (a small pinch) paprika", "02028", 0.2),
            I("30 g (2 Tbsp) water for steaming", "14411", 30),
        ],
        steps=["Steam the wedges, covered, with the water until just tender.",
               "Spread on parchment (no oil, no spray), sprinkle with the rosemary and paprika.",
               "Bake at 400 °F for 15–25 minutes, turning once, until the edges dry. They will not be crisp like fries.",
               "Dried rosemary (15 g fat/100 g) and paprika (13 g/100 g) are fatty — measure, don't shake."],
        changes=["None — passed as submitted."],
    ),
    Recipe(
        slug="apple-spearmint-lime-slush", title="Apple-Spearmint Lime Slush",
        category="drinks", servings=1, serving_desc="the whole blend (≈ 1½ cups)",
        origin="Agent C (C8, C-S3)", source_url=C8_FILE,
        ingredients=[
            I("100 g cored apple with skin, chopped", "09003", 100),
            I("1 g fresh spearmint (about 6 leaves)", "02065", 1),
            I("10 g (2 tsp) lime juice", "09160", 10),
            I("150 g water, part frozen as ice cubes", "14411", 150),
        ],
        steps=["Blend everything until slushy. Drink it all without straining."],
        changes=["None — passed as submitted."],
    ),
    Recipe(
        slug="orange-carrot-ginger-cooler", title="Whole-Orange Carrot-Ginger Cooler",
        category="drinks", servings=1, serving_desc="the whole blend (≈ 1½ cups)",
        origin="Agent C (C8, C-S4)", source_url=C8_FILE,
        ingredients=[
            I("150 g peeled orange segments (1 large orange)", "09200", 150),
            I("40 g scrubbed raw carrot, chopped", "11124", 40),
            I("2 g peeled fresh ginger (a ½-inch coin)", "11216", 2),
            I("150 g cold water", "14411", 150),
        ],
        steps=["Blend until smooth; serve cold without straining."],
        changes=["None — passed as submitted."],
    ),
    # ------------------------------------------------------------- Agent D (D11)
    Recipe(
        slug="apple-pineapple-bake", title="Apple-Pineapple Bake",
        category="desserts", servings=4, serving_desc="¼ of the batch (≈ 100 g)",
        origin="Agent D (D11)", source_url=D11_FILE,
        ingredients=[
            I("250 g raw apple with skin, cored and sliced (2 medium)", "09003", 250),
            I("150 g canned pineapple chunks in juice, weighed with the juice", "09268", 150,
              label="packed in 100% juice; 0 g fat"),
            I("0.3 g (⅛ tsp) ground cinnamon", "02010", 0.3),
        ],
        steps=["Mix in a small baking dish (no grease).", "Cover and bake at 350 °F until the apple is tender, about 30–40 minutes.",
               "Divide into 4 equal portions."],
        changes=["Apple audited **with skin** (0.17 g/100 g, the higher USDA value); peeled apple is lower."],
    ),
    Recipe(
        slug="watermelon-lime-ice", title="Watermelon-Lime Ice",
        category="desserts", servings=4, serving_desc="¼ of the batch (≈ ½ cup shaved ice)",
        origin="Agent D (D11)", source_url=D11_FILE,
        ingredients=[
            I("300 g seedless watermelon flesh (about 2 cups cubes)", "09326", 300),
            I("20 g (4 tsp) lime juice", "09160", 20),
            I("80 g (⅓ cup) water", "14411", 80),
        ],
        steps=["Blend; pour into a shallow dish and freeze.", "Scrape with a fork every 30–45 minutes until flaky.",
               "Divide into 4 portions. Remove any hard seeds — seeds are fatty."],
        changes=["None — passed as submitted. (Different from B's Watermelon-Lime Granita, which adds sugar/mint.)"],
    ),
    Recipe(
        slug="cranberry-orange-compote", title="Cranberry-Orange Compote",
        category="desserts", servings=4, serving_desc="¼ of the batch (≈ ⅓ cup)",
        origin="Agent D (D11)", source_url=D11_FILE,
        ingredients=[
            I("100 g (1 cup) fresh raw cranberries", "09078", 100),
            I("160 g (⅔ cup) 100% orange juice", "09206", 160),
            I("100 g (scant ½ cup) water", "14411", 100),
            I("20 g (5 tsp) granulated sugar", "19335", 20),
            I("0.2 g (a pinch) ground cinnamon", "02010", 0.2),
        ],
        steps=["Simmer everything until the berries burst and the sauce thickens, 10–15 minutes.",
               "Cool and divide into 4 portions. Contains added sugar."],
        changes=["Orange juice audited as fresh-squeezed (0.20 g/100 g), the highest USDA OJ value; carton OJ is lower."],
    ),
    Recipe(
        slug="strawberry-milk-gelatin", title="Strawberry Milk Gelatin",
        category="desserts", servings=4, serving_desc="¼ of the batch (≈ ⅔ cup)",
        origin="Agent D (D11)", source_url=D11_FILE,
        ingredients=[
            I("7 g (1 envelope) plain unflavored gelatin", "19177", 7, label="plain unflavored gelatin, 0 g fat"),
            I("360 g (1½ cups) fat-free milk, cold", "01085", 360, label=L_MILK),
            I("100 g hulled, chopped strawberries", "09316", 100),
            I("120 g (½ cup) water, divided", "14411", 120),
        ],
        steps=["Bloom the gelatin in 60 g cold water for 5 minutes.",
               "Add the other 60 g water, heated until hot, and stir until dissolved.",
               "Stir into the cold milk and berries, divide among 4 cups and refrigerate until set.",
               "Gelatin is animal-derived (not vegetarian)."],
        changes=["None — passed as submitted."],
    ),
    # ------------------------------------------------------------- E-revised B v2 scramble
    Recipe(
        slug="egg-white-garden-scramble", title="Egg-White Garden Scramble",
        category="breakfast", servings=1, serving_desc="1 plate (≈ 230 g)",
        origin="Agent B (B3, v2) — auditor-revised", source_url=B_JSON,
        ingredients=[
            I("½ cup (132 g) egg whites — carton or separated", "01124", 132, label=L_EW),
            I("½ cup loosely packed (15 g) baby spinach", "11457", 15),
            I("2 Tbsp (20 g) chopped onion", "11282", 20),
            I("¼ cup (45 g) chopped tomato", "11529", 45),
            I("1 Tbsp (18 g) jarred salsa", "06164", 18, label="0 g fat; no oil in the ingredient list"),
            I("2 Tbsp (30 g) water for the pan", "14429", 30),
        ],
        steps=["Heat a nonstick skillet with the water (no oil, no spray). Soften the onion 2 minutes; add spinach until wilted.",
               "Pour in the egg whites and stir gently until fully set (160 °F). Top with the tomato and salsa."],
        changes=["Audited with the **fresh egg-white** value (0.17 g/100 g) instead of USDA 01172 frozen whites = 0.00, "
                 "which is a database figure, not a guarantee (D13). B's version computed 0.57 g that way.",
                 "Spinach 30 → 15 g and tomato 90 → 45 g so it passes even with fresh whites."],
    ),
]
