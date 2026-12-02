"""
Batch 08: Agent D's D19 treats (`research/agent-D-additional-dessert-proposals.md`, branch `arena/0df6a083-low-fat-foods`),
reviewed under the neutropenia rules.
- The mini angel cakes were not added; the existing Angel Food Cake (0.149 g) is kept as the one version of this dish.
- The apple-lemon fruit leather is not published. Home dehydrating at 140 °F is not a validated kill step (D19, D25).
"""

SRC = "`research/agent-D-additional-dessert-proposals.md` (D19), branch `arena/0df6a083-low-fat-foods`"
WASH = "Wash the whole apples (and cranberries) under running water; core and slice on a clean board."

RECIPES = [
    Recipe(slug="apple-cranberry-cornflake-crisp", title="Apple-Cranberry Corn-Flake Crisp",
           category="desserts", servings=4, serving_desc="1/4 of the dish",
           origin="Agent D (D19)", source_url=SRC,
           ingredients=[I("300 g raw apple with skin, cored and sliced", "09003", 300),
                        I("80 g fresh cranberries", "09078", 80),
                        I("20 g plain corn flakes (about ¾ cup)", "08020", 20, label="plain corn flakes (not frosted/with nuts); 0 g fat on label"),
                        I("10 g (2½ tsp) granulated sugar", "19335", 10),
                        I("0.3 g (⅛ tsp) ground cinnamon", "02010", 0.3),
                        I("40 g (2½ Tbsp) water", "14411", 40)],
           steps=[WASH,
                  "Toss the fruit, water, sugar and cinnamon in a small ungreased dish. Cover and bake at 350 °F until the apples are tender and the cranberries have burst and bubble (about 30–35 minutes).",
                  "Uncover, scatter the corn flakes evenly and bake about 5 minutes more.",
                  "Divide the fruit and topping evenly into 4 portions."],
           flavor="Tart cranberries and cinnamon apples under a crunchy corn-flake top: a crisp without butter, oats or nuts."),
    Recipe(slug="crustless-apple-pie-cups", title="Crustless Apple-Pie Cups",
           category="desserts", servings=4, serving_desc="1/4 of the dish",
           origin="Agent D (D19)", source_url=SRC,
           ingredients=[I("400 g raw apple with skin, cored and sliced", "09003", 400),
                        I("10 g (2 tsp) lemon juice", "09152", 10),
                        I("10 g (1 Tbsp) cornstarch", "20027", 10),
                        I("0.4 g (scant ¼ tsp) ground cinnamon", "02010", 0.4),
                        I("60 g (¼ cup) water", "14411", 60)],
           steps=[WASH,
                  "Mix the cold water and cornstarch, then toss with the apple, lemon juice and cinnamon.",
                  "Bake covered in an ungreased dish at 350 °F for 25–35 minutes, until the apple is tender and the filling bubbles all over.",
                  "Divide evenly into 4 cups."],
           flavor="All the apple-pie flavor (cinnamon, lemon and a glossy thickened filling) with no crust, which is where the fat in pie lives."),
]
