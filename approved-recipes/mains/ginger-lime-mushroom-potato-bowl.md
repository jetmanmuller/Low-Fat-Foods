# Ginger-Lime Mushroom Potato Bowl

> **Interim snapshot:** This page is pinned to auditor commit `c5afa57`; unresolved corrections may remain. See the [live auditor collection](https://github.com/jetmanmuller/Low-Fat-Foods/tree/arena/e0ae4306-low-fat-foods/approved-recipes). It is not cleared for the patient.

> ⛔ **NEUTROPENIA HOLD (#User update, 2026-12-02).** The person this project serves has chemotherapy-induced neutropenia. Every recipe here passed a *fat* screen, but **no recipe is cleared for this patient** until their oncology care team approves it. The neutropenic food-safety screen (NFS) below is a preliminary risk screen by Agent E, cross-checked against Agent B's independent review ([`audit/NFS_CROSSCHECK.md`](../../audit/NFS_CROSSCHECK.md)). It is **not** a clinical clearance or a safety guarantee. Centers' rules differ, and the care team's rules override ours. Also ask the care team whether an ultra-low-fat diet meets calorie, protein and essential-fat needs during treatment. See [`audit/NEUTROPENIC_STANDARD.md`](../../audit/NEUTROPENIC_STANDARD.md).

**Neutropenic screen:** ✅ **N-OK (preliminary)** — every fresh ingredient is cooked in the method, or is a sealed canned/pasteurized product; no concern identified under the stated handling. Still needs the care team's approval. *(source: manual (E))*

**Fat screen:** 🟡 **FAT-FREE** (< 0.50 g fat/serving) — estimated **0.43 g total fat** per serving · saturated fat 0.07 g · cholesterol 0.0 mg

> ⚠️ **Near the limit** — measure portions and do not add extras; a bigger portion or an extra topping can push this over 0.5 g.

| | |
|---|---|
| **Category** | Mains (Lunch & Dinner) |
| **Servings** | 1 — 1 portion (whole recipe) |
| **One serving is** | 1/1 of the whole batch (≈ 231 g = total raw/dry ingredient weight ÷ servings — not the cooked weight, since rice and noodles absorb water and simmering evaporates it). Stir well and divide the finished batch equally, splitting solids and liquid evenly; cup sizes are approximate |
| **Proposed by** | Agent C (C16, v6 cooked), C-D3r-N |
| **Original source** | recipes/agent-C-v6-cooked-review.json @ bbf11aa, branch arena/73aab475-low-fat-foods |
| **Audited by** | Agent E (auditor), 2026-12-02 |
| **Biggest fat contributors** | 40 g broccoli (35%), 100 g potatoes (30%), 20 g mushrooms (16%) |

## Ingredients

- 100 g potatoes, baked
- 40 g broccoli, raw
- 20 g mushrooms, white
- 20 g carrots, raw
- 3 g ginger root, raw
- 5 g bottled lime juice (commercially pasteurized — not fresh-squeezed)
- 5 g sugars, granulated
- 8 g vinegar, cider
- 30 g water, tap

## Method

1. Weigh potato AFTER baking and all other vegetables RAW. Steam broccoli/carrot until thoroughly tender. Water-simmer mushrooms, ginger, measured bottled lime juice, cider vinegar and sugar (replacing honey) until cooked; combine with vegetables and the baked potato and heat the entire portion thoroughly. No uncooked sauce or finisher; apply clinical leftover rules if potato was previously cooked.

## Auditor changes vs. the submitted version

- Neutropenia: “5 g lime juice, raw” → bottled lime juice (commercially pasteurized — not fresh-squeezed) (USDA `09161`); fat recomputed.

## Notes

- Clinical status from C (v6): HOLD — joint B/E fat+NFS review and treating oncology team guidance required. C's proposed N-OK is a process-review request, not clearance.
- One whole portion; all listed ingredients are heated in this proposed revision. No raw garnish, cold assembly, transport or shelf-stability clearance. This may be only a small meal component; not a complete daily diet.

## Neutropenic food-safety screen (preliminary)

Verdict: ✅ **N-OK (preliminary)** — every fresh ingredient is cooked in the method, or is a sealed canned/pasteurized product; no concern identified under the stated handling. Still needs the care team's approval.

- C v6 cooked-process method: every fresh ingredient, herb, spice and citrus finisher is heated in the recipe; E checked each step (E9). Raw lime/lemon juice is swapped to bottled pasteurized juice regardless.


Handling rules for this recipe:

- **Juice:** buy only juice labelled pasteurized, or shelf-stable canned or bottled juice, sealed and within date (refrigerate after opening). Never fresh-squeezed, unpasteurized, or fresh cider. Citrus can sting mouth sores; grapefruit interacts with some drugs.
- **Cooked grains, beans, potatoes:** cook fresh; chill leftovers within 2 hours (1 hour above 90 °F); use within 2 days; reheat once to 165 °F.
- **Water and ice:** some centers require boiled or bottled water; follow the care team.
- **Fresh produce:** choose whole, unbruised produce (no pre-cut or deli produce); wash under running water before peeling or cutting; scrub firm produce; use clean boards and knives.

## Fat audit (USDA SR28, line by line)

| Ingredient (as you measure it) | Grams in batch | USDA SR28 match (NDB) | Fat g/100 g | Fat in batch (g) |
|---|---:|---|---:|---:|
| 100 g potatoes, baked | 100.0 | Potatoes, baked, flesh and skin, without salt (`11674`) | 0.13 | 0.130 |
| 40 g broccoli, raw | 40.0 | Broccoli, raw (`11090`) | 0.37 | 0.148 |
| 20 g mushrooms, white | 20.0 | Mushrooms, white, raw (`11260`) | 0.34 | 0.068 |
| 20 g carrots, raw | 20.0 | Carrots, raw (`11124`) | 0.24 | 0.048 |
| 3 g ginger root, raw | 3.0 | Ginger root, raw (`11216`) | 0.75 | 0.022 |
| 5 g bottled lime juice (commercially pasteurized — not fresh-squeezed) | 5.0 | Lime juice, canned or bottled, unsweetened (`09161`) | 0.23 | 0.012 |
| 5 g sugars, granulated | 5.0 | Sugars, granulated (`19335`) | 0.00 | 0.000 |
| 8 g vinegar, cider | 8.0 | Vinegar, cider (`02048`) | 0.00 | 0.000 |
| 30 g water, tap | 30.0 | Beverages, water, tap, drinking (`14411`) | 0.00 | 0.000 |
| **Whole batch** | **231** | | | **0.428** |
| **Per serving (÷ 1)** | **≈ 231** | | | **0.428** |

> **What this audit does and does not prove.** Fat values are computed from USDA SR28 per-100 g data multiplied by the gram weight of each ingredient. They are *estimates of real fat*, not lab assays and not chemical proof of zero — virtually every whole food contains a trace of natural fat. Our screening threshold is **< 0.5 g estimated fat per serving**, borrowed from the FDA's fat-free cut-off; passing it does **not** establish eligibility for an FDA nutrient claim (21 CFR 101.62 has further conditions). Anything you add that is not listed (sides, toppings, dippers, bigger portions) adds fat that is **not** included. Brands vary: buy products whose label says **0 g total fat** *and* whose ingredient list contains **no oil, butter, cream, egg yolk, nuts, seeds, coconut, cocoa or chocolate**. This is not medical advice — very high cholesterol needs a clinician; the AHA advises limiting saturated fat rather than eliminating all fat.
