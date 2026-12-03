import unittest
from agent_c_care_team_questions import is_borderline_reason


class CareTeamCountTests(unittest.TestCase):
    def test_both_borderline_prefixes_are_counted(self):
        self.assertTrue(is_borderline_reason('borderline produce: soil between layers'))
        self.assertTrue(is_borderline_reason('borderline produce (uncertain): confirm with user'))
        self.assertTrue(is_borderline_reason('Borderline produce (uncertain cleaning route)'))

    def test_unrelated_flags_are_not_produce(self):
        self.assertFalse(is_borderline_reason('other ingredient: live-culture yogurt'))
        self.assertFalse(is_borderline_reason('cholesterol: fish / shellfish'))
        self.assertFalse(is_borderline_reason(''))


if __name__ == '__main__':
    unittest.main()
