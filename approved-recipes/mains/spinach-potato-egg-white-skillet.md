# Spinach-Tomato Egg-White Skillet

> **Interim snapshot:** This page is pinned to auditor commit `c5afa57`; unresolved corrections may remain. See the [live auditor collection](https://github.com/jetmanmuller/Low-Fat-Foods/tree/arena/e0ae4306-low-fat-foods/approved-recipes). It is not cleared for the patient.

> ⛔ **NEUTROPENIA HOLD (#User update, 2026-12-02).** The person this project serves has chemotherapy-induced neutropenia. Every recipe here passed a *fat* screen, but **no recipe is cleared for this patient** until their oncology care team approves it. The neutropenic food-safety screen (NFS) below is a preliminary risk screen by Agent E, cross-checked against Agent B's independent review ([`audit/NFS_CROSSCHECK.md`](../../audit/NFS_CROSSCHECK.md)). It is **not** a clinical clearance or a safety guarantee. Centers' rules differ, and the care team's rules override ours. Also ask the care team whether an ultra-low-fat diet meets calorie, protein and essential-fat needs during treatment. See [`audit/NEUTROPENIC_STANDARD.md`](../../audit/NEUTROPENIC_STANDARD.md).

**Neutropenic screen:** ✅ **N-OK (preliminary)** — every fresh ingredient is cooked in the method, or is a sealed canned/pasteurized product; no concern identified under the stated handling. Still needs the care team's approval. *(source: manual (E))*

**Fat screen:** 🟡 **FAT-FREE** (< 0.50 g fat/serving) — estimated **0.43 g total fat** per serving · saturated fat 0.06 g · cholesterol 0.0 mg

> ⚠️ **Near the limit** — measure portions and do not add extras; a bigger portion or an extra topping can push this over 0.5 g.

| | |
|---|---|
| **Category** | Mains (Lunch & Dinner) |
| **Servings** | 1 — 1 portion (whole recipe) |
| **One serving is** | 1/1 of the whole batch (≈ 275 g = total raw/dry ingredient weight ÷ servings — not the cooked weight, since rice and noodles absorb water and simmering evaporates it). Stir well and divide the finished batch equally, splitting solids and liquid evenly; cup sizes are approximate |
| **Proposed by** | Agent C (C16, v6 cooked), C-D4r-N |
| **Original source** | recipes/agent-C-v6-cooked-review.json @ bbf11aa, branch arena/73aab475-low-fat-foods |
| **Audited by** | Agent E (auditor), 2026-12-02 |
| **Biggest fat contributors** | 80 g egg (32%), 30 g spinach (27%), 50 g tomatoes (23%) |

## Ingredients

- 80 g egg, white
- 30 g spinach, raw
- 50 g tomatoes, red
- 60 g potatoes, flesh and skin
- 10 g onions, raw
- 5 g bottled lemon juice (commercially pasteurized, from concentrate — not fresh-squeezed)
- 0.3 g pepper, black
- 40 g water, tap

## Method

1. Weigh all vegetables including potato RAW. Dice potato and onion small and simmer covered in water until fully tender. Add tomato, spinach, measured bottled lemon juice and pepper; cook all vegetables and finishers thoroughly. Add pasteurized whites and stir until all egg reaches at least 160°F (71°C). No lemon or pepper afterward.

## Label checks (required when shopping)

- **80 g egg** — 100% egg whites — never whole eggs or yolk

## Auditor changes vs. the submitted version

- Neutropenia: “5 g lemon juice, raw” → bottled lemon juice (commercially pasteurized, from concentrate — not fresh-squeezed) (USDA `09153`); fat recomputed.

## Notes

- Clinical status from C (v6): HOLD — joint B/E fat+NFS review and treating oncology team guidance required. C's proposed N-OK is a process-review request, not clearance.
- One whole portion; all listed ingredients are heated in this proposed revision. No raw garnish, cold assembly, transport or shelf-stability clearance. This may be only a small meal component; not a complete daily diet.

## Neutropenic food-safety screen (preliminary)

Verdict: ✅ **N-OK (preliminary)** — every fresh ingredient is cooked in the method, or is a sealed canned/pasteurized product; no concern identified under the stated handling. Still needs the care team's approval.

- C v6 cooked-process method: every fresh ingredient, herb, spice and citrus finisher is heated in the recipe; E checked each step (E9). Raw lime/lemon juice is swapped to bottled pasteurized juice regardless.


Handling rules for this recipe:

- **Egg whites:** use whites labelled pasteurized (carton or pasteurized shell eggs) and cook until firm and 160 °F (71 °C), checked with a food thermometer where the food is thick enough. No raw batter or meringue tasting.
- **Juice:** buy only juice labelled pasteurized, or shelf-stable canned or bottled juice, sealed and within date (refrigerate after opening). Never fresh-squeezed, unpasteurized, or fresh cider. Citrus can sting mouth sores; grapefruit interacts with some drugs.
- **Water and ice:** some centers require boiled or bottled water; follow the care team.
- **Dried spices and herbs:** add before or during cooking, never sprinkled on after.
- **Fresh produce:** choose whole, unbruised produce (no pre-cut or deli produce); wash under running water before peeling or cutting; scrub firm produce; use clean boards and knives.

## Fat audit (USDA SR28, line by line)

| Ingredient (as you measure it) | Grams in batch | USDA SR28 match (NDB) | Fat g/100 g | Fat in batch (g) |
|---|---:|---|---:|---:|
| 80 g egg, white | 80.0 | Egg, white, raw, fresh (`01124`) | 0.17 | 0.136 |
| 30 g spinach, raw | 30.0 | Spinach, raw (`11457`) | 0.39 | 0.117 |
| 50 g tomatoes, red | 50.0 | Tomatoes, red, ripe, raw, year round average (`11529`) | 0.20 | 0.100 |
| 60 g potatoes, flesh and skin | 60.0 | Potatoes, flesh and skin, raw (`11352`) | 0.09 | 0.054 |
| 10 g onions, raw | 10.0 | Onions, raw (`11282`) | 0.10 | 0.010 |
| 5 g bottled lemon juice (commercially pasteurized, from concentrate — not fresh-squeezed) | 5.0 | Lemon juice from concentrate, canned or bottled (`09153`) | 0.07 | 0.004 |
| 0.3 g pepper, black | 0.3 | Spices, pepper, black (`02030`) | 3.26 | 0.010 |
| 40 g water, tap | 40.0 | Beverages, water, tap, drinking (`14411`) | 0.00 | 0.000 |
| **Whole batch** | **275** | | | **0.430** |
| **Per serving (÷ 1)** | **≈ 275** | | | **0.430** |

> **What this audit does and does not prove.** Fat values are computed from USDA SR28 per-100 g data multiplied by the gram weight of each ingredient. They are *estimates of real fat*, not lab assays and not chemical proof of zero — virtually every whole food contains a trace of natural fat. Our screening threshold is **< 0.5 g estimated fat per serving**, borrowed from the FDA's fat-free cut-off; passing it does **not** establish eligibility for an FDA nutrient claim (21 CFR 101.62 has further conditions). Anything you add that is not listed (sides, toppings, dippers, bigger portions) adds fat that is **not** included. Brands vary: buy products whose label says **0 g total fat** *and* whose ingredient list contains **no oil, butter, cream, egg yolk, nuts, seeds, coconut, cocoa or chocolate**. This is not medical advice — very high cholesterol needs a clinician; the AHA advises limiting saturated fat rather than eliminating all fat.
