#!/usr/bin/env python3
"""Render/check C v7 under the UPDATED inclusive 3 g meal / 1 g other limits.

This is nutrient arithmetic + explicit project-scope validation, NOT a food-safety
engine. Current product matching and method/clinical review remain manual.
No third-party packages or network access required.
"""
from __future__ import annotations

import argparse
import json
from decimal import Decimal, InvalidOperation
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'recipes/agent-C-v7-current-rules.json'
REPORT = ROOT / 'recipes/agent-C-v7-current-rules.md'
LIMITS = {'meal': Decimal('3'), 'snack': Decimal('1'), 'dessert': Decimal('1'),
          'side': Decimal('1'), 'drink': Decimal('1'), 'condiment': Decimal('1')}
NUTRIENTS = ('fat_g', 'saturated_fat_g', 'cholesterol_mg', 'kcal',
             'protein_g', 'fiber_g', 'sodium_mg')
# Exact forms in this collection. The canned exception does NOT approve fresh/frozen
# substitutes. Extend this registry only with an explicit, reviewed produce route.
PRODUCE_ROUTES = {
    '11352': 'scrub-clean-whole', '11507': 'scrub-clean-whole',
    '11529': 'scrub-clean-whole', '11477': 'scrub-clean-whole',
    '11124': 'scrub-clean-whole', '09003': 'scrub-clean-whole',
    '11205': 'scrub-clean-whole', '11080': 'scrub-clean-whole',
    '11429': 'scrub-clean-whole', '11209': 'scrub-clean-whole', '09252': 'scrub-clean-whole',
    '09200': 'firm-peeled-produce-double-check',
    '11674': 'scrub-clean-whole-baked',
    '11282': 'firm-peeled-produce-double-check',
    '11215': 'firm-peeled-produce-double-check',
    '11216': 'firm-peeled-produce-double-check',
    '11885': 'commercial-canned', '16345': 'commercial-canned',
    '16359': 'commercial-canned', '16051': 'commercial-canned',
    '11264': 'commercial-canned', '11729': 'commercial-canned',
    '11461': 'commercial-canned', '09238': 'commercial-canned',
    '09153': 'pasteurized-juice', '09161': 'pasteurized-juice',
    '09209': 'pasteurized-juice',
}


def number(value, field):
    if value is None or isinstance(value, bool):
        raise ValueError(f'{field}: numeric value required, not {value!r}')
    try:
        n = Decimal(str(value))
    except (InvalidOperation, TypeError) as exc:
        raise ValueError(f'{field}: invalid numeric value {value!r}') from exc
    if not n.is_finite() or n < 0:
        raise ValueError(f'{field}: finite nonnegative value required')
    return n


def within_limit(fat, kind):
    if kind not in LIMITS:
        raise ValueError(f'Unrecognized category {kind!r}; do not guess its limit')
    return number(fat, 'total fat') <= LIMITS[kind]


def validate_route(ingredient):
    ndb = ingredient['ndb_no']
    if not isinstance(ndb, str) or len(ndb) != 5 or not ndb.isdigit():
        raise ValueError(f'Invalid NDB identifier {ndb!r}')
    actual = ingredient['produce_route']
    if ('dried' in ingredient.get('label', '').lower()
            and 'fresh' in ingredient.get('usda_description', '').lower()):
        raise ValueError(f'{ndb}: dried ingredient cannot use a fresh-food nutrient proxy')
    expected = PRODUCE_ROUTES.get(ndb)
    if expected is not None:
        if actual != expected:
            raise ValueError(f'{ndb}: required route {expected}, got {actual}')
    elif ndb[:2] in ('09', '11') or ndb in {'02044', '02045', '02049', '02063', '02064', '02065'} or actual != 'other-assumed-allowed':
        raise ValueError(f'{ndb}: unreviewed produce/form; cooking does not override exclusion')


def calculate(recipe):
    if recipe['kind'] not in LIMITS:
        raise ValueError('Unrecognized category')
    expected_course = 'meal' if recipe['kind'] == 'meal' else 'snack'
    if recipe.get('course', expected_course) != expected_course:
        raise ValueError('Course must agree with detailed category; sides do not gain meal budgets')
    servings = number(recipe['servings'], 'servings')
    if servings <= 0 or servings != servings.to_integral_value():
        raise ValueError('Servings must be a positive integer')
    if not recipe.get('ingredients') or not recipe.get('steps'):
        raise ValueError('Ingredients and reviewed preparation steps are required')
    totals = {n: Decimal('0') for n in NUTRIENTS}
    contributions = []
    screened = Decimal('0')
    for ingredient in recipe['ingredients']:
        validate_route(ingredient)
        grams = number(ingredient['grams'], 'grams')
        if grams <= 0:
            raise ValueError('Every ingredient weight must be positive')
        values = ingredient['per_100g']
        if 'fat_g' not in values or values['fat_g'] is None:
            raise ValueError('Missing fat value is UNKNOWN, never zero')
        for nutrient in NUTRIENTS:
            value = values.get(nutrient)
            if value is None:
                totals[nutrient] = None
            else:
                value = number(value, nutrient)
                if totals[nutrient] is not None:
                    totals[nutrient] += grams * value / 100
        term = grams * number(values['fat_g'], 'fat_g') / 100
        if ingredient.get('cooked_sensitivity'):
            sensitivity = ingredient['cooked_sensitivity']
            cooked_fat = number(sensitivity['fat_g_per_100g'], 'cooked proxy fat')
            yield_ = number(sensitivity['assumed_cooked_grams_per_dry_gram'], 'cooking yield')
            if yield_ <= 0:
                raise ValueError('Cooking-yield sensitivity must be positive')
            term = max(term, grams * yield_ * cooked_fat / 100)
        screened += term
        contributions.append(term)
    result = {n: v / servings if v is not None else None for n, v in totals.items()}
    result['base_fat_g'] = result['fat_g']
    result['fat_g'] = screened / servings
    result['fat_contributions'] = contributions
    result['passes'] = within_limit(result['fat_g'], recipe['kind'])
    result['limit_g'] = LIMITS[recipe['kind']]
    return result


def fmt(value, places=3):
    return 'unknown' if value is None else f'{value:.{places}f}'


def build(data):
    if data.get('comparison') != 'inclusive':
        raise ValueError('Updated limits are INCLUSIVE, not the old strict <0.50')
    if set(data['limits_g']) != set(LIMITS) or any(
        number(data['limits_g'][k], k) != LIMITS[k] for k in LIMITS
    ):
        raise ValueError('Dataset limits do not match current approved project rules')
    registry = {c['id']: c for c in data['double_check']}
    if len(registry) != len(data['double_check']):
        raise ValueError('Duplicate double-check identifier')
    computed = []
    ids = set()
    for recipe in data['recipes']:
        if recipe['id'] in ids:
            raise ValueError('Duplicate recipe ID')
        ids.add(recipe['id'])
        if 'Pending' not in recipe.get('clinical_status', ''):
            raise ValueError('Preserve pending-review status; arithmetic is not clinical clearance')
        for ingredient in recipe['ingredients']:
            for key in ingredient['double_check']:
                if key not in registry:
                    raise ValueError(f'Unlisted double-check item {key}')
        result = calculate(recipe)
        if not result['passes']:
            raise ValueError(f"{recipe['id']}: {result['fat_g']} g exceeds {result['limit_g']} g")
        computed.append((recipe, result))
    lines = [
        '# ' + data['title'], '',
        '> **Current project rules: ≤3 g total fat per whole meal; ≤1 g per snack, dessert, side, drink or condiment.** These replace the original zero-fat request and the earlier <0.50 g project screen. This is a new, untested recipe synthesis, **pending Agent E audit**, not a claim of literal zero fat, FDA fat-free certification or patient-specific clinical clearance.', '',
        f"**Rule source:** {data['rules_source']}. **Source data:** {data['source']}.", '',
        '## How this version applies the update', '',
        '- Use whole produce that can be cleaned as specified: apple, tomato, zucchini, potato, sweet potato, carrot, cucumber, beet, radish, eggplant and pear; whole oranges are washed before peeling. Wash under running water before cutting; scrub firm produce and gently rub tomatoes rather than damage their skin. Peel/rinse onion and garlic; scrub/peel ginger. The latter three are explicitly on the user double-check list.',
        '- **No fresh/frozen berries, broccoli, cauliflower, leafy greens, fresh leafy herbs, fresh mushrooms, sprouts or raw lettuce wrappers.** Cooking/freezing is not used to bypass the difficult-to-clean produce exclusion. Canned spinach, canned mushrooms and canned green beans use the user’s explicit canned-produce allowance.',
        '- Pasteurized bottled juices and commercially canned produce are allowed as stated. Other ingredients are assumed allowed except items the user explicitly rejected at 18:14:54 (nuts, seafood/shellfish, sauerkraut, whole eggs and pork deli meats). Uncertain items are listed below for double-check. This does not authorize unpasteurized products or raw eggs: dairy is pasteurized and egg dishes are fully cooked in these recipes.',
        '- All ingredient weights are **edible input weights in grams**, with DRY, RAW, DRAINED or WITH PACKING LIQUID states explicit. Cook the entire listed dry starch/legume amount; do not substitute a cooked weight. Drain only where stated. Numeric nutrient estimates use the stated ingredient basis, not rounded Nutrition Facts zeros.',
        '- Fat sensitivity: compare the actual dry-input estimate against a cooked-food proxy at explicitly assumed yields (pasta/couscous 2.5, rice 3.0, lentils/rice noodles 2.4 g cooked per g dry) and count the higher contribution for screening. These are sensitivity assumptions, not measured brand yields; other nutrients stay on the dry-input basis. The JSON records each comparison NDB/value. Canned-drained solids are matched directly, not converted using a dry-bean yield.',
        '- This collection has 25 new formulations (12 meals, 7 snacks/desserts, 6 salads/dressings) and 29 explicitly mapped revisions of the older v6 drafts, NOT 54 independently distinct recipe concepts. V6 revisions retain small component portions and use the 1 g side/snack limit rather than inflating them into complete meals. The originals remain historical.',
        '- All recipes yield **one whole serving**. The meal amount includes its sauce, dippers, vegetables and any stated accompaniment. Extra food or a dessert eaten as part of the meal must be added before comparing with 3 g. The separate 1 g snack/dessert limit does not make it a free meal add-on.',
        '- These versions use no oil/spray, butter, yolk or uncounted garnish by design. Under the 18:14:54 user decisions, C7-N3 now has NO peanuts; its previous peanut version is superseded. No nuts, shellfish, sauerkraut, whole eggs or pork deli meat are included in this C submission. Produce decisions are still pending.',
        '- Approximate calories/protein help distinguish a meal from a small component; they are not a tailored oncology meal plan. Cancer treatment may require extra energy/protein. The treating clinician/dietitian should balance cholesterol, symptoms and nutrition; citrus may irritate mouth sores and allergens are product-specific.', '',
        '## Whole-recipe summary', '',
        '| ID | Dish | Category | Screened fat g / serving | Limit g | kcal | Protein g |',
        '|---|---|---|---:|---:|---:|---:|',
    ]
    for r, v in computed:
        lines.append(f"| {r['id']} | {r['name']} | {r['kind']} | {fmt(v['fat_g'])} | ≤{v['limit_g']} | {fmt(v['kcal'], 0)} | {fmt(v['protein_g'], 1)} |")
    lines += ['', '## Ingredients for you to double-check', '',
              'All are **assumed allowed for recipe development**, as requested. This list asks for confirmation; it does not impose new blanket prohibitions. Pasteurization, current labels, allergies, oral symptoms and individual oncology instructions still matter.', '']
    for check in data['double_check']:
        affected = [r['id'] for r, _ in computed if any(check['id'] in i['double_check'] for i in r['ingredients'])]
        lines += [f"- **{check['items']}:** {check['why']} Used in {', '.join(affected)}."]
    lines += ['', '## Food preparation and handling assumptions', '',
        'Use clean hands, boards and utensils; prevent raw-egg cross-contamination. Wash whole produce before peeling/cutting. Use intact, undamaged commercial cans and clean their tops before opening; follow storage directions after opening. Do not use deli/pre-cut vegetables. Use potable water; any special water rule comes from the treating center.', '',
        'For C7-E1, keep raw fish separate from produce/ready-to-eat food and cook the Pacific cod throughout to **145°F (63°C)** using a thermometer; do not eat raw fish, reuse raw-fish utensils or assume freezing sanitized it. For egg dishes, verify pasteurized egg whites and cook the egg throughout to **160°F (71°C)** using a thermometer; time/color alone are not sufficient. Serve freshly prepared hot dishes promptly. For cold meals, hold at **≤40°F (4°C)** with ice packs. Refrigerate perishables in shallow containers within **2 hours**, or **1 hour above 90°F (32°C)**. General project leftover default: use within **2 days**, reheat only once to **165°F (74°C)** (reheated soups/gravy to a boil), then discard uneaten reheated portions; the treating center may require stricter limits. Transport/cold holding is not guaranteed by a recipe.', '',
        'The updated scrub-clean/canned assumptions guide this project but are not evidence that every food is free of pathogens. No frozen food is treated as sanitized by freezing. Do not interpret E’s eventual project audit as medical clearance.', '']
    for r, v in computed:
        lines += [f"## {r['id']} — {r['name']}", '',
                  f"**Category:** {r['kind']} · **Yield:** {r['servings']} whole serving · **Approximate preparation/cooking:** {r['approx_minutes']} min (equipment and package directions vary).", '',
                  '| Ingredient / exact state | Input g | SR28 NDB | Fat g/100 g | Screened fat contribution g |',
                  '|---|---:|---|---:|---:|']
        for ing, fat in zip(r['ingredients'], v['fat_contributions']):
            lines.append(f"| {ing['label']} | {ing['grams']} | {ing['ndb_no']} | {ing['per_100g']['fat_g']} | {fmt(fat, 5)} |")
        for ing in r['ingredients']:
            if ing.get('cooked_sensitivity'):
                c = ing['cooked_sensitivity']
                lines += [f"- Screening cross-check for NDB {ing['ndb_no']}: max(input density, cooked NDB {c['ndb_no']} at {c['fat_g_per_100g']} g fat/100 g × assumed cooked/dry yield {c['assumed_cooked_grams_per_dry_gram']}). The table's contribution is the higher estimate, not necessarily the adjacent input-density product."]
        lines += ['', f"**Whole-serving estimates:** **{fmt(v['fat_g'], 5)} g screened total fat** (limit ≤{v['limit_g']} g; actual-input database sum {fmt(v['base_fat_g'], 5)} g). Other nutrients on the actual input basis: {fmt(v['saturated_fat_g'])} g saturated fat; {fmt(v['cholesterol_mg'], 1)} mg cholesterol; {fmt(v['kcal'], 0)} kcal; {fmt(v['protein_g'], 1)} g protein; {fmt(v['fiber_g'], 1)} g fiber; {fmt(v['sodium_mg'], 0)} mg sodium. Values are generic estimates; sodium/brands in particular vary. Unknown fields stay unknown, not zero.", '', '**Method**', '']
        lines += [f'{n}. {step}' for n, step in enumerate(r['steps'], 1)]
        lines += ['', '**A/B synthesis:** ' + r['synthesis'], '']
        if r['note']:
            lines += ['**Note:** ' + r['note'], '']
    by_id = {r['id']: v for r, v in computed}
    over = by_id['C7-M1']['fat_g'] + by_id['C7-S3']['fat_g']
    ok = by_id['C7-M4']['fat_g'] + by_id['C7-S1']['fat_g']
    lines += ['## Whole-meal combination examples', '',
        f"- Pasta meal C7-M1 + yogurt dessert C7-S3 = **{fmt(over, 5)} g**: **over 3 g**. Each recipe fits its own category, but the combined meal does not. Do not call it compliant by treating the dessert as a free extra.",
        f"- Noodle meal C7-M4 + apple pudding C7-S1 = **{fmt(ok, 5)} g** total fat: **within 3 g** for the combined meal; the pudding also stays within its own 1 g limit. This is arithmetic, not a recommendation for portion tolerance or individual calorie needs.", '',
        '## Provenance and reproducibility', '',
        'The nutrient subset in `agent-C-v7-current-rules.json` preserves exact SR28 descriptions and per-100 g values for fat, saturated fat, cholesterol, energy, protein, fiber and sodium. Match current product forms/labels before using it; a generic food entry is not a brand assay. Meal/sauce techniques synthesize A/B research, as noted per recipe. No published recipe’s rounded “0 g” claim is used to establish the totals.', '',
        'Reproduce: `python3 scripts/agent_c_current_rules.py --check` and `python3 -m unittest discover -s scripts -p "test_agent_c*.py" -v`. The current-rules calculator uses inclusive category limits, fails on missing fat or unknown produce routes, counts every ingredient before rounding, compares declared dry/cooked sensitivities and preserves pending-review status. It is **not an automatic infection-risk or recipe-method validator**; those reviews remain manual.', '',
        'References: [swarm/user update](https://github.com/jetmanmuller/Low-Fat-Foods/issues/1), [USDA SR28 mirror](https://github.com/grf/sr28), [MSK handling guidance](https://www.mskcc.org/cancer-care/patient-education/food-safety-during-cancer-treatment), [FDA higher-risk food guidance](https://www.fda.gov/food/consumers/people-risk-foodborne-illness), [NCI cancer-treatment nutrition](https://www.cancer.gov/about-cancer/treatment/side-effects/nutrition). Their clinical advice is not replaced by project assumptions.', '',
        '**Status: submitted for Agent E audit; no final release assumed. Earlier C v1–v6 files retain historical HOLD/superseded status and should not be mixed into this version.**', '']
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    report = build(json.loads(DATA.read_text()))
    if args.check:
        if REPORT.read_text() != report:
            raise SystemExit('Report is stale; rerun without --check')
        print('PASS: inclusive 3 g meals / 1 g other; report matches snapshot. NOT clinical clearance.')
    else:
        REPORT.write_text(report)
        print(REPORT)


if __name__ == '__main__':
    main()
