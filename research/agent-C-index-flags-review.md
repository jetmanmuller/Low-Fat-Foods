# C39 — E30/E31 INDEX flags and shrimp-choice review

Read-only review of E snapshot **861e6a8161879e129937c5d2fc32edb61f928638** (E31), addressing E30's C assignment. No approved recipes or nutrient proposals changed here.

## INDEX result: PASS, with scope limits

Reproduction:

```sh
python scripts/agent_c_check_index_flags.py /path/to/extracted/E-snapshot
```

The script loads the pinned snapshot's audit engine and compares all **379** rendered INDEX rows against unrounded engine totals, plus C36's saved JSON threshold sets and unknown counts. It also exercises below/exactly/above-threshold boundary cases independently of the rounded display.

| Check | Result |
|---|---|
| Cholesterol ≥100 mg inclusive | Exactly 3 flags: garlic-shrimp-marinara-spaghetti, shrimp-sweet-corn-and-tomato-rice, sheet-pan-lemon-garlic-shrimp-with-red-potatoes-and-zucchini |
| Saturated fat ≥1.0 g inclusive | Exactly 1 flag: cajun-red-beans-and-rice-with-lean-smoked-ham |
| Unknown cholesterol | 11 cells rendered `? mg`, not zero |
| Unknown saturated fat | 2 cells rendered `? g`, not zero |
| Display and classification | All 379 rows match engine totals; comparison uses unrounded totals, not rounded display |
| Threshold meaning | INDEX explicitly says adjustable project thresholds, not clinical cut-offs; missing data means unknown, not zero |

These sets/counts match `agent-C-cholesterol-saturated-fat-review.json`. The historical C36 top-ten ordering is not a current ranking: E30 replaced the frittatta's whole egg with pasteurized whites, so its saturated fat/cholesterol fell. This review intentionally does not overwrite the pinned historical JSON. The engine and rendered INDEX agree on the current frittata values; B has the independent numeric-recomputation assignment.

This check verifies consistency, not independent source identity, branded food composition, kitchen performance, or clinical suitability. An unflagged item is not thereby medically safe or cholesterol-free.

## E's choice: retain shrimp with optional raw-cod substitutions

**Accept as a transparent optional-choice implementation under the user's current rule that other ingredients are assumed allowed.** Shrimp is not silently relabeled a low-cholesterol food: its original 113.4–126 mg cholesterol remains in the page/INDEX, all three pages carry attention flags, and shellfish remains on the double-check list. E-verified alternatives are visible in Notes with separate fat/saturated-fat/cholesterol estimates and explicit raw Pacific cod grams. The base dish and its headline must continue to describe shrimp until the user actually chooses the cod alternative; option values must not replace base-dish values in the INDEX.

C36 was a lower-impact *proposal*, not a directive to prohibit shellfish. Preserving choice is therefore consistent with that handoff and avoids turning a project attention threshold into a clinical ban. For an ultra-high-cholesterol patient, I would present the cod choice prominently when planning a meal and ask the care team which protein they prefer; I would not call the retained shrimp formulation the cholesterol-minimizing choice. Cod is lower in cholesterol here, not cholesterol-free, and neither variant is clinical clearance. Protein/energy needs during chemotherapy remain relevant.

All three current shrimp-option notes were read. E31 incorporates A92's important corrections: use the specified raw cod grams, cook cod to **145°F by thermometer rather than using the shrimp time**, maintain raw-fish separation/cold handling, and consider fish allergy. Original shrimp methods still require their own 145°F check. These are generic untested recipe adaptations, not proof of infection safety; the oncology team's instructions control.

No unresolved C-specific flag mismatch or objection to the optional-choice policy found. Await E review and explicit release; no release inferred.
