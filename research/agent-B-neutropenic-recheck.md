# Agent B: neutropenic food-safety recheck of all approved recipes (E6 task)

Source: auditor E's `approved-recipes/` at `364697f` @ **364697f** (196 pages). Machine-readable version: [`data/agent-B-neutropenic-handling.json`](data/agent-B-neutropenic-handling.json).
Generator: `scripts/agent_b_nfs_handling.py`. Hand annotations: `scripts/agent_b_nfs_annotations.py`.

> ⚠️ **This is screening for the oncology team, not a safety clearance.** Neutropenic-diet rules differ between
> cancer centers (e.g. MSK allows some washed raw produce; others don't), and the patient's care team overrides
> everything here. Even N-OK dishes need safe handling:
> - wash hands and produce under running water
> - use separate boards
> - cook eggs to 160 °F
> - chill within 1–2 h
> - eat leftovers within the care team's limit (often 24–48 h), reheated to 165 °F
> - no buffets, deli counters or pre-cut produce
> - check the dates on dairy
>
> Citrus, tomato and spice can hurt mouth sores, and grapefruit interacts with some drugs.

**Method.** B read every Method step on every page:
- An ingredient counts as raw when its step does not say it is heated (E6 rule).
- Classes are E6's: SHELF, COOK, PEEL, WASHED-RAW, NEVER-RAW, OUT. COOKED-STATE is added for USDA
  entries that are already cooked (cooked rice, beans, noodles, baked potato).
- Verdicts are E6's: N-OK, N-CARE-TEAM, N-HOLD.
- Black pepper and other dried spices stirred in off the heat count as holds. Pepper has caused Salmonella outbreaks.

**B's proposed refinement for E to rule on.** A frozen dish whose *every* input is SHELF is marked
`frozen_shelf_only` and proposed N-OK. Examples: pasteurized juice and water granita; canned peaches and
pasteurized yogurt pops. Freezing adds no raw produce. E6's rule would hold these; E decides.

| Proposed NFS | Recipes |
|---|---:|
| N-OK | 53 |
| N-CARE-TEAM | 1 |
| N-HOLD | 142 |

**If every proposed fix is applied** (B's estimate; fixes still need E's fat re-audit):

| After fix | Recipes |
|---|---:|
| N-OK | 175 |
| N-CARE-TEAM | 14 |
| WITHDRAW | 7 |

### Why recipes are held (count of recipes per reason)

| Reason | Recipes |
|---|---:|
| dried spice/herb added after cooking or uncooked | 60 |
| raw NEVER-RAW: Lime juice | 35 |
| frozen-uncooked blend with non-SHELF input | 23 |
| raw NEVER-RAW: Lemon juice | 22 |
| raw NEVER-RAW: Strawberries | 12 |
| raw NEVER-RAW: Coriander (cilantro) leaves | 11 |
| raw NEVER-RAW: Onions, spring or scallions (includes tops and bulb) | 10 |
| raw NEVER-RAW: Dill weed | 8 |
| raw NEVER-RAW: Parsley | 8 |
| raw NEVER-RAW: Spearmint | 7 |
| raw NEVER-RAW: Basil | 7 |
| raw COOK: Lemon peel | 5 |
| raw NEVER-RAW: Peppers, jalapeno | 5 |
| raw NEVER-RAW: Chives | 5 |
| raw COOK: Pineapple | 4 |
| raw NEVER-RAW: Watermelon | 4 |
| egg 160 °F not verified | 3 |
| raw NEVER-RAW: Melons, cantaloupe | 2 |
| raw COOK: Mangos | 2 |
| raw NEVER-RAW: Orange juice | 2 |
| room-temperature standing of cut produce for 1 h | 2 |
| raw COOK: Squash, summer | 2 |
| raw NEVER-RAW: Peppers, sweet | 2 |
| blend use note does not require cooking | 2 |
| raw NEVER-RAW: Cabbage | 2 |
| raw COOK: Raisins | 1 |
| meringue: oncology approval (D21) | 1 |
| sprouts are OUT even when cooked | 1 |
| raw COOK: Orange peel | 1 |
| raw NEVER-RAW: Cranberries | 1 |
| raw NEVER-RAW: Peppers, hot chili | 1 |
| blend use note includes uncooked foods | 1 |
| use note does not say the beans are heated | 1 |
| raw COOK: Beets | 1 |
| raw COOK: Celery | 1 |
| raw COOK: Radishes | 1 |
| raw-vegetable dippers are recommended | 1 |
| raw COOK: Grapes | 1 |
| raw NEVER-RAW: Melons, honeydew | 1 |
| raw NEVER-RAW: Spinach | 1 |
| raw OUT: Mung beans | 1 |

### Cross-check against E's NFS-edited pages @ c5afa57

E's final verdicts: N-CARE-TEAM 11, N-HOLD 6, N-OK 176, REPLACED 3. Of the 193 pages still present, B's after-fix estimate and E's verdict agree on **189**. E removed 3 pages and replaced them with cooked variants (apple-spearmint-lime-slush → cooked-apple-spearmint-lime-cup; orange-carrot-ginger-cooler → cooked-orange-carrot-ginger-puree; cucumber-radish-spearmint-crunch → cooked-cucumber-radish-spearmint-side). B checked those variants in [`agent-B-new-pages-nfs-crosscheck.md`](agent-B-new-pages-nfs-crosscheck.md) and agrees they are N-OK.

| Recipe | E verdict | B after-fix | Comment |
|---|---|---|---|
| egg-white-crepes-strawberries | N-CARE-TEAM | N-OK | E @a8e22c4: thin crêpes can't be probed for 160 °F (A41) → care team. B accepts. The headline still says 'washed and peeled raw produce'; the real reason is the egg temperature (same point as D27 on the meringue) |
| cranberry-orange-relish | N-OK | WITHDRAW | E turned it into a cooked relish → N-OK accepted; storage '1 week' still needs the care-team rule |
| green-chile-cucumber-salsa-verde | N-OK | N-CARE-TEAM | E simmers the cucumber too → N-OK accepted |
| orange-thyme-beets | N-OK | N-CARE-TEAM | E simmers the orange 2 min → N-OK accepted |

### Follow-ups for E (from reading the edited pages)

- **pear-cinnamon-breakfast-couscous**: PAGE BUG still present: Method says 'weigh 150 g AFTER cooking' but the audited line is 110 g. At 150 g the dry-basis check is 0.54 g (FAIL). Change the Method to 110 g, or import C13's 40 g DRY version.
- **spice-blend-cinnamon-ginger / spice-blend-garlic-herb / spice-blend-lemon-pepper / spice-blend-taco**: Use notes are unchanged ('Use in Cream of Rice, applesauce…', '2 tsp per cup of beans') yet the pages show N-OK. E's own rule is that dried spices must be cooked in. The notes should say 'add before or during cooking only; never sprinkle on finished or uncooked food'; for taco, 'simmer with the beans ≥5 min'.
- **kidney-bean-sweet-potato-bowl (0.492) / ginger-lime-rice-noodle-vegetable-bowl (dry basis 0.499)**: The bottled-lime swap (09161, 0.23) pushed these to the edge of 0.5. Cooking the fresh lime in the pan 1–2 min meets NEVER-RAW and keeps fat at 0.480 / 0.483 (C17 makes the same point). Prefer that here.
- **lemon-meringue-kisses**: Shown N-OK, but 160 °F is never verified (bake time and dryness only), as D26 also says. B proposes N-CARE-TEAM: pasteurized whites plus oncology approval, or HOLD.
- **cranberry-orange-relish / homemade-ketchup / molasses-tomato-bbq-sauce**: Storage still says 1 week / 3 weeks / 2 weeks. Replace it with the care team's leftover rule (MSK: about 2 days for prepared foods), or 'ask the care team'.
- **frozen SHELF-only dishes (peach-yogurt pops, peach-milk slush, Concord granita, coffee granita)**: B agrees with E's N-OK, because every input is SHELF. Please record that as an explicit rule in NEUTROPENIC_STANDARD, since E6's text says frozen-uncooked fruit blends → N-HOLD.

## breakfast

| Recipe | NFS now | Raw / post-cook items | Minimal fix | After fix | Fat now → after juice swap |
|---|---|---|---|---|---|
| Apple Skim-Milk Semolina Porridge | **N-HOLD** | 02010 Spices (COOK, post) | whisk the cinnamon in with the semolina so it cooks the full 5–10 min | N-OK | 0.482 |
| Cream of Rice Apple-Cinnamon Bowl | **N-HOLD** | 09003 Apples (WASHED-RAW, post), 02010 Spices (COOK, post) | simmer the diced apple and cinnamon in the cereal water (or microwave with 1 Tbsp water 2 min until tender) before cooking the Cream of Rice; skim milk and maple added after are SHELF | N-OK | 0.414 |
| Cream of Rice with Peaches & Cinnamon | **N-HOLD** | 02010 Spices (COOK, post) | cook the cinnamon into the Cream of Rice; use brown sugar (drop the 'or honey' option, or require commercial pasteurized honey) | N-OK | 0.370 |
| Egg-White Crêpes with Strawberries | **N-HOLD** | 09316 Strawberries (NEVER-RAW, post) | simmer the strawberries with the 1 tsp sugar and 2 Tbsp water 5 min into a compote, cool, then fill (or use canned fruit); cook each crêpe until no wet batter remains | N-OK | 0.441 |
| Egg-White Garden Scramble | **N-HOLD** | 11529 Tomatoes (WASHED-RAW, post) · egg: unverified | cook whites until firm with no liquid left (160 °F); add the tomato with the spinach so it cooks; salsa must be shelf-stable jarred (or warm it in the pan 1 min) · Label: shelf-stable jarred salsa only (never refrigerated fresh/deli salsa); refrigerate after opening | N-OK | 0.426 |
| Malt-O-Meal with Pears & Maple | **N-HOLD** | 02010 Spices (COOK, post) | cook the cinnamon into the Malt-O-Meal | N-OK | 0.313 |
| Maple-Cinnamon Breakfast Sweet Potato | **N-HOLD** | 02010 Spices (COOK, post) | split the potato, sprinkle the cinnamon on and return to the oven/microwave 2 min before adding yogurt and maple · Label: pasteurized; live-culture policy per care team | N-OK | 0.345 |
| Peach-Cinnamon Nonfat Cottage Cheese Bowl | **N-HOLD** | 02010 Spices (COOK, post) | microwave or simmer the peaches with the cinnamon 2 min, cool if wanted, then spoon over the cottage cheese | N-OK | 0.258 |
| Pineapple-Strawberry Yogurt Cup | **N-HOLD** | 09266 Pineapple (COOK, post), 09318 Strawberries (NEVER-RAW, post), 19296 Honey (SHELF*, post), 02010 Spices (COOK, post) | swap fresh pineapple for canned pineapple in juice (09268); simmer the strawberries 5 min into a compote with the cinnamon, cool (or use canned peaches); label: commercial (heat-treated/pasteurized) honey only — never raw/unfiltered honey · Label: commercial pasteurized honey only (raw/unfiltered honey is OUT); pasteurized; live-culture policy per care team | N-OK | 0.383 |
| Potato, Pepper & Egg-White Breakfast Hash | **N-HOLD** | 02028 Spices (COOK, post) · egg: unverified | add the smoked paprika with the onion and pepper in step 2; cook whites until firm (160 °F) | N-OK | 0.454 |
| Potato-Tomato Egg-White Hash | **N-HOLD** | 02030 Spices (COOK, post) | add the pepper with the onion | N-OK | 0.452 |
| Savory Rice Congee (Jook) with Ginger & Scallion | **N-HOLD** | 11291 Onions (NEVER-RAW, post) | simmer the scallions in the congee for the last 2 min (shoyu/salt are SHELF) | N-OK | 0.297 |
| Spinach-Tomato Egg White Scramble | **N-HOLD** | 09160 Lime juice (NEVER-RAW, post), 11165 Coriander (cilantro) leaves (NEVER-RAW, post), 02030 Spices (COOK, post) | add the cilantro and pepper with the spinach in step 2; use commercially pasteurized bottled lime juice (09161) instead of fresh-squeezed (or cook it in step 2) | N-OK | 0.412 → 0.424 |
| Tomato-Nest Egg Whites (single serving) | **N-HOLD** | 02030 Spices (COOK, post) | add the pepper to the tomatoes while they simmer | N-OK | 0.475 |
| Baked Veggie Egg-White Cups | **N-OK** | — | — | N-OK | 0.205 |
| Oven Hash Browns (no oil) | **N-OK** | — | — | N-OK | 0.183 |
| Pear-Cinnamon Breakfast Couscous | **N-OK** | — | — | N-OK | 0.400 |
| Warm Apple & Skim-Milk Bowl | **N-OK** | 19296 Honey (SHELF*, post) | label: commercial (heat-treated/pasteurized) honey only — never raw/unfiltered honey · Label: commercial pasteurized honey only (raw/unfiltered honey is OUT) | N-OK | 0.302 |

## desserts

| Recipe | NFS now | Raw / post-cook items | Minimal fix | After fix | Fat now → after juice swap |
|---|---|---|---|---|---|
| Banana-Strawberry 'Nice Cream' | **N-HOLD** | 09040 Bananas (PEEL), 09318 Strawberries (NEVER-RAW) · frozen-uncooked | swap the strawberries for canned peaches/pears in juice (or a cooked, cooled compote); bananas washed then hand-peeled (PEEL); still a frozen-uncooked banana blend → care-team call | N-CARE-TEAM | 0.309 |
| Cantaloupe-Lime Sorbet | **N-HOLD** | 09181 Melons (NEVER-RAW), 09160 Lime juice (NEVER-RAW), 19296 Honey (SHELF*) · frozen-uncooked | no minimal fix (melon can't be cooked into a sorbet): withdraw for neutropenia; replace with a canned-fruit sorbet (drained canned peaches/pears + bottled lime) · Label: commercial pasteurized honey only (raw/unfiltered honey is OUT) | WITHDRAW | 0.231 |
| Cinnamon-Raisin Skim-Milk Rice Pudding | **N-HOLD** | 09298 Raisins (COOK, post), 02010 Spices (COOK, post) | add the raisins and cinnamon at the start of the 25-min simmer; vanilla off the heat is fine (SHELF) | N-OK | 0.223 |
| Grape-Lemon Layered Pops | **N-HOLD** | 09152 Lemon juice (NEVER-RAW) · frozen-uncooked | use commercially pasteurized bottled lemon juice (09153) instead of fresh-squeezed (= D23 #3; then every input is SHELF) · Label: potable water; bottled/boiled water and commercial ice if the care team requires | N-OK | 0.058 → 0.054 |
| Lemon Yogurt Chiffon (sugar-free gelatin) | **N-HOLD** | 09152 Lemon juice (NEVER-RAW, post), 09156 Lemon peel (COOK, post) | use commercially pasteurized bottled lemon juice (09153) instead of fresh-squeezed; simmer the zest in the water 1 min before dissolving the gelatin (or omit the zest); yogurt is SHELF · Label: pasteurized; live-culture policy per care team | N-OK | 0.121 → 0.115 |
| Mango-Pineapple Sorbet | **N-HOLD** | 09176 Mangos (COOK), 09266 Pineapple (COOK), 09160 Lime juice (NEVER-RAW), 19296 Honey (SHELF*) · frozen-uncooked | use canned mango and canned pineapple in juice, drained and frozen; use commercially pasteurized bottled lime juice (09161) instead of fresh-squeezed; label: commercial (heat-treated/pasteurized) honey only — never raw/unfiltered honey (then every input is SHELF) · Label: commercial pasteurized honey only (raw/unfiltered honey is OUT) | N-OK | 0.368 → 0.380 |
| Old-Fashioned Lemon Ice | **N-HOLD** | 09152 Lemon juice (NEVER-RAW, post) · frozen-uncooked | use commercially pasteurized bottled lemon juice (09153) instead of fresh-squeezed (then every input is SHELF), or add the juice to the warm syrup and bring it to a boil | N-OK | 0.024 → 0.007 |
| Orange 'Creamsicle' Yogurt Pops | **N-HOLD** | 09206 Orange juice (NEVER-RAW), 19296 Honey (SHELF*) · frozen-uncooked | use commercially pasteurized chilled orange juice (09209) instead of fresh-squeezed; label: commercial (heat-treated/pasteurized) honey only — never raw/unfiltered honey (then every input is SHELF) · Label: commercial pasteurized honey only (raw/unfiltered honey is OUT); pasteurized; live-culture policy per care team | N-OK | 0.119 → 0.086 |
| Peach-Strawberry Ice | **N-HOLD** | 09316 Strawberries (NEVER-RAW) · frozen-uncooked | D23 #1: simmer the peaches, strawberries and water together ≥5 min, cool fast, then blend and freeze · Label: potable water; bottled/boiled water and commercial ice if the care team requires | N-OK | 0.107 |
| Pineapple-Lime 'Whip' (soft-serve style) | **N-HOLD** | 09266 Pineapple (COOK), 09160 Lime juice (NEVER-RAW) · frozen-uncooked | use canned pineapple in juice, drained and frozen; use commercially pasteurized bottled lime juice (09161) instead of fresh-squeezed (then every input is SHELF) | N-OK | 0.152 → 0.160 |
| Strawberry Milk Gelatin | **N-HOLD** | 09316 Strawberries (NEVER-RAW, post) | simmer the chopped strawberries in the 60 g hot water 3–5 min, then dissolve the gelatin in it (or use canned fruit) | N-OK | 0.149 |
| Strawberry Skim-Yogurt Freezer Bark | **N-HOLD** | 19296 Honey (SHELF*), 09316 Strawberries (NEVER-RAW) · frozen-uncooked | replace the raw strawberries with well-drained canned peaches or a cooked, cooled strawberry compote; label: commercial (heat-treated/pasteurized) honey only — never raw/unfiltered honey · Label: commercial pasteurized honey only (raw/unfiltered honey is OUT); pasteurized; live-culture policy per care team | N-OK | 0.167 |
| Strawberry-Milk Pops | **N-HOLD** | 09316 Strawberries (NEVER-RAW), 19296 Honey (SHELF*) · frozen-uncooked | D23 #2: cook the strawberries with 30 g water, cool, blend with the milk; 20 g sugar replaces the honey · Label: commercial pasteurized honey only (raw/unfiltered honey is OUT) | N-OK | 0.138 |
| Vanilla Meringue Kisses | **N-HOLD** | — · egg: meringue | use pasteurized egg whites; bake until completely dry (internal >160 °F); oncology approval for meringue (D21) | N-CARE-TEAM | 0.019 |
| Watermelon-Lime Granita | **N-HOLD** | 09326 Watermelon (NEVER-RAW), 09160 Lime juice (NEVER-RAW) · frozen-uncooked | no minimal fix (raw melon): withdraw; replace with Concord-grape or bottled-juice granita | WITHDRAW | 0.153 |
| Watermelon-Lime Ice | **N-HOLD** | 09326 Watermelon (NEVER-RAW), 09160 Lime juice (NEVER-RAW) · frozen-uncooked | no minimal fix (raw melon): withdraw; replace with Concord-grape or bottled-juice granita · Label: potable water; bottled/boiled water and commercial ice if the care team requires | WITHDRAW | 0.116 |
| Angel Food Cake (boxed mix) with Warm Berry Compote | **N-OK** | — | — · Note: cool the compote quickly and refrigerate | N-OK | 0.276 |
| Apple-Pineapple Bake | **N-OK** | — | — | N-OK | 0.137 |
| Cinnamon Baked Apples | **N-OK** | — | — | N-OK | 0.222 |
| Cinnamon-Poached Pears | **N-OK** | — | — | N-OK | 0.112 |
| Coffee Granita | **N-OK** | — | — · Note: coffee is brewed hot and sugar dissolved hot, then frozen: no raw input | N-OK | 0.024 |
| Concord Grape Gelatin | **N-OK** | — | — · Note: bottled pasteurized juice added to hot gelatin | N-OK | 0.084 |
| Concord Grape Granita | **N-OK** | — · frozen-uncooked (SHELF-only) | — · Label: potable water; bottled/boiled water and commercial ice if the care team requires · Note: frozen but every input is SHELF (pasteurized 100% juice + potable water); clean pan/fork | N-OK | 0.082 |
| Cranberry-Orange Compote | **N-OK** | — | — | N-OK | 0.113 |
| Crustless Pumpkin Pie (no yolk, no cream) | **N-OK** | — | — · Note: bake until a knife comes out clean (centre ≥160 °F) | N-OK | 0.277 |
| Fat-Free Vanilla 'Sundae' with Warm Pineapple-Ginger Sauce | **N-OK** | — | — · Label: sealed commercial carton, not soft-serve · Note: commercial FF ice cream from a sealed carton (no soft-serve machine) | N-OK | 0.056 |
| Peach-Blueberry Crisp with Corn-Flake Topping (no butter) | **N-OK** | — | — | N-OK | 0.138 |
| Peach-Cinnamon Compote | **N-OK** | — | — | N-OK | 0.033 |
| Peach-Yogurt Ice Pops | **N-OK** | — · frozen-uncooked (SHELF-only) | — · Label: pasteurized; live-culture policy per care team · Note: frozen but every input is SHELF (sealed canned fruit cup + pasteurized Greek yogurt) | N-OK | 0.212 |
| Skim-Milk Vanilla Pudding | **N-OK** | — | — | N-OK | 0.101 |
| Small Angel Food Cake (from scratch) | **N-OK** | — | — | N-OK | 0.149 |
| Stovetop Skim-Milk Tapioca Pudding (no yolk) | **N-OK** | — | — | N-OK | 0.128 |

## drinks

| Recipe | NFS now | Raw / post-cook items | Minimal fix | After fix | Fat now → after juice swap |
|---|---|---|---|---|---|
| Apple-Spearmint Lime Slush | **N-HOLD** | 09003 Apples (WASHED-RAW), 02065 Spearmint (NEVER-RAW), 09160 Lime juice (NEVER-RAW) · frozen-uncooked | replace the raw apple with unsweetened applesauce or bottled apple juice (SHELF); steep the mint in boiling water 2 min, strain, chill (or omit it); use commercially pasteurized bottled lime juice (09161) instead of fresh-squeezed; use commercially made ice or boiled-and-cooled water · Label: potable water; bottled/boiled water and commercial ice if the care team requires | N-OK | 0.184 → 0.200 |
| Cucumber-Mint-Lime Agua Fresca | **N-HOLD** | 11206 Cucumber (WASHED-RAW), 02065 Spearmint (NEVER-RAW), 09160 Lime juice (NEVER-RAW) · frozen-uncooked | simmer the mint with the sugar in 1 cup of the water 2 min, strain, cool; use commercially pasteurized bottled lime juice (09161) instead of fresh-squeezed; cucumber washed and peeled (WASHED-RAW → care team) · Label: potable water; bottled/boiled water and commercial ice if the care team requires | N-CARE-TEAM | 0.108 → 0.122 |
| Fresh Strawberry Lemonade | **N-HOLD** | 09316 Strawberries (NEVER-RAW), 09152 Lemon juice (NEVER-RAW) · frozen-uncooked | simmer the strawberries with the sugar and 1 cup water 5 min, strain, cool; use commercially pasteurized bottled lemon juice (09153) instead of fresh-squeezed · Label: potable water; bottled/boiled water and commercial ice if the care team requires | N-OK | 0.124 → 0.090 |
| Ginger-Maple Switchel | **N-HOLD** | 09152 Lemon juice (NEVER-RAW), 11216 Ginger root (WASHED-RAW) · frozen-uncooked | simmer the ginger in 1 cup of the water 5 min, strain, cool; use commercially pasteurized bottled lemon juice (09153) instead of fresh-squeezed · Label: potable water; bottled/boiled water and commercial ice if the care team requires | N-OK | 0.046 → 0.033 |
| Iced Citrus Black-Tea Cooler | **N-HOLD** | 09206 Orange juice (NEVER-RAW), 09152 Lemon juice (NEVER-RAW), 19296 Honey (SHELF*) · frozen-uncooked | use commercially pasteurized bottled lemon juice (09153) instead of fresh-squeezed; use commercially pasteurized chilled orange juice (09209) instead of fresh-squeezed; dissolve the honey in the hot tea; label: commercial (heat-treated/pasteurized) honey only — never raw/unfiltered honey · Label: commercial pasteurized honey only (raw/unfiltered honey is OUT) | N-OK | 0.049 → 0.024 |
| Skim 'Eggnog' (yolk-free, cooked) | **N-HOLD** | 02010 Spices (COOK, post), 02025 Spices (COOK, post) | whisk the cinnamon and nutmeg into the milk before heating to 160 °F; vanilla after is fine | N-OK | 0.286 |
| Skim 'Latte' Steamer with Cinnamon-Ginger Spice | **N-HOLD** | 02010 Spices (COOK, post) | heat the spice blend with the milk | N-OK | 0.181 |
| Skim Strawberry-Banana Smoothie | **N-HOLD** | 09316 Strawberries (NEVER-RAW), 09040 Bananas (PEEL), 19296 Honey (SHELF*) · frozen-uncooked | replace the raw strawberries with a cooked, cooled compote or canned peaches; banana washed then peeled (PEEL); label: commercial (heat-treated/pasteurized) honey only — never raw/unfiltered honey; still a frozen-banana blend → care team · Label: commercial pasteurized honey only (raw/unfiltered honey is OUT) | N-CARE-TEAM | 0.407 |
| Sparkling Cranberry-Lime Spritzer | **N-HOLD** | 09160 Lime juice (NEVER-RAW) | use commercially pasteurized bottled lime juice (09161) instead of fresh-squeezed | N-OK | 0.085 → 0.091 |
| Strawberry Milk Breakfast Shake | **N-HOLD** | 09318 Strawberries (NEVER-RAW), 19296 Honey (SHELF*) · frozen-uncooked | simmer the strawberries 5 min with 2 Tbsp water, cool, then blend; label: commercial (heat-treated/pasteurized) honey only — never raw/unfiltered honey · Label: commercial pasteurized honey only (raw/unfiltered honey is OUT) | N-OK | 0.209 |
| Strawberry-Mint Infused Sparkling Water (ADA-style) | **N-HOLD** | 09316 Strawberries (NEVER-RAW), 02065 Spearmint (NEVER-RAW) · frozen-uncooked | simmer the strawberries and mint in 1 cup water 5 min, strain, chill, then top with sparkling water | N-OK | 0.061 |
| Summer Breeze Smoothie (NHLBI, recalculated) | **N-HOLD** | 09316 Strawberries (NEVER-RAW), 09040 Bananas (PEEL) · frozen-uncooked | replace the 6 raw strawberries with a cooked, cooled compote (or more canned pineapple); banana washed then peeled (PEEL); commercial ice · Label: pasteurized; live-culture policy per care team; potable water; bottled/boiled water and commercial ice if the care team requires | N-CARE-TEAM | 0.416 |
| Watermelon Agua Fresca | **N-HOLD** | 09326 Watermelon (NEVER-RAW), 09160 Lime juice (NEVER-RAW) · frozen-uncooked | no minimal fix (raw melon): withdraw for neutropenia · Label: potable water; bottled/boiled water and commercial ice if the care team requires | WITHDRAW | 0.153 |
| Whole-Orange Carrot-Ginger Cooler | **N-CARE-TEAM** | 09200 Oranges (PEEL), 11124 Carrots (WASHED-RAW), 11216 Ginger root (WASHED-RAW) | simmer the carrot and ginger in the water 10 min, cool, then blend; the hand-peeled orange stays PEEL (→ N-CARE-TEAM), or use pasteurized OJ for N-OK · Label: potable water; bottled/boiled water and commercial ice if the care team requires | N-CARE-TEAM | 0.291 |
| Hot Spiced Apple Cider | **N-OK** | — | — · Note: uses bottled pasteurized apple juice (09016), simmered | N-OK | 0.216 |
| Peach-Milk Slush | **N-OK** | — · frozen-uncooked (SHELF-only) | — · Label: potable water; bottled/boiled water and commercial ice if the care team requires · Note: every input is SHELF; use commercially made ice or ice from boiled water if the care team requires it | N-OK | 0.260 |
| Skim Masala Chai Latte | **N-OK** | — | label: commercial (heat-treated/pasteurized) honey only — never raw/unfiltered honey · Label: commercial pasteurized honey only (raw/unfiltered honey is OUT) | N-OK | 0.122 |

## mains

| Recipe | NFS now | Raw / post-cook items | Minimal fix | After fix | Fat now → after juice swap |
|---|---|---|---|---|---|
| Adzuki Bean & Rice Bowl with Pico de Gallo | **N-HOLD** | 11529 Tomatoes (WASHED-RAW, post), 11282 Onions (WASHED-RAW, post), 11165 Coriander (cilantro) leaves (NEVER-RAW, post), 11979 Peppers (NEVER-RAW, post), 09160 Lime juice (NEVER-RAW, post) | cook the pico: simmer the tomato, onion, jalapeño and cilantro with bottled pasteurized lime juice (09161) 5–8 min | N-OK | 0.434 → 0.446 (dry basis 0.469 → 0.481) |
| Asparagus, White Bean & Potato Bowl | **N-HOLD** | 09152 Lemon juice (NEVER-RAW, post) | use commercially pasteurized bottled lemon juice (09153) instead of fresh-squeezed | N-OK | 0.464 → 0.451 (dry basis 0.466 → 0.453) |
| Baked Egg-White Foo Young with Ginger Gravy | **N-HOLD** | — | remove the 104 g mung sprouts; replace with 104 g more shredded cabbage (fat recheck needed) | N-OK | 0.282 |
| Baked Potato with Tomato-Zucchini Salsa | **N-HOLD** | 11529 Tomatoes (WASHED-RAW, post), 11477 Squash (COOK, post), 11282 Onions (WASHED-RAW, post), 11165 Coriander (cilantro) leaves (NEVER-RAW, post), 11979 Peppers (NEVER-RAW, post), 11215 Garlic (WASHED-RAW, post), 09160 Lime juice (NEVER-RAW, post), 02030 Spices (COOK, post) | make it a cooked salsa: simmer the chopped vegetables, herbs and bottled pasteurized citrus juice 5–8 min, then cool quickly or serve warm | N-OK | 0.382 |
| Basil Tomatoes over White Rice | **N-HOLD** | 11529 Tomatoes (WASHED-RAW, post), 11215 Garlic (WASHED-RAW, post), 02003 Spices (COOK, post), 02030 Spices (COOK, post) | simmer the tomatoes, garlic, basil and pepper 5–8 min into a warm sauce instead of marinating at room temperature | N-OK | 0.357 |
| Cellophane-Noodle Vegetable Stir-Fry (soy-free) | **N-HOLD** | 11291 Onions (NEVER-RAW, post) | stir-fry the scallions with the vegetables | N-OK | 0.341 |
| Cold Soba Noodle Salad with Cucumber & Ginger | **N-HOLD** | 11205 Cucumber (WASHED-RAW), 11124 Carrots (WASHED-RAW), 11291 Onions (NEVER-RAW), 11216 Ginger root (WASHED-RAW) | simmer the dressing (shoyu, vinegar, sugar, ginger) 1 min and cool; blanch the carrot and scallions with the noodles in the last minute; cucumber washed and peeled (WASHED-RAW → care team) | N-CARE-TEAM | 0.424 |
| Ginger-Lime Glass Noodles with Egg-White Ribbons | **N-HOLD** | 09160 Lime juice (NEVER-RAW, post) | use commercially pasteurized bottled lime juice (09161) instead of fresh-squeezed (or toss it in the hot pan 1 min) | N-OK | 0.454 → 0.470 |
| Ginger-Lime Mushroom Potato Bowl | **N-HOLD** | 11216 Ginger root (WASHED-RAW, post), 09160 Lime juice (NEVER-RAW, post), 19296 Honey (SHELF*, post) | simmer the ginger, bottled lime juice (09161), honey and vinegar with the mushrooms 1–2 min; label: commercial (heat-treated/pasteurized) honey only — never raw/unfiltered honey · Label: commercial pasteurized honey only (raw/unfiltered honey is OUT) | N-OK | 0.420 → 0.428 |
| Ginger-Lime Rice-Noodle Vegetable Bowl | **N-HOLD** | 09160 Lime juice (NEVER-RAW, post) | toss the noodles, vegetables and the fresh lime juice together in the hot pan 1–2 min until steaming (cooks the juice, fat unchanged) · Note: do NOT swap to bottled lime 09161 here: dry-basis fat would rise 0.483 → 0.499 | N-OK | 0.440 |
| Ginger-Soy Vegetable Rice Bowl | **N-HOLD** | 11291 Onions (NEVER-RAW, post) | add the scallions with the ginger and garlic in step 3; label: commercial (heat-treated/pasteurized) honey only — never raw/unfiltered honey · Label: commercial pasteurized honey only (raw/unfiltered honey is OUT) | N-OK | 0.414 |
| Kidney Bean & Sweet Potato Bowl | **N-HOLD** | 09160 Lime juice (NEVER-RAW, post) | simmer the fresh lime juice and hot sauce with the beans 1–2 min (cooks the juice, fat unchanged) · Note: bottled lime 09161 would raise fat 0.480 → 0.492; cooking the fresh juice avoids that | N-OK | 0.480 |
| Lentil-Stuffed Sweet Potatoes | **N-HOLD** | 09160 Lime juice (NEVER-RAW, post) | use commercially pasteurized bottled lime juice (09161) instead of fresh-squeezed stirred into the simmering lentils | N-OK | 0.425 → 0.437 (dry basis 0.456 → 0.468) |
| Loaded Baked Potato (no butter, no cheese) | **N-HOLD** | 11291 Onions (NEVER-RAW, post), 02030 Spices (COOK, post) | season the potato and microwave the scallions with 1 tsp water 30 s before topping; salsa shelf-stable jarred (or warmed); yogurt is SHELF · Label: pasteurized; live-culture policy per care team; shelf-stable jarred salsa only (never refrigerated fresh/deli salsa); refrigerate after opening | N-OK | 0.448 |
| Oil-Free Ratatouille | **N-HOLD** | 02044 Basil (NEVER-RAW, post) | simmer the basil for the last 2 min | N-OK | 0.460 |
| Potato Egg-White Skillet | **N-HOLD** | 02030 Spices (COOK, post) | add the pepper with the onion | N-OK | 0.463 |
| Rice-Noodle Vegetable Stir-Fry | **N-HOLD** | 11291 Onions (NEVER-RAW, post) | stir-fry the scallions with the vegetables | N-OK | 0.415 |
| Spinach-Tomato Egg-White Skillet | **N-HOLD** | 09152 Lemon juice (NEVER-RAW, post), 02030 Spices (COOK, post) | use commercially pasteurized bottled lemon juice (09153) instead of fresh-squeezed; add the pepper with the onion | N-OK | 0.439 → 0.430 |
| Sweet Potato & Adzuki Bean Stuffed Peppers | **N-HOLD** | 11165 Coriander (cilantro) leaves (NEVER-RAW, post) | bake the cilantro into the filling; yogurt topping is SHELF · Label: pasteurized; live-culture policy per care team | N-OK | 0.366 |
| Sweet Potato–Butternut Mash with White Beans | **N-HOLD** | 02010 Spices (COOK, post) | cook the cinnamon with the onions and beans | N-OK | 0.462 |
| Sweet-Potato Egg-White Hash | **N-HOLD** | 02030 Spices (COOK, post) | add the pepper with the onion | N-OK | 0.457 |
| Tomato-Basil 'Pasta' with Glass Noodles | **N-HOLD** | 02044 Basil (NEVER-RAW, post) | toss the basil in the pan for the last minute with the noodles | N-OK | 0.392 |
| Tomato-Basil Rice (single serving) | **N-HOLD** | 02044 Basil (NEVER-RAW, post) | simmer the basil in the sauce for 1 min before adding the milk | N-OK | 0.457 |
| Tomato-Basil Rice Noodles | **N-HOLD** | 02044 Basil (NEVER-RAW, post) | simmer the basil with the tomato for the last minute | N-OK | 0.389 |
| Vegetable 'Fried' Rice with Egg Whites (no oil) | **N-HOLD** | 11291 Onions (NEVER-RAW, post) · egg: unverified | scramble the whites until firm (160 °F); stir-fry the scallions with the carrots | N-OK | 0.412 |
| White Bean & Potato Hash | **N-HOLD** | 02030 Spices (COOK, post) | add the pepper with the onion | N-OK | 0.460 |
| Couscous Cabbage Parcels (light main) | **N-OK** | — | — | N-OK | 0.425 |
| Couscous-Stuffed Bell Peppers | **N-OK** | — | — | N-OK | 0.408 |
| Mild Potato & Green Bean Curry | **N-OK** | — | — · Label: pasteurized; live-culture policy per care team | N-OK | 0.334 |
| Rice & Adzuki Stuffed Cabbage Rolls | **N-OK** | — | — | N-OK | 0.372 |
| Vegetable Shepherd's Pie with Skim Mashed Potato Top | **N-OK** | — | — | N-OK | 0.400 |

## sauces-and-condiments

| Recipe | NFS now | Raw / post-cook items | Minimal fix | After fix | Fat now → after juice swap |
|---|---|---|---|---|---|
| ADA Fruit-Sweetened BBQ Sauce (recalculated) | **N-HOLD** | 02030 Spices (COOK), 02028 Spices (COOK) | simmer all five ingredients 3–5 min, then cool | N-OK | 0.073 |
| Citrus-Ginger Vinaigrette (oil-free, soy-free) | **N-HOLD** | 09160 Lime juice (NEVER-RAW, post), 19296 Honey (SHELF*, post), 11216 Ginger root (WASHED-RAW, post), 11215 Garlic (WASHED-RAW, post) | boil the lime juice, ginger and garlic with the orange juice; honey/vinegar/salt off the heat are fine; label: commercial (heat-treated/pasteurized) honey only — never raw/unfiltered honey · Label: commercial pasteurized honey only (raw/unfiltered honey is OUT) | N-OK | 0.041 |
| Creamy Honey-Mustard Dressing (yogurt base) | **N-HOLD** | 19296 Honey (SHELF*), 02020 Spices (COOK) | simmer the garlic powder in the vinegar with 1 Tbsp water 1 min, cool, then whisk in; label: commercial (heat-treated/pasteurized) honey only — never raw/unfiltered honey · Label: commercial pasteurized honey only (raw/unfiltered honey is OUT); pasteurized; live-culture policy per care team | N-OK | 0.102 |
| Creamy Lemon-Dill Yogurt Dressing | **N-HOLD** | 09152 Lemon juice (NEVER-RAW), 02020 Spices (COOK), 02045 Dill weed (NEVER-RAW) | use commercially pasteurized bottled lemon juice (09153) instead of fresh-squeezed; simmer the dill and garlic powder in the lemon juice + 2 Tbsp water 1 min, cool; keep 2 days, not 4 · Label: pasteurized; live-culture policy per care team | N-OK | 0.070 → 0.064 |
| Fresh Cranberry-Orange Relish | **N-HOLD** | 09078 Cranberries (NEVER-RAW), 09200 Oranges (PEEL), 09216 Orange peel (COOK) | no minimal fix (raw berries + raw peel): withdraw; use the Cooked Whole-Berry Cranberry Sauce | WITHDRAW | 0.064 |
| Green Chile-Cucumber Salsa Verde | **N-HOLD** | 11670 Peppers (NEVER-RAW), 11206 Cucumber (WASHED-RAW), 11291 Onions (NEVER-RAW), 11165 Coriander (cilantro) leaves (NEVER-RAW), 09160 Lime juice (NEVER-RAW) | make it a cooked salsa: simmer the chopped vegetables, herbs and bottled pasteurized citrus juice 5–8 min, then cool quickly or serve warm; cucumber washed and peeled added after cooling (WASHED-RAW → care team) or simmered too | N-CARE-TEAM | 0.078 |
| Horseradish Cream (sour-cream base) | **N-HOLD** | 09152 Lemon juice (NEVER-RAW) | use commercially pasteurized bottled lemon juice (09153) instead of fresh-squeezed | N-OK | 0.014 → 0.013 |
| Mango-Pineapple Salsa | **N-HOLD** | 09176 Mangos (COOK), 09266 Pineapple (COOK), 11282 Onions (WASHED-RAW), 11821 Peppers (NEVER-RAW), 11979 Peppers (NEVER-RAW), 11165 Coriander (cilantro) leaves (NEVER-RAW), 09160 Lime juice (NEVER-RAW) | use canned mango and canned pineapple; simmer the onion, peppers, jalapeño and cilantro with bottled lime (09161) 5 min, cool, then fold in | N-OK | 0.134 → 0.140 |
| Oil-Free Marinara | **N-HOLD** | 02044 Basil (NEVER-RAW, post) | add ALL the basil before the 20-min simmer (page mentions basil twice for one 5 g line) | N-OK | 0.322 |
| Pico de Gallo | **N-HOLD** | 11529 Tomatoes (WASHED-RAW), 11282 Onions (WASHED-RAW), 11979 Peppers (NEVER-RAW), 11165 Coriander (cilantro) leaves (NEVER-RAW), 09160 Lime juice (NEVER-RAW) | make it a cooked salsa: simmer the chopped vegetables, herbs and bottled pasteurized citrus juice 5–8 min, then cool quickly or serve warm | N-OK | 0.112 |
| Roasted Red Pepper Coulis (ADA, recalculated) | **N-HOLD** | 09152 Lemon juice (NEVER-RAW, post) | use commercially pasteurized bottled lemon juice (09153) instead of fresh-squeezed | N-OK | 0.183 → 0.180 |
| Skim-Yogurt Ranch Dressing / Dip | **N-HOLD** | 09152 Lemon juice (NEVER-RAW), 02020 Spices (COOK), 02026 Spices (COOK), 11156 Chives (NEVER-RAW), 02045 Dill weed (NEVER-RAW), 11297 Parsley (NEVER-RAW) | use commercially pasteurized bottled lemon juice (09153) instead of fresh-squeezed; simmer the garlic/onion powder, chives, dill and parsley in the lemon juice, vinegar and 2 Tbsp water 1 min, cool, then whisk in; keep 2 days, not 5 · Label: pasteurized; live-culture policy per care team | N-OK | 0.050 → 0.047 |
| Spice Blend: All-Purpose Garlic-Herb | **N-HOLD** | 02020 Spices (COOK), 02026 Spices (COOK), 02029 Spices (COOK), 02003 Spices (COOK), 02032 Spices (COOK), 09156 Lemon peel (COOK) | change the use note to 'cook into food only — add before or during cooking; never sprinkle on finished or uncooked food' (blend itself is fine as a dry pantry item) | N-OK | 0.022 |
| Spice Blend: Cinnamon-Ginger 'Pumpkin Spice' (no nutmeg/cloves) | **N-HOLD** | 02010 Spices (COOK), 02021 Spices (COOK), 02001 Spices (COOK) | change the use note to 'cook into food only — add before or during cooking; never sprinkle on finished or uncooked food' (blend itself is fine as a dry pantry item) | N-OK | 0.049 |
| Spice Blend: Lemon-Pepper (salt-free) | **N-HOLD** | 09156 Lemon peel (COOK), 02030 Spices (COOK), 02020 Spices (COOK) | change the use note to 'cook into food only — add before or during cooking; never sprinkle on finished or uncooked food' (blend itself is fine as a dry pantry item) | N-OK | 0.019 |
| Spice Blend: Low-Fat Taco Seasoning | **N-HOLD** | 02020 Spices (COOK), 02026 Spices (COOK), 02009 Spices (COOK), 02027 Spices (COOK), 02028 Spices (COOK) | say 'simmer 2 tsp with each cup of beans ≥5 min'; change the use note to 'cook into food only — add before or during cooking; never sprinkle on finished or uncooked food' (blend itself is fine as a dry pantry item) | N-OK | 0.091 |
| Thousand Island Dressing (oil-free) | **N-HOLD** | 02026 Spices (COOK) | simmer the onion powder in the vinegar 1 min and cool (or omit it) | N-OK | 0.026 |
| Tomato-Zucchini Salsa | **N-HOLD** | 11529 Tomatoes (WASHED-RAW), 11477 Squash (COOK), 11282 Onions (WASHED-RAW), 11165 Coriander (cilantro) leaves (NEVER-RAW), 11979 Peppers (NEVER-RAW), 11215 Garlic (WASHED-RAW), 09160 Lime juice (NEVER-RAW), 02030 Spices (COOK) | make it a cooked salsa: simmer the chopped vegetables, herbs and bottled pasteurized citrus juice 5–8 min, then cool quickly or serve warm | N-OK | 0.202 |
| Tzatziki-Style Cucumber Yogurt Sauce | **N-HOLD** | 11205 Cucumber (WASHED-RAW), 09152 Lemon juice (NEVER-RAW), 11215 Garlic (WASHED-RAW), 02045 Dill weed (NEVER-RAW), 02065 Spearmint (NEVER-RAW) | use commercially pasteurized bottled lemon juice (09153) instead of fresh-squeezed; simmer the dill, mint and garlic in the lemon juice 1 min, cool; cucumber washed and peeled (WASHED-RAW → care team) · Label: pasteurized; live-culture policy per care team | N-CARE-TEAM | 0.087 → 0.084 |
| Watermelon-Cucumber-Mint Salsa | **N-HOLD** | 09326 Watermelon (NEVER-RAW), 11205 Cucumber (WASHED-RAW), 11282 Onions (WASHED-RAW), 02065 Spearmint (NEVER-RAW), 09160 Lime juice (NEVER-RAW) | no minimal fix (raw melon): withdraw | WITHDRAW | 0.110 |
| Balsamic-Citrus Vegetable Marinade (fish-free) | **N-OK** | — | — · Label: commercial pasteurized honey only (raw/unfiltered honey is OUT) · Note: marinade is cooked with the vegetables; discard leftover marinade; bottled juices are still preferred | N-OK | 0.022 |
| Cooked Whole-Berry Cranberry Sauce | **N-OK** | — | — | N-OK | 0.045 |
| Molasses-Tomato BBQ Sauce (big batch, no oil) | **N-OK** | — | — · Note: shorten '2 weeks' storage to the care team's rule | N-OK | 0.072 |
| Pineapple 'Teriyaki-Style' Glaze (soy-free) | **N-OK** | — | — | N-OK | 0.038 |
| Quick Homemade Ketchup (no oil, lower sugar) | **N-OK** | — | — · Note: shorten '3 weeks' storage to the care team's rule | N-OK | 0.052 |
| Raspberry-Balsamic Oil-Free Vinaigrette | **N-OK** | — | label: commercial (heat-treated/pasteurized) honey only — never raw/unfiltered honey · Label: commercial pasteurized honey only (raw/unfiltered honey is OUT) | N-OK | 0.077 |
| Sweet-and-Sour Sauce (oil-free) | **N-OK** | — | — | N-OK | 0.024 |

## sides-and-salads

| Recipe | NFS now | Raw / post-cook items | Minimal fix | After fix | Fat now → after juice swap |
|---|---|---|---|---|---|
| Beet-Apple-Lime Slaw | **N-HOLD** | 11080 Beets (COOK), 09003 Apples (WASHED-RAW), 09160 Lime juice (NEVER-RAW) | A37 #1: simmer the diced beet and apple covered 25–40 min with 200 g water; add bottled lime (09161) for the last 2 min | N-OK | 0.195 → 0.203 |
| Cabbage & Mushrooms with Parsley | **N-HOLD** | 11297 Parsley (NEVER-RAW, post) | A37 #5: simmer the parsley 2 min with the vegetables | N-OK | 0.260 |
| Cilantro-Lime White Rice | **N-HOLD** | 09160 Lime juice (NEVER-RAW, post), 11165 Coriander (cilantro) leaves (NEVER-RAW, post) | add the cilantro and bottled lime (09161) to the rice, cover and heat until steaming (stovetop or microwave 2 min) | N-OK | 0.232 → 0.240 |
| Creamy Potato Salad (no mayo) | **N-HOLD** | 11143 Celery (COOK), 11282 Onions (WASHED-RAW), 02045 Dill weed (NEVER-RAW) | simmer the celery and onion with the potatoes for the last 3–4 min; omit the fresh dill (or blanch it); chill promptly · Label: pasteurized; live-culture policy per care team | N-OK | 0.198 |
| Creamy Skim-Yogurt Coleslaw | **N-HOLD** | 11109 Cabbage (NEVER-RAW), 11124 Carrots (WASHED-RAW) | steam the shredded cabbage and carrot 2–3 min, chill fast, then dress (warm or chilled cooked slaw) · Label: pasteurized; live-culture policy per care team | N-OK | 0.122 |
| Cucumber-Tomato Salad with Honey-Vinegar Dressing | **N-HOLD** | 11205 Cucumber (WASHED-RAW), 11529 Tomatoes (WASHED-RAW), 11282 Onions (WASHED-RAW), 09152 Lemon juice (NEVER-RAW), 19296 Honey (SHELF*), 02030 Spices (COOK), 11297 Parsley (NEVER-RAW), 02045 Dill weed (NEVER-RAW) | omit the fresh parsley and dill; use commercially pasteurized bottled lemon juice (09153) instead of fresh-squeezed; simmer the dressing with the pepper 1 min and cool; label: commercial (heat-treated/pasteurized) honey only — never raw/unfiltered honey; cucumber/tomato/onion washed (WASHED-RAW → care team) · Label: commercial pasteurized honey only (raw/unfiltered honey is OUT) | N-CARE-TEAM | 0.342 → 0.336 |
| Garlic Potato-Cauliflower Mash (no butter) | **N-HOLD** | 11156 Chives (NEVER-RAW, post) | heat the chives in the skim milk before mashing | N-OK | 0.271 |
| Garlic-Basil Marinated Tomatoes | **N-HOLD** | 11529 Tomatoes (WASHED-RAW), 11215 Garlic (WASHED-RAW), 02003 Spices (COOK), 02030 Spices (COOK) | simmer the tomatoes, garlic, basil and pepper 5–8 min (warm stewed tomatoes) instead of marinating at room temperature | N-OK | 0.136 |
| German-Style Cucumber-Onion Vinegar Salad | **N-HOLD** | 11205 Cucumber (WASHED-RAW), 11282 Onions (WASHED-RAW), 02045 Dill weed (NEVER-RAW) | omit the fresh dill (or simmer it in the vinegar brine 1 min and cool); cucumber and onion washed (WASHED-RAW → care team) | N-CARE-TEAM | 0.131 |
| Herbed Boiled Red Potatoes | **N-HOLD** | 09152 Lemon juice (NEVER-RAW, post), 11297 Parsley (NEVER-RAW, post), 11156 Chives (NEVER-RAW, post) | return the drained potatoes to the hot pot with the parsley, chives and bottled lemon (09153); toss over low heat 1–2 min | N-OK | 0.183 → 0.179 |
| Lemon-Garlic Steamed Green Beans | **N-HOLD** | 09152 Lemon juice (NEVER-RAW, post), 09156 Lemon peel (COOK, post) | use commercially pasteurized bottled lemon juice (09153) instead of fresh-squeezed; toss the zest in the skillet with the garlic (or omit it) | N-OK | 0.183 → 0.174 |
| Lemon-Mint Couscous with Peas | **N-HOLD** | 09152 Lemon juice (NEVER-RAW, post), 02065 Spearmint (NEVER-RAW, post) | simmer the mint with the peas 1 min; use commercially pasteurized bottled lemon juice (09153) instead of fresh-squeezed | N-OK | 0.235 → 0.231 |
| Lemon-Parsley Couscous | **N-HOLD** | 11529 Tomatoes (WASHED-RAW, post), 11297 Parsley (NEVER-RAW, post), 09152 Lemon juice (NEVER-RAW, post), 11215 Garlic (WASHED-RAW, post) | simmer the garlic, tomato and parsley in 2 Tbsp water 2–3 min, then fold in; use commercially pasteurized bottled lemon juice (09153) instead of fresh-squeezed | N-OK | 0.398 → 0.381 (dry basis 0.475 → 0.458) |
| Lemon-Zest Steamed Asparagus | **N-HOLD** | 09152 Lemon juice (NEVER-RAW, post), 09156 Lemon peel (COOK, post) | use commercially pasteurized bottled lemon juice (09153) instead of fresh-squeezed; steam the zest on the asparagus for the last minute | N-OK | 0.147 → 0.141 |
| Lentil, Carrot & Lime Salad | **N-HOLD** | 11124 Carrots (WASHED-RAW), 11282 Onions (WASHED-RAW), 09160 Lime juice (NEVER-RAW) | simmer the grated carrot and onion 5 min, drain, chill; bottled lime (09161) | N-OK | 0.281 → 0.289 (dry basis 0.304 → 0.312) |
| Orange-Honey Glazed Carrots (no butter) | **N-HOLD** | 11297 Parsley (NEVER-RAW, post) | add the parsley during the last minute of glazing; label: commercial (heat-treated/pasteurized) honey only — never raw/unfiltered honey · Label: commercial pasteurized honey only (raw/unfiltered honey is OUT) | N-OK | 0.228 |
| Orange-Thyme Beets | **N-HOLD** | 09200 Oranges (PEEL, post), 02042 Spices (COOK, post) | steam the dried thyme with the beets; peeled orange stays PEEL (→ N-CARE-TEAM), or use canned mandarins 09219 for N-OK | N-CARE-TEAM | 0.346 |
| Steamed Radishes with Dill & Lemon | **N-HOLD** | 02045 Dill weed (NEVER-RAW, post), 09152 Lemon juice (NEVER-RAW, post) | A37 #4: simmer the dill and bottled lemon (09153) with the radishes for the last 2 min | N-OK | 0.123 → 0.115 |
| Sweet Potato with Peppers & Lime | **N-HOLD** | 09160 Lime juice (NEVER-RAW, post) | use commercially pasteurized bottled lime juice (09161) instead of fresh-squeezed, stirred in over heat for 1 min | N-OK | 0.101 → 0.109 |
| Sweet-Potato Cinnamon Mash (meal-size) | **N-HOLD** | 02010 Spices (COOK, post) | heat the cinnamon in the skim milk before mashing | N-OK | 0.326 |
| Apple-Balsamic Red Cabbage | **N-OK** | — | — | N-OK | 0.381 |
| Braised Cabbage & Onion | **N-OK** | — | — | N-OK | 0.130 |
| Bread-Free Wild Rice & Apple 'Stuffing' | **N-OK** | — | — | N-OK | 0.299 |
| Butternut-Apple Cinnamon Bake | **N-OK** | — | — | N-OK | 0.212 |
| Holiday Mashed Sweet Potatoes with Marshmallows (no butter) | **N-OK** | — | — · Note: raw OJ is baked into the mash (still prefer pasteurized OJ) | N-OK | 0.170 |
| Maple-Cinnamon Baked Acorn Squash | **N-OK** | — | — | N-OK | 0.210 |
| Maple-Glazed Roasted Root Vegetables (no oil) | **N-OK** | — | — | N-OK | 0.294 |
| No-Oil Oven 'Fries' with Homemade Ketchup | **N-OK** | — | — · Note: ketchup share is B's simmered homemade ketchup | N-OK | 0.297 |
| Rosemary-Garlic Roasted Turnips | **N-OK** | — | — | N-OK | 0.154 |
| Tomato-Garlic Green Beans | **N-OK** | — | — | N-OK | 0.245 |
| Tomato-Green Chile Rice (Spanish-style, no oil) | **N-OK** | — | — | N-OK | 0.277 |
| Turnip-Apple Ginger Mash | **N-OK** | — | — | N-OK | 0.146 |

## snacks

| Recipe | NFS now | Raw / post-cook items | Minimal fix | After fix | Fat now → after juice swap |
|---|---|---|---|---|---|
| Cinnamon Applesauce (no sugar added) | **N-HOLD** | 02010 Spices (COOK, post) | simmer the cinnamon with the apples | N-OK | 0.182 |
| Cucumber 'Chips' with Skim Ranch | **N-HOLD** | 11205 Cucumber (WASHED-RAW), 02026 Spices (COOK) | use the cooked-herb ranch fix; cucumber washed (WASHED-RAW → care team) · Label: pasteurized; live-culture policy per care team | N-CARE-TEAM | 0.148 |
| Cucumber-Radish Spearmint Crunch | **N-HOLD** | 11205 Cucumber (WASHED-RAW), 11429 Radishes (COOK), 02065 Spearmint (NEVER-RAW), 09160 Lime juice (NEVER-RAW) | omit the fresh mint (or simmer it in the lime juice 1 min); use commercially pasteurized bottled lime juice (09161) instead of fresh-squeezed; cucumber washed (WASHED-RAW → care team); radish is not on E6's WASHED-RAW list (E to rule), otherwise steam the radishes | N-CARE-TEAM | 0.199 → 0.215 |
| Frozen Grapes & Melon Cup | **N-HOLD** | 09132 Grapes (COOK), 09184 Melons (NEVER-RAW), 09181 Melons (NEVER-RAW) · frozen-uncooked | no minimal fix (raw melon + raw grapes): withdraw; use canned fruit cups | WITHDRAW | 0.418 |
| Layered Bean Dip | **N-HOLD** | 11291 Onions (NEVER-RAW), 09160 Lime juice (NEVER-RAW) | heat the refried beans to 165 °F; use commercially pasteurized bottled lime juice (09161) instead of fresh-squeezed; microwave the scallions 30 s; shelf-stable jarred salsa; serve with cooked vegetables or none, not raw sticks · Label: pasteurized; live-culture policy per care team; shelf-stable jarred salsa only (never refrigerated fresh/deli salsa); refrigerate after opening | N-OK | 0.337 → 0.340 |
| Cinnamon Baked Apple Chips | **N-OK** | — | — | N-OK | 0.317 |
| Peach-Ripple Greek Yogurt Cup | **N-OK** | — | — · Label: pasteurized; live-culture policy per care team | N-OK | 0.424 |
| Rosemary-Paprika Sweet-Potato Wedges (no oil) | **N-OK** | — | — | N-OK | 0.171 |
| Skim Yogurt Peach Parfait with Corn Flakes | **N-OK** | 19296 Honey (SHELF*) | label: commercial (heat-treated/pasteurized) honey only — never raw/unfiltered honey; delete the 'strawberries can replace the peaches' note · Label: commercial pasteurized honey only (raw/unfiltered honey is OUT); pasteurized; live-culture policy per care team | N-OK | 0.313 |
| Sugar-Free Gelatin Fruit Cup | **N-OK** | — | — | N-OK | 0.009 |

## soups-and-stews

| Recipe | NFS now | Raw / post-cook items | Minimal fix | After fix | Fat now → after juice swap |
|---|---|---|---|---|---|
| Asparagus-Turnip Soup | **N-HOLD** | 02030 Spices (COOK, post), 09152 Lemon juice (NEVER-RAW, post) | add the pepper and bottled lemon (09153) for the last 2 min of simmering | N-OK | 0.272 → 0.266 |
| Butternut Squash & Apple Soup | **N-HOLD** | 02010 Spices (COOK, post) | simmer the cinnamon with the ground ginger; sour cream topping is SHELF | N-OK | 0.253 |
| Butternut-Tomato Soup | **N-HOLD** | 02030 Spices (COOK, post) | stir the salt, pepper and vinegar in for the last 2 min of simmering (salt/vinegar are SHELF; pepper is the hold) | N-OK | 0.380 |
| Cabbage & Green Bean Garden Soup | **N-HOLD** | 02030 Spices (COOK, post) | stir the salt, pepper and vinegar in for the last 2 min of simmering (salt/vinegar are SHELF; pepper is the hold) | N-OK | 0.297 |
| Cabbage, Potato & White Bean Soup | **N-HOLD** | 02030 Spices (COOK, post) | stir the salt, pepper and vinegar in for the last 2 min of simmering (salt/vinegar are SHELF; pepper is the hold) | N-OK | 0.362 |
| Cilantro-Lime Black Bean & Tomato Soup | **N-HOLD** | 02030 Spices (COOK, post), 11165 Coriander (cilantro) leaves (NEVER-RAW, post) | simmer the cilantro and pepper for the last 2 min (lime is already simmered) | N-OK | 0.385 |
| Creamy Potato-Leek Soup (skim milk, no butter) | **N-HOLD** | 02032 Spices (COOK, post), 11156 Chives (NEVER-RAW, post) | simmer the white pepper and chives in the reheating step | N-OK | 0.293 |
| Creamy Tomato-Basil Soup | **N-HOLD** | 02044 Basil (NEVER-RAW, post) | drop the raw 'garnish with minced basil' (basil is already simmered 5 min) | N-OK | 0.390 |
| Ginger White Bean & Cabbage Soup | **N-HOLD** | 02030 Spices (COOK, post) | stir the salt, pepper and vinegar in for the last 2 min of simmering (salt/vinegar are SHELF; pepper is the hold) | N-OK | 0.354 |
| Ginger-Turmeric Sweet Potato & Lentil Soup | **N-HOLD** | 02030 Spices (COOK, post), 09160 Lime juice (NEVER-RAW, post) | add pepper and bottled pasteurized lime juice (09161) for the last 2 min of simmering | N-OK | 0.310 → 0.316 (dry basis 0.338 → 0.344) |
| Kidney Bean, Butternut & Tomato Soup | **N-HOLD** | 02030 Spices (COOK, post) | stir the salt, pepper and vinegar in for the last 2 min of simmering (salt/vinegar are SHELF; pepper is the hold) | N-OK | 0.455 |
| Lentil, Carrot & Cabbage Soup | **N-HOLD** | 02030 Spices (COOK, post) | stir the salt, pepper and vinegar in for the last 2 min of simmering (salt/vinegar are SHELF; pepper is the hold) | N-OK | 0.402 |
| Lentil, Potato & Carrot Stew | **N-HOLD** | 02030 Spices (COOK, post) | stir the salt, pepper and vinegar in for the last 2 min of simmering (salt/vinegar are SHELF; pepper is the hold) | N-OK | 0.394 |
| Meatless Borscht with Fat-Free Sour Cream | **N-HOLD** | 02045 Dill weed (NEVER-RAW, post) | simmer the dill in the soup 2 min (no raw dill garnish); sour cream is SHELF | N-OK | 0.305 |
| Mild Kidney Bean & Butternut Chili | **N-HOLD** | 02030 Spices (COOK, post), 09160 Lime juice (NEVER-RAW, post) | add pepper and bottled pasteurized lime juice (09161) for the last 2 min of simmering | N-OK | 0.433 → 0.439 (dry basis 0.433 → 0.439) |
| Mushroom, Tomato & Potato Soup | **N-HOLD** | 02030 Spices (COOK, post), 11297 Parsley (NEVER-RAW, post) | simmer the parsley and pepper for the last 2 min | N-OK | 0.352 |
| No-Oil Gazpacho | **N-HOLD** | 11529 Tomatoes (WASHED-RAW), 11205 Cucumber (WASHED-RAW), 11333 Peppers (NEVER-RAW), 11282 Onions (WASHED-RAW), 11215 Garlic (WASHED-RAW), 02030 Spices (COOK) | A37 #3: simmer the chopped vegetables with the vinegar until tender, blend, chill fast (cooked garden soup) | N-OK | 0.404 |
| Oil-Free Lentil & Vegetable Soup | **N-HOLD** | 11457 Spinach (NEVER-RAW, post), 09152 Lemon juice (NEVER-RAW, post) | simmer the spinach and bottled lemon (09153) 2–3 min until the spinach is fully wilted | N-OK | 0.447 → 0.443 (dry basis 0.474 → 0.470) |
| Rice-Noodle Vegetable Pho-Style Soup | **N-HOLD** | 11116 Cabbage (NEVER-RAW, post), 11043 Mung beans (OUT, post), 11291 Onions (NEVER-RAW, post), 11165 Coriander (cilantro) leaves (NEVER-RAW, post), 09160 Lime juice (NEVER-RAW, post) | remove the bean sprouts (replace with more bok choy, fat recheck); simmer the bok choy, scallions and cilantro in the broth 2–3 min; bottled lime (09161) | N-OK | 0.391 → 0.403 |
| Silky Cauliflower-Potato Soup | **N-HOLD** | 11156 Chives (NEVER-RAW, post) | simmer the chives in the soup 2 min instead of a raw topping | N-OK | 0.337 |
| Silky Tomato Egg-Ribbon Soup (single serving) | **N-HOLD** | 02030 Spices (COOK, post) | add the pepper while simmering | N-OK | 0.475 |
| Single-Serve Potato-Cauliflower Soup | **N-HOLD** | 11297 Parsley (NEVER-RAW, post) | simmer the parsley with the milk before blending | N-OK | 0.429 |
| Sweet Potato & Cauliflower Soup | **N-HOLD** | 02030 Spices (COOK, post), 09160 Lime juice (NEVER-RAW, post) | add pepper and bottled pasteurized lime juice (09161) for the last 2 min of simmering | N-OK | 0.235 → 0.241 |
| Sweet Potato & Lentil Stew | **N-HOLD** | 02030 Spices (COOK, post), 09160 Lime juice (NEVER-RAW, post) | add pepper and bottled pasteurized lime juice (09161) for the last 2 min of simmering | N-OK | 0.379 → 0.385 (dry basis 0.410 → 0.416) |
| Sweet Potato, Kidney Bean & Cabbage Stew | **N-HOLD** | 02030 Spices (COOK, post), 09160 Lime juice (NEVER-RAW, post) | add pepper and bottled pasteurized lime juice (09161) for the last 2 min of simmering | N-OK | 0.358 → 0.364 (dry basis 0.358 → 0.364) |
| Turnip & Lentil Stew | **N-HOLD** | 02030 Spices (COOK, post) | stir the salt, pepper and vinegar in for the last 2 min of simmering (salt/vinegar are SHELF; pepper is the hold) | N-OK | 0.407 |
| White Bean, Potato & Celery Soup | **N-HOLD** | 02030 Spices (COOK, post) | stir the salt, pepper and vinegar in for the last 2 min of simmering (salt/vinegar are SHELF; pepper is the hold) | N-OK | 0.358 |
| White Bean, Tomato & Basil Soup | **N-HOLD** | 02030 Spices (COOK, post), 02044 Basil (NEVER-RAW, post) | simmer the basil and pepper for the last 2 min | N-OK | 0.374 |
| Red (Adzuki) Bean & Green Chile Vegetable Chili | **N-OK** | — | — | N-OK | 0.405 |

## Ingredient registry: every NDB used in an approved recipe

| NDB | USDA description | NFS class | Recipes using it |
|---|---|---|---:|
| 11011 | Asparagus, raw | COOK | 3 |
| 11052 | Beans, snap, green, raw | COOK | 4 |
| 11080 | Beets, raw | COOK | 3 |
| 11143 | Celery, raw | COOK | 5 |
| 01124 | Egg, white, raw, fresh | COOK | 20 |
| 11209 | Eggplant, raw | COOK | 1 |
| 09132 | Grapes, red or green (European type, such as Thompson seedless), raw | COOK | 1 |
| 11246 | Leeks, (bulb and lower leaf-portion), raw | COOK | 1 |
| 09156 | Lemon peel, raw | COOK | 5 |
| 09176 | Mangos, raw | COOK | 2 |
| 09216 | Orange peel, raw | COOK | 3 |
| 11298 | Parsnips, raw | COOK | 1 |
| 11300 | Peas, edible-podded, raw | COOK | 3 |
| 09266 | Pineapple, raw, all varieties | COOK | 4 |
| 11352 | Potatoes, flesh and skin, raw | COOK | 10 |
| 11355 | Potatoes, red, flesh and skin, raw | COOK | 1 |
| 11353 | Potatoes, russet, flesh and skin, raw | COOK | 2 |
| 11354 | Potatoes, white, flesh and skin, raw | COOK | 6 |
| 11429 | Radishes, raw | COOK | 2 |
| 09298 | Raisins, seedless | COOK | 1 |
| 02001 | Spices, allspice, ground | COOK | 2 |
| 02003 | Spices, basil, dried | COOK | 3 |
| 02006 | Spices, cardamom | COOK | 1 |
| 02009 | Spices, chili powder | COOK | 2 |
| 02010 | Spices, cinnamon, ground | COOK | 32 |
| 02011 | Spices, cloves, ground | COOK | 1 |
| 02014 | Spices, cumin seed | COOK | 1 |
| 02015 | Spices, curry powder | COOK | 1 |
| 02020 | Spices, garlic powder | COOK | 15 |
| 02021 | Spices, ginger, ground | COOK | 3 |
| 02025 | Spices, nutmeg, ground | COOK | 2 |
| 02026 | Spices, onion powder | COOK | 8 |
| 02027 | Spices, oregano, dried | COOK | 4 |
| 02028 | Spices, paprika | COOK | 8 |
| 02029 | Spices, parsley, dried | COOK | 1 |
| 02030 | Spices, pepper, black | COOK | 39 |
| 02032 | Spices, pepper, white | COOK | 2 |
| 02034 | Spices, poultry seasoning | COOK | 1 |
| 02036 | Spices, rosemary, dried | COOK | 2 |
| 02042 | Spices, thyme, dried | COOK | 4 |
| 02043 | Spices, turmeric, ground | COOK | 1 |
| 11477 | Squash, summer, zucchini, includes skin, raw | COOK | 5 |
| 11482 | Squash, winter, acorn, raw | COOK | 1 |
| 11485 | Squash, winter, butternut, raw | COOK | 6 |
| 11507 | Sweet potato, raw, unprepared | COOK | 12 |
| 11564 | Turnips, raw | COOK | 4 |
| 16002 | Beans, adzuki, mature seeds, cooked, boiled, without salt | COOKED-STATE | 4 |
| 16015 | Beans, black, mature seeds, cooked, boiled, without salt | COOKED-STATE | 1 |
| 16033 | Beans, kidney, red, mature seeds, cooked, boiled, without salt | COOKED-STATE | 4 |
| 16050 | Beans, white, mature seeds, cooked, boiled, without salt | COOKED-STATE | 7 |
| 08101 | Cereals, CREAM OF RICE, cooked with water, without salt | COOKED-STATE | 2 |
| 08511 | Cereals, MALT-O-MEAL, original, plain, prepared with water, without salt | COOKED-STATE | 1 |
| 20029 | Couscous, cooked | COOKED-STATE | 3 |
| 16070 | Lentils, mature seeds, cooked, boiled, without salt | COOKED-STATE | 8 |
| 11313 | Peas, green, frozen, cooked, boiled, drained, without salt | COOKED-STATE | 3 |
| 11356 | Potatoes, Russet, flesh and skin, baked | COOKED-STATE | 1 |
| 11674 | Potatoes, baked, flesh and skin, without salt | COOKED-STATE | 3 |
| 11365 | Potatoes, boiled, cooked in skin, flesh, without salt | COOKED-STATE | 1 |
| 20134 | Rice noodles, cooked | COOKED-STATE | 3 |
| 20045 | Rice, white, long-grain, regular, enriched, cooked | COOKED-STATE | 4 |
| 20445 | Rice, white, long-grain, regular, unenriched, cooked without salt | COOKED-STATE | 2 |
| 20453 | Rice, white, short-grain, cooked, unenriched | COOKED-STATE | 1 |
| 20053 | Rice, white, short-grain, enriched, cooked | COOKED-STATE | 3 |
| 11508 | Sweet potato, cooked, baked in skin, flesh, without salt | COOKED-STATE | 2 |
| 11510 | Sweet potato, cooked, boiled, without skin | COOKED-STATE | 1 |
| 20089 | Wild rice, cooked | COOKED-STATE | 1 |
| 02044 | Basil, fresh | NEVER-RAW | 8 |
| 09050 | Blueberries, raw | NEVER-RAW | 2 |
| 11090 | Broccoli, raw | NEVER-RAW | 1 |
| 11116 | Cabbage, chinese (pak-choi), raw | NEVER-RAW | 2 |
| 11109 | Cabbage, raw | NEVER-RAW | 16 |
| 11112 | Cabbage, red, raw | NEVER-RAW | 1 |
| 11135 | Cauliflower, raw | NEVER-RAW | 4 |
| 11156 | Chives, raw | NEVER-RAW | 5 |
| 11165 | Coriander (cilantro) leaves, raw | NEVER-RAW | 11 |
| 09078 | Cranberries, raw | NEVER-RAW | 3 |
| 02045 | Dill weed, fresh | NEVER-RAW | 8 |
| 09152 | Lemon juice, raw | NEVER-RAW | 26 |
| 09160 | Lime juice, raw | NEVER-RAW | 38 |
| 09181 | Melons, cantaloupe, raw | NEVER-RAW | 2 |
| 09184 | Melons, honeydew, raw | NEVER-RAW | 1 |
| 11260 | Mushrooms, white, raw | NEVER-RAW | 4 |
| 11291 | Onions, spring or scallions (includes tops and bulb), raw | NEVER-RAW | 11 |
| 09206 | Orange juice, raw | NEVER-RAW | 8 |
| 11297 | Parsley, fresh | NEVER-RAW | 9 |
| 11670 | Peppers, hot chili, green, raw | NEVER-RAW | 3 |
| 11979 | Peppers, jalapeno, raw | NEVER-RAW | 6 |
| 11333 | Peppers, sweet, green, raw | NEVER-RAW | 6 |
| 11821 | Peppers, sweet, red, raw | NEVER-RAW | 5 |
| 09302 | Raspberries, raw | NEVER-RAW | 1 |
| 02065 | Spearmint, fresh | NEVER-RAW | 7 |
| 11457 | Spinach, raw | NEVER-RAW | 5 |
| 09318 | Strawberries, frozen, unsweetened | NEVER-RAW | 3 |
| 09316 | Strawberries, raw | NEVER-RAW | 10 |
| 02049 | Thyme, fresh | NEVER-RAW | 1 |
| 09326 | Watermelon, raw | NEVER-RAW | 4 |
| 11043 | Mung beans, mature seeds, sprouted, raw | OUT | 2 |
| 09040 | Bananas, raw | PEEL | 3 |
| 09200 | Oranges, raw, all commercial varieties | PEEL | 3 |
| 09016 | Apple juice, canned or bottled, unsweetened, without added ascorbic acid | SHELF | 1 |
| 09019 | Applesauce, canned, unsweetened, without added ascorbic acid (includes USDA commodity) | SHELF | 2 |
| 14209 | Beverages, coffee, brewed, prepared with tap water | SHELF | 2 |
| 14355 | Beverages, tea, black, brewed, prepared with tap water | SHELF | 2 |
| 14384 | Beverages, water, bottled, PERRIER | SHELF | 2 |
| 14411 | Beverages, water, tap, drinking | SHELF | 61 |
| 14429 | Beverages, water, tap, municipal | SHELF | 32 |
| 18088 | Cake, angelfood, dry mix, prepared | SHELF | 1 |
| 19116 | Candies, marshmallows | SHELF | 1 |
| 11935 | Catsup | SHELF | 3 |
| 08020 | Cereals ready-to-eat, KELLOGG, KELLOGG'S Corn Flakes | SHELF | 2 |
| 01014 | Cheese, cottage, nonfat, uncreamed, dry, large or small curd | SHELF | 1 |
| 20027 | Cornstarch | SHELF | 10 |
| 20028 | Couscous, dry | SHELF | 2 |
| 43382 | Cranberry juice, unsweetened | SHELF | 1 |
| 19175 | Gelatin desserts, dry mix, reduced calorie, with aspartame | SHELF | 2 |
| 19177 | Gelatins, dry powder, unsweetened | SHELF | 2 |
| 09130 | Grape juice, canned or bottled, unsweetened, with added ascorbic acid | SHELF | 3 |
| 02055 | Horseradish, prepared | SHELF | 1 |
| 19867 | Ice creams, vanilla, fat free | SHELF | 1 |
| 18372 | Leavening agents, baking soda | SHELF | 1 |
| 18373 | Leavening agents, cream of tartar | SHELF | 2 |
| 01097 | Milk, canned, evaporated, nonfat, with added vitamin A and vitamin D | SHELF | 1 |
| 01085 | Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim) | SHELF | 29 |
| 19304 | Molasses | SHELF | 1 |
| 02046 | Mustard, prepared, yellow | SHELF | 3 |
| 16082 | Noodles, chinese, cellophane or long rice (mung beans), dehydrated | SHELF | 3 |
| 20114 | Noodles, japanese, soba, dry | SHELF | 1 |
| 09238 | Peaches, canned, juice pack, solids and liquids | SHELF | 4 |
| 09237 | Peaches, canned, water pack, solids and liquids | SHELF | 6 |
| 09254 | Pears, canned, juice pack, solids and liquids | SHELF | 1 |
| 11945 | Pickle relish, sweet | SHELF | 1 |
| 09273 | Pineapple juice, canned or bottled, unsweetened, without added ascorbic acid | SHELF | 3 |
| 09268 | Pineapple, canned, juice pack, solids and liquids | SHELF | 3 |
| 11424 | Pumpkin, canned, without salt | SHELF | 1 |
| 16172 | Refried beans, canned, fat-free | SHELF | 1 |
| 20133 | Rice noodles, dry | SHELF | 1 |
| 02047 | Salt, table | SHELF | 78 |
| 06169 | Sauce, ready-to-serve, pepper, TABASCO | SHELF | 3 |
| 06164 | Sauce, salsa, ready-to-serve | SHELF | 4 |
| 20066 | Semolina, enriched | SHELF | 1 |
| 01180 | Sour cream, fat free | SHELF | 8 |
| 16124 | Soy sauce made from soy (tamari) | SHELF | 1 |
| 16424 | Soy sauce made from soy and wheat (shoyu), low sodium | SHELF | 6 |
| 19334 | Sugars, brown | SHELF | 12 |
| 19335 | Sugars, granulated | SHELF | 27 |
| 19336 | Sugars, powdered | SHELF | 1 |
| 19353 | Syrups, maple | SHELF | 8 |
| 20068 | Tapioca, pearl, dry | SHELF | 1 |
| 11886 | Tomato juice, canned, without salt added | SHELF | 1 |
| 11546 | Tomato products, canned, paste, without salt added | SHELF | 6 |
| 11549 | Tomato products, canned, sauce | SHELF | 1 |
| 11693 | Tomatoes, crushed, canned | SHELF | 1 |
| 11885 | Tomatoes, red, ripe, canned, packed in tomato juice, no salt added | SHELF | 16 |
| 11537 | Tomatoes, red, ripe, canned, with green chilies | SHELF | 4 |
| 02050 | Vanilla extract | SHELF | 11 |
| 02069 | Vinegar, balsamic | SHELF | 5 |
| 02048 | Vinegar, cider | SHELF | 35 |
| 02053 | Vinegar, distilled | SHELF | 1 |
| 02068 | Vinegar, red wine | SHELF | 1 |
| 20081 | Wheat flour, white, all-purpose, enriched, bleached | SHELF | 2 |
| 01314 | Yogurt, Greek, nonfat, plain, CHOBANI | SHELF | 2 |
| 01256 | Yogurt, Greek, plain, nonfat | SHELF | 1 |
| 01118 | Yogurt, plain, skim milk, 13 grams protein per 8 ounce | SHELF | 17 |
| 19296 | Honey | SHELF* | 20 |
| 09003 | Apples, raw, with skin | WASHED-RAW | 13 |
| 09004 | Apples, raw, without skin | WASHED-RAW | 1 |
| 11124 | Carrots, raw | WASHED-RAW | 21 |
| 11206 | Cucumber, peeled, raw | WASHED-RAW | 2 |
| 11205 | Cucumber, with peel, raw | WASHED-RAW | 8 |
| 11215 | Garlic, raw | WASHED-RAW | 46 |
| 11216 | Ginger root, raw | WASHED-RAW | 22 |
| 11282 | Onions, raw | WASHED-RAW | 63 |
| 09252 | Pears, raw | WASHED-RAW | 2 |
| 11529 | Tomatoes, red, ripe, raw, year round average | WASHED-RAW | 19 |

Class counts: COOK 46, COOKED-STATE 20, NEVER-RAW 30, OUT 1, PEEL 2, SHELF 64, SHELF* 1, WASHED-RAW 10

SHELF* = honey: SHELF only if commercial pasteurized (label condition).
Juice swaps (SR28 fat g/100 g): lemon raw 09152 0.24 → bottled 09153 0.07; lime raw 09160 0.07 → bottled 09161 0.23; orange raw 09206 0.20 → chilled pasteurized 09209 0.12.
