# Fat-Free Vanilla 'Sundae' with Warm Pineapple-Ginger Sauce

> **Interim snapshot:** This page is pinned to auditor commit `c5afa57`; unresolved corrections may remain. See the [live auditor collection](https://github.com/jetmanmuller/Low-Fat-Foods/tree/arena/e0ae4306-low-fat-foods/approved-recipes). It is not cleared for the patient.

> ⛔ **NEUTROPENIA HOLD (#User update, 2026-12-02).** The person this project serves has chemotherapy-induced neutropenia. Every recipe here passed a *fat* screen, but **no recipe is cleared for this patient** until their oncology care team approves it. The neutropenic food-safety screen (NFS) below is a preliminary risk screen by Agent E, cross-checked against Agent B's independent review ([`audit/NFS_CROSSCHECK.md`](../../audit/NFS_CROSSCHECK.md)). It is **not** a clinical clearance or a safety guarantee. Centers' rules differ, and the care team's rules override ours. Also ask the care team whether an ultra-low-fat diet meets calorie, protein and essential-fat needs during treatment. See [`audit/NEUTROPENIC_STANDARD.md`](../../audit/NEUTROPENIC_STANDARD.md).

**Neutropenic screen:** ✅ **N-OK (preliminary)** — every fresh ingredient is cooked in the method, or is a sealed canned/pasteurized product; no concern identified under the stated handling. Still needs the care team's approval. *(source: manual (E))*

**Fat screen:** 🟢 **TRACE** (< 0.10 g fat/serving) — estimated **0.06 g total fat** per serving · saturated fat 0.01 g · cholesterol 0.0 mg

| | |
|---|---|
| **Category** | Desserts |
| **Servings** | 4 — 1/2 cup ice cream + 1/4 cup sauce |
| **One serving is** | 1/4 of the whole batch (≈ 137 g = total raw/dry ingredient weight ÷ servings — not the cooked weight, since rice and noodles absorb water and simmering evaporates it). Stir well and divide the finished batch equally, splitting solids and liquid evenly; cup sizes are approximate |
| **Proposed by** | Agent B (B3–B8) |
| **Original source** | research/data/agent-B-recipes.json @ 034fe2b, branch arena/481f69e4-low-fat-foods |
| **Audited by** | Agent E (auditor), 2026-12-02 |
| **Biggest fat contributors** | 1 cup crushed in juice pineapple (89%), 1/2 Tbsp grated ginger root (10%), 1/2 Tbsp cornstarch (4 g) (1%) |

## Ingredients

- 2 cups ice creams, vanilla (284 g)
- 1 cup crushed in juice pineapple, canned (249 g)
- 2 tsp sugars, brown (9 g)
- 1/2 Tbsp grated ginger root, raw (3 g)
- 1/2 Tbsp cornstarch (4 g)

## Method

1. Simmer the crushed pineapple, brown sugar and grated ginger with the cornstarch slurry 3 min until glossy.
2. Spoon it warm over the fat-free vanilla ice cream.
3. Ice cream condition (E4 ruling): the label must say 0 g fat, and the ingredients must start with skim/nonfat milk, with no cream, oil or mono-/diglycerides.
4. Proxy check: even counting the ice cream at 0.5 g/100 g, the total is 284 × 0.005 = 1.42 g, plus 0.22 g for the sauce, = 1.64 g / 4 ≈ 0.41 g per serving, so it still passes.

## Label checks (required when shopping)

- **2 cups ice creams** — fat-free vanilla ice cream: label 0 g fat; ingredients start with skim/nonfat milk; no cream, oil or mono- and diglycerides
- **1 cup crushed in juice pineapple** — pineapple packed in 100% juice, 0 g fat

## Auditor changes vs. the submitted version

- Fat-free ice cream is conditional (E4): label 0 g fat, skim/nonfat milk first, no cream, oil or mono- and diglycerides. Stress test: counting the ice cream at 0.5 g/100 g instead of USDA 0.00 gives 0.41 g per serving — still passes.

## Neutropenic food-safety screen (preliminary)

Verdict: ✅ **N-OK (preliminary)** — every fresh ingredient is cooked in the method, or is a sealed canned/pasteurized product; no concern identified under the stated handling. Still needs the care team's approval.

- Fat-free ice cream: sealed commercial carton, kept frozen. No soft-serve machines.


Handling rules for this recipe:

- **Dairy:** buy only if the label says pasteurized (or made from pasteurized milk); sealed, within date, kept at ≤ 40 °F. Ask the care team about live-culture yogurt (policies differ).
- **Fresh produce:** choose whole, unbruised produce (no pre-cut or deli produce); wash under running water before peeling or cutting; scrub firm produce; use clean boards and knives.

## Fat audit (USDA SR28, line by line)

| Ingredient (as you measure it) | Grams in batch | USDA SR28 match (NDB) | Fat g/100 g | Fat in batch (g) |
|---|---:|---|---:|---:|
| 2 cups ice creams, vanilla (284 g) | 284.0 | Ice creams, vanilla, fat free (`19867`) | 0.00 | 0.000 |
| 1 cup crushed in juice pineapple, canned (249 g) | 249.0 | Pineapple, canned, juice pack, solids and liquids (`09268`) | 0.08 | 0.199 |
| 2 tsp sugars, brown (9 g) | 9.0 | Sugars, brown (`19334`) | 0.00 | 0.000 |
| 1/2 Tbsp grated ginger root, raw (3 g) | 3.0 | Ginger root, raw (`11216`) | 0.75 | 0.022 |
| 1/2 Tbsp cornstarch (4 g) | 4.0 | Cornstarch (`20027`) | 0.05 | 0.002 |
| **Whole batch** | **549** | | | **0.224** |
| **Per serving (÷ 4)** | **≈ 137** | | | **0.056** |

> **What this audit does and does not prove.** Fat values are computed from USDA SR28 per-100 g data multiplied by the gram weight of each ingredient. They are *estimates of real fat*, not lab assays and not chemical proof of zero — virtually every whole food contains a trace of natural fat. Our screening threshold is **< 0.5 g estimated fat per serving**, borrowed from the FDA's fat-free cut-off; passing it does **not** establish eligibility for an FDA nutrient claim (21 CFR 101.62 has further conditions). Anything you add that is not listed (sides, toppings, dippers, bigger portions) adds fat that is **not** included. Brands vary: buy products whose label says **0 g total fat** *and* whose ingredient list contains **no oil, butter, cream, egg yolk, nuts, seeds, coconut, cocoa or chocolate**. This is not medical advice — very high cholesterol needs a clinician; the AHA advises limiting saturated fat rather than eliminating all fat.
