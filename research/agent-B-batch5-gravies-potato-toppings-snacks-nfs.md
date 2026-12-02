# Agent B — batch 5: gravies, baked-potato toppings, savory snacks & cooked mains (NFS-built, computed)

> ℹ️ **Neutropenia status:** built to E's NEUTROPENIC_STANDARD from the start. Each proposed verdict is in the
> NFS summary at the end, pending E's ruling and the oncology team's rules.

Batch 5 is B's first batch written **after** the neutropenia update. It is built to auditor E's
`audit/NEUTROPENIC_STANDARD.md` from the start, so it carries no HOLD-for-rewrite items. It fills E5's remaining gaps:
**fat-free gravies without broth**, **baked-potato toppings** and **savory no-oil snacks**, plus cooked
bean-free mains and sides (mushrooms, okra, daikon, kohlrabi, rutabaga, spaghetti squash, sauerkraut).

NFS design rules used in every recipe:
- Every fresh vegetable, scallion, mushroom and egg white is heated in the method.
- Dried spices go in before or during the heat, never sprinkled on after.
- Citrus is bottled pasteurized only (09153).
- No honey, sprouts, raw berries, melon or frozen-uncooked fruit.
- Egg whites are pasteurized and cooked to 160 °F.
- Leftovers are chilled within 2 h and eaten within 2 days; soups and gravies are reheated to a boil, other dishes to 165 °F.

The generator checks each proposed verdict mechanically: for N-OK, every ingredient listed as eaten
uncooked must be SHELF or COOKED-STATE in `agent_b_nfs_handling.CLASS`. Every weight is **as purchased**
(raw, frozen-unprepared, canned, or dry rice 20050). There are no cooked-weight proxies, so the computed number is the dry basis. These are USDA-average estimates,
not assays, and untested in a kitchen. The care team decides.

| Recipe | Serving | Fat g/serving | Sat fat g | Chol mg | Sodium mg | kcal | Auditor-E badge |
|---|---|---|---|---|---|---|---|
| [Crimini Mushroom Gravy (fat-free, no broth)](#crimini-mushroom-gravy-fat-free-no-broth) | 1/4 cup (1/8 of batch) | 0.055 | 0.012 | 0 | 76 | 20 | TRACE |
| [Caramelized-Onion Gravy (water-caramelized, no butter)](#caramelized-onion-gravy-water-caramelized-no-butter) | 1/4 cup (1/8 of batch) | 0.058 | 0.022 | 0 | 76 | 31 | TRACE |
| [Smothered Baked Potato with Crimini Gravy](#smothered-baked-potato-with-crimini-gravy) | 1 potato + 1/2 cup gravy | 0.258 | 0.073 | 0 | 162 | 196 | FAT-FREE |
| [Broccoli & Skim 'Cheese-less' Sauce Baked Potato](#broccoli-skim-cheese-less-sauce-baked-potato) | 1 potato + topping | 0.427 | 0.146 | 2 | 231 | 226 | FAT-FREE |
| [Salt & Vinegar Baked Potato Crisps (no oil)](#salt-vinegar-baked-potato-crisps-no-oil) | ~1 cup crisps (1/3 of batch) | 0.080 | 0.026 | 0 | 199 | 81 | TRACE |
| [Smoky Crimini 'Jerky' Chips](#smoky-crimini-jerky-chips) | 1/4 of batch (~1/3 cup) | 0.129 | 0.019 | 0 | 294 | 28 | FAT-FREE |
| [Toasted Garlic-Onion Corn Flake Snack Mix](#toasted-garlic-onion-corn-flake-snack-mix) | 1 cup (1/3 of batch) | 0.136 | 0.037 | 0 | 397 | 106 | FAT-FREE |
| [Jicama Oven Fries](#jicama-oven-fries) | ~1 cup fries (1/4 of batch) | 0.133 | 0.030 | 0 | 154 | 49 | FAT-FREE |
| [Hot & Sour Soup (no tofu, egg-white ribbons)](#hot-sour-soup-no-tofu-egg-white-ribbons) | ~1 1/4 cups (1/4 of pot) | 0.291 | 0.049 | 0 | 352 | 61 | FAT-FREE |
| [Crimini Mushroom 'Risotto' (skim milk, no butter or cheese)](#crimini-mushroom-risotto-skim-milk-no-butter-or-cheese) | ~3/4 cup (1/4 of batch) | 0.338 | 0.098 | 1 | 168 | 169 | FAT-FREE |
| [Southern Okra & Tomato Stew (no bacon)](#southern-okra-tomato-stew-no-bacon) | ~3/4 cup (1/5 of pot) | 0.392 | 0.081 | 0 | 128 | 43 | FAT-FREE |
| [Braised Butternut Squash in Quick Tomato Sauce](#braised-butternut-squash-in-quick-tomato-sauce) | ~3/4 cup (1/4 of batch) | 0.295 | 0.057 | 0 | 170 | 100 | FAT-FREE |
| [Rutabaga-Potato Mash](#rutabaga-potato-mash) | ~3/4 cup (1/4 of batch) | 0.206 | 0.058 | 1 | 171 | 97 | FAT-FREE |
| [Sauerkraut, Apple & Potato Skillet](#sauerkraut-apple-potato-skillet) | ~1 cup (1/4 of batch) | 0.325 | 0.082 | 0 | 419 | 118 | FAT-FREE |
| [Simmered Daikon with Ginger & Scallion (nimono-style)](#simmered-daikon-with-ginger-scallion-nimono-style) | ~3/4 cup (1/4 of batch) | 0.172 | 0.045 | 0 | 318 | 38 | FAT-FREE |
| [Steamed Kohlrabi & Carrot Coins with Dill](#steamed-kohlrabi-carrot-coins-with-dill) | ~3/4 cup (1/4 of batch) | 0.234 | 0.033 | 0 | 201 | 49 | FAT-FREE |

## Crimini Mushroom Gravy (fat-free, no broth)

Yield: 8 servings (1/4 cup (1/8 of batch); batch ≈ 826 g before cooking losses). **Per serving: 0.055 g fat, 0.012 g sat fat, 0 mg cholesterol, 76 mg sodium, 20 kcal, 1.1 g protein, 0.4 g fiber. Badge: TRACE.**

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---|---|---|
| 8 oz sliced crimini (brown) mushrooms | 227 g | Mushrooms, brown, italian, or crimini, raw (11266) | 0.227 |
| 1/2 cup chopped | 80 g | Onions, raw (11282) | 0.080 |
| 2 cloves | 6 g | Garlic, raw (11215) | 0.030 |
| 1 Tbsp low-sodium soy sauce | 16 g | Soy sauce made from soy and wheat (shoyu), low sodium (16424) | 0.048 |
| 2 Tbsp | 16 g | Cornstarch (20027) | 0.008 |
| 1/2 tsp | 0.5 g | Spices, thyme, dried (02042) | 0.037 ⚠️ fatty spice |
| 1/8 tsp | 0.3 g | Spices, pepper, black (02030) | 0.010 ⚠️ fatty spice |
| 2 cups, divided | 480 g | Beverages, water, tap, municipal (14429) | 0.000 |

**Method**

1. Water-sauté the chopped onion, garlic and sliced crimini mushrooms with the thyme and pepper in 1/4 cup of the measured water, covered, 6–8 min, until the mushrooms are soft and have released their liquid.
2. Add 1 1/2 cups more water and the shoyu; simmer 5 min.
3. Whisk the cornstarch into the last 1/4 cup of cold water, stir it in and boil 1 min until thick and glossy. Use within 2 days; reheat to a boil.

_Every ingredient in the table is used at exactly its listed gram weight. Nothing else is added, there are no optional extras or substitutions, and "season" or "everything" means the listed amounts. Serve equal shares by weight of the finished batch. Stir soups and stews well and split solids and liquid evenly; for assembled bowls, divide each component equally._

_Largest fat source: Mushrooms, brown, italian, or crimini, raw (0.227 g of 0.440 g batch total)._

## Caramelized-Onion Gravy (water-caramelized, no butter)

Yield: 8 servings (1/4 cup (1/8 of batch); batch ≈ 928 g before cooking losses). **Per serving: 0.058 g fat, 0.022 g sat fat, 0 mg cholesterol, 76 mg sodium, 31 kcal, 0.7 g protein, 0.9 g fiber. Badge: TRACE.**

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---|---|---|
| 3 medium, thinly sliced | 400 g | Onions, raw (11282) | 0.400 |
| 1 Tbsp | 16 g | Vinegar, balsamic (02069) | 0.000 |
| 1 Tbsp low-sodium soy sauce | 16 g | Soy sauce made from soy and wheat (shoyu), low sodium (16424) | 0.048 |
| 2 Tbsp | 16 g | Cornstarch (20027) | 0.008 |
| 1/8 tsp | 0.3 g | Spices, pepper, black (02030) | 0.010 ⚠️ fatty spice |
| 2 cups, divided | 480 g | Beverages, water, tap, municipal (14429) | 0.000 |

**Method**

1. Cook the thinly sliced onions in a covered nonstick pan over medium-low heat 25–30 min, adding a splash of the measured water whenever they stick, until deep golden. Stir in the pepper for the last minute.
2. Add the balsamic, shoyu and all but 1/4 cup of the water; simmer 5 min.
3. Whisk the cornstarch into the last 1/4 cup of cold water, stir it in and boil 1 min until thick. Use within 2 days; reheat to a boil.

_Every ingredient in the table is used at exactly its listed gram weight. Nothing else is added, there are no optional extras or substitutions, and "season" or "everything" means the listed amounts. Serve equal shares by weight of the finished batch. Stir soups and stews well and split solids and liquid evenly; for assembled bowls, divide each component equally._

_Largest fat source: Onions, raw (0.400 g of 0.466 g batch total)._

## Smothered Baked Potato with Crimini Gravy

Yield: 1 servings (1 potato + 1/2 cup gravy; batch ≈ 405 g before cooking losses). **Per serving: 0.258 g fat, 0.073 g sat fat, 0 mg cholesterol, 162 mg sodium, 196 kcal, 6.3 g protein, 3.4 g fiber. Badge: FAT-FREE.**

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---|---|---|
| 1 medium russet, ~7 oz raw | 200 g | Potatoes, russet, flesh and skin, raw (11353) | 0.160 |
| 2 oz sliced | 57 g | Mushrooms, brown, italian, or crimini, raw (11266) | 0.057 |
| 2 Tbsp chopped | 20 g | Onions, raw (11282) | 0.020 |
| 1 tsp low-sodium soy sauce | 4 g | Soy sauce made from soy and wheat (shoyu), low sodium (16424) | 0.012 |
| 1/2 Tbsp | 4 g | Cornstarch (20027) | 0.002 |
| pinch | 0.1 g | Spices, thyme, dried (02042) | 0.007 ⚠️ fatty spice |
| 1/2 cup, divided | 120 g | Beverages, water, tap, municipal (14429) | 0.000 |

**Method**

1. Pierce the scrubbed russet and bake it at 425 °F for 45–60 min until tender (no oil).
2. Meanwhile water-sauté the onion, mushrooms and thyme in 2 Tbsp of the water 5 min. Add the rest of the water (keep 2 Tbsp back) and the shoyu and simmer 3 min. Stir the cornstarch into the reserved cold water, add it and boil 1 min.
3. Split the potato and pour the hot gravy over it.

_Every ingredient in the table is used at exactly its listed gram weight. Nothing else is added, there are no optional extras or substitutions, and "season" or "everything" means the listed amounts. Serve equal shares by weight of the finished batch. Stir soups and stews well and split solids and liquid evenly; for assembled bowls, divide each component equally._

_Largest fat source: Potatoes, russet, flesh and skin, raw (0.160 g of 0.258 g batch total)._

## Broccoli & Skim 'Cheese-less' Sauce Baked Potato

Yield: 1 servings (1 potato + topping; batch ≈ 362 g before cooking losses). **Per serving: 0.427 g fat, 0.146 g sat fat, 2 mg cholesterol, 231 mg sodium, 226 kcal, 9.6 g protein, 4.2 g fiber. Badge: FAT-FREE.**

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---|---|---|
| 1 small-medium russet, ~6 oz raw | 170 g | Potatoes, russet, flesh and skin, raw (11353) | 0.136 |
| 2/3 cup frozen chopped | 60 g | Broccoli, frozen, chopped, unprepared (11092) | 0.174 |
| 1/2 cup | 122 g | Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim) (01085) | 0.098 |
| 1 Tbsp | 8 g | Cornstarch (20027) | 0.004 |
| scant 1/4 tsp | 0.5 g | Spices, garlic powder (02020) | 0.004 |
| scant 1/4 tsp | 0.5 g | Spices, onion powder (02026) | 0.005 |
| pinch (color) | 0.2 g | Spices, turmeric, ground (02043) | 0.007 ⚠️ fatty spice |
| pinch | 0.4 g | Salt, table (02047) | 0.000 |

**Method**

1. Bake the scrubbed russet at 425 °F for 45–60 min until tender (no oil).
2. Boil the frozen chopped broccoli 5–6 min until tender and steaming hot; drain. The cooking water is poured off and not counted (A45).
3. Whisk the cornstarch, garlic powder, onion powder, turmeric and salt into the cold skim milk. Bring to a boil, stirring, and boil 1 min until thick.
4. Split the potato, top it with the broccoli and pour on the hot sauce.

_Every ingredient in the table is used at exactly its listed gram weight. Nothing else is added, there are no optional extras or substitutions, and "season" or "everything" means the listed amounts. Serve equal shares by weight of the finished batch. Stir soups and stews well and split solids and liquid evenly; for assembled bowls, divide each component equally._

_Largest fat source: Broccoli, frozen, chopped, unprepared (0.174 g of 0.427 g batch total)._

## Salt & Vinegar Baked Potato Crisps (no oil)

Yield: 3 servings (~1 cup crisps (1/3 of batch); batch ≈ 332 g before cooking losses). **Per serving: 0.080 g fat, 0.026 g sat fat, 0 mg cholesterol, 199 mg sodium, 81 kcal, 2.1 g protein, 1.3 g fiber. Badge: TRACE.**

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---|---|---|
| 2 small russets | 300 g | Potatoes, russet, flesh and skin, raw (11353) | 0.240 |
| 2 Tbsp | 30 g | Vinegar, distilled (02053) | 0.000 |
| 1/4 tsp | 1.5 g | Salt, table (02047) | 0.000 |

**Method**

1. Scrub the russets and slice them 1/16 inch thick on a mandoline. Toss with the vinegar and salt and let stand 10 min.
2. Lay the slices in one layer on parchment-lined sheets (no spray) and bake at 400 °F for 15–25 min, rotating the pans, until golden and crisp. Pull out any thin slices that brown early. Cool on the pan.

_Every ingredient in the table is used at exactly its listed gram weight. Nothing else is added, there are no optional extras or substitutions, and "season" or "everything" means the listed amounts. Serve equal shares by weight of the finished batch. Stir soups and stews well and split solids and liquid evenly; for assembled bowls, divide each component equally._

_Largest fat source: Potatoes, russet, flesh and skin, raw (0.240 g of 0.240 g batch total)._

## Smoky Crimini 'Jerky' Chips

Yield: 4 servings (1/4 of batch (~1/3 cup); batch ≈ 390 g before cooking losses). **Per serving: 0.129 g fat, 0.019 g sat fat, 0 mg cholesterol, 294 mg sodium, 28 kcal, 2.9 g protein, 0.6 g fiber. Badge: FAT-FREE.**

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---|---|---|
| 12 oz | 340 g | Mushrooms, brown, italian, or crimini, raw (11266) | 0.340 |
| 2 Tbsp low-sodium soy sauce | 32 g | Soy sauce made from soy and wheat (shoyu), low sodium (16424) | 0.096 |
| 1 Tbsp | 16 g | Vinegar, balsamic (02069) | 0.000 |
| scant 1/4 tsp smoked paprika | 0.5 g | Spices, paprika (02028) | 0.064 ⚠️ fatty spice |
| 1/3 tsp | 1 g | Spices, garlic powder (02020) | 0.007 |
| pinch | 0.2 g | Spices, pepper, black (02030) | 0.007 ⚠️ fatty spice |

**Method**

1. Slice the crimini mushrooms 1/4 inch thick. Toss with the shoyu, balsamic, smoked paprika, garlic powder and pepper.
2. Spread on parchment and bake at 250 °F for 1 1/2–2 h, turning once, until dark, chewy and dry at the edges. Cool, then refrigerate airtight and eat within 2 days.

_Every ingredient in the table is used at exactly its listed gram weight. Nothing else is added, there are no optional extras or substitutions, and "season" or "everything" means the listed amounts. Serve equal shares by weight of the finished batch. Stir soups and stews well and split solids and liquid evenly; for assembled bowls, divide each component equally._

_Largest fat source: Mushrooms, brown, italian, or crimini, raw (0.340 g of 0.514 g batch total)._

## Toasted Garlic-Onion Corn Flake Snack Mix

Yield: 3 servings (1 cup (1/3 of batch); batch ≈ 133 g before cooking losses). **Per serving: 0.136 g fat, 0.037 g sat fat, 0 mg cholesterol, 397 mg sodium, 106 kcal, 2.7 g protein, 1.1 g fiber. Badge: FAT-FREE.**

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---|---|---|
| 3 cups | 84 g | Cereals ready-to-eat, KELLOGG, KELLOGG'S Corn Flakes (08020) | 0.336 |
| 1 Tbsp low-sodium soy sauce | 16 g | Soy sauce made from soy and wheat (shoyu), low sodium (16424) | 0.048 |
| 2 Tbsp | 30 g | Beverages, water, tap, municipal (14429) | 0.000 |
| 1/2 tsp | 1.6 g | Spices, garlic powder (02020) | 0.012 |
| 1/2 tsp | 1.2 g | Spices, onion powder (02026) | 0.012 |

**Method**

1. Stir the shoyu, water, garlic powder and onion powder together. Toss with the corn flakes in a bowl until evenly damp.
2. Spread on parchment and bake at 250 °F for 15–20 min, stirring every 5 min, until dry and crisp. Cool and store airtight.

_Every ingredient in the table is used at exactly its listed gram weight. Nothing else is added, there are no optional extras or substitutions, and "season" or "everything" means the listed amounts. Serve equal shares by weight of the finished batch. Stir soups and stews well and split solids and liquid evenly; for assembled bowls, divide each component equally._

_Largest fat source: Cereals ready-to-eat, KELLOGG, KELLOGG'S Corn Flakes (0.336 g of 0.408 g batch total)._

## Jicama Oven Fries

Yield: 4 servings (~1 cup fries (1/4 of batch); batch ≈ 504 g before cooking losses). **Per serving: 0.133 g fat, 0.030 g sat fat, 0 mg cholesterol, 154 mg sodium, 49 kcal, 1.0 g protein, 6.2 g fiber. Badge: FAT-FREE.**

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---|---|---|
| 1 medium jicama, peeled | 500 g | Yambean (jicama), raw (11603) | 0.450 |
| 1/2 tsp | 1.6 g | Spices, garlic powder (02020) | 0.012 |
| scant 1/4 tsp | 0.5 g | Spices, chili powder (02009) | 0.071 ⚠️ fatty spice |
| 1/4 tsp | 1.5 g | Salt, table (02047) | 0.000 |

**Method**

1. Peel the jicama, cut it into 1/2-inch sticks and boil 8 min; drain well and pat dry. The cooking water is poured off and not counted (A45).
2. Toss with the garlic powder, chili powder and salt. Bake on parchment at 425 °F for 25–30 min, turning once, until the edges brown. Jicama stays slightly crunchy.

_Every ingredient in the table is used at exactly its listed gram weight. Nothing else is added, there are no optional extras or substitutions, and "season" or "everything" means the listed amounts. Serve equal shares by weight of the finished batch. Stir soups and stews well and split solids and liquid evenly; for assembled bowls, divide each component equally._

_Largest fat source: Yambean (jicama), raw (0.450 g of 0.533 g batch total)._

## Hot & Sour Soup (no tofu, egg-white ribbons)

Yield: 4 servings (~1 1/4 cups (1/4 of pot); batch ≈ 1481 g before cooking losses). **Per serving: 0.291 g fat, 0.049 g sat fat, 0 mg cholesterol, 352 mg sodium, 61 kcal, 5.0 g protein, 1.4 g fiber. Badge: FAT-FREE.**

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---|---|---|
| 4 cups | 950 g | Beverages, water, tap, municipal (14429) | 0.000 |
| 4 oz sliced | 113 g | Mushrooms, brown, italian, or crimini, raw (11266) | 0.113 |
| 1 can (8 oz), drained (can liquid poured off), cut in strips | 130 g | Bamboo shoots, canned, drained solids (11028) | 0.520 |
| 1 small, julienned | 60 g | Carrots, raw (11124) | 0.144 |
| 1 Tbsp grated | 6 g | Ginger root, raw (11216) | 0.045 |
| 1/2 tsp | 1 g | Spices, pepper, white (02032) | 0.021 ⚠️ fatty spice |
| 2 Tbsp low-sodium soy sauce | 32 g | Soy sauce made from soy and wheat (shoyu), low sodium (16424) | 0.096 |
| 3 Tbsp | 45 g | Vinegar, distilled (02053) | 0.000 |
| 1 tsp | 4 g | Sugars, granulated (19335) | 0.000 |
| 2 Tbsp | 16 g | Cornstarch (20027) | 0.008 |
| 3 large egg whites (pasteurized) | 99 g | Egg, white, raw, fresh (01124) | 0.168 |
| 1/4 cup sliced | 25 g | Onions, spring or scallions (includes tops and bulb), raw (11291) | 0.048 |

**Method**

1. Simmer the water with the sliced mushrooms, bamboo shoots, julienned carrot, ginger and white pepper 8 min.
2. Add the shoyu, vinegar and sugar. Whisk the cornstarch into 1/4 cup of the soup (cooled a little in a cup), stir it back in and simmer 1 min until lightly thickened.
3. Lower to a gentle simmer and slowly pour in the pasteurized egg whites, stirring once to form ribbons. Add the sliced scallions and simmer 2 min more, until the egg is firm (160 °F). Serve hot.

_Every ingredient in the table is used at exactly its listed gram weight. Nothing else is added, there are no optional extras or substitutions, and "season" or "everything" means the listed amounts. Serve equal shares by weight of the finished batch. Stir soups and stews well and split solids and liquid evenly; for assembled bowls, divide each component equally._

_Largest fat source: Bamboo shoots, canned, drained solids (0.520 g of 1.163 g batch total)._

## Crimini Mushroom 'Risotto' (skim milk, no butter or cheese)

Yield: 4 servings (~3/4 cup (1/4 of batch); batch ≈ 1307 g before cooking losses). **Per serving: 0.338 g fat, 0.098 g sat fat, 1 mg cholesterol, 168 mg sodium, 169 kcal, 5.3 g protein, 1.3 g fiber. Badge: FAT-FREE.**

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---|---|---|
| 3/4 cup raw (weighed DRY) | 150 g | Rice, white, medium-grain, raw, enriched (20050) | 0.870 |
| 8 oz sliced | 227 g | Mushrooms, brown, italian, or crimini, raw (11266) | 0.227 |
| 1/2 cup chopped | 80 g | Onions, raw (11282) | 0.080 |
| 2 cloves | 6 g | Garlic, raw (11215) | 0.030 |
| 1/2 tsp | 0.5 g | Spices, thyme, dried (02042) | 0.037 ⚠️ fatty spice |
| 1/2 cup | 122 g | Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim) (01085) | 0.098 |
| 1/8 tsp | 0.3 g | Spices, pepper, black (02030) | 0.010 ⚠️ fatty spice |
| 1/4 tsp | 1.5 g | Salt, table (02047) | 0.000 |
| 3 cups, hot, divided | 720 g | Beverages, water, tap, municipal (14429) | 0.000 |

**Method**

1. Water-sauté the onion, garlic, sliced mushrooms and thyme in 1/4 cup of the measured water 6 min.
2. Add the RAW medium-grain rice and stir 1 min. Add the hot water 1/2 cup at a time, stirring often, until the rice is creamy and tender (about 20 min).
3. Stir in the skim milk and pepper and simmer 2 min more, stirring. Serve hot; chill leftovers within 2 h.

_Every ingredient in the table is used at exactly its listed gram weight. Nothing else is added, there are no optional extras or substitutions, and "season" or "everything" means the listed amounts. Serve equal shares by weight of the finished batch. Stir soups and stews well and split solids and liquid evenly; for assembled bowls, divide each component equally._

_Largest fat source: Rice, white, medium-grain, raw, enriched (0.870 g of 1.352 g batch total)._

## Southern Okra & Tomato Stew (no bacon)

Yield: 5 servings (~3/4 cup (1/5 of pot); batch ≈ 959 g before cooking losses). **Per serving: 0.392 g fat, 0.081 g sat fat, 0 mg cholesterol, 128 mg sodium, 43 kcal, 2.0 g protein, 3.4 g fiber. Badge: FAT-FREE.**

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---|---|---|
| 10 oz bag, sliced | 300 g | Okra, frozen, unprepared (11280) | 0.750 |
| 1 can (14.5 oz) | 411 g | Tomatoes, red, ripe, canned, packed in tomato juice, no salt added (11885) | 1.028 |
| 3/4 cup chopped | 120 g | Onions, raw (11282) | 0.120 |
| 2 cloves | 6 g | Garlic, raw (11215) | 0.030 |
| 1/4 tsp | 0.3 g | Spices, thyme, dried (02042) | 0.022 ⚠️ fatty spice |
| 1/8 tsp | 0.3 g | Spices, pepper, black (02030) | 0.010 ⚠️ fatty spice |
| 1/4 tsp | 1.5 g | Salt, table (02047) | 0.000 |
| 1/2 cup, divided | 120 g | Beverages, water, tap, municipal (14429) | 0.000 |

**Method**

1. Water-sauté the onion and garlic with the thyme and pepper in 1/4 cup of the water, 4 min.
2. Add the frozen okra, tomatoes with their juice, the rest of the water and the salt. Simmer covered 20 min, until the okra is tender.

_Every ingredient in the table is used at exactly its listed gram weight. Nothing else is added, there are no optional extras or substitutions, and "season" or "everything" means the listed amounts. Serve equal shares by weight of the finished batch. Stir soups and stews well and split solids and liquid evenly; for assembled bowls, divide each component equally._

_Largest fat source: Tomatoes, red, ripe, canned, packed in tomato juice, no salt added (1.028 g of 1.960 g batch total)._

## Braised Butternut Squash in Quick Tomato Sauce

Yield: 4 servings (~3/4 cup (1/4 of batch); batch ≈ 912 g before cooking losses). **Per serving: 0.295 g fat, 0.057 g sat fat, 0 mg cholesterol, 170 mg sodium, 100 kcal, 3.4 g protein, 3.2 g fiber. Badge: FAT-FREE.**

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---|---|---|
| 14 oz frozen cubes | 400 g | Squash, winter, butternut, frozen, unprepared (11487) | 0.400 |
| 1 1/4 cups no-salt tomato puree | 300 g | Tomato products, canned, puree, without salt added (11547) | 0.630 |
| 1/2 cup chopped | 80 g | Onions, raw (11282) | 0.080 |
| 2 cloves | 6 g | Garlic, raw (11215) | 0.030 |
| 1/2 tsp | 0.5 g | Spices, oregano, dried (02027) | 0.021 ⚠️ fatty spice |
| 1/2 tsp | 0.5 g | Spices, basil, dried (02003) | 0.020 ⚠️ fatty spice |
| 1 tsp | 4 g | Sugars, granulated (19335) | 0.000 |
| 1/4 tsp | 1.5 g | Salt, table (02047) | 0.000 |
| 1/2 cup, divided | 120 g | Beverages, water, tap, municipal (14429) | 0.000 |

**Method**

1. Water-sauté the onion and garlic with the oregano and basil in 2 Tbsp of the water 4 min.
2. Add the frozen butternut cubes, tomato puree, sugar, salt and the remaining water. Cover and simmer 15–20 min, stirring twice, until the squash is tender and the sauce is thick. Serve hot; chill leftovers within 2 h.

_Every ingredient in the table is used at exactly its listed gram weight. Nothing else is added, there are no optional extras or substitutions, and "season" or "everything" means the listed amounts. Serve equal shares by weight of the finished batch. Stir soups and stews well and split solids and liquid evenly; for assembled bowls, divide each component equally._

_Largest fat source: Tomato products, canned, puree, without salt added (0.630 g of 1.182 g batch total)._

## Rutabaga-Potato Mash

Yield: 4 servings (~3/4 cup (1/4 of batch); batch ≈ 722 g before cooking losses). **Per serving: 0.206 g fat, 0.058 g sat fat, 1 mg cholesterol, 171 mg sodium, 97 kcal, 3.4 g protein, 2.7 g fiber. Badge: FAT-FREE.**

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---|---|---|
| 1 small, peeled | 300 g | Rutabagas, raw (11435) | 0.480 |
| 2 small | 300 g | Potatoes, russet, flesh and skin, raw (11353) | 0.240 |
| 1/2 cup | 120 g | Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim) (01085) | 0.096 |
| 1/8 tsp | 0.3 g | Spices, pepper, black (02030) | 0.010 ⚠️ fatty spice |
| 1/4 tsp | 1.5 g | Salt, table (02047) | 0.000 |

**Method**

1. Peel and cube the rutabaga and potatoes. Boil the rutabaga 10 min, add the potatoes and boil 15 min more, until both are very tender; drain. The cooking water is poured off and not counted (A45).
2. Heat the skim milk with the pepper and salt until steaming. Mash it into the vegetables.

_Every ingredient in the table is used at exactly its listed gram weight. Nothing else is added, there are no optional extras or substitutions, and "season" or "everything" means the listed amounts. Serve equal shares by weight of the finished batch. Stir soups and stews well and split solids and liquid evenly; for assembled bowls, divide each component equally._

_Largest fat source: Rutabagas, raw (0.480 g of 0.826 g batch total)._

## Sauerkraut, Apple & Potato Skillet

Yield: 4 servings (~1 cup (1/4 of batch); batch ≈ 1050 g before cooking losses). **Per serving: 0.325 g fat, 0.082 g sat fat, 0 mg cholesterol, 419 mg sodium, 118 kcal, 3.1 g protein, 4.9 g fiber. Badge: FAT-FREE.**

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---|---|---|
| 3 medium, diced | 450 g | Potatoes, red, flesh and skin, raw (11355) | 0.630 |
| 1 cup | 240 g | Sauerkraut, canned, solids and liquids (11439) | 0.336 |
| 1 small, sliced | 120 g | Onions, raw (11282) | 0.120 |
| 1 small, diced | 120 g | Apples, raw, with skin (09003) | 0.204 |
| 1/8 tsp | 0.3 g | Spices, pepper, black (02030) | 0.010 ⚠️ fatty spice |
| 1/2 cup, divided | 120 g | Beverages, water, tap, municipal (14429) | 0.000 |

**Method**

1. Boil the diced red potatoes 10 min until just tender; drain. The cooking water is poured off and not counted (A45).
2. Water-sauté the onion and the diced apple with the pepper in 1/4 cup of the water 5 min. Add the sauerkraut with its liquid, the potatoes and the rest of the water. Cover and simmer 10 min, stirring once, until everything is steaming hot.

_Every ingredient in the table is used at exactly its listed gram weight. Nothing else is added, there are no optional extras or substitutions, and "season" or "everything" means the listed amounts. Serve equal shares by weight of the finished batch. Stir soups and stews well and split solids and liquid evenly; for assembled bowls, divide each component equally._

_Largest fat source: Potatoes, red, flesh and skin, raw (0.630 g of 1.300 g batch total)._

## Simmered Daikon with Ginger & Scallion (nimono-style)

Yield: 4 servings (~3/4 cup (1/4 of batch); batch ≈ 931 g before cooking losses). **Per serving: 0.172 g fat, 0.045 g sat fat, 0 mg cholesterol, 318 mg sodium, 38 kcal, 1.6 g protein, 2.2 g fiber. Badge: FAT-FREE.**

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---|---|---|
| 1 medium daikon, peeled | 500 g | Radishes, oriental, raw (11430) | 0.500 |
| 1 1/2 cups | 360 g | Beverages, water, tap, municipal (14429) | 0.000 |
| 1 Tbsp sliced | 6 g | Ginger root, raw (11216) | 0.045 |
| 2 Tbsp low-sodium soy sauce | 32 g | Soy sauce made from soy and wheat (shoyu), low sodium (16424) | 0.096 |
| 2 tsp | 8 g | Sugars, granulated (19335) | 0.000 |
| 1/4 cup sliced | 25 g | Onions, spring or scallions (includes tops and bulb), raw (11291) | 0.048 |

**Method**

1. Peel the daikon and cut it into 3/4-inch half-moons. Simmer covered in the water with the ginger, shoyu and sugar 25–30 min, until a knife slides through.
2. Add the sliced scallions and simmer 2 min more. Serve hot with the cooking liquid.

_Every ingredient in the table is used at exactly its listed gram weight. Nothing else is added, there are no optional extras or substitutions, and "season" or "everything" means the listed amounts. Serve equal shares by weight of the finished batch. Stir soups and stews well and split solids and liquid evenly; for assembled bowls, divide each component equally._

_Largest fat source: Radishes, oriental, raw (0.500 g of 0.689 g batch total)._

## Steamed Kohlrabi & Carrot Coins with Dill

Yield: 4 servings (~3/4 cup (1/4 of batch); batch ≈ 618 g before cooking losses). **Per serving: 0.234 g fat, 0.033 g sat fat, 0 mg cholesterol, 201 mg sodium, 49 kcal, 2.2 g protein, 5.1 g fiber. Badge: FAT-FREE.**

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---|---|---|
| 2 medium bulbs, peeled | 400 g | Kohlrabi, raw (11241) | 0.400 |
| 3 medium | 200 g | Carrots, raw (11124) | 0.480 |
| 1 Tbsp bottled pasteurized | 15 g | Lemon juice from concentrate, canned or bottled (09153) | 0.011 |
| 1 tsp | 1 g | Spices, dill weed, dried (02017) | 0.044 ⚠️ fatty spice |
| 1/4 tsp | 1.5 g | Salt, table (02047) | 0.000 |

**Method**

1. Peel the kohlrabi and cut it and the carrots into 1/4-inch coins. Steam over boiling water 8–10 min until tender. The steaming water is poured off and not counted (A45).
2. Move to a skillet with the bottled lemon juice, dried dill and salt and toss over medium heat 1–2 min until the liquid is absorbed.

_Every ingredient in the table is used at exactly its listed gram weight. Nothing else is added, there are no optional extras or substitutions, and "season" or "everything" means the listed amounts. Serve equal shares by weight of the finished batch. Stir soups and stews well and split solids and liquid evenly; for assembled bowls, divide each component equally._

_Largest fat source: Carrots, raw (0.480 g of 0.934 g batch total)._

## NFS summary (B's proposed verdicts, for E to rule on)

| Recipe | Proposed verdict | Eaten uncooked | Heat-treated classes in method |
|---|---|---|---|
| Crimini Mushroom Gravy (fat-free, no broth) | N-OK | none | COOK, NEVER-RAW, WASHED-RAW |
| Caramelized-Onion Gravy (water-caramelized, no butter) | N-OK | none | COOK, WASHED-RAW |
| Smothered Baked Potato with Crimini Gravy | N-OK | none | COOK, NEVER-RAW, WASHED-RAW |
| Broccoli & Skim 'Cheese-less' Sauce Baked Potato | N-OK | none | COOK, NEVER-RAW |
| Salt & Vinegar Baked Potato Crisps (no oil) | N-OK | none | COOK |
| Smoky Crimini 'Jerky' Chips | N-OK | none | COOK, NEVER-RAW |
| Toasted Garlic-Onion Corn Flake Snack Mix | N-OK | none | COOK |
| Jicama Oven Fries | N-OK | none | COOK |
| Hot & Sour Soup (no tofu, egg-white ribbons) | N-OK | none | COOK, NEVER-RAW, WASHED-RAW |
| Crimini Mushroom 'Risotto' (skim milk, no butter or cheese) | N-OK | none | COOK, NEVER-RAW, WASHED-RAW |
| Southern Okra & Tomato Stew (no bacon) | N-OK | none | COOK, WASHED-RAW |
| Braised Butternut Squash in Quick Tomato Sauce | N-OK | none | COOK, WASHED-RAW |
| Rutabaga-Potato Mash | N-OK | none | COOK |
| Sauerkraut, Apple & Potato Skillet | N-OK | none | COOK, WASHED-RAW |
| Simmered Daikon with Ginger & Scallion (nimono-style) | N-OK | none | COOK, NEVER-RAW, WASHED-RAW |
| Steamed Kohlrabi & Carrot Coins with Dill | N-OK | none | COOK, NEVER-RAW, WASHED-RAW |
