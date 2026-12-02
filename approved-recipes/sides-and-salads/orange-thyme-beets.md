# Orange-Thyme Beets

> **Interim snapshot:** This page is pinned to auditor commit `c5afa57`; unresolved corrections may remain. See the [live auditor collection](https://github.com/jetmanmuller/Low-Fat-Foods/tree/arena/e0ae4306-low-fat-foods/approved-recipes). It is not cleared for the patient.

> ⛔ **NEUTROPENIA HOLD (#User update, 2026-12-02).** The person this project serves has chemotherapy-induced neutropenia. Every recipe here passed a *fat* screen, but **no recipe is cleared for this patient** until their oncology care team approves it. The neutropenic food-safety screen (NFS) below is a preliminary risk screen by Agent E, cross-checked against Agent B's independent review ([`audit/NFS_CROSSCHECK.md`](../../audit/NFS_CROSSCHECK.md)). It is **not** a clinical clearance or a safety guarantee. Centers' rules differ, and the care team's rules override ours. Also ask the care team whether an ultra-low-fat diet meets calorie, protein and essential-fat needs during treatment. See [`audit/NEUTROPENIC_STANDARD.md`](../../audit/NEUTROPENIC_STANDARD.md).

**Neutropenic screen:** ✅ **N-OK (preliminary)** — every fresh ingredient is cooked in the method, or is a sealed canned/pasteurized product; no concern identified under the stated handling. Still needs the care team's approval. *(source: manual (E))*

**Fat screen:** 🟡 **FAT-FREE** (< 0.50 g fat/serving) — estimated **0.35 g total fat** per serving · saturated fat 0.05 g · cholesterol 0.0 mg

| | |
|---|---|
| **Category** | Sides & Salads |
| **Servings** | 1 — 1 portion (whole recipe) |
| **One serving is** | 1/1 of the whole batch (≈ 330 g = total raw/dry ingredient weight ÷ servings — not the cooked weight, since rice and noodles absorb water and simmering evaporates it). Stir well and divide the finished batch equally, splitting solids and liquid evenly; cup sizes are approximate |
| **Proposed by** | Agent C (C16, v6 cooked), C-G5-N |
| **Original source** | recipes/agent-C-v6-cooked-review.json @ bbf11aa, branch arena/73aab475-low-fat-foods |
| **Audited by** | Agent E (auditor), 2026-12-02 |
| **Biggest fat contributors** | 150 g beets (74%), 70 g oranges (24%), 0.1 g thyme (2%) |

## Ingredients

- 150 g beets, raw
- 70 g oranges, raw
- 0.1 g thyme, dried
- 10 g vinegar, cider
- 100 g water, tap

## Method

1. Weigh peeled beet RAW and peeled orange flesh separately. Dice beet and simmer covered in water until tender. Add orange flesh, measured dried thyme and cider vinegar; continue simmering until orange and all seasonings are thoroughly cooked. No raw orange/thyme tossed in afterward.

## Notes

- Clinical status from C (v6): HOLD — joint B/E fat+NFS review and treating oncology team guidance required. C's proposed N-OK is a process-review request, not clearance.
- One whole portion; all listed ingredients are heated in this proposed revision. No raw garnish, cold assembly, transport or shelf-stability clearance. This may be only a small meal component; not a complete daily diet.

## Neutropenic food-safety screen (preliminary)

Verdict: ✅ **N-OK (preliminary)** — every fresh ingredient is cooked in the method, or is a sealed canned/pasteurized product; no concern identified under the stated handling. Still needs the care team's approval.

- C v6 cooked-process method: every fresh ingredient, herb, spice and citrus finisher is heated in the recipe; E checked each step (E9). Raw lime/lemon juice is swapped to bottled pasteurized juice regardless.


Handling rules for this recipe:

- **Water and ice:** some centers require boiled or bottled water; follow the care team.
- **Dried spices and herbs:** add before or during cooking, never sprinkled on after.
- **Fresh produce:** choose whole, unbruised produce (no pre-cut or deli produce); wash under running water before peeling or cutting; scrub firm produce; use clean boards and knives.

## Fat audit (USDA SR28, line by line)

| Ingredient (as you measure it) | Grams in batch | USDA SR28 match (NDB) | Fat g/100 g | Fat in batch (g) |
|---|---:|---|---:|---:|
| 150 g beets, raw | 150.0 | Beets, raw (`11080`) | 0.17 | 0.255 |
| 70 g oranges, raw | 70.0 | Oranges, raw, all commercial varieties (`09200`) | 0.12 | 0.084 |
| 0.1 g thyme, dried | 0.1 | Spices, thyme, dried (`02042`) | 7.43 | 0.007 |
| 10 g vinegar, cider | 10.0 | Vinegar, cider (`02048`) | 0.00 | 0.000 |
| 100 g water, tap | 100.0 | Beverages, water, tap, drinking (`14411`) | 0.00 | 0.000 |
| **Whole batch** | **330** | | | **0.346** |
| **Per serving (÷ 1)** | **≈ 330** | | | **0.346** |

> **What this audit does and does not prove.** Fat values are computed from USDA SR28 per-100 g data multiplied by the gram weight of each ingredient. They are *estimates of real fat*, not lab assays and not chemical proof of zero — virtually every whole food contains a trace of natural fat. Our screening threshold is **< 0.5 g estimated fat per serving**, borrowed from the FDA's fat-free cut-off; passing it does **not** establish eligibility for an FDA nutrient claim (21 CFR 101.62 has further conditions). Anything you add that is not listed (sides, toppings, dippers, bigger portions) adds fat that is **not** included. Brands vary: buy products whose label says **0 g total fat** *and* whose ingredient list contains **no oil, butter, cream, egg yolk, nuts, seeds, coconut, cocoa or chocolate**. This is not medical advice — very high cholesterol needs a clinician; the AHA advises limiting saturated fat rather than eliminating all fat.
