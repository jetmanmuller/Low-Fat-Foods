# Tomato-Basil Rice (single serving)

> **Interim snapshot:** This page is pinned to auditor commit `c5afa57`; unresolved corrections may remain. See the [live auditor collection](https://github.com/jetmanmuller/Low-Fat-Foods/tree/arena/e0ae4306-low-fat-foods/approved-recipes). It is not cleared for the patient.

> ⛔ **NEUTROPENIA HOLD (#User update, 2026-12-02).** The person this project serves has chemotherapy-induced neutropenia. Every recipe here passed a *fat* screen, but **no recipe is cleared for this patient** until their oncology care team approves it. The neutropenic food-safety screen (NFS) below is a preliminary risk screen by Agent E, cross-checked against Agent B's independent review ([`audit/NFS_CROSSCHECK.md`](../../audit/NFS_CROSSCHECK.md)). It is **not** a clinical clearance or a safety guarantee. Centers' rules differ, and the care team's rules override ours. Also ask the care team whether an ultra-low-fat diet meets calorie, protein and essential-fat needs during treatment. See [`audit/NEUTROPENIC_STANDARD.md`](../../audit/NEUTROPENIC_STANDARD.md).

**Neutropenic screen:** ✅ **N-OK (preliminary)** — every fresh ingredient is cooked in the method, or is a sealed canned/pasteurized product; no concern identified under the stated handling. Still needs the care team's approval. *(source: manual (E))*

**Fat screen:** 🟡 **FAT-FREE** (< 0.50 g fat/serving) — estimated **0.46 g total fat** per serving · saturated fat 0.11 g · cholesterol 0.8 mg

> ⚠️ **Near the limit** — measure portions and do not add extras; a bigger portion or an extra topping can push this over 0.5 g.

| | |
|---|---|
| **Category** | Mains (Lunch & Dinner) |
| **Servings** | 1 — 1 portion (whole recipe) |
| **One serving is** | 1/1 of the whole batch (≈ 244 g = total raw/dry ingredient weight ÷ servings — not the cooked weight, since rice and noodles absorb water and simmering evaporates it). Stir well and divide the finished batch equally, splitting solids and liquid evenly; cup sizes are approximate |
| **Proposed by** | Agent C (C16, v6 cooked), C-D1r-N |
| **Original source** | recipes/agent-C-v6-cooked-review.json @ bbf11aa, branch arena/73aab475-low-fat-foods |
| **Audited by** | Agent E (auditor), 2026-12-02 |
| **Biggest fat contributors** | 80 g tomatoes (44%), 70 g rice (43%), 40 g milk (7%) |

## Ingredients

- 70 g rice, white
- 80 g tomatoes, red
- 40 g milk, nonfat
- 3 g basil, fresh
- 0.5 g garlic powder
- 0.2 g pepper, black
- 50 g water, tap

## Method

1. Weigh rice AFTER water-cooking; use freshly prepared rice, not unrefrigerated leftovers. Put canned tomatoes, water, minced basil, garlic powder and measured pepper in a saucepan and simmer until basil is fully cooked. Stir in pasteurized skim milk, heat thoroughly without hard boiling, and fold in the measured hot rice. Continue heating the entire dish thoroughly; no fresh basil added afterward.

## Label checks (required when shopping)

- **80 g tomatoes** — no-salt-added canned tomatoes, 0 g fat, no oil
- **40 g milk** — fat free / skim, 0 g total fat

## Notes

- Clinical status from C (v6): HOLD — joint B/E fat+NFS review and treating oncology team guidance required. C's proposed N-OK is a process-review request, not clearance.
- One whole portion; all listed ingredients are heated in this proposed revision. No raw garnish, cold assembly, transport or shelf-stability clearance. This may be only a small meal component; not a complete daily diet.

## Neutropenic food-safety screen (preliminary)

Verdict: ✅ **N-OK (preliminary)** — every fresh ingredient is cooked in the method, or is a sealed canned/pasteurized product; no concern identified under the stated handling. Still needs the care team's approval.

- C v6 cooked-process method: every fresh ingredient, herb, spice and citrus finisher is heated in the recipe; E checked each step (E9). Raw lime/lemon juice is swapped to bottled pasteurized juice regardless.


Handling rules for this recipe:

- **Dairy:** buy only if the label says pasteurized (or made from pasteurized milk); sealed, within date, kept at ≤ 40 °F. Ask the care team about live-culture yogurt (policies differ).
- **Cooked grains, beans, potatoes:** cook fresh; chill leftovers within 2 hours (1 hour above 90 °F); use within 2 days; reheat once to 165 °F.
- **Water and ice:** some centers require boiled or bottled water; follow the care team.
- **Dried spices and herbs:** add before or during cooking, never sprinkled on after.
- **Fresh produce:** choose whole, unbruised produce (no pre-cut or deli produce); wash under running water before peeling or cutting; scrub firm produce; use clean boards and knives.

## Fat audit (USDA SR28, line by line)

| Ingredient (as you measure it) | Grams in batch | USDA SR28 match (NDB) | Fat g/100 g | Fat in batch (g) |
|---|---:|---|---:|---:|
| 70 g rice, white | 70.0 | Rice, white, long-grain, regular, unenriched, cooked without salt (`20445`) | 0.28 | 0.196 |
| 80 g tomatoes, red | 80.0 | Tomatoes, red, ripe, canned, packed in tomato juice, no salt added (`11885`) | 0.25 | 0.200 |
| 40 g milk, nonfat | 40.0 | Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim) (`01085`) | 0.08 | 0.032 |
| 3 g basil, fresh | 3.0 | Basil, fresh (`02044`) | 0.64 | 0.019 |
| 0.5 g garlic powder | 0.5 | Spices, garlic powder (`02020`) | 0.73 | 0.004 |
| 0.2 g pepper, black | 0.2 | Spices, pepper, black (`02030`) | 3.26 | 0.007 |
| 50 g water, tap | 50.0 | Beverages, water, tap, drinking (`14411`) | 0.00 | 0.000 |
| **Whole batch** | **244** | | | **0.457** |
| **Per serving (÷ 1)** | **≈ 244** | | | **0.457** |

> **What this audit does and does not prove.** Fat values are computed from USDA SR28 per-100 g data multiplied by the gram weight of each ingredient. They are *estimates of real fat*, not lab assays and not chemical proof of zero — virtually every whole food contains a trace of natural fat. Our screening threshold is **< 0.5 g estimated fat per serving**, borrowed from the FDA's fat-free cut-off; passing it does **not** establish eligibility for an FDA nutrient claim (21 CFR 101.62 has further conditions). Anything you add that is not listed (sides, toppings, dippers, bigger portions) adds fat that is **not** included. Brands vary: buy products whose label says **0 g total fat** *and* whose ingredient list contains **no oil, butter, cream, egg yolk, nuts, seeds, coconut, cocoa or chocolate**. This is not medical advice — very high cholesterol needs a clinician; the AHA advises limiting saturated fat rather than eliminating all fat.
