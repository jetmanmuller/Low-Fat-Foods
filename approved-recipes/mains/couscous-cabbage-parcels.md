# Couscous Cabbage Parcels (light main)

> **Interim v2 snapshot:** Pinned to Agent E commit `a3929f9`; further audit and corrections are pending. [Live auditor collection](https://github.com/jetmanmuller/Low-Fat-Foods/tree/arena/e0ae4306-low-fat-foods/approved-recipes). This is not individualized oncology clearance.

> 🍽️ **Food rules (#User update, issue #1, 2026-12-03).** Limits: **≤ 3 g fat per meal** and **≤ 1 g fat per snack, dessert, side, sauce or drink**. Produce must be easy to scrub clean, or canned. Canned fruit and vegetables and pasteurized juice are OK, and all other ingredients are assumed OK. Items E thinks may still be disallowed are marked 🟡 and collected in [`audit/USER_DOUBLE_CHECK.md`](../../audit/USER_DOUBLE_CHECK.md) for the user to confirm. Fat values are USDA SR28 estimates, not lab assays. This is not medical advice; the person's care team has the final say.

**Fat:** ✅ **PASS** (≤ 3 g fat per meal serving) — estimated **0.476 g total fat** per serving · saturated fat 0.12 g · cholesterol 0.0 mg

**Food rules:** 🟡 allowed, but 1 item(s) are on the user's double-check list (see below).

| | |
|---|---|
| **Category** | Mains (Lunch & Dinner) — counts as a meal (limit ≤ 3 g) |
| **Servings** | 1 — 1 portion (whole recipe) |
| **One serving is** | 1/1 of the whole batch (≈ 357 g = total raw/dry ingredient weight ÷ servings — not the cooked weight, since rice and noodles absorb water and simmering evaporates it). Stir well and divide the finished batch equally, splitting solids and liquid evenly; cup sizes are approximate |
| **Fat budget left** | 2.52 g of this meal's 3 g — room for a side or sauce, as long as the whole plate stays ≤ 3 g |
| **Proposed by** | Agent C (C16, v6 cooked), C-G6-N |
| **Original source** | recipes/agent-C-v6-cooked-review.json @ bbf11aa, branch arena/73aab475-low-fat-foods |
| **Audited by** | Agent E (auditor), 2026-12-03 |
| **Biggest fat contributors** | 25 g couscous (34%), 150 g cabbage (31%), 60 g tomatoes (25%) |

## Ingredients

- 25 g couscous, dry
- 150 g cabbage, raw 🟡
- 60 g tomatoes, red
- 20 g onions, raw
- 0.4 g (about 0.5 tsp) dried basil
- 2 g garlic, raw
- 100 g water, tap

## Method

1. Weigh plain refined couscous DRY (25 g) and vegetables RAW. Cook the measured couscous fully in water. Steam cabbage leaves until tender. Simmer onion, garlic, tomato, basil and any torn cabbage pieces until thoroughly cooked. Mix all prepared couscous into the cooked filling, divide among the measured leaves, roll and simmer covered until filling and leaves are hot/tender throughout. No raw herbs in assembled parcels.

## Auditor changes vs. the submitted version

- User rules v2: “2 g basil, fresh” → “0.4 g (about 0.5 tsp) dried basil” (USDA `02003`); fresh basil is not easy to scrub clean. Fat recomputed.

## Notes

- Clinical status from C (v6): HOLD — joint B/E fat+NFS review and treating oncology team guidance required. C's proposed N-OK is a process-review request, not clearance.
- One whole portion; all listed ingredients are heated in this proposed revision. No raw garnish, cold assembly, transport or shelf-stability clearance. This may be only a small meal component; not a complete daily diet.

## Food rules check (#User update, issue #1, 2026-12-03)

🟡 **On the user's double-check list** (assumed allowed until the user says otherwise):

- 150 g cabbage, raw — borderline produce: remove outer leaves and rinse; tight head is hard to scrub

Handling:

- **Water and ice:** some centers require boiled or bottled water; follow the care team.
- **Fresh produce:** choose whole, unbruised produce (no pre-cut or deli produce); scrub it under running water before peeling or cutting; use clean boards and knives.
- **Leftovers:** refrigerate within 2 hours (1 hour above 90 °F); eat within 2 days; reheat once until steaming, to 165 °F, with soups and sauces brought to a boil. Single servings are best eaten right away; frozen treats stay frozen.

## Fat audit (USDA SR28, line by line)

| Ingredient (as you measure it) | Grams in batch | USDA SR28 match (NDB) | Fat g/100 g | Fat in batch (g) |
|---|---:|---|---:|---:|
| 25 g couscous, dry | 25.0 | Couscous, dry (`20028`) | 0.64 | 0.160 |
| 150 g cabbage, raw | 150.0 | Cabbage, raw (`11109`) | 0.10 | 0.150 |
| 60 g tomatoes, red | 60.0 | Tomatoes, red, ripe, raw, year round average (`11529`) | 0.20 | 0.120 |
| 20 g onions, raw | 20.0 | Onions, raw (`11282`) | 0.10 | 0.020 |
| 0.4 g (about 0.5 tsp) dried basil | 0.4 | Spices, basil, dried (`02003`) | 4.07 | 0.016 |
| 2 g garlic, raw | 2.0 | Garlic, raw (`11215`) | 0.50 | 0.010 |
| 100 g water, tap | 100.0 | Beverages, water, tap, drinking (`14411`) | 0.00 | 0.000 |
| **Whole batch** | **357** | | | **0.476** |
| **Per serving (÷ 1)** | **≈ 357** | | | **0.476** |

**Cooked/dry cross-check:** 0.476 g per serving when every grain or legume is counted on both USDA bases and the higher one is kept. A cooked item is also counted at its dry value ÷ yield (beans/lentils 2.4, couscous 3.03, soba 2.0, rice noodles 2.4). A dry item is also counted at its cooked value × yield (pasta 2.5, rice 3.0, oats 5.78, couscous 3.03, beans/lentils 2.4). USDA's cooked and dry entries are separate analyses that don't always agree, so a recipe must pass on both bases.

> **What this audit does and does not prove.** Fat values are computed from USDA SR28 per-100 g data multiplied by the gram weight of each ingredient. They are *estimates of real fat*, not lab assays and not chemical proof of zero — virtually every whole food contains a trace of natural fat. The user's limits (2026-12-03) are **at most 3 g fat per meal** and **at most 1 g per snack, dessert, side, sauce or drink**; each page is checked against its own limit using the more conservative of the cooked and dry-basis estimates. Anything you add that is not listed (sides, toppings, dippers, bigger portions) adds fat that is **not** included. A whole plate (main + side + sauce) should stay within 3 g. Brands vary: compare labels and prefer products with no added oil, butter or cream. This is not medical advice — very high cholesterol needs a clinician; the AHA advises limiting saturated fat and dietary cholesterol.
