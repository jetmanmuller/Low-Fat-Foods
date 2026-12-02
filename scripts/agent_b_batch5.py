"""Agent B — batch 5: E5's remaining gap list (fat-free gravies, baked-potato toppings, savory no-oil
snacks), plus savory mains. Written AFTER the neutropenia update, so every recipe follows
audit/NEUTROPENIC_STANDARD.md (E8) from the start:

- Every fresh vegetable, fresh herb, scallion, mushroom and egg white is heated in the method.
- Dried spices go in BEFORE or DURING cooking. Nothing is sprinkled on after the heat.
- No fresh-squeezed citrus: only bottled pasteurized lemon juice 09153, heated where possible.
- No sprouts, honey, raw berries, melon, frozen-uncooked fruit blends or refrigerated fresh salsa.
- Egg whites must be labelled pasteurized and cooked to 160 °F.
- Leftovers are chilled within 2 h and eaten within 2 days; soups and gravies are reheated to a
  boil, other dishes to 165 °F.

Each recipe carries an `nfs` dict:
- `raw`: SR28 descriptions eaten without heating after they are added (must be SHELF or
  PRECOOKED for N-OK)
- `verdict`: B's proposed NFS verdict

The calculator cross-checks `raw` against the ingredient classes in agent_b_nfs_handling.CLASS
and fails loudly on any mismatch.

Every weight is AS PURCHASED (raw, frozen-unprepared, canned, or dry grain). There are no
cooked-weight proxies, so the computed number is the dry/as-purchased basis that E's rule asks
for. Cooking only removes or adds water, never fat.

Same tuple format and hard bans as earlier batches. No broth, bouillon, Worcestershire, cheese,
oil or spray. Every listed gram is used, and the batch is split into equal shares.
"""

W = "Beverages, water, tap, municipal"
SKIM = "Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim)"
EW = "Egg, white, raw, fresh"
SHOYU = "Soy sauce made from soy and wheat (shoyu), low sodium"
CRIMINI = "Mushrooms, brown, italian, or crimini, raw"
CS = "Cornstarch"
SALT = "Salt, table"
PEP = "Spices, pepper, black"
ONION = "Onions, raw"
GARLIC = "Garlic, raw"
RUSSET = "Potatoes, russet, flesh and skin, raw"
OK = {"raw": [], "verdict": "N-OK"}

BATCH5 = [
    # ------------------------------------------------------------------ gravies (E5 gap)
    {
        "name": "Crimini Mushroom Gravy (fat-free, no broth)",
        "serves": 8, "serving": "1/4 cup (1/8 of batch)",
        "method": ["Water-sauté the chopped onion, garlic and sliced crimini mushrooms with the thyme and pepper in 1/4 cup of the measured water, covered, 6–8 min, until the mushrooms are soft and have released their liquid.",
                   "Add 1 1/2 cups more water and the shoyu; simmer 5 min.",
                   "Whisk the cornstarch into the last 1/4 cup of cold water, stir it in and boil 1 min until thick and glossy. Use within 2 days; reheat to a boil."],
        "ingredients": [(CRIMINI, 227, "8 oz sliced crimini (brown) mushrooms"), (ONION, 80, "1/2 cup chopped"),
                        (GARLIC, 6, "2 cloves"), (SHOYU, 16, "1 Tbsp low-sodium soy sauce"), (CS, 16, "2 Tbsp"),
                        ("Spices, thyme, dried", 0.5, "1/2 tsp"), (PEP, 0.3, "1/8 tsp"), (W, 480, "2 cups, divided")],
        "nfs": OK,
    },
    {
        "name": "Caramelized-Onion Gravy (water-caramelized, no butter)",
        "serves": 8, "serving": "1/4 cup (1/8 of batch)",
        "method": ["Cook the thinly sliced onions in a covered nonstick pan over medium-low heat 25–30 min, adding a splash of the measured water whenever they stick, until deep golden. Stir in the pepper for the last minute.",
                   "Add the balsamic, shoyu and all but 1/4 cup of the water; simmer 5 min.",
                   "Whisk the cornstarch into the last 1/4 cup of cold water, stir it in and boil 1 min until thick. Use within 2 days; reheat to a boil."],
        "ingredients": [(ONION, 400, "3 medium, thinly sliced"), ("Vinegar, balsamic", 16, "1 Tbsp"),
                        (SHOYU, 16, "1 Tbsp low-sodium soy sauce"), (CS, 16, "2 Tbsp"), (PEP, 0.3, "1/8 tsp"),
                        (W, 480, "2 cups, divided")],
        "nfs": OK,
    },
    # ------------------------------------------------------------------ baked-potato toppings (E5 gap)
    {
        "name": "Smothered Baked Potato with Crimini Gravy",
        "serves": 1, "serving": "1 potato + 1/2 cup gravy",
        "method": ["Pierce the scrubbed russet and bake it at 425 °F for 45–60 min until tender (no oil).",
                   "Meanwhile water-sauté the onion, mushrooms and thyme in 2 Tbsp of the water 5 min. Add the rest of the water (keep 2 Tbsp back) and the shoyu and simmer 3 min. Stir the cornstarch into the reserved cold water, add it and boil 1 min.",
                   "Split the potato and pour the hot gravy over it."],
        "ingredients": [(RUSSET, 200, "1 medium russet, ~7 oz raw"), (CRIMINI, 57, "2 oz sliced"),
                        (ONION, 20, "2 Tbsp chopped"), (SHOYU, 4, "1 tsp low-sodium soy sauce"), (CS, 4, "1/2 Tbsp"),
                        ("Spices, thyme, dried", 0.1, "pinch"), (W, 120, "1/2 cup, divided")],
        "nfs": OK,
    },
    {
        "name": "Broccoli & Skim 'Cheese-less' Sauce Baked Potato",
        "serves": 1, "serving": "1 potato + topping",
        "method": ["Bake the scrubbed russet at 425 °F for 45–60 min until tender (no oil).",
                   "Boil the frozen chopped broccoli 5–6 min until tender and steaming hot; drain. The cooking water is poured off and not counted (A45).",
                   "Whisk the cornstarch, garlic powder, onion powder, turmeric and salt into the cold skim milk. Bring to a boil, stirring, and boil 1 min until thick.",
                   "Split the potato, top it with the broccoli and pour on the hot sauce."],
        "ingredients": [(RUSSET, 170, "1 small-medium russet, ~6 oz raw"),
                        ("Broccoli, frozen, chopped, unprepared", 60, "2/3 cup frozen chopped"),
                        (SKIM, 122, "1/2 cup"), (CS, 8, "1 Tbsp"),
                        ("Spices, garlic powder", 0.5, "scant 1/4 tsp"), ("Spices, onion powder", 0.5, "scant 1/4 tsp"),
                        ("Spices, turmeric, ground", 0.2, "pinch (color)"), (SALT, 0.4, "pinch")],
        "nfs": OK,
    },
    # ------------------------------------------------------------------ savory no-oil snacks (E5 gap)
    {
        "name": "Salt & Vinegar Baked Potato Crisps (no oil)",
        "serves": 3, "serving": "~1 cup crisps (1/3 of batch)",
        "method": ["Scrub the russets and slice them 1/16 inch thick on a mandoline. Toss with the vinegar and salt and let stand 10 min.",
                   "Lay the slices in one layer on parchment-lined sheets (no spray) and bake at 400 °F for 15–25 min, rotating the pans, until golden and crisp. Pull out any thin slices that brown early. Cool on the pan."],
        "ingredients": [(RUSSET, 300, "2 small russets"),
                        ("Vinegar, distilled", 30, "2 Tbsp"), (SALT, 1.5, "1/4 tsp")],
        "nfs": OK,
    },
    {
        "name": "Smoky Crimini 'Jerky' Chips",
        "serves": 4, "serving": "1/4 of batch (~1/3 cup)",
        "method": ["Slice the crimini mushrooms 1/4 inch thick. Toss with the shoyu, balsamic, smoked paprika, garlic powder and pepper.",
                   "Spread on parchment and bake at 250 °F for 1 1/2–2 h, turning once, until dark, chewy and dry at the edges. Cool, then refrigerate airtight and eat within 2 days."],
        "ingredients": [(CRIMINI, 340, "12 oz"), (SHOYU, 32, "2 Tbsp low-sodium soy sauce"),
                        ("Vinegar, balsamic", 16, "1 Tbsp"), ("Spices, paprika", 0.5, "scant 1/4 tsp smoked paprika"),
                        ("Spices, garlic powder", 1, "1/3 tsp"), (PEP, 0.2, "pinch")],
        "nfs": OK,
    },
    {
        "name": "Toasted Garlic-Onion Corn Flake Snack Mix",
        "serves": 3, "serving": "1 cup (1/3 of batch)",
        "method": ["Stir the shoyu, water, garlic powder and onion powder together. Toss with the corn flakes in a bowl until evenly damp.",
                   "Spread on parchment and bake at 250 °F for 15–20 min, stirring every 5 min, until dry and crisp. Cool and store airtight."],
        "ingredients": [("Cereals ready-to-eat, KELLOGG, KELLOGG'S Corn Flakes", 84, "3 cups"),
                        (SHOYU, 16, "1 Tbsp low-sodium soy sauce"), (W, 30, "2 Tbsp"),
                        ("Spices, garlic powder", 1.6, "1/2 tsp"), ("Spices, onion powder", 1.2, "1/2 tsp")],
        "nfs": OK,
    },
    {
        "name": "Jicama Oven Fries",
        "serves": 4, "serving": "~1 cup fries (1/4 of batch)",
        "method": ["Peel the jicama, cut it into 1/2-inch sticks and boil 8 min; drain well and pat dry. The cooking water is poured off and not counted (A45).",
                   "Toss with the garlic powder, chili powder and salt. Bake on parchment at 425 °F for 25–30 min, turning once, until the edges brown. Jicama stays slightly crunchy."],
        "ingredients": [("Yambean (jicama), raw", 500, "1 medium jicama, peeled"),
                        ("Spices, garlic powder", 1.6, "1/2 tsp"), ("Spices, chili powder", 0.5, "scant 1/4 tsp"),
                        (SALT, 1.5, "1/4 tsp")],
        "nfs": OK,
    },
    # ------------------------------------------------------------------ savory mains / soups / sides
    {
        "name": "Hot & Sour Soup (no tofu, egg-white ribbons)",
        "serves": 4, "serving": "~1 1/4 cups (1/4 of pot)",
        "method": ["Simmer the water with the sliced mushrooms, bamboo shoots, julienned carrot, ginger and white pepper 8 min.",
                   "Add the shoyu, vinegar and sugar. Whisk the cornstarch into 1/4 cup of the soup (cooled a little in a cup), stir it back in and simmer 1 min until lightly thickened.",
                   "Lower to a gentle simmer and slowly pour in the pasteurized egg whites, stirring once to form ribbons. Add the sliced scallions and simmer 2 min more, until the egg is firm (160 °F). Serve hot."],
        "ingredients": [(W, 950, "4 cups"), (CRIMINI, 113, "4 oz sliced"),
                        ("Bamboo shoots, canned, drained solids", 130, "1 can (8 oz), drained (can liquid poured off), cut in strips"),
                        ("Carrots, raw", 60, "1 small, julienned"), ("Ginger root, raw", 6, "1 Tbsp grated"),
                        ("Spices, pepper, white", 1, "1/2 tsp"), (SHOYU, 32, "2 Tbsp low-sodium soy sauce"),
                        ("Vinegar, distilled", 45, "3 Tbsp"), ("Sugars, granulated", 4, "1 tsp"), (CS, 16, "2 Tbsp"),
                        (EW, 99, "3 large egg whites (pasteurized)"),
                        ("Onions, spring or scallions (includes tops and bulb), raw", 25, "1/4 cup sliced")],
        "nfs": OK,
    },
    {
        "name": "Crimini Mushroom 'Risotto' (skim milk, no butter or cheese)",
        "serves": 4, "serving": "~3/4 cup (1/4 of batch)",
        "method": ["Water-sauté the onion, garlic, sliced mushrooms and thyme in 1/4 cup of the measured water 6 min.",
                   "Add the RAW medium-grain rice and stir 1 min. Add the hot water 1/2 cup at a time, stirring often, until the rice is creamy and tender (about 20 min).",
                   "Stir in the skim milk and pepper and simmer 2 min more, stirring. Serve hot; chill leftovers within 2 h."],
        "ingredients": [("Rice, white, medium-grain, raw, enriched", 150, "3/4 cup raw (weighed DRY)"),
                        (CRIMINI, 227, "8 oz sliced"), (ONION, 80, "1/2 cup chopped"), (GARLIC, 6, "2 cloves"),
                        ("Spices, thyme, dried", 0.5, "1/2 tsp"), (SKIM, 122, "1/2 cup"), (PEP, 0.3, "1/8 tsp"),
                        (SALT, 1.5, "1/4 tsp"), (W, 720, "3 cups, hot, divided")],
        "nfs": OK,
    },
    {
        "name": "Southern Okra & Tomato Stew (no bacon)",
        "serves": 5, "serving": "~3/4 cup (1/5 of pot)",
        "method": ["Water-sauté the onion and garlic with the thyme and pepper in 1/4 cup of the water, 4 min.",
                   "Add the frozen okra, tomatoes with their juice, the rest of the water and the salt. Simmer covered 20 min, until the okra is tender."],
        "ingredients": [("Okra, frozen, unprepared", 300, "10 oz bag, sliced"),
                        ("Tomatoes, red, ripe, canned, packed in tomato juice, no salt added", 411, "1 can (14.5 oz)"),
                        (ONION, 120, "3/4 cup chopped"), (GARLIC, 6, "2 cloves"),
                        ("Spices, thyme, dried", 0.3, "1/4 tsp"), (PEP, 0.3, "1/8 tsp"), (SALT, 1.5, "1/4 tsp"),
                        (W, 120, "1/2 cup, divided")],
        "nfs": OK,
    },
    {
        "name": "Braised Butternut Squash in Quick Tomato Sauce",
        "serves": 4, "serving": "~3/4 cup (1/4 of batch)",
        "method": ["Water-sauté the onion and garlic with the oregano and basil in 2 Tbsp of the water 4 min.",
                   "Add the frozen butternut cubes, tomato puree, sugar, salt and the remaining water. Cover and simmer 15–20 min, stirring twice, until the squash is tender and the sauce is thick. Serve hot; chill leftovers within 2 h."],
        "ingredients": [("Squash, winter, butternut, frozen, unprepared", 400, "14 oz frozen cubes"),
                        ("Tomato products, canned, puree, without salt added", 300, "1 1/4 cups no-salt tomato puree"),
                        (ONION, 80, "1/2 cup chopped"), (GARLIC, 6, "2 cloves"), ("Spices, oregano, dried", 0.5, "1/2 tsp"),
                        ("Spices, basil, dried", 0.5, "1/2 tsp"), ("Sugars, granulated", 4, "1 tsp"),
                        (SALT, 1.5, "1/4 tsp"), (W, 120, "1/2 cup, divided")],
        "nfs": OK,
    },
    {
        "name": "Rutabaga-Potato Mash",
        "serves": 4, "serving": "~3/4 cup (1/4 of batch)",
        "method": ["Peel and cube the rutabaga and potatoes. Boil the rutabaga 10 min, add the potatoes and boil 15 min more, until both are very tender; drain. The cooking water is poured off and not counted (A45).",
                   "Heat the skim milk with the pepper and salt until steaming. Mash it into the vegetables."],
        "ingredients": [("Rutabagas, raw", 300, "1 small, peeled"), (RUSSET, 300, "2 small"),
                        (SKIM, 120, "1/2 cup"), (PEP, 0.3, "1/8 tsp"), (SALT, 1.5, "1/4 tsp")],
        "nfs": OK,
    },
    {
        "name": "Sauerkraut, Apple & Potato Skillet",
        "serves": 4, "serving": "~1 cup (1/4 of batch)",
        "method": ["Boil the diced red potatoes 10 min until just tender; drain. The cooking water is poured off and not counted (A45).",
                   "Water-sauté the onion and the diced apple with the pepper in 1/4 cup of the water 5 min. Add the sauerkraut with its liquid, the potatoes and the rest of the water. Cover and simmer 10 min, stirring once, until everything is steaming hot."],
        "ingredients": [("Potatoes, red, flesh and skin, raw", 450, "3 medium, diced"),
                        ("Sauerkraut, canned, solids and liquids", 240, "1 cup"), (ONION, 120, "1 small, sliced"),
                        ("Apples, raw, with skin", 120, "1 small, diced"), (PEP, 0.3, "1/8 tsp"), (W, 120, "1/2 cup, divided")],
        "nfs": OK,
    },
    {
        "name": "Simmered Daikon with Ginger & Scallion (nimono-style)",
        "serves": 4, "serving": "~3/4 cup (1/4 of batch)",
        "method": ["Peel the daikon and cut it into 3/4-inch half-moons. Simmer covered in the water with the ginger, shoyu and sugar 25–30 min, until a knife slides through.",
                   "Add the sliced scallions and simmer 2 min more. Serve hot with the cooking liquid."],
        "ingredients": [("Radishes, oriental, raw", 500, "1 medium daikon, peeled"), (W, 360, "1 1/2 cups"),
                        ("Ginger root, raw", 6, "1 Tbsp sliced"), (SHOYU, 32, "2 Tbsp low-sodium soy sauce"),
                        ("Sugars, granulated", 8, "2 tsp"),
                        ("Onions, spring or scallions (includes tops and bulb), raw", 25, "1/4 cup sliced")],
        "nfs": OK,
    },
    {
        "name": "Steamed Kohlrabi & Carrot Coins with Dill",
        "serves": 4, "serving": "~3/4 cup (1/4 of batch)",
        "method": ["Peel the kohlrabi and cut it and the carrots into 1/4-inch coins. Steam over boiling water 8–10 min until tender. The steaming water is poured off and not counted (A45).",
                   "Move to a skillet with the bottled lemon juice, dried dill and salt and toss over medium heat 1–2 min until the liquid is absorbed."],
        "ingredients": [("Kohlrabi, raw", 400, "2 medium bulbs, peeled"), ("Carrots, raw", 200, "3 medium"),
                        ("Lemon juice from concentrate, canned or bottled", 15, "1 Tbsp bottled pasteurized"),
                        ("Spices, dill weed, dried", 1, "1 tsp"), (SALT, 1.5, "1/4 tsp")],
        "nfs": OK,
    },
]
