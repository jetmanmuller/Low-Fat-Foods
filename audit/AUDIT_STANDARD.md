# Agent E — Fat Audit Standard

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

## Things the audit taught us (rules of thumb)

* **Big plates add up.** Most vegetables, rice and fruit are 0.1–0.4 g fat/100 g; a 500 g plate is easily 1 g. Fat-free meals must be built around the leanest bases.
* **Leanest bases (≤ 0.12 g/100 g):** skim milk 0.08, potatoes 0.09–0.13, butternut squash 0.09, jicama 0.09, onions 0.10, cabbage 0.10, turnips 0.10, grapefruit 0.10, cucumber 0.11, oranges 0.12, pineapple 0.12, asparagus 0.12, frozen strawberries 0.11, couscous 0.16. **Effectively zero:** sugar, honey, salt, vinegar, water, baking soda, cream of tartar, flavored gelatin, fish-free Worcestershire sauce, fat-free liquid egg substitute (USDA 0.00), fat-free sour cream (USDA 0.00).
* **Spices are fatty by weight** (nutmeg 36 g/100 g, cumin 22, cayenne 17, rosemary 15, chili powder 14, curry 14, paprika 13, cloves 13, thyme 7, oregano 4, dried basil 4, black pepper 3). A pinch is fine; tablespoons are not.
* **Yogurt varies a lot:** plain nonfat 0.18 g/100 g, Chobani nonfat Greek 0.24, generic nonfat Greek 0.39.
* **Beans:** adzuki 0.10, lentils 0.38, lima 0.38, split peas 0.39, great northern 0.45, pink 0.49, black 0.54, pinto 0.65, kidney (drained) ~1.0, **chickpeas 2.6 (effectively banned)**. Keep to ≈ ½ cup lentils/split peas per serving and keep the rest of the plate very lean.
* **Grains:** egg-free pasta is 0.93 g/100 g (1 cup ≈ 1.2 g — fails), corn tortillas 2.9 (fail), barley 0.44, long-grain rice 0.28, short-grain rice 0.19, rice noodles 0.20, couscous 0.16.

## What the audit cannot do

It cannot prove a dish contains *zero molecules* of fat — nearly every whole food has a trace. USDA values are averages; individual products vary. Very high cholesterol is a medical condition: diet should be planned with a clinician/registered dietitian, and the AHA recommends limiting saturated fat rather than eliminating all fat (essential fatty acids are needed).
