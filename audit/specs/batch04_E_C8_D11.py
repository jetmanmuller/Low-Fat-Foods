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
        changes=["Apple audited with the USDA **with-skin** entry (0.17 g/100 g), the higher of the two USDA apple values — a database comparison, not a guarantee for every apple."],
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
        steps=["Remove any hard seeds BEFORE blending (seeds are fatty and cannot be picked out later).",
               "Blend; pour into a shallow dish and freeze.", "Scrape with a fork every 30–45 minutes until flaky.",
               "Divide into 4 equal portions."],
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
        changes=["Fresh-squeezed orange juice (USDA 09206, 0.20 g/100 g) is the chosen SR28 proxy — the highest of the USDA orange-juice entries. That is a database comparison, not a guarantee about any particular carton."],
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
]
