"""
Batch 01 — audit of the first swarm submissions:
  * Agent A, comment A5 (5 published AHA/ADA recipes, source-original amounts)
  * Agent C, comment C2 / file recipes/agent-C-synthesis.md (10 recipes)
  * Agent D, comment D2 / file research/agent-D-original-recipes.md (5 recipes)

Gram weights come from USDA SR28 household measures (audit/data/usda_sr28_household_weights.csv)
unless noted. `I(text, ndb, grams_in_whole_batch, label=..., banned=...)`.
"""

# ---------------------------------------------------------------------------
# Shared label conditions
# ---------------------------------------------------------------------------
L_TOM = "label 0 g total fat; ingredients only tomatoes, tomato juice, calcium chloride, citric acid (no oil)"
L_MILK = "must say fat free / skim, 0 g total fat"
L_EW = "100% egg whites (e.g. Eggland's Best 100% Egg Whites, 0 g fat per 3 Tbsp/46 g) — never whole eggs or 'egg product' with yolk"
L_SOY = "low-sodium soy sauce, 0 g fat; no sesame oil"
L_YOG = "plain nonfat (0%) yogurt; ingredients only cultured nonfat milk (+ cultures, maybe pectin)"
L_BROTH = "oil-free vegetable broth: 0 g fat AND no oil in ingredient list — or simply use water"
L_HOT = "plain vinegar-pepper hot sauce (e.g. Tabasco); no oil"

ORIGIN_A = "Agent A (A5)"
ORIGIN_C = "Agent C (C2)"
ORIGIN_D = "Agent D (D2)"

AHA_SOUP = "https://recipes.heart.org/en/recipes/tomato-basil-soup"
ADA_BASIL = "https://diabetesfoodhub.org/recipes/basil-tomatoes"
ADA_SALSA = "https://diabetesfoodhub.org/recipes/tomato-and-zucchini-salsa"
ADA_APPLE = "https://diabetesfoodhub.org/recipes/apple-pandowdy"
ADA_BANANA = "https://diabetesfoodhub.org/recipes/banana-chocolate-ice-cream"
C_FILE = "`recipes/agent-C-synthesis.md` on branch `arena/73aab475-low-fat-foods`"
D_FILE = "`research/agent-D-original-recipes.md` on branch `arena/0df6a083-low-fat-foods`"

# ---------------------------------------------------------------------------
# REJECTED AS SUBMITTED (kept so the numbers are on record)
# ---------------------------------------------------------------------------
REJECTED = [
    Recipe(
        slug="x-aha-tomato-basil-soup", title="AHA Tomato-Basil Soup (as published: 6 × 1 cup)",
        category="soups-and-stews", servings=6, serving_desc="1 cup as labelled (batch actually ≈ 300 g/serving)",
        origin=f"{ORIGIN_A} + {ORIGIN_C} (Recipe 1)", source_url=AHA_SOUP,
        ingredients=[
            I("3 cans (14.5 oz) no-salt-added diced tomatoes", "11885", 1233),
            I("2 cups fat-free milk", "01085", 490),
            I("1/2 tsp garlic powder", "02020", 1.55),
            I("1/2 tsp black pepper", "02030", 1.15),
            I("1/8 tsp salt", "02047", 0.75),
            I("1 1/2 cups chopped fresh basil + 2 Tbsp minced", "02044", 68.9),
            I("1/2 tsp baking soda", "18372", 2.3),
        ],
        reject_reasons=["AHA states 0.0 g, but 1.2 kg of canned tomatoes alone carry ≈ 3.1 g fat; "
                        "÷ 6 servings is over the line."],
        fixed_by="tomato-basil-soup",
    ),
    Recipe(
        slug="x-c-basil-tomatoes-rice", title="Basil Tomatoes over White Rice (C Recipe 3, ¾ cup rice)",
        category="mains", servings=4, serving_desc="½ cup tomatoes + ¾ cup rice",
        origin=f"{ORIGIN_C} (Recipe 3)", source_url=ADA_BASIL,
        ingredients=[
            I("2 cups diced tomatoes (2 medium, 'about 2 cups')", "11529", 360),
            I("1 tsp chopped garlic", "11215", 2.8),
            I("1 tsp dried basil", "02003", 0.7),
            I("1/8 tsp black pepper", "02030", 0.29),
            I("3 cups cooked long-grain white rice", "20045", 474),
        ],
        reject_reasons=["Rice portion (¾ cup = 0.33 g) plus tomatoes tips it just over 0.5 g."],
        fixed_by="basil-tomatoes-over-rice",
    ),
    Recipe(
        slug="x-c-egg-white-scramble", title="Spinach-Tomato Egg White Scramble (C Recipe 4 as submitted)",
        category="breakfast", servings=2, serving_desc="half the pan",
        origin=f"{ORIGIN_C} (Recipe 4)",
        ingredients=[
            I("1 cup liquid egg whites", "01124", 243),
            I("2 cups tightly packed spinach", "11457", 120),
            I("1 cup diced canned tomatoes", "11885", 240),
            I("1/2 small onion", "11282", 35),
            I("1 garlic clove", "11215", 3),
            I("1/4 tsp ground cumin", "02014", 0.53),
            I("1/4 tsp black pepper", "02030", 0.58),
            I("3 Tbsp fat-free broth", "06700", 45),
            I("lemon wedges", "09152", 12),
            I("hot sauce, 1 tsp", "06169", 4.7),
        ],
        reject_reasons=["Large vegetable load + cumin (22 g fat/100 g) + egg whites add up to ~0.8 g/serving."],
        fixed_by="spinach-tomato-egg-white-scramble",
    ),
    Recipe(
        slug="x-c-mushroom-broccoli-bowl", title="Mushroom-Broccoli Rice Bowl (C Recipe 5 as submitted)",
        category="mains", servings=2, serving_desc="half the batch",
        origin=f"{ORIGIN_C} (Recipe 5)",
        ingredients=[
            I("1 1/2 cups cooked white rice", "20045", 237),
            I("2 cups broccoli florets", "11090", 182),
            I("2 cups sliced mushrooms", "11260", 140),
            I("1 cup sliced bell pepper", "11821", 92),
            I("1 Tbsp grated ginger", "11216", 6),
            I("2 garlic cloves", "11215", 6),
            I("2 Tbsp low-sodium soy sauce", "16424", 28.4),
            I("1 Tbsp lime juice", "09160", 15.4),
            I("1 tsp honey", "19296", 7),
            I("1/4 tsp black pepper", "02030", 0.58),
            I("1/4 tsp red-pepper flakes", "02031", 0.45),
            I("1/4 cup fat-free broth", "06700", 55),
        ],
        reject_reasons=["Two servings of a ~6½-cup batch: ≈ 1.2 g fat each. Vegetables are ~0.3 g/100 g — "
                        "big plates add up."],
        fixed_by="ginger-soy-vegetable-rice-bowl",
    ),
    Recipe(
        slug="x-c-berry-yogurt-parfait", title="Berry-Yogurt Parfait with ¾ cup Fage 0% (C Recipe 7)",
        category="breakfast", servings=1, serving_desc="1 glass",
        origin=f"{ORIGIN_C} (Recipe 7)",
        ingredients=[
            I("3/4 cup nonfat Greek yogurt (USDA generic)", "01256", 170),
            I("1/4 cup strawberries", "09316", 41),
            I("1/4 cup blueberries", "09050", 37),
            I("1/4 cup raspberries", "09302", 31),
            I("1 tsp honey", "19296", 7),
            I("1/4 tsp cinnamon", "02010", 0.65),
            I("1/2 tsp vanilla extract", "02050", 2.1),
        ],
        reject_reasons=["USDA generic nonfat Greek yogurt is 0.39 g fat/100 g → 0.66 g in 170 g before any fruit. "
                        "Raspberries are the fattiest common berry (0.65 g/100 g)."],
        fixed_by="pineapple-strawberry-yogurt-cup",
    ),
    Recipe(
        slug="x-ada-banana-chocolate", title="ADA Banana-Chocolate 'Ice Cream' (as published)",
        category="desserts", servings=5, serving_desc="½ cup",
        origin=f"{ORIGIN_A} + {ORIGIN_C} (Recipe 8)", source_url=ADA_BANANA,
        ingredients=[
            I("2 medium bananas", "09040", 236),
            I("1/3 cup skim milk", "01085", 82),
            I("2 Tbsp unsweetened cocoa powder", "19165", 10.8,
              banned="cocoa powder is 13.7 g fat/100 g, ~60% saturated"),
            I("1 cup fat-free whipped topping (USDA proxy: Reddi-wip Fat Free)", "01200", 60,
              banned="'fat-free' whipped toppings are 5 g fat/100 g in USDA analysis; frozen versions list hydrogenated coconut/palm-kernel oil"),
        ],
        reject_reasons=["Two hard-banned ingredients."],
        fixed_by="banana-berry-nice-cream",
    ),
]

# ---------------------------------------------------------------------------
# APPROVED
# ---------------------------------------------------------------------------
RECIPES = [
    # ------------------------------------------------------------------ soups
    Recipe(
        slug="tomato-basil-soup", title="Creamy Tomato-Basil Soup", course="snack",
        category="soups-and-stews", servings=10, serving_desc="1/10 of the finished batch (about ¾ cup; volume varies with simmering)",
        origin=f"{ORIGIN_A} + {ORIGIN_C} — adapted from AHA", source_url=AHA_SOUP,
        summary="Bright, creamy tomato soup thickened only by puréed tomatoes and skim milk.",
        ingredients=[
            I("3 cans (14.5 oz / 411 g each) no-salt-added diced tomatoes, with juice", "11885", 1233, label=L_TOM),
            I("2 cups fat-free (skim) milk", "01085", 490, label=L_MILK),
            I("1/2 tsp garlic powder", "02020", 1.55),
            I("1/2 tsp ground black pepper", "02030", 1.15),
            I("1/8 tsp salt", "02047", 0.75),
            I("1 1/4 cups loosely packed fresh basil, coarsely chopped (+ 2 Tbsp minced for garnish)", "02044", 58.3),
            I("1/2 tsp baking soda", "18372", 2.3),
        ],
        steps=[
            "In a large saucepan stir together tomatoes with their juice, milk, garlic powder, pepper and salt. "
            "Bring to a gentle boil, then reduce heat and simmer 15 minutes, stirring occasionally.",
            "Stir in the chopped basil and cook 5 minutes more.",
            "Remove from heat and stir in the baking soda (it will foam briefly — this softens the tomato acidity "
            "and helps keep the milk from curdling).",
            "Purée with an immersion blender (or in a vented blender, in batches) until smooth.",
            "Divide the batch into 10 equal portions (about ¾ cup each). Garnish with minced basil.",
        ],
        flavor="Baking soda rounds off acidity so the soup tastes creamy rather than sharp; basil added at the end "
               "stays fresh and perfumed.",
        changes=[
            "Portion changed from 6 × '1 cup' to **10 × ¾ cup**. The published batch weighs ≈ 1.8 kg, so AHA's "
            "6 servings were really ≈ 300 g each and computed ≈ 0.66 g fat — over the line (see REJECTION_LOG).",
            "Basil trimmed from 1½ cups to 1¼ cups (fresh basil is 0.64 g fat/100 g).",
        ],
        notes=["Freeze extra portions in ¾-cup containers so the portion stays honest."],
    ),
    Recipe(
        slug="cauliflower-potato-soup", title="Silky Cauliflower-Potato Soup",
        category="soups-and-stews", servings=4, serving_desc="about 1 cup (≈ 250 g)",
        origin=f"{ORIGIN_C} (Recipe 10)",
        summary="A 'cream' soup with no cream: potato starch and blended cauliflower do the work.",
        ingredients=[
            I("2 cups cauliflower florets", "11135", 214),
            I("1 medium russet potato (≈ 7 oz), peeled and diced", "11352", 200),
            I("1/2 medium onion, chopped", "11282", 55),
            I("2 garlic cloves, minced", "11215", 6),
            I("1 cup (221 g) water", "14411", 221),
            I("2 cups fat-free (skim) milk", "01085", 490, label=L_MILK),
            I("1/2 tsp garlic powder", "02020", 1.55),
            I("1/2 tsp ground black pepper", "02030", 1.15),
            I("1/4 tsp salt", "02047", 1.5),
            I("2 Tbsp chopped fresh chives", "11156", 6),
        ],
        steps=[
            "Put cauliflower, potato, onion, garlic and the water in a saucepan. Cover and simmer "
            "15–18 minutes until everything is very tender.",
            "Add the milk, garlic powder, pepper and salt. Heat 2 minutes without boiling hard.",
            "Blend until completely smooth (plain water may be added to thin it; water has no fat).",
            "Stir well, divide evenly into 4 bowls and top each with a quarter of the chives. Nothing else is added.",
        ],
        flavor="Potato starch gives body; garlic two ways (fresh + powder) and chives give it a 'loaded baked potato' taste.",
        changes=["Parsley (¼ cup) replaced with 2 Tbsp chives.", "Broth → water only (C11); lemon-squeeze option removed."],
    ),
    Recipe(
        slug="tomato-egg-ribbon-soup", title="Silky Tomato Egg-Ribbon Soup (single serving)",
        category="soups-and-stews", servings=1, serving_desc="1 bowl (≈ 1½ cups)",
        origin=f"{ORIGIN_D} (Recipe 1)", source_url=D_FILE,
        summary="Egg-drop soup made with egg whites only, in a quick tomato broth.",
        ingredients=[
            I("1/2 cup (126 g) no-salt-added diced tomatoes, with juice", "11885", 126, label=L_TOM),
            I("6 Tbsp (92 g) 100% liquid egg whites", "01124", 92, label=L_EW),
            I("3/4 cup water", "14411", 177),
            I("0.1 g (a small pinch) black pepper", "02030", 0.1),
        ],
        steps=[
            "Simmer the tomatoes and water in a small saucepan 5 minutes, mashing some tomatoes against the side.",
            "Lower to a gentle simmer. Slowly pour in the egg whites while stirring once or twice to form ribbons.",
            "Cook until the egg reaches 160 °F (71 °C) throughout. Season with pepper and serve hot.",
        ],
        flavor="The tomato juice acts as a ready-made broth; egg-white ribbons give body and protein (≈ 10 g).",
        changes=["Optional dried basil dropped to keep margin (dried basil is 4 g fat/100 g)."],
    ),
    # ------------------------------------------------------------- breakfast
    Recipe(
        slug="spinach-tomato-egg-white-scramble", title="Spinach-Tomato Egg White Scramble",
        category="breakfast", servings=2, serving_desc="½ of the pan (≈ 1 cup)",
        origin=f"{ORIGIN_C} (Recipe 4) — auditor-revised",
        summary="Fluffy egg whites with wilted spinach, tomato, lime and hot sauce — cooked in water, not oil.",
        ingredients=[
            I("1 cup (243 g) 100% liquid egg whites", "01124", 243, label=L_EW),
            I("1 cup loosely packed baby spinach", "11457", 30),
            I("1/2 cup diced fresh tomato", "11529", 90),
            I("1/4 cup chopped onion", "11282", 40),
            I("1 garlic clove, minced", "11215", 3),
            I("1/4 cup chopped fresh cilantro", "11165", 4),
            I("1/8 tsp (0.29 g) ground black pepper", "02030", 0.29),
            I("1 small pinch (0.4 g) salt", "02047", 0.4),
            I("1 Tbsp lime juice", "09160", 15.4),
            I("1/2 tsp hot sauce", "06169", 2.4, label=L_HOT),
            I("2–3 Tbsp water (for 'sautéing')", "14411", 40),
        ],
        steps=[
            "Heat a good nonstick skillet over medium-high. Add onion and 1 Tbsp water; cook 3 minutes, adding "
            "water a teaspoon at a time if it sticks. Add garlic for 30 seconds.",
            "Add spinach and tomato; cook 1–2 minutes until the spinach wilts.",
            "Pour in the egg whites, lower the heat to medium and stir gently until just set (3–4 minutes; 160 °F).",
            "Off the heat, add lime juice, cilantro, pepper, salt and hot sauce. Split between two plates.",
        ],
        flavor="Acid (lime), heat (hot sauce) and fresh herbs make egg whites taste savory instead of bland.",
        changes=[
            "Spinach 2 packed cups → 1 loose cup; canned tomato 1 cup → ½ cup fresh.",
            "Ground cumin (22 g fat/100 g) removed; cilantro added for flavor.",
            "Broth → water. Lemon → lime (lime juice has ⅓ the fat of lemon juice).",
        ],
    ),
    Recipe(
        slug="pineapple-strawberry-yogurt-cup", title="Pineapple-Strawberry Yogurt Cup",
        category="breakfast", servings=1, serving_desc="1 cup / bowl",
        origin=f"{ORIGIN_C} (Recipe 7) — auditor-revised",
        summary="Tangy nonfat yogurt with sweet pineapple and strawberries.",
        ingredients=[
            I("1/2 cup (122 g) plain nonfat yogurt", "01118", 122, label=L_YOG),
            I("1/2 cup fresh pineapple chunks", "09266", 82),
            I("1/4 cup frozen unsweetened strawberries, thawed and chopped", "09318", 55),
            I("1 tsp honey", "19296", 7),
            I("pinch ground cinnamon (1/8 tsp)", "02010", 0.33),
            I("1/4 tsp vanilla extract", "02050", 1.0),
        ],
        steps=[
            "Stir vanilla into the yogurt.",
            "Layer yogurt, pineapple and strawberries (with any juice) in a glass. Drizzle with honey and dust with cinnamon.",
        ],
        flavor="Pineapple's acidity + honey makes plain yogurt taste like dessert; thawed berries make their own syrup.",
        changes=[
            "¾ cup Fage 0% → ½ cup plain nonfat (regular) yogurt: USDA has generic nonfat Greek at 0.39 g/100 g vs "
            "0.18 g/100 g for plain nonfat yogurt.",
            "Raspberries and blueberries (0.65 / 0.33 g/100 g) replaced by pineapple (0.12) and strawberries.",
        ],
    ),
    # ------------------------------------------------------------------ mains
    Recipe(
        slug="salsa-stuffed-baked-potato", title="Baked Potato with Tomato-Zucchini Salsa",
        category="mains", servings=4, serving_desc="1 small baked potato + ½ cup salsa",
        origin=f"{ORIGIN_C} (Recipe 2) — salsa from ADA", source_url=ADA_SALSA,
        summary="Hot fluffy potato under cool, spicy, lime-bright salsa.",
        ingredients=[
            I("4 small russet potatoes (≈ 5 oz each), scrubbed", "11356", 552),
            I("2 Roma tomatoes, diced", "11529", 124),
            I("1 small zucchini, finely diced", "11477", 118),
            I("1/4 cup finely chopped red onion", "11282", 40),
            I("1/4 cup chopped cilantro", "11165", 4),
            I("1 small jalapeño, seeded and minced", "11979", 14),
            I("2 garlic cloves, minced", "11215", 6),
            I("2 Tbsp fresh lime juice", "09160", 30.8),
            I("1/4 tsp salt", "02047", 1.5),
            I("1/4 tsp black pepper", "02030", 0.58),
        ],
        steps=[
            "Prick potatoes and bake directly on the oven rack at 400 °F (205 °C) for 45–60 minutes until tender "
            "(no oil on the skins).",
            "Meanwhile toss the remaining ingredients and let the salsa stand 10–15 minutes.",
            "Split each potato, fluff the inside with a fork and spoon ½ cup salsa over it.",
        ],
        flavor="Hot/cold contrast and lime-jalapeño brightness make butter and sour cream unnecessary.",
        changes=["None — passed as submitted."],
    ),
    Recipe(
        slug="basil-tomatoes-over-rice", title="Basil Tomatoes over White Rice",
        category="mains", servings=4, serving_desc="≈ ½ cup tomatoes + ½ cup rice",
        origin=f"{ORIGIN_C} (Recipe 3) — auditor-revised", source_url=ADA_BASIL,
        ingredients=[
            I("2 medium ripe tomatoes, diced", "11529", 246),
            I("1 tsp chopped garlic", "11215", 2.8),
            I("1 tsp dried basil (or 1/4 cup chopped fresh)", "02003", 0.7),
            I("1/8 tsp black pepper", "02030", 0.29),
            I("1/2 tsp salt (optional)", "02047", 3),
            I("2 cups cooked long-grain white rice", "20045", 316),
        ],
        steps=[
            "Toss tomatoes with garlic, basil, pepper and salt. Let stand at least 1 hour at room temperature "
            "(or 30 minutes chilled) so the tomatoes release their juices.",
            "Spoon tomatoes and all their juice over warm rice.",
        ],
        flavor="Salted tomatoes make their own 'dressing' that soaks into the rice.",
        changes=["Rice reduced from ¾ cup to ½ cup per serving (submitted version computed 0.52 g)."],
    ),
    Recipe(
        slug="ginger-soy-vegetable-rice-bowl", title="Ginger-Soy Vegetable Rice Bowl",
        category="mains", servings=4, serving_desc="½ cup rice + ≈ 1 cup vegetables",
        origin=f"{ORIGIN_C} (Recipe 5) — auditor-revised",
        summary="Stir-'fried' in water: sweet-salty-tangy ginger-soy glaze over crisp-tender vegetables.",
        ingredients=[
            I("2 cups cooked short-grain (sushi) white rice", "20453", 410),
            I("2 cups shredded green cabbage", "11109", 140),
            I("1 cup snow peas", "11300", 63),
            I("1 cup sliced white mushrooms", "11260", 70),
            I("1/2 cup thinly sliced carrots", "11124", 61),
            I("2 scallions, sliced", "11291", 30),
            I("1 Tbsp grated fresh ginger", "11216", 6),
            I("2 garlic cloves, minced", "11215", 6),
            I("2 Tbsp low-sodium soy sauce", "16424", 28.4, label=L_SOY),
            I("1 Tbsp lime juice", "09160", 15.4),
            I("1 tsp honey", "19296", 7),
            I("1/4 cup water", "14411", 59),
        ],
        steps=[
            "Whisk soy sauce, lime juice and honey in a cup.",
            "Heat a nonstick wok over high heat. Add carrots and 2 Tbsp water; toss 2 minutes. Add cabbage, snow "
            "peas and mushrooms with the rest of the water; toss 3–4 minutes until crisp-tender.",
            "Add ginger and garlic for 1 minute, then pour in the sauce and toss until glossy.",
            "Divide the rice into 4 bowls (½ cup each), top with vegetables and scallions.",
        ],
        flavor="Soy + honey + lime is the classic sweet-salty-sour triangle; ginger and scallion add the 'wok' aroma.",
        changes=[
            "Servings 2 → 4 (the submitted batch was ≈ 6½ cups of food for two people).",
            "Long-grain → short-grain rice (0.19 vs 0.28 g fat/100 g); broccoli & bell pepper → cabbage & snow peas.",
            "Red-pepper flakes (17 g fat/100 g) and broth removed.",
        ],
    ),
    # ------------------------------------------------------- sides & salads
    Recipe(
        slug="cucumber-tomato-herb-salad", title="Cucumber-Tomato Salad with Honey-Vinegar Dressing",
        category="sides-and-salads", servings=4, serving_desc="≈ 1 cup",
        origin=f"{ORIGIN_C} (Recipe 6)",
        ingredients=[
            I("2 cucumbers (8 in), sliced", "11205", 602),
            I("2 medium tomatoes, cut in wedges", "11529", 246),
            I("1/4 small red onion, thinly sliced", "11282", 28),
            I("2 Tbsp apple-cider or rice vinegar", "02048", 29.8),
            I("1 Tbsp lemon juice", "09152", 15.25),
            I("1 tsp honey", "19296", 7),
            I("1/4 tsp salt", "02047", 1.5),
            I("1/4 tsp black pepper", "02030", 0.58),
            I("1/4 cup chopped parsley", "11297", 15),
            I("2 Tbsp chopped fresh dill", "02045", 1.1),
        ],
        steps=[
            "Whisk vinegar, lemon juice, honey, salt and pepper.",
            "Toss with cucumbers, tomatoes, onion and herbs. Let stand 15–30 minutes, tossing once.",
        ],
        flavor="Sweet-sour dressing clings to the vegetables without oil; resting lets the onion mellow.",
        changes=["None — passed as submitted."],
    ),
    Recipe(
        slug="basil-tomatoes", title="Garlic-Basil Marinated Tomatoes",
        category="sides-and-salads", servings=4, serving_desc="¼ of the batch (≈ 63 g, about ⅓ cup)",
        origin=f"{ORIGIN_A} (A5 #2) — ADA", source_url=ADA_BASIL,
        ingredients=[
            I("2 medium tomatoes, sliced or diced", "11529", 246),
            I("1 tsp chopped garlic", "11215", 2.8),
            I("1 tsp dried basil", "02003", 0.7),
            I("1/8 tsp black pepper", "02030", 0.29),
            I("1/2 tsp salt (optional)", "02047", 3),
        ],
        steps=["Toss everything together and let stand at least 1 hour at room temperature (or 30 minutes chilled).",
               "Divide into 4 equal portions. (Rice, potato or lettuce served with it are extra and not counted here — "
               "see 'Basil Tomatoes over White Rice' for a counted combination.)"],
        changes=["None — passed as published."],
    ),
    # --------------------------------------------------- sauces & condiments
    Recipe(
        slug="tomato-zucchini-salsa", title="Tomato-Zucchini Salsa",
        category="sauces-and-condiments", servings=4, serving_desc="¼ of the batch (≈ 85 g, about ½ cup)",
        origin=f"{ORIGIN_A} (A5 #3) — ADA", source_url=ADA_SALSA,
        ingredients=[
            I("2 Roma tomatoes, diced", "11529", 124),
            I("1 small zucchini, finely diced", "11477", 118),
            I("1/4 cup finely chopped red onion", "11282", 40),
            I("1/4 cup chopped cilantro", "11165", 4),
            I("1 small jalapeño, seeded and minced", "11979", 14),
            I("2 garlic cloves, minced", "11215", 6),
            I("2 Tbsp fresh lime juice", "09160", 30.8),
            I("1/4 tsp salt", "02047", 1.5),
            I("1/4 tsp black pepper", "02030", 0.58),
        ],
        steps=["Combine everything and let stand 10–15 minutes before serving. Keeps 2 days refrigerated."],
        changes=["None — passed as published."],
    ),
    # --------------------------------------------------------------- snacks
    Recipe(
        slug="peach-ripple-yogurt-cup", title="Peach-Ripple Greek Yogurt Cup",
        category="snacks", servings=1, serving_desc="1 bowl",
        origin=f"{ORIGIN_D} (Recipe 3)", source_url=D_FILE,
        ingredients=[
            I("one 5.3 oz (150 g) single-serve container Chobani Nonfat Plain Greek yogurt (a container, not a measuring cup)", "01314", 150,
              label="must be Chobani nonfat plain (USDA analysed it at 0.24 g/100 g), and the container must say it is made with pasteurized milk (check every time; D26); generic nonfat Greek is 0.39 g/100 g and would push this to ≈ 0.65 g"),
            I("one 106 g single-serve cup Del Monte no-sugar-added diced peaches, including liquid", "09237", 106,
              label="peaches in water/juice, 0 g fat"),
        ],
        steps=["Mash half the peaches with a fork into their juice.",
               "Spoon yogurt into a bowl and swirl in the peaches."],
        changes=["None — passed as submitted, **brand-locked to Chobani**."],
    ),
    Recipe(
        slug="tomato-nest-egg-whites", title="Tomato-Nest Egg Whites (single serving)",
        category="breakfast", servings=1, serving_desc="1 plate",
        origin=f"{ORIGIN_D} (Recipe 2)", source_url=D_FILE,
        summary="A no-yolk, no-oil take on shakshuka.",
        ingredients=[
            I("1/2 cup (126 g) no-salt-added diced tomatoes", "11885", 126, label=L_TOM),
            I("6 Tbsp (92 g) 100% liquid egg whites", "01124", 92, label=L_EW),
            I("0.1 g (a small pinch) black pepper", "02030", 0.1),
        ],
        steps=[
            "Simmer tomatoes in a small covered nonstick pan 4–5 minutes; add a spoonful of water if they stick.",
            "Make a well and pour in the egg whites. Cover and cook gently until they reach 160 °F throughout.",
            "Spoon the tomato sauce over the top and season with pepper.",
        ],
        changes=["Optional smoked paprika / oregano removed (13 g and 4 g fat/100 g) to keep margin."],
    ),
    # ------------------------------------------------------------- desserts
    Recipe(
        slug="banana-berry-nice-cream", title="Banana-Strawberry 'Nice Cream'",
        category="desserts", servings=3, serving_desc="½ cup (≈ 130 g)",
        origin=f"{ORIGIN_C} (Recipe 8, plain alternative) — auditor-revised",
        summary="Soft-serve texture from frozen fruit alone — no cocoa, no whipped topping.",
        ingredients=[
            I("2 medium bananas, sliced and frozen", "09040", 236),
            I("1/3 cup fat-free (skim) milk", "01085", 82, label=L_MILK),
            I("1/2 cup frozen unsweetened strawberries", "09318", 75),
            I("1/2 tsp vanilla extract", "02050", 2.1),
        ],
        steps=[
            "Freeze banana coins on a parchment-lined tray at least 2 hours.",
            "Blend bananas, strawberries, milk and vanilla, scraping down often, until it looks like soft-serve.",
            "Eat immediately, or freeze 30 minutes for a firmer scoop. Divide into 3 portions.",
        ],
        flavor="Frozen banana's pectin whips into a creamy texture; strawberries add tartness and color.",
        changes=[
            "Cocoa powder and 'fat-free' whipped topping are not included in this audited version. Adding either needs a new fat count (whipped topping can contain hydrogenated oils).",
            "Yield drops from 5 to 3 half-cups without the whipped topping.",
        ],
    ),
    Recipe(
        slug="cinnamon-baked-apples", title="Cinnamon Baked Apples",
        category="desserts", servings=4, serving_desc="½ cup",
        origin=f"{ORIGIN_A} (A5 #4) + {ORIGIN_C} (Recipe 9) — ADA", source_url=ADA_APPLE,
        ingredients=[
            I("2 large apples, cored and sliced", "09003", 446),
            I("1 Tbsp pure maple syrup (or sugar-free pancake syrup)", "19353", 20),
            I("1/2 tsp ground cinnamon", "02010", 1.3),
            I("1/8 tsp ground nutmeg", "02025", 0.28),
            I("2 Tbsp water", "14411", 30),
        ],
        steps=[
            "Heat oven to 350 °F (175 °C). Line a 9×9-inch dish with parchment (no spray).",
            "Toss apples with maple syrup, water, cinnamon and nutmeg. Bake 25–30 minutes until tender. Serve warm.",
        ],
        flavor="Warm spice and caramelized apple juices; top with a spoon of plain nonfat yogurt if your total allows.",
        changes=[
            "Nutmeg halved (¼ → ⅛ tsp): nutmeg is 36 g fat/100 g and was ~20% of this dish's fat.",
            "Unspecified 'sugar-free multi-use syrup' → maple syrup (measurable in USDA). Other syrups are not included in this audited version (A110).",
        ],
    ),
    # --------------------------------------------------------------- drinks
    Recipe(
        slug="peach-milk-slush", title="Peach-Milk Slush",
        category="drinks", servings=1, serving_desc="≈ 1½ cups",
        origin=f"{ORIGIN_D} (Recipe 5)", source_url=D_FILE,
        ingredients=[
            I("one 106 g single-serve fruit cup no-sugar-added diced peaches, including liquid", "09237", 106),
            I("1 cup fat-free (skim) milk, cold", "01085", 245, label=L_MILK),
            I("4–5 ice cubes", "14411", 80),
        ],
        steps=["Blend peaches (with liquid), milk and ice until slushy. Serve immediately."],
        changes=["None — passed as submitted."],
    ),
    Recipe(
        slug="peach-yogurt-ice-pops", title="Peach-Yogurt Ice Pops",
        category="desserts", servings=2, serving_desc="1 pop",
        origin=f"{ORIGIN_D} (Recipe 4)", source_url=D_FILE,
        ingredients=[
            I("one 5.3 oz (150 g) single-serve container Chobani Nonfat Plain Greek yogurt (a container, not a measuring cup)", "01314", 150,
              label="Chobani nonfat plain (USDA-analysed 0.24 g/100 g); the container must say it is made with pasteurized milk (check every time; D26). Live-culture yogurt needs the care team's OK"),
            I("one 106 g single-serve fruit cup no-sugar-added diced peaches, including liquid", "09237", 106),
        ],
        steps=["Mash or blend the peaches with their liquid; fold into the yogurt, leaving streaks.",
               "Divide between 2 ice-pop molds and freeze 4–6 hours. Run molds under warm water to release."],
        changes=["None — passed as submitted."],
    ),
]
