#!/usr/bin/env python3
"""Guardrail tests for the fat audit engine (requested by Agent A, comments A16/A17).

Run:  python3 audit/tools/test_fat_audit.py
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(__file__))
import fat_audit as fa  # noqa: E402
from fat_audit import I, Recipe  # noqa: E402


def recipe(ings, servings=1):
    return Recipe(slug="t", title="t", category="snacks", servings=servings, serving_desc="t",
                  origin="test", ingredients=ings)


class Thresholds(unittest.TestCase):
    def setUp(self):
        fa.usda()["T0050"] = {"desc": "Test food fifty", "fat": 0.50, "sat": 0.1, "chol": 0.0}

    def tearDown(self):
        fa.usda().pop("T0050", None)

    def test_exactly_half_gram_fails(self):
        self.assertEqual(recipe([I("100 g", "T0050", 100)]).verdict(), "REJECT")

    def test_just_under_half_gram_passes(self):
        self.assertEqual(recipe([I("99.99 g", "T0050", 99.99)]).verdict(), "FAT-FREE")

    def test_trace_tier(self):
        self.assertEqual(recipe([I("19 g", "T0050", 19)]).verdict(), "TRACE")      # 0.095 g
        self.assertEqual(recipe([I("20 g", "T0050", 20)]).verdict(), "FAT-FREE")   # 0.100 g


class FailClosed(unittest.TestCase):
    def setUp(self):
        fa.usda()["TBLNK"] = {"desc": "Test food with blank fat", "fat": None, "sat": None, "chol": None}

    def tearDown(self):
        fa.usda().pop("TBLNK", None)

    def test_blank_fat_is_no_data_not_pass(self):
        r = recipe([I("water", "14411", 100), I("mystery", "TBLNK", 1)])
        self.assertEqual(r.verdict(), "NO-DATA")

    def test_blank_sat_reported_unknown(self):
        fa.usda()["TBLNK"]["fat"] = 0.0
        r = recipe([I("mystery", "TBLNK", 10)])
        self.assertIsNone(r.totals()["sat"])

    def test_missing_ndb_raises(self):
        with self.assertRaises(KeyError):
            recipe([I("nonexistent", "99999", 10)]).verdict()

    def test_negative_grams_raise(self):
        with self.assertRaises(ValueError):
            recipe([I("water", "14411", -5)]).verdict()

    def test_nonpositive_servings_raise(self):
        with self.assertRaises(ValueError):
            recipe([I("water", "14411", 5)], servings=0).verdict()


class DryBasis(unittest.TestCase):
    def test_adzuki_dry_basis_is_stricter(self):
        r = recipe([I("adzuki", "16002", 220)])          # cooked basis 0.22 g; dry basis 220*0.53/100/2.4 = 0.486
        self.assertAlmostEqual(r.totals()["fat"], 0.22, places=3)
        self.assertAlmostEqual(r.legume_dry_basis_fat(), 220 * 0.53 / 100 / 2.4, places=3)
        self.assertEqual(r.verdict(), "FAT-FREE")
        self.assertEqual(recipe([I("adzuki", "16002", 230)]).verdict(), "REJECT")   # 0.508 on dry basis

    def test_no_legumes_no_crosscheck(self):
        self.assertIsNone(recipe([I("water", "14411", 100)]).legume_dry_basis_fat())


class Bans(unittest.TestCase):
    def ban(self, ndb, label=""):
        return fa.auto_ban_reason(ndb, fa.usda()[ndb]["desc"], label)

    def test_oils_group_banned(self):
        self.assertTrue(self.ban("04660"))             # palm kernel oil

    def test_cocoa_banned(self):
        self.assertTrue(self.ban("19165"))

    def test_fat_free_whipped_topping_banned(self):
        self.assertTrue(self.ban("01200"))             # Reddi Wip Fat Free

    def test_fish_and_nuts_groups_banned(self):
        self.assertTrue(self.ban("15269"))             # cod
        self.assertTrue(self.ban("12061"))             # almonds

    def test_whole_egg_and_full_fat_dairy_banned(self):
        self.assertTrue(self.ban("01123"))             # egg, whole
        self.assertTrue(self.ban("01077"))             # whole milk
        self.assertTrue(self.ban("01293"))             # whole-milk Greek yogurt

    def test_worcestershire_needs_fish_free_label(self):
        self.assertTrue(self.ban("06971"))
        self.assertFalse(self.ban("06971", "fish-free (vegan) Worcestershire only"))

    def test_database_zero_egg_products_need_proxy(self):
        self.assertTrue(self.ban("01226", "fat free egg substitute"))
        self.assertTrue(self.ban("01172", "frozen whites"))

    def test_fat_free_ice_cream_conditional(self):
        self.assertTrue(self.ban("19867"))
        self.assertFalse(self.ban("19867", "skim milk first; no cream, oil or mono- and diglycerides"))

    def test_broth_and_buttermilk_flagged(self):
        self.assertTrue(fa.auto_ban_reason("06700", "Soup, vegetable broth, ready to serve", ""))
        self.assertTrue(fa.auto_ban_reason("01088", "Milk, buttermilk, fluid, cultured, lowfat", ""))

    def test_soy_foods_banned_but_soy_sauce_allowed(self):
        self.assertTrue(self.ban("16112"))             # miso
        self.assertFalse(self.ban("16424"))            # low-sodium soy sauce

    def test_allowlisted_names_pass(self):
        for ndb in ("18373", "08101", "01180", "42304", "16070", "02014", "01085", "01118", "19294"):
            self.assertFalse(self.ban(ndb), ndb)

    def test_manual_ban_flag_rejects(self):
        r = recipe([I("water", "14411", 100, banned="test ban")])
        self.assertEqual(r.verdict(), "REJECT")


class Specs(unittest.TestCase):
    def test_every_approved_spec_passes_and_slugs_unique(self):
        approved, rejected = fa.load_specs()
        slugs = [r.slug for r in approved]
        self.assertEqual(len(slugs), len(set(slugs)))
        for r in approved:
            self.assertIn(r.verdict(), ("TRACE", "FAT-FREE"), r.slug)
            self.assertIn(r.category, fa.CATEGORY_TITLES, r.slug)


if __name__ == "__main__":
    unittest.main(verbosity=1)
