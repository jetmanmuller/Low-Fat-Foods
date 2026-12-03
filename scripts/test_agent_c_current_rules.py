import copy
import json
import unittest
from decimal import Decimal

import agent_c_current_rules as current


class CurrentRulesTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(current.DATA.read_text())

    def test_generated_report_matches(self):
        self.assertEqual(current.build(self.data), current.REPORT.read_text())

    def test_meal_three_grams_is_inclusive(self):
        self.assertTrue(current.within_limit('3.000000', 'meal'))
        self.assertFalse(current.within_limit('3.000001', 'meal'))

    def test_snack_dessert_other_one_gram_is_inclusive(self):
        for category in ('snack', 'dessert', 'side', 'drink', 'condiment'):
            self.assertTrue(current.within_limit('1', category))
            self.assertFalse(current.within_limit('1.000001', category))

    def test_unknown_category_cannot_gain_meal_budget(self):
        with self.assertRaises(ValueError):
            current.within_limit('.8', 'misc')

    def test_missing_fat_is_not_zero(self):
        recipe = copy.deepcopy(self.data['recipes'][0])
        recipe['ingredients'][0]['per_100g']['fat_g'] = None
        with self.assertRaises(ValueError):
            current.calculate(recipe)

    def test_missing_secondary_nutrient_stays_unknown(self):
        recipe = copy.deepcopy(self.data['recipes'][0])
        recipe['ingredients'][0]['per_100g']['saturated_fat_g'] = None
        self.assertIsNone(current.calculate(recipe)['saturated_fat_g'])

    def test_no_prerounding_of_ingredient_fat(self):
        recipe = copy.deepcopy(self.data['recipes'][0])
        recipe['ingredients'] = [copy.deepcopy(recipe['ingredients'][0])] * 2
        for item in recipe['ingredients']:
            item['grams'] = '100'
            item.pop('cooked_sensitivity', None)
            item['per_100g']['fat_g'] = '.500001'
        self.assertEqual(current.calculate(recipe)['fat_g'], Decimal('1.000002'))

    def test_all_29_v6_recipes_have_explicit_current_replacements(self):
        original = json.loads((current.ROOT / 'recipes/agent-C-v6-cooked-review.json').read_text())
        replacements = [r for r in self.data['recipes'] if r['id'].startswith('C7-V6-')]
        self.assertEqual({r['replaces_recipe_id'] for r in replacements},
                         {r['id'] for r in original['recipes']})
        self.assertEqual(len(replacements), 29)
        banned = {'09316', '02044', '11297', '02045', '02049', '02063', '02064', '02065', '11135',
                  '11090', '11260', '11266', '11457', '11252', '11116'}
        for recipe in replacements:
            self.assertIn(recipe['kind'], ('side', 'snack'))
            self.assertLessEqual(current.calculate(recipe)['fat_g'], Decimal('1'))
            self.assertFalse(banned & {i['ndb_no'] for i in recipe['ingredients']})

    def test_two_complete_dinners_preserve_margin_and_protein(self):
        dinners = [r for r in self.data['recipes'] if r['id'].startswith('C7-E')]
        self.assertEqual(len(dinners), 2)
        for recipe in dinners:
            values = current.calculate(recipe)
            self.assertEqual(recipe['course'], 'meal')
            self.assertLessEqual(values['fat_g'], Decimal('2.5'))
            self.assertGreaterEqual(values['protein_g'], Decimal('30'))
            self.assertGreaterEqual(values['kcal'], Decimal('390'))
        cod = next(r for r in dinners if r['id'] == 'C7-E1')
        self.assertTrue(any('145°F' in step for step in cod['steps']))
        self.assertIn('15019', {i['ndb_no'] for i in cod['ingredients']})
        egg = next(r for r in dinners if r['id'] == 'C7-E2')
        self.assertTrue(any('160°F' in step for step in egg['steps']))

    def test_three_distinct_new_savory_snacks(self):
        recipes = [r for r in self.data['recipes'] if r['id'].startswith('C7-N')]
        self.assertEqual(len(recipes), 3)
        banned_variation_bases = {'09003', '09238', '01118', '01256'}
        for recipe in recipes:
            self.assertEqual(recipe['course'], 'snack')
            self.assertTrue(current.calculate(recipe)['passes'])
            self.assertFalse(banned_variation_bases & {i['ndb_no'] for i in recipe['ingredients']})
        # User 18:14:54 rejects nuts; the prior measured peanut is removed.
        self.assertNotIn('16390', {i['ndb_no'] for r in recipes for i in r['ingredients']})
        noodle = next(r for r in recipes if r['id'] == 'C7-N3')
        self.assertIn('no peanuts', noodle['name'])
        self.assertEqual(current.calculate(noodle)['fat_g'], Decimal('0.419'))
        popcorn = next(i for r in recipes for i in r['ingredients'] if i['ndb_no'] == '19806')
        self.assertIn('AFTER popping', popcorn['label'])
        white = next(i for r in recipes for i in r['ingredients'] if i['ndb_no'] == '16051')
        self.assertIn('NOT drained', white['label'])

    def test_dried_labels_cannot_use_fresh_source_description(self):
        ingredient = copy.deepcopy(self.data['recipes'][0]['ingredients'][0])
        ingredient['ndb_no'] = '02066'
        ingredient['label'] = 'Packaged DRIED spearmint'
        ingredient['usda_description'] = 'Peppermint, fresh'
        ingredient['produce_route'] = 'other-assumed-allowed'
        with self.assertRaises(ValueError):
            current.validate_route(ingredient)

    def test_course_is_explicit_and_consistent(self):
        for recipe in self.data['recipes']:
            self.assertEqual(recipe['course'], 'meal' if recipe['kind'] == 'meal' else 'snack')
        recipe = copy.deepcopy(next(r for r in self.data['recipes'] if r['kind'] == 'side'))
        recipe['course'] = 'meal'
        with self.assertRaises(ValueError):
            current.calculate(recipe)

    def test_dried_mint_is_not_fresh_peppermint_proxy(self):
        mint = [i for r in self.data['recipes'] for i in r['ingredients']
                if 'DRIED spearmint' in i['label']]
        self.assertEqual(len(mint), 4)
        for ingredient in mint:
            self.assertEqual(ingredient['ndb_no'], '02066')
            self.assertEqual(ingredient['usda_description'], 'Spearmint, dried')
            self.assertEqual(ingredient['per_100g']['fat_g'], '6.03')

    def test_v6_handling_steps_do_not_introduce_unlisted_fruit(self):
        for recipe in self.data['recipes']:
            if not recipe['id'].startswith('C7-V6-'):
                continue
            ids = {i['ndb_no'] for i in recipe['ingredients']}
            first = recipe['steps'][0]
            if '09200' not in ids:
                self.assertNotIn('orange', first)
            if not ids & {'09252', '09003'}:
                self.assertNotIn('apple or pear', first)
            self.assertNotIn('table below', first)

    def test_six_assigned_salads_dressings_include_whole_portion(self):
        assigned = [r for r in self.data['recipes'] if r['id'].startswith('C7-R')]
        self.assertEqual(len(assigned), 6)
        for recipe in assigned:
            self.assertEqual(recipe['servings'], 1)
            self.assertIn(recipe['kind'], ('side', 'condiment'))
            self.assertLessEqual(current.calculate(recipe)['fat_g'], Decimal('1'))

    def test_higher_cooked_sensitivity_is_used(self):
        recipe = copy.deepcopy(self.data['recipes'][0])
        recipe['ingredients'] = [recipe['ingredients'][0]]
        recipe['ingredients'][0]['grams'] = '100'
        values = current.calculate(recipe)
        self.assertEqual(values['base_fat_g'], Decimal('1.51'))
        self.assertEqual(values['fat_g'], Decimal('2.325'))
        recipe['ingredients'][0]['cooked_sensitivity']['assumed_cooked_grams_per_dry_gram'] = '0'
        with self.assertRaises(ValueError):
            current.calculate(recipe)

    def test_invalid_weights_and_servings_fail_closed(self):
        for bad in ('-1', 'NaN', 'Infinity', None, True, 'bad'):
            recipe = copy.deepcopy(self.data['recipes'][0])
            recipe['ingredients'][0]['grams'] = bad
            with self.assertRaises(ValueError):
                current.calculate(recipe)
        for bad in (0, -1, '.5'):
            recipe = copy.deepcopy(self.data['recipes'][0])
            recipe['servings'] = bad
            with self.assertRaises(ValueError):
                current.calculate(recipe)

    def test_raw_or_frozen_hard_to_clean_produce_is_not_allowed(self):
        for ndb in ('09316', '11090', '11135', '11457', '02044', '02049', '02063', '02064', '02065', '11260'):
            recipe = copy.deepcopy(self.data['recipes'][0])
            ingredient = recipe['ingredients'][0]
            ingredient['ndb_no'] = ndb
            ingredient['produce_route'] = 'other-assumed-allowed'
            recipe['steps'] = ['Cook thoroughly; freezing is not an exemption.']
            with self.assertRaises(ValueError):
                current.calculate(recipe)

    def test_canned_produce_route_is_form_specific(self):
        ingredient = next(i for r in self.data['recipes'] for i in r['ingredients']
                          if i['ndb_no'] == '11264')
        current.validate_route(ingredient)
        altered = copy.deepcopy(ingredient)
        altered['produce_route'] = 'scrub-clean-whole'
        with self.assertRaises(ValueError):
            current.validate_route(altered)

    def test_duplicate_id_and_unknown_double_check_rejected(self):
        data = copy.deepcopy(self.data)
        data['recipes'][1]['id'] = data['recipes'][0]['id']
        with self.assertRaises(ValueError):
            current.build(data)
        data = copy.deepcopy(self.data)
        data['recipes'][0]['ingredients'][0]['double_check'] = ['not-listed']
        with self.assertRaises(ValueError):
            current.build(data)

    def test_old_limit_cannot_silently_replace_updated_rules(self):
        data = copy.deepcopy(self.data)
        data['limits_g']['meal'] = '.5'
        with self.assertRaises(ValueError):
            current.build(data)

    def test_pending_status_is_not_clinical_clearance(self):
        data = copy.deepcopy(self.data)
        data['recipes'][0]['clinical_status'] = 'Safe for the patient'
        with self.assertRaises(ValueError):
            current.build(data)

    def test_all_current_recipes_pass_and_canned_states_are_explicit(self):
        for recipe in self.data['recipes']:
            self.assertTrue(current.calculate(recipe)['passes'], recipe['id'])
        pinto = [i for r in self.data['recipes'] for i in r['ingredients']
                 if i['ndb_no'] == '16345']
        self.assertTrue(pinto)
        self.assertTrue(all('DRAINED' in i['label'] for i in pinto))

    def test_combined_plate_can_fail_although_components_pass(self):
        recipes = {r['id']: r for r in self.data['recipes']}
        pasta = current.calculate(recipes['C7-M1'])['fat_g']
        dessert = current.calculate(recipes['C7-S3'])['fat_g']
        self.assertTrue(current.within_limit(pasta, 'meal'))
        self.assertTrue(current.within_limit(dessert, 'dessert'))
        self.assertFalse(current.within_limit(pasta + dessert, 'meal'))


if __name__ == '__main__':
    unittest.main()
