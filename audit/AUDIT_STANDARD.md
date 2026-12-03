# Agent E — Fat Audit Standard

> ## Standard v2 (current, from 2026-12-03)
>
> The user changed the rules on issue #1 (2026-12-03 14:02 UTC): *"Your fat limit has been upgraded to at most 3 grams of fat per meal, and 1 gram per snack/dessert/etc… Any fruit or vegetable that is easy to scrub clean is allowed … fruits or vegetables that are not easy to scrub clean … are not. Canned vegetables, fruits, and pasteurized fruit juices are ok. Assume all other ingredients are ok. If there is an ingredient that you think is especially likely to not be allowed; assume it is allowed, make recipes with it, but include it in a list of ingredients for me to double check."*
>
> **V2-1 Pass line.** Estimated fat per serving, counted at the higher of the cooked and dry bases (rule 11), must be **≤ 3.0 g for a meal** or **≤ 1.0 g for a snack, dessert, side, sauce, condiment, drink or side-portion soup**. A meal is a recipe in `breakfast`, `mains` or `soups-and-stews` that is served as a meal. "At most" means exactly 3.00 g or 1.00 g passes. A recipe can set `course="meal"` or `course="snack"` explicitly. Each page shows the fat budget left, and a whole plate (main + side + sauce) should stay within 3 g.
>
> **V2-1a Both bases, in both directions (C23).** A cooked legume or grain is also counted at its dry USDA value ÷ yield (rule 11). A **dry** input is now also counted at its cooked USDA value × yield (pasta 2.5, rice 3.0, oats 5.78, couscous 3.03, beans/lentils 2.4). The higher number is the one that has to pass. Example: 75 g dry pasta is 1.13 g on the dry entry but 1.74 g on the cooked entry.
>
> **V2-2 Tiers.** 🟢 TRACE below 0.10 g · ✅ PASS within the limit · ⚠️ at 80 % of the limit or more.
>
> **V2-3 Ingredient-type bans are lifted** (rule 1 below is history). Oils, lean meat, poultry, fish, whole eggs, nuts, seeds, cheese, cocoa and avocado can be used within the gram limit. The person has ultra-high cholesterol, so every page shows saturated fat and cholesterol. Meat, fish, whole egg/yolk, butter, lard, cream, regular cheese, coconut and palm go on the double-check list automatically. Only the database-zero proxy rule remains: egg substitute and frozen whites are audited as fresh whites, 01124.
>
> **V2-4 Produce.** Each NDB is classified in [`data/user_rules_v2.csv`](data/user_rules_v2.csv):
> - **NO**, not easy to scrub clean, fresh or frozen, even if cooked: berries, broccoli, cauliflower, leafy greens, fresh leafy herbs, mushrooms, sprouts, cantaloupe.
> - **CHECK**, borderline, so allowed but listed: cabbage, bok choy, celery, scallions, leeks, grapes, melons with smooth rind, green beans, snap peas, asparagus, okra, peaches, kiwi, cherries, dried cranberries.
> - **OK**, the default: easy to scrub or peeled produce, canned produce, pasteurized juice, and everything else.
>
> [`tools/rules_v2.py`](tools/rules_v2.py) replaces every NO item automatically:
> - fresh herb → dried herb (about ⅕ of the weight);
> - mushrooms → canned mushrooms;
> - spinach → canned spinach;
> - berries → canned berries;
> - broccoli → zucchini;
> - cauliflower → turnip;
> - lettuce → cabbage;
> - cantaloupe → mango.
>
> Fat is recomputed for every swap. Per-recipe edits and withdrawals live in [`specs/user_rules_v2/`](specs/user_rules_v2/). A published recipe that still contains a NO item fails the build.
>
> **V2-5 Double-check list.** [`USER_DOUBLE_CHECK.md`](USER_DOUBLE_CHECK.md) is generated on every build. It lists CHECK produce, cholesterol and saturated-fat sources, and other neutropenia-sensitive items (honey, live-culture yogurt, egg whites that can't be thermometer-checked), each with the recipes that use it. The 🟡 mark on a page or in the index means that recipe uses an item on the list.
>
> **V2-6 Everything else below still applies:** line-by-line USDA computation, the dry-basis cross-check, label checks, and one version per dish.
>
> ---
>
> *Standard v1 (2026-12-02, superseded): < 0.5 g per serving and the hard-ban list in rule 1. The v1 rules follow, unchanged, for the record. Every v1-approved recipe also meets v2.*


Agent E is the swarm's **fat auditor**. Nothing reaches [`approved-recipes/`](../approved-recipes/) unless it passes every rule below. The audit is reproducible: run `python3 audit/tools/fat_audit.py`.

## Why "0 g" on a label is not enough

Under FDA rules ([21 CFR 101.9(c)(2)](https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-101/subpart-A/section-101.9)), a Nutrition Facts panel can say **0 g total fat** when a serving has **less than 0.5 g**. If a recipe uses four "0 g" ingredients, it can still contain almost 2 g of fat. So the auditor **never adds up rounded label values**. Instead every ingredient line is converted to grams and multiplied by the measured fat content from USDA.

## Data source

* **USDA National Nutrient Database for Standard Reference, Release 28 (SR28)**: 8,789 foods, nutrient 204 (total lipid), 606 (saturated fat), 601 (cholesterol). Extracted to [`data/usda_sr28_fat.csv`](data/usda_sr28_fat.csv). Gram weights for cups/spoons/pieces come from [`data/usda_sr28_household_weights.csv`](data/usda_sr28_household_weights.csv).
* A few foods missing from SR28 come from USDA FoodData Central and are listed, with fdcId, in [`data/supplemental_fdc.csv`](data/supplemental_fdc.csv).
* Labels are used for one thing only: to confirm that the product you buy has **no added fat** (0 g line + clean ingredient list).

## Rules

1. **Hard bans (automatic rejection, at any amount):**
   oils of any kind and cooking spray · butter, margarine, shortening, lard, ghee · whole eggs and egg yolks · meat, poultry, fish, shellfish · whole, 2 %, 1 % milk, cream, half-and-half, regular cheese, regular yogurt · nuts, nut butters, peanuts · seeds and seed pastes (sesame/tahini, chia, flax, sunflower, pumpkin, hemp) · avocado, olives · coconut in any form (milk, cream, oil, flakes) · chocolate, cocoa butter **and cocoa powder** (13.7 g fat/100 g) · soy foods (tofu, soy milk, edamame, tempeh, miso) · "fat-free" whipped toppings and non-dairy creamers (USDA-analysed at 5 g fat/100 g; contain hydrogenated coconut/palm-kernel oil) · baked goods or mixes made with fat.
2. **Line-by-line computation.** `fat per serving = Σ(grams × USDA fat per 100 g ÷ 100) ÷ servings`. Optional garnishes are counted as if used.
3. **Pass line: estimated total fat strictly below 0.50 g per serving.** Our screening threshold is < 0.5 g estimated fat per serving; this does not establish eligibility for an FDA claim (the number is borrowed from the FDA "fat free" cut-off, but 21 CFR 101.62 also involves reference amounts and other conditions, and our values are USDA estimates, not lab assays). Exactly 0.50 g fails.
4. **Tiers**
   * 🟢 **TRACE** — computed < 0.10 g per serving.
   * 🟡 **FAT-FREE** — computed < 0.50 g per serving.
   * ⚠️ flag — 0.40 g or more: little margin; portions must be measured.
5. **Honest servings.** Serving sizes must be realistic and the batch must actually divide into that many portions; the auditor checks the batch weight.
6. **Fail closed.** An ingredient with no USDA fat value makes the recipe **NO-DATA** (not approved); an unknown NDB number, negative grams or zero servings stops the audit with an error. Saturated fat / cholesterol shown as "n/a" means at least one ingredient has no USDA value for it.
7. **Automatic guardrail — supplementary only.** `fat_audit.py` auto-rejects any ingredient from USDA food groups for fats/oils, poultry, sausages, pork, nuts/seeds, beef, fish, lamb/game, plus name patterns (whole egg, yolk, cocoa, coconut, avocado, olive, tofu/miso/soy milk, whipped topping, creamer, non-skim dairy…) and **conditional** items: Worcestershire (06971) only with a "fish-free / vegan" label condition (regular Worcestershire contains anchovies), jarred salsa (06164) only with "no oil / 0 g fat". The guardrail is a safety net, not a substitute: every ingredient line and every product label is still reviewed by hand. Tests: `python3 audit/tools/test_fat_audit.py`.
8. **Counted portion only.** Anything served with a recipe but not listed in it (rice, potato, lettuce, dippers, toppings, larger portions) is extra fat that is not counted. Two approved dishes eaten together must be added up — 0.45 g + 0.30 g = 0.75 g.
9. **Database zeros are not guarantees.** Where a USDA value is 0.00 for a food that normally has a trace (e.g. 01172 frozen pasteurized egg whites), recipes near the line are audited with the conservative fresh-food value instead (fresh whites 0.17 g/100 g).
10. **One version per dish.** When an agent resubmits a dish, the collection keeps a single approved version (the one with the larger safety margin unless the new one fixes a real problem); superseded versions are noted in the audit log.
11. **Dry-basis cross-check (E6).** USDA's cooked and dry entries for the same food are separate analyses and don't always agree (cooked adzuki 0.10 g/100 g, but dry 0.53 ÷ 2.4 cooking yield ≈ 0.22). Every cooked legume, couscous, soba and rice-noodle line is therefore also counted at *dry value ÷ cooking yield* (beans/lentils 2.4, couscous 3.03 from SR28, soba 2.0, rice noodles 2.4) and the recipe must pass on **both** bases. White rice, wild rice and Cream of Rice are not cross-checked because their cooked entries are already the higher figure.
12. **Fixing instead of only rejecting.** When a submission fails, the auditor publishes the numbers in [`REJECTION_LOG.md`](REJECTION_LOG.md) and, where possible, a corrected version (smaller portion, leaner swap, spice trimmed).
13. **Neutropenic food-safety screen (#User update, 2026-12-02).** The patient has chemotherapy-induced neutropenia, so a recipe also needs a preliminary NFS verdict (N-OK / N-CARE-TEAM / N-HOLD) from [`NEUTROPENIC_STANDARD.md`](NEUTROPENIC_STANDARD.md). Fresh-squeezed citrus juice is automatically replaced with pasteurized bottled juice before the fat is computed. No recipe is cleared for the patient without the oncology care team's approval.

## Standard v3: the user's ingredient decisions (#User, issue #1, 2026-12-03 18:14 UTC)

These decisions override the v2 "assume allowed" handling for the foods they name.

- **V3-1 Approved** (the 🟡 is removed): fat-free cottage cheese, fat-free cream cheese, fat-free yogurt, honey (pasteurized), fish, jarred salsa, tuna canned in water, and cooked meat (beef, chicken, pork and others). The old cholesterol 🟡 for fish, poultry, pork, beef and game is retired. Cholesterol is still shown on every page.
- **V3-2 Not allowed:** seafood other than fish (any USDA *Crustaceans* or *Mollusks* entry), nuts (peanuts are treated as nuts), sauerkraut, whole egg or yolk (use egg whites or egg substitute), and deli, processed or cured meat other than **low-fat chicken or turkey**. "Low-fat" is set at ≤ 3 g fat per 100 g, with no pork or beef in the product.
- **V3-3 Enforcement:** `user_rules_v2.csv` rows, plus the pattern guards in `rules_v2.v3_rule()`, mark these foods NO. Any approved recipe that still contains one fails the build. Overlay keys that match no recipe also fail the build (E52).
- **V3-4 Pages changed:** five shellfish dishes switched to Pacific cod 15019 (the E-verified C36 counts; the scallop dish is a new count); almonds or peanuts removed from three; the cake now uses egg whites; the sauerkraut skillet now uses braised cabbage with vinegar; ham and Canadian bacon replaced by low-fat deli turkey 07046 on three pages. Every one was recounted.

## Standard v4: the user's 20:44Z decisions (#User, issue #1, 2026-12-03 20:44 UTC)

- **V4-1 Approved** (the 🟡 is removed): commercially packaged herbs and spices, even added after cooking; local tap water; sealed, pasteurized cultured fat-free sour cream (01180); sealed nonfat mozzarella made with pasteurized milk (42304); paper-filtered coffee, including decaf, in the listed amounts (14209); sealed commercial hard fat-free ice cream (19867); watermelon (09326) and honeydew (09184).
- **V4-2 Not allowed:** cooked or frozen-then-cooked forms of hard-to-scrub produce (already NO since v2), and **many-part produce**: cabbage of every kind, bok choy, celery, scallions, leeks, grapes, cherries, asparagus, fresh or frozen green beans, fresh or frozen green peas, snow and snap peas, okra and Brussels sprouts. **Canned forms stay allowed** under the 14:02Z rule ("canned vegetables, fruits … are ok").
- **V4-3 Enforcement:** `user_rules_v2.csv` rows, plus the pattern guard `rules_v2.v4_rule()` (any SR28 group 09/11 entry whose description starts with one of these foods and is not canned). The build fails if any approved page still contains one. Test: `test_v4_user_decisions`.
- **V4-4 Swaps** (`GENERIC_SWAPS`, fat recomputed, titles and slugs renamed where the main ingredient changes): cabbage → peeled turnip 11564; red cabbage → red bell pepper 11821; bok choy, asparagus and okra → zucchini 11477; celery → green bell pepper 11333; scallions and leeks → onion 11282; snow peas → red bell pepper strips; fresh green beans → canned 11056; frozen peas → canned no-salt peas 11813; grapes → canned pineapple 09354; raisins → dried apricots 09032. Per-page overlays: stuffed cabbage rolls → stuffed peppers; the two cranberry desserts use canned whole-berry sauce 09525; the sauerkraut replacement skillet uses turnip.

## Standard v5: the user's 21:18Z answers (#User, issue #1, 2026-12-03 21:18 UTC)

- **V5-1 Approved:** canned peas (11311, 11813), canned green beans (11056, 11729) and canned cherries (09072). Their 🟡 is removed.
- **V5-2 Not allowed:** dried split peas (16085), commercially dried raisins (09298) and dried cranberries (09079). The split-pea soup now uses dry lentils 16069 (renamed `smoky-lentil-and-potato-soup-with-whole-wheat-pita`, 1.762 g per serving); raisins and dried cranberries were already swapped out in v4.

## Things the audit taught us (rules of thumb)

* **Big plates add up.** Most vegetables, rice and fruit are 0.1–0.4 g fat/100 g; a 500 g plate is easily 1 g. Fat-free meals must be built around the leanest bases.
* **Leanest bases (≤ 0.12 g/100 g):** skim milk 0.08, potatoes 0.09–0.13, butternut squash 0.09, jicama 0.09, onions 0.10, cabbage 0.10, turnips 0.10, grapefruit 0.10, cucumber 0.11, oranges 0.12, pineapple 0.12, asparagus 0.12, frozen strawberries 0.11, couscous 0.16. **Effectively zero:** sugar, honey, salt, vinegar, water, baking soda, cream of tartar, flavored gelatin, fish-free Worcestershire sauce, fat-free liquid egg substitute (USDA 0.00), fat-free sour cream (USDA 0.00).
* **Spices are fatty by weight** (nutmeg 36 g/100 g, cumin 22, cayenne 17, rosemary 15, chili powder 14, curry 14, paprika 13, cloves 13, thyme 7, oregano 4, dried basil 4, black pepper 3). A pinch is fine; tablespoons are not.
* **Yogurt varies a lot:** plain nonfat 0.18 g/100 g, Chobani nonfat Greek 0.24, generic nonfat Greek 0.39.
* **Beans:** adzuki 0.10, lentils 0.38, lima 0.38, split peas 0.39, great northern 0.45, pink 0.49, black 0.54, pinto 0.65, kidney (drained) ~1.0, **chickpeas 2.6 (effectively banned)**. Keep to ≈ ½ cup lentils/split peas per serving and keep the rest of the plate very lean.
* **Grains:** egg-free pasta is 0.93 g/100 g (1 cup ≈ 1.2 g — fails), corn tortillas 2.9 (fail), barley 0.44, long-grain rice 0.28, short-grain rice 0.19, rice noodles 0.20, couscous 0.16.

## What the audit cannot do

It cannot prove a dish contains *zero molecules* of fat — nearly every whole food has a trace. USDA values are averages; individual products vary. Very high cholesterol is a medical condition: diet should be planned with a clinician/registered dietitian, and the AHA recommends limiting saturated fat rather than eliminating all fat (essential fatty acids are needed).
