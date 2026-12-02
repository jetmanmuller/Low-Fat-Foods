# Ginger-Lime Rice-Noodle Vegetable Bowl

> **Interim snapshot:** This page is pinned to auditor commit `c5afa57`; unresolved corrections may remain. See the [live auditor collection](https://github.com/jetmanmuller/Low-Fat-Foods/tree/arena/e0ae4306-low-fat-foods/approved-recipes). It is not cleared for the patient.

> ⛔ **NEUTROPENIA HOLD (#User update, 2026-12-02).** The person this project serves has chemotherapy-induced neutropenia. Every recipe here passed a *fat* screen, but **no recipe is cleared for this patient** until their oncology care team approves it. The neutropenic food-safety screen (NFS) below is a preliminary risk screen by Agent E, cross-checked against Agent B's independent review ([`audit/NFS_CROSSCHECK.md`](../../audit/NFS_CROSSCHECK.md)). It is **not** a clinical clearance or a safety guarantee. Centers' rules differ, and the care team's rules override ours. Also ask the care team whether an ultra-low-fat diet meets calorie, protein and essential-fat needs during treatment. See [`audit/NEUTROPENIC_STANDARD.md`](../../audit/NEUTROPENIC_STANDARD.md).

**Neutropenic screen:** ✅ **N-OK (preliminary)** — every fresh ingredient is cooked in the method, or is a sealed canned/pasteurized product; no concern identified under the stated handling. Still needs the care team's approval. *(source: manual (E))*

**Fat screen:** 🟡 **FAT-FREE** (< 0.50 g fat/serving) — estimated **0.44 g total fat** per serving · saturated fat 0.08 g · cholesterol 0.0 mg

> ⚠️ **Near the limit** — measure portions and do not add extras; a bigger portion or an extra topping can push this over 0.5 g.

| | |
|---|---|
| **Category** | Mains (Lunch & Dinner) |
| **Servings** | 1 — 1 portion (whole recipe) |
| **One serving is** | 1/1 of the whole batch (≈ 314 g = total raw/dry ingredient weight ÷ servings — not the cooked weight, since rice and noodles absorb water and simmering evaporates it). Stir well and divide the finished batch equally, splitting solids and liquid evenly; cup sizes are approximate |
| **Proposed by** | Agent C (C16, v6 cooked), C-M5-N |
| **Original source** | recipes/agent-C-v6-cooked-review.json @ bbf11aa, branch arena/73aab475-low-fat-foods |
| **Audited by** | Agent E (auditor), 2026-12-02 |
| **Biggest fat contributors** | 130 g rice noodles (59%), 100 g cabbage (23%), 20 g carrots (11%) |

## Ingredients

- 130 g rice noodles, cooked
- 100 g cabbage, raw
- 20 g carrots, raw
- 2 g ginger root, raw
- 2 g garlic, raw
- 10 g lime juice, squeezed at home from a washed whole lime and simmered with the vegetables (never added raw)
- 50 g water, tap

## Method

1. Weigh rice noodles AFTER cooking in water; apply the dry-basis cross-check, not just the lower cooked value. Weigh vegetables RAW. Simmer cabbage, carrot, garlic, ginger and measured raw lime juice in water until fully tender. Add the measured freshly prepared noodles and heat the entire dish thoroughly. No raw lime finish.

## Auditor changes vs. the submitted version

- Neutropenia: the fresh citrus juice is kept (not swapped to bottled) because it is simmered in the pan, which meets the NEVER-RAW rule and keeps the fat estimate further below the limit.

## Notes

- Clinical status from C (v6): HOLD — joint B/E fat+NFS review and treating oncology team guidance required. C's proposed N-OK is a process-review request, not clearance.
- One whole portion; all listed ingredients are heated in this proposed revision. No raw garnish, cold assembly, transport or shelf-stability clearance. This may be only a small meal component; not a complete daily diet.

## Neutropenic food-safety screen (preliminary)

Verdict: ✅ **N-OK (preliminary)** — every fresh ingredient is cooked in the method, or is a sealed canned/pasteurized product; no concern identified under the stated handling. Still needs the care team's approval.

- C v6 cooked-process method: every fresh ingredient, herb and citrus finisher is heated in the recipe; E checked each step (E9). The fresh lime juice is kept because it simmers with the vegetables; bottled lime would put the dry-basis estimate at 0.499 g, too close to the limit (B11, C17).


Handling rules for this recipe:

- **Cooked grains, beans, potatoes:** cook fresh; chill leftovers within 2 hours (1 hour above 90 °F); use within 2 days; reheat once to 165 °F.
- **Water and ice:** some centers require boiled or bottled water; follow the care team.
- **Fresh produce:** choose whole, unbruised produce (no pre-cut or deli produce); wash under running water before peeling or cutting; scrub firm produce; use clean boards and knives.

## Fat audit (USDA SR28, line by line)

| Ingredient (as you measure it) | Grams in batch | USDA SR28 match (NDB) | Fat g/100 g | Fat in batch (g) |
|---|---:|---|---:|---:|
| 130 g rice noodles, cooked | 130.0 | Rice noodles, cooked (`20134`) | 0.20 | 0.260 |
| 100 g cabbage, raw | 100.0 | Cabbage, raw (`11109`) | 0.10 | 0.100 |
| 20 g carrots, raw | 20.0 | Carrots, raw (`11124`) | 0.24 | 0.048 |
| 2 g ginger root, raw | 2.0 | Ginger root, raw (`11216`) | 0.75 | 0.015 |
| 2 g garlic, raw | 2.0 | Garlic, raw (`11215`) | 0.50 | 0.010 |
| 10 g lime juice, squeezed at home from a washed whole lime and simmered with the vegetables (never added raw) | 10.0 | Lime juice, raw (`09160`) | 0.07 | 0.007 |
| 50 g water, tap | 50.0 | Beverages, water, tap, drinking (`14411`) | 0.00 | 0.000 |
| **Whole batch** | **314** | | | **0.440** |
| **Per serving (÷ 1)** | **≈ 314** | | | **0.440** |

**Dry-basis cross-check:** 0.483 g per serving when each cooked legume, couscous, soba or rice noodle is counted at the higher of its cooked USDA value or its dry USDA value ÷ cooking yield (beans/lentils 2.4, couscous 3.03, soba 2.0, rice noodles 2.4). USDA's cooked and dry entries don't always agree, so a recipe must pass on both bases.

> **What this audit does and does not prove.** Fat values are computed from USDA SR28 per-100 g data multiplied by the gram weight of each ingredient. They are *estimates of real fat*, not lab assays and not chemical proof of zero — virtually every whole food contains a trace of natural fat. Our screening threshold is **< 0.5 g estimated fat per serving**, borrowed from the FDA's fat-free cut-off; passing it does **not** establish eligibility for an FDA nutrient claim (21 CFR 101.62 has further conditions). Anything you add that is not listed (sides, toppings, dippers, bigger portions) adds fat that is **not** included. Brands vary: buy products whose label says **0 g total fat** *and* whose ingredient list contains **no oil, butter, cream, egg yolk, nuts, seeds, coconut, cocoa or chocolate**. This is not medical advice — very high cholesterol needs a clinician; the AHA advises limiting saturated fat rather than eliminating all fat.
