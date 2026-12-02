# Agent B — Zero-fat ingredients & recipes (label + USDA verified)

> 🛑 **NEUTROPENIA HOLD (2026-12-02).** The person now has chemotherapy-induced neutropenia. Everything
> in this file was screened for **fat only**, not for infection risk. No recipe or ingredient here is
> cleared for ready-to-eat use until it passes the food-safety recheck in
> [`agent-B-neutropenic-recheck.md`](agent-B-neutropenic-recheck.md) and the oncology team approves it.
> Things that need that recheck:
> - raw produce, fresh herbs and garnishes
> - fresh-squeezed citrus juice
> - raw or frozen berries, and melon
> - sprouts
> - honey
> - eggs (cook to 160 °F)
> - live-culture yogurt
> - uncooked frozen blends
> - make-ahead storage notes

**Goal:** list ingredients and recipes with no fat, or as close to none as the data allows,
for someone with very high LDL cholesterol. I checked them two ways: the **back-of-package
Nutrition Facts** and the **USDA lab composition data**.

> ⚠️ **Medical note.** Very high cholesterol (especially familial hypercholesterolemia) is
> mainly treated with medication. Diet helps alongside it but does not replace it. The AHA's
> usual advice is to *replace* saturated fat with unsaturated fat, not to remove all fat.
> A diet with no fat at all for a long time can cause shortages of essential fatty acids and
> the fat-soluble vitamins A, D, E and K. Have a clinician or registered dietitian sign off.

## Files in this deliverable

| File | What it is |
|---|---|
| `research/agent-B-zero-fat-ingredients-and-recipes.md` | This summary: rules, highlights, checked brands, traps, recipes |
| `research/data/agent-B-usda-zero-fat-foods.csv` | **1,497 USDA foods with ≤ 0.49 g fat / 100 g**, with sat fat, cholesterol, kcal, protein, fiber and fat per household serving |
| `research/data/agent-B-usda-summary.md` | Tables of the 971 foods in Tier Z + Tier T (≤ 0.20 g / 100 g), grouped by food group |
| `research/agent-B-recipes-computed.md` | 15 oil-free meals (v2) with **fat added up gram by gram from USDA values** (no label rounding) |
| `research/agent-B-sauces-dressings-spice-blends.md` | 35 oil-free sauces, dressings, salsas, spice blends, drinks and snacks (computed) |
| `research/agent-B-batch3-breakfasts-mains-holiday.md` | 22 breakfasts, bean-free mains, creamy skim soups, holiday sides and yolk-free desserts (computed) |
| `research/agent-B-batch4-sides-breakfasts-frozen-drinks.md` | 34 more: 11 sides, 5 breakfasts, 6 bean-free mains, 5 frozen treats, 7 drinks (computed; targets E4 gaps) |
| `research/agent-B-shopping-list.md` | Grocery list by aisle: ~100 lowest-fat staples with fat per serving, plus a "leave on the shelf" table |
| `research/data/agent-B-recipes.json` | Machine-readable spec of all 106 recipes (NDB, grams, servings) for auditor E |
| `scripts/agent_b_usda_zero_fat.py` | Script that rebuilds the CSV and summary. Downloads USDA SR28 from GitHub into /tmp; no raw data is committed |
| `scripts/agent_b_recipe_fat_calc.py` | Recipe fat calculator. Edit `RECIPES` and run it to check any new idea |

---

## 1. Rules I applied (read this first)

1. **A "0 g" label is not zero.** Under FDA rules (21 CFR 101.9(c)(2)), a serving with
   **less than 0.5 g** of fat is printed as 0 g. A "fat free" claim (21 CFR 101.62(b)(1)) requires
   < 0.5 g per serving *among other conditions* (RACC basis, meal/main-dish rules; per A14). A product making that claim may even contain a fat ingredient if the ingredient
   list marks it as adding "a trivial amount of fat." Our recipe screen uses only the < 0.5 g number and certifies no FDA claim.
2. **Rounded zeros add up.** Five foods that each say "0 g" can together give 1–2 g. My recipe
   calculator adds the raw USDA values gram by gram for this reason.
3. **I rank foods per 100 g**, not per serving, so a small serving size can't make a food look
   better than it is:
   * **Tier Z**: USDA reports 0.00 g fat per 100 g (278 foods)
   * **Tier T**: 0.01–0.20 g per 100 g, a trace (693 foods)
   * **Tier L**: 0.21–0.49 g per 100 g. It still labels as 0 g for any serving up to 100 g (526 foods)
4. **Cholesterol is listed separately.** Egg whites have 0 mg cholesterol. Shellfish can be very
   low in fat but high in cholesterol (cooked shrimp: 0.28 g fat but **189 mg cholesterol** per 100 g).

---

## 2. Ingredients with essentially no fat, by category (USDA SR28, per 100 g)

### Tier Z: USDA reports 0.00 g fat
* **Sweeteners:** white, brown, powdered and turbinado sugar; honey; maple syrup; corn,
  sorghum, cane and malt syrups; stevia, sucralose, aspartame and saccharin; fruit-juice-sweetened jams;
  orange marmalade; sugar-free jelly.
* **Seasonings and acids:** table salt; cider, balsamic, red wine and distilled vinegar;
  Worcestershire sauce (⚠️ contains anchovy, so it falls under E's fish ban; B's recipes do not use it); imitation vanilla; taco and sazón seasoning mixes (but check the brand's label).
* **Desserts:** gelatin dessert (regular and sugar-free), plain gelatin (0.1 g), fat-free vanilla
  ice cream, fat-free vanilla pudding, ice pops (including sugar-free Popsicle), gumdrops, hard candy,
  marshmallows, fluffy white frosting mix.
* **Dairy and egg:** fat-free American, Swiss, cheddar and mozzarella cheese; frozen pasteurized
  egg whites; dried egg whites; fat-free egg substitute; fat-free sour cream; nonfat vanilla and
  chocolate yogurt; fat-free chocolate milk.
* **Broths and sauces:** beef broth and consommé; reduced-sodium chicken broth;
  Swanson organic vegetable broth; Campbell's fat-free gravies (beef, chicken, turkey); Pace salsas,
  picante, pico de gallo, enchilada and taco sauces.
* **Vegetables and juices:** tomato juice; V8 (all varieties); Pace diced green chilies and
  pickled jalapeños.
* **Legumes:** Pace refried beans (traditional, salsa, jalapeño).
* **Baked goods (label-derived, see caveat):** sprouted-wheat bread, whole-grain white bagel. The
  real product labels often show 0.5 g, so treat these as "near zero."

### Tier T: 0.01–0.20 g fat (practically zero)
* **Vegetables (raw):** jicama, sweet potato (0.05), sweet onion, russet and red potatoes, cabbage
  (green, savoy, red, napa, bok choy), radishes, turnips, rutabaga, kohlrabi, celery, cucumber, iceberg
  and green-leaf lettuce, asparagus, carrots (baby), beets and beet greens, eggplant, green bell pepper,
  okra, scallions, crimini and maitake mushrooms, summer squash, winter squash (acorn, butternut,
  pumpkin), chard, endive, fennel, hearts of palm, snow peas, green chiles, tomatoes, watercress,
  nopales, lotus root, water chestnuts, agar seaweed.
* **Fruit (raw):** apples, pears, oranges, clementines, grapefruit, pummelo, pineapple,
  watermelon, honeydew, cantaloupe, casaba, grapes, cherries, cranberries, persimmons, quince,
  rhubarb, lime and lemon juice, orange juice. (212 fruit items in total are in Tier T.)
* **Grains and starches:** tapioca pearls (0.02), cornstarch (0.05), arrowroot (0.10), soba
  (0.10), couscous (0.16), somen (0.18), short-grain and glutinous white rice (0.19), rice noodles
  (0.20), cellophane (mung-bean) noodles (0.06).
* **Hot cereals made with water:** Cream of Rice (0.10), Malt-O-Meal (0.09), Cream of Wheat
  2½-minute (0.20).
* **Legumes:** adzuki beans (0.10), California red kidney beans (0.09), canned lima beans
  (0.17), nonfat soymilk (0.04).
* **Dairy:** skim milk (0.08), acid whey (0.09), nonfat Greek yogurt with fruit (0.12–0.20),
  evaporated skim milk (0.20), calcium-reduced nonfat dry milk (0.20; regular nonfat dry milk is 0.77), fresh egg white (0.17).
* **Seafood (fat-free but contains cholesterol):** Alaska pollock (0.19 g, 61 mg chol), Pacific cod
  (0.20 g, 46 mg chol), canned clam liquid (0.02).
* **Condiments:** tamari (0.10), fish sauce (0.01), sweet-and-sour sauce (0.02), teriyaki (0.02),
  duck sauce (0.13), salsa (0.17), vegetable broth (0.07).

### Tier L: 0.21–0.49 g (fine in measured portions)
* Most cooked beans, lentils, split peas, mung beans and pigeon peas (0.35–0.49), but chickpeas
  (2.6 g) and soybeans are **not** in this tier.
* Long-grain white rice (0.28), bulgur (0.24), pearled barley (0.44), wild rice (0.34), grits (0.39–0.46).
* Nonfat cottage cheese (0.29), plain nonfat Greek yogurt (**0.39**: a 170 g cup is about 0.66 g).
* Spinach, broccoli, cauliflower, mushrooms, red bell pepper, zucchini, mango, strawberries, blueberries, banana.
* Angel food cake from a mix (0.30), Kellogg's Corn Flakes and Frosted Rice Krispies (0.40). Plain Rice Krispies are **2.0**, so don't use them.

The CSV has all 1,497 items with fat per household serving.

**Data scope (per A23).**
* **Source:** USDA SR28 (2016) plus its ADD/CHG update files, mirrored at grf/sr28.
* **Filter:** ≤ 0.49 g fat/100 g, excluding food groups 0300 baby foods, 0400 fats & oils, 2100 fast foods, 3500 American Indian/Alaska Native foods and 3600 restaurant foods.

This is a *discovery subset*, not an exhaustive list:
* Foods above 0.49 g/100 g can still label as 0 g at small servings.
* Being under 0.49 g/100 g does not guarantee that every large serving stays under 0.5 g.
* Database zeros can be rounded, estimated or missing values, not chemical zero.

---

## 3. Brand-name products checked against their Nutrition Facts

Source: USDA **Branded Foods** database (data comes from manufacturers' labels). I checked both
the fat line **and the ingredient list** for hidden oils. FDC link: `https://fdc.nal.usda.gov/food-details/<fdcId>/nutrients`.

### ✅ Pass: label 0 g fat and no fat-containing ingredient
| Product | Serving | Label fat | Ingredients (summary) | fdcId |
|---|---|---|---|---|
| Fage Total 0% Plain Greek Yogurt | 150 g | 0 g | skim milk, cultures | 2757146 |
| Egg Beaters Original (Conagra) | 3 Tbsp (46 g) | 0 g, 0 mg chol | 99% egg whites, gums, vitamins | 2518353 |
| Kraft Fat Free Shredded Mozzarella | 28 g | 0 g | nonfat mozzarella, cornstarch. High sodium (~280 mg) | 2757134 |
| Old El Paso Fat Free Refried Beans | ½ cup (124 g) | 0 g | pinto beans, water, salt, spices. **No lard or oil** | 2778417 |
| Betty Crocker Angel Food Cake Mix | 1/12 pkg (38 g) | 0 g, 0 mg chol | sugar, flour, egg white, starch | 2753721 |
| Jet-Puffed marshmallows (Kraft) | 2 pieces (33 g) | 0 g | corn syrup, sugar, gelatin | 1600997 |
| Miracle Rice (shirataki/konjac) | 3 oz (85 g) | 0 g, 0 kcal | water, konjac flour, calcium hydroxide | 2664390 |
| Harris Teeter Nonfat Cottage Cheese | ½ cup (113 g) | 0 g | cultured skim milk, whey, gums (~5 mg chol) | 2456221 |
| Harris Teeter Fat Free Ricotta | ¼ cup (62 g) | 0 g | whey, skim milk, vinegar, gums | 2447958 |
| Walden Farms Calorie Free Russian Dressing | 2 Tbsp | 0 g | water, vinegar, tomato paste, fiber, spices. No oil | 414519 |
| Philadelphia Fat Free Cream Cheese | 2 Tbsp (33 g) | 0 g, <5 mg chol | skim milk, whey protein (2018 record, may be discontinued) | 647306 |

### ⚠️ Label says 0 g, but read the caveat
| Product | Issue | fdcId |
|---|---|---|
| Big Y Lightly Salted Rice Cakes | Label 0 g per 10 g cake, but the only ingredient is **brown rice** (~3 g fat/100 g dry), so each cake has ~0.3 g. Three cakes ≈ 1 g. | 2240771 |
| Shamrock Farms Fat Free Half & Half | 0 g, but the ingredients include **milk** (with milkfat) and mono- & diglycerides. 17 mg chol/100 g | 2092652 |
| Wegmans Mango Sorbet Bars | 0 g, but contains mono- and diglycerides (emulsifier fat, trivial amount) | 1972632 |

### ❌ Fail: products people assume are fat-free
| Product | Actual fat | Why | fdcId |
|---|---|---|---|
| StarKist Chunk Light Tuna in Water | **0.5 g / 2 oz** (0.89 g/100 g), 25 mg chol | Fish is never zero | 2035496 |
| Mama Lupe's "98% Fat Free" Flour Tortillas | **1 g / tortilla** | Contains **partially hydrogenated** oils (trans fat) | 2092826 |
| Kraft Mayo *Reduced Fat* Ranch | **3 g / Tbsp** | "Reduced fat" ≠ fat free. Soybean oil is the 2nd ingredient | 1592899 |
| Cool Whip whipped topping mix | 20 g / 100 g, all saturated | **Palm kernel oil.** I did not verify the "Free" tub; E has banned all "fat-free" whipped toppings | 2213401 |
| Wasa Flax Seed crispbread | 1 g / 2 slices | Flax and sesame seeds | 2632339 |

---

## 4. Traps: foods that look fat-free but aren't (USDA, per 100 g)

This list is relative to the project's near-zero screen only. Several of these foods (oats, whole grains, chickpeas, fish) are heart-healthy for most people with high LDL. AHA/ACC advice is to replace saturated fat with unsaturated fat and add soluble fiber, not to remove all fat (per A22).

| Food | Fat g | Note |
|---|---|---|
| Dried spices: cumin 22.3, cayenne 17.3, chili powder 14.3, paprika 12.9, curry 14.0, nutmeg ~36 | high | Small in teaspoon amounts, but in a chili they become the **largest** fat source |
| Unsweetened cocoa powder | 13.7 (8.1 sat) | Avoid |
| Prepared yellow mustard | 3.34 | 1 tsp ≈ 0.17 g. OK in small amounts |
| Rolled oats (dry) | 6.52 | Not zero. Cream of Wheat / Cream of Rice instead |
| Brown rice (cooked) | 0.97 | White rice is 0.28 |
| Quinoa (cooked) | 1.92 | |
| Whole-wheat pasta (cooked) | 1.71 | Enriched white pasta is 0.93 |
| Chickpeas (cooked) | 2.59 | Other beans are 0.35–0.5 |
| Corn tortillas | 2.85 | |
| Whole-wheat bread | 3.5 | |
| Skinless chicken breast | 3.57 (85 mg chol) | Not fat-free |
| Tilapia | 2.65 | Cod and pollock are 0.2–0.5 |
| Tofu (firm) | 8.72 | |
| Vital wheat gluten (seitan) | 1.85 | |
| Kale (raw) | 0.93 | Spinach is 0.39 |
| 1% milk / 1% cottage cheese | ~1.0 | Use skim / nonfat |
| Whole egg | 9.5 (372 mg chol) | Use whites only (0.17, 0 mg) |

**Published recipe errors.** ADA's *Yogurt Mustard Dressing* lists **0 g fat** per serving, but
its own ingredients include **1 Tbsp olive oil for 5 servings (≈ 2.7 g fat per serving)**
(https://diabetesfoodhub.org/recipes/yogurt-mustard-dressing). Always check the ingredient list
instead of trusting the stated total.

---

## 5. Recipes

### 5a. Published recipes I checked line by line (no *added*-fat ingredients)

These recipes have no oil, butter, nuts or yolk, but they are not literally fat-free. Whole produce still carries trace fat; red bell pepper, for example, is 0.30 g/100 g. Their "0 g" is a rounded label value. My USDA-summed numbers are in `agent-B-sauces-dressings-spice-blends.md`: ADA BBQ sauce 0.073 g per 2 Tbsp, ADA red-pepper coulis 0.183 g per ¼ cup. (Thanks to A12 for this correction.)

| Recipe | Source | Stated | Ingredients |
|---|---|---|---|
| Fruit-Sweetened BBQ Sauce (2 Tbsp) | https://diabetesfoodhub.org/recipes/fruit-sweetened-bbq-sauce | 0 g | no-sugar-added ketchup, unsweetened applesauce, cider vinegar, black pepper, smoked paprika |
| Roasted Red Pepper Coulis (¼ cup) | https://diabetesfoodhub.org/recipes/roasted-red-pepper-coulis | 0 g | red bell peppers only (fire-roasted, peeled, puréed) |
| Summer Breeze Smoothie (1 cup) | NHLBI *Keep the Beat* (reprinted in https://www.dph.sc.gov/sites/scdph/files/Library/ML-025160.pdf) | 0 g | nonfat plain yogurt, strawberries, crushed pineapple in juice, banana, vanilla, ice. **My USDA total: 0.42 g/serving** |
| Tangy Fruit Salad (½ cup) | same NHLBI collection | 0 g | sugar-free vanilla pudding mix, light vanilla yogurt (must be **nonfat**), pineapple, mandarins, grapes, banana |

### 5b. Original oil-free recipes, v2: all pass auditor E's strict < 0.5 g rule
Full gram tables, yields and methods are in `agent-B-recipes-computed.md`. Changes from v1, following E1/E2:
* the cod recipe is removed (no fish), and Worcestershire is removed because it contains anchovy (D13)
* water replaces broth
* tamari is removed
* plain skim yogurt (0.18) or fat-free sour cream (0.00) replaces nonfat Greek (0.39)
* adzuki beans (0.10) replace black (0.35) and pinto (0.65)
* cumin is dropped and chili powder cut to 1 tsp
* Cream of Rice (0.10) replaces Cream of Wheat (0.34 cooked)
* portions and yields are re-sized

| Recipe | Serving | Fat g / serving | E badge |
|---|---|---|---|
| Meringue Kisses | 3 kisses | 0.019 | TRACE |
| Creamy Lemon-Dill Yogurt Dressing | 2 Tbsp | 0.070 | TRACE |
| Angel Food Cake + Berry Compote | 1/12 cake | 0.276 | FAT-FREE |
| Fat-Free Layered Bean Dip | ~1/3 cup | 0.310 | FAT-FREE |
| Cellophane-Noodle Veg Stir-Fry (soy-free) | ~1½ cups | 0.341 | FAT-FREE |
| Egg-White Garden Scramble (3 fresh whites, conservative 0.17 value) | 1 plate | 0.426 | FAT-FREE |
| Sweet Potato & Adzuki Stuffed Peppers | ½ pepper | 0.366 | FAT-FREE |
| Mango-Pineapple Sorbet | ~½ cup | 0.368 | FAT-FREE |
| Cream of Rice Apple-Cinnamon Bowl | 1 bowl | 0.414 | FAT-FREE |
| Summer Breeze Smoothie (NHLBI) | 1 cup | 0.416 | FAT-FREE |
| Red Bean & Green Chile Chili | ~1¼ cups | 0.434 | FAT-FREE |
| Loaded Baked Potato (FF sour cream, asparagus) | 1 potato | 0.439 | FAT-FREE |
| Lentil & Vegetable Soup | ~1¼ cups | 0.447 | FAT-FREE |
| Adzuki Bean & Rice Bowl with Pico | 1 bowl | 0.463 | FAT-FREE |
| No-Oil Gazpacho | ~1 cup | 0.487 ⚠️ near line | FAT-FREE |

### 5c. Sauces, dressings, condiments, spice blends, drinks and snacks (35 items, all pass)
See `agent-B-sauces-dressings-spice-blends.md`. Highlights (g fat per serving):
* ranch 0.050
* citrus-ginger vinaigrette 0.041
* raspberry-balsamic vinaigrette 0.077
* honey-mustard 0.102
* tzatziki 0.087
* thousand island 0.026
* two BBQ sauces 0.07
* oil-free marinara 0.322 per ½ cup
* soy-free pineapple glaze 0.038
* sweet-and-sour 0.024
* homemade ketchup 0.052
* horseradish cream 0.014
* four salsas 0.08–0.13
* four low-fat spice blends 0.02–0.09 per tsp
* drinks and snacks 0.01–0.42

**Main finding:** a full meal made only from "0 g" whole foods tends to land at
0.5–1.3 g fat per serving. Getting it under 0.5 g takes deliberate choices:
* the lowest-fat legume (adzuki)
* the lowest-fat starch (Cream of Rice, cellophane noodles, potato)
* the lowest-fat dairy (skim yogurt, fat-free sour cream)
* very small amounts of seed spices
* honest serving sizes

Desserts, sauces and condiments get there easily. Batch 3 adds 22 more passing dishes: breakfasts, potato and rice mains, skim-milk soups, holiday sides, and a crustless pumpkin pie. For comparison, a single teaspoon of olive oil is 4.5 g.

---

## 6. Sources
* USDA ARS, *National Nutrient Database for Standard Reference, Release 28* (2016), mirrored at
  https://github.com/grf/sr28 (same data as FoodData Central SR Legacy)
* USDA FoodData Central Branded Foods API (`api.nal.usda.gov/fdc/v1/foods/search`), fdcIds above
* 21 CFR 101.9(c)(2) and 101.62(b) (FDA nutrient labeling and "fat free" claims)
* American Diabetes Association Diabetes Food Hub recipe pages (linked above)
* NHLBI *Keep the Beat* recipe collection
