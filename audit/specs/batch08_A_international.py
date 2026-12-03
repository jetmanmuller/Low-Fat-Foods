"""
Batch 08: Agent A's internationally inspired side soups and salads (A28–A31,
`research/agent-a-international-soup-proposals.md`, branch `arena/68a9e45e-low-fat-foods`).
The three cold dishes are replaced by A's own cooked versions (A37 #2, A37 #3, A42 #1), following the
#User neutropenia update. Juices are bottled and pasteurized. Every finisher simmers for the last 2 minutes.
"""

SRC = "`research/agent-a-international-soup-proposals.md` (A28–A31) and `research/agent-a-cooked-vegetable-variants.md` (A37–A42), branch `arena/68a9e45e-low-fat-foods`"
L_TOM = "no-salt-added canned tomatoes in juice; 0 g fat; no oil in ingredient list"
L_BEANS = "cooked from dry, or canned with no oil/lard — drain and rinse, then weigh"
L_HOM = "canned white hominy, no added fat; weigh WITH its packing liquid (as audited); check sodium"
L_MILK = "fat free / skim, pasteurized, 0 g total fat"
SERV = "1/4 of the batch (a small side portion)"
WATER = lambda g=800: I(f"{g} g water", "14411", g)
DIVIDE = ("Stir well and divide the whole pot evenly into 4 bowls, giving each an equal share of solids and liquid. "
          "These are small side portions, not a complete meal.")
NOTE = "Original, oil-free variation inspired by regional flavors (A), not a claim of traditional authenticity."


def soup(slug, title, ings, late=(), finish=(), blend=False, flavor="", extra_notes=()):
    """ings: simmered from the start; late: precooked items added for the last 5 min; finish: last 2 min."""
    names = lambda xs: "; ".join(i.text for i in xs)
    steps = [f"Put the 800 g water in a pot with: {names(ings)}. Cover, bring to a boil and simmer 20–30 minutes "
             f"until every vegetable is tender (no oil)."]
    if late:
        steps.append(f"Add {names(late)} for the last 5 minutes so they heat through.")
    if finish:
        steps.append(f"Stir in {names(finish)} and keep the soup at a steady simmer for 2 more minutes, so everything "
                     f"added is cooked (neutropenia rule: nothing raw is stirred in off the heat).")
    if blend:
        steps.append("Blend until smooth (vent the blender lid).")
    steps.append(DIVIDE)
    return Recipe(slug=slug, title=title, category="soups-and-stews", servings=4, serving_desc=SERV,
                  origin="Agent A (A28–A31)", source_url=SRC,
                  ingredients=[WATER()] + list(ings) + list(late) + list(finish), steps=steps,
                  flavor=flavor, notes=[NOTE] + list(extra_notes))


RECIPES = [
    soup("cajun-no-roux-okra-soup", "Cajun-Style No-Roux Okra Soup",
         [I("200 g raw okra, sliced", "11278", 200), I("200 g no-salt-added canned tomatoes with juice", "11885", 200, label=L_TOM),
          I("100 g green bell pepper, chopped", "11333", 100), I("80 g onion, chopped", "11282", 80),
          I("100 g celery, chopped", "11143", 100), I("8 g (3 cloves) garlic, minced", "11215", 8),
          I("0.5 g (¼ tsp) dried thyme", "02042", 0.5), I("0.5 g (¼ tsp) paprika", "02028", 0.5)],
         flavor="Okra thickens the broth the way a roux would, without the flour-and-fat base; the holy trinity of onion, celery and pepper does the rest."),
    soup("pozole-style-vegetable-soup", "Pozole-Style Hominy & Tomato Soup (meatless)",
         [I("160 g no-salt-added canned tomatoes with juice", "11885", 160, label=L_TOM), I("80 g onion, chopped", "11282", 80),
          I("8 g (3 cloves) garlic, minced", "11215", 8), I("0.5 g (¼ tsp) ground cumin", "02014", 0.5)],
         late=[I("80 g canned white hominy INCLUDING its packing liquid", "20030", 80, label=L_HOM)],
         finish=[I("20 g (4 tsp) bottled lime juice (commercially pasteurized)", "09161", 20)],
         flavor="Hominy gives the chewy corn character of pozole; cumin and lime carry the flavor without meat or added oil.",
         extra_notes=["Hominy varies by brand (A31): Hill Country Fare lists 0 g fat per 130 g, Bush's 0.5 g. The generic SR28 value 0.88 g/100 g is used. Check the label."]),
    soup("ginger-turmeric-sweet-potato-dal", "Ginger-Turmeric Sweet Potato Dal",
         [I("350 g raw sweet potato, peeled and diced", "11507", 350), I("80 g onion, chopped", "11282", 80),
          I("100 g no-salt-added canned tomatoes with juice", "11885", 100, label=L_TOM),
          I("8 g fresh ginger, grated", "11216", 8), I("1 g (½ tsp) ground turmeric", "02043", 1),
          I("0.5 g (¼ tsp) ground cumin", "02014", 0.5)],
         late=[I("160 g cooked lentils, drained", "16070", 160, label=L_BEANS)],
         flavor="Turmeric, ginger and cumin bloom in the simmering water; sweet potato breaks down into a creamy dal texture."),
    soup("lebanese-lentil-lemon-cabbage-soup", "Lentil-Lemon Cabbage Soup (Lebanese-inspired)",
         [I("240 g green cabbage, shredded", "11109", 240), I("80 g onion, chopped", "11282", 80),
          I("8 g (3 cloves) garlic, minced", "11215", 8), I("0.5 g (¼ tsp) ground cumin", "02014", 0.5)],
         late=[I("160 g cooked lentils, drained", "16070", 160, label=L_BEANS)],
         finish=[I("20 g (4 tsp) bottled lemon juice (commercially pasteurized)", "09153", 20)],
         flavor="Lemon and cumin are the classic pairing with lentils; cabbage adds body and sweetness."),
    soup("west-african-sweet-potato-tomato-greens", "Sweet Potato, Tomato & Greens Stew (West African-inspired, no peanuts)",
         [I("400 g raw sweet potato, peeled and diced", "11507", 400),
          I("160 g no-salt-added canned tomatoes with juice", "11885", 160, label=L_TOM),
          I("80 g onion, chopped", "11282", 80), I("8 g fresh ginger, grated", "11216", 8)],
         finish=[I("80 g fresh spinach, chopped", "11457", 80)],
         flavor="Ginger and tomato with sweet potato echo West African stews; peanuts are not included in this audited version (adding them would need a new fat count).",
         extra_notes=["The spinach simmers 2 minutes until fully wilted. It is never served raw."]),
    soup("mediterranean-eggplant-zucchini-white-bean-soup", "Eggplant, Zucchini & White Bean Soup (Mediterranean-inspired)",
         [I("200 g eggplant, diced", "11209", 200), I("100 g zucchini, diced", "11477", 100),
          I("120 g no-salt-added canned tomatoes with juice", "11885", 120, label=L_TOM),
          I("6 g (2 cloves) garlic, minced", "11215", 6)],
         late=[I("150 g cooked white beans, drained", "16050", 150, label=L_BEANS)],
         flavor="Eggplant turns silky when simmered instead of fried in olive oil; garlic and tomato carry it."),
    soup("ginger-mushroom-cabbage-soup", "Ginger-Mushroom Cabbage Soup (East Asian-inspired)",
         [I("300 g green cabbage, shredded", "11109", 300), I("100 g white mushrooms, sliced", "11260", 100),
          I("100 g carrot, sliced", "11124", 100), I("10 g fresh ginger, sliced", "11216", 10),
          I("8 g (3 cloves) garlic, minced", "11215", 8), I("12 g (2 tsp) low-sodium soy sauce", "16424", 12)],
         flavor="Ginger, garlic and a little soy sauce make a savory broth; mushrooms add umami without meat.",
         extra_notes=["Soy sauce contains soy and wheat (allergens). Only soy sauce is used here; other soy foods are not part of this audited version."]),
    # --- the three cold A28 dishes, replaced by A's cooked versions
    Recipe(slug="cooked-garden-vegetable-soup", title="Cooked Garden Vegetable Soup (replaces cold gazpacho)",
           category="soups-and-stews", servings=4, serving_desc=SERV, origin="Agent A (A28 #7 → A37 #3)", source_url=SRC,
           ingredients=[I("240 g raw tomato, chopped", "11529", 240), I("200 g cucumber with peel, chopped", "11205", 200),
                        I("100 g green bell pepper, chopped", "11333", 100), I("60 g onion, chopped", "11282", 60),
                        I("4 g garlic", "11215", 4), I("30 g (2 Tbsp) cider vinegar", "02048", 30), WATER(400)],
           steps=["Wash the whole vegetables under running water, then chop.",
                  "Simmer all the vegetables with the vinegar and the 400 g water, covered, until everything is tender (about 20 minutes).",
                  "Blend until smooth (vent the lid). Serve hot, or chill quickly in shallow covered containers.", DIVIDE],
           notes=[NOTE, "A's cooked replacement (A37 #3) for the cold gazpacho, which was withdrawn for neutropenia."]),
    Recipe(slug="warm-cucumber-mint-skim-soup", title="Warm Cucumber-Mint Skim Milk Soup",
           category="soups-and-stews", servings=4, serving_desc=SERV, origin="Agent A (A28 #8 → A42 #1)", source_url=SRC,
           ingredients=[I("400 g pasteurized fat-free (skim) milk", "01085", 400, label=L_MILK),
                        I("240 g cucumber with peel, diced", "11205", 240), I("4 g garlic", "11215", 4),
                        I("4 g fresh spearmint", "02065", 4),
                        I("20 g (4 tsp) bottled lemon juice (commercially pasteurized)", "09153", 20), WATER(150)],
           steps=["Simmer the diced cucumber, garlic and mint in the 150 g water until tender, about 10 minutes.",
                  "Stir in the milk and lemon juice and heat until steaming throughout, stirring, without letting it scorch.",
                  "Blend if you like (vent the lid).", DIVIDE],
           notes=[NOTE, "A's cooked replacement (A42 #1) for the chilled cucumber-mint soup. Contains milk."]),
    Recipe(slug="warm-cabbage-cucumber-tomato-cilantro-lime", title="Warm Cabbage, Cucumber & Tomato with Cilantro-Lime",
           category="sides-and-salads", servings=4, serving_desc=SERV, origin="Agent A (A28 #9 → A37 #2)", source_url=SRC,
           ingredients=[I("200 g cucumber with peel, finely chopped", "11205", 200),
                        I("150 g red cabbage, finely chopped", "11112", 150), I("100 g raw tomato, chopped", "11529", 100),
                        I("4 g fresh cilantro, chopped", "11165", 4),
                        I("20 g (4 tsp) bottled lime juice (commercially pasteurized)", "09161", 20), WATER(150)],
           steps=["Wash the whole vegetables under running water and chop finely.",
                  "Simmer the cucumber, cabbage and tomato in the 150 g water, covered, until everything is tender (10–15 minutes).",
                  "Add the cilantro and lime juice and simmer 2 minutes more.", DIVIDE],
           notes=[NOTE, "A's cooked replacement (A37 #2) for the raw cabbage-cucumber salad."]),
]
