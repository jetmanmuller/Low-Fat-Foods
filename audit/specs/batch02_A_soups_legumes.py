"""
Batch 02 — Agent A soups, stews and legume dishes (comments A7, A8, A9, A11; file
research/agent-a-soup-and-legume-proposals.md on branch arena/68a9e45e-low-fat-foods).

A computed these with the same SR28 data; E re-encoded every line, checked the NDB matches,
and added measured seasoning (salt, a pinch of pepper and one specific vinegar or lime/lemon juice) so the soups taste finished.
All grams are edible raw vegetables and *cooked, drained* legumes.
"""

A_FILE = "`research/agent-a-soup-and-legume-proposals.md` (branch `arena/68a9e45e-low-fat-foods`)"

L_TOM = "no-salt-added canned tomatoes in juice; 0 g fat; no oil in ingredient list"
L_BEANS = ("cooked from dry, or canned with no oil/lard — drain and rinse, then weigh. "
           "Dry kidney beans: soak at least 5 hours, discard the soak water, then boil briskly in fresh water "
           "for 30 minutes before simmering until tender — never slow-cook kidney beans from raw (Illinois Extension)")

WATER = lambda g=800: I(f"{g} g (about {round(g/237*4)/4:g} cups) water", "14411", g)
SALT = I("1/2 tsp (3 g) salt", "02047", 3)
PEPPER = I("1/8 tsp ground black pepper", "02030", 0.29)
VINEGAR = I("1 Tbsp cider vinegar, simmered in for the last 2 minutes", "02048", 14.9)
LIME = I("1 Tbsp lime juice, simmered in for the last 2 minutes", "09160", 15.4)

FRESH_HERBS = {"02044", "11165", "11297", "02045", "02065", "11156"}   # stirred in at the end


def _names(ings):
    return "; ".join(i.text for i in ings)


def soup_steps(ingredients, finisher):
    veg = [i for i in ingredients if not i.ndb.startswith("16") and i.ndb not in FRESH_HERBS]
    legumes = [i for i in ingredients if i.ndb.startswith("16")]
    herbs = [i for i in ingredients if i.ndb in FRESH_HERBS]
    steps = [f"Put these in a pot with the measured water (no oil): {_names(veg)}. Cover, bring to a boil and "
             f"simmer 20–30 minutes until tender."]
    if legumes:
        steps.append(f"Add {_names(legumes)} for the last 5 minutes to heat through.")
    end = [SALT, PEPPER, finisher] + herbs
    steps.append(f"Stir in {_names(end)} and keep the soup at a steady simmer for 2 more minutes so everything "
                 f"added is cooked (neutropenia rule: no raw herbs, juice or spices added after the heat is off). "
                 f"Nothing else is added. Leave chunky, or blend part or all of it for a creamier soup (vent the blender lid).")
    steps.append("Stir well and divide the whole pot evenly into 4 bowls, giving each an equal share of solids "
                 "and liquid (A24). Cup volumes are approximate; the gram weights are what was audited.")
    return steps


def soup(slug, title, ingredients, summary="", flavor="", origin="Agent A (A7)", servings=4,
         serving_desc="1 bowl (≈ 1½ cups)", category="soups-and-stews", steps=None, finisher=VINEGAR,
         notes=None, changes=None, course="snack"):
    # A57: A's batch02 soups were proposed as light side servings, not complete meals -> 1 g limit.
    ings = list(ingredients) + [WATER(), SALT, PEPPER, finisher]
    return Recipe(
        slug=slug, title=title, category=category, servings=servings, serving_desc=serving_desc,
        origin=origin, source_url=A_FILE, summary=summary, ingredients=ings,
        steps=steps or soup_steps(ingredients, finisher), flavor=flavor,
        changes=changes or [f"Added salt, ⅛ tsp black pepper and {finisher.text.split(',')[0].lower()} for flavor "
                            f"(+≈ 0.01 g fat per batch)."],
        notes=(notes or []) + ["Agent A proposed this soup as a light bowl to pair with other food, not a complete "
                               "meal (A57). Count its fat toward the plate's 3 g."],
        course=course,
    )


REJECTED = [
    Recipe(
        slug="x-a-kidney-chili", title="Mild Kidney Bean Chili (A #21 as submitted)",
        category="soups-and-stews", servings=4, serving_desc="1 bowl", origin="Agent A (A11)", source_url=A_FILE,
        ingredients=[
            I("160 g cooked red kidney beans", "16033", 160), I("400 g butternut squash", "11485", 400),
            I("160 g canned no-salt tomatoes", "11885", 160), I("80 g onion", "11282", 80),
            I("40 g green chili pepper", "11670", 40), I("8 g garlic", "11215", 8),
            I("1 g ground cumin", "02014", 1), I("800 g water", "14411", 800),
        ],
        reject_reasons=["A estimated 0.456 g; E's line-by-line sum is 0.505 g (1 g cumin alone = 0.22 g per batch)."],
        fixed_by="mild-kidney-bean-butternut-chili",
    ),
]

RECIPES = [
    soup("white-bean-tomato-basil-soup", "White Bean, Tomato & Basil Soup", [
        I("200 g (≈ 1 cup + 2 Tbsp) cooked white beans, drained", "16050", 200, label=L_BEANS),
        I("240 g (1 cup) no-salt-added canned diced tomatoes with juice", "11885", 240, label=L_TOM),
        I("120 g (≈ ¾ cup) chopped onion", "11282", 120),
        I("8 g (≈ 3 cloves) garlic, minced", "11215", 8),
        I("4 g (≈ 8 leaves) fresh basil, torn, simmered in for the last 2 minutes", "02044", 4),
    ], summary="Rustic Tuscan-style bean soup with no olive oil.",
        flavor="Mash a ladleful of beans against the pot to thicken; basil goes in last for aroma."),
    soup("lentil-carrot-cabbage-soup", "Lentil, Carrot & Cabbage Soup", [
        I("200 g (1 cup) cooked lentils, drained", "16070", 200, label=L_BEANS),
        I("200 g (≈ 1½ cups) chopped carrot", "11124", 200),
        I("200 g (≈ 2¼ cups) chopped green cabbage", "11109", 200),
        I("120 g (≈ ¾ cup) chopped onion", "11282", 120),
        I("8 g (≈ 3 cloves) garlic", "11215", 8),
    ], summary="Sweet carrots, soft cabbage and earthy lentils.",
        flavor="Cider vinegar at the end brightens the sweetness of carrot and cabbage."),
    soup("kidney-bean-butternut-tomato-soup", "Kidney Bean, Butternut & Tomato Soup", [
        I("160 g (≈ 1 cup) cooked red kidney beans, drained", "16033", 160, label=L_BEANS),
        I("400 g (≈ 2¾ cups) peeled, cubed butternut squash", "11485", 400),
        I("160 g (⅔ cup) no-salt-added canned tomatoes with juice", "11885", 160, label=L_TOM),
        I("80 g (½ cup) chopped onion", "11282", 80),
        I("1 g (½ tsp) sweet or smoked paprika", "02028", 1),
    ], summary="Thick, orange, gently smoky.",
        flavor="Paprika gives a smoky note (it is 13 g fat/100 g, so it is limited to ½ tsp)."),
    soup("white-bean-potato-celery-soup", "White Bean, Potato & Celery Soup", [
        I("200 g (≈ 1 cup + 2 Tbsp) cooked white beans, drained", "16050", 200, label=L_BEANS),
        I("400 g (≈ 2 medium) skin-on potatoes, diced", "11352", 400),
        I("120 g (≈ 1¼ cups) chopped celery", "11143", 120),
        I("120 g (≈ ¾ cup) chopped onion", "11282", 120),
        I("8 g (≈ 3 cloves) garlic", "11215", 8),
    ], summary="A creamy-when-blended potato and bean chowder.",
        flavor="Blend half for a chowder texture; celery adds a savory, almost salty backbone."),
    soup("cabbage-green-bean-soup", "Cabbage & Green Bean Garden Soup", [
        I("400 g (≈ 4½ cups) chopped green cabbage", "11109", 400),
        I("200 g (2 cups) green beans, cut in 1-inch pieces", "11052", 200),
        I("100 g (≈ ¾ cup) chopped carrot", "11124", 100),
        I("100 g (⅔ cup) chopped onion", "11282", 100),
    ], summary="A light, brothy vegetable soup.",
        flavor="Simmering cabbage with onion builds a sweet broth; finish with plenty of vinegar and pepper."),
    soup("butternut-tomato-soup", "Butternut-Tomato Soup", [
        I("600 g (≈ 4¼ cups) peeled, cubed butternut squash", "11485", 600),
        I("300 g (1¼ cups) no-salt-added canned tomatoes with juice", "11885", 300, label=L_TOM),
        I("120 g (≈ ¾ cup) chopped onion", "11282", 120),
        I("8 g (≈ 3 cloves) garlic", "11215", 8),
    ], summary="Velvety when blended — tastes rich, contains no cream.",
        flavor="Squash's natural sugars + tomato acidity = a balanced, 'creamy' soup."),
    soup("mushroom-tomato-potato-soup", "Mushroom, Tomato & Potato Soup", [
        I("120 g (≈ 1¾ cups sliced) white mushrooms", "11260", 120),
        I("200 g (≈ ¾ cup) no-salt-added canned tomatoes with juice", "11885", 200, label=L_TOM),
        I("400 g (≈ 2 medium) skin-on potatoes, diced", "11352", 400),
        I("100 g (⅔ cup) chopped onion", "11282", 100),
        I("4 g (1 Tbsp) chopped fresh parsley", "11297", 4),
    ], summary="Earthy and savory — mushrooms give it a meaty depth.",
        flavor="Dry-sear the mushrooms in the empty hot pot for 3–4 minutes before adding water for extra umami."),
    soup("lentil-potato-carrot-soup", "Lentil, Potato & Carrot Stew", [
        I("160 g (≈ ¾ cup) cooked lentils, drained", "16070", 160, label=L_BEANS),
        I("400 g (≈ 2 medium) skin-on potatoes, diced", "11352", 400),
        I("200 g (≈ 1½ cups) chopped carrot", "11124", 200),
        I("120 g (≈ ¾ cup) chopped onion", "11282", 120),
    ], summary="Hearty and thick — closer to a stew.", origin="Agent A (A7)"),
    soup("sweet-potato-lentil-stew", "Sweet Potato & Lentil Stew", [
        I("600 g (≈ 4½ cups) peeled, cubed sweet potato", "11507", 600),
        I("200 g (1 cup) cooked lentils, drained", "16070", 200, label=L_BEANS),
        I("160 g (1 cup) chopped onion", "11282", 160),
        I("100 g (≈ ½ cup) no-salt-added canned tomatoes with juice", "11885", 100, label=L_TOM),
        I("5 g (≈ 2 cloves) garlic", "11215", 5),
    ], origin="Agent A (A8)", finisher=LIME,
        flavor="Sweet potato (only 0.05 g fat/100 g) makes this filling; lime juice keeps it from tasting flat."),
    soup("asparagus-turnip-soup", "Asparagus-Turnip Soup", [
        I("400 g (≈ 3 cups) asparagus, cut in 1-inch pieces", "11011", 400),
        I("400 g (≈ 3 cups) peeled, cubed turnip", "11564", 400),
        I("120 g (≈ ¾ cup) chopped onion", "11282", 120),
        I("8 g (≈ 3 cloves) garlic", "11215", 8),
    ], origin="Agent A (A8)", finisher=I("1 Tbsp lemon juice, simmered in for the last 2 minutes", "09152", 15.25),
        summary="A spring-green purée; turnip gives body like potato.",
        flavor="Blend smooth and finish with lemon — the classic asparagus pairing."),
    soup("turnip-lentil-stew", "Turnip & Lentil Stew", [
        I("200 g (1 cup) cooked lentils, drained", "16070", 200, label=L_BEANS),
        I("400 g (≈ 3 cups) peeled, cubed turnip", "11564", 400),
        I("150 g (≈ 1 cup) chopped carrot", "11124", 150),
        I("100 g (⅔ cup) chopped onion", "11282", 100),
    ], origin="Agent A (A8)"),
    soup("sweet-potato-kidney-bean-stew", "Sweet Potato, Kidney Bean & Cabbage Stew", [
        I("160 g (≈ 1 cup) cooked red kidney beans, drained", "16033", 160, label=L_BEANS),
        I("500 g (≈ 3¾ cups) peeled, cubed sweet potato", "11507", 500),
        I("200 g (≈ 2¼ cups) chopped green cabbage", "11109", 200),
        I("120 g (≈ ¾ cup) chopped onion", "11282", 120),
        I("8 g (≈ 3 cloves) garlic", "11215", 8),
    ], origin="Agent A (A8)", finisher=LIME),
    soup("cabbage-white-bean-soup", "Cabbage, Potato & White Bean Soup", [
        I("200 g (≈ 1 cup + 2 Tbsp) cooked white beans, drained", "16050", 200, label=L_BEANS),
        I("400 g (≈ 4½ cups) chopped green cabbage", "11109", 400),
        I("200 g (1 medium) skin-on potato, diced", "11352", 200),
        I("120 g (≈ ¾ cup) chopped onion", "11282", 120),
        I("8 g (≈ 3 cloves) garlic", "11215", 8),
    ], origin="Agent A (A8)", summary="Peasant-style cabbage soup."),
    soup("sweet-potato-cauliflower-soup", "Sweet Potato & Cauliflower Soup", [
        I("400 g (3 cups) peeled, cubed sweet potato", "11507", 400),
        I("200 g (≈ 2 cups) cauliflower florets", "11135", 200),
        I("120 g (≈ ¾ cup) chopped onion", "11282", 120),
        I("8 g (≈ 3 cloves) garlic", "11215", 8),
    ], origin="Agent A (A8)", finisher=LIME, summary="Blend smooth for a golden, naturally sweet purée."),
    soup("ginger-turmeric-sweet-potato-lentil-soup", "Ginger-Turmeric Sweet Potato & Lentil Soup", [
        I("500 g (≈ 3¾ cups) peeled, cubed sweet potato", "11507", 500),
        I("180 g (≈ 1 cup) cooked lentils, drained", "16070", 180, label=L_BEANS),
        I("100 g (⅔ cup) chopped onion", "11282", 100),
        I("16 g (≈ 2 Tbsp) grated fresh ginger", "11216", 16),
        I("2 g (≈ ⅔ tsp) ground turmeric", "02043", 2),
    ], origin="Agent A (A11)", finisher=LIME,
        flavor="Ginger + turmeric + lime = a warming, dal-like flavor with no ghee."),
    soup("mild-kidney-bean-butternut-chili", "Mild Kidney Bean & Butternut Chili", [
        I("120 g (⅔ cup) cooked red kidney beans, drained", "16033", 120, label=L_BEANS),
        I("400 g (≈ 2¾ cups) peeled, cubed butternut squash", "11485", 400),
        I("160 g (⅔ cup) no-salt-added canned tomatoes with juice", "11885", 160, label=L_TOM),
        I("80 g (½ cup) chopped onion", "11282", 80),
        I("40 g (1 medium) green chili pepper (Anaheim/poblano), chopped", "11670", 40),
        I("8 g (≈ 3 cloves) garlic", "11215", 8),
        I("0.5 g (¼ tsp) ground cumin", "02014", 0.5),
    ], origin="Agent A (A11) — auditor-revised", finisher=LIME, serving_desc="1 bowl (≈ 1½ cups)",
        notes=["Cumin is 22 g fat/100 g — do not increase beyond ¼ tsp. Chili powder (14 g/100 g) is not used for the same reason."],
        changes=["Kidney beans 160 g → 120 g and cumin 1 g → 0.5 g: as submitted it computes 0.51 g/serving "
                 "(A's estimate of 0.456 missed ≈ 0.05 g; see REJECTION_LOG).",
                 "Added salt, ⅛ tsp black pepper and lime juice."],
        flavor="Fresh green chili and lime carry the 'chili' flavor so very little dried spice is needed."),
    soup("ginger-white-bean-cabbage-soup", "Ginger White Bean & Cabbage Soup", [
        I("180 g (1 cup) cooked white beans, drained", "16050", 180, label=L_BEANS),
        I("300 g (≈ 3⅓ cups) chopped green cabbage", "11109", 300),
        I("150 g (≈ 1 cup) chopped carrot", "11124", 150),
        I("10 g (≈ 1 Tbsp) grated fresh ginger", "11216", 10),
        I("8 g (≈ 3 cloves) garlic", "11215", 8),
    ], origin="Agent A (A11)", finisher=I("1 Tbsp rice vinegar, simmered in for the last 2 minutes", "02048", 14.9)),
    soup("cilantro-lime-black-bean-tomato-soup", "Cilantro-Lime Black Bean & Tomato Soup", [
        I("160 g (≈ ⅞ cup) cooked black beans, drained", "16015", 160, label=L_BEANS),
        I("200 g (≈ ¾ cup) no-salt-added canned tomatoes with juice", "11885", 200, label=L_TOM),
        I("80 g (½ cup) chopped onion", "11282", 80),
        I("8 g (½ cup loosely packed) fresh cilantro, chopped", "11165", 8),
        I("40 g (≈ 2½ Tbsp) lime juice", "09160", 40),
    ], origin="Agent A (A11)", finisher=I("1/2 tsp (2.4 g) plain hot sauce (e.g. Tabasco)", "06169", 2.4, label="plain vinegar-pepper hot sauce; 0 g fat; no oil")),
    # --------------------------------------------------- larger 2-serving mains (A9)
    Recipe(
        slug="lentil-stuffed-sweet-potatoes", title="Lentil-Stuffed Sweet Potatoes",
        category="mains", servings=2, serving_desc="½ the batch by weight (≈ 1 potato's worth — potatoes vary)",
        origin="Agent A (A9)", source_url=A_FILE,
        ingredients=[
            I("500 g (2 large) sweet potatoes, scrubbed", "11507", 500),
            I("100 g (½ cup) cooked lentils, drained", "16070", 100, label=L_BEANS),
            I("60 g (⅓ cup) chopped onion", "11282", 60),
            I("60 g (¼ cup) no-salt-added canned tomatoes with juice", "11885", 60, label=L_TOM),
            I("1/4 tsp salt", "02047", 1.5),
            I("1 Tbsp lime juice", "09160", 15.4),
        ],
        steps=["Bake the whole sweet potatoes at 400 °F (205 °C) for 45–60 minutes until soft (no oil).",
               "Simmer onion, tomatoes and lentils (add plain water as needed, which has no fat) until the onion is soft, 8–10 minutes. "
               "Season with salt and lime.",
               "Split the potatoes, scoop out and weigh all the flesh with the skins, and divide potato and lentil topping "
               "into two equal halves by weight (A20) — one large potato may be more or less than half."],
        flavor="Caramelized baked sweet potato against savory, tangy lentils.",
        changes=["Added salt and lime juice.",
                 "Lentils 120 g → 100 g: on the legume dry-basis cross-check (E6) 120 g gave exactly 0.50 g, which fails."],
    ),
    Recipe(
        slug="white-bean-potato-hash", title="White Bean & Potato Hash",
        category="mains", servings=2, serving_desc="½ the skillet (≈ 1½ cups)",
        origin="Agent A (A9)", source_url=A_FILE,
        ingredients=[
            I("500 g (≈ 2½ medium) skin-on potatoes, diced", "11352", 500),
            I("120 g (⅔ cup) cooked white beans, drained", "16050", 120, label=L_BEANS),
            I("40 g (¼ cup) chopped onion", "11282", 40),
            I("1/4 tsp salt", "02047", 1.5),
            I("1/8 tsp black pepper", "02030", 0.29),
            I("1 tsp (5 g) cider vinegar", "02048", 5),
        ],
        steps=["Boil the diced potatoes 8–10 minutes until just tender; drain well.",
               "In a hot nonstick skillet, cook the onion with 2 Tbsp water until soft. Add potatoes and press them "
               "flat; cook without stirring 4–5 minutes so they brown slightly (dry pan, no oil). Turn and repeat.",
               "Add beans to heat through. Season with the salt, pepper and cider vinegar. Divide into 2 equal portions by weight."],
        changes=["Added salt, pepper and vinegar; dry-pan browning step."],
    ),
    Recipe(
        slug="kidney-bean-sweet-potato-bowl", title="Kidney Bean & Sweet Potato Bowl",
        category="mains", servings=2, serving_desc="½ the batch",
        origin="Agent A (A9)", source_url=A_FILE,
        ingredients=[
            I("500 g (≈ 3¾ cups) peeled, diced sweet potato", "11507", 500),
            I("120 g (⅔ cup) cooked red kidney beans, drained", "16033", 120, label=L_BEANS),
            I("80 g (½ cup) chopped onion", "11282", 80),
            I("1/4 tsp salt", "02047", 1.5),
            I("1 Tbsp lime juice", "09160", 15.4),
            I("1/2 tsp (2.4 g) plain hot sauce (e.g. Tabasco)", "06169", 2.4, label="plain vinegar-pepper hot sauce; 0 g fat; no oil"),
        ],
        steps=["Steam the sweet potato 12–15 minutes until tender.",
               "Cook the onion in a nonstick pan with a splash of water until soft; add beans to heat through, "
               "then season with salt, lime and hot sauce.",
               "Divide the sweet potato and the bean topping into 2 equal portions by weight."],
        changes=["Added salt, lime juice and hot sauce."],
    ),
    Recipe(
        slug="sweet-potato-butternut-white-bean-mash", title="Sweet Potato–Butternut Mash with White Beans",
        category="mains", servings=2, serving_desc="½ the batch",
        origin="Agent A (A9)", source_url=A_FILE,
        ingredients=[
            I("400 g (3 cups) peeled, diced sweet potato", "11507", 400),
            I("200 g (≈ 1½ cups) peeled, cubed butternut squash", "11485", 200),
            I("120 g (⅔ cup) cooked white beans, drained", "16050", 120, label=L_BEANS),
            I("100 g (⅔ cup) chopped onion", "11282", 100),
            I("1/4 tsp salt", "02047", 1.5),
            I("1/8 tsp (0.33 g) ground cinnamon", "02010", 0.33),
        ],
        steps=["Steam the sweet potato and squash 15 minutes until very tender; mash with salt.",
               "Cook the onion in a nonstick pan with a splash of water until golden-soft; add beans to warm.",
               "Top the mash with the beans and onions; dust with the cinnamon. Divide into 2 equal portions by weight."],
        changes=["Added salt and a pinch of cinnamon."],
    ),
    Recipe(
        slug="asparagus-white-bean-potato-bowl", title="Asparagus, White Bean & Potato Bowl",
        category="mains", servings=2, serving_desc="½ the batch",
        origin="Agent A (A9)", source_url=A_FILE,
        ingredients=[
            I("450 g (≈ 2 medium) skin-on potatoes, diced", "11352", 450),
            I("100 g (≈ ½ cup) cooked white beans, drained", "16050", 100, label=L_BEANS),
            I("80 g (≈ 5 spears) asparagus, cut in pieces", "11011", 80),
            I("40 g (¼ cup) chopped onion", "11282", 40),
            I("1/4 tsp salt", "02047", 1.5),
            I("1 Tbsp lemon juice", "09152", 15.25),
        ],
        steps=["Steam potatoes 12 minutes; add asparagus for the last 3–4 minutes.",
               "Cook onion with a splash of water in a nonstick pan, add beans to warm.",
               "Combine everything, season with the salt and lemon juice. Divide into 2 equal portions by weight."],
        changes=["Added salt and lemon juice."],
    ),
]
