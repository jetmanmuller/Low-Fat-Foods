#!/usr/bin/env python3
"""Recompute C recipe snapshots; no network or third-party dependencies.
Run from any directory. Snapshot values are estimates, not product assays.
Use --check to verify the checked-in Markdown report matches the JSON.
"""
import argparse
import json
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'recipes/agent-C-v3-recipes.json'
OUT = ROOT / 'recipes/agent-C-v3-measured-recipes.md'

def build(data):
    lines = ['> **NEUTROPENIA HOLD — NOT CLEARED FOR THIS PERSON.** All recipes/ingredients are withdrawn from ready-to-eat use pending B/E food-safety review and oncology-team instructions. Earlier fat-only results do NOT establish infection safety. See [C neutropenia review](agent-C-neutropenia-review.md).', '', '# ' + data.get('title', 'Agent C v3 — Measured breakfasts, mains and light dishes'), '',
        '> **Pending independent E audit. Not absolutely fat-free.** These are untested original recipes with generic USDA estimates. “Under 0.50 g” is an internal screening threshold, NOT legal certification of a fat-free claim or proof of zero. FDA claims have additional conditions. No recipe here proves the user’s literal zero-fat requirement.', '',
        data.get('intro', 'Supersedes the v1 recipe recommendations and the tentative v2 calculations. B2 research now incorporated. All 13 recipes yield **one entire portion**; do not divide them further to conceal fat. The first eight are generally light components, not full dinners.'), '',
        '**Medical note:** Very high cholesterol needs clinician follow-up. A long-term fat-elimination diet is not standard LDL treatment and risks essential-fatty-acid and fat-soluble-vitamin deficiencies. Discuss dietary limits with a registered dietitian; this is not a nutritionally complete daily plan.', '',
        '## Method and restrictions', '',
        '- Sum `ingredient grams × USDA fat g/100 g ÷ 100`, then divide by yield. No rounding until display; threshold is strictly less than 0.50 g.',
        *(['- Dry-basis cross-check is applied to cooked rice noodles: count the higher of 0.20 g/100 g cooked or 0.56 ÷ 2.4 = 0.23333… g/100 g. Cross-checked rows show that higher fat contribution; quantities/yields are review assumptions, not product assays.'] if any('crosscheck_dry_fat_g_per_100g' in i for r in data['recipes'] for i in r['ingredients']) else []),
        '- Source: ' + data['source'] + '. Exact NDB identifiers, food states and snapshot values appear below and in `' + data.get('snapshot', 'agent-C-v3-recipes.json') + '`.',
        '- Raw and cooked weights are NOT interchangeable. Use precisely the state listed. All milk is ordinary skim milk (01085), not solids-added or protein-fortified versions.',
        '- No oil, spray, butter, yolks, meat, fish, nuts, seeds, soy sauce/soy ingredients, cocoa, whipped topping, broth or unspecified garnish. Read current ingredient labels for added fats; generic nutrient values do not establish brand composition.',
        '- Plain water may be added as necessary; this changes texture, not fat per whole recipe. Do not add uncounted sauces, spices, garnishes or side dishes.',
        '- Egg dishes must reach 160°F (71°C) throughout. Milk/egg allergens are explicit; noodles may have cross-contact warnings.',
        '- Calories/protein below are generic estimates for context, not complete nutritional analysis. The recipes are not kitchen-tested.', '',
        '## Summary', '',
        '| ID | Dish | Estimated fat (g) | kcal | Protein (g) | Self-screen |',
        '|---|---|---:|---:|---:|---|']
    details=[]
    seen=set()
    for r in data['recipes']:
        assert r['id'] not in seen
        seen.add(r['id'])
        assert r['servings'] > 0
        fat=base_fat=kcal=protein=Decimal('0')
        rows=[]
        for i in r['ingredients']:
            g=Decimal(str(i['grams'])); f=Decimal(str(i['fat_g_per_100g']))
            assert g >= 0 and f >= 0
            term=g*f/100
            base_fat+=term
            if 'crosscheck_dry_fat_g_per_100g' in i:
                dry_fat=Decimal(str(i['crosscheck_dry_fat_g_per_100g']))
                cooking_yield=Decimal(str(i['cooked_per_dry_yield']))
                assert dry_fat >= 0 and cooking_yield > 0
                term=max(term,g*dry_fat/100/cooking_yield)
            fat+=term
            kcal+=g*Decimal(str(i['kcal_per_100g']))/100
            protein+=g*Decimal(str(i['protein_g_per_100g']))/100
            rows.append(f"| {i['ndb_no']} | {i['description']} | {g} | {f} | {term:.5f} |")
        yield_=Decimal(str(r['servings']))
        fat/=yield_;kcal/=yield_;protein/=yield_
        verdict='UNDER 0.50 (pending E)' if fat < Decimal('.50') else 'FAIL'
        assert fat < Decimal('.50'), (r['id'],fat)
        lines.append(f"| {r['id']} | {r['name']} | {fat:.5f} | {kcal:.0f} | {protein:.1f} | {verdict} |")
        details += ['',f"## {r['id']} — {r['name']}",'', '**Yield:** 1 entire portion. ' + r['note'], '',
            '| NDB | Ingredient / state | Grams | Fat g/100 g | Fat contribution (g) |',
            '|---|---|---:|---:|---:|',*rows,'',
            (f'**Total estimated screening fat: {fat:.5f} g** (higher of cooked and dry-proxy contributions; base ingredient sum {base_fat/yield_:.5f} g). Approximately {kcal:.0f} kcal and {protein:.1f} g protein.' if any('crosscheck_dry_fat_g_per_100g' in i for i in r['ingredients']) else f'**Total estimated fat: {fat:.5f} g.** Approximately {kcal:.0f} kcal and {protein:.1f} g protein.'), '', '**Method:** ' + r['method'], '']
    lines+=details+['## Research synthesis and corrections', '',
        '- Agent A supplied the no-oil tomato/basil approach and water-based soup direction; Agent B supplied SR28 ingredient screening, cooked rice/rice-noodle/mung-bean-noodle alternatives and the warning that rounded zeros add up.',
        '- C-B1 uses baked potato 0.13 rather than 0.10 g/100 g. C-B2 uses raw apple 0.17. Garlic is 0.50, pepper 3.26, cinnamon 1.24, vanilla 0.06 g/100 g; each is counted.',
        '- C-D2/C-D4 explicitly weigh potato RAW (0.09 g/100 g), then cook it fully, correcting ambiguous weight/state and under-specified cooking time.',
        '- C-D3 withdraws soy sauce and reduces potato/mushroom/carrot quantities; cider vinegar replaces soy, so flavor is tangy rather than soy-savory.',
        '- C-D5 withdraws the 50 g spaghetti version (0.93 g/100 g pasta, too much after vegetables), replacing it with weighed cooked plain rice noodles (0.20 g/100 g).',
        '- V1 yogurt-heavy parfait and cocoa/whipped-topping dessert are withdrawn. No claim that all v1 dishes were below 0.50 g survives this revision.',
        '- Combining two individually passing recipes can exceed 0.50 g: add estimates for the entire meal. These calculations are not a recommendation to keep meals at that limit.', '',
        '## References', '',
        '- USDA SR28 mirror: https://github.com/grf/sr28',
        '- A/B/E evidence and decisions: https://github.com/jetmanmuller/Low-Fat-Foods/issues/1',
        '- FDA label rounding: https://www.ecfr.gov/current/title-21/section-101.9 ; nutrient claims: https://www.ecfr.gov/current/title-21/section-101.62',
        '- AHA dietary fats: https://www.heart.org/en/healthy-living/healthy-eating/eat-smart/fats/fats-in-foods',
        '- USDA egg safety: https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/eggs/shell-eggs-farm-table', '',
        '**Reproduce:** `' + data.get('check_command', 'python3 scripts/agent_c_calc.py --check') + '` verifies this report against the small versioned nutrient snapshot. It does not independently verify USDA source accuracy, current product labels, laboratory composition or culinary outcomes.', '']
    return '\n'.join(lines)

if __name__ == '__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--check',action='store_true')
    parser.add_argument('--data', type=Path, default=DATA)
    parser.add_argument('--output', type=Path, default=OUT)
    args=parser.parse_args()
    data=json.loads(args.data.read_text())
    report=build(data)
    if args.check:
        assert args.output.read_text()==report,'Report is stale; rerun without --check.'
        print(f'PASS: {len(data["recipes"])} recipes, strict <0.50 g screening, report matches snapshot (NUTRIENT CHECK ONLY; NEUTROPENIA HOLD).')
    else:
        args.output.write_text(report)
        print(args.output)
