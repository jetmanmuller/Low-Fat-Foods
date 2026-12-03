import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class CholesterolReviewTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / 'research/agent-C-cholesterol-saturated-fat-review.json').read_text())

    def test_rankings_are_ten_known_values_each(self):
        for metric, field in (('chol', 'cholesterol_mg'), ('sat', 'saturated_fat_g')):
            rows = self.data['top10'][metric]
            self.assertEqual(len(rows), 10)
            self.assertEqual([r['rank'] for r in rows], list(range(1, 11)))
            values = [r[field] for r in rows]
            self.assertEqual(values, sorted(values, reverse=True))
            self.assertTrue(all(v is not None for v in values))

    def test_unknowns_are_not_claimed_zero(self):
        self.assertEqual(self.data['recipe_count'], 379)
        self.assertEqual(self.data['unknown_cholesterol'], 11)
        self.assertEqual(self.data['unknown_saturated_fat'], 2)

    def test_every_row_has_pinned_source_and_action_or_reason(self):
        for rows in self.data['top10'].values():
            for row in rows:
                self.assertIn('/' + self.data['snapshot'] + '/approved-recipes/', row['source'])
                self.assertTrue(row.get('proposal') or row.get('leave_reason'))

    def test_numeric_proposals_do_not_raise_fat_or_ranked_nutrient(self):
        for metric, field in (('chol', 'cholesterol_mg'), ('sat', 'saturated_fat_g')):
            for row in self.data['top10'][metric]:
                if not row.get('proposal'):
                    continue
                proposed = row['proposal']
                self.assertLessEqual(proposed['screened_fat_g'], row['screened_fat_g'])
                self.assertLess(proposed[field], row[field])
                self.assertGreater(proposed['new_grams_in_batch'], 0)

    def test_attention_flags_are_inclusive_and_not_rejection_rules(self):
        flags = self.data['flag_proposal']
        self.assertEqual(flags['cholesterol_mg_at_least'], 100)
        self.assertEqual(flags['saturated_fat_g_at_least'], 1)
        self.assertIn('not clinical thresholds', flags['meaning'])
        self.assertEqual(sum(r['cholesterol_mg'] >= 100 for r in self.data['top10']['chol']), 3)
        self.assertEqual(sum(r['saturated_fat_g'] >= 1 for r in self.data['top10']['sat']), 1)


if __name__ == '__main__':
    unittest.main()
