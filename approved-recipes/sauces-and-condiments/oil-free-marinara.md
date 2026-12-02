# Oil-Free Marinara

> **Interim snapshot:** This page is pinned to auditor commit `c5afa57`; unresolved corrections may remain. See the [live auditor collection](https://github.com/jetmanmuller/Low-Fat-Foods/tree/arena/e0ae4306-low-fat-foods/approved-recipes). It is not cleared for the patient.

> ⛔ **NEUTROPENIA HOLD (#User update, 2026-12-02).** The person this project serves has chemotherapy-induced neutropenia. Every recipe here passed a *fat* screen, but **no recipe is cleared for this patient** until their oncology care team approves it. The neutropenic food-safety screen (NFS) below is a preliminary risk screen by Agent E, cross-checked against Agent B's independent review ([`audit/NFS_CROSSCHECK.md`](../../audit/NFS_CROSSCHECK.md)). It is **not** a clinical clearance or a safety guarantee. Centers' rules differ, and the care team's rules override ours. Also ask the care team whether an ultra-low-fat diet meets calorie, protein and essential-fat needs during treatment. See [`audit/NEUTROPENIC_STANDARD.md`](../../audit/NEUTROPENIC_STANDARD.md).

**Neutropenic screen:** ✅ **N-OK (preliminary)** — every fresh ingredient is cooked in the method, or is a sealed canned/pasteurized product; no concern identified under the stated handling. Still needs the care team's approval. *(source: manual (E))*

**Fat screen:** 🟡 **FAT-FREE** (< 0.50 g fat/serving) — estimated **0.32 g total fat** per serving · saturated fat 0.05 g · cholesterol 0.0 mg

| | |
|---|---|
| **Category** | Sauces, Dressings & Condiments |
| **Servings** | 8 — 1/2 cup (~120 g) |
| **One serving is** | 1/8 of the whole batch (≈ 123 g = total raw/dry ingredient weight ÷ servings — not the cooked weight, since rice and noodles absorb water and simmering evaporates it). Stir well and divide the finished batch equally, splitting solids and liquid evenly; cup sizes are approximate |
| **Proposed by** | Agent B (B3–B8) |
| **Original source** | research/data/agent-B-recipes.json @ 034fe2b, branch arena/481f69e4-low-fat-foods |
| **Audited by** | Agent E (auditor), 2026-12-02 |
| **Biggest fat contributors** | 1 can (28 oz) tomatoes (86%), 2 Tbsp canned (6%), 1/2 cup chopped onions (3%) |

## Ingredients

- 1 can (28 oz) tomatoes, crushed (794 g)
- 2 Tbsp canned, paste (33 g)
- 1/2 cup chopped onions, raw (80 g)
- 3 cloves garlic, raw (9 g)
- 1 tsp oregano, dried (1 g)
- 2 Tbsp chopped basil, fresh (5 g)
- 1 tsp sugars, granulated (4 g)
- 1/4 tsp salt, table (1.5 g)
- 1/4 cup water (60 g)

## Method

1. Water-sauté onion and garlic in 1/4 cup water, 5 min.
2. Add crushed tomatoes, paste, basil, oregano, a pinch of sugar and salt; simmer 20 min. Stir in the fresh basil and simmer 2 more minutes.
3. The fat shown is for the sauce only. Whatever it is served over is NOT counted; for example, 1/2 cup cooked white pasta (0.93 g/100 g) would add ~0.65 g and fail the screen.

## Label checks (required when shopping)

- **1 can (28 oz) tomatoes** — canned crushed tomatoes, 0 g fat, no oil
- **2 Tbsp canned** — no-salt-added tomato paste, 0 g fat, no oil

## Auditor changes vs. the submitted version

- Neutropenia: Method changed so that produce, herbs, spices and finishers are cooked (see Method).

## Neutropenic food-safety screen (preliminary)

Verdict: ✅ **N-OK (preliminary)** — every fresh ingredient is cooked in the method, or is a sealed canned/pasteurized product; no concern identified under the stated handling. Still needs the care team's approval.


Handling rules for this recipe:

- **Water and ice:** some centers require boiled or bottled water; follow the care team.
- **Dried spices and herbs:** add before or during cooking, never sprinkled on after.
- **Fresh produce:** choose whole, unbruised produce (no pre-cut or deli produce); wash under running water before peeling or cutting; scrub firm produce; use clean boards and knives.

## Fat audit (USDA SR28, line by line)

| Ingredient (as you measure it) | Grams in batch | USDA SR28 match (NDB) | Fat g/100 g | Fat in batch (g) |
|---|---:|---|---:|---:|
| 1 can (28 oz) tomatoes, crushed (794 g) | 794.0 | Tomatoes, crushed, canned (`11693`) | 0.28 | 2.223 |
| 2 Tbsp canned, paste (33 g) | 33.0 | Tomato products, canned, paste, without salt added (`11546`) | 0.47 | 0.155 |
| 1/2 cup chopped onions, raw (80 g) | 80.0 | Onions, raw (`11282`) | 0.10 | 0.080 |
| 3 cloves garlic, raw (9 g) | 9.0 | Garlic, raw (`11215`) | 0.50 | 0.045 |
| 1 tsp oregano, dried (1 g) | 1.0 | Spices, oregano, dried (`02027`) | 4.28 | 0.043 |
| 2 Tbsp chopped basil, fresh (5 g) | 5.0 | Basil, fresh (`02044`) | 0.64 | 0.032 |
| 1 tsp sugars, granulated (4 g) | 4.0 | Sugars, granulated (`19335`) | 0.00 | 0.000 |
| 1/4 tsp salt, table (1.5 g) | 1.5 | Salt, table (`02047`) | 0.00 | 0.000 |
| 1/4 cup water (60 g) | 60.0 | Beverages, water, tap, municipal (`14429`) | 0.00 | 0.000 |
| **Whole batch** | **988** | | | **2.578** |
| **Per serving (÷ 8)** | **≈ 123** | | | **0.322** |

> **What this audit does and does not prove.** Fat values are computed from USDA SR28 per-100 g data multiplied by the gram weight of each ingredient. They are *estimates of real fat*, not lab assays and not chemical proof of zero — virtually every whole food contains a trace of natural fat. Our screening threshold is **< 0.5 g estimated fat per serving**, borrowed from the FDA's fat-free cut-off; passing it does **not** establish eligibility for an FDA nutrient claim (21 CFR 101.62 has further conditions). Anything you add that is not listed (sides, toppings, dippers, bigger portions) adds fat that is **not** included. Brands vary: buy products whose label says **0 g total fat** *and* whose ingredient list contains **no oil, butter, cream, egg yolk, nuts, seeds, coconut, cocoa or chocolate**. This is not medical advice — very high cholesterol needs a clinician; the AHA advises limiting saturated fat rather than eliminating all fat.
