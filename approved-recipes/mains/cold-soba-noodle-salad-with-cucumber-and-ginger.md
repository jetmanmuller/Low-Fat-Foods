# Cold Soba Noodle Salad with Cucumber & Ginger

> **Interim snapshot:** This page is pinned to auditor commit `c5afa57`; unresolved corrections may remain. See the [live auditor collection](https://github.com/jetmanmuller/Low-Fat-Foods/tree/arena/e0ae4306-low-fat-foods/approved-recipes). It is not cleared for the patient.

> ⛔ **NEUTROPENIA HOLD (#User update, 2026-12-02).** The person this project serves has chemotherapy-induced neutropenia. Every recipe here passed a *fat* screen, but **no recipe is cleared for this patient** until their oncology care team approves it. The neutropenic food-safety screen (NFS) below is a preliminary risk screen by Agent E, cross-checked against Agent B's independent review ([`audit/NFS_CROSSCHECK.md`](../../audit/NFS_CROSSCHECK.md)). It is **not** a clinical clearance or a safety guarantee. Centers' rules differ, and the care team's rules override ours. Also ask the care team whether an ultra-low-fat diet meets calorie, protein and essential-fat needs during treatment. See [`audit/NEUTROPENIC_STANDARD.md`](../../audit/NEUTROPENIC_STANDARD.md).

**Neutropenic screen:** 🟠 **N-CARE-TEAM** — contains washed and peeled raw produce; only if the care team allows raw produce. *(source: manual (E))*

**Fat screen:** 🟡 **FAT-FREE** (< 0.50 g fat/serving) — estimated **0.44 g total fat** per serving · saturated fat 0.08 g · cholesterol 0.0 mg

> ⚠️ **Near the limit** — measure portions and do not add extras; a bigger portion or an extra topping can push this over 0.5 g.

| | |
|---|---|
| **Category** | Mains (Lunch & Dinner) |
| **Servings** | 4 — ~1 1/4 cups (1/4 of batch) |
| **One serving is** | 1/4 of the whole batch (≈ 117 g = total raw/dry ingredient weight ÷ servings — not the cooked weight, since rice and noodles absorb water and simmering evaporates it). Stir well and divide the finished batch equally, splitting solids and liquid evenly; cup sizes are approximate |
| **Proposed by** | Agent B (B3–B8) |
| **Original source** | research/data/agent-B-recipes.json @ 034fe2b, branch arena/481f69e4-low-fat-foods |
| **Audited by** | Agent E (auditor), 2026-12-02 |
| **Biggest fat contributors** | 6 oz dry soba noodles (69%), 1 cup julienned cucumber (12%), 1/2 cup julienned carrots (9%) |

## Ingredients

- 6 oz dry soba noodles, japanese (170 g)
- 1 cup julienned cucumber, washed and peeled (133 g)
- 1/2 cup julienned carrots, raw (64 g)
- 1/4 cup onions, spring or scallions (includes tops and bulb) (25 g)
- 2 Tbsp low-sodium soy sauce (32 g)
- 2 Tbsp vinegar, cider (30 g)
- 2 tsp sugars, granulated (8 g)
- 1 Tbsp grated ginger root, raw (6 g)

## Method

1. Cook the soba, adding the carrot and scallions for the last minute; drain, rinse with cold water you would drink, and chill.
2. Simmer the shoyu, vinegar, sugar and ginger for 1 minute and cool. Wash and peel the cucumber, then toss everything together, then divide each component evenly.
3. Fat is counted on the DRY weight using SR28 dry soba 20114 (0.71 g/100 g). This is more conservative than the cooked proxy 0.10 (per A27/D17). Choose a standard wheat-buckwheat soba and check its label: some brands are higher, and E rules on whole-grain buckwheat.

## Label checks (required when shopping)

- **2 Tbsp low-sodium soy sauce (32 g)** — low-sodium soy sauce, 0 g fat, no sesame oil

## Auditor changes vs. the submitted version

- Neutropenia: “1 cup julienned cucumber, with peel (133 g)” → “1 cup julienned cucumber, with peel (133 g)” (USDA `11206`).
- Neutropenia: Method changed so that produce, herbs, spices and finishers are cooked (see Method).

## Neutropenic food-safety screen (preliminary)

Verdict: 🟠 **N-CARE-TEAM** — contains washed and peeled raw produce; only if the care team allows raw produce.

Items eaten without being cooked in this recipe:

- 1 cup julienned cucumber, washed and peeled (133 g) — class **WASHED-RAW**

- Cucumber stays raw (washed and peeled), so this is care-team dependent. To make it N-OK, leave out the cucumber or blanch it with the carrot.


Handling rules for this recipe:

- **Fresh produce:** choose whole, unbruised produce (no pre-cut or deli produce); wash under running water before peeling or cutting; scrub firm produce; use clean boards and knives.

## Fat audit (USDA SR28, line by line)

| Ingredient (as you measure it) | Grams in batch | USDA SR28 match (NDB) | Fat g/100 g | Fat in batch (g) |
|---|---:|---|---:|---:|
| 6 oz dry soba noodles, japanese (170 g) | 170.0 | Noodles, japanese, soba, dry (`20114`) | 0.71 | 1.207 |
| 1 cup julienned cucumber, washed and peeled (133 g) | 133.0 | Cucumber, peeled, raw (`11206`) | 0.16 | 0.213 |
| 1/2 cup julienned carrots, raw (64 g) | 64.0 | Carrots, raw (`11124`) | 0.24 | 0.154 |
| 1/4 cup onions, spring or scallions (includes tops and bulb) (25 g) | 25.0 | Onions, spring or scallions (includes tops and bulb), raw (`11291`) | 0.19 | 0.048 |
| 2 Tbsp low-sodium soy sauce (32 g) | 32.0 | Soy sauce made from soy and wheat (shoyu), low sodium (`16424`) | 0.30 | 0.096 |
| 2 Tbsp vinegar, cider (30 g) | 30.0 | Vinegar, cider (`02048`) | 0.00 | 0.000 |
| 2 tsp sugars, granulated (8 g) | 8.0 | Sugars, granulated (`19335`) | 0.00 | 0.000 |
| 1 Tbsp grated ginger root, raw (6 g) | 6.0 | Ginger root, raw (`11216`) | 0.75 | 0.045 |
| **Whole batch** | **468** | | | **1.762** |
| **Per serving (÷ 4)** | **≈ 117** | | | **0.440** |

> **What this audit does and does not prove.** Fat values are computed from USDA SR28 per-100 g data multiplied by the gram weight of each ingredient. They are *estimates of real fat*, not lab assays and not chemical proof of zero — virtually every whole food contains a trace of natural fat. Our screening threshold is **< 0.5 g estimated fat per serving**, borrowed from the FDA's fat-free cut-off; passing it does **not** establish eligibility for an FDA nutrient claim (21 CFR 101.62 has further conditions). Anything you add that is not listed (sides, toppings, dippers, bigger portions) adds fat that is **not** included. Brands vary: buy products whose label says **0 g total fat** *and* whose ingredient list contains **no oil, butter, cream, egg yolk, nuts, seeds, coconut, cocoa or chocolate**. This is not medical advice — very high cholesterol needs a clinician; the AHA advises limiting saturated fat rather than eliminating all fat.
