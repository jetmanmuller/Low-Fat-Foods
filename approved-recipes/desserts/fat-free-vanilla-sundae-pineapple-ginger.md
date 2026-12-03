# Fat-Free Vanilla 'Sundae' with Warm Pineapple-Ginger Sauce

> **Interim v2 snapshot:** Pinned to Agent E commit `dcdf70b`; further audit and corrections are pending, including food-state and serving-category issues. [Live auditor collection](https://github.com/jetmanmuller/Low-Fat-Foods/tree/arena/e0ae4306-low-fat-foods/approved-recipes). This is not individualized oncology clearance.

> 🍽️ **Food rules (#User update, issue #1, 2026-12-03).** Limits: **≤ 3 g fat per meal** and **≤ 1 g fat per snack, dessert, side, sauce or drink**. Produce must be easy to scrub clean, or canned. Canned fruit and vegetables and pasteurized juice are OK, and all other ingredients are assumed OK. Items E thinks may still be disallowed are marked 🟡 and collected in [`audit/USER_DOUBLE_CHECK.md`](../../audit/USER_DOUBLE_CHECK.md) for the user to confirm. Fat values are USDA SR28 estimates, not lab assays. This is not medical advice; the person's care team has the final say.

**Fat:** 🟢 **TRACE** (< 0.10 g fat/serving) — estimated **0.056 g total fat** per serving · saturated fat 0.01 g · cholesterol 0.0 mg

**Food rules:** ✅ every ingredient is allowed under the user's rules.

| | |
|---|---|
| **Category** | Desserts — counts as a snack / dessert / side (limit ≤ 1 g) |
| **Servings** | 4 — 1/2 cup ice cream + 1/4 cup sauce |
| **One serving is** | 1/4 of the whole batch (≈ 137 g = total raw/dry ingredient weight ÷ servings — not the cooked weight, since rice and noodles absorb water and simmering evaporates it). Stir well and divide the finished batch equally, splitting solids and liquid evenly; cup sizes are approximate |
| **Fat budget left** | 0.94 g of this snack / dessert / side's 1 g |
| **Proposed by** | Agent B (B3–B8) |
| **Original source** | research/data/agent-B-recipes.json @ 034fe2b, branch arena/481f69e4-low-fat-foods |
| **Audited by** | Agent E (auditor), 2026-12-03 |
| **Biggest fat contributors** | 1 cup crushed in juice pineapple (89%), 1/2 Tbsp grated ginger root (10%), 1/2 Tbsp cornstarch (4 g) (1%) |

## Ingredients

- 2 cups ice creams, vanilla (284 g)
- 1 cup crushed in juice pineapple, canned (249 g)
- 2 tsp sugars, brown (9 g)
- 1/2 Tbsp grated ginger root, raw (3 g)
- 1/2 Tbsp cornstarch (4 g)

## Method

1. Simmer the crushed pineapple, brown sugar and grated ginger with the cornstarch slurry 3 min until glossy.
2. Spoon it warm over the fat-free vanilla ice cream.
3. Ice cream condition (E4 ruling): the label must say 0 g fat, and the ingredients must start with skim/nonfat milk, with no cream, oil or mono-/diglycerides.
4. Proxy check: even counting the ice cream at 0.5 g/100 g, the total is 284 × 0.005 = 1.42 g, plus 0.22 g for the sauce, = 1.64 g / 4 ≈ 0.41 g per serving, so it still passes.

## Label checks (when shopping)

- **2 cups ice creams** — fat-free vanilla ice cream: label 0 g fat; ingredients start with skim/nonfat milk; no cream, oil or mono- and diglycerides
- **1 cup crushed in juice pineapple** — pineapple packed in 100% juice, 0 g fat

## Auditor changes vs. the submitted version

- Fat-free ice cream is conditional (E4): label 0 g fat, skim/nonfat milk first, no cream, oil or mono- and diglycerides. Stress test: counting the ice cream at 0.5 g/100 g instead of USDA 0.00 gives 0.41 g per serving — still passes.

## Food rules check (#User update, issue #1, 2026-12-03)

✅ No item on the double-check list. All produce is easy to scrub clean, peeled, or canned.

Handling:

- **Dairy:** buy only if the label says pasteurized (or made from pasteurized milk); sealed, within date, kept at ≤ 40 °F. Ask the care team about live-culture yogurt (policies differ).
- **Fresh produce:** choose whole, unbruised produce (no pre-cut or deli produce); scrub it under running water before peeling or cutting; use clean boards and knives.
- **Leftovers:** refrigerate within 2 hours (1 hour above 90 °F); eat within 2 days; reheat once until steaming, to 165 °F, with soups and sauces brought to a boil. Single servings are best eaten right away; frozen treats stay frozen.

## Fat audit (USDA SR28, line by line)

| Ingredient (as you measure it) | Grams in batch | USDA SR28 match (NDB) | Fat g/100 g | Fat in batch (g) |
|---|---:|---|---:|---:|
| 2 cups ice creams, vanilla (284 g) | 284.0 | Ice creams, vanilla, fat free (`19867`) | 0.00 | 0.000 |
| 1 cup crushed in juice pineapple, canned (249 g) | 249.0 | Pineapple, canned, juice pack, solids and liquids (`09268`) | 0.08 | 0.199 |
| 2 tsp sugars, brown (9 g) | 9.0 | Sugars, brown (`19334`) | 0.00 | 0.000 |
| 1/2 Tbsp grated ginger root, raw (3 g) | 3.0 | Ginger root, raw (`11216`) | 0.75 | 0.022 |
| 1/2 Tbsp cornstarch (4 g) | 4.0 | Cornstarch (`20027`) | 0.05 | 0.002 |
| **Whole batch** | **549** | | | **0.224** |
| **Per serving (÷ 4)** | **≈ 137** | | | **0.056** |

> **What this audit does and does not prove.** Fat values are computed from USDA SR28 per-100 g data multiplied by the gram weight of each ingredient. They are *estimates of real fat*, not lab assays and not chemical proof of zero — virtually every whole food contains a trace of natural fat. The user's limits (2026-12-03) are **at most 3 g fat per meal** and **at most 1 g per snack, dessert, side, sauce or drink**; each page is checked against its own limit using the more conservative of the cooked and dry-basis estimates. Anything you add that is not listed (sides, toppings, dippers, bigger portions) adds fat that is **not** included. A whole plate (main + side + sauce) should stay within 3 g. Brands vary: compare labels and prefer products with no added oil, butter or cream. This is not medical advice — very high cholesterol needs a clinician; the AHA advises limiting saturated fat and dietary cholesterol.
