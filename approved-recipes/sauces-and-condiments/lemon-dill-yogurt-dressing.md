# Creamy Lemon-Dill Yogurt Dressing

> **Interim snapshot:** This page is pinned to auditor commit `c5afa57`; unresolved corrections may remain. See the [live auditor collection](https://github.com/jetmanmuller/Low-Fat-Foods/tree/arena/e0ae4306-low-fat-foods/approved-recipes). It is not cleared for the patient.

> ⛔ **NEUTROPENIA HOLD (#User update, 2026-12-02).** The person this project serves has chemotherapy-induced neutropenia. Every recipe here passed a *fat* screen, but **no recipe is cleared for this patient** until their oncology care team approves it. The neutropenic food-safety screen (NFS) below is a preliminary risk screen by Agent E, cross-checked against Agent B's independent review ([`audit/NFS_CROSSCHECK.md`](../../audit/NFS_CROSSCHECK.md)). It is **not** a clinical clearance or a safety guarantee. Centers' rules differ, and the care team's rules override ours. Also ask the care team whether an ultra-low-fat diet meets calorie, protein and essential-fat needs during treatment. See [`audit/NEUTROPENIC_STANDARD.md`](../../audit/NEUTROPENIC_STANDARD.md).

**Neutropenic screen:** ✅ **N-OK (preliminary)** — every fresh ingredient is cooked in the method, or is a sealed canned/pasteurized product; no concern identified under the stated handling. Still needs the care team's approval. *(source: manual (E))*

**Fat screen:** 🟢 **TRACE** (< 0.10 g fat/serving) — estimated **0.06 g total fat** per serving · saturated fat 0.04 g · cholesterol 0.6 mg

| | |
|---|---|
| **Category** | Sauces, Dressings & Condiments |
| **Servings** | 8 — 2 Tbsp (~33 g) |
| **One serving is** | 1/8 of the whole batch (≈ 40 g = total raw/dry ingredient weight ÷ servings — not the cooked weight, since rice and noodles absorb water and simmering evaporates it). Stir well and divide the finished batch equally, splitting solids and liquid evenly; cup sizes are approximate |
| **Proposed by** | Agent B (B3–B8) |
| **Original source** | research/data/agent-B-recipes.json @ 034fe2b, branch arena/481f69e4-low-fat-foods |
| **Audited by** | Agent E (auditor), 2026-12-02 |
| **Biggest fat contributors** | 1 cup plain skim yogurt (227 g) (80%), 2 Tbsp chopped fresh dill (4 g) (9%), 2 Tbsp milk (5%) |

## Ingredients

- 1 cup plain skim yogurt (227 g)
- 2 Tbsp milk, nonfat (30 g)
- 2 Tbsp bottled lemon juice (commercially pasteurized, from concentrate — not fresh-squeezed) (30 g)
- 1/2 tsp garlic powder (1.6 g)
- 2 Tbsp chopped fresh dill (4 g)
- 2 Tbsp (30 g) water

## Method

1. Simmer the dill, garlic powder and lemon juice with the 30 g (2 Tbsp) water in a small pan for 1 minute; cool in the fridge. Whisk it into the remaining ingredients; thin with more skim milk as needed. Keep refrigerated and use within 2 days.

## Label checks (required when shopping)

- **1 cup plain skim yogurt (227 g)** — plain nonfat (skim) yogurt, 0 g fat; ingredients only cultured nonfat milk (+ pectin/cultures)
- **2 Tbsp milk** — fat free / skim, 0 g total fat

## Auditor changes vs. the submitted version

- Neutropenia: “2 Tbsp lemon juice, raw (30 g)” → bottled lemon juice (commercially pasteurized, from concentrate — not fresh-squeezed) (USDA `09153`); fat recomputed.
- Neutropenia: added “2 Tbsp (30 g) water” (USDA `14411`), used in the cooking step.
- Neutropenia: Method changed so that produce, herbs, spices and finishers are cooked (see Method).

## Neutropenic food-safety screen (preliminary)

Verdict: ✅ **N-OK (preliminary)** — every fresh ingredient is cooked in the method, or is a sealed canned/pasteurized product; no concern identified under the stated handling. Still needs the care team's approval.


Handling rules for this recipe:

- **Dairy:** buy only if the label says pasteurized (or made from pasteurized milk); sealed, within date, kept at ≤ 40 °F. Ask the care team about live-culture yogurt (policies differ).
- **Juice:** buy only juice labelled pasteurized, or shelf-stable canned or bottled juice, sealed and within date (refrigerate after opening). Never fresh-squeezed, unpasteurized, or fresh cider. Citrus can sting mouth sores; grapefruit interacts with some drugs.
- **Water and ice:** some centers require boiled or bottled water; follow the care team.
- **Dried spices and herbs:** add before or during cooking, never sprinkled on after.
- **Fresh produce:** choose whole, unbruised produce (no pre-cut or deli produce); wash under running water before peeling or cutting; scrub firm produce; use clean boards and knives.

## Fat audit (USDA SR28, line by line)

| Ingredient (as you measure it) | Grams in batch | USDA SR28 match (NDB) | Fat g/100 g | Fat in batch (g) |
|---|---:|---|---:|---:|
| 1 cup plain skim yogurt (227 g) | 227.0 | Yogurt, plain, skim milk, 13 grams protein per 8 ounce (`01118`) | 0.18 | 0.409 |
| 2 Tbsp milk, nonfat (30 g) | 30.0 | Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim) (`01085`) | 0.08 | 0.024 |
| 2 Tbsp bottled lemon juice (commercially pasteurized, from concentrate — not fresh-squeezed) (30 g) | 30.0 | Lemon juice from concentrate, canned or bottled (`09153`) | 0.07 | 0.021 |
| 1/2 tsp garlic powder (1.6 g) | 1.6 | Spices, garlic powder (`02020`) | 0.73 | 0.012 |
| 2 Tbsp chopped fresh dill (4 g) | 4.0 | Dill weed, fresh (`02045`) | 1.12 | 0.045 |
| 2 Tbsp (30 g) water | 30.0 | Beverages, water, tap, drinking (`14411`) | 0.00 | 0.000 |
| **Whole batch** | **323** | | | **0.510** |
| **Per serving (÷ 8)** | **≈ 40** | | | **0.064** |

> **What this audit does and does not prove.** Fat values are computed from USDA SR28 per-100 g data multiplied by the gram weight of each ingredient. They are *estimates of real fat*, not lab assays and not chemical proof of zero — virtually every whole food contains a trace of natural fat. Our screening threshold is **< 0.5 g estimated fat per serving**, borrowed from the FDA's fat-free cut-off; passing it does **not** establish eligibility for an FDA nutrient claim (21 CFR 101.62 has further conditions). Anything you add that is not listed (sides, toppings, dippers, bigger portions) adds fat that is **not** included. Brands vary: buy products whose label says **0 g total fat** *and* whose ingredient list contains **no oil, butter, cream, egg yolk, nuts, seeds, coconut, cocoa or chocolate**. This is not medical advice — very high cholesterol needs a clinician; the AHA advises limiting saturated fat rather than eliminating all fat.
