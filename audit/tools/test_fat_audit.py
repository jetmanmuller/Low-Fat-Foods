#!/usr/bin/env python3
"""Guardrail tests for the fat audit engine (requested by Agent A, comments A16/A17).

Run:  python3 audit/tools/test_fat_audit.py
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(__file__))
import fat_audit as fa  # noqa: E402
import re  # noqa: E402
import rules_v2  # noqa: E402
from fat_audit import I, Recipe  # noqa: E402


def recipe(ings, servings=1):
    return Recipe(slug="t", title="t", category="snacks", servings=servings, serving_desc="t",
                  origin="test", ingredients=ings)


class Thresholds(unittest.TestCase):
    """Standard v2 (#User 2026-12-03): at most 3 g per meal, at most 1 g per snack/dessert/etc."""
    def setUp(self):
        fa.usda()["T0050"] = {"desc": "Test food fifty", "fat": 0.50, "sat": 0.1, "chol": 0.0}

    def tearDown(self):
        fa.usda().pop("T0050", None)

    def meal(self, grams):
        return Recipe(slug="t", title="t", category="mains", servings=1, serving_desc="1 plate", origin="test",
                      ingredients=[I("x", "T0050", grams)])

    def test_snack_limit_is_one_gram_inclusive(self):
        self.assertEqual(recipe([I("200 g", "T0050", 200)]).verdict(), "PASS")      # exactly 1.00 g
        self.assertEqual(recipe([I("201 g", "T0050", 201)]).verdict(), "REJECT")    # 1.005 g

    def test_meal_limit_is_three_grams_inclusive(self):
        self.assertEqual(self.meal(600).verdict(), "PASS")                           # exactly 3.00 g
        self.assertEqual(self.meal(601).verdict(), "REJECT")
        self.assertEqual(self.meal(600).course_kind(), "meal")

    def test_side_portion_soup_counts_as_snack(self):
        r = Recipe(slug="t", title="t", category="soups-and-stews", servings=4,
                   serving_desc="1/4 of the batch (a small side portion)", origin="test", ingredients=[I("x", "T0050", 100)])
        self.assertEqual(r.course_kind(), "snack")
        self.assertEqual(r.limit(), 1.0)

    def test_trace_tier(self):
        self.assertEqual(recipe([I("19 g", "T0050", 19)]).verdict(), "TRACE")      # 0.095 g
        self.assertEqual(recipe([I("20 g", "T0050", 20)]).verdict(), "PASS")       # 0.100 g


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
        self.assertEqual(r.verdict(), "PASS")
        self.assertGreater(r.screened_fat(), r.totals()["fat"])       # the stricter basis is the one that counts

    def test_no_legumes_no_crosscheck(self):
        self.assertIsNone(recipe([I("water", "14411", 100)]).legume_dry_basis_fat())


class Bans(unittest.TestCase):
    """v2: ingredient-type bans are lifted; only the database-0.00 proxy rule remains. v1 bans are kept for the record."""
    def ban(self, ndb, label=""):
        return fa.auto_ban_reason(ndb, fa.usda()[ndb]["desc"], label)

    def v1(self, ndb, label=""):
        return fa.v1_ban_reason(ndb, fa.usda()[ndb]["desc"], label)

    def test_v2_lifts_type_bans(self):
        for ndb in ("04053", "15015", "12061", "01123", "01077", "19165", "16112", "05062"):
            self.assertFalse(self.ban(ndb), ndb)

    def test_v1_record_still_knows_the_old_bans(self):
        for ndb in ("04660", "19165", "01200", "15269", "12061", "01123", "01077", "16112"):
            self.assertTrue(self.v1(ndb), ndb)
        self.assertFalse(self.v1("16424"))            # low-sodium soy sauce was always allowed

    def test_database_zero_egg_products_need_proxy(self):
        self.assertTrue(self.ban("01226", "fat free egg substitute"))
        self.assertTrue(self.ban("01172", "frozen whites"))

    def test_manual_ban_flag_rejects(self):
        r = recipe([I("water", "14411", 100, banned="test ban")])
        self.assertEqual(r.verdict(), "REJECT")


class UserRulesV2(unittest.TestCase):
    import rules_v2 as _v2

    def _r(self, ings, steps=("Cook.",), slug="t-v2"):
        return Recipe(slug=slug, title="Broccoli Test", category="sides-and-salads", servings=1, serving_desc="t",
                      origin="test", ingredients=list(ings), steps=list(steps))

    def test_not_easy_to_scrub_produce_is_swapped(self):
        r = self._r([I("100 g broccoli florets", "11090", 100), I("4 g fresh basil", "02044", 4)],
                    ["Steam the broccoli florets, then stir in the fresh basil."])
        self._v2.apply(r, I)
        self.assertEqual([i.ndb for i in r.ingredients], ["11477", "02003"])
        self.assertNotIn("broccoli", r.steps[0].lower())
        self.assertIn("dried basil", r.steps[0])
        self.assertEqual(r.title, "Zucchini Test")

    def test_unswappable_no_item_fails_loudly(self):
        r = self._r([I("100 g blackberries", "09042", 100)])
        with self.assertRaises(ValueError):
            self._v2.apply(r, I)

    def test_double_check_flags(self):
        r = self._r([I("honey", "19296", 10), I("raisins", "09291", 20), I("chicken breast", "05062", 50),
                     I("apple", "09003", 100)])
        self._v2.apply(r, I)
        reasons = " ".join(w for _, w in self._v2.check_items(r, fa.usda()))
        # v3 (18:14Z): honey and cooked meat are user-approved, so only the dried fruit (prunes) stays flagged.
        self.assertNotIn("honey", reasons)
        self.assertIn("dried fruit", reasons)
        self.assertNotIn("cholesterol", reasons)
        self.assertEqual(len(self._v2.check_items(r, fa.usda())), 1)      # the apple is easy to scrub: not flagged

    def test_v3_user_decisions(self):
        """#User 2026-12-03 18:14Z: seafood other than fish, nuts, sauerkraut, whole egg, non-poultry deli meat are NO."""
        for ndb in ("15149", "15141", "15172", "12063", "16390", "11439", "01123", "01125", "07977", "10130",
                    "15151", "12061", "16098", "07024", "07254"):
            self.assertEqual(self._v2.rule(ndb)[0], "NO", ndb)
        for ndb in ("15019", "15121", "01124", "07046", "07933", "10060", "05062", "19296", "01014", "01186",
                    "01256", "06164"):
            self.assertNotEqual(self._v2.rule(ndb)[0], "NO", ndb)
        for ndb in ("19296", "01014", "01186", "01118", "01256", "06164", "15121"):
            self.assertEqual(self._v2.rule(ndb)[0], "OK", ndb)

    def test_v4_user_decisions(self):
        """#User 2026-12-03 20:44Z: many-part produce is NO (canned exempt); the answered items are OK."""
        for ndb in ("11109", "11112", "11116", "11143", "11291", "11246", "09132", "09070", "11011", "11052", "11300",
                    "11278", "11280", "11313", "11312", "11304", "09298", "09079", "11098", "11061", "09078", "16085"):
            self.assertEqual(self._v2.rule(ndb)[0], "NO", ndb)
        for ndb in ("11056", "11813", "11311", "09525", "09326", "09184", "01180", "42304", "14209", "19867"):
            self.assertNotEqual(self._v2.rule(ndb)[0], "NO", ndb)
        # v5 (21:18Z): canned peas, green beans and cherries are approved
        for ndb in ("09326", "09184", "01180", "42304", "14209", "19867", "11311", "11813", "11056", "11729", "09072"):
            self.assertEqual(self._v2.rule(ndb)[0], "OK", ndb)
        r = self._r([I("2 cups shredded cabbage (140 g)", "11109", 140)])
        r.steps = ["Simmer the shredded cabbage 10 min."]
        self._v2.apply(r, I)
        self.assertEqual(r.ingredients[0].ndb, "11564")
        self.assertIn("(replaces cabbage)", r.ingredients[0].text)
        self.assertNotIn("cabbage", r.steps[0].replace("(replaces cabbage)", ""))

    def test_no_published_recipe_contains_not_allowed_produce(self):
        approved, _ = fa.load_specs()
        for r in approved:
            self.assertFalse([i.text for i in r.ingredients if self._v2.rule(i.ndb)[0] == "NO"], r.slug)


class Specs(unittest.TestCase):
    def test_every_approved_spec_passes_and_slugs_unique(self):
        approved, rejected = fa.load_specs()
        slugs = [r.slug for r in approved]
        self.assertEqual(len(slugs), len(set(slugs)))
        for r in approved:
            self.assertIn(r.verdict(), ("TRACE", "PASS"), r.slug)
            self.assertLessEqual(r.screened_fat(), r.limit() + 1e-9, r.slug)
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

    def test_every_ingredient_classified_and_every_page_has_food_rules_banner(self):
        approved, _ = fa.load_specs()
        classes = self._nfs.classes()
        for r in approved:
            for i in r.ingredients:
                self.assertIn(i.ndb, classes, f"{r.slug}: {i.ndb} has no NFS class")
            page = fa.render_recipe(r)
            self.assertIn("Food rules", page.split("\n", 3)[2], r.slug)
        self.assertIn("Food rules", fa.render_index(approved))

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
        self.assertEqual(sorted(kept), ["kidney-bean-sweet-potato-bowl"])   # C27 replaced the ginger-lime bowl

    def test_method_water_is_on_ingredient_list(self):
        approved, _ = fa.load_specs()
        bad = {r.slug: fa.water_mismatches(r) for r in approved if fa.water_mismatches(r)}
        self.assertEqual(bad, {})
        r = fa.Recipe(slug="t", title="t", category="sides-and-salads", servings=1, serving_desc="1",
                      origin="t", source_url="t", ingredients=[fa.I("1 g salt", "02047", 1)],
                      steps=["Simmer with 2 Tbsp water."])
        self.assertTrue(fa.water_mismatches(r))

class FailClosedProduce(unittest.TestCase):
    """A75: unlisted frozen/cooked forms of hard-to-scrub produce are NO; canned forms stay allowed."""

    def test_unlisted_hard_to_scrub_variants_are_no(self):
        for ndb in ("09048", "09306", "09518", "11094", "11093", "11095", "11137", "11138", "11463", "11464",
                    "11091", "11136"):
            self.assertEqual(rules_v2.rule(ndb)[0], "NO", ndb)

    def test_canned_and_scrubbable_stay_allowed(self):
        for ndb in ("11264", "11461", "09317", "11205", "11529", "02003"):
            self.assertNotEqual(rules_v2.rule(ndb)[0], "NO", ndb)

    def test_budget_left_never_exceeds_limit(self):
        approved, _ = fa.load_specs()
        for r in approved:
            page = fa.render_recipe(r)
            m = re.search(r"\*\*Fat budget left\*\* \| ([0-9.]+) g", page)
            if m:
                self.assertLessEqual(float(m.group(1)) + r.screened_fat(), r.limit() + 1e-9, r.slug)


if __name__ == "__main__":
    unittest.main(verbosity=1)
