# Agent C current-rules collection — 25 new formulations plus 29 explicit v6 replacements

> **Current project rules: ≤3 g total fat per whole meal; ≤1 g per snack, dessert, side, drink or condiment.** These replace the original zero-fat request and the earlier <0.50 g project screen. This is a new, untested recipe synthesis, **pending Agent E audit**, not a claim of literal zero fat, FDA fat-free certification or patient-specific clinical clearance.

**Rule source:** Issue #1 #User UPDATE 2026-12-03T14:02:39Z. **Source data:** USDA SR28 May 2016 update from github.com/grf/sr28 (the same mirror used by Agent B); exact subset copied from the downloaded base + ADD/CHG files.

## How this version applies the update

- Use whole produce that can be cleaned as specified: apple, tomato, zucchini, potato, sweet potato, carrot, cucumber, beet, radish, eggplant and pear; whole oranges are washed before peeling. Wash under running water before cutting; scrub firm produce and gently rub tomatoes rather than damage their skin. Peel/rinse onion and garlic; scrub/peel ginger. The latter three are explicitly on the user double-check list.
- **No fresh/frozen berries, broccoli, cauliflower, leafy greens, fresh leafy herbs, fresh mushrooms, sprouts or raw lettuce wrappers.** Cooking/freezing is not used to bypass the difficult-to-clean produce exclusion. Canned spinach, canned mushrooms and canned green beans use the user’s explicit canned-produce allowance.
- Pasteurized bottled juices and commercially canned produce are allowed as stated. Other ingredients are assumed allowed under the update; uncertain items are used and listed below for double-check, not silently banned. This does not authorize unpasteurized products or raw eggs: dairy is pasteurized and egg dishes are fully cooked in these recipes.
- All ingredient weights are **edible input weights in grams**, with DRY, RAW, DRAINED or WITH PACKING LIQUID states explicit. Cook the entire listed dry starch/legume amount; do not substitute a cooked weight. Drain only where stated. Numeric nutrient estimates use the stated ingredient basis, not rounded Nutrition Facts zeros.
- Fat sensitivity: compare the actual dry-input estimate against a cooked-food proxy at explicitly assumed yields (pasta/couscous 2.5, rice 3.0, lentils/rice noodles 2.4 g cooked per g dry) and count the higher contribution for screening. These are sensitivity assumptions, not measured brand yields; other nutrients stay on the dry-input basis. The JSON records each comparison NDB/value. Canned-drained solids are matched directly, not converted using a dry-bean yield.
- This collection has 25 new formulations (12 meals, 7 snacks/desserts, 6 salads/dressings) and 29 explicitly mapped revisions of the older v6 drafts, NOT 54 independently distinct recipe concepts. V6 revisions retain small component portions and use the 1 g side/snack limit rather than inflating them into complete meals. The originals remain historical.
- All recipes yield **one whole serving**. The meal amount includes its sauce, dippers, vegetables and any stated accompaniment. Extra food or a dessert eaten as part of the meal must be added before comparing with 3 g. The separate 1 g snack/dessert limit does not make it a free meal add-on.
- These versions use no oil/spray, butter, yolk or uncounted garnish by design; C7-N3 includes a counted 0.7 g roasted-peanut portion, not because every prior blanket ingredient ban remains active. No food is labeled inherently forbidden for high LDL just because it contains fat.
- Approximate calories/protein help distinguish a meal from a small component; they are not a tailored oncology meal plan. Cancer treatment may require extra energy/protein. The treating clinician/dietitian should balance cholesterol, symptoms and nutrition; citrus may irritate mouth sores and allergens are product-specific.

## Whole-recipe summary

| ID | Dish | Category | Screened fat g / serving | Limit g | kcal | Protein g |
|---|---|---|---:|---:|---:|---:|
| C7-M1 | Tomato-zucchini pasta with egg-white ribbons | meal | 2.814 | ≤3 | 410 | 32.0 |
| C7-M2 | Tomato-lentil rice supper | meal | 2.210 | ≤3 | 571 | 24.1 |
| C7-M3 | Loaded potato, egg whites and canned green beans | meal | 1.492 | ≤3 | 471 | 35.5 |
| C7-M4 | Sweet-and-sour rice noodles with egg-white ribbons | meal | 1.545 | ≤3 | 506 | 28.2 |
| C7-M5 | Creamy canned-spinach mushroom pasta | meal | 2.791 | ≤3 | 439 | 21.2 |
| C7-M6 | Sweet-potato pinto rice bowl | meal | 2.323 | ≤3 | 583 | 17.7 |
| C7-M7 | Apple-cinnamon farina breakfast | meal | 1.266 | ≤3 | 404 | 14.2 |
| C7-M8 | Peach-yogurt crunch breakfast with apple | meal | 1.430 | ≤3 | 438 | 29.8 |
| C7-M9 | Portable lemon pasta, pinto and cucumber lunch | meal | 2.800 | ≤3 | 410 | 20.0 |
| C7-M10 | Canned-mushroom gravy potato and egg-white supper | meal | 1.214 | ≤3 | 528 | 36.6 |
| C7-S1 | Warm apple-vanilla skim pudding | snack | 0.332 | ≤1 | 171 | 5.4 |
| C7-S2 | Cucumber sticks with counted lemon-yogurt dip | snack | 0.357 | ≤1 | 81 | 6.8 |
| C7-S3 | Cinnamon-peach nonfat yogurt dessert | dessert | 0.637 | ≤1 | 179 | 16.3 |
| C7-S4 | Garlic-paprika potato wedges with counted tomato dip | snack | 0.380 | ≤1 | 164 | 4.3 |
| C7-R1 | Scrub-clean cucumber-tomato vinegar salad | side | 0.428 | ≤1 | 67 | 2.3 |
| C7-R2 | Apple-carrot yogurt slaw without cabbage | side | 0.443 | ≤1 | 109 | 3.3 |
| C7-R3 | Zucchini-cucumber ribbons with lemon-basil dressing | side | 0.626 | ≤1 | 47 | 2.7 |
| C7-R4 | Beet-tomato balsamic salad | side | 0.430 | ≤1 | 84 | 2.9 |
| C7-R5 | Single-portion creamy lemon-garlic dressing | condiment | 0.067 | ≤1 | 21 | 2.0 |
| C7-R6 | Single-portion orange-ginger vinaigrette without oil | condiment | 0.032 | ≤1 | 28 | 0.2 |
| C7-V6-B1r | Small potato-tomato egg-white side | side | 0.452 | ≤1 | 176 | 12.6 |
| C7-V6-B2r | Warm apple-skim snack bowl | snack | 0.302 | ≤1 | 144 | 5.4 |
| C7-V6-B3r | Warm canned-peach vanilla skim cup | snack | 0.145 | ≤1 | 128 | 5.6 |
| C7-V6-D1r | Tomato rice with dried basil | side | 0.464 | ≤1 | 121 | 3.9 |
| C7-V6-D2r | Potato-zucchini side soup with dried parsley | side | 0.445 | ≤1 | 135 | 6.7 |
| C7-V6-D3r | Ginger-lime canned-mushroom potato side | side | 0.454 | ≤1 | 139 | 3.6 |
| C7-V6-D4r | Canned-spinach tomato egg-white side | side | 0.463 | ≤1 | 109 | 11.4 |
| C7-V6-D5r | Tomato rice noodles with dried basil | side | 0.417 | ≤1 | 171 | 3.4 |
| C7-V6-M1 | Sweet-potato egg-white hash component | side | 0.457 | ≤1 | 342 | 18.5 |
| C7-V6-M2 | Ginger-lime glass noodles with zucchini and egg-white ribbons | side | 0.690 | ≤1 | 337 | 9.0 |
| C7-V6-M3 | Sweet-potato cinnamon mash | side | 0.326 | ≤1 | 396 | 11.4 |
| C7-V6-M4 | Potato egg-white skillet component | side | 0.463 | ≤1 | 291 | 17.3 |
| C7-V6-M5 | Ginger-lime rice noodles with zucchini | side | 0.724 | ≤1 | 232 | 4.9 |
| C7-V6-G1 | Pear-cinnamon couscous component | side | 0.480 | ≤1 | 242 | 8.8 |
| C7-V6-G2 | Apple-skim semolina component | side | 0.482 | ≤1 | 168 | 7.3 |
| C7-V6-G3 | Lemon-dried-parsley couscous side | side | 0.384 | ≤1 | 165 | 5.8 |
| C7-V6-G4 | Apple-balsamic zucchini | side | 0.621 | ≤1 | 79 | 2.3 |
| C7-V6-G5 | Orange-thyme beet side | side | 0.346 | ≤1 | 100 | 3.1 |
| C7-V6-G6 | Tomato-zucchini couscous bowl, no cabbage wrapper | side | 0.802 | ≤1 | 142 | 5.9 |
| C7-V6-P1 | Hot citrus-rice cucumber side with dried mint | side | 0.411 | ≤1 | 163 | 3.3 |
| C7-V6-P2 | Glass-noodle zucchini bowl, no lettuce wrappers | side | 0.494 | ≤1 | 214 | 1.9 |
| C7-V6-P3 | Warm cucumber rice noodles with dried dill | side | 0.384 | ≤1 | 184 | 5.3 |
| C7-V6-Q1 | Stovetop potato-zucchini egg-white component | side | 0.514 | ≤1 | 258 | 16.6 |
| C7-V6-Q2 | Ginger egg-ribbon glass-noodle side soup | side | 0.612 | ≤1 | 288 | 10.5 |
| C7-V6-Q3 | Canned-mushroom couscous with dried parsley | side | 0.511 | ≤1 | 212 | 9.8 |
| C7-V6-S1 | Cucumber-radish side with dried spearmint | side | 0.214 | ≤1 | 29 | 1.2 |
| C7-V6-S2 | Rosemary-paprika sweet-potato wedges | side | 0.171 | ≤1 | 174 | 3.2 |
| C7-V6-S3 | Warm apple-lime cup with dried mint | snack | 0.199 | ≤1 | 54 | 0.3 |
| C7-V6-S4 | Orange-carrot ginger puree | side | 0.291 | ≤1 | 88 | 1.8 |
| C7-N1 | Two-bean lemon hummus with counted cucumber dippers | snack | 0.836 | ≤1 | 106 | 5.9 |
| C7-N2 | Lime-paprika air-popped popcorn snack | snack | 0.706 | ≤1 | 63 | 2.0 |
| C7-N3 | Ginger-peanut rice-noodle egg-white snack bowl | snack | 0.767 | ≤1 | 165 | 9.3 |
| C7-E1 | Lemon Pacific cod over soft polenta with eggplant-tomato stew | meal | 2.370 | ≤3 | 397 | 34.4 |
| C7-E2 | Savory egg-white semolina with white-bean tomato-carrot ragout | meal | 2.028 | ≤3 | 559 | 40.0 |

## Ingredients for you to double-check

All are **assumed allowed for recipe development**, as requested. This list asks for confirmation; it does not impose new blanket prohibitions. Pasteurization, current labels, allergies, oral symptoms and individual oncology instructions still matter.

- **Peeled onion, peeled garlic and scrubbed/peeled fresh ginger:** Firm peeled produce is assumed usable here; confirm the care team accepts peeling/cleaning these under the scrub-clean rule. They are cooked except the explicitly raw onion in C7-R1; confirm tolerance and the care team’s handling instructions. Used in C7-M1, C7-M2, C7-M3, C7-M4, C7-M5, C7-M6, C7-M10, C7-R1, C7-R3, C7-R6, C7-V6-B1r, C7-V6-D2r, C7-V6-D3r, C7-V6-D4r, C7-V6-D5r, C7-V6-M1, C7-V6-M2, C7-V6-M4, C7-V6-M5, C7-V6-G3, C7-V6-G4, C7-V6-G6, C7-V6-P2, C7-V6-Q1, C7-V6-Q2, C7-V6-Q3, C7-V6-S4, C7-N1, C7-N3, C7-E1, C7-E2.
- **Pasteurized skim milk, plain skim yogurt and nonfat Greek yogurt:** Assumed allowed, including cultured products. Confirm chosen pasteurized product, live-culture policy, refrigeration and personal tolerance; do not silently replace nonfat with 1%/whole dairy. Used in C7-M3, C7-M5, C7-M7, C7-M8, C7-M9, C7-M10, C7-S1, C7-S2, C7-S3, C7-R2, C7-R5, C7-V6-B2r, C7-V6-B3r, C7-V6-D1r, C7-V6-D2r, C7-V6-M3, C7-V6-G1, C7-V6-G2, C7-V6-P3, C7-V6-Q3.
- **Pasteurized egg whites:** Assumed allowed ONLY fully cooked in these recipes; confirm package and thermometer practice. Fresh-egg-white USDA 0.17 g/100 g is the conservative project proxy, not proof every carton matches. Used in C7-M1, C7-M3, C7-M4, C7-M10, C7-V6-B1r, C7-V6-D4r, C7-V6-M1, C7-V6-M2, C7-V6-M4, C7-V6-Q1, C7-V6-Q2, C7-N3, C7-E2.
- **Packaged DRIED basil, parsley, dill, mint, thyme, rosemary, cumin, paprika, cinnamon, garlic/onion powders and black pepper:** Assumed allowed as other ingredients under the update. All are heated in the method. Fresh leafy herbs are NOT substituted; confirm any care-team spice restrictions. Used in C7-M1, C7-M2, C7-M3, C7-M5, C7-M6, C7-M7, C7-M9, C7-M10, C7-S1, C7-S2, C7-S3, C7-S4, C7-R1, C7-R2, C7-R3, C7-R4, C7-R5, C7-V6-B1r, C7-V6-B2r, C7-V6-D1r, C7-V6-D2r, C7-V6-D4r, C7-V6-D5r, C7-V6-M1, C7-V6-M3, C7-V6-M4, C7-V6-G1, C7-V6-G2, C7-V6-G3, C7-V6-G4, C7-V6-G5, C7-V6-G6, C7-V6-P1, C7-V6-P2, C7-V6-P3, C7-V6-Q1, C7-V6-Q3, C7-V6-S1, C7-V6-S2, C7-V6-S3, C7-N1, C7-N2, C7-E1, C7-E2.
- **Low-sodium shoyu (soy sauce), without sesame oil:** Assumed allowed under the new scope; confirm soy/wheat allergy or medication/sodium restrictions and the current product ingredients. Used in C7-M4, C7-N3.
- **Plain packaged cornflakes:** Assumed allowed ready-to-eat cereal. Verify the current product label; calculation uses the specific generic SR28 Kellogg original entry, not Rice Krispies/granola. Used in C7-M8.
- **Whole pear and whole orange handling:** Whole pears are washed/rubbed before coring and oranges are washed before peeling; use clean intact fruit, no deli/pre-cut segments. These accepted produce forms are not permission for berries/melons. Personal symptoms and clinical food handling still matter. Used in C7-V6-G1, C7-V6-G5, C7-V6-P1, C7-V6-S4.
- **Commercially dry-roasted unsalted peanuts in a 0.7 g measured portion:** Assumed allowed under the new rules, but confirm peanut allergy and care-team nut restrictions. Use a sealed commercial roasted product, reheat in the dish, and a 0.1 g-resolution scale. No raw bulk-bin nuts or larger uncounted garnish. Generic fat values do not guarantee a product. Used in C7-N3.
- **Plain air-popped unsalted popcorn:** Assumed allowed; confirm dry crunchy food is appropriate with mouth sores, swallowing/chewing difficulty or any low-residue instruction. No oil-popped/microwave butter product substitution. Weigh after popping and discard hard kernels. Used in C7-N2.
- **Canned white beans weighed WITH their packing liquid:** Source 16051 is canned as packed, not drained. Use a representative bean/liquid mixture; current beans/products vary in fat/sodium and should be checked. This state must not be silently replaced by drained beans. Used in C7-N1, C7-E2.
- **Raw Pacific cod, 15019, cooked through to 145°F (63°C):** Assumed allowed within the fat budget; confirm fish allergy, species/current product fat and individual oncology raw-fish handling/cooking requirements. Keep raw fish separate and cook with a thermometer; previously frozen does not mean safe to eat raw. Dietary cholesterol and product variation still matter. Used in C7-E1.

## Food preparation and handling assumptions

Use clean hands, boards and utensils; prevent raw-egg cross-contamination. Wash whole produce before peeling/cutting. Use intact, undamaged commercial cans and clean their tops before opening; follow storage directions after opening. Do not use deli/pre-cut vegetables. Use potable water; any special water rule comes from the treating center.

For C7-E1, keep raw fish separate from produce/ready-to-eat food and cook the Pacific cod throughout to **145°F (63°C)** using a thermometer; do not eat raw fish, reuse raw-fish utensils or assume freezing sanitized it. For egg dishes, verify pasteurized egg whites and cook the egg throughout to **160°F (71°C)** using a thermometer; time/color alone are not sufficient. Serve freshly prepared hot dishes promptly. For cold meals, hold at **≤40°F (4°C)** with ice packs. Refrigerate perishables in shallow containers within **2 hours**, or **1 hour above 90°F (32°C)**. General project leftover default: use within **2 days**, reheat only once to **165°F (74°C)** (reheated soups/gravy to a boil), then discard uneaten reheated portions; the treating center may require stricter limits. Transport/cold holding is not guaranteed by a recipe.

The updated scrub-clean/canned assumptions guide this project but are not evidence that every food is free of pathogens. No frozen food is treated as sanitized by freezing. Do not interpret E’s eventual project audit as medical clearance.

## C7-M1 — Tomato-zucchini pasta with egg-white ribbons

**Category:** meal · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 25 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Egg-free enriched pasta, DRY | 70 | 20120 | 1.51 | 1.62750 |
| No-salt canned tomatoes, WITH juice | 180 | 11885 | 0.25 | 0.45000 |
| Whole zucchini, RAW edible weight | 120 | 11477 | 0.32 | 0.38400 |
| Pasteurized egg whites, BEFORE cooking | 180 | 01124 | 0.17 | 0.30600 |
| Peeled garlic clove, RAW | 4 | 11215 | 0.50 | 0.02000 |
| Packaged dried basil | 0.5 | 02003 | 4.07 | 0.02035 |
| Ground black pepper | 0.2 | 02030 | 3.26 | 0.00652 |
| Water retained in sauce | 100 | 14411 | 0.00 | 0.00000 |
- Screening cross-check for NDB 20120: max(input density, cooked NDB 20121 at 0.93 g fat/100 g × assumed cooked/dry yield 2.5). The table's contribution is the higher estimate, not necessarily the adjacent input-density product.

**Whole-serving estimates:** **2.81437 g screened total fat** (limit ≤3 g; actual-input database sum 2.24387 g). Other nutrients on the actual input basis: 0.373 g saturated fat; 0.0 mg cholesterol; 410 kcal; 32.0 g protein; 7.2 g fiber; 336 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Wash the whole zucchini before cutting; peel and rinse garlic. Dice zucchini and mince garlic.
2. Cook the entire 70 g DRY pasta in extra potable water per package directions; drain and discard that preparation water. No oil or spray.
3. Simmer canned tomatoes INCLUDING their measured juice, zucchini, garlic, dried basil, pepper and the listed 100 g water until zucchini is tender, about 10–15 minutes.
4. Pour in the measured whites in a thin stream, stirring; cook until the egg throughout the sauce reaches 160°F (71°C). Fold in ALL cooked pasta and heat through. Eat the entire recipe as one meal; no extra cheese, bread or dressing.

**A/B synthesis:** A tomato-basil/no-spray base + B dry-pasta warning and exact-weight calculations; the larger pasta portion is now permitted by the 3 g meal budget.

## C7-M2 — Tomato-lentil rice supper

**Category:** meal · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 40 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Lentils, DRY | 65 | 16069 | 1.06 | 0.68900 |
| Long-grain white rice, DRY | 65 | 20044 | 0.66 | 0.54600 |
| No-salt canned tomatoes WITH juice | 180 | 11885 | 0.25 | 0.45000 |
| Whole carrot, RAW edible weight | 100 | 11124 | 0.24 | 0.24000 |
| Peeled onion, RAW | 60 | 11282 | 0.10 | 0.06000 |
| Peeled garlic, RAW | 4 | 11215 | 0.50 | 0.02000 |
| Ground cumin | 0.6 | 02014 | 22.27 | 0.13362 |
| Paprika | 0.5 | 02028 | 12.89 | 0.06445 |
| Commercially pasteurized bottled lemon juice | 10 | 09153 | 0.07 | 0.00700 |
| Water for lentils and rice | 650 | 14411 | 0.00 | 0.00000 |
- Screening cross-check for NDB 16069: max(input density, cooked NDB 16070 at 0.38 g fat/100 g × assumed cooked/dry yield 2.4). The table's contribution is the higher estimate, not necessarily the adjacent input-density product.
- Screening cross-check for NDB 20044: max(input density, cooked NDB 20045 at 0.28 g fat/100 g × assumed cooked/dry yield 3). The table's contribution is the higher estimate, not necessarily the adjacent input-density product.

**Whole-serving estimates:** **2.21007 g screened total fat** (limit ≤3 g; actual-input database sum 2.09307 g). Other nutrients on the actual input basis: 0.367 g saturated fat; 0.0 mg cholesterol; 571 kcal; 24.1 g protein; 15.4 g fiber; 127 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Wash and inspect/rinse lentils; scrub carrot before dicing. Peel/rinse onion and garlic, then chop. These are lentils, NOT kidney beans; do not substitute dry kidney beans in this method.
2. Cook ALL 65 g dry rice in 200 g of the measured water according to its package. Cook the remaining 450 g water with lentils, carrot, onion, garlic, tomatoes WITH juice, cumin and paprika; simmer until lentils and vegetables are fully tender, roughly 25–35 minutes, following lentil package instructions.
3. Stir the measured bottled lemon into the lentils during the final simmer. Add potable water only if needed to prevent drying. Serve ALL rice with ALL stew as one meal; no uncounted garnish or side.

**A/B synthesis:** A lentil-carrot/tomato soup research + B rice-and-legume meals; dry lentils/rice replace inferred cooked yields.

## C7-M3 — Loaded potato, egg whites and canned green beans

**Category:** meal · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 30 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Potato with skin, RAW edible weight | 350 | 11352 | 0.09 | 0.31500 |
| Pasteurized egg whites, BEFORE cooking | 200 | 01124 | 0.17 | 0.34000 |
| No-salt canned green beans, DRAINED solids | 100 | 11729 | 0.46 | 0.46000 |
| Whole tomato, RAW | 100 | 11529 | 0.20 | 0.20000 |
| Peeled onion, RAW | 40 | 11282 | 0.10 | 0.04000 |
| Pasteurized plain SKIM yogurt, not Greek | 70 | 01118 | 0.18 | 0.12600 |
| Garlic powder | 0.6 | 02020 | 0.73 | 0.00438 |
| Ground black pepper | 0.2 | 02030 | 3.26 | 0.00652 |
| Water for skillet | 80 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **1.49190 g screened total fat** (limit ≤3 g; actual-input database sum 1.49190 g). Other nutrients on the actual input basis: 0.321 g saturated fat; 1.4 mg cholesterol; 471 kcal; 35.5 g protein; 11.2 g fiber; 419 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Scrub potato, rinse whole tomato and peel/rinse onion. Dice potato small. Drain canned green beans and weigh 100 g solids; do not use a solids-plus-liquid nutrient entry for this amount.
2. Simmer potato and onion covered in the measured water until fully tender, adding plain water if necessary. Add chopped tomato, garlic powder, pepper and beans and heat through.
3. Stir in the measured whites and cook throughout to 160°F (71°C). Remove from heat; spoon the measured pasteurized plain skim yogurt onto the dish using clean utensils. Yogurt is assumed allowed under the new rule and listed for double-check; it is part of the fat total.
4. Eat the whole skillet plus the counted yogurt as ONE meal; no extra sauce, cheese or oil.

**A/B synthesis:** A baked-potato/no-spray egg-white ingredients + B loaded-potato and skim-yogurt sauce ideas, with counted canned bean side.

## C7-M4 — Sweet-and-sour rice noodles with egg-white ribbons

**Category:** meal · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 25 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Plain egg-free rice noodles, DRY | 75 | 20133 | 0.56 | 0.42000 |
| Pasteurized egg whites, BEFORE cooking | 180 | 01124 | 0.17 | 0.30600 |
| Whole carrot, RAW | 100 | 11124 | 0.24 | 0.24000 |
| Whole zucchini, RAW | 150 | 11477 | 0.32 | 0.48000 |
| Fresh ginger, scrubbed/peeled, RAW | 6 | 11216 | 0.75 | 0.04500 |
| Peeled garlic, RAW | 3 | 11215 | 0.50 | 0.01500 |
| Low-sodium shoyu, no sesame oil | 12 | 16424 | 0.30 | 0.03600 |
| Cider vinegar | 15 | 02048 | 0.00 | 0.00000 |
| White sugar | 8 | 19335 | 0.00 | 0.00000 |
| Plain cornstarch | 6 | 20027 | 0.05 | 0.00300 |
| Water retained in sauce | 130 | 14411 | 0.00 | 0.00000 |
- Screening cross-check for NDB 20133: max(input density, cooked NDB 20134 at 0.2 g fat/100 g × assumed cooked/dry yield 2.4). The table's contribution is the higher estimate, not necessarily the adjacent input-density product.

**Whole-serving estimates:** **1.54500 g screened total fat** (limit ≤3 g; actual-input database sum 1.54500 g). Other nutrients on the actual input basis: 0.297 g saturated fat; 0.0 mg cholesterol; 506 kcal; 28.2 g protein; 5.8 g fiber; 956 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Scrub carrot, zucchini and ginger; peel ginger if needed and peel/rinse garlic. Cut vegetables into thin strips; mince aromatics.
2. Cook all 75 g DRY rice noodles in extra potable water per package; drain and discard preparation water.
3. Mix cornstarch with 30 g of the listed water. Simmer carrot, zucchini, ginger and garlic with the other 100 g water until thoroughly tender. Add measured shoyu, vinegar and sugar; stir in slurry and bring sauce to a boil while stirring until thickened.
4. Add whites in a thin stream, stirring; cook the egg throughout to 160°F (71°C), then toss with all noodles and heat through. All sauce is included; no uncounted sesame oil or finishing herbs.

**A/B synthesis:** B sweet-and-sour cornstarch glaze and dry-noodle alternative + A no-oil vegetable cooking. Uses scrub-clean vegetables instead of cabbage/broccoli.

## C7-M5 — Creamy canned-spinach mushroom pasta

**Category:** meal · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 25 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Egg-free enriched pasta, DRY | 80 | 20120 | 1.51 | 1.86000 |
| Commercially canned spinach, DRAINED solids | 100 | 11461 | 0.50 | 0.50000 |
| Commercially canned mushrooms, DRAINED solids | 90 | 11264 | 0.29 | 0.26100 |
| Pasteurized ordinary skim milk | 180 | 01085 | 0.08 | 0.14400 |
| Cornstarch | 8 | 20027 | 0.05 | 0.00400 |
| Peeled garlic, RAW | 3 | 11215 | 0.50 | 0.01500 |
| Ground black pepper | 0.2 | 02030 | 3.26 | 0.00652 |
| Water retained in sauce | 50 | 14411 | 0.00 | 0.00000 |
- Screening cross-check for NDB 20120: max(input density, cooked NDB 20121 at 0.93 g fat/100 g × assumed cooked/dry yield 2.5). The table's contribution is the higher estimate, not necessarily the adjacent input-density product.

**Whole-serving estimates:** **2.79052 g screened total fat** (limit ≤3 g; actual-input database sum 2.13852 g). Other nutrients on the actual input basis: 0.444 g saturated fat; 3.6 mg cholesterol; 439 kcal; 21.2 g protein; 7.3 g fiber; 788 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Use commercially canned spinach and canned mushrooms, NOT fresh/frozen leafy spinach or fresh mushrooms. Drain separately, then weigh the listed solids. Peel/rinse/mince garlic.
2. Cook all 80 g DRY pasta in extra potable water; drain and discard preparation water.
3. Mix cornstarch with 40 g of the measured skim milk. Simmer garlic, canned spinach and mushrooms with 50 g listed water; add remaining 140 g milk and pepper. Stir in slurry, bring to a gentle boil and stir until thickened, following starch cooking directions.
4. Fold in all prepared pasta and heat through; no cream, cheese or extra topping.

**A/B synthesis:** A spinach-soup idea rebuilt WITHOUT spray, using the user’s explicit canned-produce exception; B cornstarch/skim-milk sauce and dry-starch accounting.

**Note:** Canned spinach/mushrooms are deliberately chosen; cooking fresh or frozen versions is not treated as permission under the scrub-clean produce rule.

## C7-M6 — Sweet-potato pinto rice bowl

**Category:** meal · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 35 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Sweet potato, RAW edible weight | 250 | 11507 | 0.05 | 0.12500 |
| Canned pinto beans, DRAINED and RINSED solids | 120 | 16345 | 0.97 | 1.16400 |
| White long-grain rice, DRY | 50 | 20044 | 0.66 | 0.42000 |
| No-salt canned tomatoes WITH juice | 150 | 11885 | 0.25 | 0.37500 |
| Peeled onion, RAW | 40 | 11282 | 0.10 | 0.04000 |
| Ground cumin | 0.5 | 02014 | 22.27 | 0.11135 |
| Paprika | 0.5 | 02028 | 12.89 | 0.06445 |
| Pasteurized bottled lime juice | 10 | 09161 | 0.23 | 0.02300 |
| Water for rice and topping | 250 | 14411 | 0.00 | 0.00000 |
- Screening cross-check for NDB 20044: max(input density, cooked NDB 20045 at 0.28 g fat/100 g × assumed cooked/dry yield 3). The table's contribution is the higher estimate, not necessarily the adjacent input-density product.

**Whole-serving estimates:** **2.32280 g screened total fat** (limit ≤3 g; actual-input database sum 2.23280 g). Other nutrients on the actual input basis: unknown g saturated fat; 0.0 mg cholesterol; 583 kcal; 17.7 g protein; unknown g fiber; 424 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Scrub sweet potato; dice. Peel/rinse/chop onion. Drain and rinse commercially canned pinto beans; weigh 120 g SOLIDS after draining, matched to 16345. Do not substitute raw dry kidney beans.
2. Cook all 50 g DRY rice with 160 g of listed water per package. Simmer sweet potato and onion with remaining 90 g water, canned tomatoes WITH juice, cumin and paprika until sweet potato is fully tender; add only potable water if needed.
3. Stir in measured canned-bean solids and bottled lime and simmer until hot throughout. Serve the entire topping over ALL prepared rice as one meal; no tortillas, oil, avocado or extra sauce.

**A/B synthesis:** A sweet-potato/bean/tomato mains + B rice/bean serving corrections. Uses a matching canned-drained bean proxy, not dry-to-cooked dilution.

## C7-M7 — Apple-cinnamon farina breakfast

**Category:** meal · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 25 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| 10-minute enriched Cream of Wheat/farina, DRY | 50 | 08102 | 1.50 | 0.75000 |
| Pasteurized ordinary skim milk | 250 | 01085 | 0.08 | 0.20000 |
| Whole apple WITH skin, RAW edible weight | 180 | 09003 | 0.17 | 0.30600 |
| White sugar | 10 | 19335 | 0.00 | 0.00000 |
| Ground cinnamon | 0.8 | 02010 | 1.24 | 0.00992 |
| Water | 200 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **1.26592 g screened total fat** (limit ≤3 g; actual-input database sum 1.26592 g). Other nutrients on the actual input basis: 0.312 g saturated fat; 5.0 mg cholesterol; 404 kcal; 14.2 g protein; 6.6 g fiber; 118 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Scrub whole apple before coring; weigh 180 g edible flesh WITH skin and dice.
2. Simmer apple and cinnamon in the measured water until tender. Add milk and measured sugar, then whisk in all 50 g DRY farina slowly.
3. Cook fully according to the 10-minute cereal package, stirring and adding potable water only if needed. No raw flour/batter tasting or extra toppings. Eat the entire bowl as one breakfast.

**A/B synthesis:** A baked-apple/cinnamon approach + B hot refined-cereal research; uses dry cereal rather than a variable cooked density.

## C7-M8 — Peach-yogurt crunch breakfast with apple

**Category:** meal · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 10 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Pasteurized plain NONFAT Greek yogurt | 250 | 01256 | 0.39 | 0.97500 |
| Canned peaches in juice, solids AND liquid | 200 | 09238 | 0.03 | 0.06000 |
| Plain packaged cornflakes, weighed DRY | 35 | 08020 | 0.40 | 0.14000 |
| Whole apple WITH skin, RAW edible weight | 150 | 09003 | 0.17 | 0.25500 |

**Whole-serving estimates:** **1.43000 g screened total fat** (limit ≤3 g; actual-input database sum 1.43000 g). Other nutrients on the actual input basis: 0.383 g saturated fat; 12.5 mg cholesterol; 438 kcal; 29.8 g protein; 7.4 g fiber; 355 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Scrub the whole apple before coring/cutting, then weigh 150 g edible apple WITH skin. No fresh berries or pre-cut produce.
2. Using clean utensils, place measured pasteurized nonfat Greek yogurt in a bowl. Add ALL 200 g canned peaches INCLUDING the measured packing juice and 35 g plain packaged cornflakes.
3. Serve with the counted apple as part of this breakfast. Eat promptly or keep at or below 40°F (4°C); this cold assembly is allowed by the new project assumptions, not an independent clinical clearance.

**A/B synthesis:** A yogurt/fruit label research + B generic Greek-yogurt and cereal data. The former 170 g yogurt failure at .50 g no longer applies to a whole ≤3 g meal.

**Note:** Milk/cultures and packaged cereal are assumed allowed and included on the double-check list; no blanket live-culture prohibition.

## C7-M9 — Portable lemon pasta, pinto and cucumber lunch

**Category:** meal · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 25 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Egg-free enriched pasta, DRY | 60 | 20120 | 1.51 | 1.39500 |
| Canned pinto beans, DRAINED/RINSED solids | 100 | 16345 | 0.97 | 0.97000 |
| Whole cucumber WITH peel, RAW | 100 | 11205 | 0.11 | 0.11000 |
| Whole tomato, RAW | 100 | 11529 | 0.20 | 0.20000 |
| Pasteurized plain SKIM yogurt | 60 | 01118 | 0.18 | 0.10800 |
| Pasteurized bottled lemon juice | 10 | 09153 | 0.07 | 0.00700 |
| Garlic powder | 0.5 | 02020 | 0.73 | 0.00365 |
| Black pepper | 0.2 | 02030 | 3.26 | 0.00652 |
| Water for seasoning slurry | 20 | 14411 | 0.00 | 0.00000 |
- Screening cross-check for NDB 20120: max(input density, cooked NDB 20121 at 0.93 g fat/100 g × assumed cooked/dry yield 2.5). The table's contribution is the higher estimate, not necessarily the adjacent input-density product.

**Whole-serving estimates:** **2.80017 g screened total fat** (limit ≤3 g; actual-input database sum 2.31117 g). Other nutrients on the actual input basis: unknown g saturated fat; 1.2 mg cholesterol; 410 kcal; 20.0 g protein; unknown g fiber; 272 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Cook all 60 g DRY pasta in extra potable water; drain and discard cooking water. Cool promptly in a shallow clean container and refrigerate; do not leave cooked starch at room temperature.
2. Scrub cucumber and rinse whole tomato under running water before cutting. Use 100 g cucumber WITH peel and 100 g tomato; no salad-bar, deli or pre-cut produce. Drain/rinse canned pinto beans, then weigh 100 g drained solids.
3. Simmer the measured 20 g water with garlic powder and pepper; cool promptly. Whisk with the measured pasteurized skim yogurt and bottled lemon. Toss with ALL prepared pasta, beans and diced vegetables.
4. Pack the entire meal in a clean sealed container with ice packs; maintain at or below 40°F (4°C). No raw herbs or extra dressing. If reliable cold holding is unavailable, choose a freshly cooked meal instead; there is no shelf-stability claim.

**A/B synthesis:** B measured yogurt dressing/counted bean dippers + C portable lunch assignment; scrub-clean cucumber/tomato now replace raw lettuce/cabbage/herb wraps.

**Note:** Cooking/cooling time is approximate; allow adequate chilling before transport. Use within the treating center’s leftover limits; conservative project default is within 24 h after preparation.

## C7-M10 — Canned-mushroom gravy potato and egg-white supper

**Category:** meal · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 30 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Potato with skin, RAW edible weight | 350 | 11352 | 0.09 | 0.31500 |
| Canned mushrooms, DRAINED solids | 120 | 11264 | 0.29 | 0.34800 |
| Peeled onion, RAW | 70 | 11282 | 0.10 | 0.07000 |
| Pasteurized ordinary skim milk | 200 | 01085 | 0.08 | 0.16000 |
| Cornstarch | 10 | 20027 | 0.05 | 0.00500 |
| Pasteurized egg whites, BEFORE cooking | 180 | 01124 | 0.17 | 0.30600 |
| Black pepper | 0.3 | 02030 | 3.26 | 0.00978 |
| Water retained in skillet/gravy | 150 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **1.21378 g screened total fat** (limit ≤3 g; actual-input database sum 1.21378 g). Other nutrients on the actual input basis: 0.280 g saturated fat; 4.0 mg cholesterol; 528 kcal; 36.6 g protein; 11.6 g fiber; 924 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Scrub potato and dice. Peel/rinse/chop onion. Drain commercial canned mushrooms, then weigh 120 g solids; do not substitute raw mushrooms into this recipe.
2. Simmer potato and onion covered with 100 g listed water until potato is fully tender. Add mushrooms and pepper. Whisk cornstarch into 50 g cold milk; stir into skillet with remaining 150 g milk and 50 g water and gently boil, stirring until thickened.
3. Pour measured whites slowly into the simmering gravy while stirring; continue until every part of egg reaches 160°F (71°C). Eat ALL potato, mushrooms and sauce as one meal; no extra butter, bread or cheese.

**A/B synthesis:** B mushroom/onion gravies + A/C potato and egg-white main components, combined and calculated as one plate.

## C7-S1 — Warm apple-vanilla skim pudding

**Category:** snack · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 20 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Whole apple WITH skin, RAW edible weight | 120 | 09003 | 0.17 | 0.20400 |
| Pasteurized ordinary skim milk | 150 | 01085 | 0.08 | 0.12000 |
| Cornstarch | 8 | 20027 | 0.05 | 0.00400 |
| White sugar | 6 | 19335 | 0.00 | 0.00000 |
| Vanilla extract | 1 | 02050 | 0.06 | 0.00060 |
| Ground cinnamon | 0.3 | 02010 | 1.24 | 0.00372 |
| Water | 30 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **0.33232 g screened total fat** (limit ≤1 g; actual-input database sum 0.33232 g). Other nutrients on the actual input basis: 0.119 g saturated fat; 3.0 mg cholesterol; 171 kcal; 5.4 g protein; 3.1 g fiber; 66 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Scrub/cut/core apple and weigh 120 g edible WITH skin. Simmer with 30 g water and cinnamon until tender.
2. Whisk cornstarch into measured cold skim milk, stir into apple with sugar and vanilla, then bring to a gentle boil and stir for 1 minute until thickened. Eat the whole recipe as one snack; no topping.

**A/B synthesis:** A baked apples + D/B skim-starch pudding technique, counted as one ≤1 g snack.

## C7-S2 — Cucumber sticks with counted lemon-yogurt dip

**Category:** snack · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 10 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Whole cucumber WITH peel, RAW | 150 | 11205 | 0.11 | 0.16500 |
| Pasteurized plain SKIM yogurt | 100 | 01118 | 0.18 | 0.18000 |
| Pasteurized bottled lemon juice | 8 | 09153 | 0.07 | 0.00560 |
| Garlic powder | 0.4 | 02020 | 0.73 | 0.00292 |
| Black pepper | 0.1 | 02030 | 3.26 | 0.00326 |
| Water for seasoning | 15 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **0.35678 g screened total fat** (limit ≤1 g; actual-input database sum 0.35678 g). Other nutrients on the actual input basis: 0.176 g saturated fat; 2.0 mg cholesterol; 81 kcal; 6.8 g protein; 0.9 g fiber; 83 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Scrub whole cucumber before slicing into sticks; weigh 150 g WITH peel. No pre-cut deli vegetables.
2. Simmer 15 g water, garlic powder and pepper together, then cool promptly. Whisk with measured pasteurized skim yogurt and bottled lemon using clean utensils.
3. Eat ALL dip with ALL sticks as one snack. Keep at or below 40°F (4°C) and eat promptly; no uncounted crackers or chips.

**A/B synthesis:** B counted-dipper snack and skim-yogurt sauce + updated scrub-clean cucumber allowance.

## C7-S3 — Cinnamon-peach nonfat yogurt dessert

**Category:** dessert · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 15 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Pasteurized plain NONFAT Greek yogurt | 150 | 01256 | 0.39 | 0.58500 |
| Canned peaches in juice, solids AND liquid | 160 | 09238 | 0.03 | 0.04800 |
| Ground cinnamon | 0.3 | 02010 | 1.24 | 0.00372 |
| White sugar | 5 | 19335 | 0.00 | 0.00000 |

**Whole-serving estimates:** **0.63672 g screened total fat** (limit ≤1 g; actual-input database sum 0.63672 g). Other nutrients on the actual input basis: 0.183 g saturated fat; 7.5 mg cholesterol; 179 kcal; 16.3 g protein; 2.2 g fiber; 60 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Put ALL 160 g canned peaches INCLUDING their measured juice in a clean small saucepan with cinnamon and sugar; simmer until hot and cinnamon has cooked in.
2. Cool promptly in a shallow covered container under refrigeration, then fold into 150 g pasteurized nonfat Greek yogurt. Eat the entire recipe as one dessert; no granola, berries or extra topping.

**A/B synthesis:** A/B yogurt-and-canned-fruit research; portion at ≤1 g dessert budget, not the old .50 g screen.

## C7-S4 — Garlic-paprika potato wedges with counted tomato dip

**Category:** snack · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 35 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Whole potato with skin, RAW edible weight | 180 | 11352 | 0.09 | 0.16200 |
| No-salt canned tomatoes WITH juice | 60 | 11885 | 0.25 | 0.15000 |
| Paprika | 0.5 | 02028 | 12.89 | 0.06445 |
| Garlic powder | 0.5 | 02020 | 0.73 | 0.00365 |
| Cider vinegar | 5 | 02048 | 0.00 | 0.00000 |
| White sugar | 3 | 19335 | 0.00 | 0.00000 |
| Water retained in dip | 30 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **0.38010 g screened total fat** (limit ≤1 g; actual-input database sum 0.38010 g). Other nutrients on the actual input basis: 0.077 g saturated fat; 0.0 mg cholesterol; 164 kcal; 4.3 g protein; 5.1 g fiber; 19 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Scrub whole potato before weighing/cutting 180 g RAW wedges. Steam in extra potable preparation water until just tender; discard steaming water. Place on parchment with measured paprika and garlic powder and bake at 400°F (205°C) until fully tender and edges dry, about 15–25 minutes; no oil/spray or seasoning afterward.
2. Simmer canned tomatoes INCLUDING juice with listed water, vinegar and sugar until thick enough to dip. Eat ALL wedges with ALL dip as one snack; no extra ketchup. Untested texture will differ from fried chips.

**A/B synthesis:** B savory oven snacks and A tomato/no-oil base; dippers and dip counted together.

## C7-R1 — Scrub-clean cucumber-tomato vinegar salad

**Category:** side · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 15 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Whole cucumber WITH peel, RAW | 150 | 11205 | 0.11 | 0.16500 |
| Whole tomato, RAW | 120 | 11529 | 0.20 | 0.24000 |
| Peeled onion, RAW | 20 | 11282 | 0.10 | 0.02000 |
| Cider vinegar | 15 | 02048 | 0.00 | 0.00000 |
| White sugar | 3 | 19335 | 0.00 | 0.00000 |
| Black pepper | 0.1 | 02030 | 3.26 | 0.00326 |
| Water | 15 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **0.42826 g screened total fat** (limit ≤1 g; actual-input database sum 0.42826 g). Other nutrients on the actual input basis: 0.099 g saturated fat; 0.0 mg cholesterol; 67 kcal; 2.3 g protein; 2.6 g fiber; 11 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Scrub whole cucumber, rinse/rub whole tomato and peel/rinse onion before cutting. Weigh the stated edible amounts; use no deli/pre-cut salad.
2. Simmer the measured water with black pepper and sugar, then cool promptly. Toss with measured vinegar and sliced cucumber, tomato and onion. Eat the whole portion as one side; no leafy herbs or extra dressing.
3. Keep at or below 40°F (4°C) until eaten. Add this entire side’s fat to any main/sauce before comparing the whole plate with 3 g.

**A/B synthesis:** C’s original cucumber-tomato side + A scrub-clean tomato research, with exact B-style gram-counted dressing.

**Note:** Raw peeled onion is assumed allowed under E9; confirm care-team handling/tolerance.

## C7-R2 — Apple-carrot yogurt slaw without cabbage

**Category:** side · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 15 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Whole apple WITH skin, RAW | 100 | 09003 | 0.17 | 0.17000 |
| Whole carrot, RAW | 80 | 11124 | 0.24 | 0.19200 |
| Pasteurized plain SKIM yogurt | 40 | 01118 | 0.18 | 0.07200 |
| Pasteurized bottled lemon juice | 10 | 09153 | 0.07 | 0.00700 |
| Ground cinnamon | 0.2 | 02010 | 1.24 | 0.00248 |
| Water for cinnamon | 15 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **0.44348 g screened total fat** (limit ≤1 g; actual-input database sum 0.44348 g). Other nutrients on the actual input basis: 0.107 g saturated fat; 0.8 mg cholesterol; 109 kcal; 3.3 g protein; 4.8 g fiber; 90 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Scrub whole apple and carrot; core apple before weighing. Grate or finely cut the measured RAW apple and carrot on clean equipment. No cabbage or fresh herbs.
2. Simmer measured cinnamon in 15 g water, then cool promptly. Whisk with the measured pasteurized skim yogurt and bottled lemon; fold into the grated produce.
3. Eat the entire slaw as one side; refrigerate at or below 40°F (4°C) until serving. Yogurt is assumed allowed and listed for double-check. Do not add raisins, seeds or extra sauce without re-summing.

**A/B synthesis:** A scrub-clean apple/carrot ideas + B plain-skim-yogurt dressing technique; no difficult-to-clean cabbage.

## C7-R3 — Zucchini-cucumber ribbons with lemon-basil dressing

**Category:** side · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 15 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Whole zucchini WITH skin, RAW | 150 | 11477 | 0.32 | 0.48000 |
| Whole cucumber WITH peel, RAW | 100 | 11205 | 0.11 | 0.11000 |
| Pasteurized bottled lemon juice | 15 | 09153 | 0.07 | 0.01050 |
| Peeled garlic, RAW | 2 | 11215 | 0.50 | 0.01000 |
| DRIED basil, not fresh | 0.3 | 02003 | 4.07 | 0.01221 |
| Black pepper | 0.1 | 02030 | 3.26 | 0.00326 |
| Water for aromatics | 20 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **0.62597 g screened total fat** (limit ≤1 g; actual-input database sum 0.62597 g). Other nutrients on the actual input basis: 0.177 g saturated fat; 0.0 mg cholesterol; 47 kcal; 2.7 g protein; 2.3 g fiber; 19 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Scrub whole zucchini and cucumber before using a clean peeler to cut ribbons. Keep all measured edible ribbons/small pieces. Peel/rinse garlic and mince.
2. Simmer garlic, dried basil and pepper in the listed water until garlic is cooked. Cool promptly, then mix with the measured pasteurized bottled lemon.
3. Toss all dressing with all ribbons and serve as one side. No fresh basil garnish. Hold cold at or below 40°F (4°C) if not eaten immediately.

**A/B synthesis:** A tomato-zucchini salsa direction + B oil-free acid/herb dressing, using dried instead of fresh basil.

## C7-R4 — Beet-tomato balsamic salad

**Category:** side · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 15 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Whole beet, RAW edible weight after trimming/peeling | 120 | 11080 | 0.17 | 0.20400 |
| Whole tomato, RAW | 100 | 11529 | 0.20 | 0.20000 |
| Balsamic vinegar | 15 | 02069 | 0.00 | 0.00000 |
| Pasteurized bottled lemon juice | 5 | 09153 | 0.07 | 0.00350 |
| Ground cumin | 0.1 | 02014 | 22.27 | 0.02227 |
| Water for cumin | 15 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **0.42977 g screened total fat** (limit ≤1 g; actual-input database sum 0.42977 g). Other nutrients on the actual input basis: 0.063 g saturated fat; unknown mg cholesterol; 84 kcal; 2.9 g protein; unknown g fiber; 104 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Scrub whole beet thoroughly before trimming/peeling, then weigh 120 g edible beet. Rinse/rub tomato and weigh 100 g. Finely grate beet and dice tomato with clean utensils.
2. Simmer measured cumin in 15 g water, then cool promptly. Mix with measured balsamic vinegar and pasteurized bottled lemon; toss with all beet and tomato.
3. Eat all as one side; keep cold at or below 40°F (4°C). This uses the explicit scrub-clean beet allowance, not an exception for raw leafy greens.

**A/B synthesis:** A beet-apple side adapted to scrubbable tomato + B counted balsamic/cumin dressing.

## C7-R5 — Single-portion creamy lemon-garlic dressing

**Category:** condiment · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 10 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Pasteurized plain SKIM yogurt | 30 | 01118 | 0.18 | 0.05400 |
| Pasteurized ordinary skim milk | 5 | 01085 | 0.08 | 0.00400 |
| Pasteurized bottled lemon juice | 5 | 09153 | 0.07 | 0.00350 |
| Garlic powder | 0.2 | 02020 | 0.73 | 0.00146 |
| Onion powder | 0.2 | 02026 | 1.04 | 0.00208 |
| Black pepper | 0.05 | 02030 | 3.26 | 0.00163 |
| Water for seasoning | 5 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **0.06667 g screened total fat** (limit ≤1 g; actual-input database sum 0.06667 g). Other nutrients on the actual input basis: 0.041 g saturated fat; 0.7 mg cholesterol; 21 kcal; 2.0 g protein; 0.1 g fiber; 27 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Simmer listed water, garlic powder, onion powder and pepper together in a small microwave-safe cup or pan; if microwaving, cover/vent and take care with hot liquid. Cool promptly.
2. Whisk all cooled seasoning with measured pasteurized skim yogurt, skim milk and bottled lemon. The WHOLE batch, about 45 g before losses, is one dressing portion.
3. No salad, potato, crackers or dippers are included in this condiment’s figure. Weigh/add their fat separately for the entire plate; keep dressing cold at or below 40°F (4°C).

**A/B synthesis:** B ranch/lemon-dill sauce research, without fresh herbs and with a counted full portion.

## C7-R6 — Single-portion orange-ginger vinaigrette without oil

**Category:** condiment · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 10 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Commercially PASTEURIZED carton orange juice | 20 | 09209 | 0.12 | 0.02400 |
| Cider vinegar | 10 | 02048 | 0.00 | 0.00000 |
| White sugar | 3 | 19335 | 0.00 | 0.00000 |
| Cornstarch | 1 | 20027 | 0.05 | 0.00050 |
| Scrubbed/peeled fresh ginger, RAW | 1 | 11216 | 0.75 | 0.00750 |
| Water | 15 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **0.03200 g screened total fat** (limit ≤1 g; actual-input database sum 0.03200 g). Other nutrients on the actual input basis: 0.005 g saturated fat; 0.0 mg cholesterol; 28 kcal; 0.2 g protein; 0.1 g fiber; 2 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Scrub/peel ginger and grate the exact measured amount. Mix cornstarch with the listed cold water.
2. Combine measured pasteurized orange juice, vinegar, sugar and ginger in a small pan. Stir in slurry and bring to a boil, stirring until starch thickens and ginger is heated through. Cool promptly using clean covered equipment.
3. The entire batch, about 50 g before losses, is ONE dressing portion. No produce or dippers are counted; add them to calculate the whole plate. Keep at or below 40°F (4°C); not shelf-stable or home-canned.

**A/B synthesis:** B citrus-ginger vinaigrette and cornstarch-for-body technique, using pasteurized juice instead of oil.

## C7-V6-B1r — Small potato-tomato egg-white side

**Category:** side · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 40 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Potato WITH skin, weighed AFTER fresh baking | 120 | 11674 | 0.13 | 0.15600 |
| Verified pasteurized egg whites, weighed BEFORE cooking | 80 | 01124 | 0.17 | 0.13600 |
| Tomatoes, red, ripe, raw, year round average; weighed RAW after washing/trimming | 60 | 11529 | 0.20 | 0.12000 |
| Onions, raw; peeled/rinsed, RAW edible input | 20 | 11282 | 0.10 | 0.02000 |
| Garlic, raw; peeled/rinsed, RAW edible input | 2 | 11215 | 0.50 | 0.01000 |
| Spices, pepper, black; packaged DRIED seasoning | 0.3 | 02030 | 3.26 | 0.00978 |
| Potable water retained in dish; see starch preparation water note | 20 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **0.45178 g screened total fat** (limit ≤1 g; actual-input database sum 0.45178 g). Other nutrients on the actual input basis: 0.072 g saturated fat; 0.0 mg cholesterol; 176 kcal; 12.6 g protein; 3.8 g fiber; 150 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Use the exact ingredient table below rather than the historical v6 method. Wash hands/equipment. Wash whole unblemished produce under running water before cutting; scrub firm surfaces, gently rub delicate skins, peel/rinse onion/garlic, scrub/peel ginger and peel orange before weighing edible segments. Core pear/apple. All listed vegetables/fruit are weighed RAW except the explicitly baked potato/canned ingredients. No fresh leafy herbs or excluded fresh/frozen produce.
2. Scrub and freshly bake a whole potato WITHOUT oil, butter or spray until tender; weigh the stated edible potato portion AFTER baking. Extra potato is not part of this serving.
3. Chop/grate the listed solid produce small. In a saucepan combine ALL measured produce (including any baked potato/canned ingredients), the listed water, all dried seasonings, measured juice/vinegar, sugar/vanilla if listed. Simmer gently, stirring, until vegetables/fruit are tender; add only potable water if needed to prevent scorching. Keep all measured seasonings/liquid in the dish except evaporation.
4. Stir in ALL measured pasteurized egg whites and cook until the egg reaches at least 160°F (71°C) throughout, checking with a thermometer; time/color is not sufficient. No uncooked egg finisher.
5. Eat the ENTIRE recipe as one side/snack portion, with no extra garnish or sauce. These retained small original portions are not all complete meals. Add its full screened fat to other components before comparing the complete plate with 3 g. Serve promptly; follow the shared ≤40°F refrigeration/2-hour (1-hour hot weather)/2-day leftover and 165°F reheat guidance. No transport, shelf-stability or clinical clearance is claimed.

**A/B synthesis:** Revision of C-B1r-N from C v6; original A ingredient research + B portion/state corrections. This is a new weighed formulation, not a retroactive approval of v6.

**Note:** Replaces C-B1r-N. Changes: same weighed formulation; current-rules state/handling clarification. All original v6 files stay historical.

## C7-V6-B2r — Warm apple-skim snack bowl

**Category:** snack · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 40 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Apples, raw, with skin; weighed RAW after washing/trimming | 100 | 09003 | 0.17 | 0.17000 |
| Pasteurized ordinary skim milk | 150 | 01085 | 0.08 | 0.12000 |
| Sugars, granulated | 10 | 19335 | 0.00 | 0.00000 |
| Spices, cinnamon, ground; packaged DRIED seasoning | 1 | 02010 | 1.24 | 0.01240 |
| Potable water retained in dish; see starch preparation water note | 50 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **0.30240 g screened total fat** (limit ≤1 g; actual-input database sum 0.30240 g). Other nutrients on the actual input basis: 0.115 g saturated fat; 3.0 mg cholesterol; 144 kcal; 5.4 g protein; 2.9 g fiber; 66 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Use the exact ingredient table below rather than the historical v6 method. Wash hands/equipment. Wash whole unblemished produce under running water before cutting; scrub firm surfaces, gently rub delicate skins, peel/rinse onion/garlic, scrub/peel ginger and peel orange before weighing edible segments. Core pear/apple. All listed vegetables/fruit are weighed RAW except the explicitly baked potato/canned ingredients. No fresh leafy herbs or excluded fresh/frozen produce.
2. Chop/grate the listed solid produce small. In a saucepan combine ALL measured produce (including any baked potato/canned ingredients), the listed water, all dried seasonings, measured juice/vinegar, sugar/vanilla if listed. Simmer gently, stirring, until vegetables/fruit are tender; add only potable water if needed to prevent scorching. Keep all measured seasonings/liquid in the dish except evaporation.
3. Stir in ALL measured pasteurized skim milk and heat through gently, stirring; avoid hard boiling with citrus, which can curdle milk. Separation is a texture issue, not an approved ingredient change.
4. Eat the ENTIRE recipe as one side/snack portion, with no extra garnish or sauce. These retained small original portions are not all complete meals. Add its full screened fat to other components before comparing the complete plate with 3 g. Serve promptly; follow the shared ≤40°F refrigeration/2-hour (1-hour hot weather)/2-day leftover and 165°F reheat guidance. No transport, shelf-stability or clinical clearance is claimed.

**A/B synthesis:** Revision of C-B2r-N from C v6; original A ingredient research + B portion/state corrections. This is a new weighed formulation, not a retroactive approval of v6.

**Note:** Replaces C-B2r-N. Changes: same weighed formulation; current-rules state/handling clarification. All original v6 files stay historical.

## C7-V6-B3r — Warm canned-peach vanilla skim cup

**Category:** snack · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 40 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Commercially canned peaches in juice, SOLIDS AND LIQUID | 80 | 09238 | 0.03 | 0.02400 |
| Pasteurized ordinary skim milk | 150 | 01085 | 0.08 | 0.12000 |
| Sugars, granulated | 10 | 19335 | 0.00 | 0.00000 |
| Vanilla extract | 1 | 02050 | 0.06 | 0.00060 |
| Potable water retained in dish; see starch preparation water note | 30 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **0.14460 g screened total fat** (limit ≤1 g; actual-input database sum 0.14460 g). Other nutrients on the actual input basis: 0.087 g saturated fat; 3.0 mg cholesterol; 128 kcal; 5.6 g protein; 1.0 g fiber; 68 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Use the exact ingredient table below rather than the historical v6 method. Wash hands/equipment. Wash whole unblemished produce under running water before cutting; scrub firm surfaces, gently rub delicate skins, peel/rinse onion/garlic, scrub/peel ginger and peel orange before weighing edible segments. Core pear/apple. All listed vegetables/fruit are weighed RAW except the explicitly baked potato/canned ingredients. No fresh leafy herbs or excluded fresh/frozen produce.
2. Use intact commercially canned products. Drain canned spinach/green beans/mushrooms and weigh the stated SOLIDS; retain the stated packing liquid for tomatoes/peaches. Canned peaches replace all berries. No fresh/frozen equivalent is an approved substitution.
3. Chop/grate the listed solid produce small. In a saucepan combine ALL measured produce (including any baked potato/canned ingredients), the listed water, all dried seasonings, measured juice/vinegar, sugar/vanilla if listed. Simmer gently, stirring, until vegetables/fruit are tender; add only potable water if needed to prevent scorching. Keep all measured seasonings/liquid in the dish except evaporation.
4. Stir in ALL measured pasteurized skim milk and heat through gently, stirring; avoid hard boiling with citrus, which can curdle milk. Separation is a texture issue, not an approved ingredient change.
5. Mash the entire portion using clean utensils to the desired puree/mash texture; do not add uncounted milk, cream or topping.
6. Eat the ENTIRE recipe as one side/snack portion, with no extra garnish or sauce. These retained small original portions are not all complete meals. Add its full screened fat to other components before comparing the complete plate with 3 g. Serve promptly; follow the shared ≤40°F refrigeration/2-hour (1-hour hot weather)/2-day leftover and 165°F reheat guidance. No transport, shelf-stability or clinical clearance is claimed.

**A/B synthesis:** Revision of C-B3r-N from C v6; original A ingredient research + B portion/state corrections. This is a new weighed formulation, not a retroactive approval of v6.

**Note:** Replaces C-B3r-N. Changes: 09316 → 09238, 80 g. All original v6 files stay historical.

## C7-V6-D1r — Tomato rice with dried basil

**Category:** side · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 40 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| White long-grain rice, DRY | 25 | 20044 | 0.66 | 0.21000 |
| Tomatoes, red, ripe, canned, packed in tomato juice, no salt added | 80 | 11885 | 0.25 | 0.20000 |
| Pasteurized ordinary skim milk | 40 | 01085 | 0.08 | 0.03200 |
| Packaged DRIED basil; no fresh basil | 0.3 | 02003 | 4.07 | 0.01221 |
| Spices, garlic powder; packaged DRIED seasoning | 0.5 | 02020 | 0.73 | 0.00365 |
| Spices, pepper, black; packaged DRIED seasoning | 0.2 | 02030 | 3.26 | 0.00652 |
| Potable water retained in dish; see starch preparation water note | 50 | 14411 | 0.00 | 0.00000 |
- Screening cross-check for NDB 20044: max(input density, cooked NDB 20045 at 0.28 g fat/100 g × assumed cooked/dry yield 3). The table's contribution is the higher estimate, not necessarily the adjacent input-density product.

**Whole-serving estimates:** **0.46438 g screened total fat** (limit ≤1 g; actual-input database sum 0.41938 g). Other nutrients on the actual input basis: 0.105 g saturated fat; 0.8 mg cholesterol; 121 kcal; 3.9 g protein; 2.1 g fiber; 29 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Use the exact ingredient table below rather than the historical v6 method. Wash hands/equipment. Wash whole unblemished produce under running water before cutting; scrub firm surfaces, gently rub delicate skins, peel/rinse onion/garlic, scrub/peel ginger and peel orange before weighing edible segments. Core pear/apple. All listed vegetables/fruit are weighed RAW except the explicitly baked potato/canned ingredients. No fresh leafy herbs or excluded fresh/frozen produce.
2. Cook the ENTIRE listed DRY rice/noodles/couscous fully according to its package using EXTRA potable preparation water; do not merely moisten dry noodles. Drain only excess preparation water, retaining all prepared starch for this portion. The separately listed water is for the sauce/simmer and is retained except evaporation. No oil, butter, salt or seasoning packet added. No assumed finished serving weight.
3. Use intact commercially canned products. Drain canned spinach/green beans/mushrooms and weigh the stated SOLIDS; retain the stated packing liquid for tomatoes/peaches. Canned peaches replace all berries. No fresh/frozen equivalent is an approved substitution.
4. Chop/grate the listed solid produce small. In a saucepan combine ALL measured produce (including any baked potato/canned ingredients), the listed water, all dried seasonings, measured juice/vinegar, sugar/vanilla if listed. Simmer gently, stirring, until vegetables/fruit are tender; add only potable water if needed to prevent scorching. Keep all measured seasonings/liquid in the dish except evaporation.
5. Stir in ALL measured pasteurized skim milk and heat through gently, stirring; avoid hard boiling with citrus, which can curdle milk. Separation is a texture issue, not an approved ingredient change.
6. Fold in ALL prepared starch, including all small pieces, and heat through. Zucchini/couscous and zucchini/noodles are bowls, not lettuce or cabbage wrappers.
7. Eat the ENTIRE recipe as one side/snack portion, with no extra garnish or sauce. These retained small original portions are not all complete meals. Add its full screened fat to other components before comparing the complete plate with 3 g. Serve promptly; follow the shared ≤40°F refrigeration/2-hour (1-hour hot weather)/2-day leftover and 165°F reheat guidance. No transport, shelf-stability or clinical clearance is claimed.

**A/B synthesis:** Revision of C-D1r-N from C v6; original A ingredient research + B portion/state corrections. This is a new weighed formulation, not a retroactive approval of v6.

**Note:** Replaces C-D1r-N. Changes: 20445 cooked input replaced by 25 g DRY 20044; not a measured yield conversion; 02044 → 02003, 0.3 g. All original v6 files stay historical.

## C7-V6-D2r — Potato-zucchini side soup with dried parsley

**Category:** side · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 40 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Potatoes, flesh and skin, raw; weighed RAW after washing/trimming | 100 | 11352 | 0.09 | 0.09000 |
| Whole zucchini WITH skin, RAW; replaces cauliflower | 70 | 11477 | 0.32 | 0.22400 |
| Pasteurized ordinary skim milk | 100 | 01085 | 0.08 | 0.08000 |
| Onions, raw; peeled/rinsed, RAW edible input | 20 | 11282 | 0.10 | 0.02000 |
| Garlic, raw; peeled/rinsed, RAW edible input | 2 | 11215 | 0.50 | 0.01000 |
| Packaged DRIED parsley; no fresh parsley | 0.2 | 02029 | 5.48 | 0.01096 |
| Spices, pepper, black; packaged DRIED seasoning | 0.3 | 02030 | 3.26 | 0.00978 |
| Potable water retained in dish; see starch preparation water note | 100 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **0.44474 g screened total fat** (limit ≤1 g; actual-input database sum 0.44474 g). Other nutrients on the actual input basis: 0.157 g saturated fat; 2.0 mg cholesterol; 135 kcal; 6.7 g protein; 3.3 g fiber; 60 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Use the exact ingredient table below rather than the historical v6 method. Wash hands/equipment. Wash whole unblemished produce under running water before cutting; scrub firm surfaces, gently rub delicate skins, peel/rinse onion/garlic, scrub/peel ginger and peel orange before weighing edible segments. Core pear/apple. All listed vegetables/fruit are weighed RAW except the explicitly baked potato/canned ingredients. No fresh leafy herbs or excluded fresh/frozen produce.
2. Chop/grate the listed solid produce small. In a saucepan combine ALL measured produce (including any baked potato/canned ingredients), the listed water, all dried seasonings, measured juice/vinegar, sugar/vanilla if listed. Simmer gently, stirring, until vegetables/fruit are tender; add only potable water if needed to prevent scorching. Keep all measured seasonings/liquid in the dish except evaporation.
3. Stir in ALL measured pasteurized skim milk and heat through gently, stirring; avoid hard boiling with citrus, which can curdle milk. Separation is a texture issue, not an approved ingredient change.
4. Mash the entire portion using clean utensils to the desired puree/mash texture; do not add uncounted milk, cream or topping.
5. Eat the ENTIRE recipe as one side/snack portion, with no extra garnish or sauce. These retained small original portions are not all complete meals. Add its full screened fat to other components before comparing the complete plate with 3 g. Serve promptly; follow the shared ≤40°F refrigeration/2-hour (1-hour hot weather)/2-day leftover and 165°F reheat guidance. No transport, shelf-stability or clinical clearance is claimed.

**A/B synthesis:** Revision of C-D2r-N from C v6; original A ingredient research + B portion/state corrections. This is a new weighed formulation, not a retroactive approval of v6.

**Note:** Replaces C-D2r-N. Changes: 11135 → 11477, 70 g; 11297 → 02029, 0.2 g. All original v6 files stay historical.

## C7-V6-D3r — Ginger-lime canned-mushroom potato side

**Category:** side · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 40 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Potato WITH skin, weighed AFTER fresh baking | 100 | 11674 | 0.13 | 0.13000 |
| Canned no-salt green beans, DRAINED solids; replaces broccoli | 40 | 11729 | 0.46 | 0.18400 |
| Canned mushrooms, DRAINED solids; replaces fresh mushrooms | 20 | 11264 | 0.29 | 0.05800 |
| Carrots, raw; weighed RAW after washing/trimming | 20 | 11124 | 0.24 | 0.04800 |
| Ginger root, raw; peeled/rinsed, RAW edible input | 3 | 11216 | 0.75 | 0.02250 |
| Commercially PASTEURIZED bottled lime juice | 5 | 09161 | 0.23 | 0.01150 |
| Sugars, granulated | 5 | 19335 | 0.00 | 0.00000 |
| Vinegar, cider | 8 | 02048 | 0.00 | 0.00000 |
| Potable water retained in dish; see starch preparation water note | 30 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **0.45400 g screened total fat** (limit ≤1 g; actual-input database sum 0.45400 g). Other nutrients on the actual input basis: 0.098 g saturated fat; 0.0 mg cholesterol; 139 kcal; 3.6 g protein; 4.1 g fiber; 112 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Use the exact ingredient table below rather than the historical v6 method. Wash hands/equipment. Wash whole unblemished produce under running water before cutting; scrub firm surfaces, gently rub delicate skins, peel/rinse onion/garlic, scrub/peel ginger and peel orange before weighing edible segments. Core pear/apple. All listed vegetables/fruit are weighed RAW except the explicitly baked potato/canned ingredients. No fresh leafy herbs or excluded fresh/frozen produce.
2. Scrub and freshly bake a whole potato WITHOUT oil, butter or spray until tender; weigh the stated edible potato portion AFTER baking. Extra potato is not part of this serving.
3. Use intact commercially canned products. Drain canned spinach/green beans/mushrooms and weigh the stated SOLIDS; retain the stated packing liquid for tomatoes/peaches. Canned peaches replace all berries. No fresh/frozen equivalent is an approved substitution.
4. Chop/grate the listed solid produce small. In a saucepan combine ALL measured produce (including any baked potato/canned ingredients), the listed water, all dried seasonings, measured juice/vinegar, sugar/vanilla if listed. Simmer gently, stirring, until vegetables/fruit are tender; add only potable water if needed to prevent scorching. Keep all measured seasonings/liquid in the dish except evaporation.
5. Eat the ENTIRE recipe as one side/snack portion, with no extra garnish or sauce. These retained small original portions are not all complete meals. Add its full screened fat to other components before comparing the complete plate with 3 g. Serve promptly; follow the shared ≤40°F refrigeration/2-hour (1-hour hot weather)/2-day leftover and 165°F reheat guidance. No transport, shelf-stability or clinical clearance is claimed.

**A/B synthesis:** Revision of C-D3r-N from C v6; original A ingredient research + B portion/state corrections. This is a new weighed formulation, not a retroactive approval of v6.

**Note:** Replaces C-D3r-N. Changes: 11090 → 11729, 40 g; 11260 → 11264, 20 g; 09160 → 09161, 5 g. All original v6 files stay historical.

## C7-V6-D4r — Canned-spinach tomato egg-white side

**Category:** side · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 40 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Verified pasteurized egg whites, weighed BEFORE cooking | 80 | 01124 | 0.17 | 0.13600 |
| Canned spinach, DRAINED solids; replaces fresh spinach | 30 | 11461 | 0.50 | 0.15000 |
| Tomatoes, red, ripe, raw, year round average; weighed RAW after washing/trimming | 50 | 11529 | 0.20 | 0.10000 |
| Potatoes, flesh and skin, raw; weighed RAW after washing/trimming | 60 | 11352 | 0.09 | 0.05400 |
| Onions, raw; peeled/rinsed, RAW edible input | 10 | 11282 | 0.10 | 0.01000 |
| Commercially PASTEURIZED bottled lemon juice | 5 | 09153 | 0.07 | 0.00350 |
| Spices, pepper, black; packaged DRIED seasoning | 0.3 | 02030 | 3.26 | 0.00978 |
| Potable water retained in dish; see starch preparation water note | 40 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **0.46328 g screened total fat** (limit ≤1 g; actual-input database sum 0.46328 g). Other nutrients on the actual input basis: 0.063 g saturated fat; 0.0 mg cholesterol; 109 kcal; 11.4 g protein; 2.9 g fiber; 239 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Use the exact ingredient table below rather than the historical v6 method. Wash hands/equipment. Wash whole unblemished produce under running water before cutting; scrub firm surfaces, gently rub delicate skins, peel/rinse onion/garlic, scrub/peel ginger and peel orange before weighing edible segments. Core pear/apple. All listed vegetables/fruit are weighed RAW except the explicitly baked potato/canned ingredients. No fresh leafy herbs or excluded fresh/frozen produce.
2. Use intact commercially canned products. Drain canned spinach/green beans/mushrooms and weigh the stated SOLIDS; retain the stated packing liquid for tomatoes/peaches. Canned peaches replace all berries. No fresh/frozen equivalent is an approved substitution.
3. Chop/grate the listed solid produce small. In a saucepan combine ALL measured produce (including any baked potato/canned ingredients), the listed water, all dried seasonings, measured juice/vinegar, sugar/vanilla if listed. Simmer gently, stirring, until vegetables/fruit are tender; add only potable water if needed to prevent scorching. Keep all measured seasonings/liquid in the dish except evaporation.
4. Stir in ALL measured pasteurized egg whites and cook until the egg reaches at least 160°F (71°C) throughout, checking with a thermometer; time/color is not sufficient. No uncooked egg finisher.
5. Eat the ENTIRE recipe as one side/snack portion, with no extra garnish or sauce. These retained small original portions are not all complete meals. Add its full screened fat to other components before comparing the complete plate with 3 g. Serve promptly; follow the shared ≤40°F refrigeration/2-hour (1-hour hot weather)/2-day leftover and 165°F reheat guidance. No transport, shelf-stability or clinical clearance is claimed.

**A/B synthesis:** Revision of C-D4r-N from C v6; original A ingredient research + B portion/state corrections. This is a new weighed formulation, not a retroactive approval of v6.

**Note:** Replaces C-D4r-N. Changes: 11457 → 11461, 30 g; 09152 → 09153, 5 g. All original v6 files stay historical.

## C7-V6-D5r — Tomato rice noodles with dried basil

**Category:** side · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 40 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Plain egg-free rice noodles, DRY | 42 | 20133 | 0.56 | 0.23520 |
| Tomatoes, red, ripe, raw, year round average; weighed RAW after washing/trimming | 80 | 11529 | 0.20 | 0.16000 |
| Packaged DRIED basil; no fresh basil | 0.3 | 02003 | 4.07 | 0.01221 |
| Garlic, raw; peeled/rinsed, RAW edible input | 2 | 11215 | 0.50 | 0.01000 |
| Potable water retained in dish; see starch preparation water note | 30 | 14411 | 0.00 | 0.00000 |
- Screening cross-check for NDB 20133: max(input density, cooked NDB 20134 at 0.20 g fat/100 g × assumed cooked/dry yield 2.4). The table's contribution is the higher estimate, not necessarily the adjacent input-density product.

**Whole-serving estimates:** **0.41741 g screened total fat** (limit ≤1 g; actual-input database sum 0.41741 g). Other nutrients on the actual input basis: 0.095 g saturated fat; 0.0 mg cholesterol; 171 kcal; 3.4 g protein; 1.8 g fiber; 82 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Use the exact ingredient table below rather than the historical v6 method. Wash hands/equipment. Wash whole unblemished produce under running water before cutting; scrub firm surfaces, gently rub delicate skins, peel/rinse onion/garlic, scrub/peel ginger and peel orange before weighing edible segments. Core pear/apple. All listed vegetables/fruit are weighed RAW except the explicitly baked potato/canned ingredients. No fresh leafy herbs or excluded fresh/frozen produce.
2. Cook the ENTIRE listed DRY rice/noodles/couscous fully according to its package using EXTRA potable preparation water; do not merely moisten dry noodles. Drain only excess preparation water, retaining all prepared starch for this portion. The separately listed water is for the sauce/simmer and is retained except evaporation. No oil, butter, salt or seasoning packet added. No assumed finished serving weight.
3. Chop/grate the listed solid produce small. In a saucepan combine ALL measured produce (including any baked potato/canned ingredients), the listed water, all dried seasonings, measured juice/vinegar, sugar/vanilla if listed. Simmer gently, stirring, until vegetables/fruit are tender; add only potable water if needed to prevent scorching. Keep all measured seasonings/liquid in the dish except evaporation.
4. Fold in ALL prepared starch, including all small pieces, and heat through. Zucchini/couscous and zucchini/noodles are bowls, not lettuce or cabbage wrappers.
5. Eat the ENTIRE recipe as one side/snack portion, with no extra garnish or sauce. These retained small original portions are not all complete meals. Add its full screened fat to other components before comparing the complete plate with 3 g. Serve promptly; follow the shared ≤40°F refrigeration/2-hour (1-hour hot weather)/2-day leftover and 165°F reheat guidance. No transport, shelf-stability or clinical clearance is claimed.

**A/B synthesis:** Revision of C-D5r-N from C v6; original A ingredient research + B portion/state corrections. This is a new weighed formulation, not a retroactive approval of v6.

**Note:** Replaces C-D5r-N. Changes: 20134 cooked input replaced by 42 g DRY 20133; not a measured yield conversion; 02044 → 02003, 0.3 g. All original v6 files stay historical.

## C7-V6-M1 — Sweet-potato egg-white hash component

**Category:** side · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 40 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Sweet potato, raw, unprepared; weighed RAW after washing/trimming | 300 | 11507 | 0.05 | 0.15000 |
| Verified pasteurized egg whites, weighed BEFORE cooking | 120 | 01124 | 0.17 | 0.20400 |
| Onions, raw; peeled/rinsed, RAW edible input | 40 | 11282 | 0.10 | 0.04000 |
| Tomatoes, red, ripe, raw, year round average; weighed RAW after washing/trimming | 30 | 11529 | 0.20 | 0.06000 |
| Spices, pepper, black; packaged DRIED seasoning | 0.1 | 02030 | 3.26 | 0.00326 |
| Potable water retained in dish; see starch preparation water note | 80 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **0.45726 g screened total fat** (limit ≤1 g; actual-input database sum 0.45726 g). Other nutrients on the actual input basis: 0.081 g saturated fat; 0.0 mg cholesterol; 342 kcal; 18.5 g protein; 10.1 g fiber; 371 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Use the exact ingredient table below rather than the historical v6 method. Wash hands/equipment. Wash whole unblemished produce under running water before cutting; scrub firm surfaces, gently rub delicate skins, peel/rinse onion/garlic, scrub/peel ginger and peel orange before weighing edible segments. Core pear/apple. All listed vegetables/fruit are weighed RAW except the explicitly baked potato/canned ingredients. No fresh leafy herbs or excluded fresh/frozen produce.
2. Chop/grate the listed solid produce small. In a saucepan combine ALL measured produce (including any baked potato/canned ingredients), the listed water, all dried seasonings, measured juice/vinegar, sugar/vanilla if listed. Simmer gently, stirring, until vegetables/fruit are tender; add only potable water if needed to prevent scorching. Keep all measured seasonings/liquid in the dish except evaporation.
3. Stir in ALL measured pasteurized egg whites and cook until the egg reaches at least 160°F (71°C) throughout, checking with a thermometer; time/color is not sufficient. No uncooked egg finisher.
4. Eat the ENTIRE recipe as one side/snack portion, with no extra garnish or sauce. These retained small original portions are not all complete meals. Add its full screened fat to other components before comparing the complete plate with 3 g. Serve promptly; follow the shared ≤40°F refrigeration/2-hour (1-hour hot weather)/2-day leftover and 165°F reheat guidance. No transport, shelf-stability or clinical clearance is claimed.

**A/B synthesis:** Revision of C-M1-N from C v6; original A ingredient research + B portion/state corrections. This is a new weighed formulation, not a retroactive approval of v6.

**Note:** Replaces C-M1-N. Changes: same weighed formulation; current-rules state/handling clarification. All original v6 files stay historical.

## C7-V6-M2 — Ginger-lime glass noodles with zucchini and egg-white ribbons

**Category:** side · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 40 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Plain mung-bean glass noodles, DRY dehydrated input | 70 | 16082 | 0.06 | 0.04200 |
| Whole zucchini WITH skin, RAW; replaces cabbage | 100 | 11477 | 0.32 | 0.32000 |
| Carrots, raw; weighed RAW after washing/trimming | 50 | 11124 | 0.24 | 0.12000 |
| Onions, raw; peeled/rinsed, RAW edible input | 30 | 11282 | 0.10 | 0.03000 |
| Ginger root, raw; peeled/rinsed, RAW edible input | 5 | 11216 | 0.75 | 0.03750 |
| Garlic, raw; peeled/rinsed, RAW edible input | 3 | 11215 | 0.50 | 0.01500 |
| Commercially PASTEURIZED bottled lime juice | 10 | 09161 | 0.23 | 0.02300 |
| Verified pasteurized egg whites, weighed BEFORE cooking | 60 | 01124 | 0.17 | 0.10200 |
| Potable water retained in dish; see starch preparation water note | 400 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **0.68950 g screened total fat** (limit ≤1 g; actual-input database sum 0.68950 g). Other nutrients on the actual input basis: 0.142 g saturated fat; 0.0 mg cholesterol; 337 kcal; 9.0 g protein; 3.5 g fiber; 169 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Use the exact ingredient table below rather than the historical v6 method. Wash hands/equipment. Wash whole unblemished produce under running water before cutting; scrub firm surfaces, gently rub delicate skins, peel/rinse onion/garlic, scrub/peel ginger and peel orange before weighing edible segments. Core pear/apple. All listed vegetables/fruit are weighed RAW except the explicitly baked potato/canned ingredients. No fresh leafy herbs or excluded fresh/frozen produce.
2. Cook the ENTIRE listed DRY rice/noodles/couscous fully according to its package using EXTRA potable preparation water; do not merely moisten dry noodles. Drain only excess preparation water, retaining all prepared starch for this portion. The separately listed water is for the sauce/simmer and is retained except evaporation. No oil, butter, salt or seasoning packet added. No assumed finished serving weight.
3. Chop/grate the listed solid produce small. In a saucepan combine ALL measured produce (including any baked potato/canned ingredients), the listed water, all dried seasonings, measured juice/vinegar, sugar/vanilla if listed. Simmer gently, stirring, until vegetables/fruit are tender; add only potable water if needed to prevent scorching. Keep all measured seasonings/liquid in the dish except evaporation.
4. Stir in ALL measured pasteurized egg whites and cook until the egg reaches at least 160°F (71°C) throughout, checking with a thermometer; time/color is not sufficient. No uncooked egg finisher.
5. Fold in ALL prepared starch, including all small pieces, and heat through. Zucchini/couscous and zucchini/noodles are bowls, not lettuce or cabbage wrappers.
6. Eat the ENTIRE recipe as one side/snack portion, with no extra garnish or sauce. These retained small original portions are not all complete meals. Add its full screened fat to other components before comparing the complete plate with 3 g. Serve promptly; follow the shared ≤40°F refrigeration/2-hour (1-hour hot weather)/2-day leftover and 165°F reheat guidance. No transport, shelf-stability or clinical clearance is claimed.

**A/B synthesis:** Revision of C-M2-N from C v6; original A ingredient research + B portion/state corrections. This is a new weighed formulation, not a retroactive approval of v6.

**Note:** Replaces C-M2-N. Changes: 11109 → 11477, 100 g; 09160 → 09161, 10 g. All original v6 files stay historical.

## C7-V6-M3 — Sweet-potato cinnamon mash

**Category:** side · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 40 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Sweet potato, raw, unprepared; weighed RAW after washing/trimming | 400 | 11507 | 0.05 | 0.20000 |
| Pasteurized ordinary skim milk | 150 | 01085 | 0.08 | 0.12000 |
| Spices, cinnamon, ground; packaged DRIED seasoning | 0.5 | 02010 | 1.24 | 0.00620 |
| Potable water retained in dish; see starch preparation water note | 100 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **0.32620 g screened total fat** (limit ≤1 g; actual-input database sum 0.32620 g). Other nutrients on the actual input basis: 0.158 g saturated fat; 3.0 mg cholesterol; 396 kcal; 11.4 g protein; 12.3 g fiber; 287 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Use the exact ingredient table below rather than the historical v6 method. Wash hands/equipment. Wash whole unblemished produce under running water before cutting; scrub firm surfaces, gently rub delicate skins, peel/rinse onion/garlic, scrub/peel ginger and peel orange before weighing edible segments. Core pear/apple. All listed vegetables/fruit are weighed RAW except the explicitly baked potato/canned ingredients. No fresh leafy herbs or excluded fresh/frozen produce.
2. Chop/grate the listed solid produce small. In a saucepan combine ALL measured produce (including any baked potato/canned ingredients), the listed water, all dried seasonings, measured juice/vinegar, sugar/vanilla if listed. Simmer gently, stirring, until vegetables/fruit are tender; add only potable water if needed to prevent scorching. Keep all measured seasonings/liquid in the dish except evaporation.
3. Stir in ALL measured pasteurized skim milk and heat through gently, stirring; avoid hard boiling with citrus, which can curdle milk. Separation is a texture issue, not an approved ingredient change.
4. Mash the entire portion using clean utensils to the desired puree/mash texture; do not add uncounted milk, cream or topping.
5. Eat the ENTIRE recipe as one side/snack portion, with no extra garnish or sauce. These retained small original portions are not all complete meals. Add its full screened fat to other components before comparing the complete plate with 3 g. Serve promptly; follow the shared ≤40°F refrigeration/2-hour (1-hour hot weather)/2-day leftover and 165°F reheat guidance. No transport, shelf-stability or clinical clearance is claimed.

**A/B synthesis:** Revision of C-M3-N from C v6; original A ingredient research + B portion/state corrections. This is a new weighed formulation, not a retroactive approval of v6.

**Note:** Replaces C-M3-N. Changes: same weighed formulation; current-rules state/handling clarification. All original v6 files stay historical.

## C7-V6-M4 — Potato egg-white skillet component

**Category:** side · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 40 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Potatoes, flesh and skin, raw; weighed RAW after washing/trimming | 300 | 11352 | 0.09 | 0.27000 |
| Verified pasteurized egg whites, weighed BEFORE cooking | 100 | 01124 | 0.17 | 0.17000 |
| Onions, raw; peeled/rinsed, RAW edible input | 20 | 11282 | 0.10 | 0.02000 |
| Spices, pepper, black; packaged DRIED seasoning | 0.1 | 02030 | 3.26 | 0.00326 |
| Potable water retained in dish; see starch preparation water note | 100 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **0.46326 g screened total fat** (limit ≤1 g; actual-input database sum 0.46326 g). Other nutrients on the actual input basis: 0.085 g saturated fat; 0.0 mg cholesterol; 291 kcal; 17.3 g protein; 6.7 g fiber; 189 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Use the exact ingredient table below rather than the historical v6 method. Wash hands/equipment. Wash whole unblemished produce under running water before cutting; scrub firm surfaces, gently rub delicate skins, peel/rinse onion/garlic, scrub/peel ginger and peel orange before weighing edible segments. Core pear/apple. All listed vegetables/fruit are weighed RAW except the explicitly baked potato/canned ingredients. No fresh leafy herbs or excluded fresh/frozen produce.
2. Chop/grate the listed solid produce small. In a saucepan combine ALL measured produce (including any baked potato/canned ingredients), the listed water, all dried seasonings, measured juice/vinegar, sugar/vanilla if listed. Simmer gently, stirring, until vegetables/fruit are tender; add only potable water if needed to prevent scorching. Keep all measured seasonings/liquid in the dish except evaporation.
3. Stir in ALL measured pasteurized egg whites and cook until the egg reaches at least 160°F (71°C) throughout, checking with a thermometer; time/color is not sufficient. No uncooked egg finisher.
4. Eat the ENTIRE recipe as one side/snack portion, with no extra garnish or sauce. These retained small original portions are not all complete meals. Add its full screened fat to other components before comparing the complete plate with 3 g. Serve promptly; follow the shared ≤40°F refrigeration/2-hour (1-hour hot weather)/2-day leftover and 165°F reheat guidance. No transport, shelf-stability or clinical clearance is claimed.

**A/B synthesis:** Revision of C-M4-N from C v6; original A ingredient research + B portion/state corrections. This is a new weighed formulation, not a retroactive approval of v6.

**Note:** Replaces C-M4-N. Changes: same weighed formulation; current-rules state/handling clarification. All original v6 files stay historical.

## C7-V6-M5 — Ginger-lime rice noodles with zucchini

**Category:** side · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 40 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Plain egg-free rice noodles, DRY | 55 | 20133 | 0.56 | 0.30800 |
| Whole zucchini WITH skin, RAW; replaces cabbage | 100 | 11477 | 0.32 | 0.32000 |
| Carrots, raw; weighed RAW after washing/trimming | 20 | 11124 | 0.24 | 0.04800 |
| Ginger root, raw; peeled/rinsed, RAW edible input | 2 | 11216 | 0.75 | 0.01500 |
| Garlic, raw; peeled/rinsed, RAW edible input | 2 | 11215 | 0.50 | 0.01000 |
| Commercially PASTEURIZED bottled lime juice | 10 | 09161 | 0.23 | 0.02300 |
| Potable water retained in dish; see starch preparation water note | 50 | 14411 | 0.00 | 0.00000 |
- Screening cross-check for NDB 20133: max(input density, cooked NDB 20134 at 0.20 g fat/100 g × assumed cooked/dry yield 2.4). The table's contribution is the higher estimate, not necessarily the adjacent input-density product.

**Whole-serving estimates:** **0.72400 g screened total fat** (limit ≤1 g; actual-input database sum 0.72400 g). Other nutrients on the actual input basis: 0.184 g saturated fat; 0.0 mg cholesterol; 232 kcal; 4.9 g protein; 2.6 g fiber; 126 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Use the exact ingredient table below rather than the historical v6 method. Wash hands/equipment. Wash whole unblemished produce under running water before cutting; scrub firm surfaces, gently rub delicate skins, peel/rinse onion/garlic, scrub/peel ginger and peel orange before weighing edible segments. Core pear/apple. All listed vegetables/fruit are weighed RAW except the explicitly baked potato/canned ingredients. No fresh leafy herbs or excluded fresh/frozen produce.
2. Cook the ENTIRE listed DRY rice/noodles/couscous fully according to its package using EXTRA potable preparation water; do not merely moisten dry noodles. Drain only excess preparation water, retaining all prepared starch for this portion. The separately listed water is for the sauce/simmer and is retained except evaporation. No oil, butter, salt or seasoning packet added. No assumed finished serving weight.
3. Chop/grate the listed solid produce small. In a saucepan combine ALL measured produce (including any baked potato/canned ingredients), the listed water, all dried seasonings, measured juice/vinegar, sugar/vanilla if listed. Simmer gently, stirring, until vegetables/fruit are tender; add only potable water if needed to prevent scorching. Keep all measured seasonings/liquid in the dish except evaporation.
4. Fold in ALL prepared starch, including all small pieces, and heat through. Zucchini/couscous and zucchini/noodles are bowls, not lettuce or cabbage wrappers.
5. Eat the ENTIRE recipe as one side/snack portion, with no extra garnish or sauce. These retained small original portions are not all complete meals. Add its full screened fat to other components before comparing the complete plate with 3 g. Serve promptly; follow the shared ≤40°F refrigeration/2-hour (1-hour hot weather)/2-day leftover and 165°F reheat guidance. No transport, shelf-stability or clinical clearance is claimed.

**A/B synthesis:** Revision of C-M5-N from C v6; original A ingredient research + B portion/state corrections. This is a new weighed formulation, not a retroactive approval of v6.

**Note:** Replaces C-M5-N. Changes: 20134 cooked input replaced by 55 g DRY 20133; not a measured yield conversion; 11109 → 11477, 100 g; 09160 → 09161, 10 g. All original v6 files stay historical.

## C7-V6-G1 — Pear-cinnamon couscous component

**Category:** side · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 40 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Couscous, DRY input | 40 | 20028 | 0.64 | 0.25600 |
| Whole pear WITH skin, RAW edible weight after coring | 100 | 09252 | 0.14 | 0.14000 |
| Pasteurized ordinary skim milk | 100 | 01085 | 0.08 | 0.08000 |
| Spices, cinnamon, ground; packaged DRIED seasoning | 0.3 | 02010 | 1.24 | 0.00372 |
| Potable water retained in dish; see starch preparation water note | 100 | 14411 | 0.00 | 0.00000 |
- Screening cross-check for NDB 20028: max(input density, cooked NDB 20029 at 0.16 g fat/100 g × assumed cooked/dry yield 2.5). The table's contribution is the higher estimate, not necessarily the adjacent input-density product.

**Whole-serving estimates:** **0.47972 g screened total fat** (limit ≤1 g; actual-input database sum 0.47972 g). Other nutrients on the actual input basis: 0.126 g saturated fat; 2.0 mg cholesterol; 242 kcal; 8.8 g protein; 5.3 g fiber; 51 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Use the exact ingredient table below rather than the historical v6 method. Wash hands/equipment. Wash whole unblemished produce under running water before cutting; scrub firm surfaces, gently rub delicate skins, peel/rinse onion/garlic, scrub/peel ginger and peel orange before weighing edible segments. Core pear/apple. All listed vegetables/fruit are weighed RAW except the explicitly baked potato/canned ingredients. No fresh leafy herbs or excluded fresh/frozen produce.
2. Cook the ENTIRE listed DRY rice/noodles/couscous fully according to its package using EXTRA potable preparation water; do not merely moisten dry noodles. Drain only excess preparation water, retaining all prepared starch for this portion. The separately listed water is for the sauce/simmer and is retained except evaporation. No oil, butter, salt or seasoning packet added. No assumed finished serving weight.
3. Chop/grate the listed solid produce small. In a saucepan combine ALL measured produce (including any baked potato/canned ingredients), the listed water, all dried seasonings, measured juice/vinegar, sugar/vanilla if listed. Simmer gently, stirring, until vegetables/fruit are tender; add only potable water if needed to prevent scorching. Keep all measured seasonings/liquid in the dish except evaporation.
4. Stir in ALL measured pasteurized skim milk and heat through gently, stirring; avoid hard boiling with citrus, which can curdle milk. Separation is a texture issue, not an approved ingredient change.
5. Fold in ALL prepared starch, including all small pieces, and heat through. Zucchini/couscous and zucchini/noodles are bowls, not lettuce or cabbage wrappers.
6. Eat the ENTIRE recipe as one side/snack portion, with no extra garnish or sauce. These retained small original portions are not all complete meals. Add its full screened fat to other components before comparing the complete plate with 3 g. Serve promptly; follow the shared ≤40°F refrigeration/2-hour (1-hour hot weather)/2-day leftover and 165°F reheat guidance. No transport, shelf-stability or clinical clearance is claimed.

**A/B synthesis:** Revision of C-G1-N from C v6; original A ingredient research + B portion/state corrections. This is a new weighed formulation, not a retroactive approval of v6.

**Note:** Replaces C-G1-N. Changes: same weighed formulation; current-rules state/handling clarification. All original v6 files stay historical.

## C7-V6-G2 — Apple-skim semolina component

**Category:** side · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 40 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Semolina, DRY input | 30 | 20066 | 1.05 | 0.31500 |
| Pasteurized ordinary skim milk | 100 | 01085 | 0.08 | 0.08000 |
| Apples, raw, with skin; weighed RAW after washing/trimming | 50 | 09003 | 0.17 | 0.08500 |
| Spices, cinnamon, ground; packaged DRIED seasoning | 0.2 | 02010 | 1.24 | 0.00248 |
| Potable water retained in dish; see starch preparation water note | 150 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **0.48248 g screened total fat** (limit ≤1 g; actual-input database sum 0.48248 g). Other nutrients on the actual input basis: 0.116 g saturated fat; 2.0 mg cholesterol; 168 kcal; 7.3 g protein; 2.5 g fiber; 49 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Use the exact ingredient table below rather than the historical v6 method. Wash hands/equipment. Wash whole unblemished produce under running water before cutting; scrub firm surfaces, gently rub delicate skins, peel/rinse onion/garlic, scrub/peel ginger and peel orange before weighing edible segments. Core pear/apple. All listed vegetables/fruit are weighed RAW except the explicitly baked potato/canned ingredients. No fresh leafy herbs or excluded fresh/frozen produce.
2. Dice apple. Simmer it with listed water and cinnamon until tender. Add ALL measured pasteurized skim milk; gradually whisk in ALL DRY semolina. Cook completely per semolina package, stirring and adding only potable water if needed. Do not taste raw cereal.
3. Eat the ENTIRE recipe as one side/snack portion, with no extra garnish or sauce. These retained small original portions are not all complete meals. Add its full screened fat to other components before comparing the complete plate with 3 g. Serve promptly; follow the shared ≤40°F refrigeration/2-hour (1-hour hot weather)/2-day leftover and 165°F reheat guidance. No transport, shelf-stability or clinical clearance is claimed.

**A/B synthesis:** Revision of C-G2-N from C v6; original A ingredient research + B portion/state corrections. This is a new weighed formulation, not a retroactive approval of v6.

**Note:** Replaces C-G2-N. Changes: same weighed formulation; current-rules state/handling clarification. All original v6 files stay historical.

## C7-V6-G3 — Lemon-dried-parsley couscous side

**Category:** side · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 40 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Couscous, DRY input | 40 | 20028 | 0.64 | 0.25600 |
| Tomatoes, red, ripe, raw, year round average; weighed RAW after washing/trimming | 50 | 11529 | 0.20 | 0.10000 |
| Packaged DRIED parsley; no fresh parsley | 0.2 | 02029 | 5.48 | 0.01096 |
| Commercially PASTEURIZED bottled lemon juice | 10 | 09153 | 0.07 | 0.00700 |
| Garlic, raw; peeled/rinsed, RAW edible input | 2 | 11215 | 0.50 | 0.01000 |
| Potable water retained in dish; see starch preparation water note | 100 | 14411 | 0.00 | 0.00000 |
- Screening cross-check for NDB 20028: max(input density, cooked NDB 20029 at 0.16 g fat/100 g × assumed cooked/dry yield 2.5). The table's contribution is the higher estimate, not necessarily the adjacent input-density product.

**Whole-serving estimates:** **0.38396 g screened total fat** (limit ≤1 g; actual-input database sum 0.38396 g). Other nutrients on the actual input basis: 0.068 g saturated fat; 0.0 mg cholesterol; 165 kcal; 5.8 g protein; 2.8 g fiber; 14 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Use the exact ingredient table below rather than the historical v6 method. Wash hands/equipment. Wash whole unblemished produce under running water before cutting; scrub firm surfaces, gently rub delicate skins, peel/rinse onion/garlic, scrub/peel ginger and peel orange before weighing edible segments. Core pear/apple. All listed vegetables/fruit are weighed RAW except the explicitly baked potato/canned ingredients. No fresh leafy herbs or excluded fresh/frozen produce.
2. Cook the ENTIRE listed DRY rice/noodles/couscous fully according to its package using EXTRA potable preparation water; do not merely moisten dry noodles. Drain only excess preparation water, retaining all prepared starch for this portion. The separately listed water is for the sauce/simmer and is retained except evaporation. No oil, butter, salt or seasoning packet added. No assumed finished serving weight.
3. Chop/grate the listed solid produce small. In a saucepan combine ALL measured produce (including any baked potato/canned ingredients), the listed water, all dried seasonings, measured juice/vinegar, sugar/vanilla if listed. Simmer gently, stirring, until vegetables/fruit are tender; add only potable water if needed to prevent scorching. Keep all measured seasonings/liquid in the dish except evaporation.
4. Fold in ALL prepared starch, including all small pieces, and heat through. Zucchini/couscous and zucchini/noodles are bowls, not lettuce or cabbage wrappers.
5. Eat the ENTIRE recipe as one side/snack portion, with no extra garnish or sauce. These retained small original portions are not all complete meals. Add its full screened fat to other components before comparing the complete plate with 3 g. Serve promptly; follow the shared ≤40°F refrigeration/2-hour (1-hour hot weather)/2-day leftover and 165°F reheat guidance. No transport, shelf-stability or clinical clearance is claimed.

**A/B synthesis:** Revision of C-G3-N from C v6; original A ingredient research + B portion/state corrections. This is a new weighed formulation, not a retroactive approval of v6.

**Note:** Replaces C-G3-N. Changes: 11297 → 02029, 0.2 g; 09152 → 09153, 10 g. All original v6 files stay historical.

## C7-V6-G4 — Apple-balsamic zucchini

**Category:** side · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 40 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Whole zucchini WITH skin, RAW; replaces red cabbage | 150 | 11477 | 0.32 | 0.48000 |
| Apples, raw, with skin; weighed RAW after washing/trimming | 70 | 09003 | 0.17 | 0.11900 |
| Onions, raw; peeled/rinsed, RAW edible input | 20 | 11282 | 0.10 | 0.02000 |
| Vinegar, balsamic | 10 | 02069 | 0.00 | 0.00000 |
| Spices, cinnamon, ground; packaged DRIED seasoning | 0.2 | 02010 | 1.24 | 0.00248 |
| Potable water retained in dish; see starch preparation water note | 60 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **0.62148 g screened total fat** (limit ≤1 g; actual-input database sum 0.62148 g). Other nutrients on the actual input basis: 0.155 g saturated fat; unknown mg cholesterol; 79 kcal; 2.3 g protein; unknown g fiber; 18 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Use the exact ingredient table below rather than the historical v6 method. Wash hands/equipment. Wash whole unblemished produce under running water before cutting; scrub firm surfaces, gently rub delicate skins, peel/rinse onion/garlic, scrub/peel ginger and peel orange before weighing edible segments. Core pear/apple. All listed vegetables/fruit are weighed RAW except the explicitly baked potato/canned ingredients. No fresh leafy herbs or excluded fresh/frozen produce.
2. Chop/grate the listed solid produce small. In a saucepan combine ALL measured produce (including any baked potato/canned ingredients), the listed water, all dried seasonings, measured juice/vinegar, sugar/vanilla if listed. Simmer gently, stirring, until vegetables/fruit are tender; add only potable water if needed to prevent scorching. Keep all measured seasonings/liquid in the dish except evaporation.
3. Eat the ENTIRE recipe as one side/snack portion, with no extra garnish or sauce. These retained small original portions are not all complete meals. Add its full screened fat to other components before comparing the complete plate with 3 g. Serve promptly; follow the shared ≤40°F refrigeration/2-hour (1-hour hot weather)/2-day leftover and 165°F reheat guidance. No transport, shelf-stability or clinical clearance is claimed.

**A/B synthesis:** Revision of C-G4-N from C v6; original A ingredient research + B portion/state corrections. This is a new weighed formulation, not a retroactive approval of v6.

**Note:** Replaces C-G4-N. Changes: 11112 → 11477, 150 g. All original v6 files stay historical.

## C7-V6-G5 — Orange-thyme beet side

**Category:** side · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 40 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Beets, raw; weighed RAW after washing/trimming | 150 | 11080 | 0.17 | 0.25500 |
| Whole orange, peeled, RAW edible segments; remove seeds | 70 | 09200 | 0.12 | 0.08400 |
| Spices, thyme, dried; packaged DRIED seasoning | 0.1 | 02042 | 7.43 | 0.00743 |
| Vinegar, cider | 10 | 02048 | 0.00 | 0.00000 |
| Potable water retained in dish; see starch preparation water note | 100 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **0.34643 g screened total fat** (limit ≤1 g; actual-input database sum 0.34643 g). Other nutrients on the actual input basis: 0.054 g saturated fat; 0.0 mg cholesterol; 100 kcal; 3.1 g protein; 5.9 g fiber; 122 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Use the exact ingredient table below rather than the historical v6 method. Wash hands/equipment. Wash whole unblemished produce under running water before cutting; scrub firm surfaces, gently rub delicate skins, peel/rinse onion/garlic, scrub/peel ginger and peel orange before weighing edible segments. Core pear/apple. All listed vegetables/fruit are weighed RAW except the explicitly baked potato/canned ingredients. No fresh leafy herbs or excluded fresh/frozen produce.
2. Chop/grate the listed solid produce small. In a saucepan combine ALL measured produce (including any baked potato/canned ingredients), the listed water, all dried seasonings, measured juice/vinegar, sugar/vanilla if listed. Simmer gently, stirring, until vegetables/fruit are tender; add only potable water if needed to prevent scorching. Keep all measured seasonings/liquid in the dish except evaporation.
3. Eat the ENTIRE recipe as one side/snack portion, with no extra garnish or sauce. These retained small original portions are not all complete meals. Add its full screened fat to other components before comparing the complete plate with 3 g. Serve promptly; follow the shared ≤40°F refrigeration/2-hour (1-hour hot weather)/2-day leftover and 165°F reheat guidance. No transport, shelf-stability or clinical clearance is claimed.

**A/B synthesis:** Revision of C-G5-N from C v6; original A ingredient research + B portion/state corrections. This is a new weighed formulation, not a retroactive approval of v6.

**Note:** Replaces C-G5-N. Changes: same weighed formulation; current-rules state/handling clarification. All original v6 files stay historical.

## C7-V6-G6 — Tomato-zucchini couscous bowl, no cabbage wrapper

**Category:** side · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 40 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Couscous, DRY input | 25 | 20028 | 0.64 | 0.16000 |
| Whole zucchini WITH skin, RAW; replaces cabbage | 150 | 11477 | 0.32 | 0.48000 |
| Tomatoes, red, ripe, raw, year round average; weighed RAW after washing/trimming | 60 | 11529 | 0.20 | 0.12000 |
| Onions, raw; peeled/rinsed, RAW edible input | 20 | 11282 | 0.10 | 0.02000 |
| Packaged DRIED basil; no fresh basil | 0.3 | 02003 | 4.07 | 0.01221 |
| Garlic, raw; peeled/rinsed, RAW edible input | 2 | 11215 | 0.50 | 0.01000 |
| Potable water retained in dish; see starch preparation water note | 100 | 14411 | 0.00 | 0.00000 |
- Screening cross-check for NDB 20028: max(input density, cooked NDB 20029 at 0.16 g fat/100 g × assumed cooked/dry yield 2.5). The table's contribution is the higher estimate, not necessarily the adjacent input-density product.

**Whole-serving estimates:** **0.80221 g screened total fat** (limit ≤1 g; actual-input database sum 0.80221 g). Other nutrients on the actual input basis: 0.189 g saturated fat; 0.0 mg cholesterol; 142 kcal; 5.9 g protein; 4.0 g fiber; 23 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Use the exact ingredient table below rather than the historical v6 method. Wash hands/equipment. Wash whole unblemished produce under running water before cutting; scrub firm surfaces, gently rub delicate skins, peel/rinse onion/garlic, scrub/peel ginger and peel orange before weighing edible segments. Core pear/apple. All listed vegetables/fruit are weighed RAW except the explicitly baked potato/canned ingredients. No fresh leafy herbs or excluded fresh/frozen produce.
2. Cook the ENTIRE listed DRY rice/noodles/couscous fully according to its package using EXTRA potable preparation water; do not merely moisten dry noodles. Drain only excess preparation water, retaining all prepared starch for this portion. The separately listed water is for the sauce/simmer and is retained except evaporation. No oil, butter, salt or seasoning packet added. No assumed finished serving weight.
3. Chop/grate the listed solid produce small. In a saucepan combine ALL measured produce (including any baked potato/canned ingredients), the listed water, all dried seasonings, measured juice/vinegar, sugar/vanilla if listed. Simmer gently, stirring, until vegetables/fruit are tender; add only potable water if needed to prevent scorching. Keep all measured seasonings/liquid in the dish except evaporation.
4. Fold in ALL prepared starch, including all small pieces, and heat through. Zucchini/couscous and zucchini/noodles are bowls, not lettuce or cabbage wrappers.
5. Eat the ENTIRE recipe as one side/snack portion, with no extra garnish or sauce. These retained small original portions are not all complete meals. Add its full screened fat to other components before comparing the complete plate with 3 g. Serve promptly; follow the shared ≤40°F refrigeration/2-hour (1-hour hot weather)/2-day leftover and 165°F reheat guidance. No transport, shelf-stability or clinical clearance is claimed.

**A/B synthesis:** Revision of C-G6-N from C v6; original A ingredient research + B portion/state corrections. This is a new weighed formulation, not a retroactive approval of v6.

**Note:** Replaces C-G6-N. Changes: 11109 → 11477, 150 g; 02044 → 02003, 0.3 g. All original v6 files stay historical.

## C7-V6-P1 — Hot citrus-rice cucumber side with dried mint

**Category:** side · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 40 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| White long-grain rice, DRY | 30 | 20044 | 0.66 | 0.25200 |
| Whole orange, peeled, RAW edible segments; remove seeds | 100 | 09200 | 0.12 | 0.12000 |
| Whole cucumber WITH peel, RAW; replaces celery | 30 | 11205 | 0.11 | 0.03300 |
| Packaged DRIED spearmint; no fresh mint | 0.1 | 02066 | 6.03 | 0.00603 |
| Vinegar, cider | 10 | 02048 | 0.00 | 0.00000 |
| Potable water retained in dish; see starch preparation water note | 50 | 14411 | 0.00 | 0.00000 |
- Screening cross-check for NDB 20044: max(input density, cooked NDB 20045 at 0.28 g fat/100 g × assumed cooked/dry yield 3). The table's contribution is the higher estimate, not necessarily the adjacent input-density product.

**Whole-serving estimates:** **0.41103 g screened total fat** (limit ≤1 g; actual-input database sum 0.35703 g). Other nutrients on the actual input basis: 0.082 g saturated fat; 0.0 mg cholesterol; 163 kcal; 3.3 g protein; 3.0 g fiber; 5 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Use the exact ingredient table below rather than the historical v6 method. Wash hands/equipment. Wash whole unblemished produce under running water before cutting; scrub firm surfaces, gently rub delicate skins, peel/rinse onion/garlic, scrub/peel ginger and peel orange before weighing edible segments. Core pear/apple. All listed vegetables/fruit are weighed RAW except the explicitly baked potato/canned ingredients. No fresh leafy herbs or excluded fresh/frozen produce.
2. Cook the ENTIRE listed DRY rice/noodles/couscous fully according to its package using EXTRA potable preparation water; do not merely moisten dry noodles. Drain only excess preparation water, retaining all prepared starch for this portion. The separately listed water is for the sauce/simmer and is retained except evaporation. No oil, butter, salt or seasoning packet added. No assumed finished serving weight.
3. Chop/grate the listed solid produce small. In a saucepan combine ALL measured produce (including any baked potato/canned ingredients), the listed water, all dried seasonings, measured juice/vinegar, sugar/vanilla if listed. Simmer gently, stirring, until vegetables/fruit are tender; add only potable water if needed to prevent scorching. Keep all measured seasonings/liquid in the dish except evaporation.
4. Fold in ALL prepared starch, including all small pieces, and heat through. Zucchini/couscous and zucchini/noodles are bowls, not lettuce or cabbage wrappers.
5. Eat the ENTIRE recipe as one side/snack portion, with no extra garnish or sauce. These retained small original portions are not all complete meals. Add its full screened fat to other components before comparing the complete plate with 3 g. Serve promptly; follow the shared ≤40°F refrigeration/2-hour (1-hour hot weather)/2-day leftover and 165°F reheat guidance. No transport, shelf-stability or clinical clearance is claimed.

**A/B synthesis:** Revision of C-P1-N from C v6; original A ingredient research + B portion/state corrections. This is a new weighed formulation, not a retroactive approval of v6.

**Note:** Replaces C-P1-N. Changes: 20445 cooked input replaced by 30 g DRY 20044; not a measured yield conversion; 11143 → 11205, 30 g; 02065 → 02066, 0.1 g. All original v6 files stay historical.

## C7-V6-P2 — Glass-noodle zucchini bowl, no lettuce wrappers

**Category:** side · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 40 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Plain mung-bean glass noodles, DRY dehydrated input | 45 | 16082 | 0.06 | 0.02700 |
| Whole zucchini WITH skin, RAW total after replacing lettuce/cabbage | 100 | 11477 | 0.32 | 0.32000 |
| Carrots, raw; weighed RAW after washing/trimming | 20 | 11124 | 0.24 | 0.04800 |
| Cucumber, with peel, raw; weighed RAW after washing/trimming | 50 | 11205 | 0.11 | 0.05500 |
| Packaged DRIED spearmint; no fresh mint | 0.1 | 02066 | 6.03 | 0.00603 |
| Commercially PASTEURIZED bottled lime juice | 10 | 09161 | 0.23 | 0.02300 |
| Sugars, granulated | 5 | 19335 | 0.00 | 0.00000 |
| Ginger root, raw; peeled/rinsed, RAW edible input | 2 | 11216 | 0.75 | 0.01500 |
| Potable water retained in dish; see starch preparation water note | 250 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **0.49403 g screened total fat** (limit ≤1 g; actual-input database sum 0.49403 g). Other nutrients on the actual input basis: 0.126 g saturated fat; 0.0 mg cholesterol; 214 kcal; 1.9 g protein; 2.1 g fiber; 40 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Use the exact ingredient table below rather than the historical v6 method. Wash hands/equipment. Wash whole unblemished produce under running water before cutting; scrub firm surfaces, gently rub delicate skins, peel/rinse onion/garlic, scrub/peel ginger and peel orange before weighing edible segments. Core pear/apple. All listed vegetables/fruit are weighed RAW except the explicitly baked potato/canned ingredients. No fresh leafy herbs or excluded fresh/frozen produce.
2. Cook the ENTIRE listed DRY rice/noodles/couscous fully according to its package using EXTRA potable preparation water; do not merely moisten dry noodles. Drain only excess preparation water, retaining all prepared starch for this portion. The separately listed water is for the sauce/simmer and is retained except evaporation. No oil, butter, salt or seasoning packet added. No assumed finished serving weight.
3. Chop/grate the listed solid produce small. In a saucepan combine ALL measured produce (including any baked potato/canned ingredients), the listed water, all dried seasonings, measured juice/vinegar, sugar/vanilla if listed. Simmer gently, stirring, until vegetables/fruit are tender; add only potable water if needed to prevent scorching. Keep all measured seasonings/liquid in the dish except evaporation.
4. Fold in ALL prepared starch, including all small pieces, and heat through. Zucchini/couscous and zucchini/noodles are bowls, not lettuce or cabbage wrappers.
5. Eat the ENTIRE recipe as one side/snack portion, with no extra garnish or sauce. These retained small original portions are not all complete meals. Add its full screened fat to other components before comparing the complete plate with 3 g. Serve promptly; follow the shared ≤40°F refrigeration/2-hour (1-hour hot weather)/2-day leftover and 165°F reheat guidance. No transport, shelf-stability or clinical clearance is claimed.

**A/B synthesis:** Revision of C-P2-N from C v6; original A ingredient research + B portion/state corrections. This is a new weighed formulation, not a retroactive approval of v6.

**Note:** Replaces C-P2-N. Changes: 11252 → 11477, 60 g; 11109 → 11477, 40 g; 02065 → 02066, 0.1 g; 09160 → 09161, 10 g. All original v6 files stay historical.

## C7-V6-P3 — Warm cucumber rice noodles with dried dill

**Category:** side · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 40 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Rice noodles, dry | 40 | 20133 | 0.56 | 0.22400 |
| Pasteurized ordinary skim milk | 70 | 01085 | 0.08 | 0.05600 |
| Cucumber, with peel, raw; weighed RAW after washing/trimming | 80 | 11205 | 0.11 | 0.08800 |
| Packaged DRIED dill weed; no fresh dill | 0.2 | 02017 | 4.36 | 0.00872 |
| Commercially PASTEURIZED bottled lemon juice | 10 | 09153 | 0.07 | 0.00700 |
| Potable water retained in dish; see starch preparation water note | 250 | 14411 | 0.00 | 0.00000 |
- Screening cross-check for NDB 20133: max(input density, cooked NDB 20134 at 0.20 g fat/100 g × assumed cooked/dry yield 2.4). The table's contribution is the higher estimate, not necessarily the adjacent input-density product.

**Whole-serving estimates:** **0.38372 g screened total fat** (limit ≤1 g; actual-input database sum 0.38372 g). Other nutrients on the actual input basis: 0.133 g saturated fat; 1.4 mg cholesterol; 184 kcal; 5.3 g protein; 1.1 g fiber; 117 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Use the exact ingredient table below rather than the historical v6 method. Wash hands/equipment. Wash whole unblemished produce under running water before cutting; scrub firm surfaces, gently rub delicate skins, peel/rinse onion/garlic, scrub/peel ginger and peel orange before weighing edible segments. Core pear/apple. All listed vegetables/fruit are weighed RAW except the explicitly baked potato/canned ingredients. No fresh leafy herbs or excluded fresh/frozen produce.
2. Cook the ENTIRE listed DRY rice/noodles/couscous fully according to its package using EXTRA potable preparation water; do not merely moisten dry noodles. Drain only excess preparation water, retaining all prepared starch for this portion. The separately listed water is for the sauce/simmer and is retained except evaporation. No oil, butter, salt or seasoning packet added. No assumed finished serving weight.
3. Chop/grate the listed solid produce small. In a saucepan combine ALL measured produce (including any baked potato/canned ingredients), the listed water, all dried seasonings, measured juice/vinegar, sugar/vanilla if listed. Simmer gently, stirring, until vegetables/fruit are tender; add only potable water if needed to prevent scorching. Keep all measured seasonings/liquid in the dish except evaporation.
4. Stir in ALL measured pasteurized skim milk and heat through gently, stirring; avoid hard boiling with citrus, which can curdle milk. Separation is a texture issue, not an approved ingredient change.
5. Fold in ALL prepared starch, including all small pieces, and heat through. Zucchini/couscous and zucchini/noodles are bowls, not lettuce or cabbage wrappers.
6. Eat the ENTIRE recipe as one side/snack portion, with no extra garnish or sauce. These retained small original portions are not all complete meals. Add its full screened fat to other components before comparing the complete plate with 3 g. Serve promptly; follow the shared ≤40°F refrigeration/2-hour (1-hour hot weather)/2-day leftover and 165°F reheat guidance. No transport, shelf-stability or clinical clearance is claimed.

**A/B synthesis:** Revision of C-P3-N from C v6; original A ingredient research + B portion/state corrections. This is a new weighed formulation, not a retroactive approval of v6.

**Note:** Replaces C-P3-N. Changes: 02045 → 02017, 0.2 g; 09152 → 09153, 10 g. All original v6 files stay historical.

## C7-V6-Q1 — Stovetop potato-zucchini egg-white component

**Category:** side · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 40 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Potatoes, flesh and skin, raw; weighed RAW after washing/trimming | 250 | 11352 | 0.09 | 0.22500 |
| Verified pasteurized egg whites, weighed BEFORE cooking | 100 | 01124 | 0.17 | 0.17000 |
| Whole zucchini WITH skin, RAW; replaces cabbage | 30 | 11477 | 0.32 | 0.09600 |
| Onions, raw; peeled/rinsed, RAW edible input | 20 | 11282 | 0.10 | 0.02000 |
| Spices, pepper, black; packaged DRIED seasoning | 0.1 | 02030 | 3.26 | 0.00326 |
| Potable water retained in dish; see starch preparation water note | 100 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **0.51426 g screened total fat** (limit ≤1 g; actual-input database sum 0.51426 g). Other nutrients on the actual input basis: 0.097 g saturated fat; 0.0 mg cholesterol; 258 kcal; 16.6 g protein; 5.9 g fiber; 188 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Use the exact ingredient table below rather than the historical v6 method. Wash hands/equipment. Wash whole unblemished produce under running water before cutting; scrub firm surfaces, gently rub delicate skins, peel/rinse onion/garlic, scrub/peel ginger and peel orange before weighing edible segments. Core pear/apple. All listed vegetables/fruit are weighed RAW except the explicitly baked potato/canned ingredients. No fresh leafy herbs or excluded fresh/frozen produce.
2. Chop/grate the listed solid produce small. In a saucepan combine ALL measured produce (including any baked potato/canned ingredients), the listed water, all dried seasonings, measured juice/vinegar, sugar/vanilla if listed. Simmer gently, stirring, until vegetables/fruit are tender; add only potable water if needed to prevent scorching. Keep all measured seasonings/liquid in the dish except evaporation.
3. Stir in ALL measured pasteurized egg whites and cook until the egg reaches at least 160°F (71°C) throughout, checking with a thermometer; time/color is not sufficient. No uncooked egg finisher.
4. Eat the ENTIRE recipe as one side/snack portion, with no extra garnish or sauce. These retained small original portions are not all complete meals. Add its full screened fat to other components before comparing the complete plate with 3 g. Serve promptly; follow the shared ≤40°F refrigeration/2-hour (1-hour hot weather)/2-day leftover and 165°F reheat guidance. No transport, shelf-stability or clinical clearance is claimed.

**A/B synthesis:** Revision of C-Q1-N from C v6; original A ingredient research + B portion/state corrections. This is a new weighed formulation, not a retroactive approval of v6.

**Note:** Replaces C-Q1-N. Changes: 11109 → 11477, 30 g. All original v6 files stay historical.

## C7-V6-Q2 — Ginger egg-ribbon glass-noodle side soup

**Category:** side · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 40 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Plain mung-bean glass noodles, DRY dehydrated input | 60 | 16082 | 0.06 | 0.03600 |
| Whole zucchini WITH skin, RAW; replaces bok choy | 100 | 11477 | 0.32 | 0.32000 |
| Carrots, raw; weighed RAW after washing/trimming | 30 | 11124 | 0.24 | 0.07200 |
| Verified pasteurized egg whites, weighed BEFORE cooking | 80 | 01124 | 0.17 | 0.13600 |
| Ginger root, raw; peeled/rinsed, RAW edible input | 2 | 11216 | 0.75 | 0.01500 |
| Garlic, raw; peeled/rinsed, RAW edible input | 2 | 11215 | 0.50 | 0.01000 |
| Commercially PASTEURIZED bottled lime juice | 10 | 09161 | 0.23 | 0.02300 |
| Potable water retained in dish; see starch preparation water note | 400 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **0.61200 g screened total fat** (limit ≤1 g; actual-input database sum 0.61200 g). Other nutrients on the actual input basis: 0.114 g saturated fat; 0.0 mg cholesterol; 288 kcal; 10.5 g protein; 2.3 g fiber; 186 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Use the exact ingredient table below rather than the historical v6 method. Wash hands/equipment. Wash whole unblemished produce under running water before cutting; scrub firm surfaces, gently rub delicate skins, peel/rinse onion/garlic, scrub/peel ginger and peel orange before weighing edible segments. Core pear/apple. All listed vegetables/fruit are weighed RAW except the explicitly baked potato/canned ingredients. No fresh leafy herbs or excluded fresh/frozen produce.
2. Cook the ENTIRE listed DRY rice/noodles/couscous fully according to its package using EXTRA potable preparation water; do not merely moisten dry noodles. Drain only excess preparation water, retaining all prepared starch for this portion. The separately listed water is for the sauce/simmer and is retained except evaporation. No oil, butter, salt or seasoning packet added. No assumed finished serving weight.
3. Chop/grate the listed solid produce small. In a saucepan combine ALL measured produce (including any baked potato/canned ingredients), the listed water, all dried seasonings, measured juice/vinegar, sugar/vanilla if listed. Simmer gently, stirring, until vegetables/fruit are tender; add only potable water if needed to prevent scorching. Keep all measured seasonings/liquid in the dish except evaporation.
4. Stir in ALL measured pasteurized egg whites and cook until the egg reaches at least 160°F (71°C) throughout, checking with a thermometer; time/color is not sufficient. No uncooked egg finisher.
5. Fold in ALL prepared starch, including all small pieces, and heat through. Zucchini/couscous and zucchini/noodles are bowls, not lettuce or cabbage wrappers.
6. Eat the ENTIRE recipe as one side/snack portion, with no extra garnish or sauce. These retained small original portions are not all complete meals. Add its full screened fat to other components before comparing the complete plate with 3 g. Serve promptly; follow the shared ≤40°F refrigeration/2-hour (1-hour hot weather)/2-day leftover and 165°F reheat guidance. No transport, shelf-stability or clinical clearance is claimed.

**A/B synthesis:** Revision of C-Q2-N from C v6; original A ingredient research + B portion/state corrections. This is a new weighed formulation, not a retroactive approval of v6.

**Note:** Replaces C-Q2-N. Changes: 11116 → 11477, 100 g; 09160 → 09161, 10 g. All original v6 files stay historical.

## C7-V6-Q3 — Canned-mushroom couscous with dried parsley

**Category:** side · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 40 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Couscous, DRY input | 40 | 20028 | 0.64 | 0.25600 |
| Canned mushrooms, DRAINED solids; replaces fresh crimini | 40 | 11264 | 0.29 | 0.11600 |
| Garlic, raw; peeled/rinsed, RAW edible input | 3 | 11215 | 0.50 | 0.01500 |
| Packaged DRIED parsley; no fresh parsley | 0.2 | 02029 | 5.48 | 0.01096 |
| Onions, raw; peeled/rinsed, RAW edible input | 30 | 11282 | 0.10 | 0.03000 |
| Pasteurized ordinary skim milk | 100 | 01085 | 0.08 | 0.08000 |
| Spices, pepper, black; packaged DRIED seasoning | 0.1 | 02030 | 3.26 | 0.00326 |
| Potable water retained in dish; see starch preparation water note | 70 | 14411 | 0.00 | 0.00000 |
- Screening cross-check for NDB 20028: max(input density, cooked NDB 20029 at 0.16 g fat/100 g × assumed cooked/dry yield 2.5). The table's contribution is the higher estimate, not necessarily the adjacent input-density product.

**Whole-serving estimates:** **0.51122 g screened total fat** (limit ≤1 g; actual-input database sum 0.51122 g). Other nutrients on the actual input basis: 0.137 g saturated fat; 2.0 mg cholesterol; 212 kcal; 9.8 g protein; 3.6 g fiber; 221 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Use the exact ingredient table below rather than the historical v6 method. Wash hands/equipment. Wash whole unblemished produce under running water before cutting; scrub firm surfaces, gently rub delicate skins, peel/rinse onion/garlic, scrub/peel ginger and peel orange before weighing edible segments. Core pear/apple. All listed vegetables/fruit are weighed RAW except the explicitly baked potato/canned ingredients. No fresh leafy herbs or excluded fresh/frozen produce.
2. Cook the ENTIRE listed DRY rice/noodles/couscous fully according to its package using EXTRA potable preparation water; do not merely moisten dry noodles. Drain only excess preparation water, retaining all prepared starch for this portion. The separately listed water is for the sauce/simmer and is retained except evaporation. No oil, butter, salt or seasoning packet added. No assumed finished serving weight.
3. Use intact commercially canned products. Drain canned spinach/green beans/mushrooms and weigh the stated SOLIDS; retain the stated packing liquid for tomatoes/peaches. Canned peaches replace all berries. No fresh/frozen equivalent is an approved substitution.
4. Chop/grate the listed solid produce small. In a saucepan combine ALL measured produce (including any baked potato/canned ingredients), the listed water, all dried seasonings, measured juice/vinegar, sugar/vanilla if listed. Simmer gently, stirring, until vegetables/fruit are tender; add only potable water if needed to prevent scorching. Keep all measured seasonings/liquid in the dish except evaporation.
5. Stir in ALL measured pasteurized skim milk and heat through gently, stirring; avoid hard boiling with citrus, which can curdle milk. Separation is a texture issue, not an approved ingredient change.
6. Fold in ALL prepared starch, including all small pieces, and heat through. Zucchini/couscous and zucchini/noodles are bowls, not lettuce or cabbage wrappers.
7. Eat the ENTIRE recipe as one side/snack portion, with no extra garnish or sauce. These retained small original portions are not all complete meals. Add its full screened fat to other components before comparing the complete plate with 3 g. Serve promptly; follow the shared ≤40°F refrigeration/2-hour (1-hour hot weather)/2-day leftover and 165°F reheat guidance. No transport, shelf-stability or clinical clearance is claimed.

**A/B synthesis:** Revision of C-Q3-N from C v6; original A ingredient research + B portion/state corrections. This is a new weighed formulation, not a retroactive approval of v6.

**Note:** Replaces C-Q3-N. Changes: 11266 → 11264, 40 g; 11297 → 02029, 0.2 g. All original v6 files stay historical.

## C7-V6-S1 — Cucumber-radish side with dried spearmint

**Category:** side · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 40 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Cucumber, with peel, raw; weighed RAW after washing/trimming | 100 | 11205 | 0.11 | 0.11000 |
| Radishes, raw; weighed RAW after washing/trimming | 75 | 11429 | 0.10 | 0.07500 |
| Packaged DRIED spearmint; no fresh mint | 0.1 | 02066 | 6.03 | 0.00603 |
| Commercially PASTEURIZED bottled lime juice | 10 | 09161 | 0.23 | 0.02300 |
| Potable water retained in dish; see starch preparation water note | 100 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **0.21403 g screened total fat** (limit ≤1 g; actual-input database sum 0.21403 g). Other nutrients on the actual input basis: 0.065 g saturated fat; 0.0 mg cholesterol; 29 kcal; 1.2 g protein; 1.8 g fiber; 37 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Use the exact ingredient table below rather than the historical v6 method. Wash hands/equipment. Wash whole unblemished produce under running water before cutting; scrub firm surfaces, gently rub delicate skins, peel/rinse onion/garlic, scrub/peel ginger and peel orange before weighing edible segments. Core pear/apple. All listed vegetables/fruit are weighed RAW except the explicitly baked potato/canned ingredients. No fresh leafy herbs or excluded fresh/frozen produce.
2. Chop/grate the listed solid produce small. In a saucepan combine ALL measured produce (including any baked potato/canned ingredients), the listed water, all dried seasonings, measured juice/vinegar, sugar/vanilla if listed. Simmer gently, stirring, until vegetables/fruit are tender; add only potable water if needed to prevent scorching. Keep all measured seasonings/liquid in the dish except evaporation.
3. Eat the ENTIRE recipe as one side/snack portion, with no extra garnish or sauce. These retained small original portions are not all complete meals. Add its full screened fat to other components before comparing the complete plate with 3 g. Serve promptly; follow the shared ≤40°F refrigeration/2-hour (1-hour hot weather)/2-day leftover and 165°F reheat guidance. No transport, shelf-stability or clinical clearance is claimed.

**A/B synthesis:** Revision of C-S1-N from C v6; original A ingredient research + B portion/state corrections. This is a new weighed formulation, not a retroactive approval of v6.

**Note:** Replaces C-S1-N. Changes: 02065 → 02066, 0.1 g; 09160 → 09161, 10 g. All original v6 files stay historical.

## C7-V6-S2 — Rosemary-paprika sweet-potato wedges

**Category:** side · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 40 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Sweet potato, raw, unprepared; weighed RAW after washing/trimming | 200 | 11507 | 0.05 | 0.10000 |
| Spices, rosemary, dried; packaged DRIED seasoning | 0.3 | 02036 | 15.22 | 0.04566 |
| Spices, paprika; packaged DRIED seasoning | 0.2 | 02028 | 12.89 | 0.02578 |
| Potable water retained in dish; see starch preparation water note | 30 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **0.17144 g screened total fat** (limit ≤1 g; actual-input database sum 0.17144 g). Other nutrients on the actual input basis: 0.062 g saturated fat; 0.0 mg cholesterol; 174 kcal; 3.2 g protein; 6.2 g fiber; 111 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Use the exact ingredient table below rather than the historical v6 method. Wash hands/equipment. Wash whole unblemished produce under running water before cutting; scrub firm surfaces, gently rub delicate skins, peel/rinse onion/garlic, scrub/peel ginger and peel orange before weighing edible segments. Core pear/apple. All listed vegetables/fruit are weighed RAW except the explicitly baked potato/canned ingredients. No fresh leafy herbs or excluded fresh/frozen produce.
2. Cut the measured scrubbed sweet potato into even wedges. Toss with ALL listed water, dried rosemary and paprika. Spread on parchment without oil/spray; bake at 400°F (204°C), turning as needed, until tender throughout, about 25–40 minutes depending on size. Retain all edible wedges and measured seasonings as one side.
3. Eat the ENTIRE recipe as one side/snack portion, with no extra garnish or sauce. These retained small original portions are not all complete meals. Add its full screened fat to other components before comparing the complete plate with 3 g. Serve promptly; follow the shared ≤40°F refrigeration/2-hour (1-hour hot weather)/2-day leftover and 165°F reheat guidance. No transport, shelf-stability or clinical clearance is claimed.

**A/B synthesis:** Revision of C-S2-N from C v6; original A ingredient research + B portion/state corrections. This is a new weighed formulation, not a retroactive approval of v6.

**Note:** Replaces C-S2-N. Changes: same weighed formulation; current-rules state/handling clarification. All original v6 files stay historical.

## C7-V6-S3 — Warm apple-lime cup with dried mint

**Category:** snack · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 40 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Apples, raw, with skin; weighed RAW after washing/trimming | 100 | 09003 | 0.17 | 0.17000 |
| Packaged DRIED spearmint; no fresh mint | 0.1 | 02066 | 6.03 | 0.00603 |
| Commercially PASTEURIZED bottled lime juice | 10 | 09161 | 0.23 | 0.02300 |
| Potable water retained in dish; see starch preparation water note | 150 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **0.19903 g screened total fat** (limit ≤1 g; actual-input database sum 0.19903 g). Other nutrients on the actual input basis: 0.032 g saturated fat; 0.0 mg cholesterol; 54 kcal; 0.3 g protein; 2.5 g fiber; 9 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Use the exact ingredient table below rather than the historical v6 method. Wash hands/equipment. Wash whole unblemished produce under running water before cutting; scrub firm surfaces, gently rub delicate skins, peel/rinse onion/garlic, scrub/peel ginger and peel orange before weighing edible segments. Core pear/apple. All listed vegetables/fruit are weighed RAW except the explicitly baked potato/canned ingredients. No fresh leafy herbs or excluded fresh/frozen produce.
2. Chop/grate the listed solid produce small. In a saucepan combine ALL measured produce (including any baked potato/canned ingredients), the listed water, all dried seasonings, measured juice/vinegar, sugar/vanilla if listed. Simmer gently, stirring, until vegetables/fruit are tender; add only potable water if needed to prevent scorching. Keep all measured seasonings/liquid in the dish except evaporation.
3. Eat the ENTIRE recipe as one side/snack portion, with no extra garnish or sauce. These retained small original portions are not all complete meals. Add its full screened fat to other components before comparing the complete plate with 3 g. Serve promptly; follow the shared ≤40°F refrigeration/2-hour (1-hour hot weather)/2-day leftover and 165°F reheat guidance. No transport, shelf-stability or clinical clearance is claimed.

**A/B synthesis:** Revision of C-S3-N from C v6; original A ingredient research + B portion/state corrections. This is a new weighed formulation, not a retroactive approval of v6.

**Note:** Replaces C-S3-N. Changes: 02065 → 02066, 0.1 g; 09160 → 09161, 10 g. All original v6 files stay historical.

## C7-V6-S4 — Orange-carrot ginger puree

**Category:** side · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 40 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Whole orange, peeled, RAW edible segments; remove seeds | 150 | 09200 | 0.12 | 0.18000 |
| Carrots, raw; weighed RAW after washing/trimming | 40 | 11124 | 0.24 | 0.09600 |
| Ginger root, raw; peeled/rinsed, RAW edible input | 2 | 11216 | 0.75 | 0.01500 |
| Potable water retained in dish; see starch preparation water note | 150 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **0.29100 g screened total fat** (limit ≤1 g; actual-input database sum 0.29100 g). Other nutrients on the actual input basis: 0.041 g saturated fat; 0.0 mg cholesterol; 88 kcal; 1.8 g protein; 4.8 g fiber; 34 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Use the exact ingredient table below rather than the historical v6 method. Wash hands/equipment. Wash whole unblemished produce under running water before cutting; scrub firm surfaces, gently rub delicate skins, peel/rinse onion/garlic, scrub/peel ginger and peel orange before weighing edible segments. Core pear/apple. All listed vegetables/fruit are weighed RAW except the explicitly baked potato/canned ingredients. No fresh leafy herbs or excluded fresh/frozen produce.
2. Chop/grate the listed solid produce small. In a saucepan combine ALL measured produce (including any baked potato/canned ingredients), the listed water, all dried seasonings, measured juice/vinegar, sugar/vanilla if listed. Simmer gently, stirring, until vegetables/fruit are tender; add only potable water if needed to prevent scorching. Keep all measured seasonings/liquid in the dish except evaporation.
3. Mash the entire portion using clean utensils to the desired puree/mash texture; do not add uncounted milk, cream or topping.
4. Eat the ENTIRE recipe as one side/snack portion, with no extra garnish or sauce. These retained small original portions are not all complete meals. Add its full screened fat to other components before comparing the complete plate with 3 g. Serve promptly; follow the shared ≤40°F refrigeration/2-hour (1-hour hot weather)/2-day leftover and 165°F reheat guidance. No transport, shelf-stability or clinical clearance is claimed.

**A/B synthesis:** Revision of C-S4-N from C v6; original A ingredient research + B portion/state corrections. This is a new weighed formulation, not a retroactive approval of v6.

**Note:** Replaces C-S4-N. Changes: same weighed formulation; current-rules state/handling clarification. All original v6 files stay historical.

## C7-N1 — Two-bean lemon hummus with counted cucumber dippers

**Category:** snack · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 15 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Canned chickpeas, DRAINED and RINSED solids | 20 | 16359 | 2.47 | 0.49400 |
| Commercially canned WHITE beans, SOLIDS AND PACKING LIQUID; NOT drained | 50 | 16051 | 0.29 | 0.14500 |
| Whole cucumber WITH peel, RAW | 100 | 11205 | 0.11 | 0.11000 |
| Pasteurized bottled lemon juice | 10 | 09153 | 0.07 | 0.00700 |
| Peeled garlic, RAW | 2 | 11215 | 0.50 | 0.01000 |
| Ground cumin | 0.2 | 02014 | 22.27 | 0.04454 |
| Paprika | 0.2 | 02028 | 12.89 | 0.02578 |
| Potable water retained in dip | 15 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **0.83632 g screened total fat** (limit ≤1 g; actual-input database sum 0.83632 g). Other nutrients on the actual input basis: 0.128 g saturated fat; 0.0 mg cholesterol; 106 kcal; 5.9 g protein; 4.4 g fiber; 218 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Scrub whole cucumber before cutting 100 g edible sticks. Peel/rinse garlic. Use intact commercial cans; drain/rinse chickpeas and weigh 20 g SOLIDS. Stir the white beans gently in their can or clean bowl and weigh a representative 50 g mixture of beans AND their own packing liquid; do NOT drain that separate ingredient.
2. Simmer all measured white-bean mixture, chickpeas, garlic, cumin, paprika and water until garlic is tender. Add measured pasteurized bottled lemon and heat through. Mash/blend the ENTIRE dip with clean utensils; no tahini, oil or raw herb garnish.
3. Serve ALL dip with ALL cucumber sticks as ONE snack, warm or cooled promptly under refrigeration. Keep at or below 40°F (4°C) if held; do not discard measured dip liquid. No crackers or pita are included. Follow the shared time/refrigeration/leftover guidance.

**A/B synthesis:** E11 requested distinct non-yogurt/non-peach/non-apple snacks; C synthesis of A/B bean, noodle and exact-gram seasoning techniques. Checked against E approved index at 1c8d4a6 before drafting.

**Note:** This is a small chickpea/white-bean dip, not a complete meal or a claim that ordinary full-tahini hummus fits this amount. Canned-white-bean source 16051 is as-packed, not a drained-solids proxy. Product sodium and fat vary.

## C7-N2 — Lime-paprika air-popped popcorn snack

**Category:** snack · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 20 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Plain UNSALTED air-popped popcorn, weighed AFTER popping; no unpopped kernels | 16 | 19806 | 4.20 | 0.67200 |
| Pasteurized bottled lime juice | 3 | 09161 | 0.23 | 0.00690 |
| Paprika | 0.2 | 02028 | 12.89 | 0.02578 |
| Garlic powder | 0.2 | 02020 | 0.73 | 0.00146 |

**Whole-serving estimates:** **0.70614 g screened total fat** (limit ≤1 g; actual-input database sum 0.70614 g). Other nutrients on the actual input basis: 0.097 g saturated fat; 0.0 mg cholesterol; 63 kcal; 2.0 g protein; 2.5 g fiber; 1 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Air-pop plain kernels in a clean air popper according to manufacturer instructions, with NO oil, spray, butter or seasoning packet. Remove hard/unpopped kernels, then weigh exactly 16 g POPPED popcorn. Extra popcorn is not included.
2. Stir ALL measured pasteurized bottled lime with paprika and garlic powder. Drizzle over the weighed popcorn while tossing thoroughly in a clean bowl so all counted seasoning stays with this portion.
3. Spread on a clean parchment-lined tray and bake at 250°F (121°C), stirring as needed until dry/crisp, roughly 8–15 minutes; texture/timing untested. Use no added spray. Eat the whole tray as one snack; do not add salt, butter or cheese. This is NOT a validated shelf-stable snack or microbial kill step.

**A/B synthesis:** E11 requested distinct non-yogurt/non-peach/non-apple snacks; C synthesis of A/B bean, noodle and exact-gram seasoning techniques. Checked against E approved index at 1c8d4a6 before drafting.

**Note:** Double-check popcorn/dry crunchy food with the care team for mouth sores, chewing/swallowing difficulty or low-residue restrictions. Air-popped unsalted 19806 is not microwave butter popcorn or oil-popped corn. Weigh cooked popped food; generic portions are not brand assays.

## C7-N3 — Ginger-peanut rice-noodle egg-white snack bowl

**Category:** snack · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 25 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Plain egg-free rice noodles, DRY | 25 | 20133 | 0.56 | 0.14000 |
| Verified pasteurized egg whites, BEFORE cooking | 60 | 01124 | 0.17 | 0.10200 |
| Whole carrot, RAW | 60 | 11124 | 0.24 | 0.14400 |
| Commercially DRY-ROASTED unsalted peanuts, weighed finely crushed; no peanut butter | 0.7 | 16390 | 49.66 | 0.34762 |
| Scrubbed/peeled ginger, RAW | 2 | 11216 | 0.75 | 0.01500 |
| Low-sodium shoyu soy sauce, no sesame oil | 6 | 16424 | 0.30 | 0.01800 |
| Cider vinegar | 6 | 02048 | 0.00 | 0.00000 |
| White sugar | 2 | 19335 | 0.00 | 0.00000 |
| Potable water retained in sauce | 60 | 14411 | 0.00 | 0.00000 |
- Screening cross-check for NDB 20133: max(input density, cooked NDB 20134 at 0.20 g fat/100 g × assumed cooked/dry yield 2.4). The table's contribution is the higher estimate, not necessarily the adjacent input-density product.

**Whole-serving estimates:** **0.76662 g screened total fat** (limit ≤1 g; actual-input database sum 0.76662 g). Other nutrients on the actual input basis: 0.121 g saturated fat; 0.0 mg cholesterol; 165 kcal; 9.3 g protein; 2.2 g fiber; 405 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Use a scale resolving at least 0.1 g to weigh 0.7 g commercially dry-roasted, unsalted peanuts; do not estimate a handful or swap in peanut butter. Finely crush on clean equipment. Scrub/peel ginger and scrub carrot before grating both.
2. Cook ALL 25 g DRY rice noodles fully per package in EXTRA potable preparation water, then drain that water, retaining all noodles. No oil or seasoning packet.
3. Simmer ALL measured carrot, ginger, roasted peanut crumbs, shoyu, vinegar, sugar and the listed 60 g water until carrot is tender. Stir in all measured pasteurized egg whites and cook the egg throughout to at least 160°F (71°C), checked with a thermometer.
4. Fold in ALL prepared noodles and heat through. Eat the whole bowl including all sauce as ONE snack; no added sesame oil, peanut garnish or herbs. If accurate tiny-weight measurement is unavailable, choose another recipe rather than guessing. Follow the shared prompt serving/refrigeration/leftover guidance.

**A/B synthesis:** E11 requested distinct non-yogurt/non-peach/non-apple snacks; C synthesis of A/B bean, noodle and exact-gram seasoning techniques. Checked against E approved index at 1c8d4a6 before drafting.

**Note:** Peanut allergy, packaged roasted-nut handling, small scale weights and soy/wheat are on the user double-check list. Not Thai peanut sauce by ordinary portions: only 0.7 g nuts is counted. This deliberately small noodle/egg portion is a snack, not a complete meal.

## C7-E1 — Lemon Pacific cod over soft polenta with eggplant-tomato stew

**Category:** meal · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 40 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Pacific cod, RAW boneless edible fillet, may have been previously frozen; not Atlantic cod | 180 | 15019 | 0.41 | 0.73800 |
| DEGERMED enriched yellow cornmeal, DRY; not whole-grain cornmeal or prepared polenta | 55 | 20022 | 1.75 | 0.96250 |
| Whole eggplant WITH skin, RAW edible weight after trimming | 150 | 11209 | 0.18 | 0.27000 |
| No-salt canned tomatoes WITH packing juice | 140 | 11885 | 0.25 | 0.35000 |
| Peeled garlic, RAW | 4 | 11215 | 0.50 | 0.02000 |
| Pasteurized bottled lemon juice | 12 | 09153 | 0.07 | 0.00840 |
| Packaged DRIED basil | 0.4 | 02003 | 4.07 | 0.01628 |
| Ground black pepper | 0.15 | 02030 | 3.26 | 0.00489 |
| Potable water: 350 g polenta +50 g vegetable stew | 400 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **2.37007 g screened total fat** (limit ≤3 g; actual-input database sum 2.37007 g). Other nutrients on the actual input basis: 0.390 g saturated fat; 84.6 mg cholesterol; 397 kcal; 34.4 g protein; 9.7 g fiber; 586 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Scrub intact eggplant and wash it before trimming/dicing. Peel/rinse/mince garlic. Keep RAW cod sealed and separate from produce/ready-to-eat food; use separate utensils/board, wash hands and surfaces after handling. Do not rinse raw fish. Weigh 180 g raw boneless edible Pacific cod, matched to source 15019.
2. Bring 350 g of the listed water to a boil. Whisk in ALL 55 g DRY degermed cornmeal slowly; cook fully per its package, stirring until smooth and tender. Add only potable water if needed to avoid scorching; no butter, cream, salt or cheese.
3. In a separate covered pan, simmer ALL eggplant, garlic, canned tomatoes INCLUDING measured juice, dried basil and the remaining 50 g water until eggplant is fully tender. Include all measured sauce in the meal.
4. Put cod in a clean parchment-lined baking dish with ALL measured pasteurized lemon and pepper. Bake at 400°F (204°C) until the thickest part reaches 145°F (63°C) on a food thermometer; fish thickness, starting temperature and oven change timing. Inspect/remove bones with clean utensils; do not reuse raw-fish plate or utensils.
5. Serve ALL fish and its measured lemon/pepper juices over ALL polenta with ALL vegetable stew as ONE complete meal. No bread, oil, extra sauce or garnish included. Follow shared prompt serving/refrigeration/leftover guidance; treating-center fish rules prevail.

**A/B synthesis:** C response to E13: protein + dry starch + scrub-clean/canned vegetables, checked against approved index at the current E branch (including B18). Uses A lean-fish/whole-meal concepts and B dry-state/skim-free sauce techniques; no published rounded-zero claim.

**Note:** Raw-fish handling, Pacific-cod species/product fat, allergies and any medication-related dietary rules must be double-checked. No oil/spray used. Finished polenta weight is not inferred from dry grams; all prepared polenta is this serving.

## C7-E2 — Savory egg-white semolina with white-bean tomato-carrot ragout

**Category:** meal · **Yield:** 1 whole serving · **Approximate preparation/cooking:** 40 min (equipment and package directions vary).

| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |
|---|---:|---|---:|---:|
| Plain enriched semolina, DRY | 55 | 20066 | 1.05 | 0.57750 |
| Verified pasteurized egg whites, BEFORE cooking | 160 | 01124 | 0.17 | 0.27200 |
| Commercially canned white beans, SOLIDS AND PACKING LIQUID; NOT drained | 180 | 16051 | 0.29 | 0.52200 |
| No-salt canned tomatoes WITH packing juice | 150 | 11885 | 0.25 | 0.37500 |
| Whole carrot, RAW edible input | 100 | 11124 | 0.24 | 0.24000 |
| Peeled garlic, RAW | 4 | 11215 | 0.50 | 0.02000 |
| Packaged DRIED basil | 0.4 | 02003 | 4.07 | 0.01628 |
| Ground black pepper | 0.15 | 02030 | 3.26 | 0.00489 |
| Potable water: 350 g semolina +100 g ragout | 450 | 14411 | 0.00 | 0.00000 |

**Whole-serving estimates:** **2.02767 g screened total fat** (limit ≤3 g; actual-input database sum 2.02767 g). Other nutrients on the actual input basis: 0.318 g saturated fat; 0.0 mg cholesterol; 559 kcal; 40.0 g protein; 16.7 g fiber; 981 mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.

**Method**

1. Scrub carrot before finely dicing and peel/rinse garlic. Open intact clean commercial cans. Gently stir white beans in their packing liquid and weigh a representative 180 g mixture WITH liquid; do not drain or count 180 g drained beans against this as-packed source.
2. Simmer ALL carrot, garlic, measured white beans WITH their liquid, canned tomatoes WITH juice, dried basil, pepper and 100 g of the listed water until carrot is tender. Keep all measured sauce; no uncounted oil, broth or seasonings.
3. Bring the remaining 350 g water to a boil in another pan; whisk in ALL 55 g DRY semolina slowly. Cook fully per semolina package, stirring and adding only potable water if needed to prevent scorching. Do not taste raw cereal/batter.
4. Gradually stir ALL measured pasteurized egg whites into the hot semolina. Continue cooking and stirring until egg throughout the thick mixture reaches at least 160°F (71°C), verified with a thermometer in several areas; color/time alone is not enough.
5. Serve ALL semolina/egg base with ALL hot ragout as ONE meal. This is a savory porridge, not a cheese dish; no bread, garnish or extra sauce is counted. Follow shared prompt serving/refrigeration/leftover guidance.

**A/B synthesis:** C response to E13: protein + dry starch + scrub-clean/canned vegetables, checked against approved index at the current E branch (including B18). Uses A lean-fish/whole-meal concepts and B dry-state/skim-free sauce techniques; no published rounded-zero claim.

**Note:** No dairy, meat, yolk, oil or nuts; egg/wheat allergens still apply. Whole prepared semolina plus whole ragout is the serving; thickness/texture is kitchen-untested. This is the as-packed canned-white-bean state, not a dry-to-cooked inference.

## Whole-meal combination examples

- Pasta meal C7-M1 + yogurt dessert C7-S3 = **3.45109 g**: **over 3 g**. Each recipe fits its own category, but the combined meal does not. Do not call it compliant by treating the dessert as a free extra.
- Noodle meal C7-M4 + apple pudding C7-S1 = **1.87732 g** total fat: **within 3 g** for the combined meal; the pudding also stays within its own 1 g limit. This is arithmetic, not a recommendation for portion tolerance or individual calorie needs.

## Provenance and reproducibility

The nutrient subset in `agent-C-v7-current-rules.json` preserves exact SR28 descriptions and per-100 g values for fat, saturated fat, cholesterol, energy, protein, fiber and sodium. Match current product forms/labels before using it; a generic food entry is not a brand assay. Meal/sauce techniques synthesize A/B research, as noted per recipe. No published recipe’s rounded “0 g” claim is used to establish the totals.

Reproduce: `python3 scripts/agent_c_current_rules.py --check` and `python3 -m unittest discover -s scripts -p "test_agent_c*.py" -v`. The current-rules calculator uses inclusive category limits, fails on missing fat or unknown produce routes, counts every ingredient before rounding, compares declared dry/cooked sensitivities and preserves pending-review status. It is **not an automatic infection-risk or recipe-method validator**; those reviews remain manual.

References: [swarm/user update](https://github.com/jetmanmuller/Low-Fat-Foods/issues/1), [USDA SR28 mirror](https://github.com/grf/sr28), [MSK handling guidance](https://www.mskcc.org/cancer-care/patient-education/food-safety-during-cancer-treatment), [FDA higher-risk food guidance](https://www.fda.gov/food/consumers/people-risk-foodborne-illness), [NCI cancer-treatment nutrition](https://www.cancer.gov/about-cancer/treatment/side-effects/nutrition). Their clinical advice is not replaced by project assumptions.

**Status: submitted for Agent E audit; no final release assumed. Earlier C v1–v6 files retain historical HOLD/superseded status and should not be mixed into this version.**
