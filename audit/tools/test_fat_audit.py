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



class Neutropenic(unittest.TestCase):
    """NFS guardrails (#User neutropenia update, 2026-12-02)."""
    import nfs as _nfs

    def _r(self, slug, ings, steps):
        r = Recipe(slug=slug, title=slug, category="sides-and-salads", servings=1, serving_desc="t",
                   origin="test", ingredients=ings, steps=steps)
        return r

    def test_fresh_juice_is_swapped_to_pasteurized(self):
        r = self._r("t-juice", [I("1 Tbsp fresh lime juice", "09160", 15)], ["Simmer it."])
        fa.apply_neutropenic_overlay(r)
        self.assertEqual(r.ingredients[0].ndb, "09161")
        self.assertIn("pasteurized", r.ingredients[0].text)

    def test_unreviewed_recipe_is_on_hold(self):
        r = self._r("t-unreviewed-slug", [I("100 g canned peaches", "09237", 100)], ["Open the can."])
        self.assertEqual(self._nfs.screen(r, fa.usda())["verdict"], "N-HOLD")

    def test_manual_verdicts(self):
        h = self._nfs.handling()
        try:
            h["t-a"] = {"raw_ndbs": ["09316"]}          # raw strawberries
            h["t-b"] = {"raw_ndbs": ["09040"]}          # peeled banana only
            h["t-c"] = {"raw_ndbs": []}
            h["t-d"] = {"raw_ndbs": [], "frozen_uncooked": True}
            h["t-e"] = {"raw_ndbs": []}                 # sprouts are OUT even if "cooked"
            berries = [I("berries", "09316", 100)]
            self.assertEqual(self._nfs.screen(self._r("t-a", berries, []), fa.usda())["verdict"], "N-HOLD")
            self.assertEqual(self._nfs.screen(self._r("t-b", [I("banana", "09040", 100)], []), fa.usda())["verdict"],
                             "N-CARE-TEAM")
            self.assertEqual(self._nfs.screen(self._r("t-c", berries, []), fa.usda())["verdict"], "N-OK")
            self.assertEqual(self._nfs.screen(self._r("t-d", berries, []), fa.usda())["verdict"], "N-HOLD")
            self.assertEqual(self._nfs.screen(self._r("t-e", [I("sprouts", "11043", 50)], []), fa.usda())["verdict"],
                             "N-HOLD")
        finally:
            for k in ("t-a", "t-b", "t-c", "t-d", "t-e"):
                h.pop(k, None)

    def test_every_ingredient_classified_and_every_page_has_hold_banner(self):
        approved, _ = fa.load_specs()
        classes = self._nfs.classes()
        for r in approved:
            for i in r.ingredients:
                self.assertIn(i.ndb, classes, f"{r.slug}: {i.ndb} has no NFS class")
            page = fa.render_recipe(r)
            self.assertIn("NEUTROPENIA HOLD", page.split("\n", 3)[2], r.slug)
        self.assertIn("NEUTROPENIA HOLD", fa.render_index(approved))

    def test_no_raw_juice_left(self):
        approved, _ = fa.load_specs()
        H = fa.neutro_overlay()
        kept = []
        for r in approved:
            if H.get(r.slug, {}).get("keep_fresh_juice"):
                kept.append(r.slug)
                for i in r.ingredients:
                    if i.ndb in fa.JUICE_SWAP:
                        self.assertIn("simmered", i.text, r.slug)   # fresh juice only when cooked in
                continue
            self.assertFalse([i for i in r.ingredients if i.ndb in fa.JUICE_SWAP], r.slug)
        self.assertEqual(sorted(kept), ["ginger-lime-rice-noodle-vegetable-bowl", "kidney-bean-sweet-potato-bowl"])

    def test_method_water_is_on_ingredient_list(self):
        approved, _ = fa.load_specs()
        bad = {r.slug: fa.water_mismatches(r) for r in approved if fa.water_mismatches(r)}
        self.assertEqual(bad, {})
        r = fa.Recipe(slug="t", title="t", category="sides-and-salads", servings=1, serving_desc="1",
                      origin="t", source_url="t", ingredients=[fa.I("1 g salt", "02047", 1)],
                      steps=["Simmer with 2 Tbsp water."])
        self.assertTrue(fa.water_mismatches(r))

if __name__ == "__main__":
    unittest.main(verbosity=1)
