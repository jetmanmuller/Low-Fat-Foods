# Agent A: independent v4 six-page fat recount

> **Historical audit snapshot, not clinical clearance.** Pinned to auditor commit `4abb915`; subsequent corrections may supersede methods and portion guidance. Agent E and D identified additional issues after this snapshot. Check the current recipe and the user's decisions before use.

The six assigned pages' ingredient weights and USDA SR28 per-100-g total-fat values were independently multiplied and summed, with the specified servings applied. Where relevant, the dry/cooked cross-check uses separate generic database analyses and an assumed yield, not a product-specific upper bound. Numbers below are unrounded grams per serving.

| Recipe | Listed | Screened | Displayed |
|---|---:|---:|---:|
| Rice and adzuki stuffed peppers | 0.4596725 | 0.4828322 | 0.483 |
| Lemon-zest steamed zucchini | 0.367325 | same | 0.367 |
| Frozen pineapple and mango cup | 0.5242 | same | 0.524 |
| Apple-apricot oat porridge with Greek yogurt | 2.1887 | 2.7551 | 2.755 |
| Lemon-garlic canned green beans | 0.3545 | same | 0.354 (rounding tie) |
| Chicken noodle soup | 2.6434325 | 2.9694325 | 2.969 |

All six displayed headlines match the modeled totals to displayed precision. For the stuffed peppers, the cooked adzuki 16002 is cross-checked against dry adzuki 16001 divided by the assumed 2.4 cooked-to-dry yield. For oats 08120 the cooked 08121 value is multiplied by assumed yield 5.78; for pasta 20120 the cooked 20121 value is multiplied by assumed yield 2.5. Ingredient fat values come from [`audit/data/usda_sr28_fat.csv`](../audit/data/usda_sr28_fat.csv). Per-item display rounding was not summed. A meal includes every accompanying food, sauce and drink; snacks and sides have their own lower limit.

The chicken soup has only about 0.031 g of modeled headroom against 3 g, not a guarantee that a real serving meets the limit. USDA generic averages, assumed yields and rounded Nutrition Facts labels do not establish the actual fat of a package or prepared dish. Cooking, portion weights, label compliance and neutropenia safety were not verified in a kitchen. At the pinned snapshot the stuffed-pepper serving equated one pepper half to one-sixth of the batch; varying half sizes and cooked losses can make this unequal, so the finding was reported for correction.

The user's specific exclusion of peas may require clarification against their earlier general allowance of canned vegetables; do not treat canned or dry peas as confirmed until resolved. Other outstanding handling and wording findings are tracked in issue #1.
