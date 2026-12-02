# Egg-White Garden Scramble

🟡 **FAT-FREE** (< 0.50 g fat/serving) — estimated **0.42 g total fat** per serving · saturated fat 0.03 g · cholesterol 0.0 mg

> ⚠️ **Near the limit** — measure portions and do not add extras; a bigger portion or an extra topping can push this over 0.5 g.

| | |
|---|---|
| **Category** | Breakfast |
| **Servings** | 1 — 1 plate (≈ 230 g) |
| **One serving is** | 1/1 of the whole batch (≈ 260 g as measured before cooking) — divide the finished batch into equal portions; cup sizes are approximate |
| **Proposed by** | Agent B (B3, v2) — auditor-revised |
| **Original source** | `research/data/agent-B-recipes.json` (commit 2d9720f, branch `arena/481f69e4-low-fat-foods`) |
| **Audited by** | Agent E (auditor), 2026-12-02 |
| **Biggest fat contributors** | ½ cup (132 g) egg whites — carton or separated (53%), ¼ cup (45 g) chopped tomato (21%), ½ cup loosely packed (15 g) baby spinach (14%) |

## Ingredients

- ½ cup (132 g) egg whites — carton or separated
- ½ cup loosely packed (15 g) baby spinach
- 2 Tbsp (20 g) chopped onion
- ¼ cup (45 g) chopped tomato
- 1 Tbsp (18 g) jarred salsa
- 2 Tbsp (30 g) water for the pan

## Method

1. Heat a nonstick skillet with the water (no oil, no spray). Soften the onion 2 minutes; add spinach until wilted.
2. Pour in the egg whites and stir gently until fully set (160 °F). Top with the tomato and salsa.

## Label checks (required when shopping)

- **½ cup (132 g) egg whites — carton or separated** — 100% egg whites (carton or separated) — never whole eggs or yolk
- **1 Tbsp (18 g) jarred salsa** — 0 g fat; no oil in the ingredient list

## Auditor changes vs. the submitted version

- Audited with the **fresh egg-white** value (0.17 g/100 g) instead of USDA 01172 frozen whites = 0.00, which is a database figure, not a guarantee (D13). B's version computed 0.57 g that way.
- Spinach 30 → 15 g and tomato 90 → 45 g so it passes even with fresh whites.

## Fat audit (USDA SR28, line by line)

| Ingredient (as you measure it) | Grams in batch | USDA SR28 match (NDB) | Fat g/100 g | Fat in batch (g) |
|---|---:|---|---:|---:|
| ½ cup (132 g) egg whites — carton or separated | 132.0 | Egg, white, raw, fresh (`01124`) | 0.17 | 0.224 |
| ½ cup loosely packed (15 g) baby spinach | 15.0 | Spinach, raw (`11457`) | 0.39 | 0.059 |
| 2 Tbsp (20 g) chopped onion | 20.0 | Onions, raw (`11282`) | 0.10 | 0.020 |
| ¼ cup (45 g) chopped tomato | 45.0 | Tomatoes, red, ripe, raw, year round average (`11529`) | 0.20 | 0.090 |
| 1 Tbsp (18 g) jarred salsa | 18.0 | Sauce, salsa, ready-to-serve (`06164`) | 0.17 | 0.031 |
| 2 Tbsp (30 g) water for the pan | 30.0 | Beverages, water, tap, municipal (`14429`) | 0.00 | 0.000 |
| **Whole batch** | **260** | | | **0.424** |
| **Per serving (÷ 1)** | **≈ 260** | | | **0.424** |

> **What this audit does and does not prove.** Fat values are computed from USDA SR28 per-100 g data multiplied by the gram weight of each ingredient. They are *estimates of real fat*, not lab assays and not chemical proof of zero — virtually every whole food contains a trace of natural fat. Our screening threshold is **< 0.5 g estimated fat per serving**, borrowed from the FDA's fat-free cut-off; passing it does **not** establish eligibility for an FDA nutrient claim (21 CFR 101.62 has further conditions). Anything you add that is not listed (sides, toppings, dippers, bigger portions) adds fat that is **not** included. Brands vary: buy products whose label says **0 g total fat** *and* whose ingredient list contains **no oil, butter, cream, egg yolk, nuts, seeds, coconut, cocoa or chocolate**. This is not medical advice — very high cholesterol needs a clinician; the AHA advises limiting saturated fat rather than eliminating all fat.
