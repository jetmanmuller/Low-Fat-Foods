# Agent B — v2 meals, snacks & desserts (new fat limits)

Written to the #User UPDATE, issue #1, 2026-12-03T14:02:39Z:

- **Meal: at most 3 g fat for the whole plate.** Every component listed is counted: protein, starch, vegetables, sauce, bread and fruit.
- **Snack, dessert or drink: at most 1 g fat.**
- **Produce:** only fruit and vegetables that are easy to scrub clean, plus canned produce and pasteurized juice. Fresh herbs, berries, broccoli, leafy greens and fresh mushrooms are not used; dried herbs and canned versions stand in for them.
- **Standard v3/v4 (the user's decisions of 18:14Z and 20:44Z):** fish only (no shrimp, crab, scallops or other seafood); egg whites or egg substitute only; deli meat only if low-fat chicken or turkey; cooked lean meat is fine; no nuts or peanuts; no sauerkraut. No many-part produce (cabbage, bok choy, celery, scallions, leeks, grapes, cherries, asparagus, okra, Brussels sprouts, fresh or frozen green beans and peas, snow peas). Canned produce is generally allowed (14:02Z), but canned peas, canned green beans, canned cherries and dry split peas are ⚠️ pending your confirmation, because 20:44Z did not mention canned forms. Raisins and dried cranberries are out as a conservative interim choice, not an explicit user ban. Watermelon and honeydew are allowed. Packaged spices, tap water, fat-free sour cream, nonfat mozzarella, paper-filtered coffee and hard fat-free ice cream are approved. The generator fails if a recipe contains a banned item. The pages replaced under these rules are E's recounted versions, copied exactly (`scripts/agent_b_v3_overrides.py`).
- **Other ingredients:** lean fish, lean cooked meat and poultry, egg whites and fat-free dairy are used. Items still uncertain are flagged ⚠️ and collected in [`agent-B-v2-double-check-list.md`](agent-B-v2-double-check-list.md).

Fat is summed from USDA SR28 values for the exact gram weights, with nothing rounded. Following E's V2-1a, dry pasta, rice, oats, couscous and lentils are also counted on the SR28 cooked basis × yield (pasta 2.5, rice 3.0, oats 5.78, couscous 3.03, lentils 2.4), and the higher figure is the one shown and checked. These are estimates, not lab assays, and brands vary, so pick products whose label shows 0 g fat or the lowest fat available. No oil, butter or spray is used.
Because the person has very high cholesterol, saturated fat and cholesterol are shown too, and lean, low-saturated-fat choices are favored.
Safe internal temperatures (USDA FSIS): poultry 165 °F; fish and shellfish 145 °F; pork 145 °F plus a 3-minute rest; egg dishes 160 °F.
Chill leftovers within 2 h and follow the care team's time limit.

| Category | Recipe | Serving | Fat g (screened) | Limit | Sat fat g | Chol mg | Protein g | kcal | Sodium mg | Notes |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| breakfast | [Baked Pumpkin-Spice Oatmeal Squares](#baked-pumpkin-spice-oatmeal-squares) | 1/4 of an 8-inch pan | **2.50** (1.93 as listed) | ≤ 3 | 0.42 | 2 | 10 | 190 | 261 |  |
| breakfast | [Potato & Pepper Egg-White Frittata with Whole-Wheat Toast](#potato-pepper-egg-white-frittata-with-whole-wheat-toast) | 1/4 frittata + 1 slice toast with jam | **1.69** (1.62 as listed) | ≤ 3 | 0.30 | 3 | 24 | 312 | 662 |  |
| breakfast | [Cream of Wheat with Maple Peaches](#cream-of-wheat-with-maple-peaches) | 1 large bowl | **0.92** | ≤ 3 | 0.28 | 6 | 16 | 346 | 304 |  |
| breakfast | [Egg-White, Potato & Black Bean Breakfast Tacos](#egg-white-potato-black-bean-breakfast-tacos) | 2 corn-tortilla tacos | **2.28** (2.18 as listed) | ≤ 3 | 0.33 | 4 | 31 | 374 | 1172 |  |
| breakfast | [Deli Turkey & Egg-White English Muffin with an Orange](#deli-turkey-egg-white-english-muffin-with-an-orange) | 1 sandwich + 1 orange | **2.12** (2.02 as listed) | ≤ 3 | 0.31 | 16 | 31 | 317 | 778 | ⚠️ double-check |
| breakfast | [Shredded Wheat with Skim Milk & Banana](#shredded-wheat-with-skim-milk-banana) | 1 bowl | **1.64** | ≤ 3 | 0.47 | 5 | 15 | 365 | 105 |  |
| breakfast | [Savory Grits Bowl with Egg Whites, Tomato & Green Chiles](#savory-grits-bowl-with-egg-whites-tomato-green-chiles) | 1 bowl | **1.51** (1.41 as listed) | ≤ 3 | 0.28 | 6 | 29 | 351 | 1151 |  |
| breakfast | [Apple-Apricot Oat Porridge with Greek Yogurt](#apple-apricot-oat-porridge-with-greek-yogurt) | 1 bowl | **2.76** (2.19 as listed) | ≤ 3 | 0.41 | 4 | 13 | 222 | 158 | ⚠️ double-check |
| breakfast | [Whole-Wheat French Toast with Warm Peach Compote](#whole-wheat-french-toast-with-warm-peach-compote) | 2 slices + compote | **2.46** | ≤ 3 | 0.50 | 1 | 18 | 330 | 434 |  |
| breakfast | [Whole-Wheat Egg-White Pancakes with Greek Yogurt & Pears](#whole-wheat-egg-white-pancakes-with-greek-yogurt-pears) | 3 pancakes + yogurt + pears | **1.46** | ≤ 3 | 0.31 | 6 | 20 | 386 | 461 |  |
| breakfast | [Cottage Cheese & Pineapple Whole-Wheat Toast with Skim Milk](#cottage-cheese-pineapple-whole-wheat-toast-with-skim-milk) | 1 toast + 1 cup milk | **1.75** | ≤ 3 | 0.57 | 13 | 24 | 300 | 670 |  |
| breakfast | [Ginger Chicken Rice Congee](#ginger-chicken-rice-congee) | about 2 cups | **2.04** (1.96 as listed) | ≤ 3 | 0.44 | 44 | 22 | 273 | 1144 |  |
| breakfast | [Turkey & Red Potato Breakfast Hash with Egg Whites](#turkey-red-potato-breakfast-hash-with-egg-whites) | 1 plate | **2.67** | ≤ 3 | 0.41 | 45 | 32 | 311 | 409 |  |
| breakfast | [Greek Yogurt Parfait with Mandarins & Grape-Nuts](#greek-yogurt-parfait-with-mandarins-grape-nuts) | 1 parfait | **1.24** | ≤ 3 | 0.30 | 8 | 21 | 276 | 207 |  |
| mains | [Lemon-Dill Baked Cod with Roasted Potatoes & Green Beans](#lemon-dill-baked-cod-with-roasted-potatoes-green-beans) | whole plate | **1.91** | ≤ 3 | 0.41 | 73 | 37 | 369 | 820 | ⚠️ double-check |
| mains | [Chicken Fajita Rice Bowl](#chicken-fajita-rice-bowl) | 1 large bowl | **2.91** (2.81 as listed) | ≤ 3 | 0.59 | 55 | 23 | 362 | 799 |  |
| mains | [Turkey Breast & Sweet Potato Sheet-Pan Supper](#turkey-breast-sweet-potato-sheet-pan-supper) | whole plate | **2.68** | ≤ 3 | 0.47 | 48 | 27 | 342 | 602 |  |
| mains | [Garlic Cod Marinara Spaghetti](#garlic-cod-marinara-spaghetti) | 1 large plate | **2.26** (1.86 as listed) | ≤ 3 | 0.35 | 47 | 26 | 350 | 876 |  |
| mains | [Tuna Pasta Salad with Lemon-Dill Greek Yogurt Dressing](#tuna-pasta-salad-with-lemon-dill-greek-yogurt-dressing) | ~2 cups | **2.84** (2.47 as listed) | ≤ 3 | 0.51 | 46 | 37 | 341 | 577 |  |
| breakfast | [Veggie Egg-White Omelet with English Muffin, Jam & an Orange](#veggie-egg-white-omelet-with-english-muffin-jam-an-orange) | whole plate | **2.05** (1.91 as listed) | ≤ 3 | 0.51 | 5 | 39 | 429 | 1200 |  |
| mains | [Black Bean & Sweet Potato Corn-Tortilla Tacos](#black-bean-sweet-potato-corn-tortilla-tacos) | 2 tacos | **2.52** (2.27 as listed) | ≤ 3 | 0.41 | 6 | 22 | 451 | 1246 |  |
| mains | [Pork Tenderloin with Cinnamon Apples & Roasted Red Potatoes](#pork-tenderloin-with-cinnamon-apples-roasted-red-potatoes) | whole plate | **2.74** | ≤ 3 | 0.82 | 65 | 25 | 350 | 482 |  |
| mains | [Blackened Pollock with Rice & Sweet Corn](#blackened-pollock-with-rice-sweet-corn) | whole plate | **2.23** (2.12 as listed) | ≤ 3 | 0.42 | 69 | 25 | 387 | 837 |  |
| soups-and-stews | [Hearty Lentil-Vegetable Soup with French Bread](#hearty-lentil-vegetable-soup-with-french-bread) | ~2 cups soup + 1 slice bread (1/4 of batch) | **2.45** | ≤ 3 | 0.47 | 0 | 26 | 450 | 1238 |  |
| soups-and-stews | [Chicken & White Bean Chili](#chicken-white-bean-chili) | ~1 3/4 cups (1/4 of pot) | **2.88** (2.73 as listed) | ≤ 3 | 0.54 | 54 | 29 | 299 | 1198 |  |
| mains | [Lentil Bolognese Spaghetti](#lentil-bolognese-spaghetti) | ~2 cups (1/4 of batch) | **2.93** (2.22 as listed) | ≤ 3 | 0.38 | 4 | 30 | 537 | 744 |  |
| mains | [Ginger Cod & Vegetable Rice (no oil)](#ginger-cod-vegetable-rice-no-oil) | 1 large bowl | **2.21** (2.08 as listed) | ≤ 3 | 0.44 | 70 | 33 | 495 | 1098 |  |
| breakfast | [Banana-Cinnamon Oatmeal with Skim Milk (breakfast)](#banana-cinnamon-oatmeal-with-skim-milk-breakfast) | 1 bowl | **2.72** (2.16 as listed) | ≤ 3 | 0.53 | 5 | 12 | 289 | 223 |  |
| breakfast | [Egg-White & Tomato Breakfast Bagel with a Pear](#egg-white-tomato-breakfast-bagel-with-a-pear) | 1 bagel + 1 pear | **2.08** | ≤ 3 | 0.59 | 4 | 27 | 446 | 899 |  |
| mains | [Loaded Baked Potato Dinner](#loaded-baked-potato-dinner) | 1 large potato + toppings + green beans | **1.98** (1.63 as listed) | ≤ 3 | 0.33 | 9 | 28 | 503 | 1504 | ⚠️ double-check |
| soups-and-stews | [Chicken Noodle Soup](#chicken-noodle-soup) | ~2 cups (1/4 of pot) | **2.97** (2.64 as listed) | ≤ 3 | 0.56 | 51 | 27 | 297 | 895 |  |
| mains | [Oven 'Fish & Chips' with Peas and Yogurt Tartar Sauce](#oven-fish-chips-with-peas-and-yogurt-tartar-sauce) | whole plate | **2.17** | ≤ 3 | 0.45 | 94 | 47 | 553 | 1288 | ⚠️ double-check |
| snacks | [Cinnamon-Sugar Air-Popped Popcorn](#cinnamon-sugar-air-popped-popcorn) | ~2 1/2 cups popped | **0.82** | ≤ 1 | 0.12 | 0 | 2 | 86 | 118 |  |
| snacks | [Pretzels with Honey-Mustard Yogurt Dip](#pretzels-with-honey-mustard-yogurt-dip) | ~3/4 oz pretzels + 3 Tbsp dip | **0.90** | ≤ 1 | 0.14 | 2 | 6 | 131 | 321 |  |
| snacks | [Apple Slices with Maple-Cinnamon Yogurt Dip](#apple-slices-with-maple-cinnamon-yogurt-dip) | 1 apple + 1/3 cup dip | **0.65** | ≤ 1 | 0.15 | 4 | 9 | 170 | 34 |  |
| snacks | [Rice Cakes with Fat-Free Cream Cheese & Jam](#rice-cakes-with-fat-free-cream-cheese-jam) | 2 rice cakes | **0.71** | ≤ 1 | 0.23 | 2 | 5 | 132 | 150 |  |
| snacks | [Tomato & Dried-Basil Bruschetta](#tomato-dried-basil-bruschetta) | 2 small toasts | **0.90** | ≤ 1 | 0.19 | 0 | 4 | 104 | 264 |  |
| snacks | [Baked Corn-Tortilla Chips with Salsa](#baked-corn-tortilla-chips-with-salsa) | 8 chips + 1/4 cup salsa | **0.85** | ≤ 1 | 0.13 | 0 | 2 | 75 | 516 |  |
| snacks | [Mandarin Cottage-Cheese Cup](#mandarin-cottage-cheese-cup) | 1 cup | **0.35** | ≤ 1 | 0.19 | 8 | 12 | 115 | 425 |  |
| snacks | [Cucumber-Tomato Salad with Fat-Free Italian](#cucumber-tomato-salad-with-fat-free-italian) | ~1 1/2 cups | **0.69** | ≤ 1 | 0.19 | 1 | 3 | 67 | 349 |  |
| desserts | [Chocolate Pudding Parfait with Strawberries](#chocolate-pudding-parfait-with-strawberries) | 1 parfait | **0.55** | ≤ 1 | 0.01 | 1 | 3 | 179 | 177 |  |
| desserts | [Banana Split with Fat-Free Ice Cream](#banana-split-with-fat-free-ice-cream) | 1 banana split | **0.85** (0.52 as listed) | ≤ 1 | 0.12 | 0 | 5 | 239 | 81 |  |
| desserts | [Angel Food Cake with Peaches & Vanilla Yogurt Cream](#angel-food-cake-with-peaches-vanilla-yogurt-cream) | 1 slice + topping | **0.34** | ≤ 1 | 0.07 | 2 | 8 | 223 | 275 |  |
| desserts | [Frozen Banana-Cocoa 'Nice Cream'](#frozen-banana-cocoa-nice-cream) | ~3/4 cup | **0.84** | ≤ 1 | 0.39 | 1 | 3 | 150 | 16 | ⚠️ double-check |
| desserts | [Warm Cinnamon Baked Pear with Fat-Free Ice Cream](#warm-cinnamon-baked-pear-with-fat-free-ice-cream) | 1 pear + 1/2 cup ice cream | **0.57** (0.24 as listed) | ≤ 1 | 0.04 | 0 | 4 | 208 | 67 |  |
| drinks | [Skim Hot Cocoa](#skim-hot-cocoa) | 1 mug (1 cup) | **0.88** | ≤ 1 | 0.54 | 5 | 9 | 142 | 102 | ⚠️ double-check · **not imported (E skip)** |
| drinks | [Peach-Banana Yogurt Smoothie](#peach-banana-yogurt-smoothie) | ~1 1/2 cups | **0.56** | ≤ 1 | 0.21 | 5 | 12 | 182 | 79 |  |
| mains | [Mediterranean Haddock with Tomatoes, Capers & Red Potatoes](#mediterranean-haddock-with-tomatoes-capers-red-potatoes) | whole plate | **2.23** | ≤ 3 | 0.47 | 92 | 37 | 373 | 1058 |  |
| mains | [Baked Cod Tacos with Cucumber-Tomato Salsa](#baked-cod-tacos-with-cucumber-tomato-salsa) | 2 tacos | **2.50** (2.40 as listed) | ≤ 3 | 0.42 | 68 | 26 | 258 | 647 |  |
| mains | [Turkey & Rice Stuffed Green Peppers](#turkey-rice-stuffed-green-peppers) | 2 pepper halves | **2.56** (2.41 as listed) | ≤ 3 | 0.62 | 45 | 29 | 292 | 532 |  |
| soups-and-stews | [Alaska Pollock & Sweet Corn Chowder (meal bowl)](#alaska-pollock-sweet-corn-chowder-meal-bowl) | about 2 cups | **2.23** | ≤ 3 | 0.53 | 74 | 38 | 491 | 1417 |  |
| mains | [Cod & Pea 'Fried' Rice (no oil)](#cod-pea-fried-rice-no-oil) | 1 large bowl | **1.84** (1.73 as listed) | ≤ 3 | 0.34 | 47 | 31 | 407 | 1145 | ⚠️ double-check |
| mains | [Egg-White Shakshuka with Whole-Wheat French Bread](#egg-white-shakshuka-with-whole-wheat-french-bread) | 1 skillet + bread | **2.13** | ≤ 3 | 0.17 | 0 | 30 | 337 | 1065 |  |
| mains | [Cajun Red Beans & Rice with Deli Turkey](#cajun-red-beans-rice-with-deli-turkey) | 1 bowl | **1.57** (1.48 as listed) | ≤ 3 | 0.42 | 18 | 21 | 361 | 722 | ⚠️ double-check |
| mains | [Lemon-Pepper Pacific Cod with Couscous & Maple Carrots](#lemon-pepper-pacific-cod-with-couscous-maple-carrots) | whole plate | **1.79** | ≤ 3 | 0.36 | 80 | 36 | 400 | 1261 | ⚠️ double-check · **not imported (E skip)** |
| snacks | [Black Bean Dip with Carrot, Cucumber & Pepper Sticks](#black-bean-dip-with-carrot-cucumber-pepper-sticks) | 1/3 cup dip + 1 1/2 cups vegetables | **0.77** | ≤ 1 | 0.15 | 0 | 8 | 148 | 606 |  |
| snacks | [Warm Chili-Lime Pineapple Spears](#warm-chili-lime-pineapple-spears) | about 1 cup | **0.21** | ≤ 1 | 0.02 | 0 | 1 | 86 | 88 |  |
| snacks | [Quick-Pickled Cucumber & Carrot Ribbons](#quick-pickled-cucumber-carrot-ribbons) | about 3/4 cup | **0.21** | ≤ 1 | 0.05 | 0 | 1 | 54 | 226 |  |
| desserts | [Frozen Banana-Pineapple Pops (dairy-free)](#frozen-banana-pineapple-pops-dairy-free) | 1 pop | **0.28** | ≤ 1 | 0.07 | 0 | 1 | 104 | 2 |  |
| snacks | [Garlic-Tomato Matzo](#garlic-tomato-matzo) | 1 board | **0.58** | ≤ 1 | 0.09 | 0 | 4 | 134 | 83 |  |
| snacks | [Sweet-and-Sour Beet & Orange Cup](#sweet-and-sour-beet-orange-cup) | about 1 cup | **0.25** | ≤ 1 | 0.04 | 0 | 2 | 89 | 234 |  |
| snacks | [Corn Flake, Pretzel & Apricot Crunch Mix](#corn-flake-pretzel-apricot-crunch-mix) | about 1 cup | **0.43** | ≤ 1 | 0.06 | 0 | 3 | 129 | 235 | ⚠️ double-check |
| sides-and-salads | [Maple-Thyme Roasted Carrots & Parsnips](#maple-thyme-roasted-carrots-parsnips) | about 1 cup | **0.56** | ≤ 1 | 0.09 | 0 | 2 | 136 | 196 |  |
| sides-and-salads | [Balsamic Roasted Beets & Red Onion](#balsamic-roasted-beets-red-onion) | about 3/4 cup | **0.31** | ≤ 1 | 0.06 | 0 | 3 | 98 | 219 |  |
| sides-and-salads | [Cinnamon-Roasted Butternut Squash](#cinnamon-roasted-butternut-squash) | about 3/4 cup | **0.16** | ≤ 1 | 0.03 | 0 | 2 | 81 | 84 |  |
| sides-and-salads | [Cucumber-Radish Salad with Cider Vinegar](#cucumber-radish-salad-with-cider-vinegar) | about 1 cup | **0.17** | ≤ 1 | 0.05 | 0 | 1 | 34 | 119 |  |
| sides-and-salads | [Garlic Smashed Red Potatoes (broth, no butter)](#garlic-smashed-red-potatoes-broth-no-butter) | about 1 cup | **0.32** | ≤ 1 | 0.08 | 0 | 5 | 153 | 273 |  |
| sides-and-salads | [Lemon-Pepper Roasted Turnips & Carrots](#lemon-pepper-roasted-turnips-carrots) | about 1 cup | **0.34** | ≤ 1 | 0.05 | 0 | 2 | 74 | 270 |  |
| sides-and-salads | [Zucchini & Tomato Tian with Dried Basil](#zucchini-tomato-tian-with-dried-basil) | 1/3 of the dish | **0.53** | ≤ 1 | 0.12 | 0 | 2 | 46 | 117 |  |
| breakfast | [Sweet Potato Toasts Two Ways (cottage cheese & cinnamon; egg white & salsa)](#sweet-potato-toasts-two-ways-cottage-cheese-cinnamon-egg-white-salsa) | 4 toasts | **0.57** | ≤ 3 | 0.19 | 6 | 23 | 307 | 804 |  |
| breakfast | [Whole-Wheat Pita Egg-White Pocket with Cucumber-Yogurt Sauce](#whole-wheat-pita-egg-white-pocket-with-cucumber-yogurt-sauce) | 1 stuffed pita + 1 orange | **1.87** | ≤ 3 | 0.22 | 2 | 27 | 356 | 694 |  |
| breakfast | [Egg-White Dutch Baby with Warm Peaches & a Glass of Skim Milk](#egg-white-dutch-baby-with-warm-peaches-a-glass-of-skim-milk) | 1 small Dutch baby + 1 cup milk | **0.79** | ≤ 3 | 0.26 | 7 | 27 | 380 | 440 |  |
| breakfast | [Breakfast 'Fried' Rice with Egg Whites & Deli Turkey (no oil)](#breakfast-fried-rice-with-egg-whites-deli-turkey-no-oil) | 1 bowl | **1.39** (1.30 as listed) | ≤ 3 | 0.24 | 13 | 27 | 325 | 853 | ⚠️ double-check |
| breakfast | [Banana Whole-Wheat Mug Muffin with a Skim Latte](#banana-whole-wheat-mug-muffin-with-a-skim-latte) | 1 mug muffin + 1 latte | **1.29** | ≤ 3 | 0.36 | 5 | 18 | 305 | 409 |  |
| mains | [Sheet-Pan Lemon-Garlic Cod with Red Potatoes & Zucchini](#sheet-pan-lemon-garlic-cod-with-red-potatoes-zucchini) | whole pan | **1.35** | ≤ 3 | 0.32 | 47 | 22 | 283 | 598 |  |
| mains | [Pollock Piccata with Skim Mashed Potatoes & Green Beans](#pollock-piccata-with-skim-mashed-potatoes-green-beans) | whole plate | **1.50** | ≤ 3 | 0.44 | 79 | 31 | 366 | 1465 | ⚠️ double-check |
| mains | [Teriyaki Chicken & Pineapple Rice Bowl](#teriyaki-chicken-pineapple-rice-bowl) | 1 bowl | **2.29** (2.21 as listed) | ≤ 3 | 0.47 | 44 | 19 | 338 | 729 |  |
| mains | [Baked Cod & Potato Cakes with Yogurt Tartar Sauce and Beets](#baked-cod-potato-cakes-with-yogurt-tartar-sauce-and-beets) | 2 cakes + sauce + beets | **1.35** | ≤ 3 | 0.30 | 69 | 37 | 388 | 1169 |  |
| soups-and-stews | [Chicken Tortilla Soup with Baked Tortilla Strips (meal bowl)](#chicken-tortilla-soup-with-baked-tortilla-strips-meal-bowl) | about 2 cups + strips | **2.34** | ≤ 3 | 0.40 | 29 | 18 | 186 | 1396 |  |
| mains | [Black Bean & Egg-White Enchilada Bake](#black-bean-egg-white-enchilada-bake) | 1/4 of the dish | **2.31** (2.18 as listed) | ≤ 3 | 0.36 | 4 | 24 | 281 | 1129 |  |
| desserts | [Butter-Free Bananas Foster](#butter-free-bananas-foster) | 1 banana with sauce | **0.39** | ≤ 1 | 0.13 | 0 | 1 | 157 | 5 |  |
| desserts | [Frozen Cocoa-Glazed Banana Coins](#frozen-cocoa-glazed-banana-coins) | about 12 coins | **0.60** | ≤ 1 | 0.27 | 0 | 1 | 125 | 2 | ⚠️ double-check |
| desserts | [Dairy-Free Baked Pumpkin Custard Cups](#dairy-free-baked-pumpkin-custard-cups) | 1 ramekin | **0.41** | ≤ 1 | 0.16 | 0 | 5 | 133 | 160 |  |
| soups-and-stews | [Smoky Split Pea & Potato Soup (no ham) with Whole-Wheat Pita](#smoky-split-pea-potato-soup-no-ham-with-whole-wheat-pita) | about 2 cups soup + 1/2 pita | **1.83** | ≤ 3 | 0.27 | 0 | 26 | 476 | 874 | ⚠️ double-check |
| mains | [Mild Pacific Cod & Zucchini Curry with Rice](#mild-pacific-cod-zucchini-curry-with-rice) | 1 plate | **2.12** (2.03 as listed) | ≤ 3 | 0.47 | 73 | 34 | 411 | 909 |  |
| mains | [Ginger-Steamed Pollock with Rice Noodles & Carrot-Zucchini Ribbons](#ginger-steamed-pollock-with-rice-noodles-carrot-zucchini-ribbons) | 1 bowl | **1.62** | ≤ 3 | 0.43 | 74 | 28 | 402 | 1265 |  |
| mains | [White Bean & Carrot Cassoulet-Style Bake (no sausage)](#white-bean-carrot-cassoulet-style-bake-no-sausage) | 1/2 of the dish (about 1 1/2 cups) | **2.42** (2.17 as listed) | ≤ 3 | 0.56 | 0 | 27 | 467 | 902 |  |
| breakfast | [Cod Kedgeree (curried rice with flaked cod, egg whites & peas)](#cod-kedgeree-curried-rice-with-flaked-cod-egg-whites-peas) | 1 bowl | **1.54** (1.44 as listed) | ≤ 3 | 0.28 | 52 | 36 | 402 | 983 | ⚠️ double-check |
| breakfast | [Warm Pearled-Barley Breakfast Porridge with Apple, Cinnamon & Skim Milk](#warm-pearled-barley-breakfast-porridge-with-apple-cinnamon-skim-milk) | 1 large bowl | **1.08** (1.04 as listed) | ≤ 3 | 0.35 | 8 | 18 | 395 | 202 |  |
| breakfast | [Beans on Whole-Wheat Toast with an Egg-White Scramble & Warm Tomato](#beans-on-whole-wheat-toast-with-an-egg-white-scramble-warm-tomato) | 1 plate | **2.13** | ≤ 3 | 0.38 | 0 | 25 | 332 | 1100 |  |
| snacks | [Egg-Drop Soup Cup with Creamed Corn](#egg-drop-soup-cup-with-creamed-corn) | 1 large mug (about 1 1/2 cups) | **0.40** | ≤ 1 | 0.05 | 0 | 11 | 118 | 855 |  |
| snacks | [English-Muffin Mini Pizza (nonfat mozzarella)](#english-muffin-mini-pizza-nonfat-mozzarella) | 1 pizza (half an English muffin) | **0.69** (0.61 as listed) | ≤ 1 | 0.09 | 3 | 7 | 97 | 386 |  |
| snacks | [Ginger Pollock Fish Balls with Tamari-Lime Dip](#ginger-pollock-fish-balls-with-tamari-lime-dip) | half the cooked fish balls by weight (about 4) + half the dip | **0.33** | ≤ 1 | 0.09 | 28 | 10 | 80 | 550 |  |
| mains | [Pepper Steak (lean eye of round) with Rice](#pepper-steak-lean-eye-of-round-with-rice) | 1 plate | **2.39** (2.30 as listed) | ≤ 3 | 0.78 | 33 | 21 | 334 | 722 |  |
| mains | [Pork Tenderloin 'Al Pastor' Rice Bowl with Roasted Pineapple & Salsa](#pork-tenderloin-al-pastor-rice-bowl-with-roasted-pineapple-salsa) | 1 bowl | **2.35** (2.26 as listed) | ≤ 3 | 0.64 | 46 | 20 | 346 | 512 |  |
| mains | [Chicken Souvlaki Pita Half with Tzatziki & Tomato-Cucumber Salad](#chicken-souvlaki-pita-half-with-tzatziki-tomato-cucumber-salad) | 1 filled pita half + salad | **2.57** | ≤ 3 | 0.51 | 46 | 23 | 220 | 377 |  |
| mains | [Mini Turkey Meatloaves with Ketchup Glaze, Mashed Potatoes & Green Beans](#mini-turkey-meatloaves-with-ketchup-glaze-mashed-potatoes-green-beans) | half the cooked meatloaf by weight (about 2 loaves) + half the mash by weight + half the green beans by weight | **2.33** | ≤ 3 | 0.60 | 48 | 30 | 355 | 712 | ⚠️ double-check |
| mains | [Yellowfin Tuna Steak with Pineapple-Ginger Glaze, Rice & Roasted Zucchini](#yellowfin-tuna-steak-with-pineapple-ginger-glaze-rice-roasted-zucchini) | 1 plate | **1.76** (1.66 as listed) | ≤ 3 | 0.49 | 55 | 41 | 440 | 422 |  |

## Baked Pumpkin-Spice Oatmeal Squares

**Meal** · serves 4 (1/4 of an 8-inch pan) · **2.50 g fat per serving** (cooked/dry screen; 1.93 g as listed) (limit 3 g) · 0.42 g sat fat · 2 mg cholesterol · 10 g protein · 190 kcal · 4.6 g fiber · 261 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1 1/4 cups dry oats (100 g) | 100 g | Cereals, oats, regular and quick, not fortified, dry (08120) | 6.520 |
| 1 cup canned pumpkin | 240 g | Pumpkin, canned, without salt (11424) | 0.672 |
| 1 1/2 cups | 360 g | Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim) (01085) | 0.288 |
| 3 large egg whites | 99 g | Egg, white, raw, fresh (01124) | 0.168 |
| 2 Tbsp + 2 tsp | 40 g | Syrups, maple (19353) | 0.024 |
| 1 tsp | 4 g | Vanilla extract (02050) | 0.002 |
| 1 tsp | 4 g | Leavening agents, baking powder, double-acting, straight phosphate (18370) | 0.000 |
| 1 tsp | 2.6 g | Spices, cinnamon, ground (02010) | 0.032 |
| 1/4 tsp | 0.5 g | Spices, ginger, ground (02021) | 0.021 |
| 1/8 tsp | 1 g | Salt, table (02047) | 0.000 |

**Method**

1. Heat the oven to 350 °F and line an 8-inch pan with parchment (no grease).
2. Whisk the pumpkin, skim milk, egg whites, maple syrup, vanilla, baking powder, cinnamon, ginger and salt. Stir in the oats.
3. Spread in the pan and bake 35–40 min, until set in the middle and 160 °F inside. Cut into 4.

_Largest fat source: Cereals, oats, regular and quick, not fortified, dry (1.63 g per serving). Every listed gram is used and nothing else is added._

## Potato & Pepper Egg-White Frittata with Whole-Wheat Toast

**Meal** · serves 4 (1/4 frittata + 1 slice toast with jam) · **1.69 g fat per serving** (cooked/dry screen; 1.62 g as listed) (limit 3 g) · 0.30 g sat fat · 3 mg cholesterol · 24 g protein · 312 kcal · 5.4 g fiber · 662 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| about 13–14 large egg whites (or 1 3/4 cups + 2 Tbsp pasteurized carton whites) (446 g) | 446 g | Egg, white, raw, fresh (01124) | 0.758 |
| 3 medium red potatoes (400 g) | 400 g | Potatoes, red, flesh and skin, raw (11355) | 0.560 |
| 1 large red pepper (150 g) | 150 g | Peppers, sweet, red, raw (11821) | 0.450 |
| 1 medium onion (110 g) | 110 g | Onions, raw (11282) | 0.110 |
| 1/4 cup nonfat (skim) milk (60 g) | 60 g | Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim) (01085) | 0.048 |
| 1/2 cup shredded nonfat mozzarella cheese (56 g) | 56 g | Cheese, mozzarella, nonfat (42304) | 0.000 |
| 1/2 tsp dried oregano (0.5 g) | 0.5 g | Spices, oregano, dried (02027) | 0.021 |
| 1/3 tsp table salt (2 g) | 2 g | Salt, table (02047) | 0.000 |
| pinch black pepper (0.3 g) | 0.3 g | Spices, pepper, black (02030) | 0.010 |
| 4 slices whole-wheat bread (128 g) | 128 g | Bread, whole-wheat, commercially prepared (18075) | 4.480 |
| 4 Tbsp jam jams and preserves (80 g) | 80 g | Jams and preserves (19297) | 0.056 |
| 3 Tbsp water for softening the vegetables (45 g) | 45 g | Beverages, water, tap, municipal (14429) | 0.000 |

**Method**

1. Scrub the produce under running water with a clean brush. Dice the potatoes and simmer them in water for 8 min, until just tender. Drain.
2. In a nonstick ovenproof skillet, soften the onion and red pepper in 3 Tbsp water (no oil), 5 min. Add the potatoes.
3. Whisk all the egg whites, skim milk, oregano, salt and pepper. Pour over the vegetables, sprinkle with the mozzarella, and cook on low 5 min.
4. Bake at 375 °F for 15–18 min, until fully set and 160 °F in the center. Cut into 4 and serve each piece with a slice of toast and 1 Tbsp jam. **How to portion (A82):** this makes 4 servings, and the fat figures are per serving. Divide the finished dish evenly: weigh it and serve 1/4 of the weight, splitting sauces, toppings and liquid evenly too. If the serving lists separate items (toast, bread, fruit, jam), divide each one by 4 on its own rather than weighing them together (A102). Cup and count amounts are approximate. Eating two portions doubles the fat.

_Largest fat source: Bread, whole-wheat, commercially prepared (1.12 g per serving). Every listed gram is used and nothing else is added._

## Cream of Wheat with Maple Peaches

**Meal** · serves 1 (1 large bowl) · **0.92 g fat per serving** (limit 3 g) · 0.28 g sat fat · 6 mg cholesterol · 16 g protein · 346 kcal · 3.8 g fiber · 304 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 3 Tbsp + 1 tsp dry farina | 45 g | Cereals, farina, enriched, assorted brands including CREAM OF WHEAT, quick (1-3 minutes), dry (08104) | 0.634 |
| 1 1/4 cups | 300 g | Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim) (01085) | 0.240 |
| 1/2 cup canned in juice | 124 g | Peaches, canned, juice pack, solids and liquids (09238) | 0.037 |
| 2 tsp | 10 g | Syrups, maple (19353) | 0.006 |
| 1/4 tsp | 0.5 g | Spices, cinnamon, ground (02010) | 0.006 |
| pinch | 0.3 g | Salt, table (02047) | 0.000 |

**Method**

1. Bring the skim milk and salt to a gentle simmer. Whisk in the farina and cook 2–3 min, stirring, until thick.
2. Top with the canned peaches (and a spoonful of their juice), the maple syrup and the cinnamon.

_Largest fat source: Cereals, farina, enriched, assorted brands including CREAM OF WHEAT, quick (1-3 minutes), dry (0.63 g per serving). Every listed gram is used and nothing else is added._

## Egg-White, Potato & Black Bean Breakfast Tacos

**Meal** · serves 1 (2 corn-tortilla tacos) · **2.28 g fat per serving** (cooked/dry screen; 2.18 g as listed) (limit 3 g) · 0.33 g sat fat · 4 mg cholesterol · 31 g protein · 374 kcal · 11.1 g fiber · 1172 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 2 corn tortillas (6-inch) | 52 g | Tortillas, ready-to-bake or -fry, corn (18363) | 1.482 |
| 4 large egg whites | 132 g | Egg, white, raw, fresh (01124) | 0.224 |
| 1 small potato | 100 g | Potatoes, russet, flesh and skin, raw (11353) | 0.080 |
| 1/3 pepper | 40 g | Peppers, sweet, red, raw (11821) | 0.120 |
| 1/4 cup canned, with liquid | 60 g | Beans, black turtle, mature seeds, canned (16018) | 0.174 |
| 3 Tbsp water | 45 g | Beverages, water, tap, municipal (14429) | 0.000 |
| 3 Tbsp shredded nonfat mozzarella | 20 g | Cheese, mozzarella, nonfat (42304) | 0.000 |
| 1/4 cup jarred | 60 g | Sauce, salsa, ready-to-serve (06164) | 0.102 |
| pinch | 0.3 g | Salt, table (02047) | 0.000 |

**Method**

1. Scrub the produce under running water with a clean brush. Dice the potato and red pepper. Cook them covered in a nonstick pan with the 3 Tbsp listed water for 8–10 min, until the potato is tender.
2. Add the beans with their canning liquid and cook 2 min until the liquid is absorbed, then pour in the egg whites and scramble until fully set (160 °F).
3. Warm the tortillas in a dry pan. Fill with the eggs, mozzarella and salsa.

_Largest fat source: Tortillas, ready-to-bake or -fry, corn (1.48 g per serving). Every listed gram is used and nothing else is added._

## Deli Turkey & Egg-White English Muffin with an Orange

**Meal** · serves 1 (1 sandwich + 1 orange) · **2.12 g fat per serving** (cooked/dry screen; 2.02 g as listed) (limit 3 g) · 0.31 g sat fat · 16 mg cholesterol · 31 g protein · 317 kcal · 8.7 g fiber · 778 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1 whole-wheat English muffin (66 g) | 66 g | English muffins, whole-wheat (18266) | 1.386 |
| 1 oz low-fat, low-salt deli turkey breast (28 g) ⚠️ | 28 g | Turkey breast, low salt, prepackaged or deli, luncheon meat (07046) | 0.232 |
| 3 large egg whites (99 g) | 99 g | Egg, white, raw, fresh (01124) | 0.168 |
| 1 slice nonfat mozzarella cheese (21 g) | 21 g | Cheese, mozzarella, nonfat (42304) | 0.000 |
| 1 slice tomatoes (30 g) | 30 g | Tomatoes, red, ripe, raw, year round average (11529) | 0.060 |
| pinch black pepper (0.1 g) | 0.1 g | Spices, pepper, black (02030) | 0.003 |
| 1 medium orange (140 g) | 140 g | Oranges, raw, all commercial varieties (09200) | 0.168 |

**Method**

1. Heat the deli turkey in a dry nonstick pan until steaming hot (165 °F).
2. Move the turkey to a clean plate. Cook the egg whites as a flat round in the pan until fully set and 160 °F on a thermometer, without touching the cooked turkey (A105/D71 pattern). Top with the mozzarella to melt.
3. Scrub the produce under running water with a clean brush. Toast the muffin and build the sandwich with the turkey, egg and tomato slice. Peel the orange to serve alongside.

**Double-check:** deli turkey or chicken: low-fat only (no pork or beef deli meat); heat until steaming (165 °F).

_Largest fat source: English muffins, whole-wheat (1.39 g per serving). Every listed gram is used and nothing else is added._

## Shredded Wheat with Skim Milk & Banana

**Meal** · serves 1 (1 bowl) · **1.64 g fat per serving** (limit 3 g) · 0.47 g sat fat · 5 mg cholesterol · 15 g protein · 365 kcal · 9.4 g fiber · 105 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1 cup | 50 g | Cereals ready-to-eat, POST, Shredded Wheat, original spoon-size (08148) | 1.050 |
| 1 cup | 245 g | Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim) (01085) | 0.196 |
| 1 medium banana | 118 g | Bananas, raw (09040) | 0.389 |
| pinch | 0.3 g | Spices, cinnamon, ground (02010) | 0.004 |

**Method**

1. Put the cereal in a bowl, slice the peeled banana over it, sprinkle with the cinnamon, and pour on the skim milk.

_Largest fat source: Cereals ready-to-eat, POST, Shredded Wheat, original spoon-size (1.05 g per serving). Every listed gram is used and nothing else is added._

## Savory Grits Bowl with Egg Whites, Tomato & Green Chiles

**Meal** · serves 1 (1 bowl) · **1.51 g fat per serving** (cooked/dry screen; 1.41 g as listed) (limit 3 g) · 0.28 g sat fat · 6 mg cholesterol · 29 g protein · 351 kcal · 8.2 g fiber · 1151 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1/4 cup dry grits | 40 g | Cereals, corn grits, white, regular and quick, enriched, dry (08090) | 0.700 |
| 3/4 cup | 180 g | Beverages, water, tap, municipal (14429) | 0.000 |
| 1/2 cup | 120 g | Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim) (01085) | 0.096 |
| 3 large egg whites | 99 g | Egg, white, raw, fresh (01124) | 0.168 |
| 1 medium, diced | 120 g | Tomatoes, red, ripe, raw, year round average (11529) | 0.240 |
| 2 Tbsp canned chiles | 30 g | Peppers, hot chili, green, canned, pods, excluding seeds, solids and liquids (11329) | 0.030 |
| 1/4 cup, with liquid | 60 g | Beans, black turtle, mature seeds, canned (16018) | 0.174 |
| 3 Tbsp shredded nonfat mozzarella | 20 g | Cheese, mozzarella, nonfat (42304) | 0.000 |
| pinch | 0.5 g | Salt, table (02047) | 0.000 |

**Method**

1. Bring the water, skim milk and salt to a boil. Whisk in the grits, cover and simmer on low 5–7 min (quick grits), stirring often.
2. Meanwhile scramble the egg whites in a nonstick pan until fully set (160 °F). Warm the beans and chiles with their canning liquid (counted with liquid).
3. Scrub the produce under running water with a clean brush. Spoon the grits into a bowl and top with the eggs, beans, chiles, diced tomato and mozzarella.

_Largest fat source: Cereals, corn grits, white, regular and quick, enriched, dry (0.70 g per serving). Every listed gram is used and nothing else is added._

## Apple-Apricot Oat Porridge with Greek Yogurt

**Meal** · serves 1 (1 bowl) · **2.76 g fat per serving** (cooked/dry screen; 2.19 g as listed) (limit 3 g) · 0.41 g sat fat · 4 mg cholesterol · 13 g protein · 222 kcal · 5.9 g fiber · 158 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| scant 1/3 cup dry oats (25 g) | 25 g | Cereals, oats, regular and quick, not fortified, dry (08120) | 1.630 |
| 1 cup tap water (240 g) | 240 g | Beverages, water, tap, municipal (14429) | 0.000 |
| 1/2 large apple (100 g) | 100 g | Apples, raw, with skin (09003) | 0.170 |
| 10 g dried apricots, chopped (replaces raisins) ⚠️ | 10 g | Apricots, dried, sulfured, uncooked (09032) | 0.051 |
| 1/4 tsp ground cinnamon (0.5 g) | 0.5 g | Spices, cinnamon, ground (02010) | 0.006 |
| pinch table salt (0.3 g) | 0.3 g | Salt, table (02047) | 0.000 |
| 1/3 cup nonfat Greek yogurt (85 g) | 85 g | Yogurt, Greek, plain, nonfat (01256) | 0.331 |

**Method**

1. Scrub the produce under running water with a clean brush. Dice the apple (skin on). Simmer it with the water, dried apricots, cinnamon and salt for 3 min.
2. Stir in the oats and cook 5 min (old-fashioned) or 1–2 min (quick), stirring. Top with the Greek yogurt.

**Double-check:** dried apricots (dried fruit).

_Largest fat source: Cereals, oats, regular and quick, not fortified, dry (1.63 g per serving). Every listed gram is used and nothing else is added._

## Whole-Wheat French Toast with Warm Peach Compote

**Meal** · serves 1 (2 slices + compote) · **2.46 g fat per serving** (limit 3 g) · 0.50 g sat fat · 1 mg cholesterol · 18 g protein · 330 kcal · 5.7 g fiber · 434 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 2 slices whole-wheat bread | 64 g | Bread, whole-wheat, commercially prepared (18075) | 2.240 |
| 2 large egg whites | 66 g | Egg, white, raw, fresh (01124) | 0.112 |
| 1/4 cup | 60 g | Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim) (01085) | 0.048 |
| 1/2 tsp | 2 g | Vanilla extract (02050) | 0.001 |
| 1/4 tsp | 0.5 g | Spices, cinnamon, ground (02010) | 0.006 |
| 1/2 cup canned in juice | 124 g | Peaches, canned, juice pack, solids and liquids (09238) | 0.037 |
| 1 Tbsp | 20 g | Syrups, maple (19353) | 0.012 |

**Method**

1. Whisk the egg whites, skim milk, vanilla and cinnamon. Soak the bread 20 seconds per side.
2. Cook in a nonstick pan over medium heat, 3–4 min per side, until golden and no liquid egg remains (160 °F).
3. Warm the canned peaches with their juice and the maple syrup for 3 min and spoon over the toast.

_Largest fat source: Bread, whole-wheat, commercially prepared (2.24 g per serving). Every listed gram is used and nothing else is added._

## Whole-Wheat Egg-White Pancakes with Greek Yogurt & Pears

**Meal** · serves 4 (3 pancakes + yogurt + pears) · **1.46 g fat per serving** (limit 3 g) · 0.31 g sat fat · 6 mg cholesterol · 20 g protein · 386 kcal · 5.8 g fiber · 461 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1 cup whole-wheat flour | 120 g | Wheat flour, whole-grain (20080) | 3.000 |
| 1/2 cup all-purpose flour | 60 g | Wheat flour, white, all-purpose, enriched, bleached (20081) | 0.588 |
| 2 1/2 tsp | 10 g | Leavening agents, baking powder, double-acting, straight phosphate (18370) | 0.000 |
| 1 Tbsp | 12 g | Sugars, granulated (19335) | 0.000 |
| 1/4 tsp | 1.5 g | Salt, table (02047) | 0.000 |
| 1 1/2 cups | 360 g | Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim) (01085) | 0.288 |
| 3 large egg whites | 99 g | Egg, white, raw, fresh (01124) | 0.168 |
| 1/4 cup | 60 g | Applesauce, canned, unsweetened, without added ascorbic acid (includes USDA commodity) (09019) | 0.060 |
| 1 tsp | 4 g | Vanilla extract (02050) | 0.002 |
| 1 1/3 cups nonfat Greek yogurt | 340 g | Yogurt, Greek, plain, nonfat (01256) | 1.326 |
| 2 cups canned in juice | 496 g | Pears, canned, juice pack, solids and liquids (09254) | 0.347 |
| 1/4 cup | 80 g | Syrups, maple (19353) | 0.048 |

**Method**

1. Whisk the flours, baking powder, sugar and salt. Separately whisk the skim milk, egg whites, applesauce and vanilla, then stir into the dry mix until just combined.
2. Cook 1/4-cup pours on a hot nonstick griddle (no oil) for 2–3 min per side, until cooked through. Makes 12.
3. Serve 3 pancakes with 1/3 cup Greek yogurt, 1/2 cup canned pears and 1 Tbsp maple syrup each.

_Largest fat source: Wheat flour, whole-grain (0.75 g per serving). Every listed gram is used and nothing else is added._

## Cottage Cheese & Pineapple Whole-Wheat Toast with Skim Milk

**Meal** · serves 1 (1 toast + 1 cup milk) · **1.75 g fat per serving** (limit 3 g) · 0.57 g sat fat · 13 mg cholesterol · 24 g protein · 300 kcal · 3.2 g fiber · 670 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1 slice whole-wheat bread | 32 g | Bread, whole-wheat, commercially prepared (18075) | 1.120 |
| 1/2 cup nonfat cottage cheese | 113 g | Cheese, cottage, nonfat, uncreamed, dry, large or small curd (01014) | 0.328 |
| 1/2 cup canned, drained (juice discarded) | 90 g | Pineapple, canned, juice pack, drained (09354) | 0.099 |
| pinch | 0.2 g | Spices, cinnamon, ground (02010) | 0.002 |
| 1 cup | 245 g | Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim) (01085) | 0.196 |

**Method**

1. Toast the bread. Top with the cottage cheese, the drained pineapple and a pinch of cinnamon. Serve with a glass of cold skim milk.

_Largest fat source: Bread, whole-wheat, commercially prepared (1.12 g per serving). Every listed gram is used and nothing else is added._

## Ginger Chicken Rice Congee

**Meal** · serves 2 (about 2 cups) · **2.04 g fat per serving** (cooked/dry screen; 1.96 g as listed) (limit 3 g) · 0.44 g sat fat · 44 mg cholesterol · 22 g protein · 273 kcal · 1.0 g fiber · 1144 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1/2 cup dry rice (90 g) | 90 g | Rice, white, long-grain, regular, raw, enriched (20044) | 0.594 |
| 3 cups reduced-sodium chicken broth (720 g) | 720 g | Soup, chicken broth, less/reduced sodium, ready to serve (06183) | 0.000 |
| 2 cups tap water (480 g) | 480 g | Beverages, water, tap, municipal (14429) | 0.000 |
| 1-inch piece, peeled and sliced fresh ginger (12 g) | 12 g | Ginger root, raw (11216) | 0.090 |
| 4 oz chicken breast (120 g) | 120 g | Chicken, broiler or fryers, breast, skinless, boneless, meat only, raw (05062) | 3.144 |
| 2 tsp soy sauce made from soy and wheat (shoyu) (10 g) | 10 g | Soy sauce made from soy and wheat (shoyu) (16123) | 0.057 |
| pinch white pepper (0.3 g) | 0.3 g | Spices, pepper, white (02032) | 0.006 |
| 20 g onion, peeled and finely chopped (replaces scallions) | 20 g | Onions, raw (11282) | 0.020 |

**Method**

1. Rinse the rice. Simmer it with the broth, water and ginger, partly covered, for 45–60 min, stirring now and then, until creamy.
2. Dice the chicken small and stir it in for the last 10 min, until it reaches 165 °F.
3. Season with the soy sauce and white pepper and top with the thinly chopped onion (simmer them 1 min if you prefer them cooked). **How to portion (A82):** this makes 2 servings, and the fat figures are per serving. Divide the finished dish evenly: weigh it and serve 1/2 of the weight, splitting sauces, toppings and liquid evenly too. If the serving lists separate items (toast, bread, fruit, jam), divide each one by 2 on its own rather than weighing them together (A102). Cup and count amounts are approximate. Eating two portions doubles the fat.

_Largest fat source: Chicken, broiler or fryers, breast, skinless, boneless, meat only, raw (1.57 g per serving). Every listed gram is used and nothing else is added._

## Turkey & Red Potato Breakfast Hash with Egg Whites

**Meal** · serves 1 (1 plate) · **2.67 g fat per serving** (limit 3 g) · 0.41 g sat fat · 45 mg cholesterol · 32 g protein · 311 kcal · 5.7 g fiber · 409 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 3 oz turkey breast | 85 g | Turkey, retail parts, breast, meat only, raw (05710) | 1.981 |
| 2 small red potatoes | 200 g | Potatoes, red, flesh and skin, raw (11355) | 0.280 |
| 1/2 pepper | 60 g | Peppers, sweet, red, raw (11821) | 0.180 |
| 1/2 small onion | 50 g | Onions, raw (11282) | 0.050 |
| 1/4 tsp | 0.5 g | Spices, paprika (02028) | 0.064 |
| 2 large egg whites | 66 g | Egg, white, raw, fresh (01124) | 0.112 |
| 1/4 cup water | 60 g | Beverages, water, tap, municipal (14429) | 0.000 |
| pinch | 0.5 g | Salt, table (02047) | 0.000 |
| pinch | 0.1 g | Spices, pepper, black (02030) | 0.003 |

**Method**

1. Scrub the produce under running water with a clean brush. Dice the potato and simmer it 6 min in a separate pot of plain water. Drain (that water is discarded and not counted).
2. Brown the diced turkey in a nonstick pan with 2 Tbsp of the listed water until 165 °F. Add the potato, onion, red pepper and paprika and cook 6–8 min, adding the rest of the water in splashes as needed.
3. In a separate clean nonstick pan (no oil), scramble the egg whites until fully set (160 °F), then fold them into the hot hash.

_Largest fat source: Turkey, retail parts, breast, meat only, raw (1.98 g per serving). Every listed gram is used and nothing else is added._

## Greek Yogurt Parfait with Mandarins & Grape-Nuts

**Meal** · serves 1 (1 parfait) · **1.24 g fat per serving** (limit 3 g) · 0.30 g sat fat · 8 mg cholesterol · 21 g protein · 276 kcal · 4.8 g fiber · 207 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 6 oz nonfat Greek yogurt | 170 g | Yogurt, Greek, plain, nonfat (01256) | 0.663 |
| 1/2 cup canned, with juice | 124 g | Tangerines, (mandarin oranges), canned, juice pack (09219) | 0.037 |
| 1/4 cup | 30 g | Cereals ready-to-eat, POST, GRAPE-NUTS Cereal (08038) | 0.543 |
| 1 tsp | 7 g | Honey (19296) | 0.000 |

**Method**

1. Layer the yogurt, the mandarins with their juice, and the cereal in a glass and drizzle with the honey. Eat right away so the cereal stays crunchy.

_Largest fat source: Yogurt, Greek, plain, nonfat (0.66 g per serving). Every listed gram is used and nothing else is added._

## Lemon-Dill Baked Cod with Roasted Potatoes & Green Beans

**Meal** · serves 1 (whole plate) · **1.91 g fat per serving** (limit 3 g) · 0.41 g sat fat · 73 mg cholesterol · 37 g protein · 369 kcal · 5.9 g fiber · 820 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 6 oz cod fillet | 170 g | Fish, cod, Atlantic, raw (15015) | 1.139 |
| 1 large russet | 250 g | Potatoes, russet, flesh and skin, raw (11353) | 0.200 |
| 3/4 cup canned, drained ⚠️ | 120 g | Beans, snap, green, canned, regular pack, drained solids (11056) | 0.492 |
| 1 Tbsp bottled | 15 g | Lemon juice from concentrate, canned or bottled (09153) | 0.011 |
| 1/2 tsp | 0.5 g | Spices, dill weed, dried (02017) | 0.022 |
| 1/8 tsp | 0.3 g | Spices, paprika (02028) | 0.039 |
| scant 1/4 tsp | 0.5 g | Spices, garlic powder (02020) | 0.004 |
| pinch | 0.2 g | Spices, pepper, black (02030) | 0.007 |
| scant 1/4 tsp | 1 g | Salt, table (02047) | 0.000 |
| 2 Tbsp | 30 g | Beverages, water, tap, municipal (14429) | 0.000 |

**Method**

1. Scrub the produce under running water with a clean brush. Cut the potato into 1-inch cubes, toss with the paprika, garlic powder and half the salt, and roast on parchment at 425 °F for 30–35 min, turning once.
2. For the last 15 min, put the cod on a parchment-lined pan. Pour on the lemon juice and sprinkle with the dill, pepper and the rest of the salt. Bake at 425 °F for 12–15 min, until it flakes and reaches 145 °F.
3. Heat the drained green beans in a small pan with 2 Tbsp of the water, then plate everything together.

**Double-check:** canned green beans: canned form of many-part produce; pending your confirmation.

_Largest fat source: Fish, cod, Atlantic, raw (1.14 g per serving). Every listed gram is used and nothing else is added._

## Chicken Fajita Rice Bowl

**Meal** · serves 1 (1 large bowl) · **2.91 g fat per serving** (cooked/dry screen; 2.81 g as listed) (limit 3 g) · 0.59 g sat fat · 55 mg cholesterol · 23 g protein · 362 kcal · 4.8 g fiber · 799 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 2.6 oz raw chicken breast | 75 g | Chicken, broiler or fryers, breast, skinless, boneless, meat only, raw (05062) | 1.965 |
| 1/4 cup raw | 55 g | Rice, white, long-grain, regular, raw, enriched (20044) | 0.363 |
| 1/2 large red pepper | 80 g | Peppers, sweet, red, raw (11821) | 0.240 |
| 1/2 small onion | 60 g | Onions, raw (11282) | 0.060 |
| 1/4 cup jarred salsa | 60 g | Sauce, salsa, ready-to-serve (06164) | 0.102 |
| 2 tsp bottled | 10 g | Lime juice, canned or bottled, unsweetened (09161) | 0.023 |
| scant 1/4 tsp | 0.4 g | Spices, chili powder (02009) | 0.057 |
| scant 1/4 tsp | 0.5 g | Spices, garlic powder (02020) | 0.004 |
| pinch | 0.8 g | Salt, table (02047) | 0.000 |
| 2/3 cup + 4 Tbsp | 220 g | Beverages, water, tap, municipal (14429) | 0.000 |

**Method**

1. Simmer the rice in 2/3 cup of the water, covered, 18 min.
2. Scrub the produce under running water with a clean brush. Slice the chicken, pepper and onion into strips. Toss the chicken with the chili powder, garlic powder and salt.
3. Cook the chicken in a hot nonstick skillet with 2 Tbsp of the water, turning, until it reaches 165 °F (6–8 min). Add the pepper, onion and the last 2 Tbsp of water and cook 4 min until tender-crisp.
4. Spoon over the rice and top with the salsa and lime juice.

_Largest fat source: Chicken, broiler or fryers, breast, skinless, boneless, meat only, raw (1.97 g per serving). Every listed gram is used and nothing else is added._

## Turkey Breast & Sweet Potato Sheet-Pan Supper

**Meal** · serves 1 (whole plate) · **2.68 g fat per serving** (limit 3 g) · 0.47 g sat fat · 48 mg cholesterol · 27 g protein · 342 kcal · 9.0 g fiber · 602 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 3 oz raw turkey breast | 90 g | Turkey, retail parts, breast, meat only, raw (05710) | 2.097 |
| 1 medium-large | 250 g | Sweet potato, raw, unprepared (11507) | 0.125 |
| 1 small zucchini | 120 g | Squash, summer, zucchini, includes skin, raw (11477) | 0.384 |
| 1/8 tsp | 0.3 g | Spices, paprika (02028) | 0.039 |
| 1/4 tsp | 0.3 g | Spices, thyme, dried (02042) | 0.022 |
| scant 1/4 tsp | 0.5 g | Spices, garlic powder (02020) | 0.004 |
| pinch | 0.2 g | Spices, pepper, black (02030) | 0.007 |
| scant 1/4 tsp | 1 g | Salt, table (02047) | 0.000 |

**Method**

1. Scrub the produce under running water with a clean brush. Cube the sweet potato and zucchini. Toss the sweet potato with half the paprika and salt and roast on parchment at 425 °F for 15 min.
2. Rub the turkey with the thyme, garlic powder, pepper and the rest of the paprika and salt. Add it and the zucchini to the pan and roast 15–20 min more, until the turkey reaches 165 °F. Rest 3 min, then slice.

_Largest fat source: Turkey, retail parts, breast, meat only, raw (2.10 g per serving). Every listed gram is used and nothing else is added._

## Garlic Cod Marinara Spaghetti

**Meal** · serves 1 (1 large plate) · **2.26 g fat per serving** (cooked/dry screen; 1.86 g as listed) (limit 3 g) · 0.35 g sat fat · 47 mg cholesterol · 26 g protein · 350 kcal · 6.7 g fiber · 876 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 3.5 oz raw Pacific cod fillet (100 g) | 100 g | Fish, cod, Pacific, raw (may have been previously frozen) (15019) | 0.410 |
| 1.75 oz dry spaghetti (50 g) | 50 g | Pasta, dry, enriched (20120) | 0.755 |
| 3/4 cup tomatoes, crushed (200 g) | 200 g | Tomatoes, crushed, canned (11693) | 0.560 |
| 1/3 cup chopped onions (50 g) | 50 g | Onions, raw (11282) | 0.050 |
| 2 cloves garlic (6 g) | 6 g | Garlic, raw (11215) | 0.030 |
| 1/2 tsp dried basil (0.5 g) | 0.5 g | Spices, basil, dried (02003) | 0.020 |
| 1/4 tsp dried oregano (0.3 g) | 0.3 g | Spices, oregano, dried (02027) | 0.013 |
| pinch cayenne pepper (0.1 g) | 0.1 g | Spices, pepper, red or cayenne (02031) | 0.017 |
| pinch table salt (0.5 g) | 0.5 g | Salt, table (02047) | 0.000 |
| 2 Tbsp tap water (30 g) | 30 g | Beverages, water, tap, municipal (14429) | 0.000 |

**Method**

1. Boil the spaghetti in plenty of unsalted water per the package; drain (the cooking water is poured off and not counted).
2. Water-sauté the onion and garlic in 2 Tbsp of the water 3 min. Add the crushed tomatoes, basil, oregano, cayenne and the 0.5 g salt and simmer 10 min.
3. On a separate board, cut the cod into 1-inch chunks. Lay them in the simmering sauce, cover and cook 5–6 min without stirring hard, until opaque, flaking with a fork and 145 °F in the thickest piece. Toss gently with the spaghetti.

_Largest fat source: Pasta, dry, enriched (0.76 g per serving). Every listed gram is used and nothing else is added._

## Tuna Pasta Salad with Lemon-Dill Greek Yogurt Dressing

**Meal** · serves 1 (~2 cups) · **2.84 g fat per serving** (cooked/dry screen; 2.47 g as listed) (limit 3 g) · 0.51 g sat fat · 46 mg cholesterol · 37 g protein · 341 kcal · 3.3 g fiber · 577 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1 can (5 oz), drained | 120 g | Fish, tuna, light, canned in water, drained solids (15121) | 1.152 |
| 1/2 cup dry rotini (1.6 oz) | 45 g | Pasta, dry, enriched (20120) | 0.679 |
| 1/4 cup nonfat Greek yogurt | 60 g | Yogurt, Greek, plain, nonfat (01256) | 0.234 |
| 1/2 small | 60 g | Cucumber, with peel, raw (11205) | 0.066 |
| 1/4 pepper | 40 g | Peppers, sweet, red, raw (11821) | 0.120 |
| 2 Tbsp | 20 g | Onions, raw (11282) | 0.020 |
| 2 tsp bottled | 10 g | Lemon juice from concentrate, canned or bottled (09153) | 0.007 |
| 1 tsp | 5 g | Mustard, prepared, yellow (02046) | 0.167 |
| 1/2 tsp | 0.5 g | Spices, dill weed, dried (02017) | 0.022 |
| pinch | 0.5 g | Salt, table (02047) | 0.000 |
| pinch | 0.2 g | Spices, pepper, black (02030) | 0.007 |

**Method**

1. Boil the pasta per the package, drain (the cooking water is not counted), and rinse cold.
2. Scrub the produce under running water with a clean brush. Dice the cucumber, red pepper and onion.
3. Stir the yogurt, lemon juice, mustard, dill, salt and pepper together. Fold in the pasta, drained tuna and vegetables. Keep cold and eat the same day.

_Largest fat source: Fish, tuna, light, canned in water, drained solids (1.15 g per serving). Every listed gram is used and nothing else is added._

## Veggie Egg-White Omelet with English Muffin, Jam & an Orange

**Meal** · serves 1 (whole plate) · **2.05 g fat per serving** (cooked/dry screen; 1.91 g as listed) (limit 3 g) · 0.51 g sat fat · 5 mg cholesterol · 39 g protein · 429 kcal · 9.4 g fiber · 1200 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 6 large egg whites | 200 g | Egg, white, raw, fresh (01124) | 0.340 |
| 1/2 tomato | 60 g | Tomatoes, red, ripe, raw, year round average (11529) | 0.120 |
| 1/4 pepper | 40 g | Peppers, sweet, red, raw (11821) | 0.120 |
| 3 Tbsp | 30 g | Onions, raw (11282) | 0.030 |
| 1/3 cup canned | 50 g | Mushrooms, canned, drained solids (11264) | 0.145 |
| 1 oz nonfat mozzarella | 28 g | Cheese, mozzarella, nonfat (42304) | 0.000 |
| 1/4 tsp | 0.3 g | Spices, basil, dried (02003) | 0.012 |
| 1 muffin | 57 g | English muffins, plain, enriched, with ca prop (includes sourdough) (18258) | 0.963 |
| 1 Tbsp | 15 g | Jams and preserves (19297) | 0.011 |
| 1 medium | 140 g | Oranges, raw, all commercial varieties (09200) | 0.168 |
| pinch | 0.5 g | Salt, table (02047) | 0.000 |
| pinch | 0.1 g | Spices, pepper, black (02030) | 0.003 |
| 2 Tbsp | 30 g | Beverages, water, tap, municipal (14429) | 0.000 |

**Method**

1. Scrub the produce under running water with a clean brush. Dice the tomato, red pepper and onion. Cook them with the drained canned mushrooms in a nonstick pan with 2 Tbsp of the water, 4 min.
2. Pour in the egg whites with the basil, salt and pepper. Cook gently, lifting the edges, until set with no liquid left (160 °F). Add the mozzarella and fold.
3. Toast the English muffin and spread it with the jam. Peel the orange.

_Largest fat source: English muffins, plain, enriched, with ca prop (includes sourdough) (0.96 g per serving). Every listed gram is used and nothing else is added._

## Black Bean & Sweet Potato Corn-Tortilla Tacos

**Meal** · serves 1 (2 tacos) · **2.52 g fat per serving** (cooked/dry screen; 2.27 g as listed) (limit 3 g) · 0.41 g sat fat · 6 mg cholesterol · 22 g protein · 451 kcal · 19.5 g fiber · 1246 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 2 corn tortillas (6-inch) | 52 g | Tortillas, ready-to-bake or -fry, corn (18363) | 1.482 |
| 1/2 cup canned, with liquid | 130 g | Beans, black turtle, mature seeds, canned (16018) | 0.377 |
| 1 small | 150 g | Sweet potato, raw, unprepared (11507) | 0.075 |
| 1/2 tomato | 60 g | Tomatoes, red, ripe, raw, year round average (11529) | 0.120 |
| 2 Tbsp | 20 g | Onions, raw (11282) | 0.020 |
| 1/4 cup jarred | 60 g | Sauce, salsa, ready-to-serve (06164) | 0.102 |
| 2 Tbsp fat-free sour cream | 30 g | Sour cream, fat free (01180) | 0.000 |
| 2 Tbsp shredded nonfat mozzarella | 20 g | Cheese, mozzarella, nonfat (42304) | 0.000 |
| 1/4 tsp | 0.5 g | Spices, chili powder (02009) | 0.071 |
| 2 tsp bottled | 10 g | Lime juice, canned or bottled, unsweetened (09161) | 0.023 |
| 1/2 cup | 120 g | Beverages, water, tap, municipal (14429) | 0.000 |

**Method**

1. Scrub the produce under running water with a clean brush. Dice the sweet potato and simmer it in the water, covered, 10 min until tender. Add the black beans with their liquid and the chili powder and simmer 3 min, mashing lightly.
2. Warm the tortillas in a dry skillet. Fill with the bean mix, diced tomato and onion, mozzarella, salsa and sour cream, then squeeze on the lime.

_Largest fat source: Tortillas, ready-to-bake or -fry, corn (1.48 g per serving). Every listed gram is used and nothing else is added._

## Pork Tenderloin with Cinnamon Apples & Roasted Red Potatoes

**Meal** · serves 1 (whole plate) · **2.74 g fat per serving** (limit 3 g) · 0.82 g sat fat · 65 mg cholesterol · 25 g protein · 350 kcal · 7.4 g fiber · 482 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 3.5 oz raw tenderloin | 100 g | Pork, fresh, loin, tenderloin, separable lean only, raw (10060) | 2.170 |
| 3 small red potatoes | 200 g | Potatoes, red, flesh and skin, raw (11355) | 0.280 |
| 1 small apple | 150 g | Apples, raw, with skin (09003) | 0.255 |
| 1 tsp | 5 g | Sugars, brown (19334) | 0.000 |
| 1/8 tsp | 0.3 g | Spices, cinnamon, ground (02010) | 0.004 |
| 1/4 tsp | 0.3 g | Spices, thyme, dried (02042) | 0.022 |
| scant 1/4 tsp | 0.5 g | Spices, garlic powder (02020) | 0.004 |
| pinch | 0.2 g | Spices, pepper, black (02030) | 0.007 |
| scant 1/4 tsp | 1 g | Salt, table (02047) | 0.000 |
| 1/4 cup | 60 g | Beverages, water, tap, municipal (14429) | 0.000 |

**Method**

1. Scrub the produce under running water with a clean brush. Halve the potatoes, toss with half the salt and the garlic powder, and roast on parchment at 425 °F for 30 min.
2. Rub the pork with the thyme, pepper and the rest of the salt. Roast it alongside for the last 18–22 min, until 145 °F, then rest 3 min.
3. Meanwhile simmer the sliced apple with the brown sugar, cinnamon and water, covered, 8 min until soft. Spoon over the sliced pork.

_Largest fat source: Pork, fresh, loin, tenderloin, separable lean only, raw (2.17 g per serving). Every listed gram is used and nothing else is added._

## Blackened Pollock with Rice & Sweet Corn

**Meal** · serves 1 (whole plate) · **2.23 g fat per serving** (cooked/dry screen; 2.12 g as listed) (limit 3 g) · 0.42 g sat fat · 69 mg cholesterol · 25 g protein · 387 kcal · 3.5 g fiber · 837 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 5 oz pollock fillet | 150 g | Fish, pollock, Alaska, raw (may have been previously frozen) (15066) | 0.615 |
| 1/3 cup raw | 60 g | Rice, white, long-grain, regular, raw, enriched (20044) | 0.396 |
| 1/2 cup canned, with liquid | 125 g | Corn, sweet, yellow, canned, no salt added, solids and liquids (11771) | 0.963 |
| 1/3 tsp | 0.8 g | Spices, paprika (02028) | 0.103 |
| scant 1/4 tsp | 0.5 g | Spices, garlic powder (02020) | 0.004 |
| scant 1/4 tsp | 0.5 g | Spices, onion powder (02026) | 0.005 |
| pinch | 0.2 g | Spices, thyme, dried (02042) | 0.015 |
| pinch | 0.1 g | Spices, pepper, red or cayenne (02031) | 0.017 |
| pinch | 0.8 g | Salt, table (02047) | 0.000 |
| 2 tsp bottled | 10 g | Lemon juice from concentrate, canned or bottled (09153) | 0.007 |
| 3/4 cup | 180 g | Beverages, water, tap, municipal (14429) | 0.000 |

**Method**

1. Simmer the rice in 3/4 cup of the water, covered, 18 min.
2. Mix the paprika, garlic powder, onion powder, thyme, cayenne and salt and press them onto the pollock. Sear in a very hot dry nonstick skillet, 3–4 min per side, until it flakes and reaches 145 °F. Sprinkle with the lemon juice.
3. Heat the canned corn in its liquid and serve everything together.

_Largest fat source: Corn, sweet, yellow, canned, no salt added, solids and liquids (0.96 g per serving). Every listed gram is used and nothing else is added._

## Hearty Lentil-Vegetable Soup with French Bread

**Meal** · serves 4 (~2 cups soup + 1 slice bread (1/4 of batch)) · **2.45 g fat per serving** (limit 3 g) · 0.47 g sat fat · 0 mg cholesterol · 26 g protein · 450 kcal · 12.1 g fiber · 1238 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1 cup dry | 200 g | Lentils, raw (16069) | 2.120 |
| 2 medium | 150 g | Carrots, raw (11124) | 0.360 |
| 2 small | 300 g | Potatoes, russet, flesh and skin, raw (11353) | 0.240 |
| 1 medium | 150 g | Onions, raw (11282) | 0.150 |
| 4 cloves | 12 g | Garlic, raw (11215) | 0.060 |
| 1 can (14.5 oz) | 411 g | Tomatoes, red, ripe, canned, packed in tomato juice, no salt added (11885) | 1.028 |
| 1 can (13.5 oz), drained | 150 g | Spinach, canned, regular pack, drained solids (11461) | 0.750 |
| 1/2 tsp ground cumin | 1 g | Spices, cumin seed (02014) | 0.223 |
| 1/2 tsp | 0.5 g | Spices, thyme, dried (02042) | 0.037 |
| 1/3 tsp | 2 g | Salt, table (02047) | 0.000 |
| 4 cups reduced-sodium chicken broth | 1000 g | Soup, chicken broth, less/reduced sodium, ready to serve (06183) | 0.000 |
| 4 slices (50 g each) | 200 g | Bread, french or vienna (includes sourdough) (18029) | 4.840 |

**Method**

1. Scrub the produce under running water with a clean brush. Dice the carrots, potatoes and onion. Soften the onion and garlic in 1/4 cup of the listed broth for 4 min (no oil).
2. Add the rinsed dry lentils, carrots, potatoes, canned tomatoes with juice, cumin, thyme, salt and the rest of the broth. Simmer, covered, 30–35 min until the lentils are soft.
3. Stir in the drained canned spinach and heat 3 min. Serve each bowl with one 50 g slice of the bread.

_Largest fat source: Bread, french or vienna (includes sourdough) (1.21 g per serving). Every listed gram is used and nothing else is added._

## Chicken & White Bean Chili

**Meal** · serves 4 (~1 3/4 cups (1/4 of pot)) · **2.88 g fat per serving** (cooked/dry screen; 2.73 g as listed) (limit 3 g) · 0.54 g sat fat · 54 mg cholesterol · 29 g protein · 299 kcal · 7.1 g fiber · 1198 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 10 oz raw chicken breast | 280 g | Chicken, broiler or fryers, breast, skinless, boneless, meat only, raw (05062) | 7.336 |
| 1 can (15 oz), with liquid | 425 g | Beans, white, mature seeds, canned (16051) | 1.232 |
| 1 medium | 150 g | Onions, raw (11282) | 0.150 |
| 4 cloves | 12 g | Garlic, raw (11215) | 0.060 |
| 1 can (4 oz) green chiles | 115 g | Peppers, hot chili, green, canned, pods, excluding seeds, solids and liquids (11329) | 0.115 |
| 1 cup canned, with liquid | 200 g | Corn, sweet, yellow, canned, no salt added, solids and liquids (11771) | 1.540 |
| 1 tsp ground cumin | 2 g | Spices, cumin seed (02014) | 0.445 |
| 1/2 tsp | 0.5 g | Spices, oregano, dried (02027) | 0.021 |
| 3 cups reduced-sodium chicken broth | 720 g | Soup, chicken broth, less/reduced sodium, ready to serve (06183) | 0.000 |
| 1 Tbsp bottled | 15 g | Lime juice, canned or bottled, unsweetened (09161) | 0.035 |
| 1/2 cup fat-free sour cream | 120 g | Sour cream, fat free (01180) | 0.000 |

**Method**

1. Soften the onion and garlic in 1/4 cup of the listed broth for 4 min (no oil).
2. Add the diced chicken, cumin and oregano and stir 2 min. Add the beans with their liquid, the green chiles, corn and the rest of the broth. Simmer, covered, 20 min, until the chicken reaches 165 °F.
3. Stir in the lime juice. Top each bowl with 2 Tbsp of the sour cream.

_Largest fat source: Chicken, broiler or fryers, breast, skinless, boneless, meat only, raw (1.83 g per serving). Every listed gram is used and nothing else is added._

## Lentil Bolognese Spaghetti

**Meal** · serves 4 (~2 cups (1/4 of batch)) · **2.93 g fat per serving** (cooked/dry screen; 2.22 g as listed) (limit 3 g) · 0.38 g sat fat · 4 mg cholesterol · 30 g protein · 537 kcal · 12.2 g fiber · 744 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 3/4 cup dry | 150 g | Lentils, raw (16069) | 1.590 |
| 10.5 oz dry spaghetti | 300 g | Pasta, dry, enriched (20120) | 4.530 |
| 1 can (28 oz) | 800 g | Tomatoes, crushed, canned (11693) | 2.240 |
| 1 large | 100 g | Carrots, raw (11124) | 0.240 |
| 1 medium | 150 g | Onions, raw (11282) | 0.150 |
| 4 cloves | 12 g | Garlic, raw (11215) | 0.060 |
| 1 tsp | 1 g | Spices, oregano, dried (02027) | 0.043 |
| 1 tsp | 1 g | Spices, basil, dried (02003) | 0.041 |
| 1 tsp | 4 g | Sugars, granulated (19335) | 0.000 |
| 1/3 tsp | 2 g | Salt, table (02047) | 0.000 |
| 2 cups | 480 g | Beverages, water, tap, municipal (14429) | 0.000 |
| 3/4 cup shredded nonfat mozzarella | 80 g | Cheese, mozzarella, nonfat (42304) | 0.000 |

**Method**

1. Scrub the produce under running water with a clean brush. Finely dice the carrot and onion and water-sauté them with the garlic in 1/4 cup of the water for 5 min.
2. Add the dry lentils, crushed tomatoes, oregano, basil, sugar, salt and the rest of the water. Simmer, partly covered, 30 min, stirring, until the lentils are tender and the sauce is thick.
3. Boil the spaghetti per the package and drain (that water is not counted). Divide it into 4, top with the sauce and 20 g mozzarella each.

_Largest fat source: Pasta, dry, enriched (1.13 g per serving). Every listed gram is used and nothing else is added._

## Ginger Cod & Vegetable Rice (no oil)

**Meal** · serves 1 (1 large bowl) · **2.21 g fat per serving** (cooked/dry screen; 2.08 g as listed) (limit 3 g) · 0.44 g sat fat · 70 mg cholesterol · 33 g protein · 495 kcal · 6.3 g fiber · 1098 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 5 oz raw Pacific cod fillet (150 g) | 150 g | Fish, cod, Pacific, raw (may have been previously frozen) (15019) | 0.615 |
| 1/3 cup + 1 Tbsp raw white rice (70 g) | 70 g | Rice, white, long-grain, regular, raw, enriched (20044) | 0.462 |
| 1/2 bell pepper (80 g) | 80 g | Peppers, sweet, red, raw (11821) | 0.240 |
| 1 small carrots (60 g) | 60 g | Carrots, raw (11124) | 0.144 |
| 1/2 small summer squash (80 g) | 80 g | Squash, summer, zucchini, includes skin, raw (11477) | 0.256 |
| 1/3 cup canned bamboo shoots (60 g) | 60 g | Bamboo shoots, canned, drained solids (11028) | 0.240 |
| 1 Tbsp grated fresh ginger (6 g) | 6 g | Ginger root, raw (11216) | 0.045 |
| 2 cloves garlic (6 g) | 6 g | Garlic, raw (11215) | 0.030 |
| 1 Tbsp low-sodium soy sauce made from soy and wheat (shoyu), low sodium (16 g) | 16 g | Soy sauce made from soy and wheat (shoyu), low sodium (16424) | 0.048 |
| 1 tsp granulated sugar (4 g) | 4 g | Sugars, granulated (19335) | 0.000 |
| 2 tsp cornstarch (6 g) | 6 g | Cornstarch (20027) | 0.003 |
| 3/4 cup + 4 Tbsp tap water (240 g) | 240 g | Beverages, water, tap, municipal (14429) | 0.000 |

**Method**

1. Simmer the rice in 3/4 cup of the water, covered, 18 min.
2. Scrub the produce under running water with a clean brush. Slice the bell pepper, carrot and summer squash. Water-sauté them with the ginger, garlic and drained bamboo shoots in 2 Tbsp of the water, 4 min.
3. On a separate board, cut the cod into 1-inch pieces. Lay them on the vegetables, cover and cook 4–5 min, turning once gently, until opaque, flaking with a fork and 145 °F. Stir the shoyu, sugar, cornstarch and the last 2 Tbsp of water together, pour it in, and boil 1 min until glossy. Serve over the rice.

_Largest fat source: Fish, cod, Pacific, raw (may have been previously frozen) (0.61 g per serving). Every listed gram is used and nothing else is added._

## Banana-Cinnamon Oatmeal with Skim Milk (breakfast)

**Meal** · serves 1 (1 bowl) · **2.72 g fat per serving** (cooked/dry screen; 2.16 g as listed) (limit 3 g) · 0.53 g sat fat · 5 mg cholesterol · 12 g protein · 289 kcal · 5.4 g fiber · 223 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1/3 cup dry oats (25 g) | 25 g | Cereals, oats, regular and quick, not fortified, dry (08120) | 1.630 |
| 1 cup | 240 g | Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim) (01085) | 0.192 |
| 1/4 cup | 60 g | Beverages, water, tap, municipal (14429) | 0.000 |
| 1 small banana | 100 g | Bananas, raw (09040) | 0.330 |
| 1/4 tsp | 0.5 g | Spices, cinnamon, ground (02010) | 0.006 |
| 1 1/2 tsp | 6 g | Sugars, brown (19334) | 0.000 |
| pinch | 0.3 g | Salt, table (02047) | 0.000 |

**Method**

1. Bring the skim milk, water and salt to a simmer. Stir in the oats and cook 5 min (old-fashioned) or 1–2 min (quick), stirring.
2. Stir in the cinnamon and brown sugar and top with the sliced banana.

_Largest fat source: Cereals, oats, regular and quick, not fortified, dry (1.63 g per serving). Every listed gram is used and nothing else is added._

## Egg-White & Tomato Breakfast Bagel with a Pear

**Meal** · serves 1 (1 bagel + 1 pear) · **2.08 g fat per serving** (limit 3 g) · 0.59 g sat fat · 4 mg cholesterol · 27 g protein · 446 kcal · 7.7 g fiber · 899 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1 medium plain bagel | 95 g | Bagels, plain, enriched, with calcium propionate (includes onion, poppy, sesame) (18001) | 1.254 |
| 2 Tbsp fat-free cream cheese | 30 g | Cheese, cream, fat free (01186) | 0.300 |
| 3 large egg whites | 100 g | Egg, white, raw, fresh (01124) | 0.170 |
| 2 slices | 50 g | Tomatoes, red, ripe, raw, year round average (11529) | 0.100 |
| 1 Tbsp | 15 g | Onions, raw (11282) | 0.015 |
| pinch | 0.3 g | Salt, table (02047) | 0.000 |
| pinch | 0.1 g | Spices, pepper, black (02030) | 0.003 |
| 1 medium pear | 170 g | Pears, raw (09252) | 0.238 |

**Method**

1. Scramble the egg whites with the diced onion, salt and pepper in a nonstick pan until fully set (160 °F).
2. Scrub the produce under running water with a clean brush. Toast the bagel, spread it with the cream cheese, and fill with the eggs and sliced tomato. Serve with the whole pear.

_Largest fat source: Bagels, plain, enriched, with calcium propionate (includes onion, poppy, sesame) (1.25 g per serving). Every listed gram is used and nothing else is added._

## Loaded Baked Potato Dinner

**Meal** · serves 1 (1 large potato + toppings + green beans) · **1.98 g fat per serving** (cooked/dry screen; 1.63 g as listed) (limit 3 g) · 0.33 g sat fat · 9 mg cholesterol · 28 g protein · 503 kcal · 17.6 g fiber · 1504 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1 large russet | 300 g | Potatoes, russet, flesh and skin, raw (11353) | 0.240 |
| 1/2 cup canned, with liquid | 130 g | Beans, black turtle, mature seeds, canned (16018) | 0.377 |
| 1/4 cup canned, with its liquid | 60 g | Corn, sweet, yellow, canned, no salt added, solids and liquids (11771) | 0.462 |
| 1/4 cup jarred | 60 g | Sauce, salsa, ready-to-serve (06164) | 0.102 |
| 1/4 cup shredded nonfat mozzarella | 30 g | Cheese, mozzarella, nonfat (42304) | 0.000 |
| 2 1/2 Tbsp fat-free sour cream | 40 g | Sour cream, fat free (01180) | 0.000 |
| 1/8 tsp | 0.3 g | Spices, chili powder (02009) | 0.043 |
| 2/3 cup canned, drained ⚠️ | 100 g | Beans, snap, green, canned, regular pack, drained solids (11056) | 0.410 |

**Method**

1. Scrub the produce under running water with a clean brush. Pierce the potato and bake at 425 °F for 50–60 min until soft.
2. Heat the black beans and the corn, each with its canning liquid (both are counted with liquid), and the chili powder for 4–5 min, until most of the liquid cooks off. Heat the green beans separately.
3. Split the potato and top it with the beans, salsa, mozzarella and sour cream. Serve the green beans on the side.

**Double-check:** canned green beans: canned form of many-part produce; pending your confirmation.

_Largest fat source: Corn, sweet, yellow, canned, no salt added, solids and liquids (0.46 g per serving). Every listed gram is used and nothing else is added._

## Chicken Noodle Soup

**Meal** · serves 4 (~2 cups (1/4 of pot)) · **2.97 g fat per serving** (cooked/dry screen; 2.64 g as listed) (limit 3 g) · 0.56 g sat fat · 51 mg cholesterol · 27 g protein · 297 kcal · 3.6 g fiber · 895 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 10 oz raw chicken breast (280 g) | 280 g | Chicken, broiler or fryers, breast, skinless, boneless, meat only, raw (05062) | 7.336 |
| 2 cups dry egg-free noodles or rotini pasta, dry (160 g) | 160 g | Pasta, dry, enriched (20120) | 2.416 |
| 2 medium carrots (150 g) | 150 g | Carrots, raw (11124) | 0.360 |
| 100 g green bell pepper, diced (replaces celery) | 100 g | Peppers, sweet, green, raw (11333) | 0.170 |
| 1 medium onions (150 g) | 150 g | Onions, raw (11282) | 0.150 |
| 3 cloves garlic (8 g) | 8 g | Garlic, raw (11215) | 0.040 |
| 1/2 tsp dried thyme (0.5 g) | 0.5 g | Spices, thyme, dried (02042) | 0.037 |
| 1 Tbsp dried parsley (1 g) | 1 g | Spices, parsley, dried (02029) | 0.055 |
| 1/8 tsp black pepper (0.3 g) | 0.3 g | Spices, pepper, black (02030) | 0.010 |
| 6 cups reduced-sodium chicken broth (1440 g) | 1440 g | Soup, chicken broth, less/reduced sodium, ready to serve (06183) | 0.000 |

**Method**

1. Scrub the produce under running water with a clean brush. Dice the carrots, green pepper and onion. Simmer them with the garlic, thyme and pepper in the broth, covered, 10 min.
2. Add the diced chicken and simmer 10 min, until it reaches 165 °F. Add the dry pasta and simmer 8–10 min until tender. Stir in the parsley. **How to portion (A82):** this makes 4 servings, and the fat figures are per serving. Divide the finished dish evenly: weigh it and serve 1/4 of the weight, splitting sauces, toppings and liquid evenly too. If the serving lists separate items (toast, bread, fruit, jam), divide each one by 4 on its own rather than weighing them together (A102). Cup and count amounts are approximate. Eating two portions doubles the fat.

_Largest fat source: Chicken, broiler or fryers, breast, skinless, boneless, meat only, raw (1.83 g per serving). Every listed gram is used and nothing else is added._

## Oven 'Fish & Chips' with Peas and Yogurt Tartar Sauce

**Meal** · serves 1 (whole plate) · **2.17 g fat per serving** (limit 3 g) · 0.45 g sat fat · 94 mg cholesterol · 47 g protein · 553 kcal · 4.9 g fiber · 1288 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 6 oz haddock fillet | 170 g | Fish, haddock, raw (15033) | 0.765 |
| 1 large egg white | 33 g | Egg, white, raw, fresh (01124) | 0.056 |
| 3/4 cup, crushed | 20 g | Cereals ready-to-eat, KELLOGG, KELLOGG'S Corn Flakes (08020) | 0.080 |
| 1 large russet | 300 g | Potatoes, russet, flesh and skin, raw (11353) | 0.240 |
| 1/8 tsp | 0.3 g | Spices, paprika (02028) | 0.039 |
| scant 1/4 tsp | 1 g | Salt, table (02047) | 0.000 |
| 2 1/2 Tbsp nonfat Greek yogurt | 40 g | Yogurt, Greek, plain, nonfat (01256) | 0.156 |
| 1 Tbsp | 15 g | Pickle relish, sweet (11945) | 0.070 |
| 1 tsp bottled | 5 g | Lemon juice from concentrate, canned or bottled (09153) | 0.004 |
| 1/2 cup canned, drained ⚠️ | 80 g | Peas, green, canned, drained solids, rinsed in tap water (11311) | 0.760 |

**Method**

1. Scrub the produce under running water with a clean brush. Cut the potato into wedges, toss with the paprika and half the salt, and bake on parchment at 425 °F for 30–35 min, turning once.
2. Dip the haddock in the beaten egg white, then press on the crushed corn flakes. Bake on parchment for the last 12–15 min, until it flakes and reaches 145 °F.
3. Stir the yogurt, relish and lemon juice together for the tartar sauce. Heat the drained peas with the rest of the salt.

**Double-check:** canned peas: canned form of many-part produce; pending your confirmation (20:44Z did not mention canned).

_Largest fat source: Fish, haddock, raw (0.77 g per serving). Every listed gram is used and nothing else is added._

## Cinnamon-Sugar Air-Popped Popcorn

**Snack** · serves 1 (~2 1/2 cups popped) · **0.82 g fat per serving** (limit 1 g) · 0.12 g sat fat · 0 mg cholesterol · 2 g protein · 86 kcal · 2.8 g fiber · 118 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| ~2 1/2 cups popped | 18 g | Snacks, popcorn, air-popped (19034) | 0.817 |
| 1 tsp | 4 g | Sugars, granulated (19335) | 0.000 |
| 1/8 tsp | 0.3 g | Spices, cinnamon, ground (02010) | 0.004 |
| pinch | 0.3 g | Salt, table (02047) | 0.000 |
| 1 tsp, misted | 5 g | Beverages, water, tap, municipal (14429) | 0.000 |

**Method**

1. Air-pop the kernels (no oil). Mist with the water from a clean spray bottle while tossing, then toss with the sugar, cinnamon and salt.

_Largest fat source: Snacks, popcorn, air-popped (0.82 g per serving). Every listed gram is used and nothing else is added._

## Pretzels with Honey-Mustard Yogurt Dip

**Snack** · serves 1 (~3/4 oz pretzels + 3 Tbsp dip) · **0.90 g fat per serving** (limit 1 g) · 0.14 g sat fat · 2 mg cholesterol · 6 g protein · 131 kcal · 0.9 g fiber · 321 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| ~3/4 oz (about 10 small twists) | 22 g | Snacks, pretzels, hard, plain, salted (19047) | 0.645 |
| 2 1/2 Tbsp nonfat Greek yogurt | 40 g | Yogurt, Greek, plain, nonfat (01256) | 0.156 |
| 1/2 tsp | 3 g | Mustard, prepared, yellow (02046) | 0.100 |
| 1 tsp pasteurized honey | 7 g | Honey (19296) | 0.000 |

**Method**

1. Stir the yogurt, mustard and honey together. Serve with the pretzels.

_Largest fat source: Snacks, pretzels, hard, plain, salted (0.64 g per serving). Every listed gram is used and nothing else is added._

## Apple Slices with Maple-Cinnamon Yogurt Dip

**Snack** · serves 1 (1 apple + 1/3 cup dip) · **0.65 g fat per serving** (limit 1 g) · 0.15 g sat fat · 4 mg cholesterol · 9 g protein · 170 kcal · 4.5 g fiber · 34 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1 medium apple | 180 g | Apples, raw, with skin (09003) | 0.306 |
| 1/3 cup nonfat Greek yogurt | 85 g | Yogurt, Greek, plain, nonfat (01256) | 0.331 |
| 2 tsp | 10 g | Syrups, maple (19353) | 0.006 |
| 1/8 tsp | 0.3 g | Spices, cinnamon, ground (02010) | 0.004 |

**Method**

1. Scrub the produce under running water with a clean brush. Slice the apple. Stir the yogurt, maple syrup and cinnamon together for dipping.

_Largest fat source: Yogurt, Greek, plain, nonfat (0.33 g per serving). Every listed gram is used and nothing else is added._

## Rice Cakes with Fat-Free Cream Cheese & Jam

**Snack** · serves 1 (2 rice cakes) · **0.71 g fat per serving** (limit 1 g) · 0.23 g sat fat · 2 mg cholesterol · 5 g protein · 132 kcal · 0.9 g fiber · 150 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 2 plain rice cakes | 18 g | Snacks, rice cakes, brown rice, plain, unsalted (19816) | 0.504 |
| 4 tsp fat-free cream cheese | 20 g | Cheese, cream, fat free (01186) | 0.200 |
| 1 Tbsp | 15 g | Jams and preserves (19297) | 0.011 |

**Method**

1. Spread the rice cakes with the cream cheese, then the jam.

_Largest fat source: Snacks, rice cakes, brown rice, plain, unsalted (0.50 g per serving). Every listed gram is used and nothing else is added._

## Tomato & Dried-Basil Bruschetta

**Snack** · serves 1 (2 small toasts) · **0.90 g fat per serving** (limit 1 g) · 0.19 g sat fat · 0 mg cholesterol · 4 g protein · 104 kcal · 1.7 g fiber · 264 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 2 thin baguette slices | 30 g | Bread, french or vienna (includes sourdough) (18029) | 0.726 |
| 1 small tomato | 80 g | Tomatoes, red, ripe, raw, year round average (11529) | 0.160 |
| 1/2 clove | 2 g | Garlic, raw (11215) | 0.010 |
| pinch | 0.2 g | Spices, basil, dried (02003) | 0.008 |
| 1 tsp | 5 g | Vinegar, balsamic (02069) | 0.000 |
| pinch | 0.2 g | Salt, table (02047) | 0.000 |

**Method**

1. Scrub the produce under running water with a clean brush. Dice the tomato and mix it with the minced garlic, basil, balsamic and salt. Toast the bread slices and spoon the tomato on top.

_Largest fat source: Bread, french or vienna (includes sourdough) (0.73 g per serving). Every listed gram is used and nothing else is added._

## Baked Corn-Tortilla Chips with Salsa

**Snack** · serves 1 (8 chips + 1/4 cup salsa) · **0.85 g fat per serving** (limit 1 g) · 0.13 g sat fat · 0 mg cholesterol · 2 g protein · 75 kcal · 2.8 g fiber · 516 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1 corn tortilla (6-inch) | 26 g | Tortillas, ready-to-bake or -fry, corn (18363) | 0.741 |
| 1/4 cup jarred | 60 g | Sauce, salsa, ready-to-serve (06164) | 0.102 |
| 1/2 tsp bottled | 3 g | Lime juice, canned or bottled, unsweetened (09161) | 0.007 |
| pinch | 0.2 g | Salt, table (02047) | 0.000 |

**Method**

1. Cut the tortilla into 8 wedges, mist with the lime juice, sprinkle with the salt, and bake on parchment at 375 °F for 8–10 min until crisp. Serve with the salsa.

_Largest fat source: Tortillas, ready-to-bake or -fry, corn (0.74 g per serving). Every listed gram is used and nothing else is added._

## Mandarin Cottage-Cheese Cup

**Snack** · serves 1 (1 cup) · **0.35 g fat per serving** (limit 1 g) · 0.19 g sat fat · 8 mg cholesterol · 12 g protein · 115 kcal · 0.6 g fiber · 425 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1/2 cup nonfat cottage cheese | 113 g | Cheese, cottage, nonfat, uncreamed, dry, large or small curd (01014) | 0.328 |
| 1/2 cup canned, with juice | 90 g | Tangerines, (mandarin oranges), canned, juice pack (09219) | 0.027 |

**Method**

1. Spoon the cottage cheese into a bowl and top with the mandarins and a little of their juice.

_Largest fat source: Cheese, cottage, nonfat, uncreamed, dry, large or small curd (0.33 g per serving). Every listed gram is used and nothing else is added._

## Cucumber-Tomato Salad with Fat-Free Italian

**Snack** · serves 1 (~1 1/2 cups) · **0.69 g fat per serving** (limit 1 g) · 0.19 g sat fat · 1 mg cholesterol · 3 g protein · 67 kcal · 2.8 g fiber · 349 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1 small cucumber | 150 g | Cucumber, with peel, raw (11205) | 0.165 |
| 1 medium tomato | 120 g | Tomatoes, red, ripe, raw, year round average (11529) | 0.240 |
| 2 Tbsp | 20 g | Onions, raw (11282) | 0.020 |
| 2 Tbsp fat-free Italian | 30 g | Salad dressing, italian dressing, fat-free (04636) | 0.261 |
| pinch | 0.2 g | Spices, oregano, dried (02027) | 0.009 |

**Method**

1. Scrub the produce under running water with a clean brush. Slice the cucumber, tomato and onion and toss with the dressing and oregano.

_Largest fat source: Salad dressing, italian dressing, fat-free (0.26 g per serving). Every listed gram is used and nothing else is added._

## Chocolate Pudding Parfait with Strawberries

**Dessert** · serves 1 (1 parfait) · **0.55 g fat per serving** (limit 1 g) · 0.01 g sat fat · 1 mg cholesterol · 3 g protein · 179 kcal · 1.7 g fiber · 177 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1 fat-free chocolate pudding cup (4 oz) | 113 g | Puddings, chocolate, ready-to-eat, fat free (19235) | 0.339 |
| 1/3 cup canned | 80 g | Strawberries, canned, heavy syrup pack, solids and liquids (09317) | 0.208 |

**Method**

1. Layer the pudding with the canned strawberries, weighed and eaten WITH their syrup (fruit and syrup are counted together; do not drain).

_Largest fat source: Puddings, chocolate, ready-to-eat, fat free (0.34 g per serving). Every listed gram is used and nothing else is added._

## Banana Split with Fat-Free Ice Cream

**Dessert** · serves 1 (1 banana split) · **0.85 g fat per serving** (cooked/dry screen; 0.52 g as listed) (limit 1 g) · 0.12 g sat fat · 0 mg cholesterol · 5 g protein · 239 kcal · 3.7 g fiber · 81 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1/2 cup fat-free vanilla | 66 g | Ice creams, vanilla, fat free (19867) | 0.000 |
| 1 small banana | 100 g | Bananas, raw (09040) | 0.330 |
| 1/4 cup crushed, with juice | 60 g | Pineapple, canned, juice pack, solids and liquids (09268) | 0.048 |
| 1 Tbsp lite chocolate syrup | 15 g | Syrups, chocolate, HERSHEY'S Genuine Chocolate Flavored Lite Syrup (19345) | 0.145 |

**Method**

1. Split the peeled banana lengthwise. Top with the ice cream (a sealed commercial carton, not soft-serve) and the crushed pineapple with its juice, and drizzle with the syrup.

_Largest fat source: Bananas, raw (0.33 g per serving). Every listed gram is used and nothing else is added._

## Angel Food Cake with Peaches & Vanilla Yogurt Cream

**Dessert** · serves 1 (1 slice + topping) · **0.34 g fat per serving** (limit 1 g) · 0.07 g sat fat · 2 mg cholesterol · 8 g protein · 223 kcal · 1.7 g fiber · 275 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1/12 of a cake | 50 g | Cake, angelfood, dry mix, prepared (18088) | 0.150 |
| 1/2 cup canned | 120 g | Peaches, canned, juice pack, solids and liquids (09238) | 0.036 |
| 2 1/2 Tbsp nonfat Greek yogurt | 40 g | Yogurt, Greek, plain, nonfat (01256) | 0.156 |
| 1 tsp | 4 g | Sugars, granulated (19335) | 0.000 |
| 1/4 tsp | 1 g | Vanilla extract (02050) | 0.001 |

**Method**

1. Stir the yogurt, sugar and vanilla together. Top the cake slice with the peaches and the yogurt cream.

_Largest fat source: Yogurt, Greek, plain, nonfat (0.16 g per serving). Every listed gram is used and nothing else is added._

## Frozen Banana-Cocoa 'Nice Cream'

**Dessert** · serves 1 (~3/4 cup) · **0.84 g fat per serving** (limit 1 g) · 0.39 g sat fat · 1 mg cholesterol · 3 g protein · 150 kcal · 4.2 g fiber · 16 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1 medium banana | 120 g | Bananas, raw (09040) | 0.396 |
| 1 1/2 tsp ⚠️ | 3 g | Cocoa, dry powder, unsweetened (19165) | 0.411 |
| 2 Tbsp | 30 g | Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim) (01085) | 0.024 |
| 2 tsp | 10 g | Syrups, maple (19353) | 0.006 |

**Method**

1. Peel and slice the banana and freeze it 3 h. Blend with the cocoa, skim milk and maple syrup until creamy.

**Double-check:** cocoa powder: 13.7 % fat, so it is portioned carefully; its fat is mostly stearic acid, but it counts in full.

_Largest fat source: Cocoa, dry powder, unsweetened (0.41 g per serving). Every listed gram is used and nothing else is added._

## Warm Cinnamon Baked Pear with Fat-Free Ice Cream

**Dessert** · serves 1 (1 pear + 1/2 cup ice cream) · **0.57 g fat per serving** (cooked/dry screen; 0.24 g as listed) (limit 1 g) · 0.04 g sat fat · 0 mg cholesterol · 4 g protein · 208 kcal · 6.2 g fiber · 67 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1 medium pear | 170 g | Pears, raw (09252) | 0.238 |
| 1 tsp | 5 g | Sugars, brown (19334) | 0.000 |
| 1/4 tsp | 0.5 g | Spices, cinnamon, ground (02010) | 0.006 |
| 1/2 cup fat-free vanilla | 66 g | Ice creams, vanilla, fat free (19867) | 0.000 |

**Method**

1. Scrub the produce under running water with a clean brush. Halve and core the pear, sprinkle it with the brown sugar and cinnamon, and bake covered at 375 °F for 25–30 min. Serve warm with the ice cream.

_Largest fat source: Pears, raw (0.24 g per serving). Every listed gram is used and nothing else is added._

## Skim Hot Cocoa

> **NOT IMPORTED (E skip): same ingredients as single-serve-cocoa-vanilla-milk (Agent D, D33, posted first); see E audit/specs/batch10_B_v2.py line 798. Not a published page.**

**Drink** · serves 1 (1 mug (1 cup)) · **0.88 g fat per serving** (limit 1 g) · 0.54 g sat fat · 5 mg cholesterol · 9 g protein · 142 kcal · 1.9 g fiber · 102 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1 Tbsp (level) ⚠️ | 5 g | Cocoa, dry powder, unsweetened (19165) | 0.685 |
| 1 cup | 240 g | Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim) (01085) | 0.192 |
| 1 Tbsp | 12 g | Sugars, granulated (19335) | 0.000 |
| 1/4 tsp | 1 g | Vanilla extract (02050) | 0.001 |

**Method**

1. Whisk the cocoa and sugar with 2 Tbsp of the milk to a paste, add the rest of the milk and heat until steaming. Stir in the vanilla.

**Double-check:** cocoa powder: 13.7 % fat, so it is portioned carefully; its fat is mostly stearic acid, but it counts in full.

_Largest fat source: Cocoa, dry powder, unsweetened (0.69 g per serving). Every listed gram is used and nothing else is added._

## Peach-Banana Yogurt Smoothie

**Drink** · serves 1 (~1 1/2 cups) · **0.56 g fat per serving** (limit 1 g) · 0.21 g sat fat · 5 mg cholesterol · 12 g protein · 182 kcal · 3.1 g fiber · 79 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1/2 cup canned, with juice | 120 g | Peaches, canned, juice pack, solids and liquids (09238) | 0.036 |
| 1/2 banana | 60 g | Bananas, raw (09040) | 0.198 |
| 1/2 cup | 120 g | Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim) (01085) | 0.096 |
| 1/4 cup nonfat Greek yogurt | 60 g | Yogurt, Greek, plain, nonfat (01256) | 0.234 |
| 1/2 cup ice | 60 g | Beverages, water, tap, municipal (14429) | 0.000 |

**Method**

1. Blend the peaches with their juice, the peeled banana, skim milk, yogurt and ice until smooth.

_Largest fat source: Yogurt, Greek, plain, nonfat (0.23 g per serving). Every listed gram is used and nothing else is added._

## Mediterranean Haddock with Tomatoes, Capers & Red Potatoes

**Meal** · serves 1 (whole plate) · **2.23 g fat per serving** (limit 3 g) · 0.47 g sat fat · 92 mg cholesterol · 37 g protein · 373 kcal · 10.3 g fiber · 1058 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 6 oz haddock fillet | 170 g | Fish, haddock, raw (15033) | 0.765 |
| 2 medium red potatoes | 250 g | Potatoes, red, flesh and skin, raw (11355) | 0.350 |
| 3/4 cup canned tomatoes in juice | 200 g | Tomatoes, red, ripe, canned, packed in tomato juice (11531) | 0.500 |
| 1 Tbsp, drained | 9 g | Capers, canned (02054) | 0.077 |
| 2 cloves | 6 g | Garlic, raw (11215) | 0.030 |
| 1/2 tsp | 0.5 g | Spices, oregano, dried (02027) | 0.021 |
| 1 small zucchini | 150 g | Squash, summer, zucchini, includes skin, raw (11477) | 0.480 |
| 2 tsp bottled | 10 g | Lemon juice from concentrate, canned or bottled (09153) | 0.007 |
| pinch | 0.5 g | Salt, table (02047) | 0.000 |
| pinch | 0.1 g | Spices, pepper, black (02030) | 0.003 |

**Method**

1. Scrub the produce under running water with a clean brush. Heat the oven to 425 °F and line a sheet pan with parchment (no oil or spray). Cut the potatoes into wedges and roast 20 min.
2. Meanwhile simmer the canned tomatoes, sliced garlic, capers, oregano and half-moon zucchini slices in a skillet for 8 min.
3. Nestle the haddock into the sauce, cover, and simmer 8–10 min until it flakes and reaches 145 °F. Finish with the lemon juice and pepper and serve with the potatoes.

_Largest fat source: Fish, haddock, raw (0.77 g per serving). Every listed gram is used and nothing else is added._

## Baked Cod Tacos with Cucumber-Tomato Salsa

**Meal** · serves 1 (2 tacos) · **2.50 g fat per serving** (cooked/dry screen; 2.40 g as listed) (limit 3 g) · 0.42 g sat fat · 68 mg cholesterol · 26 g protein · 258 kcal · 5.1 g fiber · 647 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 5 oz Pacific cod | 140 g | Fish, cod, Pacific, raw (may have been previously frozen) (15019) | 0.574 |
| 2 corn tortillas (6-inch) | 52 g | Tortillas, ready-to-bake or -fry, corn (18363) | 1.482 |
| 1 small tomato | 80 g | Tomatoes, red, ripe, raw, year round average (11529) | 0.160 |
| 1/3 cup diced | 50 g | Cucumber, with peel, raw (11205) | 0.055 |
| 2 Tbsp | 20 g | Onions, raw (11282) | 0.020 |
| 2 tsp bottled | 10 g | Lime juice, canned or bottled, unsweetened (09161) | 0.023 |
| 1/8 tsp | 0.3 g | Spices, chili powder (02009) | 0.043 |
| 1/8 tsp | 0.3 g | Spices, paprika (02028) | 0.039 |
| 4 tsp fat-free sour cream | 20 g | Sour cream, fat free (01180) | 0.000 |
| pinch | 0.4 g | Salt, table (02047) | 0.000 |

**Method**

1. Heat the oven to 425 °F and line a sheet pan with parchment (no oil or spray). Season the cod with the chili powder, paprika and salt and bake 10–12 min, until it flakes and reaches 145 °F.
2. Scrub the produce under running water with a clean brush. Dice the tomato, cucumber and onion and toss with the lime juice.
3. Warm the tortillas in a dry pan, then fill them with the flaked cod, the salsa and the sour cream.

_Largest fat source: Tortillas, ready-to-bake or -fry, corn (1.48 g per serving). Every listed gram is used and nothing else is added._

## Turkey & Rice Stuffed Green Peppers

**Meal** · serves 1 (2 pepper halves) · **2.56 g fat per serving** (cooked/dry screen; 2.41 g as listed) (limit 3 g) · 0.62 g sat fat · 45 mg cholesterol · 29 g protein · 292 kcal · 8.0 g fiber · 532 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 2.6 oz 99%-fat-free ground turkey | 75 g | Ground turkey, fat free, raw (05662) | 1.462 |
| 2 Tbsp dry rice | 25 g | Rice, white, long-grain, regular, raw, enriched (20044) | 0.165 |
| 1/3 cup | 75 g | Beverages, water, tap, municipal (14429) | 0.000 |
| 2 medium green peppers | 240 g | Peppers, sweet, green, raw (11333) | 0.408 |
| 1/2 cup canned tomatoes | 120 g | Tomatoes, red, ripe, canned, packed in tomato juice (11531) | 0.300 |
| 1/4 cup | 40 g | Onions, raw (11282) | 0.040 |
| 1 clove | 3 g | Garlic, raw (11215) | 0.015 |
| 1/2 tsp | 0.5 g | Spices, oregano, dried (02027) | 0.021 |
| 3 Tbsp nonfat mozzarella | 20 g | Cheese, mozzarella, nonfat (42304) | 0.000 |
| pinch | 0.5 g | Salt, table (02047) | 0.000 |

**Method**

1. Simmer the rice in the water, covered, 18 min.
2. Brown the ground turkey with the onion and garlic in a dry nonstick pan until no pink remains (165 °F). Stir in the rice, half the tomatoes and the oregano.
3. Scrub the produce under running water with a clean brush. Halve the peppers, remove the seeds, fill with the turkey mixture and top with the remaining tomatoes and the mozzarella.
4. Cover with foil and bake at 375 °F for 30 min, then uncovered for 10 min, until the peppers are tender.

_Largest fat source: Ground turkey, fat free, raw (1.46 g per serving). Every listed gram is used and nothing else is added._

## Alaska Pollock & Sweet Corn Chowder (meal bowl)

**Meal** · serves 2 (about 2 cups) · **2.23 g fat per serving** (limit 3 g) · 0.53 g sat fat · 74 mg cholesterol · 38 g protein · 491 kcal · 7.6 g fiber · 1417 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 10.5 oz pollock fillets | 300 g | Fish, pollock, Alaska, raw (may have been previously frozen) (15066) | 1.230 |
| 2 medium russets | 400 g | Potatoes, russet, flesh and skin, raw (11353) | 0.320 |
| 2 cups | 480 g | Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim) (01085) | 0.384 |
| 1 cup canned with liquid | 250 g | Corn, sweet, yellow, canned, no salt added, solids and liquids (11771) | 1.925 |
| 1 small onion | 100 g | Onions, raw (11282) | 0.100 |
| 2 small carrots | 120 g | Carrots, raw (11124) | 0.288 |
| 2 Tbsp | 16 g | Wheat flour, white, all-purpose, enriched, bleached (20081) | 0.157 |
| 2 cups reduced-sodium broth | 480 g | Soup, chicken broth, less/reduced sodium, ready to serve (06183) | 0.000 |
| 1/2 tsp | 0.6 g | Spices, thyme, dried (02042) | 0.045 |
| 1/8 tsp | 1 g | Salt, table (02047) | 0.000 |
| pinch | 0.2 g | Spices, pepper, black (02030) | 0.007 |

**Method**

1. Scrub the produce under running water with a clean brush. Dice the potatoes, carrot and onion. Simmer them in the broth with the thyme for 12 min, until the potatoes are tender.
2. Whisk the flour into the cold skim milk, stir it into the pot with the corn and its liquid, and simmer 3 min until thickened.
3. Add the pollock in 1-inch pieces and simmer gently 5–6 min, until opaque and 145 °F. Season with the salt and pepper.

_Largest fat source: Corn, sweet, yellow, canned, no salt added, solids and liquids (0.96 g per serving). Every listed gram is used and nothing else is added._

## Cod & Pea 'Fried' Rice (no oil)

**Meal** · serves 1 (1 large bowl) · **1.84 g fat per serving** (cooked/dry screen; 1.73 g as listed) (limit 3 g) · 0.34 g sat fat · 47 mg cholesterol · 31 g protein · 407 kcal · 2.9 g fiber · 1145 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 3.5 oz raw Pacific cod fillet (100 g) | 100 g | Fish, cod, Pacific, raw (may have been previously frozen) (15019) | 0.410 |
| 1/3 cup dry rice (60 g) | 60 g | Rice, white, long-grain, regular, raw, enriched (20044) | 0.396 |
| 2/3 cup + 2 Tbsp water (180 g: 150 g for the rice, 30 g for the vegetables) | 180 g | Beverages, water, tap, municipal (14429) | 0.000 |
| 2 large egg whites (66 g) | 66 g | Egg, white, raw, fresh (01124) | 0.112 |
| scant 1/2 cup canned green peas, drained and rinsed (60 g, weighed after rinsing) ⚠️ | 60 g | Peas, green, canned, drained solids, rinsed in tap water (11311) | 0.570 |
| 1 small carrot (50 g) | 50 g | Carrots, raw (11124) | 0.120 |
| 3 Tbsp onions (30 g) | 30 g | Onions, raw (11282) | 0.030 |
| 1 tsp grated fresh ginger (5 g) | 5 g | Ginger root, raw (11216) | 0.037 |
| 2 tsp soy sauce made from soy and wheat (shoyu) (10 g) | 10 g | Soy sauce made from soy and wheat (shoyu) (16123) | 0.057 |

**Method**

1. Cook the rice in 150 g of the counted water; spread it out to cool slightly (or use freshly cooked rice).
2. Poach the cod in a covered pan with a little extra water (poured off and not counted) for 6–8 min, until opaque, flaking with a fork and 145 °F in the thickest part. Lift it onto a clean plate and flake it.
3. Scrub the produce under running water with a clean brush. Soften the diced carrot, onion and grated ginger in a nonstick pan with the remaining 30 g of the counted water, 4 min. Add the rice and the drained peas.
4. In a separate clean nonstick pan (no oil), scramble the egg whites until fully set and 160 °F on a thermometer, so raw white touches no other food (A106). Fold the cooked whites and the flaked cod into the rice with the soy sauce, and heat the whole mixture until steaming (165 °F).

**Double-check:** canned peas: canned form of many-part produce; pending your confirmation (20:44Z did not mention canned).

_Largest fat source: Peas, green, canned, drained solids, rinsed in tap water (0.57 g per serving). Every listed gram is used and nothing else is added._

## Egg-White Shakshuka with Whole-Wheat French Bread

**Meal** · serves 1 (1 skillet + bread) · **2.13 g fat per serving** (limit 3 g) · 0.17 g sat fat · 0 mg cholesterol · 30 g protein · 337 kcal · 11.3 g fiber · 1065 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 6 large egg whites (or 3/4 cup carton whites) | 198 g | Egg, white, raw, fresh (01124) | 0.337 |
| 1 1/4 cups canned tomatoes in juice | 300 g | Tomatoes, red, ripe, canned, packed in tomato juice (11531) | 0.750 |
| 1 small red pepper | 100 g | Peppers, sweet, red, raw (11821) | 0.300 |
| 1/2 small onion | 60 g | Onions, raw (11282) | 0.060 |
| 2 cloves | 6 g | Garlic, raw (11215) | 0.030 |
| 1/4 tsp | 0.5 g | Spices, paprika (02028) | 0.064 |
| 1/8 tsp ground | 0.3 g | Spices, cumin seed (02014) | 0.067 |
| pinch | 0.5 g | Salt, table (02047) | 0.000 |
| 3 Tbsp water | 45 g | Beverages, water, tap, municipal (14429) | 0.000 |
| 2-inch piece whole-wheat baguette | 50 g | Bread, french or vienna, whole wheat (28318) | 0.520 |

**Method**

1. Scrub the produce under running water with a clean brush. Soften the onion, red pepper and garlic in a small nonstick skillet with the 3 Tbsp listed water, 5 min. Add the paprika, cumin and canned tomatoes and simmer 10 min until thick.
2. Make 3 wells and pour in the egg whites. Cover and cook on low 6–8 min, until the whites are fully set (160 °F).
3. Serve with the bread for dipping.

_Largest fat source: Tomatoes, red, ripe, canned, packed in tomato juice (0.75 g per serving). Every listed gram is used and nothing else is added._

## Cajun Red Beans & Rice with Deli Turkey

**Meal** · serves 1 (1 bowl) · **1.57 g fat per serving** (cooked/dry screen; 1.48 g as listed) (limit 3 g) · 0.42 g sat fat · 18 mg cholesterol · 21 g protein · 361 kcal · 9.7 g fiber · 722 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1/2 cup canned red kidney beans, with their liquid (130 g) | 130 g | Beans, kidney, red, mature seeds, canned, solids and liquids (16034) | 0.468 |
| 1/4 cup dry rice (45 g) | 45 g | Rice, white, long-grain, regular, raw, enriched (20044) | 0.297 |
| 1/2 cup + 2 Tbsp water (140 g: 110 g for the rice, 30 g for the sauté) | 140 g | Beverages, water, tap, municipal (14429) | 0.000 |
| 1.4 oz low-fat, low-salt deli turkey breast (40 g) ⚠️ | 40 g | Turkey breast, low salt, prepackaged or deli, luncheon meat (07046) | 0.332 |
| 1/2 bell pepper (60 g) | 60 g | Peppers, sweet, green, raw (11333) | 0.102 |
| 1/3 cup onions (50 g) | 50 g | Onions, raw (11282) | 0.050 |
| 1 clove garlic (3 g) | 3 g | Garlic, raw (11215) | 0.015 |
| 1/4 cup canned tomatoes, with their juice (60 g) | 60 g | Tomatoes, red, ripe, canned, packed in tomato juice (11531) | 0.150 |
| 1/8 tsp paprika (0.3 g) | 0.3 g | Spices, paprika (02028) | 0.039 |
| pinch cayenne pepper (0.1 g) | 0.1 g | Spices, pepper, red or cayenne (02031) | 0.017 |
| pinch dried thyme (0.2 g) | 0.2 g | Spices, thyme, dried (02042) | 0.015 |

**Method**

1. Cook the rice in 110 g of the counted water, covered, 18 min.
2. Scrub the produce under running water with a clean brush. Soften the diced deli turkey, green pepper, onion and garlic in the remaining 30 g of the counted water, 5 min. Add the beans with their liquid, the canned tomatoes and the spices.
3. Simmer 12 min, mashing a few beans to thicken, until steaming hot (165 °F). Serve over the rice.

**Double-check:** deli turkey or chicken: low-fat only (no pork or beef deli meat); heat until steaming (165 °F).

_Largest fat source: Beans, kidney, red, mature seeds, canned, solids and liquids (0.47 g per serving). Every listed gram is used and nothing else is added._

## Lemon-Pepper Pacific Cod with Couscous & Maple Carrots

> **NOT IMPORTED (E skip, E69): near-duplicate of A66 cod-with-couscous-carrot-and-red-pepper; see E batch12_B18.py line 145 and audit/SUPERSEDED.md row 29. Not a published page.**

**Meal** · serves 1 (whole plate) · **1.79 g fat per serving** (limit 3 g) · 0.36 g sat fat · 80 mg cholesterol · 36 g protein · 400 kcal · 8.6 g fiber · 1261 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 6 oz Pacific cod | 170 g | Fish, cod, Pacific, raw (may have been previously frozen) (15019) | 0.697 |
| 1/4 cup dry | 45 g | Couscous, dry (20028) | 0.288 |
| 6 Tbsp reduced-sodium broth | 90 g | Soup, chicken broth, less/reduced sodium, ready to serve (06183) | 0.000 |
| 2 medium carrots | 150 g | Carrots, raw (11124) | 0.360 |
| 3 Tbsp water | 45 g | Beverages, water, tap, municipal (14429) | 0.000 |
| 1 1/2 tsp | 8 g | Syrups, maple (19353) | 0.005 |
| 1 Tbsp bottled | 15 g | Lemon juice from concentrate, canned or bottled (09153) | 0.011 |
| 1/8 tsp | 0.2 g | Spices, pepper, black (02030) | 0.007 |
| 1/2 tsp | 0.3 g | Spices, parsley, dried (02029) | 0.016 |
| 2/3 cup canned, drained ⚠️ | 100 g | Beans, snap, green, canned, regular pack, drained solids (11056) | 0.410 |
| pinch | 0.4 g | Salt, table (02047) | 0.000 |

**Method**

1. Scrub the produce under running water with a clean brush. Slice the carrots and simmer in a covered pan with the 3 Tbsp listed water and the maple syrup for 8–10 min, uncovering at the end to glaze.
2. Bring the broth to a boil, stir in the couscous, cover, and let stand 5 min off the heat. Fluff with the parsley.
3. Bake the cod on parchment at 425 °F with the lemon juice and pepper for 12 min, until it flakes and reaches 145 °F. Heat the green beans and plate everything.

**Double-check:** canned green beans: canned form of many-part produce; pending your confirmation.

_Largest fat source: Fish, cod, Pacific, raw (may have been previously frozen) (0.70 g per serving). Every listed gram is used and nothing else is added._

## Black Bean Dip with Carrot, Cucumber & Pepper Sticks

**Snack** · serves 1 (1/3 cup dip + 1 1/2 cups vegetables) · **0.77 g fat per serving** (limit 1 g) · 0.15 g sat fat · 0 mg cholesterol · 8 g protein · 148 kcal · 10.1 g fiber · 606 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1/3 cup, with liquid | 90 g | Beans, black turtle, mature seeds, canned (16018) | 0.261 |
| 2 Tbsp jarred | 30 g | Sauce, salsa, ready-to-serve (06164) | 0.051 |
| 1 tsp bottled | 5 g | Lime juice, canned or bottled, unsweetened (09161) | 0.012 |
| 1/8 tsp | 0.3 g | Spices, garlic powder (02020) | 0.002 |
| pinch ground | 0.2 g | Spices, cumin seed (02014) | 0.045 |
| 1 medium carrot | 60 g | Carrots, raw (11124) | 0.144 |
| 1/2 cucumber | 100 g | Cucumber, with peel, raw (11205) | 0.110 |
| 1/3 pepper | 50 g | Peppers, sweet, red, raw (11821) | 0.150 |

**Method**

1. Mash the beans with their canning liquid (counted) with the salsa, lime juice, garlic powder and cumin. Warm it if you like.
2. Scrub the produce under running water with a clean brush. Cut the carrot, cucumber and red pepper into sticks for dipping.

_Largest fat source: Beans, black turtle, mature seeds, canned (0.26 g per serving). Every listed gram is used and nothing else is added._

## Warm Chili-Lime Pineapple Spears

**Snack** · serves 1 (about 1 cup) · **0.21 g fat per serving** (limit 1 g) · 0.02 g sat fat · 0 mg cholesterol · 1 g protein · 86 kcal · 1.9 g fiber · 88 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| about 6 canned spears, drained | 140 g | Pineapple, canned, juice pack, drained (09354) | 0.154 |
| 1 tsp bottled | 5 g | Lime juice, canned or bottled, unsweetened (09161) | 0.012 |
| 1/8 tsp | 0.3 g | Spices, chili powder (02009) | 0.043 |
| pinch | 0.2 g | Salt, table (02047) | 0.000 |

**Method**

1. Weigh the drained spears (the juice is discarded and not counted). Sprinkle with the chili powder and salt.
2. Warm them in a dry nonstick skillet 2–3 min per side so the spice is heated, then squeeze over the lime juice.

_Largest fat source: Pineapple, canned, juice pack, drained (0.15 g per serving). Every listed gram is used and nothing else is added._

## Quick-Pickled Cucumber & Carrot Ribbons

**Snack** · serves 2 (about 3/4 cup) · **0.21 g fat per serving** (limit 1 g) · 0.05 g sat fat · 0 mg cholesterol · 1 g protein · 54 kcal · 1.6 g fiber · 226 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1 medium cucumber | 200 g | Cucumber, with peel, raw (11205) | 0.220 |
| 1 large carrot | 80 g | Carrots, raw (11124) | 0.192 |
| 1/4 cup | 60 g | Vinegar, cider (02048) | 0.000 |
| 1/4 cup | 60 g | Beverages, water, tap, municipal (14429) | 0.000 |
| 2 tsp | 8 g | Sugars, granulated (19335) | 0.000 |
| 1/8 tsp | 1 g | Salt, table (02047) | 0.000 |
| 1/4 tsp | 0.3 g | Spices, dill weed, dried (02017) | 0.013 |

**Method**

1. Scrub the produce under running water with a clean brush. Shave the cucumber and carrot into ribbons with a vegetable peeler.
2. Stir the vinegar, water, sugar, salt and dill until the sugar dissolves. Pour over the ribbons and chill 30 min. Eat the same day.

_Largest fat source: Cucumber, with peel, raw (0.11 g per serving). Every listed gram is used and nothing else is added._

## Frozen Banana-Pineapple Pops (dairy-free)

**Dessert** · serves 4 (1 pop) · **0.28 g fat per serving** (limit 1 g) · 0.07 g sat fat · 0 mg cholesterol · 1 g protein · 104 kcal · 2.1 g fiber · 2 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 2 medium bananas | 236 g | Bananas, raw (09040) | 0.779 |
| 1 cup canned in juice | 240 g | Pineapple, canned, juice pack, solids and liquids (09268) | 0.192 |
| 1/2 cup | 120 g | Pineapple juice, canned or bottled, unsweetened, without added ascorbic acid (09273) | 0.144 |

**Method**

1. Blend the peeled bananas, canned pineapple and pineapple juice until smooth. Pour into 4 pop molds and freeze at least 4 h.

_Largest fat source: Bananas, raw (0.19 g per serving). Every listed gram is used and nothing else is added._

## Garlic-Tomato Matzo

**Snack** · serves 1 (1 board) · **0.58 g fat per serving** (limit 1 g) · 0.09 g sat fat · 0 mg cholesterol · 4 g protein · 134 kcal · 1.9 g fiber · 83 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1 matzo board | 28 g | Crackers, matzo, plain (18217) | 0.392 |
| 1 small tomato | 80 g | Tomatoes, red, ripe, raw, year round average (11529) | 0.160 |
| 1 small clove | 3 g | Garlic, raw (11215) | 0.015 |
| 1 tsp | 5 g | Vinegar, balsamic (02069) | 0.000 |
| pinch | 0.2 g | Spices, oregano, dried (02027) | 0.009 |
| pinch | 0.2 g | Salt, table (02047) | 0.000 |

**Method**

1. Scrub the produce under running water with a clean brush. Dice the tomato and toss it with the grated garlic, balsamic, oregano and salt.
2. Spoon onto the matzo right before eating.

_Largest fat source: Crackers, matzo, plain (0.39 g per serving). Every listed gram is used and nothing else is added._

## Sweet-and-Sour Beet & Orange Cup

**Snack** · serves 1 (about 1 cup) · **0.25 g fat per serving** (limit 1 g) · 0.04 g sat fat · 0 mg cholesterol · 2 g protein · 89 kcal · 3.8 g fiber · 234 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 3/4 cup canned, drained | 120 g | Beets, canned, drained solids (11084) | 0.168 |
| 1/2 orange | 70 g | Oranges, raw, all commercial varieties (09200) | 0.084 |
| 1 Tbsp | 15 g | Vinegar, cider (02048) | 0.000 |
| 1 tsp | 4 g | Sugars, granulated (19335) | 0.000 |

**Method**

1. Drain and slice the canned beets. Peel and segment the orange and toss both with the vinegar and sugar.

_Largest fat source: Beets, canned, drained solids (0.17 g per serving). Every listed gram is used and nothing else is added._

## Corn Flake, Pretzel & Apricot Crunch Mix

**Snack** · serves 1 (about 1 cup) · **0.43 g fat per serving** (limit 1 g) · 0.06 g sat fat · 0 mg cholesterol · 3 g protein · 129 kcal · 2.1 g fiber · 235 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 2/3 cup plain corn flakes (15 g) | 15 g | Cereals ready-to-eat, KELLOGG, KELLOGG'S Corn Flakes (08020) | 0.060 |
| 5 small twists snacks, pretzels (10 g) | 10 g | Snacks, pretzels, hard, plain, salted (19047) | 0.293 |
| 15 g dried apricots, chopped (replaces raisins) ⚠️ | 15 g | Apricots, dried, sulfured, uncooked (09032) | 0.076 |
| pinch ground cinnamon (0.3 g) | 0.3 g | Spices, cinnamon, ground (02010) | 0.004 |

**Method**

1. Toss the cereal, broken pretzels, dried apricots and cinnamon together. Store sealed.

**Double-check:** dried apricots (dried fruit).

_Largest fat source: Snacks, pretzels, hard, plain, salted (0.29 g per serving). Every listed gram is used and nothing else is added._

## Maple-Thyme Roasted Carrots & Parsnips

**Snack** · serves 2 (about 1 cup) · **0.56 g fat per serving** (limit 1 g) · 0.09 g sat fat · 0 mg cholesterol · 2 g protein · 136 kcal · 7.8 g fiber · 196 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 3 medium carrots | 200 g | Carrots, raw (11124) | 0.480 |
| 2 medium parsnips | 200 g | Parsnips, raw (11298) | 0.600 |
| 1 Tbsp | 15 g | Syrups, maple (19353) | 0.009 |
| 1/2 tsp | 0.5 g | Spices, thyme, dried (02042) | 0.037 |
| pinch | 0.6 g | Salt, table (02047) | 0.000 |

**Method**

1. Scrub the produce under running water with a clean brush. Heat the oven to 425 °F and line a sheet pan with parchment (no oil or spray). Peel the parsnips. Cut both vegetables into sticks and toss with the maple syrup, thyme and salt.
2. Roast 25–30 min, turning once, until tender and browned at the edges.

_Largest fat source: Parsnips, raw (0.30 g per serving). Every listed gram is used and nothing else is added._

## Balsamic Roasted Beets & Red Onion

**Snack** · serves 2 (about 3/4 cup) · **0.31 g fat per serving** (limit 1 g) · 0.06 g sat fat · 0 mg cholesterol · 3 g protein · 98 kcal · 5.0 g fiber · 219 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 3 medium beets | 300 g | Beets, raw (11080) | 0.510 |
| 1 small red onion | 100 g | Onions, raw (11282) | 0.100 |
| 2 Tbsp | 30 g | Vinegar, balsamic (02069) | 0.000 |
| pinch | 0.5 g | Salt, table (02047) | 0.000 |

**Method**

1. Scrub the produce under running water with a clean brush. Heat the oven to 425 °F and line a sheet pan with parchment (no oil or spray). Peel the beets and cut them into wedges. Cut the onion into wedges.
2. Roast on parchment, covered with foil, 25 min; uncover, drizzle with the balsamic, and roast 10 min more.

_Largest fat source: Beets, raw (0.26 g per serving). Every listed gram is used and nothing else is added._

## Cinnamon-Roasted Butternut Squash

**Snack** · serves 4 (about 3/4 cup) · **0.16 g fat per serving** (limit 1 g) · 0.03 g sat fat · 0 mg cholesterol · 2 g protein · 81 kcal · 3.1 g fiber · 84 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1 small butternut squash, peeled | 600 g | Squash, winter, butternut, raw (11485) | 0.600 |
| 1 Tbsp + 1 tsp | 20 g | Syrups, maple (19353) | 0.012 |
| 1/2 tsp | 1 g | Spices, cinnamon, ground (02010) | 0.012 |
| pinch | 0.8 g | Salt, table (02047) | 0.000 |

**Method**

1. Scrub the produce under running water with a clean brush. Heat the oven to 425 °F and line a sheet pan with parchment (no oil or spray). Peel and seed the squash and cut it into 1-inch cubes. Toss with the maple syrup, cinnamon and salt.
2. Roast 25–30 min, until tender.

_Largest fat source: Squash, winter, butternut, raw (0.15 g per serving). Every listed gram is used and nothing else is added._

## Cucumber-Radish Salad with Cider Vinegar

**Snack** · serves 2 (about 1 cup) · **0.17 g fat per serving** (limit 1 g) · 0.05 g sat fat · 0 mg cholesterol · 1 g protein · 34 kcal · 1.3 g fiber · 119 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1 medium cucumber | 200 g | Cucumber, with peel, raw (11205) | 0.220 |
| 8 radishes | 100 g | Radishes, raw (11429) | 0.100 |
| 2 Tbsp | 30 g | Vinegar, cider (02048) | 0.000 |
| 1 tsp | 4 g | Sugars, granulated (19335) | 0.000 |
| pinch | 0.5 g | Salt, table (02047) | 0.000 |
| 1/4 tsp | 0.3 g | Spices, dill weed, dried (02017) | 0.013 |

**Method**

1. Scrub the produce under running water with a clean brush. Thinly slice the cucumber and radishes. Toss with the vinegar, sugar, salt and dill. Eat the same day.

_Largest fat source: Cucumber, with peel, raw (0.11 g per serving). Every listed gram is used and nothing else is added._

## Garlic Smashed Red Potatoes (broth, no butter)

**Snack** · serves 2 (about 1 cup) · **0.32 g fat per serving** (limit 1 g) · 0.08 g sat fat · 0 mg cholesterol · 5 g protein · 153 kcal · 3.6 g fiber · 273 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 4 medium red potatoes | 400 g | Potatoes, red, flesh and skin, raw (11355) | 0.560 |
| 3 cloves | 10 g | Garlic, raw (11215) | 0.050 |
| 1/2 cup reduced-sodium broth | 120 g | Soup, chicken broth, less/reduced sodium, ready to serve (06183) | 0.000 |
| 1 tsp | 0.5 g | Spices, parsley, dried (02029) | 0.027 |
| pinch | 0.1 g | Spices, pepper, black (02030) | 0.003 |
| pinch | 0.5 g | Salt, table (02047) | 0.000 |

**Method**

1. Scrub the produce under running water with a clean brush. Simmer the whole potatoes and garlic cloves in a pot of plain water until tender, 15–18 min. Drain (the water is discarded and not counted).
2. Smash with the hot broth, parsley and pepper.

_Largest fat source: Potatoes, red, flesh and skin, raw (0.28 g per serving). Every listed gram is used and nothing else is added._

## Lemon-Pepper Roasted Turnips & Carrots

**Snack** · serves 2 (about 1 cup) · **0.34 g fat per serving** (limit 1 g) · 0.05 g sat fat · 0 mg cholesterol · 2 g protein · 74 kcal · 4.9 g fiber · 270 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 2 medium turnips | 300 g | Turnips, raw (11564) | 0.300 |
| 2 medium carrots | 150 g | Carrots, raw (11124) | 0.360 |
| 1 Tbsp bottled | 15 g | Lemon juice from concentrate, canned or bottled (09153) | 0.011 |
| 1/8 tsp | 0.3 g | Spices, pepper, black (02030) | 0.010 |
| pinch | 0.6 g | Salt, table (02047) | 0.000 |

**Method**

1. Scrub the produce under running water with a clean brush. Heat the oven to 425 °F and line a sheet pan with parchment (no oil or spray). Peel the turnips and cut them and the carrots into 1-inch pieces. Toss with the lemon juice, pepper and salt.
2. Roast 25–30 min, turning once.

_Largest fat source: Carrots, raw (0.18 g per serving). Every listed gram is used and nothing else is added._

## Zucchini & Tomato Tian with Dried Basil

**Snack** · serves 3 (1/3 of the dish) · **0.53 g fat per serving** (limit 1 g) · 0.12 g sat fat · 0 mg cholesterol · 2 g protein · 46 kcal · 2.6 g fiber · 117 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 2 small zucchini | 300 g | Squash, summer, zucchini, includes skin, raw (11477) | 0.960 |
| 2 medium tomatoes | 250 g | Tomatoes, red, ripe, raw, year round average (11529) | 0.500 |
| 1/2 onion | 80 g | Onions, raw (11282) | 0.080 |
| 2 cloves | 6 g | Garlic, raw (11215) | 0.030 |
| 1 tsp | 0.5 g | Spices, basil, dried (02003) | 0.020 |
| pinch | 0.8 g | Salt, table (02047) | 0.000 |
| pinch | 0.1 g | Spices, pepper, black (02030) | 0.003 |

**Method**

1. Scrub the produce under running water with a clean brush. Thinly slice the zucchini, tomatoes and onion. Spread the onion and garlic in a small baking dish.
2. Shingle the zucchini and tomato slices upright on top and sprinkle with the basil, salt and pepper.
3. Cover and bake at 375 °F for 30 min, then uncovered for 15 min, until tender.

_Largest fat source: Squash, summer, zucchini, includes skin, raw (0.32 g per serving). Every listed gram is used and nothing else is added._

## Sweet Potato Toasts Two Ways (cottage cheese & cinnamon; egg white & salsa)

**Meal** · serves 1 (4 toasts) · **0.57 g fat per serving** (limit 3 g) · 0.19 g sat fat · 6 mg cholesterol · 23 g protein · 307 kcal · 6.7 g fiber · 804 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1 medium-large sweet potato | 200 g | Sweet potato, raw, unprepared (11507) | 0.100 |
| 1/3 cup nonfat cottage cheese | 85 g | Cheese, cottage, nonfat, uncreamed, dry, large or small curd (01014) | 0.246 |
| 1 tsp | 5 g | Syrups, maple (19353) | 0.003 |
| pinch | 0.3 g | Spices, cinnamon, ground (02010) | 0.004 |
| 3 large egg whites | 99 g | Egg, white, raw, fresh (01124) | 0.168 |
| 2 Tbsp jarred | 30 g | Sauce, salsa, ready-to-serve (06164) | 0.051 |

**Method**

1. Scrub the produce under running water with a clean brush. Cut the sweet potato lengthwise into four 1/4-inch slabs. Toast them in a toaster on high 2–3 cycles (or bake at 425 °F on parchment for 15–20 min) until tender.
2. Scramble the egg whites in a nonstick pan until fully set (160 °F).
3. Top two slabs with the cottage cheese, maple syrup and cinnamon, and two with the egg whites and salsa.

_Largest fat source: Cheese, cottage, nonfat, uncreamed, dry, large or small curd (0.25 g per serving). Every listed gram is used and nothing else is added._

## Whole-Wheat Pita Egg-White Pocket with Cucumber-Yogurt Sauce

**Meal** · serves 1 (1 stuffed pita + 1 orange) · **1.87 g fat per serving** (limit 3 g) · 0.22 g sat fat · 2 mg cholesterol · 27 g protein · 356 kcal · 8.8 g fiber · 694 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1 large whole-wheat pita (6.5-inch) | 64 g | Bread, pita, whole-wheat (18042) | 1.094 |
| 4 large egg whites | 132 g | Egg, white, raw, fresh (01124) | 0.224 |
| 2 Tbsp | 20 g | Onions, raw (11282) | 0.020 |
| 1/4 tsp | 0.3 g | Spices, oregano, dried (02027) | 0.013 |
| 1/2 tomato | 60 g | Tomatoes, red, ripe, raw, year round average (11529) | 0.120 |
| 1/3 cucumber | 60 g | Cucumber, with peel, raw (11205) | 0.066 |
| 2 1/2 Tbsp nonfat Greek yogurt | 40 g | Yogurt, Greek, plain, nonfat (01256) | 0.156 |
| 1 tsp bottled | 5 g | Lemon juice from concentrate, canned or bottled (09153) | 0.004 |
| pinch | 0.2 g | Spices, dill weed, dried (02017) | 0.009 |
| pinch | 0.3 g | Salt, table (02047) | 0.000 |
| 1 medium orange | 140 g | Oranges, raw, all commercial varieties (09200) | 0.168 |

**Method**

1. Scramble the egg whites with the onion and oregano in a nonstick pan until fully set (160 °F).
2. Scrub the produce under running water with a clean brush. Dice the tomato and cucumber. Stir the yogurt with the lemon juice, dill and salt.
3. Warm the pita, open the pocket, and fill it with the eggs, vegetables and sauce. Peel the orange to serve alongside.

_Largest fat source: Bread, pita, whole-wheat (1.09 g per serving). Every listed gram is used and nothing else is added._

## Egg-White Dutch Baby with Warm Peaches & a Glass of Skim Milk

**Meal** · serves 1 (1 small Dutch baby + 1 cup milk) · **0.79 g fat per serving** (limit 3 g) · 0.26 g sat fat · 7 mg cholesterol · 27 g protein · 380 kcal · 2.4 g fiber · 440 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1/4 cup flour | 30 g | Wheat flour, white, all-purpose, enriched, bleached (20081) | 0.294 |
| 3 large egg whites | 99 g | Egg, white, raw, fresh (01124) | 0.168 |
| 1 1/2 cups (1/2 cup in the batter, 1 cup to drink) | 365 g | Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim) (01085) | 0.292 |
| 1 tsp | 4 g | Sugars, granulated (19335) | 0.000 |
| 1/2 tsp | 2 g | Vanilla extract (02050) | 0.001 |
| pinch | 0.3 g | Salt, table (02047) | 0.000 |
| 1/2 cup canned, with juice | 124 g | Peaches, canned, juice pack, solids and liquids (09238) | 0.037 |
| 2 tsp | 5 g | Sugars, powdered (19336) | 0.000 |

**Method**

1. Heat the oven to 425 °F with a 6–8-inch ovenproof nonstick skillet inside for 10 min.
2. Whisk the flour, egg whites, 1/2 cup of the skim milk, sugar, vanilla and salt until smooth. Pour into the hot pan (no butter or oil) and bake 15–18 min, until puffed and golden; check the thickest part with a thermometer for 160 °F (do not judge by color).
3. Warm the peaches with their juice and spoon them into the center; dust with the powdered sugar. Drink the rest of the milk alongside.

_Largest fat source: Wheat flour, white, all-purpose, enriched, bleached (0.29 g per serving). Every listed gram is used and nothing else is added._

## Breakfast 'Fried' Rice with Egg Whites & Deli Turkey (no oil)

**Meal** · serves 1 (1 bowl) · **1.39 g fat per serving** (cooked/dry screen; 1.30 g as listed) (limit 3 g) · 0.24 g sat fat · 13 mg cholesterol · 27 g protein · 325 kcal · 2.4 g fiber · 853 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1/4 cup dry rice (45 g) | 45 g | Rice, white, long-grain, regular, raw, enriched (20044) | 0.297 |
| 1/2 cup + 2 Tbsp tap water (150 g) | 150 g | Beverages, water, tap, municipal (14429) | 0.000 |
| 1 oz low-fat, low-salt deli turkey breast (30 g) ⚠️ | 30 g | Turkey breast, low salt, prepackaged or deli, luncheon meat (07046) | 0.249 |
| 4 large egg whites (132 g) | 132 g | Egg, white, raw, fresh (01124) | 0.224 |
| 1/4 cup canned green peas, drained and rinsed (40 g weighed after rinsing) ⚠️ | 40 g | Peas, green, canned, drained solids, rinsed in tap water (11311) | 0.380 |
| 1/2 carrot (40 g) | 40 g | Carrots, raw (11124) | 0.096 |
| 3 Tbsp onions (30 g) | 30 g | Onions, raw (11282) | 0.030 |
| 1 tsp soy sauce made from soy and wheat (shoyu) (5 g) | 5 g | Soy sauce made from soy and wheat (shoyu) (16123) | 0.028 |

**Method**

1. Cook the rice in 1/2 cup of the water, covered, 18 min (or use freshly cooked rice).
2. Scrub the produce under running water with a clean brush. Cook the diced deli turkey, carrot and onion in a nonstick pan with the remaining 2 Tbsp water, 4 min, until the turkey is steaming (165 °F). Add the rice and the drained, rinsed peas.
3. In a separate clean nonstick pan (no oil), scramble the egg whites until fully set and 160 °F on a thermometer, so raw white touches no other food (A106). Fold the cooked whites into the rice with the soy sauce and heat until steaming (165 °F) (B31).

**Double-check:** canned peas: canned form of many-part produce; pending your confirmation (20:44Z did not mention canned); deli turkey or chicken: low-fat only (no pork or beef deli meat); heat until steaming (165 °F).

_Largest fat source: Peas, green, canned, drained solids, rinsed in tap water (0.38 g per serving). Every listed gram is used and nothing else is added._

## Banana Whole-Wheat Mug Muffin with a Skim Latte

**Meal** · serves 1 (1 mug muffin + 1 latte) · **1.29 g fat per serving** (limit 3 g) · 0.36 g sat fat · 5 mg cholesterol · 18 g protein · 305 kcal · 5.2 g fiber · 409 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1/2 large banana | 70 g | Bananas, raw (09040) | 0.231 |
| 1 large egg white | 33 g | Egg, white, raw, fresh (01124) | 0.056 |
| 1/4 cup whole-wheat flour | 30 g | Wheat flour, whole-grain (20080) | 0.750 |
| 1/2 tsp | 2 g | Leavening agents, baking powder, double-acting, straight phosphate (18370) | 0.000 |
| 2 tsp | 10 g | Syrups, maple (19353) | 0.006 |
| 1/4 tsp | 1 g | Vanilla extract (02050) | 0.001 |
| pinch | 0.3 g | Spices, cinnamon, ground (02010) | 0.004 |
| pinch | 0.2 g | Salt, table (02047) | 0.000 |
| 1 cup + 2 Tbsp | 270 g | Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim) (01085) | 0.216 |
| 1/2 cup brewed coffee | 120 g | Beverages, coffee, brewed, prepared with tap water (14209) | 0.024 |

**Method**

1. Mash the banana in a large microwave-safe mug. Whisk in the egg white, 2 Tbsp of the milk, the maple syrup and vanilla, then stir in the flour, baking powder, cinnamon and salt.
2. Microwave on high 90 seconds to 2 min, let it stand 1 min, then check the center with a thermometer: it must read 160 °F. If not, microwave in 15-second bursts and check again.
3. Heat the rest of the milk until steaming, froth it, and pour it over the coffee.

_Largest fat source: Wheat flour, whole-grain (0.75 g per serving). Every listed gram is used and nothing else is added._

## Sheet-Pan Lemon-Garlic Cod with Red Potatoes & Zucchini

**Meal** · serves 1 (whole pan) · **1.35 g fat per serving** (limit 3 g) · 0.32 g sat fat · 47 mg cholesterol · 22 g protein · 283 kcal · 6.2 g fiber · 598 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 3.5 oz raw Pacific cod fillet (100 g) | 100 g | Fish, cod, Pacific, raw (may have been previously frozen) (15019) | 0.410 |
| 2 medium red potatoes (250 g) | 250 g | Potatoes, red, flesh and skin, raw (11355) | 0.350 |
| 1 small zucchini (150 g) | 150 g | Squash, summer, zucchini, includes skin, raw (11477) | 0.480 |
| 2 cloves, minced garlic (6 g) | 6 g | Garlic, raw (11215) | 0.030 |
| 1 Tbsp bottled lemon juice from concentrate (15 g) | 15 g | Lemon juice from concentrate, canned or bottled (09153) | 0.011 |
| 1/4 tsp paprika (0.5 g) | 0.5 g | Spices, paprika (02028) | 0.064 |
| pinch table salt (0.6 g) | 0.6 g | Salt, table (02047) | 0.000 |
| pinch black pepper (0.1 g) | 0.1 g | Spices, pepper, black (02030) | 0.003 |

**Method**

1. Scrub the produce under running water with a clean brush. Heat the oven to 425 °F and line a sheet pan with parchment (no oil or spray). Cut the potatoes into 3/4-inch pieces, toss with half the paprika and salt, and roast 20 min.
2. Add the zucchini half-moons to the pan and roast 8 min.
3. On a separate board, toss the cod with the garlic, lemon juice, the rest of the paprika and salt, and the pepper. Lay it on a second parchment-lined pan, kept apart from the vegetables, and roast 10–12 min, until opaque, flaking with a fork and 145 °F in the thickest part. Then serve it with the hot vegetables (raw fish never touches the cooked vegetables).

_Largest fat source: Squash, summer, zucchini, includes skin, raw (0.48 g per serving). Every listed gram is used and nothing else is added._

## Pollock Piccata with Skim Mashed Potatoes & Green Beans

**Meal** · serves 1 (whole plate) · **1.50 g fat per serving** (limit 3 g) · 0.44 g sat fat · 79 mg cholesterol · 31 g protein · 366 kcal · 5.7 g fiber · 1465 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 6 oz pollock fillet | 170 g | Fish, pollock, Alaska, raw (may have been previously frozen) (15066) | 0.697 |
| 2 tsp | 6 g | Wheat flour, white, all-purpose, enriched, bleached (20081) | 0.059 |
| 1/3 cup reduced-sodium broth | 80 g | Soup, chicken broth, less/reduced sodium, ready to serve (06183) | 0.000 |
| 1 Tbsp bottled | 15 g | Lemon juice from concentrate, canned or bottled (09153) | 0.011 |
| 1 Tbsp, drained | 9 g | Capers, canned (02054) | 0.077 |
| 1 large russet | 250 g | Potatoes, russet, flesh and skin, raw (11353) | 0.200 |
| 1/4 cup | 60 g | Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim) (01085) | 0.048 |
| 2/3 cup canned, drained ⚠️ | 100 g | Beans, snap, green, canned, regular pack, drained solids (11056) | 0.410 |
| pinch | 0.5 g | Salt, table (02047) | 0.000 |
| pinch | 0.1 g | Spices, pepper, black (02030) | 0.003 |

**Method**

1. Scrub the produce under running water with a clean brush. Cube the scrubbed potato, skin on (it is weighed raw with skin, matching the USDA item), and boil it in a separate pot of plain water until tender, 12–15 min. Drain (that water is discarded), then mash with the hot skim milk and half the salt.
2. Dust the pollock with the flour and cook in a hot nonstick skillet (no oil) 3 min per side. Add the broth, lemon juice and capers, cover, and simmer 3–4 min, until the fish flakes and reaches 145 °F and the sauce thickens.
3. Heat the drained green beans and plate everything, spooning the sauce over the fish.

**Double-check:** canned green beans: canned form of many-part produce; pending your confirmation.

_Largest fat source: Fish, pollock, Alaska, raw (may have been previously frozen) (0.70 g per serving). Every listed gram is used and nothing else is added._

## Teriyaki Chicken & Pineapple Rice Bowl

**Meal** · serves 1 (1 bowl) · **2.29 g fat per serving** (cooked/dry screen; 2.21 g as listed) (limit 3 g) · 0.47 g sat fat · 44 mg cholesterol · 19 g protein · 338 kcal · 3.7 g fiber · 729 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 2 oz raw chicken breast | 60 g | Chicken, broiler or fryers, breast, skinless, boneless, meat only, raw (05062) | 1.572 |
| 1/4 cup dry rice | 45 g | Rice, white, long-grain, regular, raw, enriched (20044) | 0.297 |
| 1/2 cup + 2 Tbsp | 140 g | Beverages, water, tap, municipal (14429) | 0.000 |
| 1/2 pepper | 60 g | Peppers, sweet, red, raw (11821) | 0.180 |
| 1/4 onion | 40 g | Onions, raw (11282) | 0.040 |
| 1 tsp grated | 4 g | Ginger root, raw (11216) | 0.030 |
| 1/2 cup chunks, drained | 80 g | Pineapple, canned, juice pack, drained (09354) | 0.088 |
| 1 Tbsp | 18 g | Sauce, teriyaki, ready-to-serve (06112) | 0.004 |

**Method**

1. Cook the rice in 1/2 cup of the water, covered, 18 min.
2. Scrub the produce under running water with a clean brush. Cut the chicken into bite-size pieces. Cook in a nonstick skillet with the remaining 2 Tbsp water, 5–6 min, until 165 °F.
3. Add the red pepper, onion and ginger and cook 3 min, then the drained pineapple and teriyaki sauce, and simmer 1 min to glaze. Serve over the rice.

_Largest fat source: Chicken, broiler or fryers, breast, skinless, boneless, meat only, raw (1.57 g per serving). Every listed gram is used and nothing else is added._

## Baked Cod & Potato Cakes with Yogurt Tartar Sauce and Beets

**Meal** · serves 2 (2 cakes + sauce + beets) · **1.35 g fat per serving** (limit 3 g) · 0.30 g sat fat · 69 mg cholesterol · 37 g protein · 388 kcal · 5.3 g fiber · 1169 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 10 oz Pacific cod | 280 g | Fish, cod, Pacific, raw (may have been previously frozen) (15019) | 1.148 |
| 2 small russets | 300 g | Potatoes, russet, flesh and skin, raw (11353) | 0.240 |
| 2 large egg whites | 66 g | Egg, white, raw, fresh (01124) | 0.112 |
| 1 1/4 cups (crushed) | 30 g | Cereals ready-to-eat, KELLOGG, KELLOGG'S Corn Flakes (08020) | 0.120 |
| 1/4 cup, minced | 40 g | Onions, raw (11282) | 0.040 |
| 2 tsp bottled | 10 g | Lemon juice from concentrate, canned or bottled (09153) | 0.007 |
| 1 tsp | 0.5 g | Spices, parsley, dried (02029) | 0.027 |
| 1/4 tsp | 0.5 g | Spices, paprika (02028) | 0.064 |
| 1/8 tsp | 1 g | Salt, table (02047) | 0.000 |
| 1/2 cup nonfat Greek yogurt | 120 g | Yogurt, Greek, plain, nonfat (01256) | 0.468 |
| 2 Tbsp sweet relish | 30 g | Pickle relish, sweet (11945) | 0.141 |
| 1 1/2 cups canned, drained | 240 g | Beets, canned, drained solids (11084) | 0.336 |

**Method**

1. Scrub the produce under running water with a clean brush. Cube the scrubbed potatoes, skin on (weighed raw with skin, matching the USDA item), and boil them in a separate pot of plain water until tender. Drain (discarded) and mash.
2. Poach the cod in barely simmering water (a separate pan, discarded) for 6–8 min, until it flakes and reaches 145 °F. Flake it into the potatoes.
3. Mix in the egg whites, half the corn flakes (crushed), the onion, lemon juice, parsley, paprika and salt. Shape into 4 cakes, press into the rest of the crushed corn flakes, and bake on parchment at 425 °F for 18–20 min, turning once, until 160 °F inside.
4. Stir the yogurt with the relish for the tartar sauce. Serve with the drained canned beets.

_Largest fat source: Fish, cod, Pacific, raw (may have been previously frozen) (0.57 g per serving). Every listed gram is used and nothing else is added._

## Chicken Tortilla Soup with Baked Tortilla Strips (meal bowl)

**Meal** · serves 2 (about 2 cups + strips) · **2.34 g fat per serving** (limit 3 g) · 0.40 g sat fat · 29 mg cholesterol · 18 g protein · 186 kcal · 6.3 g fiber · 1396 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| about 3 oz raw chicken breast | 80 g | Chicken, broiler or fryers, breast, skinless, boneless, meat only, raw (05062) | 2.096 |
| 3 cups reduced-sodium broth | 720 g | Soup, chicken broth, less/reduced sodium, ready to serve (06183) | 0.000 |
| 1 1/4 cups canned tomatoes in juice | 300 g | Tomatoes, red, ripe, canned, packed in tomato juice (11531) | 0.750 |
| 1/4 cup canned, with liquid | 60 g | Peppers, hot chili, green, canned, pods, excluding seeds, solids and liquids (11329) | 0.060 |
| 1/4 cup, with liquid | 60 g | Corn, sweet, yellow, canned, no salt added, solids and liquids (11771) | 0.462 |
| 1/2 onion | 80 g | Onions, raw (11282) | 0.080 |
| 2/3 pepper | 80 g | Peppers, sweet, red, raw (11821) | 0.240 |
| 2 cloves | 6 g | Garlic, raw (11215) | 0.030 |
| 1/4 tsp ground | 0.5 g | Spices, cumin seed (02014) | 0.111 |
| 1/4 tsp | 0.5 g | Spices, chili powder (02009) | 0.071 |
| 1 Tbsp bottled | 15 g | Lime juice, canned or bottled, unsweetened (09161) | 0.035 |
| 1 corn tortilla (6-inch) | 26 g | Tortillas, ready-to-bake or -fry, corn (18363) | 0.741 |

**Method**

1. Cut the tortillas into strips and bake on parchment at 400 °F for 8–10 min, until crisp.
2. Scrub the produce under running water with a clean brush. Soften the onion, red pepper and garlic in 1/4 cup of the broth, 5 min. Add the rest of the broth, the tomatoes with their juice, the chiles with their liquid, the corn with its liquid, the cumin and the chili powder.
3. Add the chicken in small pieces and simmer 12 min, until it reaches 165 °F. Stir in the lime juice and top each bowl with the strips.

_Largest fat source: Chicken, broiler or fryers, breast, skinless, boneless, meat only, raw (1.05 g per serving). Every listed gram is used and nothing else is added._

## Black Bean & Egg-White Enchilada Bake

**Meal** · serves 4 (1/4 of the dish) · **2.31 g fat per serving** (cooked/dry screen; 2.18 g as listed) (limit 3 g) · 0.36 g sat fat · 4 mg cholesterol · 24 g protein · 281 kcal · 11.0 g fiber · 1129 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 7 corn tortillas (6-inch), torn to fit | 182 g | Tortillas, ready-to-bake or -fry, corn (18363) | 5.187 |
| 1 1/2 cups (canned, drained and rinsed) | 260 g | Beans, black, mature seeds, cooked, boiled, without salt (16015) | 1.404 |
| 8 large egg whites | 264 g | Egg, white, raw, fresh (01124) | 0.449 |
| 1 can (15 oz) tomato sauce | 425 g | Tomato products, canned, sauce (11549) | 1.275 |
| 1 can (4 oz), with liquid | 113 g | Peppers, hot chili, green, canned, pods, excluding seeds, solids and liquids (11329) | 0.113 |
| 1 tsp | 2 g | Spices, chili powder (02009) | 0.286 |
| 1/2 tsp | 1 g | Spices, garlic powder (02020) | 0.007 |
| 1/4 cup | 60 g | Beverages, water, tap, municipal (14429) | 0.000 |
| 3/4 cup shredded nonfat mozzarella | 80 g | Cheese, mozzarella, nonfat (42304) | 0.000 |

**Method**

1. Simmer the tomato sauce with the chili powder, garlic powder and water for 5 min.
2. Scramble the egg whites in a nonstick pan until just set (160 °F) and mix them with the drained, rinsed black beans (weighed after draining; cooked-bean proxy 16015) and the green chiles with their liquid.
3. Spread a little sauce in an 8-inch baking dish. Layer the tortillas, the bean filling and the sauce in 3 layers, finishing with sauce and the mozzarella.
4. Cover and bake at 375 °F for 20 min, then uncovered for 5 min, until bubbling and 165 °F in the center.

_Largest fat source: Tortillas, ready-to-bake or -fry, corn (1.30 g per serving). Every listed gram is used and nothing else is added._

## Butter-Free Bananas Foster

**Dessert** · serves 1 (1 banana with sauce) · **0.39 g fat per serving** (limit 1 g) · 0.13 g sat fat · 0 mg cholesterol · 1 g protein · 157 kcal · 3.2 g fiber · 5 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1 medium banana | 118 g | Bananas, raw (09040) | 0.389 |
| 1 Tbsp packed | 12 g | Sugars, brown (19334) | 0.000 |
| 4 tsp | 20 g | Beverages, water, tap, municipal (14429) | 0.000 |
| pinch | 0.3 g | Spices, cinnamon, ground (02010) | 0.004 |
| 1/2 tsp | 2 g | Vanilla extract (02050) | 0.001 |

**Method**

1. Simmer the brown sugar, water, cinnamon and vanilla in a small nonstick pan until syrupy, 1–2 min.
2. Add the peeled banana, sliced lengthwise, and cook 1 min per side, spooning the syrup over. Serve warm.

_Largest fat source: Bananas, raw (0.39 g per serving). Every listed gram is used and nothing else is added._

## Frozen Cocoa-Glazed Banana Coins

**Dessert** · serves 1 (about 12 coins) · **0.60 g fat per serving** (limit 1 g) · 0.27 g sat fat · 0 mg cholesterol · 1 g protein · 125 kcal · 3.3 g fiber · 2 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1 small banana | 100 g | Bananas, raw (09040) | 0.330 |
| 1 tsp (regular cocoa, ≤ 0.5 g fat per Tbsp on the label) ⚠️ | 2 g | Cocoa, dry powder, unsweetened (19165) | 0.274 |
| 2 tsp | 8 g | Sugars, granulated (19335) | 0.000 |
| 2 tsp | 10 g | Beverages, water, tap, municipal (14429) | 0.000 |

**Method**

1. Simmer the cocoa, sugar and water in a small pan for 1 min, stirring, to make a thick glaze.
2. Dip the peeled banana coins in the warm glaze, set them on parchment, and freeze 1 h.

**Double-check:** cocoa powder: 13.7 % fat, so it is portioned carefully; its fat is mostly stearic acid, but it counts in full.

_Largest fat source: Bananas, raw (0.33 g per serving). Every listed gram is used and nothing else is added._

## Dairy-Free Baked Pumpkin Custard Cups

**Dessert** · serves 4 (1 ramekin) · **0.41 g fat per serving** (limit 1 g) · 0.16 g sat fat · 0 mg cholesterol · 5 g protein · 133 kcal · 3.4 g fiber · 160 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1 can (15 oz) pumpkin | 425 g | Pumpkin, canned, without salt (11424) | 1.190 |
| 4 large egg whites | 132 g | Egg, white, raw, fresh (01124) | 0.224 |
| 1/4 cup | 80 g | Syrups, maple (19353) | 0.048 |
| 1/2 cup | 120 g | Pineapple juice, canned or bottled, unsweetened, without added ascorbic acid (09273) | 0.144 |
| 1 Tbsp | 8 g | Cornstarch (20027) | 0.004 |
| 3/4 tsp | 2 g | Spices, cinnamon, ground (02010) | 0.025 |
| 1/4 tsp | 0.5 g | Spices, ginger, ground (02021) | 0.021 |
| 1 tsp | 4 g | Vanilla extract (02050) | 0.002 |
| 1/8 tsp | 1 g | Salt, table (02047) | 0.000 |

**Method**

1. Whisk the pumpkin, egg whites, maple syrup, pineapple juice, cornstarch, cinnamon, ginger, vanilla and salt until smooth.
2. Divide among 4 ramekins, set them in a pan of hot water, and bake at 350 °F for 35–40 min, until set; the center of each cup must read 160 °F on a thermometer. (The water bath is preparation water, not food, and is not counted.) Serve warm or chilled.

_Largest fat source: Pumpkin, canned, without salt (0.30 g per serving). Every listed gram is used and nothing else is added._

## Smoky Split Pea & Potato Soup (no ham) with Whole-Wheat Pita

**Meal** · serves 2 (about 2 cups soup + 1/2 pita) · **1.83 g fat per serving** (limit 3 g) · 0.27 g sat fat · 0 mg cholesterol · 26 g protein · 476 kcal · 25.0 g fiber · 874 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 2/3 cup dry split peas ⚠️ | 140 g | Peas, green, split, mature seeds, raw (16085) | 1.624 |
| 1 medium red potato | 200 g | Potatoes, red, flesh and skin, raw (11355) | 0.280 |
| 2 medium carrots | 150 g | Carrots, raw (11124) | 0.360 |
| 1 medium onion | 120 g | Onions, raw (11282) | 0.120 |
| 2 cloves | 8 g | Garlic, raw (11215) | 0.040 |
| 1 1/2 cups reduced-sodium chicken broth | 360 g | Soup, chicken broth, less/reduced sodium, ready to serve (06183) | 0.000 |
| 3 cups water (simmered and eaten as part of the soup) | 720 g | Beverages, water, tap, municipal (14429) | 0.000 |
| 1/2 tsp smoked or sweet paprika | 1 g | Spices, paprika (02028) | 0.129 |
| pinch | 0.3 g | Spices, pepper, black (02030) | 0.010 |
| 2 tsp bottled | 10 g | Lemon juice from concentrate, canned or bottled (09153) | 0.007 |
| scant 1/4 tsp | 1 g | Salt, table (02047) | 0.000 |
| 1 large whole-wheat pita (6.5-inch), shared | 64 g | Bread, pita, whole-wheat (18042) | 1.094 |

**Method**

1. Rinse the dry split peas in a strainer and pick out any stones; the rinse water is poured off and not counted.
2. Scrub the produce under running water with a clean brush. Dice the potato (skin on, matching the USDA item), carrots and onion; mince the garlic.
3. Put the peas, vegetables, garlic, broth, the counted 720 g water, smoked paprika and pepper in a pot. Bring to a full boil, then cover and simmer 50–60 min, stirring now and then, until the peas fall apart.
4. Mash or blend part of the soup for a thick texture. Stir in the lemon juice and salt and bring back to a boil before serving.
5. Divide the cooked soup alone into 2 equal portions by weight. Warm the pita, cut it in half, and serve 32 g (half) on the side of each bowl; do not weigh it in with the soup.

**Double-check:** dry split peas: dried peas; pending your confirmation.

_Largest fat source: Peas, green, split, mature seeds, raw (0.81 g per serving). Every listed gram is used and nothing else is added._

## Mild Pacific Cod & Zucchini Curry with Rice

**Meal** · serves 1 (1 plate) · **2.12 g fat per serving** (cooked/dry screen; 2.03 g as listed) (limit 3 g) · 0.47 g sat fat · 73 mg cholesterol · 34 g protein · 411 kcal · 6.3 g fiber · 909 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 5 oz Pacific cod fillet | 150 g | Fish, cod, Pacific, raw (may have been previously frozen) (15019) | 0.615 |
| 1/4 cup dry long-grain rice | 50 g | Rice, white, long-grain, regular, raw, enriched (20044) | 0.330 |
| 3/4 cup water (150 g for the rice, 30 g for the vegetables) | 180 g | Beverages, water, tap, municipal (14429) | 0.000 |
| 2/3 cup canned tomatoes with their juice | 150 g | Tomatoes, red, ripe, canned, packed in tomato juice (11531) | 0.375 |
| 1/2 small onion | 60 g | Onions, raw (11282) | 0.060 |
| 1/2 small zucchini | 80 g | Squash, summer, zucchini, includes skin, raw (11477) | 0.256 |
| 1 tsp grated | 5 g | Ginger root, raw (11216) | 0.037 |
| 1 clove | 5 g | Garlic, raw (11215) | 0.025 |
| 3/4 tsp mild curry powder | 1.5 g | Spices, curry powder (02015) | 0.210 |
| 1/4 cup evaporated skim milk | 60 g | Milk, canned, evaporated, nonfat, with added vitamin A and vitamin D (01097) | 0.120 |
| pinch | 0.5 g | Salt, table (02047) | 0.000 |

**Method**

1. Cook the rice in 150 g of the counted water until tender and all the water is absorbed (fresh, eat hot).
2. Scrub the produce under running water with a clean brush. Dice the onion and zucchini; grate the ginger and mince the garlic.
3. In a nonstick pan, soften the onion, ginger and garlic in the remaining 30 g of the counted water, 4 min. Stir in the curry powder for 30 seconds, then add the canned tomatoes with their juice and the zucchini. Simmer 8 min.
4. Cut the cod into chunks, add it with the salt, cover and simmer gently 6–8 min, until it flakes and reaches 145 °F on a thermometer.
5. Stir in the evaporated skim milk and heat until steaming (do not boil hard). Serve over the rice.

_Largest fat source: Fish, cod, Pacific, raw (may have been previously frozen) (0.61 g per serving). Every listed gram is used and nothing else is added._

## Ginger-Steamed Pollock with Rice Noodles & Carrot-Zucchini Ribbons

**Meal** · serves 1 (1 bowl) · **1.62 g fat per serving** (limit 3 g) · 0.43 g sat fat · 74 mg cholesterol · 28 g protein · 402 kcal · 4.5 g fiber · 1265 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| about 5.5 oz Alaska pollock fillet | 160 g | Fish, pollock, Alaska, raw (may have been previously frozen) (15066) | 0.656 |
| 2 oz dry rice noodles | 60 g | Rice noodles, dry (20133) | 0.336 |
| 1 medium carrot | 80 g | Carrots, raw (11124) | 0.192 |
| 1/2 medium zucchini | 100 g | Squash, summer, zucchini, includes skin, raw (11477) | 0.320 |
| 2 tsp grated | 8 g | Ginger root, raw (11216) | 0.060 |
| 1 clove | 5 g | Garlic, raw (11215) | 0.025 |
| 1/2 cup reduced-sodium chicken broth | 120 g | Soup, chicken broth, less/reduced sodium, ready to serve (06183) | 0.000 |
| 1 tsp tamari | 5 g | Soy sauce made from soy (tamari) (16124) | 0.005 |
| 1 tsp | 4 g | Sugars, granulated (19335) | 0.000 |
| 1 tsp | 5 g | Vinegar, cider (02048) | 0.000 |
| 2 tsp bottled | 10 g | Lime juice, canned or bottled, unsweetened (09161) | 0.023 |

**Method**

1. Soak or boil the rice noodles in plain water as the package directs; drain (the water is discarded and not counted).
2. Scrub the produce under running water with a clean brush. Peel the carrot, then shave the carrot and the UNPEELED zucchini into ribbons with a vegetable peeler (keep the zucchini skin; it is counted). Grate the ginger and mince the garlic.
3. Lay the pollock on a heatproof plate, scatter half the ginger over it, and steam over boiling water in a covered pot 8–10 min, until it flakes and reaches 145 °F on a thermometer (the steaming water is poured off and not counted).
4. Meanwhile simmer the broth with the rest of the ginger, the garlic, tamari, sugar and vinegar for 2 min. Add the ribbons and simmer 2–3 min until tender.
5. Put the noodles in a bowl, top with the vegetables and broth, lay the fish on top, and finish with the lime juice.

_Largest fat source: Fish, pollock, Alaska, raw (may have been previously frozen) (0.66 g per serving). Every listed gram is used and nothing else is added._

## White Bean & Carrot Cassoulet-Style Bake (no sausage)

**Meal** · serves 2 (1/2 of the dish (about 1 1/2 cups)) · **2.42 g fat per serving** (cooked/dry screen; 2.17 g as listed) (limit 3 g) · 0.56 g sat fat · 0 mg cholesterol · 27 g protein · 467 kcal · 21.4 g fiber · 902 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| about 1 1/2 cans (15 oz) low-sodium great northern beans, with their liquid | 600 g | Beans, great northern, mature seeds, canned, low sodium (16326) | 2.340 |
| 3/4 cup canned tomatoes with their juice | 200 g | Tomatoes, red, ripe, canned, packed in tomato juice (11531) | 0.500 |
| 3 medium carrots | 200 g | Carrots, raw (11124) | 0.480 |
| 1 medium onion | 150 g | Onions, raw (11282) | 0.150 |
| 3 cloves | 10 g | Garlic, raw (11215) | 0.050 |
| 1/2 cup reduced-sodium chicken broth | 120 g | Soup, chicken broth, less/reduced sodium, ready to serve (06183) | 0.000 |
| 1/2 tsp | 0.5 g | Spices, thyme, dried (02042) | 0.037 |
| 1/2 tsp smoked or sweet paprika | 1 g | Spices, paprika (02028) | 0.129 |
| pinch | 0.3 g | Spices, pepper, black (02030) | 0.010 |
| 2 Tbsp plain dry breadcrumbs | 12 g | Bread crumbs, dry, grated, plain (18079) | 0.636 |

**Method**

1. Heat the oven to 375 °F.
2. Scrub the produce under running water with a clean brush. Dice the carrots and onion; mince the garlic.
3. Simmer the carrots, onion and garlic in the broth in an ovenproof pan, covered, 8 min.
4. Stir in the beans WITH their canning liquid, the canned tomatoes with juice, thyme, paprika and pepper. Bring to a boil.
5. Cover and bake 25 min. Uncover, scatter the breadcrumbs over the top, and bake 15 min more, until bubbling and 165 °F in the center.
6. Divide into 2 equal portions by weight, sharing the crumb topping evenly.

_Largest fat source: Beans, great northern, mature seeds, canned, low sodium (1.17 g per serving). Every listed gram is used and nothing else is added._

## Cod Kedgeree (curried rice with flaked cod, egg whites & peas)

**Meal** · serves 1 (1 bowl) · **1.54 g fat per serving** (cooked/dry screen; 1.44 g as listed) (limit 3 g) · 0.28 g sat fat · 52 mg cholesterol · 36 g protein · 402 kcal · 4.7 g fiber · 983 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| about 4 oz Pacific cod fillet | 110 g | Fish, cod, Pacific, raw (may have been previously frozen) (15019) | 0.451 |
| generous 1/4 cup dry long-grain rice | 55 g | Rice, white, long-grain, regular, raw, enriched (20044) | 0.363 |
| 2/3 cup water for the rice | 165 g | Beverages, water, tap, municipal (14429) | 0.000 |
| 1/2 cup reduced-sodium chicken broth (for poaching; all used in the dish) | 120 g | Soup, chicken broth, less/reduced sodium, ready to serve (06183) | 0.000 |
| 3 large egg whites (pasteurized) | 99 g | Egg, white, raw, fresh (01124) | 0.168 |
| 1/3 cup canned no-salt-added peas, drained ⚠️ | 50 g | Peas, green, canned, no salt added, drained solids (11813) | 0.175 |
| 1/2 small onion | 60 g | Onions, raw (11282) | 0.060 |
| 3/4 tsp mild curry powder | 1.5 g | Spices, curry powder (02015) | 0.210 |
| 2 tsp bottled | 10 g | Lemon juice from concentrate, canned or bottled (09153) | 0.007 |
| pinch | 0.5 g | Salt, table (02047) | 0.000 |
| pinch | 0.2 g | Spices, pepper, black (02030) | 0.007 |

**Method**

1. Rinse the rice (rinse water discarded, not counted), then cook it in the counted 165 g water until tender and the water is absorbed (fresh, eat hot).
2. Meanwhile bring the broth to a simmer in a small covered pan, add the cod and poach gently 6–8 min, until it flakes and reaches 145 °F on a thermometer. Lift out the fish and keep the broth.
3. Scrub the produce under running water with a clean brush. Dice the onion and soften it in a nonstick pan with 2 Tbsp of the poaching broth, 4 min. Stir in the curry powder for 30 seconds.
4. Add the rice, the drained peas (canning liquid discarded) and the rest of the poaching broth; stir until hot and the broth is absorbed.
5. In a separate clean nonstick pan (no oil), scramble the egg whites until fully set and 160 °F. Fold them into the hot rice, flake in the cod, add the lemon juice, salt and pepper, and fold together.

**Double-check:** canned no-salt peas: canned form of many-part produce; pending your confirmation.

_Largest fat source: Fish, cod, Pacific, raw (may have been previously frozen) (0.45 g per serving). Every listed gram is used and nothing else is added._

## Warm Pearled-Barley Breakfast Porridge with Apple, Cinnamon & Skim Milk

**Meal** · serves 1 (1 large bowl) · **1.08 g fat per serving** (cooked/dry screen; 1.04 g as listed) (limit 3 g) · 0.35 g sat fat · 8 mg cholesterol · 18 g protein · 395 kcal · 10.2 g fiber · 202 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| scant 1/4 cup dry pearled barley | 45 g | Barley, pearled, raw (20005) | 0.522 |
| 1 1/4 cups water (simmered and absorbed) | 300 g | Beverages, water, tap, municipal (14429) | 0.000 |
| 1 small apple | 120 g | Apples, raw, with skin (09003) | 0.204 |
| 1/4 tsp | 0.5 g | Spices, cinnamon, ground (02010) | 0.006 |
| 2 tsp | 8 g | Sugars, brown (19334) | 0.000 |
| 1 cup skim milk | 245 g | Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim) (01085) | 0.196 |
| 3 Tbsp instant nonfat dry milk | 15 g | Milk, dry, nonfat, instant, with added vitamin A and vitamin D (01092) | 0.108 |
| 1/2 tsp | 2 g | Vanilla extract (02050) | 0.001 |

**Method**

1. Rinse the barley (rinse water poured off, not counted). Simmer it in the counted 300 g water, covered, 40–45 min, stirring now and then, until tender and most of the water is absorbed. Cook it fresh; do not hold cooked barley warm.
2. Scrub the produce under running water with a clean brush. Core and dice the apple, skin on. Add it with the cinnamon and brown sugar for the last 10 min.
3. Whisk the dry milk into the skim milk, stir it into the barley, and heat until steaming (165 °F), stirring. Add the vanilla and eat hot.

_Largest fat source: Barley, pearled, raw (0.52 g per serving). Every listed gram is used and nothing else is added._

## Beans on Whole-Wheat Toast with an Egg-White Scramble & Warm Tomato

**Meal** · serves 1 (1 plate) · **2.13 g fat per serving** (limit 3 g) · 0.38 g sat fat · 0 mg cholesterol · 25 g protein · 332 kcal · 11.4 g fiber · 1100 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 3/4 cup vegetarian baked beans (with their sauce) | 200 g | Beans, baked, canned, plain or vegetarian (16006) | 0.740 |
| 1 slice whole-wheat bread | 28 g | Bread, whole-wheat, commercially prepared (18075) | 0.980 |
| 3 large egg whites (pasteurized) | 99 g | Egg, white, raw, fresh (01124) | 0.168 |
| 1 medium tomato | 120 g | Tomatoes, red, ripe, raw, year round average (11529) | 0.240 |
| pinch | 0.2 g | Spices, pepper, black (02030) | 0.007 |
| pinch | 0.3 g | Salt, table (02047) | 0.000 |

**Method**

1. Heat the vegetarian baked beans in a small pan until bubbling all the way through (165 °F).
2. Scrub the produce under running water with a clean brush. Halve the tomato and warm it cut-side down in a nonstick pan (no oil), 3–4 min; lift it onto the plate.
3. In a separate clean nonstick pan (no oil), scramble the egg whites with the pepper and salt until fully set and 160 °F, so raw white never touches the tomato.
4. Toast the bread and spoon the beans over it; serve with the eggs and tomato.

_Largest fat source: Bread, whole-wheat, commercially prepared (0.98 g per serving). Every listed gram is used and nothing else is added._

## Egg-Drop Soup Cup with Creamed Corn

**Snack** · serves 1 (1 large mug (about 1 1/2 cups)) · **0.40 g fat per serving** (limit 1 g) · 0.05 g sat fat · 0 mg cholesterol · 11 g protein · 118 kcal · 0.9 g fiber · 855 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 3/4 cup reduced-sodium chicken broth | 180 g | Soup, chicken broth, less/reduced sodium, ready to serve (06183) | 0.000 |
| 1/2 cup water (part of the soup) | 120 g | Beverages, water, tap, municipal (14429) | 0.000 |
| 1/4 cup canned cream-style corn | 60 g | Corn, sweet, yellow, canned, cream style, regular pack (11174) | 0.252 |
| 2 large egg whites (pasteurized) | 66 g | Egg, white, raw, fresh (01124) | 0.112 |
| 2 tsp | 6 g | Cornstarch (20027) | 0.003 |
| 1 Tbsp cold water | 15 g | Beverages, water, tap, municipal (14429) | 0.000 |
| 1/2 tsp grated (scrubbed and peeled) | 3 g | Ginger root, raw (11216) | 0.022 |
| pinch | 0.3 g | Spices, onion powder (02026) | 0.003 |
| 1/2 tsp tamari | 3 g | Soy sauce made from soy (tamari) (16124) | 0.003 |
| pinch | 0.1 g | Spices, pepper, black (02030) | 0.003 |

**Method**

1. Bring the broth, the 120 g soup water, cream-style corn, grated ginger, onion powder, tamari and pepper to a boil in a small pan (the pepper is cooked in, not sprinkled on afterwards).
2. Stir the cornstarch into the counted 15 g cold water and stir it into the boiling soup; simmer 1 min until lightly thickened.
3. Beat the egg whites with a fork. With the soup at a steady boil, pour them in a thin stream while stirring slowly, then keep it boiling 1 min more, until the ribbons are fully set and the soup reads 160 °F or higher. Eat hot.

_Largest fat source: Corn, sweet, yellow, canned, cream style, regular pack (0.25 g per serving). Every listed gram is used and nothing else is added._

## English-Muffin Mini Pizza (nonfat mozzarella)

**Snack** · serves 1 (1 pizza (half an English muffin)) · **0.69 g fat per serving** (cooked/dry screen; 0.61 g as listed) (limit 1 g) · 0.09 g sat fat · 3 mg cholesterol · 7 g protein · 97 kcal · 1.6 g fiber · 386 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 1/2 plain English muffin (half of a 57 g muffin) | 28.5 g | English muffins, plain, enriched, without calcium propionate(includes sourdough) (18437) | 0.513 |
| 2 Tbsp canned tomato sauce | 30 g | Tomato products, canned, sauce (11549) | 0.090 |
| 2 Tbsp shredded nonfat mozzarella (pasteurized, sealed) | 15 g | Cheese, mozzarella, nonfat (42304) | 0.000 |
| pinch | 0.2 g | Spices, oregano, dried (02027) | 0.009 |
| pinch | 0.2 g | Spices, garlic powder (02020) | 0.001 |

**Method**

1. Heat the oven or toaster oven to 425 °F.
2. Split the English muffin and use one half. Save the other half, sealed, for another day: it is not part of this snack, and eating it too would add about 0.5 g (about 1.2 g in total, over the 1 g snack limit). Toast the half lightly.
3. Spread the tomato sauce on the cut side, sprinkle with the oregano and garlic powder, and top with the mozzarella.
4. Bake 5–7 min, until the cheese is melted and the sauce is bubbling and steaming (165 °F). Eat hot.

_Largest fat source: English muffins, plain, enriched, without calcium propionate(includes sourdough) (0.51 g per serving). Every listed gram is used and nothing else is added._

## Ginger Pollock Fish Balls with Tamari-Lime Dip

**Snack** · serves 2 (half the cooked fish balls by weight (about 4) + half the dip) · **0.33 g fat per serving** (limit 1 g) · 0.09 g sat fat · 28 mg cholesterol · 10 g protein · 80 kcal · 0.3 g fiber · 550 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| about 4 oz Alaska pollock fillet | 120 g | Fish, pollock, Alaska, raw (may have been previously frozen) (15066) | 0.492 |
| 1 large egg white (pasteurized) | 33 g | Egg, white, raw, fresh (01124) | 0.056 |
| 1 Tbsp | 10 g | Cornstarch (20027) | 0.005 |
| 1 tsp grated, divided | 6 g | Ginger root, raw (11216) | 0.045 |
| 1 small clove | 3 g | Garlic, raw (11215) | 0.015 |
| 1 Tbsp very finely minced | 15 g | Onions, raw (11282) | 0.015 |
| pinch | 0.5 g | Salt, table (02047) | 0.000 |
| 1 1/2 tsp tamari | 8 g | Soy sauce made from soy (tamari) (16124) | 0.008 |
| 2 tsp bottled | 10 g | Lime juice, canned or bottled, unsweetened (09161) | 0.023 |
| 1 tsp | 4 g | Sugars, granulated (19335) | 0.000 |
| 2 tsp water for the dip | 10 g | Beverages, water, tap, municipal (14429) | 0.000 |

**Method**

1. Keep the raw fish cold and separate; wash hands, board and tools after handling it.
2. Finely chop the pollock, or pulse it in a food processor, with the egg white, cornstarch, half the ginger, the garlic, onion and salt to a sticky paste. With wet hands, roll it into 8 balls of equal raw weight.
3. Lower the balls into a pot of gently simmering plain water and poach 5–6 min, until they float, are firm and white all the way through, and the center of the thickest ball reads 160 °F on a thermometer (fish mixed with egg white: 160 °F, not 145 °F). Clean the thermometer between tests. Lift them out with a clean slotted spoon onto a clean plate; the poaching water is discarded and not counted.
4. For the dip, using clean tools that have not touched raw fish or egg, simmer the tamari, lime juice, sugar, the rest of the ginger and the counted 10 g water for 1 min. Divide the cooked balls into 2 equal shares by weight (about 4 each) and the dip separately into 2 equal portions.

_Largest fat source: Fish, pollock, Alaska, raw (may have been previously frozen) (0.25 g per serving). Every listed gram is used and nothing else is added._

## Pepper Steak (lean eye of round) with Rice

**Meal** · serves 1 (1 plate) · **2.39 g fat per serving** (cooked/dry screen; 2.30 g as listed) (limit 3 g) · 0.78 g sat fat · 33 mg cholesterol · 21 g protein · 334 kcal · 3.6 g fiber · 722 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| about 2 oz eye of round, all visible fat trimmed | 55 g | Beef, round, eye of round roast, boneless, separable lean only, trimmed to 0" fat, all grades, raw (23360) | 1.672 |
| 1/4 cup dry long-grain rice | 50 g | Rice, white, long-grain, regular, raw, enriched (20044) | 0.330 |
| 2/3 cup water (150 g for the rice, 15 g for the cornstarch) | 165 g | Beverages, water, tap, municipal (14429) | 0.000 |
| 1 small green bell pepper | 90 g | Peppers, sweet, green, raw (11333) | 0.153 |
| 1/2 small onion | 60 g | Onions, raw (11282) | 0.060 |
| 1 tsp grated | 5 g | Ginger root, raw (11216) | 0.037 |
| 1 clove | 5 g | Garlic, raw (11215) | 0.025 |
| scant 1/2 cup reduced-sodium chicken broth | 100 g | Soup, chicken broth, less/reduced sodium, ready to serve (06183) | 0.000 |
| 1 1/2 tsp tamari | 8 g | Soy sauce made from soy (tamari) (16124) | 0.008 |
| 1 1/2 tsp | 5 g | Cornstarch (20027) | 0.003 |
| 1/8 tsp | 0.3 g | Spices, pepper, black (02030) | 0.010 |

**Method**

1. Heat the oven to 400 °F and line a small pan with parchment (no oil or spray). Cook the rice in the counted 150 g water until tender and absorbed (fresh, eat hot).
2. Scrub the produce under running water with a clean brush. Peel and slice the onion, slice the green pepper, and peel and grate the ginger and garlic. Set them aside before touching the raw meat.
3. Keep the raw meat cold and on its own board. Trim every bit of visible fat from the beef and weigh 55 g as one compact block about 1½ inches across (thick enough to probe; don't cut it into strips raw). Lay it on the lined pan, then wash hands, board, knife and the thermometer probe with hot soapy water.
4. Roast the beef about 15–20 min, until a thermometer in the center of the block reads 145 °F (A126/D85). Let it rest 3 min, then slice it thinly with a clean knife on a clean board.
5. Meanwhile simmer the pepper, onion, ginger and garlic in the broth in a nonstick pan, covered, 5 min.
6. Stir the cornstarch into the counted 15 g cold water with the tamari and pepper, stir it into the vegetables, and bring back to a boil until glossy. Add the sliced cooked beef, toss to warm through, and serve over the rice.

_Largest fat source: Beef, round, eye of round roast, boneless, separable lean only, trimmed to 0" fat, all grades, raw (1.67 g per serving). Every listed gram is used and nothing else is added._

## Pork Tenderloin 'Al Pastor' Rice Bowl with Roasted Pineapple & Salsa

**Meal** · serves 1 (1 bowl) · **2.35 g fat per serving** (cooked/dry screen; 2.26 g as listed) (limit 3 g) · 0.64 g sat fat · 46 mg cholesterol · 20 g protein · 346 kcal · 3.6 g fiber · 512 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| about 2 1/2 oz pork tenderloin, trimmed | 70 g | Pork, fresh, loin, tenderloin, separable lean only, raw (10060) | 1.519 |
| 1/4 cup dry long-grain rice | 50 g | Rice, white, long-grain, regular, raw, enriched (20044) | 0.330 |
| 2/3 cup water for the rice | 150 g | Beverages, water, tap, municipal (14429) | 0.000 |
| 1/2 cup canned pineapple chunks, drained | 80 g | Pineapple, canned, juice pack, drained (09354) | 0.088 |
| 1/3 small onion | 40 g | Onions, raw (11282) | 0.040 |
| 1/4 tsp | 0.8 g | Spices, chili powder (02009) | 0.114 |
| pinch ground cumin | 0.2 g | Spices, cumin seed (02014) | 0.045 |
| pinch | 0.2 g | Spices, oregano, dried (02027) | 0.009 |
| 1 small clove, grated | 4 g | Garlic, raw (11215) | 0.020 |
| pinch | 0.4 g | Salt, table (02047) | 0.000 |
| 2 1/2 Tbsp jarred salsa | 40 g | Sauce, salsa, ready-to-serve (06164) | 0.068 |
| 2 tsp bottled | 10 g | Lime juice, canned or bottled, unsweetened (09161) | 0.023 |

**Method**

1. Heat the oven to 425 °F and line two small pans with parchment (no oil or spray). Cook the rice in the counted 150 g water (fresh, eat hot).
2. Scrub the produce under running water with a clean brush. Peel and slice the onion, and peel and grate the garlic. Drain the pineapple (juice discarded, not counted). Set the onion and pineapple on the second pan before touching the raw meat.
3. Keep the raw meat cold and on its own board. Trim the pork of visible fat and silver skin, weigh 70 g as one piece, and rub it with the chili powder, cumin, oregano, garlic and salt. Lay it on the first pan, then wash hands, board, knife and the thermometer probe with hot soapy water.
4. Roast both pans, keeping them apart: the pork 14–18 min, until a thermometer in the center reads 145 °F, and the pineapple and onion 12–15 min, until browned at the edges. Rest the pork 3 min, then slice it with a clean knife on a clean board.
5. Fill the bowl with the rice, sliced pork, pineapple and onion, then add the jarred salsa and the lime juice.

_Largest fat source: Pork, fresh, loin, tenderloin, separable lean only, raw (1.52 g per serving). Every listed gram is used and nothing else is added._

## Chicken Souvlaki Pita Half with Tzatziki & Tomato-Cucumber Salad

**Meal** · serves 1 (1 filled pita half + salad) · **2.57 g fat per serving** (limit 3 g) · 0.51 g sat fat · 46 mg cholesterol · 23 g protein · 220 kcal · 3.6 g fiber · 377 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| about 2 oz boneless skinless chicken breast | 60 g | Chicken, broiler or fryers, breast, skinless, boneless, meat only, raw (05062) | 1.572 |
| 1/2 large whole-wheat pita | 32 g | Bread, pita, whole-wheat (18042) | 0.547 |
| 3 Tbsp nonfat Greek yogurt | 50 g | Yogurt, Greek, plain, nonfat (01256) | 0.195 |
| 1/3 cucumber (30 g grated for the tzatziki, 50 g diced) | 80 g | Cucumber, with peel, raw (11205) | 0.088 |
| 1/2 small tomato | 60 g | Tomatoes, red, ripe, raw, year round average (11529) | 0.120 |
| 1 Tbsp finely diced | 15 g | Onions, raw (11282) | 0.015 |
| 2 tsp bottled, divided | 10 g | Lemon juice from concentrate, canned or bottled (09153) | 0.007 |
| 1/2 small clove | 2 g | Garlic, raw (11215) | 0.010 |
| 1/4 tsp | 0.3 g | Spices, oregano, dried (02027) | 0.013 |
| pinch | 0.4 g | Salt, table (02047) | 0.000 |
| pinch | 0.1 g | Spices, pepper, black (02030) | 0.003 |

**Method**

1. Heat the oven to 425 °F and line a pan with parchment (no oil or spray).
2. Scrub the produce under running water with a clean brush. Peel the garlic and onion. For the tzatziki, weigh 30 g of the cucumber (peel on), grate and squeeze it. Simmer the grated garlic with half the lemon juice for 1 min, let it cool, and stir it and ALL of the squeezed cucumber pulp into the yogurt (D85: the garlic is heated, not raw). Refrigerate it. Dice the remaining cucumber, the tomato and the onion for the salad, and refrigerate.
3. Keep the raw meat cold and on its own board. Toss the chicken, as one piece at least 1 inch thick, with the rest of the lemon juice, the oregano, salt and pepper, and lay it on the pan. Then wash hands, board, knife and the thermometer probe with hot soapy water.
4. Bake 18–22 min, until a thermometer in the thickest part reads 165 °F (D85: one thick piece can be probed; small cubes can't be). Slice it with a clean knife on a clean board.
5. Warm the pita half, fill it with the chicken and tzatziki, and serve the salad alongside. Assemble just before eating.

_Largest fat source: Chicken, broiler or fryers, breast, skinless, boneless, meat only, raw (1.57 g per serving). Every listed gram is used and nothing else is added._

## Mini Turkey Meatloaves with Ketchup Glaze, Mashed Potatoes & Green Beans

**Meal** · serves 2 (half the cooked meatloaf by weight (about 2 loaves) + half the mash by weight + half the green beans by weight) · **2.33 g fat per serving** (limit 3 g) · 0.60 g sat fat · 48 mg cholesterol · 30 g protein · 355 kcal · 5.5 g fiber · 712 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 6 oz fat-free ground turkey (breast) | 170 g | Ground turkey, fat free, raw (05662) | 3.315 |
| 1 large egg white (pasteurized) | 33 g | Egg, white, raw, fresh (01124) | 0.056 |
| 1/2 cup corn flakes, crushed | 15 g | Cereals ready-to-eat, KELLOGG, KELLOGG'S Corn Flakes (08020) | 0.060 |
| 1/2 small onion | 60 g | Onions, raw (11282) | 0.060 |
| 1 small carrot | 40 g | Carrots, raw (11124) | 0.096 |
| 2 Tbsp ketchup | 30 g | Catsup (11935) | 0.030 |
| 1/4 tsp | 0.5 g | Spices, garlic powder (02020) | 0.004 |
| pinch | 0.2 g | Spices, pepper, black (02030) | 0.007 |
| scant 1/4 tsp, divided | 1 g | Salt, table (02047) | 0.000 |
| 2 medium russet potatoes | 400 g | Potatoes, russet, flesh and skin, raw (11353) | 0.320 |
| 1/3 cup skim milk | 80 g | Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim) (01085) | 0.064 |
| 1 cup canned green beans, drained ⚠️ | 160 g | Beans, snap, green, canned, regular pack, drained solids (11056) | 0.656 |

**Method**

1. Heat the oven to 375 °F and line a pan with parchment (no oil or spray).
2. Scrub the produce under running water with a clean brush. Peel and finely chop the onion, peel and grate the carrot, and set them aside. Cube the potatoes, skin on (weighed raw with skin, matching the USDA item), and keep them apart from the raw meat (A126: all produce is prepared before the raw turkey comes out).
3. Keep the raw meat cold and on its own board, with its own bowl and tools. Mix the fat-free ground turkey with the egg white, crushed corn flakes, onion, carrot, garlic powder, pepper and half the salt. Weigh the mixture and shape it into 4 loaves of equal weight, then brush the tops with the ketchup. Then wash hands, board, knife and the thermometer probe with hot soapy water, and wash the bowl and tools too.
4. Bake 25–30 min, until a thermometer in the center of the thickest loaf reads 165 °F. Turkey mixed with egg white follows the poultry temperature, 165 °F, not the egg 160 °F (D85). Lift the loaves with a clean spatula.
5. Meanwhile boil the potatoes in a separate pot of plain water until tender. Drain (water discarded) and mash with the skim milk and the rest of the salt.
6. Heat the drained canned green beans (canning liquid discarded) until steaming.
7. Weigh the 4 cooked loaves together and give each person half of that weight (about 2 loaves; cut a slice from one if needed). Divide the mash and the green beans separately, each into 2 equal portions by weight (A128). **How to portion (A82):** this makes 2 servings, and the fat figures are per serving. Divide the finished dish evenly: weigh it and serve 1/2 of the weight, splitting sauces, toppings and liquid evenly too. If the serving lists separate items (toast, bread, fruit, jam), divide each one by 2 on its own rather than weighing them together (A102). Cup and count amounts are approximate. Eating two portions doubles the fat.

**Double-check:** canned green beans: canned form of many-part produce; pending your confirmation.

_Largest fat source: Ground turkey, fat free, raw (1.66 g per serving). Every listed gram is used and nothing else is added._

## Yellowfin Tuna Steak with Pineapple-Ginger Glaze, Rice & Roasted Zucchini

**Meal** · serves 1 (1 plate) · **1.76 g fat per serving** (cooked/dry screen; 1.66 g as listed) (limit 3 g) · 0.49 g sat fat · 55 mg cholesterol · 41 g protein · 440 kcal · 3.0 g fiber · 422 mg sodium

| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |
|---|---:|---|---:|
| 5 oz yellowfin tuna steak | 140 g | Fish, tuna, fresh, yellowfin, raw (15127) | 0.686 |
| generous 1/4 cup dry long-grain rice | 55 g | Rice, white, long-grain, regular, raw, enriched (20044) | 0.363 |
| 3/4 cup water (165 g for the rice, 10 g for the cornstarch) | 175 g | Beverages, water, tap, municipal (14429) | 0.000 |
| 1 small zucchini | 150 g | Squash, summer, zucchini, includes skin, raw (11477) | 0.480 |
| 1/4 cup crushed canned pineapple with its juice | 60 g | Pineapple, canned, juice pack, solids and liquids (09268) | 0.048 |
| 1 tsp grated | 5 g | Ginger root, raw (11216) | 0.037 |
| 1 small clove | 3 g | Garlic, raw (11215) | 0.015 |
| 1 tsp tamari | 6 g | Soy sauce made from soy (tamari) (16124) | 0.006 |
| 1 tsp | 3 g | Cornstarch (20027) | 0.002 |
| 2 tsp bottled | 10 g | Lime juice, canned or bottled, unsweetened (09161) | 0.023 |

**Method**

1. Heat the oven to 425 °F and line two pans with parchment (no oil or spray). Cook the rice in the counted 165 g water (fresh, eat hot).
2. Scrub the produce under running water with a clean brush. Cut the zucchini into half-moons, and peel and grate the ginger and garlic. Roast the zucchini on one pan 15 min.
3. Keep the raw fish cold and on its own board. Lay the tuna on the second pan, then wash hands, board, knife and the thermometer probe with hot soapy water. Bake 10–14 min, until opaque all the way through and 145 °F in the center (cooked through, never rare or seared-pink).
4. Meanwhile simmer the pineapple with its juice (all 60 g used), the ginger, garlic and tamari 3 min. Stir the cornstarch into the counted 10 g cold water, stir it in, and boil until glossy.
5. Lift the tuna with a clean spatula, spoon the glaze over it, add the bottled lime juice, and serve with the rice and zucchini.

_Largest fat source: Fish, tuna, fresh, yellowfin, raw (0.69 g per serving). Every listed gram is used and nothing else is added._
