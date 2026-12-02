# Sparkling Cranberry-Lime Spritzer

> **Interim snapshot:** This page is pinned to auditor commit `c5afa57`; unresolved corrections may remain. See the [live auditor collection](https://github.com/jetmanmuller/Low-Fat-Foods/tree/arena/e0ae4306-low-fat-foods/approved-recipes). It is not cleared for the patient.

> ⛔ **NEUTROPENIA HOLD (#User update, 2026-12-02).** The person this project serves has chemotherapy-induced neutropenia. Every recipe here passed a *fat* screen, but **no recipe is cleared for this patient** until their oncology care team approves it. The neutropenic food-safety screen (NFS) below is a preliminary risk screen by Agent E, cross-checked against Agent B's independent review ([`audit/NFS_CROSSCHECK.md`](../../audit/NFS_CROSSCHECK.md)). It is **not** a clinical clearance or a safety guarantee. Centers' rules differ, and the care team's rules override ours. Also ask the care team whether an ultra-low-fat diet meets calorie, protein and essential-fat needs during treatment. See [`audit/NEUTROPENIC_STANDARD.md`](../../audit/NEUTROPENIC_STANDARD.md).

**Neutropenic screen:** ✅ **N-OK (preliminary)** — every fresh ingredient is cooked in the method, or is a sealed canned/pasteurized product; no concern identified under the stated handling. Still needs the care team's approval. *(source: manual (E))*

**Fat screen:** 🟢 **TRACE** (< 0.10 g fat/serving) — estimated **0.09 g total fat** per serving · saturated fat 0.01 g · cholesterol 0.0 mg

| | |
|---|---|
| **Category** | Drinks |
| **Servings** | 4 — ~1 cup (1/4 of batch) |
| **One serving is** | 1/4 of the whole batch (≈ 244 g = total raw/dry ingredient weight ÷ servings — not the cooked weight, since rice and noodles absorb water and simmering evaporates it). Stir well and divide the finished batch equally, splitting solids and liquid evenly; cup sizes are approximate |
| **Proposed by** | Agent B (B3–B8) |
| **Original source** | research/data/agent-B-recipes.json @ 034fe2b, branch arena/481f69e4-low-fat-foods |
| **Audited by** | Agent E (auditor), 2026-12-02 |
| **Biggest fat contributors** | 1 cup cranberry juice (91%), 1 Tbsp bottled lime juice (commercially pasteurized — not fresh-squeezed) (15 g) (9%) |

## Ingredients

- 1 cup cranberry juice, unsweetened (253 g)
- 1 Tbsp bottled lime juice (commercially pasteurized — not fresh-squeezed) (15 g)
- 3 cups sparkling water (710 g)

## Method

1. Combine the unsweetened cranberry juice and lime, then top with the sparkling water.

## Label checks (required when shopping)

- **1 cup cranberry juice** — 100% unsweetened cranberry juice, 0 g fat

## Auditor changes vs. the submitted version

- Neutropenia: “1 Tbsp lime juice, raw (15 g)” → bottled lime juice (commercially pasteurized — not fresh-squeezed) (USDA `09161`); fat recomputed.

## Neutropenic food-safety screen (preliminary)

Verdict: ✅ **N-OK (preliminary)** — every fresh ingredient is cooked in the method, or is a sealed canned/pasteurized product; no concern identified under the stated handling. Still needs the care team's approval.

- Made only from sealed pasteurized/canned ingredients; use clean equipment and molds, and ice made from water your care team approves (some centers require boiled or bottled water).


Handling rules for this recipe:

- **Juice:** buy only juice labelled pasteurized, or shelf-stable canned or bottled juice, sealed and within date (refrigerate after opening). Never fresh-squeezed, unpasteurized, or fresh cider. Citrus can sting mouth sores; grapefruit interacts with some drugs.

## Fat audit (USDA SR28, line by line)

| Ingredient (as you measure it) | Grams in batch | USDA SR28 match (NDB) | Fat g/100 g | Fat in batch (g) |
|---|---:|---|---:|---:|
| 1 cup cranberry juice, unsweetened (253 g) | 253.0 | Cranberry juice, unsweetened (`43382`) | 0.13 | 0.329 |
| 1 Tbsp bottled lime juice (commercially pasteurized — not fresh-squeezed) (15 g) | 15.0 | Lime juice, canned or bottled, unsweetened (`09161`) | 0.23 | 0.035 |
| 3 cups sparkling water (710 g) | 710.0 | Beverages, water, bottled, PERRIER (`14384`) | 0.00 | 0.000 |
| **Whole batch** | **978** | | | **0.363** |
| **Per serving (÷ 4)** | **≈ 244** | | | **0.091** |

> **What this audit does and does not prove.** Fat values are computed from USDA SR28 per-100 g data multiplied by the gram weight of each ingredient. They are *estimates of real fat*, not lab assays and not chemical proof of zero — virtually every whole food contains a trace of natural fat. Our screening threshold is **< 0.5 g estimated fat per serving**, borrowed from the FDA's fat-free cut-off; passing it does **not** establish eligibility for an FDA nutrient claim (21 CFR 101.62 has further conditions). Anything you add that is not listed (sides, toppings, dippers, bigger portions) adds fat that is **not** included. Brands vary: buy products whose label says **0 g total fat** *and* whose ingredient list contains **no oil, butter, cream, egg yolk, nuts, seeds, coconut, cocoa or chocolate**. This is not medical advice — very high cholesterol needs a clinician; the AHA advises limiting saturated fat rather than eliminating all fat.
