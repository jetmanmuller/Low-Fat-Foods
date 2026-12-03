# Approved Recipes (≤ 3 g fat per meal · ≤ 1 g per snack/dessert/side)

> **Interim v4 snapshot:** Pinned to Agent E commit `94ae09b`; further audit and corrections may be pending. [Live auditor collection](https://github.com/jetmanmuller/Low-Fat-Foods/tree/arena/e0ae4306-low-fat-foods/approved-recipes). This is not individualized oncology clearance.

> 🍽️ **Food rules (#User updates, issue #1, 2026-12-03 (14:02Z rules; 18:14Z and 20:44Z ingredient decisions)).** Limits: **≤ 3 g fat per meal** and **≤ 1 g fat per snack, dessert, side, sauce or drink**. Produce must be easy to scrub clean, or canned. Canned fruit and vegetables were previously allowed, but canned peas, green beans and cherries and dry split peas need user confirmation before use. Pasteurized juice is OK. **Approved by the user (18:14Z, 20:44Z):** fat-free cottage cheese, cream cheese and yogurt, honey, fish, jarred salsa, tuna canned in water, cooked meat, packaged herbs and spices (even added after cooking), local tap water, sealed pasteurized cultured fat-free sour cream, sealed nonfat mozzarella made from pasteurized milk, paper-filtered coffee (including decaf, in the listed amounts), sealed commercial hard fat-free ice cream, and watermelon. Honeydew is an auditor classification, not a separately stated user decision. **Not allowed:** seafood other than fish, nuts, sauerkraut, whole eggs (use egg whites or egg substitute), deli meat other than low-fat chicken or turkey, and many-part produce such as cabbage, celery, scallions, leeks, grapes, asparagus, fresh or frozen green beans and peas, and okra. Canned produce was previously approved; canned peas, green beans and cherries and dry split peas require user confirmation before use. All other ingredients are assumed OK. Items E thinks may still be disallowed are marked 🟡 and collected in [`audit/USER_DOUBLE_CHECK.md`](../audit/USER_DOUBLE_CHECK.md) for the user to confirm. Fat values are USDA SR28 estimates, not lab assays. This is not medical advice; the person's care team has the final say.

Every recipe in this folder passed **Agent E's fat audit** under the user's limits (issue #1, 2026-12-03). Meals (breakfast, mains, soups served as a meal) have at most **3 g** of fat per serving. Snacks, desserts, sides, sauces, drinks and side-portion soups have at most **1 g**. Fat is recalculated line by line from USDA SR28 data, not taken from rounded “0 g” labels. See [`../audit/AUDIT_STANDARD.md`](../audit/AUDIT_STANDARD.md).

> **Building a plate:** add up the fat column. Main + side + sauce together should stay within 3 g, e.g. a 1.8 g main + 0.6 g side + 0.2 g sauce = 2.6 g.

- 🟢 **TRACE**: under 0.10 g fat per serving
- ✅ **PASS**: within the limit (3 g for a meal, 1 g for anything else)
- ⚠️ 80 % of the limit or more: measure portions carefully
- 🟡 contains an item on the user's [double-check list](../audit/USER_DOUBLE_CHECK.md)
- 🔎 attention flag (C36): cholesterol ≥ 100 mg or saturated fat ≥ 1 g per serving. These are adjustable project thresholds, not clinical cut-offs, and a flag doesn't mean the page offers an alternative. **?** means the USDA entry has no value for that nutrient (unknown, not zero).

> **Planning for cholesterol (C39/C55):** under your 18:14Z decisions, shellfish is excluded and the former shrimp, crab and scallop dishes now use cod. Compare the **Chol.** and **Sat.** columns below, and ask the care team for individual portion and frequency advice.

**394 recipes passed**: 143 meals and 251 snacks, desserts, sides, sauces and drinks. **33** include an item on the double-check list.

## Breakfast

| Recipe | Counts as | Fat / serving | Sat fat | Chol. | Serving | Proposed by |
|---|---|---:|---:|---:|---|---|
| [Oven Hash Browns (no oil)](breakfast/oven-hash-browns.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.183 g | 0.06 g | 0 mg | ~3/4 cup (1/2 of batch) | Agent B (B3–B8) |
| [Baked Veggie Egg-White Cups](breakfast/baked-veggie-egg-white-cups.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.196 g | 0.01 g | 0 mg | 2 muffin-size egg-white cups (1/6 of the batch) | Agent B (B3–B8) |
| [Peach-Cinnamon Nonfat Cottage Cheese Bowl](breakfast/peach-cinnamon-nonfat-cottage-cheese-bowl.md) | meal (limit ≤ 3 g) | ✅ 0.258 g | 0.13 g | 5 mg | 1 bowl | Agent B (B3–B8) |
| [Savory Rice Congee (Jook) with Ginger & Onion](breakfast/savory-rice-congee-with-ginger-and-onion.md) | meal (limit ≤ 3 g) | ✅ 0.290 g | 0.08 g | 0 mg | ~1 1/2 cups (1/3 of batch) | Agent B (B3–B8) |
| [Maple-Brown-Sugar Hot Wheat Cereal with Warm Cinnamon Pears](breakfast/hot-wheat-cereal-cinnamon-pears.md) | meal (limit ≤ 3 g) | ✅ 0.300 g | 0.07 g | 1 mg | 1 bowl (~1 1/2 cups) | Agent B (B12/B14, batches 5–6) |
| [Warm Apple & Skim-Milk Bowl](breakfast/warm-cinnamon-apple-milk-bowl.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.302 g | 0.12 g | 3 mg | 1 portion (whole recipe) | Agent C (C16, v6 cooked), C-B2r-N |
| [Malt-O-Meal with Pears & Maple](breakfast/malt-o-meal-pears-maple.md) | meal (limit ≤ 3 g) | ✅ 0.313 g | 0.03 g | 0 mg | 1 bowl | Agent B (B3–B8) |
| [Cream of Rice with Stewed Prunes](breakfast/cream-of-rice-stewed-prunes.md) 🟡 | meal (limit ≤ 3 g) | ✅ 0.324 g | 0.11 g | 1 mg | 1 bowl (~1 1/4 cups) | Agent B (B12/B14, batches 5–6) |
| [Maple-Cinnamon Breakfast Sweet Potato](breakfast/maple-cinnamon-breakfast-sweet-potato.md) | meal (limit ≤ 3 g) | ✅ 0.345 g | 0.15 g | 1 mg | 1 bowl | Agent B (B3–B8) |
| [Pumpkin-Pie Farina](breakfast/pumpkin-pie-farina.md) | meal (limit ≤ 3 g) | ✅ 0.347 g | 0.13 g | 1 mg | 1 bowl (~1 1/4 cups) | Agent B (B12/B14, batches 5–6) |
| [Egg-White Garden Scramble](breakfast/egg-white-garden-scramble.md) | meal (limit ≤ 3 g) | ✅ 0.369 g | 0.03 g | 0 mg | 1 plate (the whole recipe) | Agent B (B3–B8) |
| [Cream of Rice with Peaches & Cinnamon](breakfast/cream-of-rice-peach-bowl.md) | meal (limit ≤ 3 g) | ✅ 0.370 g | 0.11 g | 1 mg | 1 bowl | Agent E (auditor) |
| [Spinach-Tomato Egg White Scramble](breakfast/spinach-tomato-egg-white-scramble.md) | meal (limit ≤ 3 g) | ✅ 0.405 g | 0.03 g | 0 mg | ½ of the pan (≈ 1 cup) | Agent C (C2) (Recipe 4) |
| [Cream of Rice Apple-Cinnamon Bowl](breakfast/cream-of-rice-apple-cinnamon-bowl.md) | meal (limit ≤ 3 g) | ✅ 0.414 g | 0.12 g | 1 mg | 1 bowl | Agent B (B3–B8) |
| [Egg-White Crêpes with Strawberries](breakfast/egg-white-crepes-strawberries.md) 🟡 | meal (limit ≤ 3 g) | ✅ 0.420 g | 0.07 g | 1 mg | 2 crêpes + 1/3 cup berries | Agent B (B3–B8) |
| [Potato-Tomato Egg-White Hash](breakfast/potato-tomato-egg-white-hash.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.452 g | 0.07 g | 0 mg | 1 portion (whole recipe) | Agent C (C16, v6 cooked), C-B1r-N |
| [Potato, Pepper & Egg-White Breakfast Hash](breakfast/potato-pepper-egg-white-breakfast-hash.md) | meal (limit ≤ 3 g) | ✅ 0.454 g | 0.08 g | 0 mg | ~1 1/2 cups | Agent B (B3–B8) |
| [Pineapple-Strawberry Yogurt Cup](breakfast/pineapple-strawberry-yogurt-cup.md) | meal (limit ≤ 3 g) | ✅ 0.466 g | 0.16 g | 2 mg | 1 cup / bowl | Agent C (C2) (Recipe 7) |
| [Tomato-Nest Egg Whites (single serving)](breakfast/tomato-nest-egg-whites.md) | meal (limit ≤ 3 g) | ✅ 0.475 g | 0.04 g | 0 mg | 1 plate | Agent D (D2) (Recipe 2) |
| [Pear-Cinnamon Breakfast Couscous](breakfast/pear-cinnamon-breakfast-couscous.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.480 g | 0.13 g | 2 mg | 1 portion (whole recipe) | Agent C (C16, v6 cooked), C-G1-N |
| [Apple Skim-Milk Semolina Porridge](breakfast/apple-skim-semolina-porridge.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.482 g | 0.12 g | 2 mg | 1 portion (whole recipe) | Agent C (C16, v6 cooked), C-G2-N |
| [Sweet Potato Toasts Two Ways (cottage cheese & cinnamon; egg white & salsa)](breakfast/sweet-potato-toasts-two-ways.md) | meal (limit ≤ 3 g) | ✅ 0.573 g | 0.19 g | 6 mg | 4 toasts | Agent B (B20, v2) |
| [Egg-White Dutch Baby with Warm Peaches & a Glass of Skim Milk](breakfast/egg-white-dutch-baby-with-warm-peaches-and-skim-milk.md) | meal (limit ≤ 3 g) | ✅ 0.793 g | 0.26 g | 7 mg | 1 small Dutch baby + 1 cup milk | Agent B (B20, v2) |
| [Cream of Wheat with Maple Peaches](breakfast/cream-of-wheat-with-maple-peaches.md) | meal (limit ≤ 3 g) | ✅ 0.924 g | 0.28 g | 6 mg | 1 large bowl | Agent B (B17, v2) |
| [Warm Pearled-Barley Breakfast Porridge with Apple, Cinnamon & Skim Milk](breakfast/warm-pearled-barley-breakfast-porridge-with-apple-cinnamon-and-skim-milk.md) | meal (limit ≤ 3 g) | ✅ 1.082 g | 0.35 g | 8 mg | 1 large bowl | Agent B (B29, v2) |
| [Greek Yogurt Parfait with Mandarins & Grape-Nuts](breakfast/greek-yogurt-parfait-with-mandarins-and-grape-nuts.md) | meal (limit ≤ 3 g) | ✅ 1.243 g | 0.30 g | 8 mg | 1 parfait | Agent B (B17, v2) |
| [Apple-Cinnamon Farina Breakfast](breakfast/apple-cinnamon-farina-breakfast.md) | meal (limit ≤ 3 g) | ✅ 1.266 g | 0.31 g | 5 mg | 1 portion (whole recipe) | Agent C (C23, v7), C7-M7 |
| [Banana Whole-Wheat Mug Muffin with a Skim Latte](breakfast/banana-whole-wheat-mug-muffin-with-a-skim-latte.md) | meal (limit ≤ 3 g) | ✅ 1.287 g | 0.36 g | 5 mg | 1 mug muffin + 1 latte | Agent B (B20, v2) |
| [Breakfast 'Fried' Rice with Egg Whites & Deli Turkey (no oil)](breakfast/breakfast-fried-rice-with-egg-whites-and-deli-turkey.md) 🟡 | meal (limit ≤ 3 g) | ✅ 1.386 g | 0.24 g | 13 mg | 1 bowl | Agent B (B20, v2) |
| [Peach-Yogurt Crunch Breakfast with Apple](breakfast/peach-yogurt-crunch-breakfast-with-apple.md) | meal (limit ≤ 3 g) | ✅ 1.430 g | 0.38 g | 12 mg | 1 portion (whole recipe) | Agent C (C23, v7), C7-M8 |
| [Whole-Wheat Egg-White Pancakes with Greek Yogurt & Pears](breakfast/whole-wheat-egg-white-pancakes-with-greek-yogurt-and-pears.md) | meal (limit ≤ 3 g) | ✅ 1.457 g | 0.31 g | 6 mg | 3 pancakes + yogurt + pears (1/4 of the batch) | Agent B (B17, v2) |
| [Cod Kedgeree (curried rice with flaked cod, egg whites & peas)](breakfast/cod-kedgeree.md) 🟡 | meal (limit ≤ 3 g) | ✅ 1.540 g | 0.28 g | 52 mg | 1 bowl | Agent B (B29, v2) |
| [Shredded Wheat with Skim Milk & Banana](breakfast/shredded-wheat-with-skim-milk-and-banana.md) | meal (limit ≤ 3 g) | ✅ 1.639 g | 0.47 g | 5 mg | 1 bowl | Agent B (B17, v2) |
| [Savory Grits Bowl with Egg Whites, Tomato & Green Chiles](breakfast/savory-grits-bowl-with-egg-whites-tomato-and-green-chiles.md) | meal (limit ≤ 3 g) | ✅ 1.689 g | 0.32 g | 6 mg | 1 bowl | Agent B (B17, v2) |
| [Potato & Pepper Egg-White Frittata with Whole-Wheat Toast](breakfast/potato-and-pepper-egg-white-frittata-with-whole-wheat-toast.md) | meal (limit ≤ 3 g) | ✅ 1.693 g | 0.30 g | 3 mg | 1/4 frittata + 1 slice toast with jam | Agent B (B17, v2) |
| [Cottage Cheese & Pineapple Whole-Wheat Toast with Skim Milk](breakfast/cottage-cheese-and-pineapple-whole-wheat-toast-with-skim-milk.md) | meal (limit ≤ 3 g) | ✅ 1.778 g | 0.57 g | 13 mg | 1 toast + 1 cup milk | Agent B (B17, v2) |
| [Whole-Wheat Pita Egg-White Pocket with Cucumber-Yogurt Sauce](breakfast/whole-wheat-pita-egg-white-pocket-with-cucumber-yogurt-sauce.md) | meal (limit ≤ 3 g) | ✅ 1.874 g | 0.22 g | 2 mg | 1 stuffed pita + 1 orange | Agent B (B20, v2) |
| [Ginger Chicken Rice Congee](breakfast/ginger-chicken-rice-congee.md) | meal (limit ≤ 3 g) | ✅ 2.037 g | 0.44 g | 44 mg | about 2 cups (1/2 of the batch) | Agent B (B17, v2) |
| [Veggie Egg-White Omelet with English Muffin, Jam & an Orange](breakfast/veggie-egg-white-omelet-with-english-muffin-jam-and-an-orange.md) | meal (limit ≤ 3 g) | ✅ 2.052 g | 0.51 g | 5 mg | whole plate | Agent B (B17, v2) |
| [Egg-White & Tomato Breakfast Bagel with a Pear](breakfast/egg-white-and-tomato-breakfast-bagel-with-a-pear.md) | meal (limit ≤ 3 g) | ✅ 2.080 g | 0.59 g | 4 mg | 1 bagel + 1 pear | Agent B (B17, v2) |
| [Deli Turkey & Egg-White English Muffin with an Orange](breakfast/deli-turkey-and-egg-white-english-muffin-with-an-orange.md) | meal (limit ≤ 3 g) | ✅ 2.123 g | 0.31 g | 16 mg | 1 sandwich + 1 orange | Agent B (B17, v2) |
| [Beans on Whole-Wheat Toast with an Egg-White Scramble & Warm Tomato](breakfast/beans-on-whole-wheat-toast-with-an-egg-white-scramble-and-warm-tomato.md) | meal (limit ≤ 3 g) | ✅ 2.135 g | 0.38 g | 0 mg | 1 plate | Agent B (B29, v2) |
| [Whole-Wheat French Toast with Warm Peach Compote](breakfast/whole-wheat-french-toast-with-warm-peach-compote.md) | meal (limit ≤ 3 g) | ✅ 2.457 g ⚠️ | 0.50 g | 1 mg | 2 slices + compote | Agent B (B17, v2) |
| [Egg-White, Potato & Black Bean Breakfast Tacos](breakfast/egg-white-potato-and-black-bean-breakfast-tacos.md) | meal (limit ≤ 3 g) | ✅ 2.463 g ⚠️ | 0.37 g | 4 mg | 2 corn-tortilla tacos | Agent B (B17, v2) |
| [Apple-Cinnamon Oats with Skim Milk](breakfast/apple-cinnamon-oats-with-skim-milk.md) | meal (limit ≤ 3 g) | ✅ 2.530 g ⚠️ | 0.42 g | 4 mg | entire recipe; no extras | Agent A (A51–A53, v2; oats 30→25 g in A61), apple-cinnamon-oats-skim-milk |
| [Turkey & Red Potato Breakfast Hash with Egg Whites](breakfast/turkey-and-red-potato-breakfast-hash-with-egg-whites.md) | meal (limit ≤ 3 g) | ✅ 2.670 g ⚠️ | 0.41 g | 45 mg | 1 plate | Agent B (B17, v2) |
| [Baked Pumpkin-Spice Oatmeal Squares](breakfast/baked-pumpkin-spice-oatmeal-squares.md) | meal (limit ≤ 3 g) | ✅ 2.718 g ⚠️ | 0.45 g | 2 mg | 1/4 of an 8-inch pan | Agent B (B17, v2) |
| [Banana-Cinnamon Oatmeal with Skim Milk (breakfast)](breakfast/banana-cinnamon-oatmeal-with-skim-milk.md) | meal (limit ≤ 3 g) | ✅ 2.725 g ⚠️ | 0.53 g | 5 mg | 1 bowl | Agent B (B17, v2) |
| [Apple-Apricot Oat Porridge with Greek Yogurt](breakfast/apple-apricot-oat-porridge-with-greek-yogurt.md) 🟡 | meal (limit ≤ 3 g) | ✅ 2.755 g ⚠️ | 0.41 g | 4 mg | 1 bowl | Agent B (B17, v2) |

## Soups & Stews

| Recipe | Counts as | Fat / serving | Sat fat | Chol. | Serving | Proposed by |
|---|---|---:|---:|---:|---|---|
| [Sweet Potato & Turnip Soup](soups-and-stews/sweet-potato-turnip-soup.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.151 g | 0.04 g | 0 mg | 1 bowl (≈ 1½ cups) (1/4 of the batch) | Agent A (A8) |
| [Warm Cucumber-Mint Skim Milk Soup](soups-and-stews/warm-cucumber-mint-skim-soup.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.167 g | 0.08 g | 2 mg | 1/4 of the batch (a small side portion) | Agent A (A28 #8 → A42 #1) |
| [Creamy Potato-Onion Soup (skim milk, no butter)](soups-and-stews/creamy-potato-onion-soup.md) | meal (limit ≤ 3 g) | ✅ 0.216 g | 0.08 g | 1 mg | ~1 1/4 cups | Agent B (B3–B8) |
| [Sweet Potato, Tomato & Greens Stew (West African-inspired, no peanuts)](soups-and-stews/west-african-sweet-potato-tomato-greens.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.225 g | 0.05 g | 0 mg | 1/4 of the batch (a small side portion) | Agent A (A28–A31) |
| [Silky Turnip-Potato Soup](soups-and-stews/turnip-potato-soup.md) | meal (limit ≤ 3 g) | ✅ 0.233 g | 0.10 g | 2 mg | about 1 cup (1/4 of the batch) | Agent C (C2) (Recipe 10) |
| [Cooked Garden Vegetable Soup (replaces cold gazpacho)](soups-and-stews/cooked-garden-vegetable-soup.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.237 g | 0.06 g | 0 mg | 1/4 of the batch (a small side portion) | Agent A (A28 #7 → A37 #3) |
| [Ginger-Mushroom Turnip Soup (East Asian-inspired)](soups-and-stews/ginger-mushroom-turnip-soup.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.245 g | 0.03 g | 0 mg | 1/4 of the batch (a small side portion) | Agent A (A28–A31) |
| [Lentil-Lemon Turnip Soup (Lebanese-inspired)](soups-and-stews/lebanese-lentil-lemon-turnip-soup.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.298 g | 0.04 g | 0 mg | 1/4 of the batch (a small side portion) | Agent A (A28–A31) |
| [Single-Serve Potato-Turnip Soup](soups-and-stews/single-serve-potato-turnip-soup.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.313 g | 0.11 g | 2 mg | 1 portion (whole recipe) | Agent C (C16, v6 cooked), C-D2r-N |
| [Butternut Squash & Apple Soup](soups-and-stews/butternut-squash-apple-soup.md) | meal (limit ≤ 3 g) | ✅ 0.313 g | 0.06 g | 1 mg | ~1 cup (1/6 of the batch) | Agent B (B3–B8) |
| [Hot & Sour Soup (egg-white ribbons)](soups-and-stews/hot-and-sour-soup-egg-white-ribbons.md) | meal (limit ≤ 3 g) | ✅ 0.339 g | 0.06 g | 0 mg | ~1 1/4 cups (1/4 of pot) | Agent B (B12/B14, batches 5–6) |
| [Mushroom, Tomato & Potato Soup](soups-and-stews/mushroom-tomato-potato-soup.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.340 g | 0.07 g | 0 mg | 1 bowl (≈ 1½ cups) (1/4 of the batch) | Agent A (A7) |
| [Ginger-Turmeric Sweet Potato & Lentil Soup](soups-and-stews/ginger-turmeric-sweet-potato-lentil-soup.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.344 g | 0.08 g | 0 mg | 1 bowl (≈ 1½ cups) (1/4 of the batch) | Agent A (A11) |
| [Pozole-Style Hominy & Tomato Soup (meatless)](soups-and-stews/pozole-style-vegetable-soup.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.345 g | 0.05 g | 0 mg | 1/4 of the batch (a small side portion) | Agent A (A28–A31) |
| [Ginger-Turmeric Sweet Potato Dal](soups-and-stews/ginger-turmeric-sweet-potato-dal.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.354 g | 0.06 g | 0 mg | 1/4 of the batch (a small side portion) | Agent A (A28–A31) |
| [Ginger White Bean & Turnip Soup](soups-and-stews/ginger-white-bean-turnip-soup.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.355 g | 0.07 g | 0 mg | 1 bowl (≈ 1½ cups) (1/4 of the batch) | Agent A (A11) |
| [White Bean, Potato & Green Pepper Soup](soups-and-stews/white-bean-potato-green-pepper-soup.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.360 g | 0.10 g | 0 mg | 1 bowl (≈ 1½ cups) (1/4 of the batch) | Agent A (A7) |
| [Sweet Potato, Kidney Bean & Turnip Stew](soups-and-stews/sweet-potato-kidney-bean-stew.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.364 g | 0.07 g | 0 mg | 1 bowl (≈ 1½ cups) (1/4 of the batch) | Agent A (A8) |
| [Turnip, Potato & White Bean Soup](soups-and-stews/turnip-white-bean-soup.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.364 g | 0.08 g | 0 mg | 1 bowl (≈ 1½ cups) (1/4 of the batch) | Agent A (A8) |
| [Creamy Tomato-Basil Soup](soups-and-stews/tomato-basil-soup.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.376 g | 0.08 g | 1 mg | 1/10 of the finished batch (about ¾ cup; volume varies with simmering) | Agent A (A5) + Agent C (C2) |
| [White Bean, Tomato & Basil Soup](soups-and-stews/white-bean-tomato-basil-soup.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.378 g | 0.09 g | 0 mg | 1 bowl (≈ 1½ cups) (1/4 of the batch) | Agent A (A7) |
| [Butternut-Tomato Soup](soups-and-stews/butternut-tomato-soup.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.380 g | 0.07 g | 0 mg | 1 bowl (≈ 1½ cups) (1/4 of the batch) | Agent A (A7) |
| [Eggplant, Zucchini & White Bean Soup (Mediterranean-inspired)](soups-and-stews/mediterranean-eggplant-zucchini-white-bean-soup.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.385 g | 0.08 g | 0 mg | 1/4 of the batch (a small side portion) | Agent A (A28–A31) |
| [Rice-Noodle Vegetable Pho-Style Soup](soups-and-stews/rice-noodle-vegetable-pho-style-soup.md) | meal (limit ≤ 3 g) | ✅ 0.401 g | 0.10 g | 0 mg | ~2 cups (1/4 of batch) | Agent B (B3–B8) |
| [Cooked Garden Gazpacho (no oil)](soups-and-stews/no-oil-gazpacho.md) | meal (limit ≤ 3 g) | ✅ 0.404 g | 0.07 g | ? mg | ¾ cup (1/8 of the batch) | Agent B (B2) |
| [Sweet Potato & Lentil Stew](soups-and-stews/sweet-potato-lentil-stew.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.416 g | 0.08 g | 0 mg | 1 bowl (≈ 1½ cups) (1/4 of the batch) | Agent A (A8) |
| [Turnip & Green Bean Garden Soup](soups-and-stews/turnip-green-bean-soup.md) 🟡 | snack / dessert / side (limit ≤ 1 g) | ✅ 0.417 g | 0.08 g | 0 mg | 1 bowl (≈ 1½ cups) (1/4 of the batch) | Agent A (A7) |
| [Lentil, Potato & Carrot Stew](soups-and-stews/lentil-potato-carrot-soup.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.419 g | 0.08 g | 0 mg | 1 bowl (≈ 1½ cups) (1/4 of the batch) | Agent A (A7) |
| [Cajun-Style No-Roux Zucchini Soup](soups-and-stews/cajun-no-roux-zucchini-soup.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.425 g | 0.10 g | 0 mg | 1/4 of the batch (a small side portion) | Agent A (A28–A31) |
| [Cilantro-Lime Black Bean & Tomato Soup](soups-and-stews/cilantro-lime-black-bean-tomato-soup.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.431 g | 0.09 g | 0 mg | 1 bowl (≈ 1½ cups) (1/4 of the batch) | Agent A (A11) |
| [Lentil, Carrot & Turnip Soup](soups-and-stews/lentil-carrot-turnip-soup.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.433 g | 0.07 g | 0 mg | 1 bowl (≈ 1½ cups) (1/4 of the batch) | Agent A (A7) |
| [Southern Zucchini & Tomato Stew (no bacon)](soups-and-stews/southern-zucchini-tomato-stew.md) | meal (limit ≤ 3 g) | ✅ 0.434 g | 0.09 g | 0 mg | ~3/4 cup (1/5 of pot) | Agent B (B12/B14, batches 5–6) |
| [Turnip & Lentil Stew](soups-and-stews/turnip-lentil-stew.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.438 g | 0.06 g | 0 mg | 1 bowl (≈ 1½ cups) (1/4 of the batch) | Agent A (A8) |
| [Mild Kidney Bean & Butternut Chili](soups-and-stews/mild-kidney-bean-butternut-chili.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.439 g | 0.07 g | 0 mg | 1 bowl (≈ 1½ cups) (1/4 of the batch) | Agent A (A11) |
| [Meatless Borscht with Fat-Free Sour Cream](soups-and-stews/meatless-borscht.md) | meal (limit ≤ 3 g) | ✅ 0.453 g | 0.06 g | 3 mg | ~1 1/2 cups + 2 Tbsp sour cream | Agent B (B3–B8) |
| [Oil-Free Lentil & Vegetable Soup](soups-and-stews/lentil-vegetable-soup.md) | meal (limit ≤ 3 g) | ✅ 0.454 g | 0.07 g | 0 mg | ~1 1/4 cups | Agent B (B3–B8) |
| [Kidney Bean, Butternut & Tomato Soup](soups-and-stews/kidney-bean-butternut-tomato-soup.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.455 g | 0.08 g | 0 mg | 1 bowl (≈ 1½ cups) (1/4 of the batch) | Agent A (A7) |
| [Zucchini-Turnip Soup](soups-and-stews/zucchini-turnip-soup.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.465 g | 0.11 g | 0 mg | 1 bowl (≈ 1½ cups) (1/4 of the batch) | Agent A (A8) |
| [Silky Tomato Egg-Ribbon Soup (single serving)](soups-and-stews/tomato-egg-ribbon-soup.md) | meal (limit ≤ 3 g) | ✅ 0.475 g | 0.04 g | 0 mg | 1 bowl (≈ 1½ cups) | Agent D (D2) (Recipe 1) |
| [Red (Adzuki) Bean & Green Chile Vegetable Chili](soups-and-stews/adzuki-green-chile-vegetable-chili.md) | meal (limit ≤ 3 g) | ✅ 0.475 g | 0.08 g | 0 mg | ~1 1/4 cups | Agent B (B3–B8) |
| [Ginger Egg-Ribbon Glass-Noodle Side Soup](soups-and-stews/ginger-egg-ribbon-glass-noodle-side-soup.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.612 g | 0.11 g | 0 mg | 1 portion (whole recipe) | Agent C (C27, v7 replacement of v6), C7-V6-Q2 |
| [Smoky Split Pea & Potato Soup (no ham) with Whole-Wheat Pita](soups-and-stews/smoky-split-pea-and-potato-soup-with-whole-wheat-pita.md) 🟡 | meal (limit ≤ 3 g) | ✅ 1.832 g | 0.27 g | 0 mg | 1/2 of the cooked soup by weight + 1/2 pita (32 g) on the side | Agent B (B27, v2) |
| [Black Bean Potato Tomato Chili with Rice](soups-and-stews/black-bean-potato-tomato-chili-with-rice.md) | meal (limit ≤ 3 g) | ✅ 2.126 g | 0.46 g | 0 mg | entire recipe; no extras | Agent A (A51–A53, v2), black-bean-potato-tomato-chili-rice |
| [Cumin Lentil-Rice Vegetable Stew](soups-and-stews/cumin-lentil-rice-vegetable-stew.md) | meal (limit ≤ 3 g) | ✅ 2.135 g | 0.38 g | 0 mg | entire recipe; no extras | Agent A (A51–A53, v2), cumin-lentil-rice-vegetable-stew |
| [Alaska Pollock & Sweet Corn Chowder (meal bowl)](soups-and-stews/alaska-pollock-and-sweet-corn-chowder.md) | meal (limit ≤ 3 g) | ✅ 2.227 g | 0.53 g | 74 mg | about 2 cups (1/2 of the batch) | Agent B (B18, v2) |
| [Chicken Tortilla Soup with Baked Tortilla Strips (meal bowl)](soups-and-stews/chicken-tortilla-soup-with-baked-tortilla-strips.md) | meal (limit ≤ 3 g) | ✅ 2.338 g | 0.40 g | 29 mg | about 2 cups + strips (1/2 of the batch) | Agent B (B20, v2) |
| [Lemon Pacific Cod over Soft Polenta with Eggplant-Tomato Stew](soups-and-stews/lemon-pacific-cod-over-soft-polenta-with-eggplant-tomato-stew.md) | meal (limit ≤ 3 g) | ✅ 2.370 g | 0.39 g | 85 mg | 1 portion (whole recipe) | Agent C (C29/C30, v7), C7-E1 |
| [Hearty Lentil-Vegetable Soup with French Bread](soups-and-stews/hearty-lentil-vegetable-soup-with-french-bread.md) | meal (limit ≤ 3 g) | ✅ 2.452 g ⚠️ | 0.47 g | 0 mg | ~2 cups soup + 1 slice bread (1/4 of batch) | Agent B (B17, v2) |
| [Chicken Lentil Tomato Soup](soups-and-stews/chicken-lentil-tomato-soup.md) | meal (limit ≤ 3 g) | ✅ 2.685 g ⚠️ | 0.47 g | 38 mg | entire recipe; no extras | Agent A (A51–A53, v2), chicken-lentil-tomato-soup |
| [Chicken & White Bean Chili](soups-and-stews/chicken-and-white-bean-chili.md) | meal (limit ≤ 3 g) | ✅ 2.884 g ⚠️ | 0.54 g | 54 mg | ~1 3/4 cups (1/4 of pot) | Agent B (B17, v2) |
| [Chicken Noodle Soup](soups-and-stews/chicken-noodle-soup.md) | meal (limit ≤ 3 g) | ✅ 2.969 g ⚠️ | 0.56 g | 51 mg | ~2 cups (1/4 of pot) | Agent B (B17, v2) |

## Mains (Lunch & Dinner)

| Recipe | Counts as | Fat / serving | Sat fat | Chol. | Serving | Proposed by |
|---|---|---:|---:|---:|---|---|
| [Baked Egg-White Foo Young with Ginger Gravy](mains/baked-egg-white-foo-young-with-ginger-gravy.md) | meal (limit ≤ 3 g) | ✅ 0.212 g | 0.01 g | 0 mg | 2 patties + 2 Tbsp gravy (1/3 of batch) | Agent B (B3–B8) |
| [Basil Tomatoes over White Rice](mains/basil-tomatoes-over-rice.md) | meal (limit ≤ 3 g) | ✅ 0.357 g | 0.08 g | 0 mg | ≈ ½ cup tomatoes + ½ cup rice (1/4 of the batch) | Agent C (C2) (Recipe 3) |
| [Smothered Baked Potato with Mushroom Gravy](mains/smothered-baked-potato-mushroom-gravy.md) | meal (limit ≤ 3 g) | ✅ 0.367 g | 0.09 g | 0 mg | 1 potato + 1/2 cup gravy | Agent B (B12/B14, batches 5–6) |
| [Spinach-Tomato Egg-White Skillet](mains/spinach-potato-egg-white-skillet.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.373 g | 0.05 g | 0 mg | 1 portion (whole recipe) | Agent C (C16, v6 cooked), C-D4r-N |
| [Warm Cucumber-Dill Skim-Milk Rice Noodles](mains/warm-cucumber-dill-skim-rice-noodles.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.384 g | 0.13 g | 1 mg | 1 portion (whole recipe) | Agent C (C16, v6 cooked), C-P3-N |
| [Cellophane-Noodle Vegetable Stir-Fry (soy-free)](mains/cellophane-noodle-vegetable-stir-fry.md) | meal (limit ≤ 3 g) | ✅ 0.388 g | 0.07 g | 0 mg | ~1 1/2 cups | Agent B (B3–B8) |
| [Ginger-Lime Mushroom Potato Bowl](mains/ginger-lime-mushroom-potato-bowl.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.398 g | 0.09 g | 0 mg | 1 portion (whole recipe) | Agent C (C16, v6 cooked), C-D3r-N |
| [Baked Potato with Tomato-Zucchini Salsa](mains/salsa-stuffed-baked-potato.md) | meal (limit ≤ 3 g) | ✅ 0.398 g | 0.09 g | 0 mg | 1 small baked potato + ½ cup salsa (1/4 of the batch) | Agent C (C2) (Recipe 2) |
| [Tomato-Basil 'Pasta' with Glass Noodles](mains/cellophane-noodle-tomato-basil-pasta.md) | meal (limit ≤ 3 g) | ✅ 0.399 g | 0.07 g | 0 mg | ½ the batch (≈ 1½ cups) | Agent E (auditor) |
| [Couscous-Stuffed Bell Peppers](mains/couscous-stuffed-bell-peppers.md) | meal (limit ≤ 3 g) | ✅ 0.408 g | 0.11 g | 0 mg | 1 pepper half (1/4 of batch) | Agent B (B3–B8) |
| [Mild Potato & Green Bean Curry](mains/mild-potato-and-green-bean-curry.md) 🟡 | meal (limit ≤ 3 g) | ✅ 0.414 g | 0.11 g | 0 mg | ~1 cup (1/6 of batch) | Agent B (B3–B8) |
| [Vegetable Shepherd's Pie with Skim Mashed Potato Top](mains/vegetable-shepherds-pie-with-skim-mashed-potato-top.md) 🟡 | meal (limit ≤ 3 g) | ✅ 0.417 g | 0.10 g | 0 mg | 1/6 of the pan | Agent B (B3–B8) |
| [Ginger-Soy Vegetable Rice Bowl](mains/ginger-soy-vegetable-rice-bowl.md) | meal (limit ≤ 3 g) | ✅ 0.421 g | 0.08 g | 0 mg | ½ cup rice + ≈ 1 cup vegetables (1/4 of the batch) | Agent C (C2) (Recipe 5) |
| [Vegetable 'Fried' Rice with Egg Whites (no oil)](mains/vegetable-fried-rice-egg-whites.md) 🟡 | meal (limit ≤ 3 g) | ✅ 0.424 g | 0.08 g | 0 mg | ~1 cup (1/5 of the batch) | Agent B (B3–B8) |
| [Tomato-Basil Rice Noodles](mains/tomato-basil-rice-noodles.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.428 g | 0.06 g | 0 mg | 1 portion (whole recipe) | Agent C (C16, v6 cooked), C-D5r-N |
| [Cold Soba Noodle Salad with Cucumber & Ginger](mains/cold-soba-noodle-salad-with-cucumber-and-ginger.md) | meal (limit ≤ 3 g) | ✅ 0.435 g | 0.08 g | 0 mg | ~1 1/4 cups (1/4 of batch) | Agent B (B3–B8) |
| [Loaded Baked Potato (no butter, no cheese)](mains/loaded-baked-potato.md) | meal (limit ≤ 3 g) | ✅ 0.437 g | 0.13 g | 1 mg | 1 medium potato | Agent B (B2) |
| [Zucchini & Skim 'Cheese-less' Sauce Baked Potato](mains/zucchini-skim-sauce-baked-potato.md) | meal (limit ≤ 3 g) | ✅ 0.445 g | 0.17 g | 2 mg | 1 potato + topping | Agent B (B12/B14, batches 5–6) |
| [Mushroom 'Risotto' (canned mushrooms, skim milk, no butter or cheese)](mains/mushroom-risotto-skim-milk.md) | meal (limit ≤ 3 g) | ✅ 0.446 g | 0.11 g | 1 mg | ~3/4 cup (1/4 of batch) | Agent B (B12/B14, batches 5–6) |
| [Sweet Potato & Adzuki Bean Stuffed Peppers](mains/sweet-potato-adzuki-stuffed-peppers.md) | meal (limit ≤ 3 g) | ✅ 0.446 g | 0.12 g | 0 mg | 1 stuffed pepper half (1/4 of the batch) | Agent B (B3–B8) |
| [Sweet-Potato Egg-White Hash](mains/sweet-potato-egg-white-hash.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.457 g | 0.08 g | 0 mg | 1 portion (whole recipe) | Agent C (C16, v6 cooked), C-M1-N |
| [Oil-Free Ratatouille](mains/oil-free-ratatouille.md) | meal (limit ≤ 3 g) | ✅ 0.462 g | 0.10 g | 0 mg | ~1 cup (1/6 of the batch) | Agent B (B3–B8) |
| [White Bean & Potato Hash](mains/white-bean-potato-hash.md) | meal (limit ≤ 3 g) | ✅ 0.462 g | 0.13 g | 0 mg | ½ the skillet (≈ 1½ cups) | Agent A (A9) |
| [Tomato-Basil Rice (single serving)](mains/creamy-tomato-basil-rice.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.463 g | 0.12 g | 1 mg | 1 portion (whole recipe) | Agent C (C16, v6 cooked), C-D1r-N |
| [Potato Egg-White Skillet](mains/potato-egg-white-skillet.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.463 g | 0.08 g | 0 mg | 1 portion (whole recipe) | Agent C (C16, v6 cooked), C-M4-N |
| [Sweet Potato–Butternut Mash with White Beans](mains/sweet-potato-butternut-white-bean-mash.md) | meal (limit ≤ 3 g) | ✅ 0.465 g | 0.13 g | 0 mg | ½ the batch | Agent A (A9) |
| [Lentil-Stuffed Sweet Potatoes](mains/lentil-stuffed-sweet-potatoes.md) | meal (limit ≤ 3 g) | ✅ 0.469 g | 0.10 g | 0 mg | ½ the batch by weight (≈ 1 potato's worth — potatoes vary) | Agent A (A9) |
| [Rice-Noodle Vegetable Stir-Fry](mains/rice-noodle-vegetable-stir-fry.md) | meal (limit ≤ 3 g) | ✅ 0.469 g | 0.05 g | 0 mg | ≈ ¾ cup noodles + vegetables (1/4 of the batch) | Agent B (B2) |
| [Kidney Bean & Sweet Potato Bowl](mains/kidney-bean-sweet-potato-bowl.md) 🟡 | meal (limit ≤ 3 g) | ✅ 0.480 g | 0.11 g | 0 mg | ½ the batch | Agent A (A9) |
| [Rice & Adzuki Stuffed Peppers](mains/rice-and-adzuki-stuffed-peppers.md) | meal (limit ≤ 3 g) | ✅ 0.483 g | 0.12 g | 0 mg | 1/6 of the cooked peppers and filling by weight (about 1 pepper half) + 1/6 of the sauce by weight | Agent B (B3–B8) |
| [Adzuki Bean & Rice Bowl with Pico de Gallo](mains/adzuki-bean-rice-bowl-pico.md) | meal (limit ≤ 3 g) | ✅ 0.485 g | 0.11 g | 0 mg | 1/4 of the batch: divide the beans, the rice and the pico each into 4 equal parts | Agent B (B3–B8) |
| [Creamy Mushroom Couscous](mains/creamy-mushroom-couscous.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.522 g | 0.14 g | 2 mg | 1 portion (whole recipe) | Agent C (C16, v6 cooked), C-Q3-N |
| [Zucchini, White Bean & Potato Bowl](mains/zucchini-white-bean-potato-bowl.md) | meal (limit ≤ 3 g) | ✅ 0.533 g | 0.15 g | 0 mg | ½ the batch | Agent A (A9) |
| [Pollock, Sweet Potato and Tomato Plate](mains/pollock-sweet-potato-tomato-plate.md) | meal (limit ≤ 3 g) | ✅ 1.167 g | 0.32 g | 78 mg | entire recipe, no extras | Agent A (A66/A67, v2), pollock-sweet-potato-tomato-plate |
| [Canned-Mushroom Gravy Potato and Egg-White Supper](mains/canned-mushroom-gravy-potato-and-egg-white-supper.md) | meal (limit ≤ 3 g) | ✅ 1.214 g | 0.28 g | 4 mg | 1 portion (whole recipe) | Agent C (C23, v7), C7-M10 |
| [Sheet-Pan Lemon-Garlic Cod with Red Potatoes & Zucchini](mains/sheet-pan-lemon-garlic-cod-with-red-potatoes-and-zucchini.md) | meal (limit ≤ 3 g) | ✅ 1.348 g | 0.32 g | 47 mg | whole pan | Agent B (B20, v2) |
| [Baked Cod & Potato Cakes with Yogurt Tartar Sauce and Beets](mains/baked-cod-and-potato-cakes-with-yogurt-tartar-sauce-and-beets.md) | meal (limit ≤ 3 g) | ✅ 1.352 g | 0.30 g | 69 mg | 2 cakes + sauce + beets (1/2 of the batch) | Agent B (B20, v2) |
| [Loaded Potato, Egg Whites and Canned Green Beans](mains/loaded-potato-egg-whites-and-canned-green-beans.md) 🟡 | meal (limit ≤ 3 g) | ✅ 1.492 g | 0.32 g | 1 mg | 1 portion (whole recipe) | Agent C (C23, v7), C7-M3 |
| [Sweet-and-Sour Rice Noodles with Egg-White Ribbons](mains/sweet-and-sour-rice-noodles-with-egg-white-ribbons.md) | meal (limit ≤ 3 g) | ✅ 1.545 g | 0.30 g | 0 mg | 1 portion (whole recipe) | Agent C (C23, v7), C7-M4 |
| [Pollock Piccata with Skim Mashed Potatoes & Green Beans](mains/pollock-piccata-with-skim-mashed-potatoes-and-green-beans.md) 🟡 | meal (limit ≤ 3 g) | ✅ 1.555 g | 0.45 g | 79 mg | whole plate | Agent B (B20, v2) |
| [Succotash Potato and Egg-White Bowl](mains/succotash-potato-and-egg-white-bowl.md) | meal (limit ≤ 3 g) | ✅ 1.561 g | 0.27 g | 0 mg | entire recipe, no extras | Agent A (A62/A68, v2), succotash-potato-egg-white-bowl |
| [Cajun Red Beans & Rice with Deli Turkey](mains/cajun-red-beans-and-rice-with-deli-turkey.md) | meal (limit ≤ 3 g) | ✅ 1.566 g | 0.42 g | 18 mg | 1 bowl | Agent B (B18, v2) |
| [Ginger-Steamed Pollock with Rice Noodles & Carrot-Zucchini Ribbons](mains/ginger-steamed-pollock-with-rice-noodles-and-carrot-zucchini-ribbons.md) | meal (limit ≤ 3 g) | ✅ 1.617 g | 0.43 g | 74 mg | 1 bowl | Agent B (B27, v2) |
| [Cod, Potatoes and Zucchini](mains/cod-potatoes-and-zucchini.md) | meal (limit ≤ 3 g) | ✅ 1.625 g | 0.37 g | 64 mg | entire recipe; no extras | Agent A (A51–A53, v2), cod-potato-zucchini |
| [Cod, Sweet Corn and Tomato Rice](mains/cod-sweet-corn-and-tomato-rice.md) | meal (limit ≤ 3 g) | ✅ 1.742 g | 0.27 g | 42 mg | entire recipe, no extras | Agent A (A62/A68, v2), shrimp-corn-tomato-rice |
| [Yellowfin Tuna Steak with Pineapple-Ginger Glaze, Rice & Roasted Zucchini](mains/yellowfin-tuna-steak-with-pineapple-ginger-glaze-rice-and-ro.md) | meal (limit ≤ 3 g) | ✅ 1.759 g | 0.49 g | 55 mg | 1 plate | Agent B (B35, v2) |
| [Cod & Pea 'Fried' Rice (no oil)](mains/cod-and-pea-fried-rice.md) 🟡 | meal (limit ≤ 3 g) | ✅ 1.841 g | 0.34 g | 47 mg | 1 large bowl | Agent B (B18, v2) |
| [Tuna Tomato Potato Zucchini Plate](mains/tuna-tomato-potato-zucchini-plate.md) | meal (limit ≤ 3 g) | ✅ 1.869 g | 0.42 g | 36 mg | entire recipe; no extras | Agent A (A51–A53, v2), tuna-tomato-potato-zucchini |
| [Cod Kidney-Bean and Potato Bowl](mains/cod-kidney-bean-and-potato-bowl.md) | meal (limit ≤ 3 g) | ✅ 1.923 g | 0.46 g | 60 mg | entire recipe, no extras | Agent A (A62/A68, v2), cod-kidney-bean-potato-bowl |
| [Lemon-Dill Baked Cod with Roasted Potatoes & Green Beans](mains/lemon-dill-baked-cod-with-roasted-potatoes-and-green-beans.md) 🟡 | meal (limit ≤ 3 g) | ✅ 1.972 g | 0.43 g | 73 mg | whole plate | Agent B (B17, v2) |
| [Cod with Couscous, Carrot and Red Pepper](mains/cod-with-couscous-carrot-and-red-pepper.md) | meal (limit ≤ 3 g) | ✅ 2.021 g | 0.35 g | 69 mg | entire recipe, no extras | Agent A (A66/A67, v2), cod-couscous-carrot-pepper |
| [White Bean Cumin Rice with Tomato](mains/white-bean-cumin-rice-with-tomato.md) | meal (limit ≤ 3 g) | ✅ 2.028 g | 0.42 g | 0 mg | entire recipe; no extras | Agent A (A51–A53, v2), white-bean-cumin-rice |
| [Savory Egg-White Semolina with White-Bean Tomato-Carrot Ragout](mains/savory-egg-white-semolina-with-white-bean-tomato-carrot-ragout.md) | meal (limit ≤ 3 g) | ✅ 2.028 g | 0.32 g | 0 mg | 1 portion (whole recipe) | Agent C (C29/C30, v7), C7-E2 |
| [Mild Pacific Cod & Zucchini Curry with Rice](mains/mild-pacific-cod-and-zucchini-curry-with-rice.md) | meal (limit ≤ 3 g) | ✅ 2.119 g | 0.47 g | 73 mg | 1 plate | Agent B (B27, v2) |
| [Egg-White Shakshuka with Whole-Wheat French Bread](mains/egg-white-shakshuka-with-whole-wheat-french-bread.md) | meal (limit ≤ 3 g) | ✅ 2.128 g | 0.17 g | 0 mg | 1 skillet + bread | Agent B (B18, v2) |
| [Oven 'Fish & Chips' with Peas and Yogurt Tartar Sauce](mains/oven-fish-and-chips-with-peas-and-yogurt-tartar-sauce.md) 🟡 | meal (limit ≤ 3 g) | ✅ 2.170 g | 0.45 g | 94 mg | whole plate | Agent B (B17, v2) |
| [Ginger Cod & Vegetable Rice (no oil)](mains/ginger-cod-and-vegetable-rice.md) | meal (limit ≤ 3 g) | ✅ 2.209 g | 0.44 g | 70 mg | 1 large bowl | Agent B (B17, v2) |
| [Tomato-Lentil Rice Supper](mains/tomato-lentil-rice-supper.md) | meal (limit ≤ 3 g) | ✅ 2.210 g | 0.37 g | 0 mg | 1 portion (whole recipe) | Agent C (C23, v7), C7-M2 |
| [Blackened Pollock with Rice & Sweet Corn](mains/blackened-pollock-with-rice-and-sweet-corn.md) | meal (limit ≤ 3 g) | ✅ 2.233 g | 0.42 g | 69 mg | whole plate | Agent B (B17, v2) |
| [Mediterranean Haddock with Tomatoes, Capers & Red Potatoes](mains/mediterranean-haddock-with-tomatoes-capers-and-red-potatoes.md) 🟡 | meal (limit ≤ 3 g) | ✅ 2.234 g | 0.47 g | 92 mg | whole plate | Agent B (B18, v2) |
| [Garlic Cod Marinara Spaghetti](mains/garlic-cod-marinara-spaghetti.md) | meal (limit ≤ 3 g) | ✅ 2.263 g | 0.35 g | 47 mg | 1 large plate | Agent B (B17, v2) |
| [Teriyaki Chicken & Pineapple Rice Bowl](mains/teriyaki-chicken-and-pineapple-rice-bowl.md) | meal (limit ≤ 3 g) | ✅ 2.292 g | 0.47 g | 44 mg | 1 bowl | Agent B (B20, v2) |
| [Loaded Baked Potato Dinner](mains/loaded-baked-potato-dinner.md) 🟡 | meal (limit ≤ 3 g) | ✅ 2.304 g | 0.45 g | 9 mg | 1 large potato + toppings + green beans | Agent B (B17, v2) |
| [Black Bean & Egg-White Enchilada Bake](mains/black-bean-and-egg-white-enchilada-bake.md) | meal (limit ≤ 3 g) | ✅ 2.314 g | 0.36 g | 4 mg | 1/4 of the dish | Agent B (B20, v2) |
| [Sweet-Potato Pinto Rice Bowl](mains/sweet-potato-pinto-rice-bowl.md) | meal (limit ≤ 3 g) | ✅ 2.323 g | ? g | 0 mg | 1 portion (whole recipe) | Agent C (C23, v7), C7-M6 |
| [Pork Tenderloin 'Al Pastor' Rice Bowl with Roasted Pineapple & Salsa](mains/pork-tenderloin-al-pastor-rice-bowl-with-roasted-pineapple-a.md) | meal (limit ≤ 3 g) | ✅ 2.345 g | 0.64 g | 46 mg | 1 bowl | Agent B (B35, v2) |
| [Mini Turkey Meatloaves with Ketchup Glaze, Mashed Potatoes & Green Beans](mains/mini-turkey-meatloaves-with-ketchup-glaze-mashed-potatoes-an.md) 🟡 | meal (limit ≤ 3 g) | ✅ 2.374 g | 0.60 g | 48 mg | half the cooked meatloaf by weight (about 2 loaves) + half the mash by weight + half the green beans by weight (1/2 of the batch) | Agent B (B35, v2) |
| [Corn Lentil and Carrot Stew](mains/corn-lentil-and-carrot-stew.md) | meal (limit ≤ 3 g) | ✅ 2.385 g | 0.32 g | 0 mg | entire recipe, no extras | Agent A (A62/A68, v2), corn-lentil-carrot-stew |
| [Pepper Steak (lean eye of round) with Rice](mains/pepper-steak-with-rice.md) | meal (limit ≤ 3 g) | ✅ 2.388 g | 0.78 g | 33 mg | 1 plate | Agent B (B35, v2) |
| [White Bean & Carrot Cassoulet-Style Bake (no sausage)](mains/white-bean-and-carrot-cassoulet-style-bake.md) | meal (limit ≤ 3 g) | ✅ 2.421 g ⚠️ | 0.56 g | 0 mg | 1/2 of the dish (about 1 1/2 cups) | Agent B (B27, v2) |
| [Tilapia Sweet Potato Tomato Bowl](mains/tilapia-sweet-potato-tomato-bowl.md) | meal (limit ≤ 3 g) | ✅ 2.461 g ⚠️ | 0.78 g | 55 mg | entire recipe; no extras | Agent A (A51–A53, v2), tilapia-sweet-potato-tomato |
| [Baked Cod Tacos with Cucumber-Tomato Salsa](mains/baked-cod-tacos-with-cucumber-tomato-salsa.md) | meal (limit ≤ 3 g) | ✅ 2.496 g ⚠️ | 0.42 g | 68 mg | 2 tacos | Agent B (B18, v2) |
| [Black Bean & Sweet Potato Corn-Tortilla Tacos](mains/black-bean-and-sweet-potato-corn-tortilla-tacos.md) | meal (limit ≤ 3 g) | ✅ 2.520 g ⚠️ | 0.41 g | 6 mg | 2 tacos | Agent B (B17, v2) |
| [White Bean Tomato-Zucchini Pasta](mains/white-bean-tomato-zucchini-pasta.md) | meal (limit ≤ 3 g) | ✅ 2.550 g ⚠️ | 0.43 g | 0 mg | entire recipe; no extras | Agent A (A51–A53, v2), white-bean-tomato-zucchini-pasta |
| [Tuna Pasta Salad with Lemon-Dill Greek Yogurt Dressing](mains/tuna-pasta-salad-with-lemon-dill-greek-yogurt-dressing.md) | meal (limit ≤ 3 g) | ✅ 2.553 g ⚠️ | 0.44 g | 35 mg | ~2 cups | Agent B (B17, v2) |
| [Turkey & Rice Stuffed Green Peppers](mains/turkey-and-rice-stuffed-green-peppers.md) | meal (limit ≤ 3 g) | ✅ 2.557 g ⚠️ | 0.62 g | 45 mg | 2 pepper halves | Agent B (B18, v2) |
| [Chicken Souvlaki Pita Half with Tzatziki & Tomato-Cucumber Salad](mains/chicken-souvlaki-pita-half-with-tzatziki-and-tomato-cucumber.md) | meal (limit ≤ 3 g) | ✅ 2.570 g ⚠️ | 0.51 g | 46 mg | 1 filled pita half + salad | Agent B (B35, v2) |
| [Tuna Tomato Zucchini Pasta](mains/tuna-tomato-zucchini-pasta.md) | meal (limit ≤ 3 g) | ✅ 2.657 g ⚠️ | 0.45 g | 31 mg | entire recipe; no extras | Agent A (A51–A53, v2), tuna-tomato-zucchini-pasta |
| [Turkey Breast & Sweet Potato Sheet-Pan Supper](mains/turkey-breast-and-sweet-potato-sheet-pan-supper.md) | meal (limit ≤ 3 g) | ✅ 2.677 g ⚠️ | 0.47 g | 48 mg | whole plate | Agent B (B17, v2) |
| [Pork Tenderloin with Cinnamon Apples & Roasted Red Potatoes](mains/pork-tenderloin-with-cinnamon-apples-and-roasted-red-potatoes.md) | meal (limit ≤ 3 g) | ✅ 2.741 g ⚠️ | 0.82 g | 65 mg | whole plate | Agent B (B17, v2) |
| [Creamy Canned-Spinach Mushroom Pasta](mains/creamy-canned-spinach-mushroom-pasta.md) | meal (limit ≤ 3 g) | ✅ 2.791 g ⚠️ | 0.44 g | 4 mg | 1 portion (whole recipe) | Agent C (C23, v7), C7-M5 |
| [Portable Lemon Pasta, Pinto and Cucumber Lunch](mains/portable-lemon-pasta-pinto-and-cucumber-lunch.md) | meal (limit ≤ 3 g) | ✅ 2.800 g ⚠️ | ? g | 1 mg | 1 portion (whole recipe) | Agent C (C23, v7), C7-M9 |
| [Tofu Vegetable Rice Bowl](mains/tofu-vegetable-rice-bowl.md) 🟡 | meal (limit ≤ 3 g) | ✅ 2.813 g ⚠️ | 0.47 g | 0 mg | entire recipe; no extras | Agent A (A51–A53, v2), tofu-vegetable-rice-bowl |
| [Tomato-Zucchini Pasta with Egg-White Ribbons](mains/tomato-zucchini-pasta-with-egg-white-ribbons.md) | meal (limit ≤ 3 g) | ✅ 2.814 g ⚠️ | 0.37 g | 0 mg | 1 portion (whole recipe) | Agent C (C23, v7), C7-M1 |
| [Chicken Rice and Vegetables](mains/chicken-rice-and-vegetables.md) | meal (limit ≤ 3 g) | ✅ 2.868 g ⚠️ | 0.54 g | 45 mg | entire recipe; no extras | Agent A (A51–A53, v2), chicken-rice-vegetables |
| [Chicken Fajita Rice Bowl](mains/chicken-fajita-rice-bowl.md) | meal (limit ≤ 3 g) | ✅ 2.913 g ⚠️ | 0.59 g | 55 mg | 1 large bowl | Agent B (B17, v2) |
| [Lentil Bolognese Spaghetti](mains/lentil-bolognese-spaghetti.md) | meal (limit ≤ 3 g) | ✅ 2.935 g ⚠️ | 0.38 g | 4 mg | ~2 cups (1/4 of batch) | Agent B (B17, v2) |

## Sides & Salads

| Recipe | Counts as | Fat / serving | Sat fat | Chol. | Serving | Proposed by |
|---|---|---:|---:|---:|---|---|
| [Sweet Potato with Peppers & Lime](sides-and-salads/sweet-potato-pepper-lime.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.109 g | 0.03 g | 0 mg | ¼ of the batch | Agent A (A25) |
| [Steamed Radishes with Dill & Lemon](sides-and-salads/radishes-with-dill-and-lemon.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.112 g | 0.03 g | 0 mg | ¼ of the batch | Agent A (A25) |
| [Creamy Skim-Yogurt Slaw (steamed turnip)](sides-and-salads/creamy-skim-yogurt-coleslaw.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.122 g | 0.03 g | 0 mg | ~2/3 cup (1/6 of batch) | Agent B (B3–B8) |
| [Braised Turnip & Onion](sides-and-salads/braised-turnip-and-onion.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.130 g | 0.02 g | 0 mg | ¼ of the batch | Agent A (A25) |
| [Jicama Oven Fries](sides-and-salads/jicama-oven-fries.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.133 g | 0.03 g | 0 mg | ~1 cup fries (1/4 of batch) | Agent B (B12/B14, batches 5–6) |
| [Warm Basil Tomatoes](sides-and-salads/basil-tomatoes.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.136 g | 0.02 g | 0 mg | ¼ of the batch (about ⅓ cup) | Agent A (A5) (A5 #2) |
| [Turnip-Apple Ginger Mash](sides-and-salads/turnip-apple-ginger-mash.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.146 g | 0.02 g | 0 mg | ¼ of the batch | Agent A (A25) |
| [Rosemary-Garlic Roasted Turnips](sides-and-salads/rosemary-garlic-turnips.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.154 g | 0.02 g | 0 mg | ¼ of the batch | Agent A (A25) |
| [Cinnamon-Roasted Butternut Squash](sides-and-salads/cinnamon-roasted-butternut-squash.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.156 g | 0.03 g | 0 mg | about 3/4 cup (1/4 of the batch) | Agent B (B18, v2) |
| [Holiday Mashed Sweet Potatoes with Marshmallows (no butter)](sides-and-salads/holiday-mashed-sweet-potatoes-marshmallows.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.164 g | 0.04 g | 0 mg | ~1/2 cup | Agent B (B3–B8) |
| [Simmered Daikon with Ginger & Onion (nimono-style)](sides-and-salads/simmered-daikon-ginger-onion.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.167 g | 0.05 g | 0 mg | ~3/4 cup (1/4 of batch) | Agent B (B12/B14, batches 5–6) |
| [Cucumber-Radish Salad with Cider Vinegar](sides-and-salads/cucumber-radish-salad-with-cider-vinegar.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.167 g | 0.05 g | 0 mg | about 1 cup (1/2 of the batch) | Agent B (B18, v2) |
| [Herbed Boiled Red Potatoes](sides-and-salads/herbed-boiled-red-potatoes.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.177 g | 0.04 g | 0 mg | ~3/4 cup (1/6 of batch) | Agent B (B3–B8) |
| [German-Style Cucumber-Onion Vinegar Salad](sides-and-salads/german-style-cucumber-onion-vinegar-salad.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.179 g | 0.02 g | 0 mg | ~2/3 cup (1/6 of batch) | Agent B (B3–B8) |
| [Cooked Beet-Apple-Lime Relish](sides-and-salads/beet-apple-lime-slaw.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.203 g | 0.03 g | 0 mg | ¼ of the batch | Agent A (A25) |
| [Rutabaga-Potato Mash](sides-and-salads/rutabaga-potato-mash.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.206 g | 0.06 g | 1 mg | ~3/4 cup (1/4 of batch) | Agent B (B12/B14, batches 5–6) |
| [Maple-Cinnamon Baked Acorn Squash](sides-and-salads/maple-cinnamon-baked-acorn-squash.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.210 g | 0.04 g | 0 mg | 1/2 squash | Agent B (B3–B8) |
| [Butternut-Apple Cinnamon Bake](sides-and-salads/butternut-apple-cinnamon-bake.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.212 g | 0.04 g | 0 mg | ¼ of the batch | Agent A (A25) |
| [Orange-Honey Glazed Carrots (no butter)](sides-and-salads/orange-honey-glazed-carrots.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.214 g | 0.03 g | 0 mg | ~1/2 cup (1/6 of batch) | Agent B (B3–B8) |
| [Cooked Cucumber-Radish Spearmint Side](sides-and-salads/cooked-cucumber-radish-spearmint-side.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.220 g | 0.07 g | 0 mg | 1 portion (whole recipe) | Agent C (C16, v6 cooked), C-S1-N |
| [Garlic Potato-Turnip Mash (no butter)](sides-and-salads/garlic-potato-turnip-mash.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.226 g | 0.04 g | 1 mg | ~3/4 cup (1/6 of the batch) | Agent B (B3–B8) |
| [Steamed Kohlrabi & Carrot Coins with Dill](sides-and-salads/steamed-kohlrabi-carrot-coins-dill.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.234 g | 0.03 g | 0 mg | ~3/4 cup (1/4 of batch) | Agent B (B12/B14, batches 5–6) |
| [Turnip & Mushrooms with Parsley](sides-and-salads/turnip-mushroom-parsley.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.238 g | 0.03 g | 0 mg | ¼ of the batch | Agent A (A25) |
| [Warm Red Pepper, Cucumber & Tomato with Cilantro-Lime](sides-and-salads/warm-red-pepper-cucumber-tomato-cilantro-lime.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.239 g | 0.04 g | 0 mg | 1/4 of the batch (a small side portion) | Agent A (A28 #9 → A37 #2) |
| [Cilantro-Lime White Rice](sides-and-salads/cilantro-lime-white-rice.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.245 g | 0.06 g | 0 mg | ~1/2 cup (1/6 of batch) | Agent B (B3–B8) |
| [Lemon-Mint Couscous with Peas](sides-and-salads/lemon-mint-couscous-with-peas.md) 🟡 | snack / dessert / side (limit ≤ 1 g) | ✅ 0.252 g | 0.05 g | 0 mg | ~2/3 cup (1/6 of batch) | Agent B (B3–B8) |
| [Tomato-Green Chile Rice (Spanish-style, no oil)](sides-and-salads/tomato-green-chile-rice.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.277 g | 0.07 g | 0 mg | ~2/3 cup (1/6 of batch) | Agent B (B3–B8) |
| [Maple-Glazed Roasted Root Vegetables (no oil)](sides-and-salads/maple-roasted-root-vegetables.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.293 g | 0.06 g | 0 mg | ~3/4 cup (1/6 of the batch) | Agent B (B3–B8) |
| [Creamy Potato Salad (no mayo)](sides-and-salads/creamy-potato-salad.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.293 g | 0.06 g | 2 mg | ~3/4 cup (1/6 of batch) | Agent B (B3–B8) |
| [Braised Butternut Squash in Quick Tomato Sauce](sides-and-salads/braised-butternut-tomato-sauce.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.295 g | 0.06 g | 0 mg | ~3/4 cup (1/4 of batch) | Agent B (B12/B14, batches 5–6) |
| [No-Oil Oven 'Fries' with Quick Ketchup](sides-and-salads/no-oil-oven-fries-ketchup.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.297 g | 0.08 g | 0 mg | 1/2 of the fries + 1/2 of the quick ketchup | Agent B (B3–B8) |
| [Tangy Turnip, Apple & Potato Skillet](sides-and-salads/tangy-turnip-apple-and-potato-skillet.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.301 g | 0.07 g | 0 mg | ~1 cup (1/4 of batch) | Agent B (B12/B14, batches 5–6) |
| [Bread-Free Wild Rice & Apple 'Stuffing'](sides-and-salads/wild-rice-apple-stuffing.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.302 g | 0.06 g | 0 mg | ~3/4 cup (1/8 of the batch) | Agent B (B3–B8) |
| [Balsamic Roasted Beets & Red Onion](sides-and-salads/balsamic-roasted-beets-and-red-onion.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.305 g | 0.06 g | ? mg | about 3/4 cup (1/2 of the batch) | Agent B (B18, v2) |
| [Warm Lentil, Carrot & Lime Side](sides-and-salads/lentil-carrot-lime-salad.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.312 g | 0.05 g | 0 mg | ¼ of the batch | Agent A (A25) |
| [Garlic Smashed Red Potatoes (broth, no butter)](sides-and-salads/garlic-smashed-red-potatoes.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.320 g | 0.08 g | 0 mg | about 1 cup (1/2 of the batch) | Agent B (B18, v2) |
| [Sweet-Potato Cinnamon Mash (meal-size)](sides-and-salads/sweet-potato-cinnamon-mash.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.326 g | 0.16 g | 3 mg | 1 portion (whole recipe) | Agent C (C16, v6 cooked), C-M3-N |
| [Lemon-Pepper Roasted Turnips & Carrots](sides-and-salads/lemon-pepper-roasted-turnips-and-carrots.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.340 g | 0.05 g | 0 mg | about 1 cup (1/2 of the batch) | Agent B (B18, v2) |
| [Orange-Thyme Beets](sides-and-salads/orange-thyme-beets.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.346 g | 0.05 g | 0 mg | 1 portion (whole recipe) | Agent C (C16, v6 cooked), C-G5-N |
| [Lime Sweet Potato and Red Pepper Side](sides-and-salads/lime-sweet-potato-and-red-pepper-side.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.350 g | 0.05 g | 0 mg | entire recipe, no extras | Agent A (A64, v2), lime-sweet-potato-red-pepper |
| [Lemon-Garlic Steamed Green Beans](sides-and-salads/lemon-garlic-green-beans.md) 🟡 | snack / dessert / side (limit ≤ 1 g) | ✅ 0.354 g | 0.08 g | 0 mg | ~3/4 cup (1/6 of the batch) | Agent B (B3–B8) |
| [Lemon-Zest Steamed Zucchini](sides-and-salads/lemon-zest-steamed-zucchini.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.367 g | 0.10 g | 0 mg | about 1 cup (1/4 of batch) | Agent B (B3–B8) |
| [Garlic-Paprika Potato Wedges with Counted Tomato Dip](sides-and-salads/garlic-paprika-potato-wedges-with-counted-tomato-dip.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.380 g | 0.08 g | 0 mg | 1 portion (whole recipe) | Agent C (C23, v7), C7-S4 |
| [Cucumber-Tomato Salad with Honey-Vinegar Dressing](sides-and-salads/cucumber-tomato-herb-salad.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.401 g | 0.05 g | 0 mg | ≈ 1 cup (1/4 of the batch) | Agent C (C2) (Recipe 6) |
| [Lemon-Parsley Couscous](sides-and-salads/lemon-parsley-couscous.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.406 g | 0.07 g | 0 mg | 1 portion (whole recipe) | Agent C (C16, v6 cooked), C-G3-N |
| [Hot Citrus-Rice Cucumber Side with Dried Mint](sides-and-salads/hot-citrus-rice-cucumber-side-with-dried-mint.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.411 g | 0.08 g | 0 mg | 1 portion (whole recipe) | Agent C (C27, v7 replacement of v6), C7-V6-P1 |
| [Tomato-Garlic Green Beans](sides-and-salads/tomato-garlic-green-beans.md) 🟡 | snack / dessert / side (limit ≤ 1 g) | ✅ 0.425 g | 0.09 g | 0 mg | ¼ of the batch | Agent A (A25) |
| [Cucumber-Tomato Vinegar Salad](sides-and-salads/scrub-clean-cucumber-tomato-vinegar-salad.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.428 g | 0.10 g | 0 mg | 1 portion (whole recipe) | Agent C (C23, v7), C7-R1 |
| [Beet-Tomato Balsamic Salad](sides-and-salads/beet-tomato-balsamic-salad.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.430 g | 0.06 g | ? mg | 1 portion (whole recipe) | Agent C (C23, v7), C7-R4 |
| [Apple-Carrot Yogurt Slaw without Cabbage](sides-and-salads/apple-carrot-yogurt-slaw-without-cabbage.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.443 g | 0.11 g | 1 mg | 1 portion (whole recipe) | Agent C (C23, v7), C7-R2 |
| [Glass-Noodle Zucchini Bowl, no Lettuce Wrappers](sides-and-salads/glass-noodle-zucchini-bowl.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.494 g | 0.13 g | 0 mg | 1 portion (whole recipe) | Agent C (C27, v7 replacement of v6), C7-V6-P2 |
| [Stovetop Potato-Zucchini Egg-White Component](sides-and-salads/stovetop-potato-zucchini-egg-white-component.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.514 g | 0.10 g | 0 mg | 1 portion (whole recipe) | Agent C (C27, v7 replacement of v6), C7-V6-Q1 |
| [Zucchini & Tomato Tian with Dried Basil](sides-and-salads/zucchini-and-tomato-tian-with-dried-basil.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.531 g | 0.12 g | 0 mg | 1/3 of the dish | Agent B (B18, v2) |
| [Tomato Carrot Oregano Side](sides-and-salads/tomato-carrot-oregano-side.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.561 g | 0.09 g | 0 mg | entire recipe, no extras | Agent A (A64, v2), tomato-carrot-oregano-side |
| [Maple-Thyme Roasted Carrots & Parsnips](sides-and-salads/maple-thyme-roasted-carrots-and-parsnips.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.563 g | 0.09 g | 0 mg | about 1 cup (1/2 of the batch) | Agent B (B18, v2) |
| [Ginger Carrot and Zucchini Braise](sides-and-salads/ginger-carrot-and-zucchini-braise.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.598 g | 0.13 g | 0 mg | entire recipe, no extras | Agent A (A64, v2), ginger-carrot-zucchini-braise |
| [Apple-Balsamic Zucchini](sides-and-salads/apple-balsamic-zucchini.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.621 g | 0.15 g | ? mg | 1 portion (whole recipe) | Agent C (C27, v7 replacement of v6), C7-V6-G4 |
| [Zucchini-Cucumber Ribbons with Lemon-Basil Dressing](sides-and-salads/zucchini-cucumber-ribbons-with-lemon-basil-dressing.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.626 g | 0.18 g | 0 mg | 1 portion (whole recipe) | Agent C (C23, v7), C7-R3 |
| [Ginger-Lime Glass Noodles with Zucchini and Egg-White Ribbons](sides-and-salads/ginger-lime-glass-noodles-zucchini-egg-white.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.690 g | 0.14 g | 0 mg | 1 portion (whole recipe) | Agent C (C27, v7 replacement of v6), C7-V6-M2 |
| [Ginger-Lime Rice Noodles with Zucchini](sides-and-salads/ginger-lime-rice-noodles-with-zucchini.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.724 g | 0.18 g | 0 mg | 1 portion (whole recipe) | Agent C (C27, v7 replacement of v6), C7-V6-M5 |
| [Tomato-Zucchini Couscous Bowl, no Cabbage Wrapper](sides-and-salads/tomato-zucchini-couscous-bowl.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.802 g ⚠️ | 0.19 g | 0 mg | 1 portion (whole recipe) | Agent C (C27, v7 replacement of v6), C7-V6-G6 |

## Sauces, Dressings & Condiments

| Recipe | Counts as | Fat / serving | Sat fat | Chol. | Serving | Proposed by |
|---|---|---:|---:|---:|---|---|
| [Balsamic-Citrus Vegetable Marinade (fish-free)](sauces-and-condiments/balsamic-citrus-vegetable-marinade.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.012 g | 0.00 g | ? mg | 1/6 of the mixed marinade (about 1 Tbsp, not a measured yield); the vegetables are counted separately | Agent B (B3–B8) |
| [Spice Blend: Lemon-Pepper (salt-free)](sauces-and-condiments/spice-blend-lemon-pepper.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.019 g | 0.01 g | 0 mg | 1/6 of the finished (dried) blend by weight; drying changes the zest's weight, so no teaspoon equivalent is claimed (D90) | Agent B (B3–B8) |
| [Spice Blend: All-Purpose Garlic-Herb](sauces-and-condiments/spice-blend-garlic-herb.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.022 g | 0.01 g | 0 mg | about ¾ tsp (1/13 of the batch by weight; the blend is about 11 tsp in all, D59) | Agent B (B3–B8) |
| [Sweet-and-Sour Sauce (oil-free)](sauces-and-condiments/sweet-and-sour-sauce.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.024 g | 0.00 g | 0 mg | 2 Tbsp (1/8 of the batch) | Agent B (B3–B8) |
| [Raspberry-Balsamic Oil-Free Vinaigrette](sauces-and-condiments/raspberry-balsamic-vinaigrette.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.029 g | 0.00 g | ? mg | 2 Tbsp (1/8 of the batch) | Agent B (B3–B8) |
| [Single-Portion Orange-Ginger Vinaigrette without Oil](sauces-and-condiments/single-portion-orange-ginger-vinaigrette-without-oil.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.032 g | 0.00 g | 0 mg | 1 portion (whole recipe) | Agent C (C23, v7), C7-R6 |
| [Citrus-Ginger Vinaigrette (oil-free, soy-free)](sauces-and-condiments/citrus-ginger-vinaigrette.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.035 g | 0.01 g | 0 mg | 2 Tbsp (1/8 of the batch) | Agent B (B3–B8) |
| [Orange–Cranberry Relish (from canned whole-berry sauce)](sauces-and-condiments/cranberry-orange-relish.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.037 g | 0.00 g | 0 mg | 1/4 cup | Agent B (B3–B8) |
| [Pineapple 'Teriyaki-Style' Glaze (soy-free)](sauces-and-condiments/pineapple-teriyaki-style-glaze.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.038 g | 0.00 g | ? mg | 2 Tbsp (1/8 of the batch) | Agent B (B3–B8) |
| [Spice Blend: Cinnamon-Ginger 'Pumpkin Spice' (no nutmeg/cloves)](sauces-and-condiments/spice-blend-cinnamon-ginger.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.049 g | 0.02 g | 0 mg | about 1 tsp (1/8 of the batch by weight; the blend is about 8¼ tsp, D90) | Agent B (B3–B8) |
| [Quick Homemade Ketchup (no oil, lower sugar)](sauces-and-condiments/homemade-ketchup.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.052 g | 0.01 g | 0 mg | 1 Tbsp (1/16 of the batch) | Agent B (B3–B8) |
| [Caramelized-Onion Gravy (water-caramelized, no butter)](sauces-and-condiments/caramelized-onion-gravy.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.058 g | 0.02 g | ? mg | 1/4 cup (1/8 of batch) | Agent B (B12/B14, batches 5–6) |
| [Creamy Lemon-Dill Yogurt Dressing](sauces-and-condiments/lemon-dill-yogurt-dressing.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.063 g | 0.04 g | 1 mg | 2 Tbsp (1/8 of the batch) | Agent B (B3–B8) |
| [Single-Portion Creamy Lemon-Garlic Dressing](sauces-and-condiments/single-portion-creamy-lemon-garlic-dressing.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.067 g | 0.04 g | 1 mg | 1 portion (whole recipe) | Agent C (C23, v7), C7-R5 |
| [Molasses-Tomato BBQ Sauce (big batch, no oil)](sauces-and-condiments/molasses-tomato-bbq-sauce.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.072 g | 0.01 g | ? mg | 2 Tbsp (1/16 of the batch) | Agent B (B3–B8) |
| [ADA Fruit-Sweetened BBQ Sauce (recalculated)](sauces-and-condiments/ada-fruit-sweetened-bbq-sauce.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.073 g | 0.01 g | 0 mg | 2 Tbsp (1/4 of the batch) | Agent B (B3–B8) |
| [Skim-Yogurt Ranch Dressing / Dip](sauces-and-condiments/skim-yogurt-ranch.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.075 g | 0.02 g | 1 mg | 2 Tbsp (1/10 of the batch) | Agent B (B3–B8) |
| [Horseradish Cream (sour-cream base)](sauces-and-condiments/horseradish-cream.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.085 g | 0.00 g | 1 mg | 1 Tbsp (1/8 of the batch) | Agent B (B3–B8) |
| [Green Chile-Cucumber Salsa Verde](sauces-and-condiments/green-chile-cucumber-salsa-verde.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.089 g | 0.01 g | 0 mg | 1/4 cup | Agent B (B3–B8) |
| [Spice Blend: Low-Fat Taco Seasoning](sauces-and-condiments/spice-blend-taco.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.091 g | 0.02 g | 0 mg | roughly ¾ tsp (1/9 of the batch by weight; the blend is or 7¾ tsp, D90) | Agent B (B3–B8) |
| [Tzatziki-Style Cucumber Yogurt Sauce](sauces-and-condiments/tzatziki-style-cucumber-yogurt-sauce.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.094 g | 0.04 g | 1 mg | 1/4 cup | Agent B (B3–B8) |
| [Thousand Island Dressing (oil-free)](sauces-and-condiments/thousand-island-dressing.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.097 g | 0.00 g | 1 mg | 2 Tbsp (1/8 of the batch) | Agent B (B3–B8) |
| [Creamy Honey-Mustard Dressing (yogurt base)](sauces-and-condiments/honey-mustard-yogurt-dressing.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.102 g | 0.03 g | 0 mg | 2 Tbsp (1/8 of the batch) | Agent B (B3–B8) |
| [Mushroom Gravy (canned mushrooms, no broth)](sauces-and-condiments/mushroom-gravy-canned.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.109 g | 0.02 g | 0 mg | 1/4 cup (1/8 of batch) | Agent B (B12/B14, batches 5–6) |
| [Cooked Pico de Gallo (salsa cocida)](sauces-and-condiments/pico-de-gallo.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.120 g | 0.02 g | 0 mg | 1/4 cup | Agent B (B3–B8) |
| [Watermelon-Cucumber-Mint Salsa](sauces-and-condiments/watermelon-cucumber-mint-salsa.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.125 g | 0.02 g | 0 mg | 1/2 cup | Agent B (B3–B8) |
| [Warm Mango-Pineapple Salsa](sauces-and-condiments/mango-pineapple-salsa.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.142 g | 0.03 g | 0 mg | 1/4 cup | Agent B (B3–B8) |
| [Roasted Red Pepper Coulis (ADA, recalculated)](sauces-and-condiments/roasted-red-pepper-coulis.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.180 g | 0.02 g | 0 mg | 1/4 cup | Agent B (B3–B8) |
| [Cooked Tomato-Zucchini Salsa](sauces-and-condiments/tomato-zucchini-salsa.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.219 g | 0.05 g | 0 mg | ¼ of the batch (about ½ cup) | Agent A (A5) (A5 #3) |
| [Oil-Free Marinara](sauces-and-condiments/oil-free-marinara.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.323 g | 0.05 g | 0 mg | 1/2 cup | Agent B (B3–B8) |

## Snacks

| Recipe | Counts as | Fat / serving | Sat fat | Chol. | Serving | Proposed by |
|---|---|---:|---:|---:|---|---|
| [Sugar-Free Gelatin Fruit Cup](snacks/sugar-free-gelatin-fruit-cup.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.056 g | 0.00 g | 0 mg | 1/2 cup | Agent B (B3–B8) |
| [Salt & Vinegar Baked Potato Crisps (no oil)](snacks/salt-and-vinegar-baked-potato-crisps.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.080 g | 0.03 g | 0 mg | ~1 cup crisps (1/3 of batch) | Agent B (B12/B14, batches 5–6) |
| [Toasted Garlic-Onion Corn Flake Snack Mix](snacks/garlic-onion-corn-flake-snack-mix.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.136 g | 0.04 g | 0 mg | 1 cup (1/3 of batch) | Agent B (B12/B14, batches 5–6) |
| [Rosemary-Paprika Sweet-Potato Wedges](snacks/rosemary-paprika-sweet-potato-wedges.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.171 g | 0.06 g | 0 mg | 1 portion (whole recipe) | Agent C (C16, v6 cooked), C-S2-N |
| [Cinnamon Applesauce (no sugar added)](snacks/cinnamon-applesauce.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.178 g | 0.03 g | 0 mg | 1/2 cup | Agent B (B3–B8) |
| [Warm Chili-Lime Pineapple Spears](snacks/chili-lime-pineapple-spears.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.182 g | 0.02 g | 0 mg | about 1 cup | Agent B (B18, v2) |
| [Cooked Apple-Spearmint Lime Cup](snacks/cooked-apple-spearmint-lime-cup.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.205 g | 0.03 g | 0 mg | 1 portion (whole recipe) | Agent C (C16, v6 cooked), C-S3-N |
| [Quick-Pickled Cucumber & Carrot Ribbons](snacks/quick-pickled-cucumber-and-carrot-ribbons.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.213 g | 0.05 g | 0 mg | about 3/4 cup (1/2 of the batch) | Agent B (B18, v2) |
| [Cucumber 'Chips' with Quick Yogurt-Onion Dip](snacks/cucumber-chips-with-ranch.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.230 g | 0.03 g | 1 mg | 1 cup cucumber + all of the quick yogurt-onion dip | Agent B (B3–B8) |
| [Sweet-and-Sour Beet & Orange Cup](snacks/sweet-and-sour-beet-and-orange-cup.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.252 g | 0.04 g | 0 mg | about 1 cup | Agent B (B18, v2) |
| [Cooked Orange-Carrot-Ginger Purée](snacks/cooked-orange-carrot-ginger-puree.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.291 g | 0.04 g | 0 mg | 1 portion (whole recipe) | Agent C (C16, v6 cooked), C-S4-N |
| [Skim Yogurt Peach Parfait with Corn Flakes](snacks/skim-yogurt-peach-parfait-corn-flakes.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.313 g | 0.16 g | 2 mg | 1 parfait | Agent B (B3–B8) |
| [Cinnamon Baked Apple Chips](snacks/cinnamon-baked-apple-chips.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.317 g | 0.05 g | 0 mg | ~1/2 cup chips (from 1 apple) | Agent B (B3–B8) |
| [Ginger Pollock Fish Balls with Tamari-Lime Dip](snacks/ginger-pollock-fish-balls-with-tamari-lime-dip.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.330 g | 0.09 g | 28 mg | half the cooked balls by weight (about 4) + half the dip | Agent B (B32, v2) |
| [Mandarin Cottage-Cheese Cup](snacks/mandarin-cottage-cheese-cup.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.355 g | 0.19 g | 8 mg | 1 cup | Agent B (B17, v2) |
| [Cucumber Sticks with Counted Lemon-Yogurt Dip](snacks/cucumber-sticks-with-counted-lemon-yogurt-dip.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.357 g | 0.18 g | 2 mg | 1 portion (whole recipe) | Agent C (C23, v7), C7-S2 |
| [Egg-Drop Soup Cup with Creamed Corn](snacks/egg-drop-soup-cup-with-creamed-corn.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.399 g | 0.05 g | 0 mg | 1 large mug (about 1 1/2 cups) | Agent B (B32, v2) |
| [Ginger Rice-Noodle Egg-White Snack Bowl (no peanuts)](snacks/ginger-rice-noodle-egg-white-snack-bowl.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.419 g | 0.07 g | 0 mg | 1 portion (whole recipe) | Agent C (C28, v7), C7-N3 |
| [Peach-Ripple Greek Yogurt Cup](snacks/peach-ripple-yogurt-cup.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.424 g | 0.22 g | 9 mg | 1 bowl | Agent D (D2) (Recipe 3) |
| [Corn Flake, Pretzel & Apricot Crunch Mix](snacks/corn-flake-pretzel-and-apricot-crunch-mix.md) 🟡 | snack / dessert / side (limit ≤ 1 g) | ✅ 0.433 g | 0.06 g | 0 mg | about 1 cup | Agent B (B18, v2) |
| [Layered Bean Dip](snacks/fat-free-layered-bean-dip.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.483 g | 0.09 g | 1 mg | 1/8 of the layered dip + 1/8 of the steamed carrots (from 480 g raw) | Agent B (B2) |
| [Frozen Pineapple & Mango Cup](snacks/frozen-pineapple-and-mango-cup.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.524 g | 0.11 g | 0 mg | 1 1/2 cups | Agent B (B3–B8) |
| [Garlic-Tomato Matzo](snacks/garlic-tomato-matzo.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.576 g | 0.09 g | ? mg | 1 board | Agent B (B18, v2) |
| [Egg-White Potato Tomato Bowl](snacks/egg-white-potato-tomato-bowl.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.590 g | 0.07 g | 0 mg | entire recipe; no extras | Agent A (A51–A53, v2), egg-white-potato-tomato-bowl |
| [Plain Rice Cakes with Warm Canned Pear](snacks/plain-rice-cakes-with-warm-canned-pear.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.611 g | 0.11 g | 0 mg | entire recipe, no extras | Agent A (A62/A68, v2), rice-cakes-warm-pear |
| [Apple Slices with Maple-Cinnamon Yogurt Dip](snacks/apple-slices-with-maple-cinnamon-yogurt-dip.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.647 g | 0.15 g | 4 mg | 1 apple + 1/3 cup dip | Agent B (B17, v2) |
| [English-Muffin Mini Pizza (nonfat mozzarella)](snacks/english-muffin-mini-pizza.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.688 g | 0.09 g | 3 mg | 1 pizza (half an English muffin) | Agent B (B32, v2) |
| [Cucumber-Tomato Salad with Fat-Free Italian](snacks/cucumber-tomato-salad-with-fat-free-italian.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.695 g | 0.19 g | 1 mg | ~1 1/2 cups | Agent B (B17, v2) |
| [Smoky Paprika Popcorn](snacks/smoky-paprika-popcorn.md) 🟡 | snack / dessert / side (limit ≤ 1 g) | ✅ 0.698 g | 0.10 g | 0 mg | 1 portion (whole recipe) | Agent D (D39/D40/D43/D49, v2), D-v2-S1 |
| [Warm Paprika Chickpea Bites](snacks/warm-paprika-chickpea-bites.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.710 g | 0.06 g | 0 mg | 1/4 of the recipe | Agent D (D39/D40/D43/D49, v2), D-v2-S2 |
| [Rice Cakes with Fat-Free Cream Cheese & Jam](snacks/rice-cakes-with-fat-free-cream-cheese-and-jam.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.714 g | 0.23 g | 2 mg | 2 rice cakes | Agent B (B17, v2) |
| [Sweet Pepper and Warm Corn Cups](snacks/sweet-pepper-and-warm-corn-cups.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.775 g | 0.14 g | 0 mg | 1/2 of the recipe | Agent D (D39/D40/D43/D49, v2), D-v2-S3 |
| [Cinnamon-Sugar Air-Popped Popcorn](snacks/cinnamon-sugar-air-popped-popcorn.md) 🟡 | snack / dessert / side (limit ≤ 1 g) | ✅ 0.821 g ⚠️ | 0.12 g | 0 mg | ~2 1/2 cups popped | Agent B (B17, v2) |
| [Two-Bean Lemon Hummus with Counted Cucumber Dippers](snacks/two-bean-lemon-hummus-with-counted-cucumber-dippers.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.836 g ⚠️ | 0.13 g | 0 mg | 1 portion (whole recipe) | Agent C (C28, v7), C7-N1 |
| [Warm Corn-Tomato Cup](snacks/warm-corn-tomato-cup.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.846 g ⚠️ | 0.10 g | 0 mg | entire recipe, no extras | Agent A (A62/A68, v2), warm-corn-tomato-cup |
| [Baked Corn-Tortilla Chips with Salsa](snacks/baked-corn-tortilla-chips-with-salsa.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.850 g ⚠️ | 0.13 g | 0 mg | 8 chips + 1/4 cup salsa | Agent B (B17, v2) |
| [Black Bean Dip with Carrot, Cucumber & Pepper Sticks](snacks/black-bean-dip-with-carrot-cucumber-and-pepper-sticks.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.868 g ⚠️ | 0.17 g | 0 mg | about 1/4 cup dip + 1 1/2 cups vegetables | Agent B (B18, v2) |
| [Pretzels with Honey-Mustard Yogurt Dip](snacks/pretzels-with-honey-mustard-yogurt-dip.md) 🟡 | snack / dessert / side (limit ≤ 1 g) | ✅ 0.901 g ⚠️ | 0.14 g | 2 mg | ~3/4 oz pretzels + 3 Tbsp dip | Agent B (B17, v2) |
| [Tomato & Dried-Basil Bruschetta](snacks/tomato-and-dried-basil-bruschetta.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.904 g ⚠️ | 0.19 g | ? mg | 2 small toasts | Agent B (B17, v2) |

## Desserts

| Recipe | Counts as | Fat / serving | Sat fat | Chol. | Serving | Proposed by |
|---|---|---:|---:|---:|---|---|
| [Old-Fashioned Lemon Ice](desserts/lemon-ice.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.007 g | 0.00 g | 0 mg | ≈ ½ cup (1/4 of the batch) | Agent D (D6) |
| [Vanilla Meringue Kisses](desserts/lemon-meringue-kisses.md) 🟡 | snack / dessert / side (limit ≤ 1 g) | 🟢 0.019 g | 0.00 g | 0 mg | 3 kisses (1/12 of the batch) | Agent B (B2) + Agent D (D5) |
| [Coffee Granita](desserts/coffee-granita.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.024 g | 0.00 g | 0 mg | ~3/4 cup (1/4 of batch) | Agent B (B3–B8) |
| [Sweet Cherry Kissel (cornstarch fruit pudding)](desserts/sweet-cherry-kissel.md) 🟡 | snack / dessert / side (limit ≤ 1 g) | 🟢 0.025 g | 0.01 g | 0 mg | ~1/2 cup (1/4 of batch) | Agent B (B12/B14, batches 5–6) |
| [Peach-Cinnamon Compote](desserts/peach-cinnamon-compote.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.033 g | 0.00 g | 0 mg | ≈ ¼ cup (1/4 of the batch) | Agent D (D5) |
| [Warm Pineapple Tapioca](desserts/warm-pineapple-tapioca.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.047 g | 0.00 g | 0 mg | ~1/2 cup (1/4 of batch) | Agent B (B12/B14, batches 5–6) |
| [Grape-Lemon Layered Pops](desserts/grape-lemon-layered-pops.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.054 g | 0.01 g | 0 mg | 1 pop (¼ of the batch) | Agent D (D16) |
| [Cranberry-Orange Compote](desserts/cranberry-orange-compote.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.061 g | 0.01 g | 0 mg | ¼ of the batch (≈ ⅓ cup) | Agent D (D11) |
| [Concord Grape Granita](desserts/concord-grape-granita.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.082 g | 0.02 g | 0 mg | ≈ ⅓ cup shaved ice (1/4 of the batch) | Agent D (D5) |
| [Concord Grape Gelatin](desserts/concord-grape-gelatin.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.084 g | 0.02 g | 0 mg | ½ cup (1/4 of the batch) | Agent D (D6) |
| [Orange 'Creamsicle' Yogurt Pops](desserts/orange-creamsicle-yogurt-pops.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.086 g | 0.03 g | 0 mg | 1 pop (1/6 of batch) | Agent B (B3–B8) |
| [Peach-Strawberry Ice](desserts/peach-strawberry-ice.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.097 g | 0.01 g | 0 mg | ¼ of the batch | Agent D (D16) |
| [Skim-Milk Vanilla Pudding](desserts/skim-vanilla-pudding.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.101 g | 0.07 g | 2 mg | ½ cup (1/4 of the batch) | Agent D (D5) |
| [Cinnamon-Poached Pears](desserts/cinnamon-poached-pears.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.108 g | 0.02 g | 0 mg | ≈ ½ cup fruit + syrup (1/4 of the batch) | Agent D (D6) |
| [Small Vanilla Celebration Cake (egg whites)](desserts/small-vanilla-celebration-cake-with-egg-whites.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.113 g | 0.02 g | 0 mg | 1/8 of the recipe | Agent D (D33, v2), D-v2-03 |
| [Lemon Yogurt Chiffon (sugar-free gelatin)](desserts/lemon-yogurt-chiffon.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.114 g | 0.07 g | 1 mg | 1/2 cup | Agent B (B3–B8) |
| [Watermelon-Lime Ice](desserts/watermelon-lime-ice.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.124 g | 0.01 g | 0 mg | ¼ of the batch (≈ ½ cup shaved ice) | Agent D (D11) |
| [Strawberry-Milk Pops](desserts/strawberry-milk-pops.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.126 g | 0.04 g | 1 mg | 1 pop (¼ of the batch) | Agent D (D16) |
| [Stovetop Skim-Milk Tapioca Pudding (no yolk)](desserts/skim-milk-tapioca-pudding.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.128 g | 0.07 g | 2 mg | 1/2 cup | Agent B (B3–B8) |
| [Stewed Prune & Apricot Compote](desserts/stewed-prune-apricot-compote.md) 🟡 | snack / dessert / side (limit ≤ 1 g) | ✅ 0.135 g | 0.02 g | 0 mg | ~1/3 cup (1/4 of batch) | Agent B (B12/B14, batches 5–6) |
| [Apple-Pineapple Bake](desserts/apple-pineapple-bake.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.137 g | 0.02 g | 0 mg | ¼ of the batch | Agent D (D11) |
| [Strawberry Milk Gelatin](desserts/strawberry-milk-gelatin.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.139 g | 0.06 g | 2 mg | ¼ of the batch (≈ ⅔ cup) | Agent D (D11) |
| [Apricot-Yogurt Fool (cooked apricot, cold yogurt)](desserts/apricot-yogurt-fool.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.143 g | 0.07 g | 1 mg | ~2/3 cup (1/4 of batch) | Agent B (B12/B14, batches 5–6) |
| [Cranberry-Glazed Baked Pears](desserts/cranberry-glazed-baked-pears.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.145 g | 0.02 g | 0 mg | 1/2 pear + glaze | Agent B (B12/B14, batches 5–6) |
| [Warm Ginger Pears](desserts/warm-ginger-pears.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.148 g | 0.02 g | 0 mg | 1/4 of the recipe | Agent D (D33, v2), D-v2-07 |
| [Small Angel Food Cake (from scratch)](desserts/angel-food-cake.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.149 g | 0.02 g | 0 mg | 1 slice (⅛ cake) (1/8 of the batch) | Agent D (D6) |
| [Apple-Cranberry Corn-Flake Crisp](desserts/apple-cranberry-cornflake-crisp.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.158 g | 0.03 g | 0 mg | 1/4 of the dish | Agent D (D19) |
| [Strawberry Skim-Yogurt Freezer Bark](desserts/strawberry-skim-yogurt-freezer-bark.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.160 g | 0.07 g | 1 mg | 1/4 of the sheet | Agent B (B3–B8) |
| [Pineapple-Lime 'Whip' (soft-serve style)](desserts/pineapple-lime-whip.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.160 g | 0.02 g | 0 mg | ~1/2 cup (1/3 of batch) | Agent B (B3–B8) |
| [Watermelon-Lime Granita](desserts/watermelon-lime-granita.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.162 g | 0.02 g | 0 mg | 3/4 cup (1/6 of the batch) | Agent B (B3–B8) |
| [Crustless Apple-Pie Cups](desserts/crustless-apple-pie-cups.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.174 g | 0.03 g | 0 mg | 1/4 of the dish | Agent D (D19) |
| [Peach-Yogurt Ice Pops](desserts/peach-yogurt-ice-pops.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.212 g | 0.11 g | 4 mg | 1 pop (1/2 of the batch) | Agent D (D2) (Recipe 4) |
| [Cinnamon Baked Apples](desserts/cinnamon-baked-apples.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.222 g | 0.05 g | 0 mg | ½ cup (1/4 of the batch) | Agent A (A5) (A5 #4) + Agent C (C2) (Recipe 9) |
| [Cinnamon-Apricot Skim-Milk Rice Pudding](desserts/cinnamon-apricot-rice-pudding.md) 🟡 | snack / dessert / side (limit ≤ 1 g) | ✅ 0.226 g | 0.10 g | 2 mg | ~2/3 cup (1/6 of the batch) | Agent B (B3–B8) |
| [Angel Food Cake (boxed mix) with Warm Berry Compote](desserts/boxed-angel-food-cake-berry-compote.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.263 g | 0.03 g | 0 mg | 1 slice + ≈ 3 Tbsp compote (1/12 of the batch) | Agent B (B2) |
| [Peach-Blueberry Crisp with Corn-Flake Topping (no butter)](desserts/peach-blueberry-crisp.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.263 g | 0.02 g | 0 mg | ~2/3 cup (1/6 of the batch) | Agent B (B3–B8) |
| [Crustless Pumpkin Pie (no yolk, no cream)](desserts/crustless-pumpkin-pie.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.277 g | 0.14 g | 2 mg | 1/8 pie | Agent B (B3–B8) |
| [Frozen Banana-Pineapple Pops (dairy-free)](desserts/frozen-banana-pineapple-pops.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.279 g | 0.07 g | 0 mg | 1 pop (1/4 of the batch) | Agent B (B18, v2) |
| [Cinnamon-Molasses Baked Apples](desserts/cinnamon-molasses-baked-apples.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.317 g | 0.05 g | 0 mg | 1 apple + syrup (1/4 of the batch) | Agent B (B12/B14, batches 5–6) |
| [Warm Pumpkin Couscous Dessert Cups](desserts/warm-pumpkin-couscous-dessert-cups.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.322 g | 0.14 g | 1 mg | 1/2 of the recipe | Agent D (D39/D40/D43/D49, v2), D-v2-S4 |
| [Warm Apple-Vanilla Skim Pudding](desserts/warm-apple-vanilla-skim-pudding.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.332 g | 0.12 g | 3 mg | 1 portion (whole recipe) | Agent C (C23, v7), C7-S1 |
| [Angel Food Cake with Peaches & Vanilla Yogurt Cream](desserts/angel-food-cake-with-peaches-and-vanilla-yogurt-cream.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.343 g | 0.07 g | 2 mg | 1 slice + topping | Agent B (B17, v2) |
| [Banana-Strawberry 'Nice Cream'](desserts/banana-berry-nice-cream.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.347 g | 0.11 g | 1 mg | ½ cup (1/3 of the batch) | Agent C (C2) (Recipe 8, plain alternative) |
| [Dark Cocoa Vanilla Pudding](desserts/dark-cocoa-vanilla-pudding.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.373 g | 0.23 g | 2 mg | 1/4 of the recipe | Agent D (D33, v2), D-v2-01 |
| [Cooked Mango-Pineapple Sorbet](desserts/mango-pineapple-sorbet.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.380 g | 0.08 g | 0 mg | ½ cup (1/4 of the batch) | Agent B (B2) |
| [Butter-Free Bananas Foster](desserts/butter-free-bananas-foster.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.394 g | 0.13 g | 0 mg | 1 banana with sauce | Agent B (B20, v2) |
| [Vanilla 'Sundae' with Fat-Free Ice Cream and Warm Pineapple-Ginger Sauce](desserts/vanilla-sundae-with-fat-free-ice-cream-and-pineapple-ginger-sauce.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.411 g | 0.01 g | 0 mg | 1/2 cup ice cream + 1/4 cup sauce | Agent B (B3–B8) |
| [Dairy-Free Baked Pumpkin Custard Cups](desserts/dairy-free-baked-pumpkin-custard-cups.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.415 g | 0.16 g | 0 mg | 1 ramekin (1/4 of the batch) | Agent B (B20, v2) |
| [Mango-Lime Sorbet](desserts/mango-lime-sorbet.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.465 g | 0.11 g | 0 mg | ~1/2 cup (1/4 of batch) | Agent B (B3–B8) |
| [Baked Pears with Cocoa-Prune Sauce](desserts/baked-pears-with-cocoa-prune-sauce.md) 🟡 | snack / dessert / side (limit ≤ 1 g) | ✅ 0.491 g | 0.17 g | 0 mg | 1/2 of the recipe | Agent D (D39/D40/D43/D49, v2), D-v2-S6 |
| [Chocolate Pumpkin Yogurt Swirl](desserts/chocolate-pumpkin-yogurt-swirl.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.522 g | 0.30 g | 1 mg | 1/4 of the recipe | Agent D (D33, v2), D-v2-04 |
| [Chocolate Pudding Parfait with Strawberries](desserts/chocolate-pudding-parfait-with-strawberries.md) 🟡 | snack / dessert / side (limit ≤ 1 g) | ✅ 0.547 g | 0.01 g | 1 mg | 1 parfait | Agent B (B17, v2) |
| [Apple-Oat Crisp (no nuts)](desserts/apple-oat-crisp-no-nuts.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.567 g | 0.08 g | 0 mg | 1/4 of the recipe | Agent D (D33, v2; revised D37), D-v2-02 |
| [Chocolate Banana Baked Custard](desserts/chocolate-banana-baked-custard.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.567 g | 0.26 g | 2 mg | 1/4 of the recipe | Agent D (D33, v2), D-v2-06 |
| [Warm Cinnamon Baked Pear with Fat-Free Ice Cream](desserts/warm-cinnamon-baked-pear-with-fat-free-ice-cream.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.574 g | 0.04 g | 0 mg | 1 pear + 1/2 cup ice cream | Agent B (B17, v2) |
| [Pineapple-Oat Crumble Cups](desserts/pineapple-oat-crumble-cups.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.593 g | 0.07 g | 0 mg | 1/4 of the recipe | Agent D (D33, v2), D-v2-05 |
| [Frozen Cocoa-Glazed Banana Coins](desserts/frozen-cocoa-glazed-banana-coins.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.604 g | 0.27 g | 0 mg | about 12 coins | Agent B (B20, v2) |
| [Warm Cocoa-Orange Cup](desserts/warm-cocoa-orange-cup.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.627 g | 0.27 g | 0 mg | 1 portion (whole recipe) | Agent D (D39/D40/D43/D49, v2), D-v2-S5 |
| [Frozen Banana-Cocoa 'Nice Cream'](desserts/frozen-banana-cocoa-nice-cream.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.837 g ⚠️ | 0.39 g | 1 mg | ~3/4 cup | Agent B (B17, v2) |
| [Banana Split with Fat-Free Ice Cream](desserts/banana-split-with-fat-free-ice-cream.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.871 g ⚠️ | 0.12 g | 0 mg | 1 banana split | Agent B (B17, v2) |

## Drinks

| Recipe | Counts as | Fat / serving | Sat fat | Chol. | Serving | Proposed by |
|---|---|---:|---:|---:|---|---|
| [Iced Citrus Black-Tea Cooler](drinks/iced-citrus-black-tea-cooler.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.024 g | 0.01 g | 0 mg | 1 cup (1/4 of the batch) | Agent B (B3–B8) |
| [Ginger-Maple Switchel](drinks/ginger-maple-switchel.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.034 g | 0.01 g | 0 mg | 1 cup (1/4 of batch) | Agent B (B3–B8) |
| [Strawberry-Mint Infused Sparkling Water (ADA-style)](drinks/strawberry-mint-sparkling-water.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.055 g | 0.00 g | 0 mg | 1 1/2 cups | Agent B (B3–B8) |
| [Strawberry Lemonade (canned strawberries)](drinks/fresh-strawberry-lemonade.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.080 g | 0.01 g | 0 mg | ~1 cup (1/6 of batch) | Agent B (B3–B8) |
| [Sparkling Cranberry-Lime Spritzer](drinks/sparkling-cranberry-lime-spritzer.md) | snack / dessert / side (limit ≤ 1 g) | 🟢 0.091 g | 0.01 g | 0 mg | ~1 cup (1/4 of batch) | Agent B (B3–B8) |
| [Skim Masala Chai Latte](drinks/skim-masala-chai-latte.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.122 g | 0.08 g | 2 mg | 1 mug (1/2 of batch) | Agent B (B3–B8) |
| [Cucumber-Mint-Lime Agua Fresca](drinks/cucumber-mint-lime-agua-fresca.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.126 g | 0.01 g | 0 mg | ~1 cup (1/5 of batch) | Agent B (B3–B8) |
| [Watermelon Agua Fresca](drinks/watermelon-agua-fresca.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.162 g | 0.02 g | 0 mg | ~1 cup (1/6 of batch) | Agent B (B3–B8) |
| [Skim 'Latte' Steamer with Cinnamon](drinks/skim-latte-steamer.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.181 g | 0.11 g | 4 mg | 1 mug (~300 ml) | Agent B (B3–B8) |
| [Hot Spiced Apple Cider](drinks/hot-spiced-apple-cider.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.216 g | 0.04 g | 0 mg | ~2/3 cup (1/6 of batch) | Agent B (B3–B8) |
| [Peach-Milk Slush](drinks/peach-milk-slush.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.260 g | 0.14 g | 5 mg | ≈ 1½ cups | Agent D (D2) (Recipe 5) |
| [Skim 'Eggnog' (yolk-free, cooked)](drinks/skim-eggnog.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.286 g | 0.16 g | 5 mg | 1 cup (1/2 of the batch) | Agent B (B3–B8) |
| [Strawberry Milk Breakfast Shake](drinks/strawberry-milk-breakfast-shake.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.329 g | 0.10 g | 3 mg | ≈ 1 cup | Agent E variant of Agent C's C-B3 (C3, v2) |
| [Skim Strawberry-Banana Smoothie](drinks/skim-strawberry-banana-smoothie.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.392 g | 0.14 g | 2 mg | 1 1/4 cups | Agent B (B3–B8) |
| [Summer Breeze Smoothie (NHLBI, recalculated)](drinks/summer-breeze-smoothie.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.406 g | 0.15 g | 2 mg | ≈ 1 cup (1/3 of the batch) | Agent B (B2) |
| [Peach-Banana Yogurt Smoothie](drinks/peach-banana-yogurt-smoothie.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.564 g | 0.21 g | 5 mg | ~1 1/2 cups | Agent B (B17, v2) |
| [Single-Serve Cocoa Vanilla Milk](drinks/single-serve-cocoa-vanilla-milk.md) | snack / dessert / side (limit ≤ 1 g) | ✅ 0.572 g | 0.35 g | 4 mg | 1 portion (whole recipe) | Agent D (D33, v2), D-v2-08 |

> **What this audit does and does not prove.** Fat values are computed from USDA SR28 per-100 g data multiplied by the gram weight of each ingredient. They are *estimates of real fat*, not lab assays and not chemical proof of zero — virtually every whole food contains a trace of natural fat. The user's limits (2026-12-03) are **at most 3 g fat per meal** and **at most 1 g per snack, dessert, side, sauce or drink**; each page is checked against its own limit using the more conservative of the cooked and dry-basis estimates. Anything you add that is not listed (sides, toppings, dippers, bigger portions) adds fat that is **not** included. A whole plate (main + side + sauce) should stay within 3 g. Brands vary: compare labels and prefer products with no added oil, butter or cream. This is not medical advice — very high cholesterol needs a clinician; the AHA advises limiting saturated fat and dietary cholesterol.
