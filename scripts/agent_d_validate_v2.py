"""Check v2 D recipe math using the SR28 values recorded in the JSON.

This does not independently verify the source data, ingredient eligibility,
food safety, the kitchen method, or the fat content of purchased products.
"""
import json
from decimal import Decimal
from pathlib import Path

research = Path(__file__).resolve().parents[1] / 'research'
recipes = []
for name in ('agent-D-v2-desserts.json', 'agent-D-v2-savory-snacks.json'):
    recipes.extend(json.loads((research / name).read_text())['recipes'])
seen = set()
for recipe in recipes:
    assert recipe['id'] not in seen
    seen.add(recipe['id'])
    servings = Decimal(str(recipe['servings']))
    assert servings > 0 and recipe['category'] == 'snack'
    assert recipe['double_check'] and recipe['method']
    for field, result in [('fat_g_per_100g', 'fat_g'),
                          ('saturated_fat_g_per_100g', 'saturated_fat_g'),
                          ('cholesterol_mg_per_100g', 'cholesterol_mg')]:
        assert all(Decimal(str(i['grams'])) >= 0 and Decimal(str(i[field])) >= 0 for i in recipe['ingredients'])
        value = sum(Decimal(str(i['grams'])) * Decimal(str(i[field])) / 100 for i in recipe['ingredients']) / servings
        assert abs(value - Decimal(str(recipe['estimates_per_serving'][result]))) < Decimal('0.000000001')
        if result == 'fat_g':
            oats = sum(Decimal(str(i['grams'])) for i in recipe['ingredients'] if i['ndb'] == '08120')
            screened = value + oats * (Decimal('1.52') * Decimal('5.78') - Decimal('6.52')) / 100 / servings
            assert abs(screened - Decimal(str(recipe['screened_fat_per_serving_g']))) < Decimal('0.000000001')
            assert screened <= 1
print(f'{len(recipes)} snack/dessert math checks passed; no independent nutrient or safety verification')
