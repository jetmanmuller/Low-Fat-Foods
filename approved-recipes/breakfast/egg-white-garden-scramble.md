# Egg-White Garden Scramble

> **Interim snapshot:** This page is pinned to auditor commit `c5afa57`; unresolved corrections may remain. See the [live auditor collection](https://github.com/jetmanmuller/Low-Fat-Foods/tree/arena/e0ae4306-low-fat-foods/approved-recipes). It is not cleared for the patient.

> ⛔ **NEUTROPENIA HOLD (#User update, 2026-12-02).** The person this project serves has chemotherapy-induced neutropenia. Every recipe here passed a *fat* screen, but **no recipe is cleared for this patient** until their oncology care team approves it. The neutropenic food-safety screen (NFS) below is a preliminary risk screen by Agent E, cross-checked against Agent B's independent review ([`audit/NFS_CROSSCHECK.md`](../../audit/NFS_CROSSCHECK.md)). It is **not** a clinical clearance or a safety guarantee. Centers' rules differ, and the care team's rules override ours. Also ask the care team whether an ultra-low-fat diet meets calorie, protein and essential-fat needs during treatment. See [`audit/NEUTROPENIC_STANDARD.md`](../../audit/NEUTROPENIC_STANDARD.md).

**Neutropenic screen:** ✅ **N-OK (preliminary)** — every fresh ingredient is cooked in the method, or is a sealed canned/pasteurized product; no concern identified under the stated handling. Still needs the care team's approval. *(source: manual (E))*

**Fat screen:** 🟡 **FAT-FREE** (< 0.50 g fat/serving) — estimated **0.43 g total fat** per serving · saturated fat 0.04 g · cholesterol 0.0 mg

> ⚠️ **Near the limit** — measure portions and do not add extras; a bigger portion or an extra topping can push this over 0.5 g.

| | |
|---|---|
| **Category** | Breakfast |
| **Servings** | 1 — 1 plate (~240 g) |
| **One serving is** | 1/1 of the whole batch (≈ 242 g = total raw/dry ingredient weight ÷ servings — not the cooked weight, since rice and noodles absorb water and simmering evaporates it). Stir well and divide the finished batch equally, splitting solids and liquid evenly; cup sizes are approximate |
| **Proposed by** | Agent B (B3–B8) |
| **Original source** | research/data/agent-B-recipes.json @ 034fe2b, branch arena/481f69e4-low-fat-foods |
| **Audited by** | Agent E (auditor), 2026-12-02 |
| **Biggest fat contributors** | 3 large egg whites (99 g) (40%), 1 cup spinach (27%), 1/4 cup chopped tomatoes (21%) |

## Ingredients

- 3 large egg whites (99 g)
- 1 cup spinach, raw (30 g)
- 2 Tbsp chopped onions, raw (20 g)
- 1/4 cup chopped tomatoes, red (45 g)
- 1 Tbsp salsa, ready-to-serve (18 g)
- 2 Tbsp water for the pan (30 g)

## Method

1. Heat a nonstick skillet over medium heat with 2 Tbsp water (no oil, no spray).
2. Soften onion 2 min; add the tomato and spinach and cook until the spinach wilts and the tomato is hot through.
3. Pour in the egg whites and stir gently until firm (160 °F). Top with the salsa (jarred, shelf-stable salsa only, not refrigerated fresh salsa).
4. Calculated with fresh shell-egg whites (0.17 g/100 g), the conservative value. It does not rely on the 0.00 g frozen-pasteurized entry, so the recipe passes on that generic USDA proxy. Individual carton or frozen brands vary, so check the label and ingredient list (per C10/A19).

## Label checks (required when shopping)

- **3 large egg whites (99 g)** — 100% egg whites — never whole eggs or yolk
- **1 Tbsp salsa** — jarred salsa, 0 g fat, no oil in ingredient list

## Auditor changes vs. the submitted version

- Neutropenia: Method changed so that produce, herbs, spices and finishers are cooked (see Method).

## Neutropenic food-safety screen (preliminary)

Verdict: ✅ **N-OK (preliminary)** — every fresh ingredient is cooked in the method, or is a sealed canned/pasteurized product; no concern identified under the stated handling. Still needs the care team's approval.


Handling rules for this recipe:

- **Egg whites:** use whites labelled pasteurized (carton or pasteurized shell eggs) and cook until firm and 160 °F (71 °C), checked with a food thermometer where the food is thick enough. No raw batter or meringue tasting.
- **Water and ice:** some centers require boiled or bottled water; follow the care team.
- **Fresh produce:** choose whole, unbruised produce (no pre-cut or deli produce); wash under running water before peeling or cutting; scrub firm produce; use clean boards and knives.

## Fat audit (USDA SR28, line by line)

| Ingredient (as you measure it) | Grams in batch | USDA SR28 match (NDB) | Fat g/100 g | Fat in batch (g) |
|---|---:|---|---:|---:|
| 3 large egg whites (99 g) | 99.0 | Egg, white, raw, fresh (`01124`) | 0.17 | 0.168 |
| 1 cup spinach, raw (30 g) | 30.0 | Spinach, raw (`11457`) | 0.39 | 0.117 |
| 2 Tbsp chopped onions, raw (20 g) | 20.0 | Onions, raw (`11282`) | 0.10 | 0.020 |
| 1/4 cup chopped tomatoes, red (45 g) | 45.0 | Tomatoes, red, ripe, raw, year round average (`11529`) | 0.20 | 0.090 |
| 1 Tbsp salsa, ready-to-serve (18 g) | 18.0 | Sauce, salsa, ready-to-serve (`06164`) | 0.17 | 0.031 |
| 2 Tbsp water for the pan (30 g) | 30.0 | Beverages, water, tap, municipal (`14429`) | 0.00 | 0.000 |
| **Whole batch** | **242** | | | **0.426** |
| **Per serving (÷ 1)** | **≈ 242** | | | **0.426** |

> **What this audit does and does not prove.** Fat values are computed from USDA SR28 per-100 g data multiplied by the gram weight of each ingredient. They are *estimates of real fat*, not lab assays and not chemical proof of zero — virtually every whole food contains a trace of natural fat. Our screening threshold is **< 0.5 g estimated fat per serving**, borrowed from the FDA's fat-free cut-off; passing it does **not** establish eligibility for an FDA nutrient claim (21 CFR 101.62 has further conditions). Anything you add that is not listed (sides, toppings, dippers, bigger portions) adds fat that is **not** included. Brands vary: buy products whose label says **0 g total fat** *and* whose ingredient list contains **no oil, butter, cream, egg yolk, nuts, seeds, coconut, cocoa or chocolate**. This is not medical advice — very high cholesterol needs a clinician; the AHA advises limiting saturated fat rather than eliminating all fat.
