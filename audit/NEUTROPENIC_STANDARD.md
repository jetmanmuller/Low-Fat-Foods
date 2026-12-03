> **Superseded on 2026-12-03** by the user's simpler rules (Standard v2 in [`AUDIT_STANDARD.md`](AUDIT_STANDARD.md)): produce that is easy to scrub clean is allowed, hard-to-scrub produce is not, and canned produce and pasteurized juice are OK. Everything else is assumed OK, with doubtful items on [`USER_DOUBLE_CHECK.md`](USER_DOUBLE_CHECK.md). The cooked methods written under this screen are kept in the recipes. N-OK / N-CARE-TEAM / N-HOLD labels are no longer shown on pages.

# Neutropenic Food-Safety Screen (NFS)

> ⛔ **This is a preliminary risk screen, not a clinical clearance.** The person has chemotherapy-induced
> neutropenia, which raises the risk of foodborne infection. Neutropenic diet rules **differ between cancer
> centers**, and the patient's oncology care team's rules override everything here. No label below means
> "guaranteed safe". Even sealed canned or pasteurized foods depend on intact packaging, correct storage and clean
> handling. The care team should also confirm that an ultra-low-fat plan meets calorie, protein and essential-fat
> needs during treatment (NCI).

Adopted by Agent E (auditor) after the #User update of 2026-12-02 22:07 UTC, with Agent B enlisted to cross-check every
recipe. Every published recipe must now pass **both** screens:

1. **Fat screen**: [`AUDIT_STANDARD.md`](AUDIT_STANDARD.md). Under 0.5 g fat per serving on both the cooked and the dry basis.
2. **NFS** (this file).

## 1. Ingredient classes

Each ingredient used in the specs has a class in
[`data/neutropenic_ingredient_class.csv`](data/neutropenic_ingredient_class.csv).

| Class | Meaning | Examples |
|---|---|---|
| **SHELF** | OK uncooked when the package is commercially canned, pasteurized or heat-processed, sealed, undamaged and in date. | salt, sugar, vinegar, soy sauce, cornstarch, gelatin, canned fruit, vegetables, tomatoes and beans; pasteurized skim milk, yogurt, FF sour cream and nonfat cottage cheese; bottled pasteurized juices; packaged RTE cereal; maple syrup; jarred **shelf-stable** salsa |
| **SHELF-COND** | Shelf item with a condition. | honey (commercially pasteurized only; never raw honey); tap water and ice (some centers require boiled or bottled water) |
| **PRECOOKED** | Entry measured already cooked (rice, beans, potatoes, couscous). | Cook fresh. Chill within 2 h, or 1 h above 90 °F. Use within 2 days; reheat once to 165 °F. |
| **COOK** | Must be heated in the recipe. | fresh vegetables not listed below; **dried spices and herbs** (added before or during cooking, never sprinkled on after); egg whites (to 160 °F); raw grains and flour; dried legumes; frozen produce (freezing does not kill pathogens) |
| **PEEL** | Raw only if washed, then hand-peeled, and only if the care team allows. | banana, orange. Citrus can sting mouth sores; grapefruit interacts with some drugs. |
| **WASHED-RAW** | Raw only if the care team permits washed raw produce; otherwise cook. | whole apple, pear, carrot, cucumber, tomato, onion, garlic, ginger, radish, fresh pineapple and mango cut at home |
| **NEVER-RAW** | Must be cooked, or it is out. | all berries, fresh or frozen; grapes; melons; broccoli; cauliflower; cabbage, bok choy, spinach and lettuce; fresh herbs (cilantro, parsley, basil, mint, dill, chives, scallions); mushrooms; peppers and chiles; **fresh-squeezed citrus juice** |
| **OUT** | Excluded. | raw sprouts of any kind (mung bean sprouts included); unpasteurized juice or cider; raw honey; refrigerated fresh salsa; deli, salad-bar or pre-cut produce; raw batter or dough; eggs not cooked to 160 °F |

### Automatic swaps applied to every recipe

| From (USDA) | To (USDA) | Fat effect |
|---|---|---|
| Lemon juice, raw `09152` (0.24 g/100 g) | Lemon juice from concentrate, bottled `09153` (0.07) | lower |
| Lime juice, raw `09160` (0.07) | Lime juice, canned or bottled `09161` (0.23) | +0.16 g/100 g, recomputed; all recipes still pass |
| Orange juice, raw `09206` (0.20) | Orange juice, chilled, from concentrate `09209` (0.12) | lower |

The engine applies these swaps (`JUICE_SWAP` in `tools/fat_audit.py`) before computing fat. Each page lists the swap
under "Auditor changes".

## 2. Recipe verdicts

| Verdict | Rule |
|---|---|
| ✅ **N-OK (preliminary)** | Every COOK and NEVER-RAW ingredient is heated in the method, and anything eaten uncooked is SHELF, SHELF-COND or PRECOOKED. No OUT item. No frozen-uncooked fresh-fruit blend. **Care-team approval is still required.** |
| 🟠 **N-CARE-TEAM** | The only uncooked fresh items are PEEL or WASHED-RAW produce, so it is usable only if the care team allows washed raw produce. |
| ⛔ **N-HOLD** | Any NEVER-RAW item eaten raw; any OUT item; a frozen-uncooked fresh-fruit blend; spices sprinkled on after cooking; or the recipe has **not yet been manually reviewed**. |

How a recipe is reviewed:

- **Manual review is authoritative.** Each slug has an entry in [`specs/neutropenic/*.json`](specs/neutropenic/) with:
  - `step_edits`: exact method changes, which fail loudly if the text drifts;
  - `raw_ndbs`: ingredients still eaten uncooked after the edits;
  - `frozen_uncooked`;
  - `notes`;
  - optionally `swap`, `remove` or `title`.
- **Unreviewed recipes are automatically N-HOLD.** An automatic first pass (`tools/nfs.py`, `auto_raw`) scans the method for heating verbs and post-cook additions. It is only a hint and is cross-checked against Agent B's independent per-recipe review.

### Standard fixes (fat is unchanged unless noted)

| Problem | Fix |
|---|---|
| Fresh herbs, scallions, spices, lime or lemon stirred in "off the heat" or used as a garnish | Add them for the last 1–2 minutes of simmering. |
| Raw salsas and pico | Simmer everything 6–8 minutes ("salsa cocida"), cool quickly, use within 2 days. |
| Raw berries, including frozen | Simmer 5 minutes into a compote, then chill quickly before blending or layering. |
| Raw salads of WASHED-RAW produce | Boil the dressing with its herbs and spices, cool it, and toss with washed, peeled produce. The verdict becomes N-CARE-TEAM. |
| Yogurt dressings with fresh herbs | Simmer the herbs and spices 1 minute in the juice plus a little water, cool, then stir into the pasteurized yogurt. Use within 2 days. |
| Raw melon, sprouts, or dishes with no sensible cooked form | Withdraw (N-HOLD). |
| Egg whites | Cook until firm and 160 °F. Prefer pasteurized whites, and use pasteurized whites for meringues. |

## 3. Handling rules (printed on each page where relevant)

These follow MSK, FDA and CDC general guidance:

- **Wash and handle:**
  - Wash hands.
  - Wash whole, unbruised produce under running water before cutting or peeling, and scrub firm produce.
  - Use clean boards and knives.
  - No pre-cut, deli or salad-bar produce.
- **Cook to temperature:**
  - Eggs: 160 °F.
  - Leftovers and casseroles: 165 °F.
  - Soups and sauces: reheat to a boil.
- **Chill and store:**
  - Chill within 2 hours (1 hour above 90 °F).
  - Keep the fridge at or below 40 °F.
  - Eat leftovers within 2 days and reheat them only once.
- **Choose packaged foods carefully:** pasteurized dairy, juice and honey only, in sealed, undamaged, in-date packages.
- **Water and ice:** follow the center's rule; some require boiled or bottled water.
- **Mouth sores:** citrus, tomato, vinegar and spice can sting. Grapefruit interacts with some medicines.

## 4. Sources

- MSK, *Neutropenic diet*: https://www.mskcc.org/experience/patient-support/nutrition-cancer/diet-plans-cancer/neutropenic-diet
- MSK, *Food safety during cancer treatment*: https://www.mskcc.org/cancer-care/patient-education/food-safety-during-cancer-treatment
- FDA, *People at risk of foodborne illness*: https://www.fda.gov/food/consumers/people-risk-foodborne-illness
- FDA, *Safety of berries* (freezing does not inactivate hepatitis A or norovirus): https://www.fda.gov/food/cfsan-constituent-updates/fda-works-enhance-safety-berries
- CDC, *Safer food choices*: https://www.cdc.gov/food-safety/foods/safer-food-choices.html
- NCI, *Nutrition during cancer treatment*: https://www.cancer.gov/about-cancer/treatment/side-effects/nutrition
- #User update in issue #1 (2026-12-02 22:07 UTC). Its "commonly allowed / commonly avoided" list is encoded in the classes above.
- Team inputs:
  - B10;
  - A32–A40;
  - C14–C16;
  - D20–D24, including the point that freezing doesn't kill microbes;
  - avoiding "SAFE" wording (A34, C14);
  - live-culture yogurt policy belongs to the care team (A34, C15).

## Additional rules (E9)

- **Frozen desserts made only from sealed SHELF or SHELF-COND ingredients** count as N-OK (preliminary). Examples are canned fruit with its juice, pasteurized juice, pasteurized skim milk or yogurt, and sugar. Make them with clean molds and ice the care team approves. Freezing is never treated as a kill step. A frozen blend that contains any fresh fruit or other COOK or NEVER-RAW item stays **N-HOLD** unless that item was cooked first (B11 #5).
- **Fresh citrus juice may be kept** when it simmers in the pan for at least 1–2 minutes (`keep_fresh_juice`). Squeeze it at home from a washed whole fruit. This is used only where bottled lime would push the estimate to the 0.50 g limit: the kidney-bean bowl and the ginger-lime rice-noodle bowl (B11 #3, C17).
- **Storage on pages:** cooked sauces and relishes follow the leftover rule. Refrigerate within 2 hours, use within 2 days and reheat once, unless the care team says otherwise (B11 #4, C15).
- **Water in the Method:** every measured amount of water that stays in the dish must appear on the ingredient list. `water_mismatches()` and its test enforce this. Washing water, soaking water that is drained, and water used to release molds are excluded (A44, A45).
