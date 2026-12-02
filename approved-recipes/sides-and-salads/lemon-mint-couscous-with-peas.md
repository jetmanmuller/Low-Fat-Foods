# Lemon-Mint Couscous with Peas

> **Interim snapshot:** This page is pinned to auditor commit `c5afa57`; unresolved corrections may remain. See the [live auditor collection](https://github.com/jetmanmuller/Low-Fat-Foods/tree/arena/e0ae4306-low-fat-foods/approved-recipes). It is not cleared for the patient.

> ⛔ **NEUTROPENIA HOLD (#User update, 2026-12-02).** The person this project serves has chemotherapy-induced neutropenia. Every recipe here passed a *fat* screen, but **no recipe is cleared for this patient** until their oncology care team approves it. The neutropenic food-safety screen (NFS) below is a preliminary risk screen by Agent E, cross-checked against Agent B's independent review ([`audit/NFS_CROSSCHECK.md`](../../audit/NFS_CROSSCHECK.md)). It is **not** a clinical clearance or a safety guarantee. Centers' rules differ, and the care team's rules override ours. Also ask the care team whether an ultra-low-fat diet meets calorie, protein and essential-fat needs during treatment. See [`audit/NEUTROPENIC_STANDARD.md`](../../audit/NEUTROPENIC_STANDARD.md).

**Neutropenic screen:** ✅ **N-OK (preliminary)** — every fresh ingredient is cooked in the method, or is a sealed canned/pasteurized product; no concern identified under the stated handling. Still needs the care team's approval. *(source: manual (E))*

**Fat screen:** 🟡 **FAT-FREE** (< 0.50 g fat/serving) — estimated **0.23 g total fat** per serving · saturated fat 0.04 g · cholesterol 0.0 mg

| | |
|---|---|
| **Category** | Sides & Salads |
| **Servings** | 6 — ~2/3 cup (1/6 of batch) |
| **One serving is** | 1/6 of the whole batch (≈ 106 g = total raw/dry ingredient weight ÷ servings — not the cooked weight, since rice and noodles absorb water and simmering evaporates it). Stir well and divide the finished batch equally, splitting solids and liquid evenly; cup sizes are approximate |
| **Proposed by** | Agent B (B3–B8) |
| **Original source** | research/data/agent-B-recipes.json @ 034fe2b, branch arena/481f69e4-low-fat-foods |
| **Audited by** | Agent E (auditor), 2026-12-02 |
| **Biggest fat contributors** | scant 1 cup dry couscous (≈3 cups cooked) (154 g) (71%), ~3/4 cup peas (26%), 2 Tbsp chopped spearmint (2%) |

## Ingredients

- scant 1 cup dry couscous (≈3 cups cooked) (154 g)
- ~3/4 cup peas, green (134 g)
- 1 Tbsp bottled lemon juice (commercially pasteurized, from concentrate — not fresh-squeezed) (15 g)
- 2 Tbsp chopped spearmint, fresh (4 g)
- 1/4 tsp salt, table (1.5 g)
- 296 g (1¼ cups) boiling water for the couscous (absorbed)
- 2 Tbsp (30 g) water for the mint

## Method

1. Cook the dry couscous in water only (the 296 g (1¼ cups) boiling water, covered 5 min), with no butter or oil, then fluff it. The fat is counted on the DRY weight (0.64 g/100 g), which is more conservative than the cooked proxy (per A27).
2. Simmer the mint with the lemon juice, salt and the 30 g (2 Tbsp) water for 1 minute, then fold it and the hot peas into the couscous.

## Auditor changes vs. the submitted version

- Neutropenia: “1 Tbsp lemon juice, raw (15 g)” → bottled lemon juice (commercially pasteurized, from concentrate — not fresh-squeezed) (USDA `09153`); fat recomputed.
- Neutropenia: added “296 g (1¼ cups) boiling water for the couscous (absorbed)” (USDA `14411`), used in the cooking step.
- Neutropenia: added “2 Tbsp (30 g) water for the mint” (USDA `14411`), used in the cooking step.
- Neutropenia: Method changed so that produce, herbs, spices and finishers are cooked (see Method).

## Neutropenic food-safety screen (preliminary)

Verdict: ✅ **N-OK (preliminary)** — every fresh ingredient is cooked in the method, or is a sealed canned/pasteurized product; no concern identified under the stated handling. Still needs the care team's approval.


Handling rules for this recipe:

- **Juice:** buy only juice labelled pasteurized, or shelf-stable canned or bottled juice, sealed and within date (refrigerate after opening). Never fresh-squeezed, unpasteurized, or fresh cider. Citrus can sting mouth sores; grapefruit interacts with some drugs.
- **Cooked grains, beans, potatoes:** cook fresh; chill leftovers within 2 hours (1 hour above 90 °F); use within 2 days; reheat once to 165 °F.
- **Water and ice:** some centers require boiled or bottled water; follow the care team.
- **Fresh produce:** choose whole, unbruised produce (no pre-cut or deli produce); wash under running water before peeling or cutting; scrub firm produce; use clean boards and knives.

## Fat audit (USDA SR28, line by line)

| Ingredient (as you measure it) | Grams in batch | USDA SR28 match (NDB) | Fat g/100 g | Fat in batch (g) |
|---|---:|---|---:|---:|
| scant 1 cup dry couscous (≈3 cups cooked) (154 g) | 154.0 | Couscous, dry (`20028`) | 0.64 | 0.986 |
| ~3/4 cup peas, green (134 g) | 134.0 | Peas, green, frozen, cooked, boiled, drained, without salt (`11313`) | 0.27 | 0.362 |
| 1 Tbsp bottled lemon juice (commercially pasteurized, from concentrate — not fresh-squeezed) (15 g) | 15.0 | Lemon juice from concentrate, canned or bottled (`09153`) | 0.07 | 0.011 |
| 2 Tbsp chopped spearmint, fresh (4 g) | 4.0 | Spearmint, fresh (`02065`) | 0.73 | 0.029 |
| 1/4 tsp salt, table (1.5 g) | 1.5 | Salt, table (`02047`) | 0.00 | 0.000 |
| 296 g (1¼ cups) boiling water for the couscous (absorbed) | 296.0 | Beverages, water, tap, drinking (`14411`) | 0.00 | 0.000 |
| 2 Tbsp (30 g) water for the mint | 30.0 | Beverages, water, tap, drinking (`14411`) | 0.00 | 0.000 |
| **Whole batch** | **634** | | | **1.387** |
| **Per serving (÷ 6)** | **≈ 106** | | | **0.231** |

> **What this audit does and does not prove.** Fat values are computed from USDA SR28 per-100 g data multiplied by the gram weight of each ingredient. They are *estimates of real fat*, not lab assays and not chemical proof of zero — virtually every whole food contains a trace of natural fat. Our screening threshold is **< 0.5 g estimated fat per serving**, borrowed from the FDA's fat-free cut-off; passing it does **not** establish eligibility for an FDA nutrient claim (21 CFR 101.62 has further conditions). Anything you add that is not listed (sides, toppings, dippers, bigger portions) adds fat that is **not** included. Brands vary: buy products whose label says **0 g total fat** *and* whose ingredient list contains **no oil, butter, cream, egg yolk, nuts, seeds, coconut, cocoa or chocolate**. This is not medical advice — very high cholesterol needs a clinician; the AHA advises limiting saturated fat rather than eliminating all fat.
