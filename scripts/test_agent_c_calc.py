import copy
import json
import unittest
from agent_c_calc import DATA, OUT, ROOT, build

class RecipeReportTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(DATA.read_text())

    def test_report_current(self):
        self.assertEqual(build(self.data), OUT.read_text())
        self.assertEqual(len(self.data['recipes']), 13)

    def test_v4_report_current(self):
        data = json.loads((ROOT / 'recipes/agent-C-v4-gap-fillers.json').read_text())
        report = (ROOT / 'recipes/agent-C-v4-gap-fillers.md').read_text()
        self.assertEqual(build(data), report)
        self.assertEqual(len(data['recipes']), 6)

    def test_missing_fat_is_not_zero(self):
        del self.data['recipes'][0]['ingredients'][0]['fat_g_per_100g']
        with self.assertRaises(KeyError):
            build(self.data)

    def test_v5_report_current(self):
        data = json.loads((ROOT / 'recipes/agent-C-v5-portable-and-quick.json').read_text())
        report = (ROOT / 'recipes/agent-C-v5-portable-and-quick.md').read_text()
        self.assertEqual(build(data), report)
        self.assertEqual(len(data['recipes']), 6)

    def test_v6_report_and_holds(self):
        data = json.loads((ROOT / 'recipes/agent-C-v6-cooked-review.json').read_text())
        report = (ROOT / 'recipes/agent-C-v6-cooked-review.md').read_text()
        self.assertEqual(build(data), report)
        self.assertEqual(len(data['recipes']), 29)
        self.assertTrue(report.startswith('> **NEUTROPENIA HOLD'))
        for recipe in data['recipes']:
            self.assertIn('HOLD', recipe['clinical_status'])
            self.assertEqual(recipe['raw_ndbs'], [])
            self.assertEqual(recipe['post_cook_additions'], [])
            self.assertFalse(recipe['frozen_uncooked'])

    def test_dry_crosscheck_can_fail_cooked_pass(self):
        data = copy.deepcopy(self.data)
        ingredient = dict(ndb_no='TEST', description='cooked starch', grams=100,
            fat_g_per_100g=0.2, kcal_per_100g=1, protein_g_per_100g=0,
            crosscheck_dry_fat_g_per_100g=1.2, cooked_per_dry_yield=2)
        data['recipes'][0]['ingredients'] = [ingredient]
        with self.assertRaises(AssertionError):
            build(data)

    def test_half_gram_fails(self):
        data = copy.deepcopy(self.data)
        data['recipes'][0]['ingredients'] = [dict(ndb_no='TEST', description='boundary', grams=100, fat_g_per_100g=0.50, kcal_per_100g=1, protein_g_per_100g=0)]
        with self.assertRaises(AssertionError):
            build(data)

    def test_small_contributions_are_not_rounded_first(self):
        data = copy.deepcopy(self.data)
        data['recipes'][0]['ingredients'] = [dict(ndb_no='TEST', description='small', grams=100, fat_g_per_100g=0.24999, kcal_per_100g=1, protein_g_per_100g=0)] * 2
        self.assertIn('0.49998', build(data))

    def test_report_rejects_negative_weight(self):
        self.data['recipes'][0]['ingredients'][0]['grams'] = -1
        with self.assertRaises(AssertionError):
            build(self.data)

    def test_unique_ids_required(self):
        self.data['recipes'][1]['id'] = self.data['recipes'][0]['id']
        with self.assertRaises(AssertionError):
            build(self.data)

if __name__ == '__main__':
    unittest.main()
