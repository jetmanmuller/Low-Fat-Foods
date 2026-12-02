# Strawberry-Mint Infused Sparkling Water (ADA-style)

> **Interim snapshot:** This page is pinned to auditor commit `c5afa57`; unresolved corrections may remain. See the [live auditor collection](https://github.com/jetmanmuller/Low-Fat-Foods/tree/arena/e0ae4306-low-fat-foods/approved-recipes). It is not cleared for the patient.

> ⛔ **NEUTROPENIA HOLD (#User update, 2026-12-02).** The person this project serves has chemotherapy-induced neutropenia. Every recipe here passed a *fat* screen, but **no recipe is cleared for this patient** until their oncology care team approves it. The neutropenic food-safety screen (NFS) below is a preliminary risk screen by Agent E, cross-checked against Agent B's independent review ([`audit/NFS_CROSSCHECK.md`](../../audit/NFS_CROSSCHECK.md)). It is **not** a clinical clearance or a safety guarantee. Centers' rules differ, and the care team's rules override ours. Also ask the care team whether an ultra-low-fat diet meets calorie, protein and essential-fat needs during treatment. See [`audit/NEUTROPENIC_STANDARD.md`](../../audit/NEUTROPENIC_STANDARD.md).

**Neutropenic screen:** ✅ **N-OK (preliminary)** — every fresh ingredient is cooked in the method, or is a sealed canned/pasteurized product; no concern identified under the stated handling. Still needs the care team's approval. *(source: manual (E))*

**Fat screen:** 🟢 **TRACE** (< 0.10 g fat/serving) — estimated **0.06 g total fat** per serving · saturated fat 0.00 g · cholesterol 0.0 mg

| | |
|---|---|
| **Category** | Drinks |
| **Servings** | 4 — 1 1/2 cups |
| **One serving is** | 1/4 of the whole batch (≈ 382 g = total raw/dry ingredient weight ÷ servings — not the cooked weight, since rice and noodles absorb water and simmering evaporates it). Stir well and divide the finished batch equally, splitting solids and liquid evenly; cup sizes are approximate |
| **Proposed by** | Agent B (B3–B8) |
| **Original source** | research/data/agent-B-recipes.json @ 034fe2b, branch arena/481f69e4-low-fat-foods |
| **Audited by** | Agent E (auditor), 2026-12-02 |
| **Biggest fat contributors** | 1/2 cup sliced strawberries (94%), 6–8 leaves spearmint (6%) |

## Ingredients

- 1/2 cup sliced strawberries, raw (76 g)
- 6–8 leaves spearmint, fresh (2 g)
- 6 cups sparkling water (1420 g)
- 2 Tbsp (30 g) water for cooking the strawberries

## Method

1. Simmer the strawberries and mint with the 30 g (2 Tbsp) water in a small covered pan for 5 minutes; cool and chill, then strain. Top with sparkling water and ice.

## Auditor changes vs. the submitted version

- Neutropenia: added “2 Tbsp (30 g) water for cooking the strawberries” (USDA `14411`), used in the cooking step.
- Neutropenia: Method changed so that produce, herbs, spices and finishers are cooked (see Method).

## Neutropenic food-safety screen (preliminary)

Verdict: ✅ **N-OK (preliminary)** — every fresh ingredient is cooked in the method, or is a sealed canned/pasteurized product; no concern identified under the stated handling. Still needs the care team's approval.

- Neutropenia: made only from sealed pasteurized/canned ingredients; use clean equipment and molds, and ice made from water your care team approves (some centers require boiled or bottled water).


Handling rules for this recipe:

- **Water and ice:** some centers require boiled or bottled water; follow the care team.
- **Fresh produce:** choose whole, unbruised produce (no pre-cut or deli produce); wash under running water before peeling or cutting; scrub firm produce; use clean boards and knives.

## Fat audit (USDA SR28, line by line)

| Ingredient (as you measure it) | Grams in batch | USDA SR28 match (NDB) | Fat g/100 g | Fat in batch (g) |
|---|---:|---|---:|---:|
| 1/2 cup sliced strawberries, raw (76 g) | 76.0 | Strawberries, raw (`09316`) | 0.30 | 0.228 |
| 6–8 leaves spearmint, fresh (2 g) | 2.0 | Spearmint, fresh (`02065`) | 0.73 | 0.015 |
| 6 cups sparkling water (1420 g) | 1420.0 | Beverages, water, bottled, PERRIER (`14384`) | 0.00 | 0.000 |
| 2 Tbsp (30 g) water for cooking the strawberries | 30.0 | Beverages, water, tap, drinking (`14411`) | 0.00 | 0.000 |
| **Whole batch** | **1528** | | | **0.243** |
| **Per serving (÷ 4)** | **≈ 382** | | | **0.061** |

> **What this audit does and does not prove.** Fat values are computed from USDA SR28 per-100 g data multiplied by the gram weight of each ingredient. They are *estimates of real fat*, not lab assays and not chemical proof of zero — virtually every whole food contains a trace of natural fat. Our screening threshold is **< 0.5 g estimated fat per serving**, borrowed from the FDA's fat-free cut-off; passing it does **not** establish eligibility for an FDA nutrient claim (21 CFR 101.62 has further conditions). Anything you add that is not listed (sides, toppings, dippers, bigger portions) adds fat that is **not** included. Brands vary: buy products whose label says **0 g total fat** *and* whose ingredient list contains **no oil, butter, cream, egg yolk, nuts, seeds, coconut, cocoa or chocolate**. This is not medical advice — very high cholesterol needs a clinician; the AHA advises limiting saturated fat rather than eliminating all fat.
