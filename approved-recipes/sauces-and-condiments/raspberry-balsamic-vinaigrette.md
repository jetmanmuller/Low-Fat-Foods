# Raspberry-Balsamic Oil-Free Vinaigrette

> **Interim snapshot:** This page is pinned to auditor commit `c5afa57`; unresolved corrections may remain. See the [live auditor collection](https://github.com/jetmanmuller/Low-Fat-Foods/tree/arena/e0ae4306-low-fat-foods/approved-recipes). It is not cleared for the patient.

> ⛔ **NEUTROPENIA HOLD (#User update, 2026-12-02).** The person this project serves has chemotherapy-induced neutropenia. Every recipe here passed a *fat* screen, but **no recipe is cleared for this patient** until their oncology care team approves it. The neutropenic food-safety screen (NFS) below is a preliminary risk screen by Agent E, cross-checked against Agent B's independent review ([`audit/NFS_CROSSCHECK.md`](../../audit/NFS_CROSSCHECK.md)). It is **not** a clinical clearance or a safety guarantee. Centers' rules differ, and the care team's rules override ours. Also ask the care team whether an ultra-low-fat diet meets calorie, protein and essential-fat needs during treatment. See [`audit/NEUTROPENIC_STANDARD.md`](../../audit/NEUTROPENIC_STANDARD.md).

**Neutropenic screen:** ✅ **N-OK (preliminary)** — every fresh ingredient is cooked in the method, or is a sealed canned/pasteurized product; no concern identified under the stated handling. Still needs the care team's approval. *(source: manual (E))*

**Fat screen:** 🟢 **TRACE** (< 0.10 g fat/serving) — estimated **0.07 g total fat** per serving · saturated fat 0.00 g · cholesterol not listed in USDA for every ingredient

| | |
|---|---|
| **Category** | Sauces, Dressings & Condiments |
| **Servings** | 8 — 2 Tbsp (~30 g) |
| **One serving is** | 1/8 of the whole batch (≈ 31 g = total raw/dry ingredient weight ÷ servings — not the cooked weight, since rice and noodles absorb water and simmering evaporates it). Stir well and divide the finished batch equally, splitting solids and liquid evenly; cup sizes are approximate |
| **Proposed by** | Agent B (B3–B8) |
| **Original source** | research/data/agent-B-recipes.json @ 034fe2b, branch arena/481f69e4-low-fat-foods |
| **Audited by** | Agent E (auditor), 2026-12-02 |
| **Biggest fat contributors** | 1/2 cup raspberries (72%), 1/2 tsp mustard (15%), 1/4 cup pasteurized carton orange juice (not fresh-squeezed) (62 g) (13%) |

## Ingredients

- 1/2 cup raspberries, raw (62 g)
- 1/4 cup pasteurized carton orange juice (not fresh-squeezed) (62 g)
- 1 Tbsp honey (21 g)
- 1/2 Tbsp cornstarch (4 g)
- 1/4 cup water (60 g)
- 2 Tbsp vinegar, balsamic (32 g)
- 1/2 tsp mustard, prepared (2.5 g)
- 1/8 tsp salt, table (0.75 g)

## Method

1. Simmer raspberries, orange juice and honey 3 min; mash and strain out seeds (removes most of the berry-seed fat).
2. Whisk the cornstarch into the cold water, add to the pan and boil 30 s until it thickens slightly. This replaces the body that oil normally gives.
3. Whisk in the balsamic, mustard and salt and boil 30 s more, then cool.
4. Fat shown includes the seeds, so it is a worst case; straining lowers it further.

## Label checks (required when shopping)

- **1/2 tsp mustard** — prepared yellow mustard (mustard seed is fatty — measure it)

## Auditor changes vs. the submitted version

- Neutropenia: “1/4 cup orange juice, raw (62 g)” → pasteurized carton orange juice (not fresh-squeezed) (USDA `09209`); fat recomputed.
- Neutropenia: Method changed so that produce, herbs, spices and finishers are cooked (see Method).

## Neutropenic food-safety screen (preliminary)

Verdict: ✅ **N-OK (preliminary)** — every fresh ingredient is cooked in the method, or is a sealed canned/pasteurized product; no concern identified under the stated handling. Still needs the care team's approval.


Handling rules for this recipe:

- **Honey:** commercially pasteurized honey only (check the label). Raw or unpasteurized honey is out.
- **Juice:** buy only juice labelled pasteurized, or shelf-stable canned or bottled juice, sealed and within date (refrigerate after opening). Never fresh-squeezed, unpasteurized, or fresh cider. Citrus can sting mouth sores; grapefruit interacts with some drugs.
- **Water and ice:** some centers require boiled or bottled water; follow the care team.
- **Fresh produce:** choose whole, unbruised produce (no pre-cut or deli produce); wash under running water before peeling or cutting; scrub firm produce; use clean boards and knives.

## Fat audit (USDA SR28, line by line)

| Ingredient (as you measure it) | Grams in batch | USDA SR28 match (NDB) | Fat g/100 g | Fat in batch (g) |
|---|---:|---|---:|---:|
| 1/2 cup raspberries, raw (62 g) | 62.0 | Raspberries, raw (`09302`) | 0.65 | 0.403 |
| 1/4 cup pasteurized carton orange juice (not fresh-squeezed) (62 g) | 62.0 | Orange juice, chilled, includes from concentrate (`09209`) | 0.12 | 0.074 |
| 1 Tbsp honey (21 g) | 21.0 | Honey (`19296`) | 0.00 | 0.000 |
| 1/2 Tbsp cornstarch (4 g) | 4.0 | Cornstarch (`20027`) | 0.05 | 0.002 |
| 1/4 cup water (60 g) | 60.0 | Beverages, water, tap, municipal (`14429`) | 0.00 | 0.000 |
| 2 Tbsp vinegar, balsamic (32 g) | 32.0 | Vinegar, balsamic (`02069`) | 0.00 | 0.000 |
| 1/2 tsp mustard, prepared (2.5 g) | 2.5 | Mustard, prepared, yellow (`02046`) | 3.34 | 0.083 |
| 1/8 tsp salt, table (0.75 g) | 0.8 | Salt, table (`02047`) | 0.00 | 0.000 |
| **Whole batch** | **244** | | | **0.563** |
| **Per serving (÷ 8)** | **≈ 31** | | | **0.070** |

> **What this audit does and does not prove.** Fat values are computed from USDA SR28 per-100 g data multiplied by the gram weight of each ingredient. They are *estimates of real fat*, not lab assays and not chemical proof of zero — virtually every whole food contains a trace of natural fat. Our screening threshold is **< 0.5 g estimated fat per serving**, borrowed from the FDA's fat-free cut-off; passing it does **not** establish eligibility for an FDA nutrient claim (21 CFR 101.62 has further conditions). Anything you add that is not listed (sides, toppings, dippers, bigger portions) adds fat that is **not** included. Brands vary: buy products whose label says **0 g total fat** *and* whose ingredient list contains **no oil, butter, cream, egg yolk, nuts, seeds, coconut, cocoa or chocolate**. This is not medical advice — very high cholesterol needs a clinician; the AHA advises limiting saturated fat rather than eliminating all fat.
