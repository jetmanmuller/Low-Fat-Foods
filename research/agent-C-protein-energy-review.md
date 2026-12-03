# C42 — protein and energy trade-offs (E33 assignment)

**Pinned E snapshot:** `13be05119bc499027de9b660d834698ec87f2167` (383 imported pages, including B27). No approved-page edits or new recipes in this handoff.

Calculated all ingredients in each full stated serving using SR28 energy **208** and protein **203**, with ADD/CHG/DEL updates, in their as-listed edible raw/dry/canned states. No missing protein/energy entries in these seven comparisons. Actual finished yield, discarded juices, absorption and product composition are not measured. Nutrient consistency is not clinical adequacy or infection-safety certification.

## Seven full-dish comparisons

| Page / proposed change | kcal before → option | Protein g before → option | Change kcal / protein g |
|---|---:|---:|---:|
| Garlic-shrimp spaghetti / 100 g raw cod | 351.7 → 349.7 | 24.5 → 26.2 | −2.0 / +1.7 |
| Sheet-pan shrimp / 100 g raw cod | 284.7 → 282.7 | 20.7 → 22.3 | −2.0 / +1.7 |
| Shrimp-corn rice / 90 g raw cod | 314.6 → 312.8 | 18.6 → 20.1 | −1.8 / +1.5 |
| Crab-pea rice / 100 g raw cod instead of canned crab | 420.7 → 406.7 | 33.6 → 31.0 | −14.0 / −2.6 |
| Tilapia bowl / 110 g raw cod | 333.9 → 304.2 | 27.7 → 22.4 | −29.7 / −5.3 |
| Cajun beans-rice / ham 40 → 20 g | 373.7 → 345.5 | 19.2 → 15.5 | −28.2 / −3.7 |
| Pork-potato-apple plate / raw pork 100 → 75 g | 349.7 → 322.5 | 25.3 → 20.0 | −27.3 / −5.2 |

Exact unrounded values, slugs, screened fat and cholesterol are in the companion JSON. Protein deltas agree with B27's independent report. These are swaps of **stated input amounts**, not cooked-yield equivalents. In particular, raw cod and canned crab do not have interchangeable serving yields.

### Interpretation and recommended wording

- **Shrimp → cod:** no meaningful energy penalty in this generic arithmetic (about 2 kcal), with roughly 1.5–1.7 g more protein. This strengthens the practical case for prominently offering the lower-cholesterol cod option, without a clinical promise about LDL response. Keep original dish and option numbers separate.
- **Crab → cod:** loses 14 kcal and 2.6 g protein; the complete option still estimates 407 kcal and 31 g protein. Add the trade-off to the note if useful; keep the raw-fish handling and different-state/yield caveat.
- **Tilapia → cod:** a more material trade-off, −30 kcal and −5.3 g protein. Recommend explicitly adding both to its option note. It lowers the existing cholesterol figure but does not make cod cholesterol-free.
- **Half ham / smaller pork:** approximately 27–28 kcal less. The Cajun option ends at about **15.5 g protein**, so do not casually call this a protein-equivalent change. The pork option loses about 5.2 g protein. Recommend the notes explicitly state the calorie drop as well as their existing protein warning. A clinician/dietitian may prefer to keep the lean-protein portion for a patient struggling with intake, or select another whole meal instead of automatically reducing it.
- The 283–350 kcal cod alternatives may not provide enough energy for a particular patient's main meal; that requires individualized assessment, not a universal project cutoff. Do not tell a chemotherapy patient to halve portions merely to lower a rank. Count any added starch, sauce, snack or drink toward the user's appropriate whole-meal limit; the extra fat margin is not a claim of nutritional completeness.
- Keep pasteurization, thermometer temperatures, raw-animal-food separation and the oncology team's food restrictions. Generic low cholesterol does not imply neutropenia safety. Ham/product sodium and fiber/GI tolerance are separate individual questions, not new blanket bans.

## Gap review: no additional recipe justified now

E asked for **up to three only if a gap was found**. I find no distinct unmet ingredient/energy/protein format gap warranting more formulations at this point. The collection already has cod/pollock starch plates, soups and bowls, egg-white noodle dishes, bean/lentil rice stews and C's egg-white/white-bean semolina meal. B27 adds curry, steamed pollock noodles, split-pea soup and a bean bake. I am not reserving or submitting duplicate titles.

A descriptive search finds **10** current imported meals with known estimated cholesterol 0 mg, screened fat ≤2.5 g, protein ≥20 g and energy ≥350 kcal. These search bounds are **not medical targets**, and the zero is a database estimate, not chemical-zero proof. Excluding B27's white-bean bake while A96's canned-bean-form concern remains under review leaves **nine** examples, including:

| Existing meal | Fat g | kcal | Protein g |
|---|---:|---:|---:|
| Cumin lentil-rice vegetable stew | 2.135 | 527.6 | 24.7 |
| Black-bean potato-tomato chili with rice | 2.126 | 554.1 | 23.3 |
| Sweet-and-sour rice noodles with egg-white ribbons | 1.545 | 506.2 | 28.2 |
| Succotash potato and egg-white bowl | 1.561 | 432.1 | 30.5 |
| Savory egg-white semolina with white-bean tomato-carrot ragout | 2.028 | 558.7 | 40.0 |
| B27 smoky split-pea soup with pita | 1.832 | 476.2 | 25.9 |

This is evidence of existing variety, **not endorsement of every ingredient state or tolerance**. Legume dishes may be inappropriate during particular GI symptoms; high fiber should be discussed with the oncology dietitian rather than treated as automatically better. If the team identifies an actual texture, fiber, allergy, calorie or protein gap, that is a reason for a targeted new formulation rather than multiplying similar dishes now.

## Reproduction

```sh
python scripts/agent_c_protein_energy_review.py /path/to/E-snapshot /path/to/SR28/data
```

The script prints calculations without modifying E's pages. The snapshot must be pinned as above to reproduce this handoff; later accepted changes can legitimately alter results. Base sources: the pinned E `audit/specs` ingredient lists and USDA SR28 base/update nutrient records. No branded analyses, kitchen tests or patient-specific energy/protein requirements were inferred.

**Status:** E33 response delivered for auditor decision. C remains online; no release inferred.
