"""
Batch 06 (hand-entered) — Agent A's 10 oil-free vegetable sides (A25/A26:
research/agent-a-vegetable-side-proposals.md on branch arena/68a9e45e-low-fat-foods) and Agent D's
3 frozen treats (D16, issue comment). Every batch is divided into 4 equal servings.
"""

A_SIDES = "`research/agent-a-vegetable-side-proposals.md` (branch `arena/68a9e45e-low-fat-foods`)"
D16_SRC = "Agent D, issue #1 comment D16"
SPLIT = "Mix well and divide the whole batch into 4 equal portions by weight, sharing every component evenly. Nothing else is added."


def side(slug, title, ings, steps, flavor="", changes=None):
    return Recipe(slug=slug, title=title, category="sides-and-salads", servings=4,
                  serving_desc="¼ of the batch", origin="Agent A (A25)", source_url=A_SIDES,
                  ingredients=ings, steps=steps + [SPLIT], flavor=flavor,
                  changes=changes or ["None — passed as submitted."])


RECIPES = [
    side("turnip-apple-ginger-mash", "Turnip-Apple Ginger Mash", [
        I("300 g raw turnip, peeled and diced", "11564", 300),
        I("150 g raw apple with skin, cored and diced", "09003", 150),
        I("4 g (1½ tsp) grated fresh ginger", "11216", 4),
        I("400 g (1⅔ cups) water for simmering", "14411", 400),
    ], ["Simmer the turnip, apple and ginger in the water until very tender, 15–20 minutes.",
        "Drain and mash."], flavor="Apple sweetens turnip's peppery bite; ginger adds warmth."),
    side("butternut-apple-cinnamon-bake", "Butternut-Apple Cinnamon Bake", [
        I("500 g raw butternut squash, peeled and cubed", "11485", 500),
        I("200 g raw apple with skin, cored and sliced", "09003", 200),
        I("0.5 g (¼ tsp) ground cinnamon", "02010", 0.5),
    ], ["Toss everything in a baking dish (no grease), cover and bake at 375 °F until tender, 40–50 minutes."]),
    side("braised-cabbage-and-onion", "Braised Cabbage & Onion", [
        I("400 g raw green cabbage, shredded", "11109", 400),
        I("120 g raw onion, sliced", "11282", 120),
        I("40 g (2⅔ Tbsp) cider vinegar", "02048", 40),
        I("100 g (scant ½ cup) water", "14411", 100),
    ], ["Simmer everything, covered, until the cabbage is silky, 25–30 minutes, stirring now and then."],
        flavor="Long, slow braising turns cabbage and onion sweet; vinegar keeps it bright."),
    side("tomato-garlic-green-beans", "Tomato-Garlic Green Beans", [
        I("300 g raw green beans, trimmed", "11052", 300),
        I("150 g raw tomato, chopped", "11529", 150),
        I("4 g (1 large clove) garlic, minced", "11215", 4),
        I("100 g (scant ½ cup) water", "14411", 100),
    ], ["Simmer everything, covered, until the beans are tender and the tomato has collapsed into a sauce, 12–15 minutes."]),
    side("sweet-potato-pepper-lime", "Sweet Potato with Peppers & Lime", [
        I("500 g raw sweet potato, peeled and cubed", "11507", 500),
        I("60 g raw green bell pepper, diced", "11333", 60),
        I("20 g raw mild green chili, minced", "11670", 20),
        I("20 g (4 tsp) lime juice", "09160", 20),
        I("100 g (scant ½ cup) water for the peppers", "14411", 100),
    ], ["Steam the sweet potato until tender, 12–15 minutes.",
        "Soften the peppers in the water in a nonstick pan; combine with the sweet potato and stir in the lime juice."]),
    side("rosemary-garlic-turnips", "Rosemary-Garlic Roasted Turnips", [
        I("500 g raw turnips, peeled and cut in wedges", "11564", 500),
        I("0.5 g (a pinch, about ¼ tsp) dried rosemary, crushed", "02036", 0.5),
        I("8 g (2 cloves) garlic, minced", "11215", 8),
        I("100 g (scant ½ cup) water for steaming", "14411", 100),
    ], ["Steam the turnips in the water until just tender.",
        "Toss with the measured rosemary and garlic and bake on parchment at 400 °F until browned, 20–25 minutes.",
        "Dried rosemary is 15 g fat/100 g — measure it, don't shake it."]),
    side("beet-apple-lime-slaw", "Beet-Apple-Lime Slaw", [
        I("300 g raw beet, peeled and grated", "11080", 300),
        I("150 g raw apple with skin, grated", "09003", 150),
        I("20 g (4 tsp) lime juice", "09160", 20),
    ], ["Toss the grated beet and apple with the lime juice and chill."]),
    side("lentil-carrot-lime-salad", "Lentil, Carrot & Lime Salad", [
        I("150 g (¾ cup) cooked lentils, drained", "16070", 150,
          label="cooked from dry, or canned with no oil — drain and rinse, then weigh"),
        I("200 g raw carrot, grated", "11124", 200),
        I("60 g raw onion, finely chopped", "11282", 60),
        I("20 g (4 tsp) lime juice", "09160", 20),
    ], ["Toss the lentils, carrot and onion with the lime juice and chill."]),
    side("cabbage-mushroom-parsley", "Cabbage & Mushrooms with Parsley", [
        I("300 g raw green cabbage, shredded", "11109", 300),
        I("200 g raw white mushrooms, sliced", "11260", 200),
        I("6 g (2 cloves) garlic, minced", "11215", 6),
        I("4 g (2 Tbsp) fresh parsley, chopped", "11297", 4),
        I("100 g (scant ½ cup) water", "14411", 100),
    ], ["Water-sauté the cabbage, mushrooms and garlic, covered, until tender, 10–12 minutes.",
        "Stir in the parsley."]),
    side("radishes-with-dill-and-lemon", "Steamed Radishes with Dill & Lemon", [
        I("400 g raw radishes, trimmed and halved", "11429", 400),
        I("4 g (2 Tbsp) fresh dill, chopped", "02045", 4),
        I("20 g (4 tsp) lemon juice", "09152", 20),
        I("100 g (scant ½ cup) water for steaming", "14411", 100),
    ], ["Steam the radishes until tender, 8–10 minutes (they turn mild and sweet).",
        "Toss with the dill and lemon juice."]),
    # ------------------------------------------------------------- Agent D frozen treats (D16)
    Recipe(
        slug="peach-strawberry-ice", title="Peach-Strawberry Ice",
        category="desserts", servings=4, serving_desc="¼ of the batch", origin="Agent D (D16)", source_url=D16_SRC,
        ingredients=[
            I("two 106 g single-serve no-sugar-added peach fruit cups, including liquid (212 g)", "09237", 212,
              label="no-sugar-added peaches, 0 g fat"),
            I("100 g hulled raw strawberries", "09316", 100),
            I("80 g (⅓ cup) water", "14411", 80),
        ],
        steps=["Blend until smooth; freeze in a shallow dish.", "Scrape with a fork every 30–45 minutes until icy.",
               "Divide into 4 equal portions. Nothing else is added."],
        changes=["None — passed as submitted."],
    ),
    Recipe(
        slug="strawberry-milk-pops", title="Strawberry-Milk Pops",
        category="desserts", servings=4, serving_desc="1 pop (¼ of the batch)", origin="Agent D (D16)", source_url=D16_SRC,
        ingredients=[
            I("240 g (1 cup) fat-free milk", "01085", 240, label="fat free / skim, 0 g total fat"),
            I("120 g hulled raw strawberries", "09316", 120),
            I("20 g (1 Tbsp) honey", "19296", 20),
        ],
        steps=["Blend until smooth, divide equally among 4 ice-pop molds and freeze solid.",
               "Honey is added sugar and must not be given to infants under 1 year."],
        changes=["None — passed as submitted."],
    ),
    Recipe(
        slug="grape-lemon-layered-pops", title="Grape-Lemon Layered Pops",
        category="desserts", servings=4, serving_desc="1 pop (¼ of the batch)", origin="Agent D (D16)", source_url=D16_SRC,
        ingredients=[
            I("160 g (⅔ cup) 100% grape juice", "09130", 160, label="100% juice, labelled pasteurized (or shelf-stable bottled), sealed; 0 g fat"),
            I("10 g (2 tsp) lemon juice", "09152", 10),
            I("160 g (⅔ cup) water", "14411", 160),
        ],
        steps=["Mix the lemon juice with the water. Pour half of it equally into 4 molds and freeze until partly firm.",
               "Stir the rest of the lemon water into the grape juice, divide equally over the 4 molds and freeze solid."],
        changes=["None — passed as submitted."],
    ),
]
