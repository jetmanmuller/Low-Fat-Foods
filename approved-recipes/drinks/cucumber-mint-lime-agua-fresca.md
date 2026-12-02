# Cucumber-Mint-Lime Agua Fresca

> **Interim snapshot:** This page is pinned to auditor commit `c5afa57`; unresolved corrections may remain. See the [live auditor collection](https://github.com/jetmanmuller/Low-Fat-Foods/tree/arena/e0ae4306-low-fat-foods/approved-recipes). It is not cleared for the patient.

> ⛔ **NEUTROPENIA HOLD (#User update, 2026-12-02).** The person this project serves has chemotherapy-induced neutropenia. Every recipe here passed a *fat* screen, but **no recipe is cleared for this patient** until their oncology care team approves it. The neutropenic food-safety screen (NFS) below is a preliminary risk screen by Agent E, cross-checked against Agent B's independent review ([`audit/NFS_CROSSCHECK.md`](../../audit/NFS_CROSSCHECK.md)). It is **not** a clinical clearance or a safety guarantee. Centers' rules differ, and the care team's rules override ours. Also ask the care team whether an ultra-low-fat diet meets calorie, protein and essential-fat needs during treatment. See [`audit/NEUTROPENIC_STANDARD.md`](../../audit/NEUTROPENIC_STANDARD.md).

**Neutropenic screen:** 🟠 **N-CARE-TEAM** — contains washed and peeled raw produce; only if the care team allows raw produce. *(source: manual (E))*

**Fat screen:** 🟡 **FAT-FREE** (< 0.50 g fat/serving) — estimated **0.12 g total fat** per serving · saturated fat 0.01 g · cholesterol 0.0 mg

| | |
|---|---|
| **Category** | Drinks |
| **Servings** | 5 — ~1 cup (1/5 of batch) |
| **One serving is** | 1/5 of the whole batch (≈ 217 g = total raw/dry ingredient weight ÷ servings — not the cooked weight, since rice and noodles absorb water and simmering evaporates it). Stir well and divide the finished batch equally, splitting solids and liquid evenly; cup sizes are approximate |
| **Proposed by** | Agent B (B3–B8) |
| **Original source** | research/data/agent-B-recipes.json @ 034fe2b, branch arena/481f69e4-low-fat-foods |
| **Audited by** | Agent E (auditor), 2026-12-02 |
| **Biggest fat contributors** | 2 medium (78%), 3 Tbsp bottled lime juice (commercially pasteurized — not fresh-squeezed) (45 g) (17%), 2 Tbsp leaves spearmint (5%) |

## Ingredients

- 2 medium, peeled cucumber, peeled (300 g)
- 2 Tbsp leaves spearmint, fresh (4 g)
- 3 Tbsp bottled lime juice (commercially pasteurized — not fresh-squeezed) (45 g)
- 2 Tbsp sugars, granulated (25 g)
- 3 cups water, tap (710 g)

## Method

1. Simmer the mint with the sugar and 1 cup of the water for 2 minutes; cool and strain. Wash and peel the cucumbers, then blend them with the mint syrup, lime juice and remaining water, and strain. Serve over ice.

## Auditor changes vs. the submitted version

- Neutropenia: “3 Tbsp lime juice, raw (45 g)” → bottled lime juice (commercially pasteurized — not fresh-squeezed) (USDA `09161`); fat recomputed.
- Neutropenia: Method changed so that produce, herbs, spices and finishers are cooked (see Method).

## Neutropenic food-safety screen (preliminary)

Verdict: 🟠 **N-CARE-TEAM** — contains washed and peeled raw produce; only if the care team allows raw produce.

Items eaten without being cooked in this recipe:

- 2 medium, peeled cucumber, peeled (300 g) — class **WASHED-RAW**

- Made only from sealed pasteurized/canned ingredients; use clean equipment and molds, and ice made from water your care team approves (some centers require boiled or bottled water).


Handling rules for this recipe:

- **Juice:** buy only juice labelled pasteurized, or shelf-stable canned or bottled juice, sealed and within date (refrigerate after opening). Never fresh-squeezed, unpasteurized, or fresh cider. Citrus can sting mouth sores; grapefruit interacts with some drugs.
- **Water and ice:** some centers require boiled or bottled water; follow the care team.
- **Fresh produce:** choose whole, unbruised produce (no pre-cut or deli produce); wash under running water before peeling or cutting; scrub firm produce; use clean boards and knives.

## Fat audit (USDA SR28, line by line)

| Ingredient (as you measure it) | Grams in batch | USDA SR28 match (NDB) | Fat g/100 g | Fat in batch (g) |
|---|---:|---|---:|---:|
| 2 medium, peeled cucumber, peeled (300 g) | 300.0 | Cucumber, peeled, raw (`11206`) | 0.16 | 0.480 |
| 2 Tbsp leaves spearmint, fresh (4 g) | 4.0 | Spearmint, fresh (`02065`) | 0.73 | 0.029 |
| 3 Tbsp bottled lime juice (commercially pasteurized — not fresh-squeezed) (45 g) | 45.0 | Lime juice, canned or bottled, unsweetened (`09161`) | 0.23 | 0.103 |
| 2 Tbsp sugars, granulated (25 g) | 25.0 | Sugars, granulated (`19335`) | 0.00 | 0.000 |
| 3 cups water, tap (710 g) | 710.0 | Beverages, water, tap, municipal (`14429`) | 0.00 | 0.000 |
| **Whole batch** | **1084** | | | **0.613** |
| **Per serving (÷ 5)** | **≈ 217** | | | **0.123** |

> **What this audit does and does not prove.** Fat values are computed from USDA SR28 per-100 g data multiplied by the gram weight of each ingredient. They are *estimates of real fat*, not lab assays and not chemical proof of zero — virtually every whole food contains a trace of natural fat. Our screening threshold is **< 0.5 g estimated fat per serving**, borrowed from the FDA's fat-free cut-off; passing it does **not** establish eligibility for an FDA nutrient claim (21 CFR 101.62 has further conditions). Anything you add that is not listed (sides, toppings, dippers, bigger portions) adds fat that is **not** included. Brands vary: buy products whose label says **0 g total fat** *and* whose ingredient list contains **no oil, butter, cream, egg yolk, nuts, seeds, coconut, cocoa or chocolate**. This is not medical advice — very high cholesterol needs a clinician; the AHA advises limiting saturated fat rather than eliminating all fat.
