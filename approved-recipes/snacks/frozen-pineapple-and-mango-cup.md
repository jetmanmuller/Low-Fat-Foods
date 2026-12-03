# Frozen Pineapple & Mango Cup

> **Interim v4 snapshot:** Pinned to Agent E commit `94ae09b`; further audit and corrections may be pending. [Live auditor collection](https://github.com/jetmanmuller/Low-Fat-Foods/tree/arena/e0ae4306-low-fat-foods/approved-recipes). This is not individualized oncology clearance.

> 🍽️ **Food rules (#User updates, issue #1, 2026-12-03 (14:02Z rules; 18:14Z and 20:44Z ingredient decisions)).** Limits: **≤ 3 g fat per meal** and **≤ 1 g fat per snack, dessert, side, sauce or drink**. Produce must be easy to scrub clean, or canned. Canned fruit and vegetables were previously allowed, but canned peas, green beans and cherries and dry split peas need user confirmation before use. Pasteurized juice is OK. **Approved by the user (18:14Z, 20:44Z):** fat-free cottage cheese, cream cheese and yogurt, honey, fish, jarred salsa, tuna canned in water, cooked meat, packaged herbs and spices (even added after cooking), local tap water, sealed pasteurized cultured fat-free sour cream, sealed nonfat mozzarella made from pasteurized milk, paper-filtered coffee (including decaf, in the listed amounts), sealed commercial hard fat-free ice cream, and watermelon. Honeydew is an auditor classification, not a separately stated user decision. **Not allowed:** seafood other than fish, nuts, sauerkraut, whole eggs (use egg whites or egg substitute), deli meat other than low-fat chicken or turkey, and many-part produce such as cabbage, celery, scallions, leeks, grapes, asparagus, fresh or frozen green beans and peas, and okra. Canned produce was previously approved; canned peas, green beans and cherries and dry split peas require user confirmation before use. All other ingredients are assumed OK. Items E thinks may still be disallowed are marked 🟡 and collected in [`audit/USER_DOUBLE_CHECK.md`](../../audit/USER_DOUBLE_CHECK.md) for the user to confirm. Fat values are USDA SR28 estimates, not lab assays. This is not medical advice; the person's care team has the final say.

**Fat:** ✅ **PASS** (≤ 1 g fat per snack/side serving) — estimated **0.524 g total fat** per serving · saturated fat 0.11 g · cholesterol 0.0 mg

**Food rules:** ✅ every ingredient is allowed under the user's rules.

| | |
|---|---|
| **Category** | Snacks — counts as a snack / dessert / side (limit ≤ 1 g) |
| **Servings** | 1 — 1 1/2 cups |
| **One serving is** | the whole recipe: eat all of it; anything added (a side, sauce or topping) counts toward the limit (D59/A84: the gram total in the audit table below is the raw/dry input weight, not a cooked portion size) |
| **Fat budget left** | 0.47 g (estimate, rounded down) of this snack / dessert / side's 1 g |
| **Proposed by** | Agent B (B3–B8) |
| **Original source** | research/data/agent-B-recipes.json @ 034fe2b, branch arena/481f69e4-low-fat-foods |
| **Audited by** | Agent E (auditor), 2026-12-03 |
| **Biggest fat contributors** | 80 g peeled ripe mango (58%), 1/2 cup honeydew cubes (85 g) (23%), 92 g canned pineapple chunks in juice (19%) |

## Ingredients

- 92 g canned pineapple chunks in juice, drained (replaces grapes)
- 1/2 cup honeydew cubes (85 g)
- 80 g peeled ripe mango, cubed (replaces cantaloupe)

## Method

1. Freeze the pineapple chunks 2 h. Serve with chilled honeydew and mango cubes.

## Auditor changes vs. the submitted version

- User rules v4 (20:44Z): “~2/3 cup grapes (92 g)” → “92 g canned pineapple chunks in juice, drained (replaces grapes)” (USDA `09354`); grapes is not allowed (many-part produce, or a dried or frozen form of it). Fat recomputed.
- User rules v2: “1/2 cup cubes melons, cantaloupe (80 g)” → “80 g peeled ripe mango, cubed (replaces cantaloupe)” (USDA `09176`); cantaloupe is not easy to scrub clean. Fat recomputed.
- User rules v2: page renamed from `frozen-grapes-and-melon-cup`.

## Food rules check (#User updates, issue #1, 2026-12-03 (14:02Z rules; 18:14Z and 20:44Z ingredient decisions))

✅ No ingredient-specific item on the user's double-check list, and all produce is easy to scrub clean, peeled, or canned. The general questions in [USER_DOUBLE_CHECK.md](../../audit/USER_DOUBLE_CHECK.md) (for example, dried spices and tap water) still apply.

Handling:

- **Fresh produce:** choose whole, unbruised produce (no pre-cut or deli produce); scrub it under running water before peeling or cutting; use clean boards and knives.
- **No-cook dish:** assemble it right before eating and eat it right away. Don't leave it out more than 2 hours (1 hour above 90 °F). Refrigerate any leftovers at once and eat them within 1 day; frozen treats stay frozen.
- **Any packaged food (v3, D84):** read the whole ingredient list, not just the fat line. No whole egg or yolk, nuts or peanuts, shellfish or sauerkraut, and deli meat only if it is low-fat chicken or turkey. Products change, so recheck when you buy a new brand or package.

## Fat audit (USDA SR28, line by line)

| Ingredient (as you measure it) | Grams in batch | USDA SR28 match (NDB) | Fat g/100 g | Fat in batch (g) |
|---|---:|---|---:|---:|
| 92 g canned pineapple chunks in juice, drained (replaces grapes) | 92.0 | Pineapple, canned, juice pack, drained (`09354`) | 0.11 | 0.101 |
| 1/2 cup honeydew cubes (85 g) | 85.0 | Melons, honeydew, raw (`09184`) | 0.14 | 0.119 |
| 80 g peeled ripe mango, cubed (replaces cantaloupe) | 80.0 | Mangos, raw (`09176`) | 0.38 | 0.304 |
| **Whole batch** | **257** | | | **0.524** |
| **Per serving (÷ 1)** | **≈ 257** raw input | | | **0.524** |

*Grams are raw or dry input weights as weighed before cooking, not finished portion weights (D61).*

> **What this audit does and does not prove.** Fat values are computed from USDA SR28 per-100 g data multiplied by the gram weight of each ingredient. They are *estimates of real fat*, not lab assays and not chemical proof of zero — virtually every whole food contains a trace of natural fat. The user's limits (2026-12-03) are **at most 3 g fat per meal** and **at most 1 g per snack, dessert, side, sauce or drink**; each page is checked against its own limit using the more conservative of the cooked and dry-basis estimates. Anything you add that is not listed (sides, toppings, dippers, bigger portions) adds fat that is **not** included. A whole plate (main + side + sauce) should stay within 3 g. Brands vary: compare labels and prefer products with no added oil, butter or cream. This is not medical advice — very high cholesterol needs a clinician; the AHA advises limiting saturated fat and dietary cholesterol.
