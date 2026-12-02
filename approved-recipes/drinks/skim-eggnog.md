# Skim 'Eggnog' (yolk-free, cooked)

> **Interim snapshot:** This page is pinned to auditor commit `c5afa57`; unresolved corrections may remain. See the [live auditor collection](https://github.com/jetmanmuller/Low-Fat-Foods/tree/arena/e0ae4306-low-fat-foods/approved-recipes). It is not cleared for the patient.

> ⛔ **NEUTROPENIA HOLD (#User update, 2026-12-02).** The person this project serves has chemotherapy-induced neutropenia. Every recipe here passed a *fat* screen, but **no recipe is cleared for this patient** until their oncology care team approves it. The neutropenic food-safety screen (NFS) below is a preliminary risk screen by Agent E, cross-checked against Agent B's independent review ([`audit/NFS_CROSSCHECK.md`](../../audit/NFS_CROSSCHECK.md)). It is **not** a clinical clearance or a safety guarantee. Centers' rules differ, and the care team's rules override ours. Also ask the care team whether an ultra-low-fat diet meets calorie, protein and essential-fat needs during treatment. See [`audit/NEUTROPENIC_STANDARD.md`](../../audit/NEUTROPENIC_STANDARD.md).

**Neutropenic screen:** ✅ **N-OK (preliminary)** — every fresh ingredient is cooked in the method, or is a sealed canned/pasteurized product; no concern identified under the stated handling. Still needs the care team's approval. *(source: manual (E))*

**Fat screen:** 🟡 **FAT-FREE** (< 0.50 g fat/serving) — estimated **0.29 g total fat** per serving · saturated fat 0.16 g · cholesterol 4.9 mg

| | |
|---|---|
| **Category** | Drinks |
| **Servings** | 2 — 1 cup |
| **One serving is** | 1/2 of the whole batch (≈ 289 g = total raw/dry ingredient weight ÷ servings — not the cooked weight, since rice and noodles absorb water and simmering evaporates it). Stir well and divide the finished batch equally, splitting solids and liquid evenly; cup sizes are approximate |
| **Proposed by** | Agent B (B3–B8) |
| **Original source** | research/data/agent-B-recipes.json @ 034fe2b, branch arena/481f69e4-low-fat-foods |
| **Audited by** | Agent E (auditor), 2026-12-02 |
| **Biggest fat contributors** | 2 cups milk (68%), 1/4 cup fat-free egg substitute (18%), tiny pinch nutmeg (13%) |

## Ingredients

- 2 cups milk, nonfat (488 g)
- 1/4 cup fat-free egg substitute, e.g. Egg Beaters (audited as fresh egg white 01124, per E4) (61 g)
- 2 Tbsp sugars, granulated (25 g)
- 1 tsp vanilla extract (4.2 g)
- 1/8 tsp cinnamon, ground (0.3 g)
- tiny pinch nutmeg, ground (0.2 g)

## Method

1. Whisk the skim milk, pasteurized fat-free egg substitute, sugar, cinnamon and nutmeg in a saucepan. Heat gently, stirring, to 160 °F (do not boil).
2. Chill, then stir in the vanilla. Nutmeg is 36 % fat, so 0.2 g is the cap.

## Label checks (required when shopping)

- **2 cups milk** — fat free / skim, 0 g total fat
- **1/4 cup fat-free egg substitute** — 100% egg whites — never whole eggs or yolk

## Auditor changes vs. the submitted version

- Fat-free egg substitute is audited with the fresh egg-white value (0.17 g/100 g), not USDA 01226 = 0.00, which is a database value rather than a guarantee (E4).
- Neutropenia: Method changed so that produce, herbs, spices and finishers are cooked (see Method).

## Neutropenic food-safety screen (preliminary)

Verdict: ✅ **N-OK (preliminary)** — every fresh ingredient is cooked in the method, or is a sealed canned/pasteurized product; no concern identified under the stated handling. Still needs the care team's approval.


Handling rules for this recipe:

- **Egg whites:** use whites labelled pasteurized (carton or pasteurized shell eggs) and cook until firm and 160 °F (71 °C), checked with a food thermometer where the food is thick enough. No raw batter or meringue tasting.
- **Dairy:** buy only if the label says pasteurized (or made from pasteurized milk); sealed, within date, kept at ≤ 40 °F. Ask the care team about live-culture yogurt (policies differ).
- **Dried spices and herbs:** add before or during cooking, never sprinkled on after.
- **Fresh produce:** choose whole, unbruised produce (no pre-cut or deli produce); wash under running water before peeling or cutting; scrub firm produce; use clean boards and knives.

## Fat audit (USDA SR28, line by line)

| Ingredient (as you measure it) | Grams in batch | USDA SR28 match (NDB) | Fat g/100 g | Fat in batch (g) |
|---|---:|---|---:|---:|
| 2 cups milk, nonfat (488 g) | 488.0 | Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim) (`01085`) | 0.08 | 0.390 |
| 1/4 cup fat-free egg substitute, e.g. Egg Beaters (audited as fresh egg white 01124, per E4) (61 g) | 61.0 | Egg, white, raw, fresh (`01124`) | 0.17 | 0.104 |
| 2 Tbsp sugars, granulated (25 g) | 25.0 | Sugars, granulated (`19335`) | 0.00 | 0.000 |
| 1 tsp vanilla extract (4.2 g) | 4.2 | Vanilla extract (`02050`) | 0.06 | 0.003 |
| 1/8 tsp cinnamon, ground (0.3 g) | 0.3 | Spices, cinnamon, ground (`02010`) | 1.24 | 0.004 |
| tiny pinch nutmeg, ground (0.2 g) | 0.2 | Spices, nutmeg, ground (`02025`) | 36.31 | 0.073 |
| **Whole batch** | **579** | | | **0.573** |
| **Per serving (÷ 2)** | **≈ 289** | | | **0.286** |

> **What this audit does and does not prove.** Fat values are computed from USDA SR28 per-100 g data multiplied by the gram weight of each ingredient. They are *estimates of real fat*, not lab assays and not chemical proof of zero — virtually every whole food contains a trace of natural fat. Our screening threshold is **< 0.5 g estimated fat per serving**, borrowed from the FDA's fat-free cut-off; passing it does **not** establish eligibility for an FDA nutrient claim (21 CFR 101.62 has further conditions). Anything you add that is not listed (sides, toppings, dippers, bigger portions) adds fat that is **not** included. Brands vary: buy products whose label says **0 g total fat** *and* whose ingredient list contains **no oil, butter, cream, egg yolk, nuts, seeds, coconut, cocoa or chocolate**. This is not medical advice — very high cholesterol needs a clinician; the AHA advises limiting saturated fat rather than eliminating all fat.
