"""
Batch 03 — Agent C (C3/C5 v2 breakfasts & dinners), Agent D (D5/D6 desserts) and
Agent B (B2: research/agent-B-recipes-computed.md on branch arena/481f69e4-low-fat-foods).
"""

L_EW = "100% liquid egg whites or separated whites — never whole eggs"
L_EW_SHELL = ("whites separated from (pasteurized) shell eggs — Eggland's Best says its carton whites "
              "will not whip for meringue/angel food; no trace of yolk or the foam will fail")
L_MILK = "fat free / skim, 0 g total fat"
L_TOM = "no-salt-added canned tomatoes in juice; 0 g fat; no oil"
L_SOY = "low-sodium soy sauce, 0 g fat, no sesame oil"
B_FILE = "`research/agent-B-recipes-computed.md` (branch `arena/481f69e4-low-fat-foods`)"
D_FILE = "`research/agent-D-dessert-proposals.md` (branch `arena/0df6a083-low-fat-foods`)"
C_FILE = "C v2 (commit f27fbe0, branch `arena/73aab475-low-fat-foods`)"

REJECTED = [
    Recipe(
        slug="x-c-d3-potato-bowl", title="Mushroom-Broccoli Potato Bowl (C-D3 as submitted)",
        category="mains", servings=1, serving_desc="1 bowl", origin="Agent C (C3, C-D3)",
        ingredients=[
            I("120 g baked potato", "11674", 120), I("40 g broccoli", "11090", 40),
            I("30 g mushrooms", "11260", 30), I("30 g carrot", "11124", 30),
            I("8 g low-sodium soy sauce", "16424", 8), I("3 g ginger", "11216", 3),
            I("5 g lime juice", "09160", 5), I("5 g honey", "19296", 5), I("20 g water", "14411", 20),
        ],
        reject_reasons=["Soy sauce is *not* banned (condiment, 0.30 g/100 g) — C withdrew it for that reason, "
                        "but the real problem is broccoli + mushrooms pushing it to 0.53 g."],
        fixed_by="ginger-lime-mushroom-potato-bowl",
    ),
    Recipe(
        slug="x-c-d5-pasta", title="Tomato-Basil Pasta (C-D5, 50 g pasta)",
        category="mains", servings=1, serving_desc="small bowl", origin="Agent C (C3, C-D5)",
        ingredients=[
            I("50 g cooked egg-free spaghetti", "20121", 50), I("50 g tomato", "11529", 50),
            I("3 g fresh basil", "02044", 3), I("2 g garlic", "11215", 2), I("30 g water", "14411", 30),
        ],
        reject_reasons=["Wheat pasta is 0.93 g fat/100 g — 50 g (⅓ cup) already uses 0.47 g. "
                        "Use cellophane (mung-bean) noodles instead (0.06 g/100 g dry)."],
        fixed_by="cellophane-noodle-tomato-basil-pasta",
    ),
    Recipe(
        slug="x-b-gazpacho", title="No-Oil Gazpacho (B, 6 servings)",
        category="soups-and-stews", servings=6, serving_desc="≈ 1 cup", origin="Agent B (B2)",
        source_url=B_FILE,
        ingredients=[
            I("2 lb tomatoes", "11529", 907), I("1 large cucumber", "11205", 301),
            I("1 cup chopped red bell pepper", "11821", 149), I("1/2 cup onion", "11282", 80),
            I("2 garlic cloves", "11215", 6), I("1 cup no-salt tomato juice", "11886", 243),
            I("2 Tbsp red wine vinegar", "02068", 30), I("1/4 tsp black pepper", "02030", 0.6),
        ],
        reject_reasons=["Over by a little at 6 servings."], fixed_by="no-oil-gazpacho",
    ),
    Recipe(
        slug="x-b-rice-noodle-stirfry", title="Rice-Noodle Vegetable Stir-Fry (B, 4 cups noodles)",
        category="mains", servings=4, serving_desc="¼ batch", origin="Agent B (B2)", source_url=B_FILE,
        ingredients=[
            I("4 cups cooked rice noodles", "20134", 704), I("2 cups bok choy", "11116", 140),
            I("1 cup snow peas", "11300", 63), I("1 cup red bell pepper", "11821", 92),
            I("1 cup carrot strips", "11124", 122), I("1/2 cup scallions", "11291", 50),
            I("3 garlic cloves", "11215", 9), I("1 Tbsp ginger", "11216", 6),
            I("3 Tbsp tamari", "16124", 54), I("1 Tbsp vinegar", "02048", 15),
            I("1 tsp cornstarch", "20027", 2.7), I("1/4 cup vegetable broth", "06700", 55),
        ],
        reject_reasons=["Noodle portion (1 cup each) + 5 vegetables."], fixed_by="rice-noodle-vegetable-stir-fry",
    ),
    Recipe(
        slug="x-b-loaded-potato", title="Loaded Baked Potato (B, with broccoli + generic Greek yogurt)",
        category="mains", servings=1, serving_desc="1 potato", origin="Agent B (B2)", source_url=B_FILE,
        ingredients=[
            I("1 medium baked potato", "11674", 173), I("1/2 cup broccoli", "11090", 45),
            I("1/4 cup nonfat Greek yogurt", "01256", 57), I("1/4 cup salsa", "06164", 65),
            I("2 Tbsp scallions", "11291", 12),
        ],
        reject_reasons=["0.75 g as submitted."], fixed_by="loaded-baked-potato",
    ),
    Recipe(
        slug="x-b-cream-of-wheat", title="Cream of Wheat Berry Bowl (B)",
        category="breakfast", servings=1, serving_desc="1 bowl", origin="Agent B (B2)", source_url=B_FILE,
        ingredients=[
            I("1 cup cooked Cream of Wheat", "08103", 251), I("1/2 cup blueberries", "09050", 74),
            I("1/2 banana", "09040", 59), I("1/4 cup skim milk", "01085", 61),
            I("1/4 tsp cinnamon", "02010", 0.65),
        ],
        reject_reasons=["Cream of Wheat itself is 0.21 g/100 g; 1 cup = 0.53 g before toppings."],
        fixed_by="cream-of-rice-peach-bowl",
    ),
]

EXTERNAL_REJECTS = [
    dict(title="Lemon-Herb Cod en Papillote", origin="Agent B (B2)", fat="0.51 g",
         reason="⛔ Fish is hard-banned (also 52 mg cholesterol/serving).", fix=""),
    dict(title="Egg-White Garden Scramble", origin="Agent B (B2)", fat="0.73 g",
         reason="Mushrooms + salsa + 4 whites for one person.", fix="spinach-tomato-egg-white-scramble"),
    dict(title="Black Bean & Rice Bowl with Pico", origin="Agent B (B2)", fat="0.89 g",
         reason="1 tsp cumin (0.47 g) + ½ cup beans + ½ cup rice + pico.", fix="cilantro-lime-black-bean-tomato-soup"),
    dict(title="Oil-Free Lentil & Vegetable Soup", origin="Agent B (B2)", fat="0.83 g",
         reason="½ cup lentils/serving + 4 cups broth + thyme/bay.", fix="lentil-carrot-cabbage-soup"),
    dict(title="Two-Bean Vegetable Chili", origin="Agent B (B2)", fat="1.31 g",
         reason="Chili powder + cumin = 1.6 g per batch; 2 kinds of beans.", fix="mild-kidney-bean-butternut-chili"),
    dict(title="Sweet Potato & Black Bean Stuffed Peppers", origin="Agent B (B2)", fat="0.66 g",
         reason="Red peppers 0.30 g/100 g as the vessel + beans + generic Greek yogurt + cumin.", fix="lentil-stuffed-sweet-potatoes"),
]

RECIPES = [
    # ------------------------------------------------------------- Agent C
    Recipe(
        slug="strawberry-milk-breakfast-shake", title="Strawberry Milk Breakfast Shake",
        category="drinks", servings=1, serving_desc="≈ 1 cup",
        origin="Agent E variant of Agent C's C-B3 (C3, v2) — frozen strawberries; not C's v3 fresh-strawberry version", source_url=C_FILE,
        ingredients=[
            I("80 g (½ cup) frozen unsweetened strawberries", "09318", 80),
            I("150 g (⅔ cup) skim milk", "01085", 150, label=L_MILK),
            I("10 g (1½ tsp) honey", "19296", 10),
            I("1 g (¼ tsp) vanilla extract", "02050", 1),
        ],
        steps=["Blend until smooth and frothy."],
        changes=["Fresh strawberries → frozen unsweetened (USDA 0.11 vs 0.30 g/100 g; also makes it thicker)."],
    ),
    Recipe(
        slug="cellophane-noodle-tomato-basil-pasta", title="Tomato-Basil 'Pasta' with Glass Noodles",
        category="mains", servings=2, serving_desc="½ the batch (≈ 1½ cups)",
        origin="Agent E (auditor) — replacement for C-D5",
        summary="Glass noodles (cellophane / mung-bean thread) are 0.06 g fat/100 g dry versus 0.93 g/100 g "
                "for cooked wheat pasta — so a full bowl fits under the line.",
        ingredients=[
            I("100 g (3.5 oz) dry cellophane (mung-bean) noodles", "16082", 100,
              label="ingredients only mung-bean starch (+ water/pea starch); no oil"),
            I("2 medium tomatoes, chopped", "11529", 246),
            I("2 garlic cloves, minced", "11215", 6),
            I("1/4 cup no-salt-added canned tomatoes", "11885", 60, label=L_TOM),
            I("8 g (≈ 16 leaves) fresh basil, torn", "02044", 8),
            I("1/2 tsp salt", "02047", 3),
            I("1 tsp sugar (balances acidity)", "19335", 4.2),
        ],
        steps=["Soak the noodles in a separate bowl of very hot water 10–12 minutes until soft and clear; drain and discard the soaking water (not counted), then snip into shorter lengths.",
               "Simmer the fresh and canned tomatoes with garlic, salt and sugar in a nonstick pan 8–10 minutes until saucy.",
               "Toss the noodles in the sauce for 1 minute; add basil."],
        flavor="Glass noodles soak up the garlicky tomato sauce like angel-hair pasta.",
    ),
    # ------------------------------------------------------------- Agent D desserts
    Recipe(
        slug="lemon-meringue-kisses", title="Vanilla Meringue Kisses",
        category="desserts", servings=12, serving_desc="3 kisses", origin="Agent B (B2) + Agent D (D5)",
        source_url=f"{B_FILE}; {D_FILE}",
        ingredients=[
            I("4 large egg whites (132 g), room temperature", "01124", 132, label=L_EW_SHELL),
            I("1 cup (200 g) granulated sugar", "19335", 200),
            I("1/4 tsp cream of tartar", "18373", 0.75),
            I("1 tsp (4.2 g) vanilla extract", "02050", 4.2),
        ],
        steps=["Heat oven to 225 °F (107 °C). Line 2 baking sheets with parchment (no grease).",
               "In a spotless bowl (wipe it with vinegar — any fat ruins the foam), beat whites with cream of tartar to soft peaks.",
               "Add sugar 1 Tbsp at a time, beating until stiff and glossy and the sugar is dissolved. Fold in the vanilla.",
               "Pipe about 36 small kisses. Bake 1½ hours, then leave in the switched-off oven 1 hour to dry completely.",
               "Store airtight. Serving = 3 kisses."],
        flavor="Dry and crisp all the way through — bake until fully dry, not chewy inside (food safety, see note).",
        changes=["B's vanilla and D's versions merged; the lemon option was removed because it was not separately counted (D14)."],
        notes=["Food safety: USDA FSIS considers fully dried meringue shells safe; use pasteurized shell eggs if the eater is high-risk."],
    ),
    Recipe(
        slug="concord-grape-granita", title="Concord Grape Granita",
        category="desserts", servings=4, serving_desc="≈ ⅓ cup shaved ice", origin="Agent D (D5)", source_url=D_FILE,
        ingredients=[
            I("1 cup (253 g) 100% Concord grape juice", "09130", 253, label="100% juice, labelled pasteurized (or shelf-stable bottled), sealed; 0 g fat"),
            I("1/2 cup (118 g) water", "14411", 118),
        ],
        steps=["Stir juice and water in a shallow metal pan; freeze.",
               "Every 30–45 minutes scrape with a fork until it is all fluffy ice crystals (2–3 hours). Divide into 4."],
        changes=["None — passed as submitted."],
    ),
    Recipe(
        slug="peach-cinnamon-compote", title="Peach-Cinnamon Compote",
        category="desserts", servings=4, serving_desc="≈ ¼ cup", origin="Agent D (D5)", source_url=D_FILE,
        ingredients=[
            I("two 106 g single-serve fruit cups no-sugar-added diced peaches, including liquid (212 g)", "09237", 212),
            I("1/4 cup (60 g) water", "14411", 60),
            I("pinch (0.3 g) ground cinnamon", "02010", 0.3),
        ],
        steps=["Simmer everything 5–8 minutes; mash half the peaches. Serve warm or cold. Divide into 4 equal portions; "
               "anything it is served on is extra and not counted here."],
        changes=["None — passed as submitted."],
    ),
    Recipe(
        slug="skim-vanilla-pudding", title="Skim-Milk Vanilla Pudding",
        category="desserts", servings=4, serving_desc="½ cup", origin="Agent D (D5)", source_url=D_FILE,
        ingredients=[
            I("2 cups (490 g) fat-free milk", "01085", 490, label=L_MILK),
            I("2 Tbsp + 2 tsp (20 g) cornstarch", "20027", 20),
            I("1 Tbsp + 1 tsp (15 g) sugar", "19335", 15),
            I("1/2 tsp (2 g) vanilla extract", "02050", 2),
            I("pinch salt", "02047", 0.4),
        ],
        steps=["Whisk cornstarch, sugar and salt into the cold milk in a saucepan until smooth.",
               "Cook over medium heat, stirring constantly, until it thickens and boils; boil 1 minute.",
               "Off the heat stir in vanilla. Divide into 4 cups, cover the surface and chill."],
        flavor="Toppings are extra and not counted here; if you want one, add up the fat from its own recipe page.",
        changes=["Added a pinch of salt."],
    ),
    Recipe(
        slug="concord-grape-gelatin", title="Concord Grape Gelatin",
        category="desserts", servings=4, serving_desc="½ cup", origin="Agent D (D6)", source_url=D_FILE,
        ingredients=[
            I("1 envelope (7 g) unflavored gelatin", "19177", 7),
            I("1 cup (253 g) 100% Concord grape juice", "09130", 253),
            I("1 cup (237 g) water", "14411", 237),
        ],
        steps=["Sprinkle gelatin over ¼ cup cold water; let bloom 5 minutes.",
               "Heat the remaining ¾ cup water until hot, stir into the gelatin to dissolve, then add the juice.",
               "Pour into 4 cups and chill until set (about 4 hours)."],
        notes=["Gelatin is animal-derived (not vegetarian). Agar versions were not audited."],
        changes=["None — passed as submitted."],
    ),
    Recipe(
        slug="lemon-ice", title="Old-Fashioned Lemon Ice",
        category="desserts", servings=4, serving_desc="≈ ½ cup", origin="Agent D (D6)", source_url=D_FILE,
        ingredients=[
            I("40 g (≈ 2½ Tbsp) fresh lemon juice", "09152", 40),
            I("40 g (3 Tbsp) granulated sugar", "19335", 40),
            I("320 g (1⅓ cups) water", "14411", 320),
        ],
        steps=["Dissolve the sugar in the water (warm it if needed); cool, then add lemon juice.",
               "Freeze in a shallow pan, scraping with a fork every 30–45 minutes until icy and fluffy."],
        changes=["None — passed as submitted."],
    ),
    Recipe(
        slug="cinnamon-poached-pears", title="Cinnamon-Poached Pears",
        category="desserts", servings=4, serving_desc="≈ ½ cup fruit + syrup", origin="Agent D (D6)", source_url=D_FILE,
        ingredients=[
            I("300 g (2 medium) pears, peeled if desired, sliced", "09252", 300),
            I("250 g (1 cup) water", "14411", 250),
            I("10 g (2 tsp) lemon juice", "09152", 10),
            I("0.3 g (a pinch, about ⅛ tsp) ground cinnamon", "02010", 0.3),
        ],
        steps=["Simmer everything gently 10–15 minutes until the pears are tender.",
               "Divide fruit and liquid evenly among 4 bowls. Nothing else is added."],
        changes=["None — passed as submitted."],
    ),
    Recipe(
        slug="angel-food-cake", title="Small Angel Food Cake (from scratch)",
        category="desserts", servings=8, serving_desc="1 slice (⅛ cake)", origin="Agent D (D6)", source_url=D_FILE,
        ingredients=[
            I("240 g (≈ 7–8 large) egg whites, room temperature", "01124", 240, label=L_EW_SHELL),
            I("80 g (⅔ cup) all-purpose flour, sifted", "20081", 80),
            I("140 g (⅔ cup + 1 Tbsp) granulated sugar", "19335", 140),
            I("3 g (1 tsp) cream of tartar", "18373", 3),
            I("2 g (½ tsp) vanilla extract", "02050", 2),
            I("pinch salt", "02047", 0.4),
        ],
        steps=["Heat oven to 350 °F (175 °C). Use an UNGREASED 7-inch tube pan.",
               "Whisk whites, salt and cream of tartar to soft peaks; gradually whisk in two-thirds of the sugar to stiff, glossy peaks.",
               "Sift the flour with the remaining sugar; fold it in gently in three additions with the vanilla.",
               "Bake 25–35 minutes until springy and the center reaches 160 °F. Cool upside-down, then cut into 8."],
        flavor="Toppings (a cooked compote or canned berries, ice) are extra and not counted here — add their own per-serving fat.",
        changes=["Added a pinch of salt."],
    ),
    # ------------------------------------------------------------- Agent B
    Recipe(
        slug="boxed-angel-food-cake-berry-compote", title="Angel Food Cake (boxed mix) with Warm Berry Compote",
        category="desserts", servings=12, serving_desc="1 slice + ≈ 3 Tbsp compote", origin="Agent B (B2)",
        source_url=B_FILE,
        ingredients=[
            I("1 tube cake from an angel food cake mix made with water only (≈ 596 g baked)", "18088", 596,
              label="mix whose ingredient list has no oil/shortening (e.g. Betty Crocker Angel Food — B checked FDC 2753721)"),
            I("2 cups sliced strawberries", "09316", 332),
            I("1 cup blueberries", "09050", 148),
            I("2 Tbsp sugar", "19335", 25),
            I("1 Tbsp lemon juice", "09152", 15),
        ],
        steps=["Bake the mix exactly as the box directs (water only; ungreased pan). Cool upside-down.",
               "Simmer berries, sugar and lemon juice 5 minutes until saucy. Spoon over slices."],
        changes=["None — passed as submitted."],
    ),
    Recipe(
        slug="mango-pineapple-sorbet", title="Mango-Pineapple Sorbet",
        category="desserts", servings=4, serving_desc="½ cup", origin="Agent B (B2)", source_url=B_FILE,
        ingredients=[
            I("2 cups (330 g) frozen mango chunks", "09176", 330),
            I("1 cup (165 g) frozen pineapple chunks", "09266", 165),
            I("2 Tbsp lime juice", "09160", 30),
            I("1 Tbsp honey", "19296", 21),
        ],
        steps=["Process everything in a food processor, scraping often, until smooth. Serve soft or freeze 1 hour."],
        changes=["None — passed as submitted."],
    ),
    Recipe(
        slug="fat-free-layered-bean-dip", title="Layered Bean Dip",
        category="snacks", servings=8, serving_desc="≈ ⅓ cup dip", origin="Agent B (B2)", source_url=B_FILE,
        ingredients=[
            I("1 can (16 oz / 445 g) fat-free refried beans", "16172", 445,
              label="must say FAT FREE and list no lard/oil (e.g. Old El Paso Fat Free, B checked FDC 2778417)"),
            I("1/2 cup salsa", "06164", 130, label="jarred salsa with 0 g fat, no oil"),
            I("1/2 cup plain nonfat Greek yogurt", "01256", 113),
            I("2 Tbsp sliced scallions", "11291", 12),
            I("1 Tbsp lime juice", "09160", 15),
        ],
        steps=["Spread the beans in a small dish. Stir lime into the yogurt and spread on top.",
               "Top with salsa and scallions. Serve with raw jicama, cucumber and bell-pepper sticks (not chips)."],
        notes=["Dippers are extra: ½ cup jicama sticks adds 0.06 g; ½ cup cucumber 0.06 g."],
        changes=["None — passed as submitted."],
    ),
    Recipe(
        slug="summer-breeze-smoothie", title="Summer Breeze Smoothie (NHLBI, recalculated)",
        category="drinks", servings=3, serving_desc="≈ 1 cup", origin="Agent B (B2) — NHLBI Keep the Beat",
        source_url=B_FILE,
        ingredients=[
            I("1 cup plain nonfat yogurt", "01118", 245),
            I("6 medium strawberries", "09316", 72),
            I("1 cup crushed pineapple in juice", "09268", 249),
            I("1 medium banana", "09040", 118),
            I("1 tsp vanilla extract", "02050", 4.2),
            I("4 ice cubes", "14411", 100),
        ],
        steps=["Blend until smooth."],
        changes=["None — passed as submitted."],
    ),
    # ------------------------------------------------------------- auditor fixes of B
    Recipe(
        slug="no-oil-gazpacho", title="No-Oil Gazpacho",
        category="soups-and-stews", servings=8, serving_desc="¾ cup (≈ 210 g)", origin="Agent B (B2) — auditor-revised",
        source_url=B_FILE,
        ingredients=[
            I("2 lb (907 g) ripe tomatoes, cored", "11529", 907),
            I("1 large (301 g) cucumber", "11205", 301),
            I("1 cup chopped green bell pepper", "11333", 149),
            I("1/2 cup chopped onion", "11282", 80),
            I("2 garlic cloves", "11215", 6),
            I("1 cup no-salt-added tomato juice", "11886", 243),
            I("2 Tbsp red wine or sherry vinegar", "02068", 30),
            I("3/4 tsp salt", "02047", 4.5),
            I("1/4 tsp black pepper", "02030", 0.6),
        ],
        steps=["Roughly chop the vegetables; blend with tomato juice, vinegar, salt and pepper until mostly smooth.",
               "Chill at least 1 hour. Divide into 8 portions (¾ cup)."],
        flavor="Classic gazpacho uses ¼ cup olive oil — the vinegar and very ripe tomatoes carry it instead.",
        changes=["Red → green bell pepper (0.17 vs 0.30 g/100 g); 6 → 8 servings of ¾ cup; added salt."],
    ),
    Recipe(
        slug="rice-noodle-vegetable-stir-fry", title="Rice-Noodle Vegetable Stir-Fry",
        category="mains", servings=4, serving_desc="≈ ¾ cup noodles + vegetables", origin="Agent B (B2) — auditor-revised",
        source_url=B_FILE,
        ingredients=[
            I("3 cups cooked rice noodles", "20134", 528),
            I("2 cups shredded green cabbage", "11109", 140),
            I("1 cup snow peas", "11300", 63),
            I("1/2 cup carrot strips", "11124", 61),
            I("1/4 cup sliced scallions", "11291", 25),
            I("3 garlic cloves", "11215", 9),
            I("1 Tbsp grated ginger", "11216", 6),
            I("3 Tbsp tamari (the audited form; another soy sauce needs a new fat count)", "16124", 54, label=L_SOY),
            I("1 Tbsp rice vinegar", "02048", 15),
            I("1 tsp cornstarch", "20027", 2.7),
            I("1 tsp sugar or honey", "19335", 4.2),
            I("1/4 cup water", "14411", 59),
        ],
        steps=["Whisk tamari, vinegar, sugar, ginger, garlic and cornstarch with 2 Tbsp water.",
               "In a very hot nonstick wok, stir-fry carrots, cabbage and snow peas with splashes of water, 3–4 minutes.",
               "Add noodles and sauce; toss 1–2 minutes until glossy. Top with scallions."],
        changes=["Noodles 4 → 3 cups; bok choy → green cabbage; red pepper removed; carrots and scallions halved; broth → water."],
    ),
    Recipe(
        slug="loaded-baked-potato", title="Loaded Baked Potato (no butter, no cheese)",
        category="mains", servings=1, serving_desc="1 medium potato", origin="Agent B (B2) — auditor-revised",
        source_url=B_FILE,
        ingredients=[
            I("1 medium (173 g) baked russet potato", "11674", 173),
            I("3 Tbsp plain nonfat yogurt", "01118", 46),
            I("1/4 cup salsa", "06164", 65, label="0 g fat, no oil"),
            I("2 Tbsp sliced scallions", "11291", 12),
            I("pinch salt + black pepper", "02030", 0.2),
        ],
        steps=["Bake the potato at 425 °F for 45–60 minutes (pierce skin; no oil).",
               "Split, fluff, season, and top with yogurt, salsa and scallions."],
        changes=["Broccoli removed; generic nonfat Greek yogurt (0.39) → plain nonfat yogurt (0.18)."],
    ),
    Recipe(
        slug="cream-of-rice-peach-bowl", title="Cream of Rice with Peaches & Cinnamon",
        category="breakfast", servings=1, serving_desc="1 bowl", origin="Agent E (auditor) — replacement for B's Cream of Wheat bowl",
        summary="Cream of Rice cooked in water is only 0.10 g fat/100 g (Cream of Wheat is 0.21), so a full cup fits easily.",
        ingredients=[
            I("1 cup (244 g) Cream of Rice cooked with water", "08101", 244,
              label="plain Cream of Rice (ingredient: rice); cook with water"),
            I("1/2 cup (122 g) diced peaches canned in water/juice", "09237", 122),
            I("1/4 cup (61 g) skim milk", "01085", 61, label=L_MILK),
            I("1 tsp brown sugar or honey", "19334", 4.5),
            I("1/8 tsp ground cinnamon", "02010", 0.33),
        ],
        steps=["Cook Cream of Rice with water per the box (no butter).",
               "Top with peaches, a splash of skim milk, brown sugar and cinnamon."],
        flavor="Tastes like peach cobbler for breakfast.",
    ),
]
