"""Regression checks for A's current-rule proposal data; not a medical safety audit.

Run: python -m unittest discover -s research -p 'test_agent_a_v2.py'
"""
import csv
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class CandidateDataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (ROOT / 'research/data/agent-a-v2-recipes.json').open() as f:
            cls.recipes = json.load(f)
        with (ROOT / 'audit/data/usda_sr28_fat.csv').open(newline='') as f:
            cls.foods = {r['ndb']: r for r in csv.DictReader(f)}

    def test_unique_categories_and_documented_flags(self):
        self.assertEqual(len(self.recipes), len({r['id'] for r in self.recipes}))
        for r in self.recipes:
            with self.subTest(recipe=r['id']):
                self.assertIn(r['course'], {'meal', 'snack'})
                self.assertIn(r['category'], {'mains', 'breakfast', 'snacks'})
                self.assertGreater(r['serves'], 0)
                self.assertTrue(r['double_check'])
                self.assertTrue(r['method'])
                self.assertTrue(r['clinical_status'].startswith('PRELIMINARY'))

    def test_fat_and_secondary_nutrients_recomputed_from_csv(self):
        fields = [('fat_g_per_100g', 'estimated_total_fat_g_per_serving'),
                  ('satfat_g_per_100g', 'estimated_saturated_fat_g_per_serving'),
                  ('chol_mg_per_100g', 'estimated_cholesterol_mg_per_serving')]
        for r in self.recipes:
            with self.subTest(recipe=r['id']):
                for ing in r['ingredients']:
                    self.assertIn(ing['ndb'], self.foods)
                    self.assertGreaterEqual(ing['grams'], 0)
                    self.assertEqual(ing['sr28_description'], self.foods[ing['ndb']]['description'])
                    self.assertEqual(ing['fat_g_per_100g'], float(self.foods[ing['ndb']]['fat_g_per_100g']))
                for column, output in fields:
                    values = [self.foods[i['ndb']][column] for i in r['ingredients']]
                    expected = (sum(i['grams'] * float(v) / 100 for i, v in zip(r['ingredients'], values))
                                / r['serves']) if all(v != '' for v in values) else None
                    if expected is None:
                        self.assertIsNone(r[output])
                    else:
                        self.assertAlmostEqual(r[output], expected, delta=0.000051)
                self.assertLessEqual(r['estimated_total_fat_g_per_serving'],
                                     3.0 if r['course'] == 'meal' else 1.0)


if __name__ == '__main__':
    unittest.main()
