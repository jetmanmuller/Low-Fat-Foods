#!/usr/bin/env python3
"""
Agent E — Fat Auditor engine.

Recomputes the fat content of every recipe line-by-line from USDA SR28
(National Nutrient Database for Standard Reference, Legacy Release 28) values
per 100 g, instead of trusting rounded "0 g" Nutrition Facts labels.

Usage:
    python3 audit/tools/fat_audit.py            # rebuild every generated .md file
    python3 audit/tools/fat_audit.py --check    # print verdict table only
    python3 audit/tools/fat_audit.py --lookup "lentils&cooked"   # search USDA table

Recipe specs live in audit/specs/*.py. Each spec module defines a list named
RECIPES containing Recipe(...) objects (approved candidates) and/or a list named
REJECTED containing Recipe(...) objects (submitted as-is, kept for the record).

Pass rule, Standard v2 (#User update 2026-12-03; see audit/AUDIT_STANDARD.md):
    * estimated fat per serving, counted at max(cooked, dry basis), is at most
      3.0 g for a MEAL (breakfast, mains, soups/stews served as a meal) or
      1.0 g for a SNACK / dessert / side / sauce / drink / side-portion soup  -> PASS
    * below 0.10 g                                                            -> TRACE (best tier)
    * the user's produce rules (audit/tools/rules_v2.py) hold.
The user's 18:14Z ingredient decisions (v3) are enforced: a page with a not-allowed item fails the build.
Items the user has not yet ruled on are listed on audit/USER_DOUBLE_CHECK.md.
"""
from __future__ import annotations

import csv
import math
import json
import glob
import importlib.util
import os
import re
import sys
from dataclasses import dataclass, field
from typing import List, Optional

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DATA = os.path.join(ROOT, "audit", "data", "usda_sr28_fat.csv")
# Foods missing from SR28 but present in USDA FoodData Central (SR Legacy 2018 additions etc.)
SUPPLEMENT = os.path.join(ROOT, "audit", "data", "supplemental_fdc.csv")
SPECS = os.path.join(ROOT, "audit", "specs")
OUT_APPROVED = os.path.join(ROOT, "approved-recipes")
OUT_AUDIT = os.path.join(ROOT, "audit")

MEAL_LIMIT = 3.0    # g fat per serving, at most (#User 2026-12-03: "at most 3 grams of fat per meal")
SNACK_LIMIT = 1.0   # g fat per serving, at most ("1 gram per snack/dessert/etc.")
MEAL_CATEGORIES = {"breakfast", "mains", "soups-and-stews"}
TRACE_LIMIT = 0.10  # g fat per serving, strictly less than
NEAR_FRACTION = 0.8 # flag recipes at >= 80 % of their limit
PASS_LIMIT = SNACK_LIMIT   # legacy name (old standard v1 used 0.50 for everything)
V1_LIMIT = 0.50     # Standard v1 (< 0.5 g), kept only to report which recipes also meet the old line

AUDIT_DATE = "2026-12-03"

CATEGORY_TITLES = {
    "breakfast": "Breakfast",
    "soups-and-stews": "Soups & Stews",
    "mains": "Mains (Lunch & Dinner)",
    "sides-and-salads": "Sides & Salads",
    "sauces-and-condiments": "Sauces, Dressings & Condiments",
    "snacks": "Snacks",
    "desserts": "Desserts",
    "drinks": "Drinks",
}

# ---------------------------------------------------------------------------
# USDA table
# ---------------------------------------------------------------------------
_USDA = None


def usda():
    global _USDA
    if _USDA is None:
        _USDA = {}
        rows = []
        for path in (DATA, SUPPLEMENT):
            if os.path.exists(path):
                with open(path, newline="", encoding="utf-8") as f:
                    rows += list(csv.DictReader(f))
        if True:
            for r in rows:
                def num(x):
                    try:
                        return float(x)
                    except ValueError:
                        return None
                _USDA[r["ndb"]] = {
                    "desc": r["description"],
                    "fat": num(r["fat_g_per_100g"]),
                    "sat": num(r["satfat_g_per_100g"]),
                    "chol": num(r["chol_mg_per_100g"]),
                }
    return _USDA



# ---------------------------------------------------------------------------
# Automatic hard-ban guardrail (A17). Manual review still applies: USDA names cannot reveal
# every hidden ingredient (e.g. anchovy in Worcestershire), so some NDBs are listed explicitly.
# ---------------------------------------------------------------------------
import re as _re

BANNED_FOOD_GROUPS = {
    "04": "fats & oils", "05": "poultry", "07": "sausages / luncheon meats", "10": "pork",
    "12": "nuts & seeds", "13": "beef", "15": "fish / shellfish", "17": "lamb, veal, game",
}
_BAN_PATTERNS = [
    (r"\boils?\b", "oil"), (r"\bbutter\b", "butter"), (r"margarine", "margarine"), (r"shortening", "shortening"),
    (r"\blard\b", "lard"), (r"\bghee\b", "ghee"), (r"\bcream\b", "cream"), (r"cheese", "cheese"),
    (r"egg, whole|whole egg|\byolk", "whole egg / yolk"), (r"chocolate", "chocolate"), (r"cocoa", "cocoa"),
    (r"coconut", "coconut"), (r"avocado", "avocado"), (r"\bolives?\b", "olive"),
    (r"\bnuts?\b|peanut|almond|walnut|pecan|cashew|pistachio|hazelnut|macadamia", "nuts"),
    (r"sesame|tahini|\bchia\b|flax|sunflower|pumpkin seed|hemp", "seeds"),
    (r"tofu|soymilk|soy milk|edamame|tempeh|\bmiso\b|soybean", "soy food"),
    (r"anchov|\bfish\b|tuna|salmon|shrimp|\bcod\b", "fish"),
    (r"beef|pork|chicken|turkey|bacon|ham\b|sausage", "meat"),
    (r"topping|creamer|whitener", "whipped topping / creamer"),
    (r"milk, whole|whole milk|milk, reduced fat|milk, lowfat|2% milk|1% milk", "non-skim milk"),
    # merged from Agent B's ban_screen (B5)
    (r"buttermilk", "buttermilk (check: only fat-free allowed)"), (r"\bbroth\b|bouillon|\bstock\b", "broth / stock (use water)"),
    (r"worcestershire", "Worcestershire (anchovy)"), (r"\bgranola\b", "granola"),
]
# Description fragments that contain a banned word but are not the banned food.
_BAN_ALLOW = [
    "cream of tartar", "cream of rice", "cream of wheat", "sour cream, fat free", "cheese, mozzarella, nonfat",
    "cheese, cottage, nonfat", "fruit butters", "mature seeds", "seeds, sprouted", "oil-free",
]
# Explicit NDB rules: ndb -> (reason, words one of which must appear in the label condition to allow it)
# D50: label conditions that apply to every use of an ingredient (shown when the recipe line has none of its own).
DEFAULT_LABELS = {
    "19165": "regular unsweetened cocoa, label 0.5 g fat or less per 1 Tbsp (5 g). Not \"high-fat\" (22–24 %) cocoa. "
             "The audit uses USDA's 13.7 % average; a 0.5 g label allows up to about 15 %.",
}

# D44/D46 (E4 rule): "fat-free" processed products that SR28 lists at exactly 0.00 g are screened at a floor
# of 0.5 g fat per 100 g for product variation. A US "0 g" label still allows < 0.5 g per labeled serving.
FAT_FREE_FLOOR = {"19867": 0.5, "01180": 0.5, "42304": 0.5}

# Cooked legume NDB -> raw (dry) NDB, for the dry-basis cross-check (B8 / E6 ruling).
# Cooked NDB -> (dry NDB, cooked grams per dry gram). USDA's cooked and dry entries are separate analyses that
# don't always agree; a recipe must pass when each cooked item is counted at max(cooked, dry / yield).
DRY_YIELD = 2.4   # legumes: USDA cooking-yield range for boiled dry beans/lentils is ~2.2–2.7
LEGUME_DRY = {
    "16002": ("16001", DRY_YIELD), "16070": ("16069", DRY_YIELD), "16050": ("16049", DRY_YIELD),
    "16015": ("16014", DRY_YIELD), "16033": ("16032", DRY_YIELD), "16028": ("16027", DRY_YIELD),
    "20029": ("20028", 3.03),   # couscous — SR28 household weight: 1 cup dry (173 g) yields 528 g cooked
    "20115": ("20114", 2.0),    # soba — ~2 oz dry -> 1 cup (114 g) cooked (B8); conservative
    "20134": ("20133", 2.4),    # rice noodles — no SR28 yield; 2.4 assumed (lower yield = more conservative)
    "16326": ("16024", DRY_YIELD),  # canned low-sodium great northern: SR28 form (solids+liquid vs drained) unstated (A96/D67)
}

# Forward direction (v2, C23): a DRY input is also counted at its SR28 cooked value x yield, because for some
# grains the separate cooked analysis implies more fat than the dry one (pasta 1.51 dry vs 0.93 x 2.5 = 2.33).
DRY_TO_COOKED = {
    "20120": ("20121", 2.5),    # dry pasta: 2 oz dry -> ~1 cup (140 g) cooked (C23 assumption)
    "20044": ("20045", 3.0),    # long-grain rice: 1 cup dry -> ~3 cups cooked (package convention)
    "08120": ("08121", 5.78),   # oats: 1/2 cup dry (40.5 g) -> 1 cup cooked (234 g), SR28 household weights
    "20028": ("20029", 3.03),   # couscous, from the SR28 household weights (see above)
    "16069": ("16070", DRY_YIELD), "16049": ("16050", DRY_YIELD), "16014": ("16015", DRY_YIELD),
    "16001": ("16002", DRY_YIELD), "16032": ("16033", DRY_YIELD), "16027": ("16028", DRY_YIELD),
    "16085": ("16086", DRY_YIELD),  # split peas (B27)
    "20005": ("20006", 2.86),       # pearled barley: no SR28 household yield; energy ratio 352/123 kcal (B29 assumption)
}

CONDITIONAL_NDB = {
    "06971": ("standard Worcestershire sauce contains anchovies (fish)", ("fish-free", "vegan")),
    "06164": ("some jarred salsas contain oil", ("no oil", "0 g fat")),
    "19867": ("fat-free ice cream can contain cream or mono-/diglycerides (fats)",
              ("no cream, oil or mono",)),
    "01226": ("USDA 0.00 for egg substitute is a database value, not a guarantee — audit with the "
              "fresh egg-white proxy 01124 instead", ("__never__",)),
    "01172": ("USDA 0.00 for frozen egg whites is a database value, not a guarantee — audit with the "
              "fresh egg-white proxy 01124 instead", ("__never__",)),
}


def auto_ban_reason(ndb, desc, label=""):
    """Standard v2: ingredient-type bans are lifted. Only the explicit accuracy rules (database 0.00 proxies) remain."""
    if ndb in ("01226", "01172"):
        reason, words = CONDITIONAL_NDB[ndb]
        return f"{reason}; allowed only with label condition containing one of {words}"
    return ""


def v1_ban_reason(ndb, desc, label=""):
    """The Standard v1 hard-ban list (kept for the record and for the 'also meets v1' report)."""
    d = (desc or "").lower()
    group = ndb[:2]
    if group in BANNED_FOOD_GROUPS:
        return f"USDA food group {group} ({BANNED_FOOD_GROUPS[group]}) is hard-banned"
    if ndb in CONDITIONAL_NDB:
        reason, words = CONDITIONAL_NDB[ndb]
        if not any(w in (label or "").lower() for w in words):
            return f"{reason}; allowed only with label condition containing one of {words}"
        return ""   # explicit conditional rule satisfied; skip the generic name patterns
    scrubbed = d
    for a in _BAN_ALLOW:
        scrubbed = scrubbed.replace(a, " ")
    # yogurt / milk must be nonfat/skim
    if ("yogurt" in scrubbed or scrubbed.startswith("milk")) and not any(
            k in d for k in ("nonfat", "skim", "fat free", "fat-free")):
        if "milk, dry, nonfat" not in d:
            return "dairy that is not nonfat/skim"
    for pat, name in _BAN_PATTERNS:
        if _re.search(pat, scrubbed):
            # ground spices named "... seed" (cumin seed, mustard seed) are allowed by the pinch and counted
            return f"hard-banned ingredient type: {name} (USDA: {desc})"
    return ""

# ---------------------------------------------------------------------------
# Spec model
# ---------------------------------------------------------------------------
@dataclass
class I:  # noqa: E742  (short name keeps spec files readable)
    text: str            # what the cook reads, e.g. "1 cup fat-free (skim) milk"
    ndb: str             # USDA SR28 NDB number (5 digits)
    grams: float         # grams of this ingredient in the WHOLE batch
    label: str = ""      # label / purchasing condition the auditor requires
    banned: str = ""     # non-empty => hard-ban reason (auto reject)

    def usda_row(self):
        if self.ndb not in usda():
            raise KeyError(f"NDB {self.ndb!r} ({self.text}) is not in the USDA table — cannot audit")
        if self.grams is None or self.grams < 0:
            raise ValueError(f"Ingredient {self.text!r} has invalid grams {self.grams!r}")
        return usda()[self.ndb]

    def row(self):
        """(usda_row, fat_g, sat_g_or_None, chol_mg_or_None). fat is None when USDA has no value (fail closed)."""
        u = self.usda_row()
        fat = None if u["fat"] is None else u["fat"] * self.grams / 100.0
        sat = None if u["sat"] is None else u["sat"] * self.grams / 100.0
        chol = None if u["chol"] is None else u["chol"] * self.grams / 100.0
        return u, fat, sat, chol

    def ban_reason(self):
        """Manual ban flag OR automatic guardrail (food group / keyword / conditional NDB)."""
        if self.banned:
            return self.banned
        return auto_ban_reason(self.ndb, self.usda_row()["desc"], self.label)


@dataclass
class Recipe:
    slug: str
    title: str
    category: str
    servings: float
    serving_desc: str
    origin: str
    ingredients: List[I]
    steps: List[str] = field(default_factory=list)
    source_url: str = ""
    summary: str = ""
    flavor: str = ""
    changes: List[str] = field(default_factory=list)   # auditor changes vs. submission
    notes: List[str] = field(default_factory=list)
    reject_reasons: List[str] = field(default_factory=list)  # for REJECTED list
    fixed_by: str = ""                                  # slug of approved fix, if any
    course: str = ""                                    # "meal" or "snack"; default from category

    def course_kind(self):
        if self.course:
            return self.course
        side = any(k in (self.serving_desc or "").lower() for k in ("side portion", "small side", "side serving"))
        return "meal" if self.category in MEAL_CATEGORIES and not side else "snack"

    def limit(self):
        return MEAL_LIMIT if self.course_kind() == "meal" else SNACK_LIMIT

    # -- computed --
    def validate(self):
        if self.servings is None or float(self.servings) <= 0:
            raise ValueError(f"{self.slug}: servings must be > 0 (got {self.servings!r})")
        if not self.ingredients:
            raise ValueError(f"{self.slug}: no ingredients")

    def missing_fat(self):
        return [i.text for i in self.ingredients if i.row()[1] is None]

    def totals(self):
        self.validate()
        fat = sat = chol = grams = 0.0
        sat_known = chol_known = True
        for ing in self.ingredients:
            _, f, s, c = ing.row()
            fat += f or 0.0          # missing fat => verdict NO-DATA (see verdict()); never silently passes
            if s is None:
                sat_known = False
            else:
                sat += s
            if c is None:
                chol_known = False
            else:
                chol += c
            grams += ing.grams
        n = float(self.servings)
        return {
            "batch_fat": fat, "batch_sat": sat if sat_known else None,
            "batch_chol": chol if chol_known else None, "batch_g": grams,
            "fat": fat / n, "sat": sat / n if sat_known else None,
            "chol": chol / n if chol_known else None, "g": grams / n,
        }

    def banned(self):
        out = []
        for i in self.ingredients:
            why = i.ban_reason()
            if why:
                out.append((i.text, why))
        return out

    def legume_dry_basis_fat(self):
        return self._cross_basis_fat()

    def _cross_basis_fat(self):
        """Per-serving fat if every cooked legume is counted at max(cooked value, dry value / DRY_YIELD).
        USDA's cooked and dry legume entries are separate analyses that don't always agree (adzuki: cooked 0.10,
        dry 0.53 ≈ 0.22 per 100 g cooked) — E5/E6 ruling: a recipe must pass on BOTH bases. None if no legumes."""
        if not any(i.ndb in LEGUME_DRY or i.ndb in DRY_TO_COOKED or i.ndb in FAT_FREE_FLOOR for i in self.ingredients):
            return None
        fat = 0.0
        for i in self.ingredients:
            _, f, _, _ = i.row()
            f = f or 0.0
            if i.ndb in LEGUME_DRY:
                dry_ndb, yld = LEGUME_DRY[i.ndb]
                f = max(f, i.grams * usda()[dry_ndb]["fat"] / 100.0 / yld)
            elif i.ndb in DRY_TO_COOKED:
                ck_ndb, yld = DRY_TO_COOKED[i.ndb]
                f = max(f, i.grams * yld * usda()[ck_ndb]["fat"] / 100.0)
            elif i.ndb in FAT_FREE_FLOOR:
                f = max(f, i.grams * FAT_FREE_FLOOR[i.ndb] / 100.0)
            fat += f
        return fat / float(self.servings)

    def screened_fat(self):
        t = self.totals()["fat"]
        d = self.legume_dry_basis_fat()
        return t if d is None else max(t, d)

    def verdict(self):
        if self.missing_fat():
            return "NO-DATA"
        self.totals()
        f = self.screened_fat()
        if self.banned():
            return "REJECT"
        if f < TRACE_LIMIT:
            return "TRACE"
        if f <= self.limit() + 1e-9:
            return "PASS"
        return "REJECT"

    def near_limit(self):
        return self.screened_fat() >= NEAR_FRACTION * self.limit()


# ---------------------------------------------------------------------------
# Loading specs
# ---------------------------------------------------------------------------
# ---------------------------------------------------------------------------
# Neutropenia overlay (#User update 2026-12-02 22:07Z: chemotherapy-induced neutropenia)
# ---------------------------------------------------------------------------
# Fresh-squeezed citrus juice is unpasteurized -> always swapped for the commercially pasteurized bottled/carton product.
JUICE_SWAP = {
    "09152": ("09153", "lemon juice", "bottled lemon juice (commercially pasteurized, from concentrate — not fresh-squeezed)"),
    "09160": ("09161", "lime juice", "bottled lime juice (commercially pasteurized — not fresh-squeezed)"),
    "09206": ("09209", "orange juice", "pasteurized carton orange juice (not fresh-squeezed)"),
}
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nfs  # noqa: E402
import rules_v2
import labels  # noqa: E402


def neutro_overlay():
    return nfs.handling()


def _swap_juice(r):
    for ing in r.ingredients:
        if ing.ndb in JUICE_SWAP:
            new_ndb, word, phrase = JUICE_SWAP[ing.ndb]
            old_text = ing.text
            txt = _re.sub(r"\b(fresh(ly)?[- ]squeezed|fresh)\s+", "", ing.text, flags=_re.I)
            txt = _re.sub(r",?\s*raw\b", "", txt, flags=_re.I)
            if _re.search(word, txt, _re.I):
                txt = _re.sub(word, phrase, txt, count=1, flags=_re.I)
            else:
                txt = f"{txt} — {phrase}"
            ing.ndb, ing.text = new_ndb, txt
            r.changes.append(f"Neutropenia: “{old_text}” → {phrase} (USDA `{new_ndb}`); fat recomputed.")
            r.steps = [_re.sub(r"\bfresh(ly)?[- ]squeezed\s+|\bfresh\s+(?=(lemon|lime|orange) juice)|\braw\s+(?=(lemon|lime|orange) juice)",
                               "bottled ", st, flags=_re.I) for st in r.steps]


def apply_neutropenic_overlay(r):
    """Global juice swap + per-recipe manual handling edits from audit/specs/neutropenic_handling.json."""
    o = neutro_overlay().get(r.slug)
    if not (o and o.get("keep_fresh_juice")):
        _swap_juice(r)
    else:
        r.changes.append("Neutropenia: the fresh citrus juice is kept (not swapped to bottled) because it is simmered in the pan, "
                         "which meets the NEVER-RAW rule and keeps the fat estimate further below the limit.")
    if not o:
        return
    for old, new in o.get("swap", {}).items():
        hit = [i for i in r.ingredients if i.ndb == old]
        if not hit:
            raise ValueError(f"{r.slug}: neutropenic swap {old} not found")
        for i in hit:
            new_ndb, new_text, *g_ = new if isinstance(new, list) else [new, None]
            r.changes.append(f"Neutropenia: “{i.text}” → “{new_text or i.text}” (USDA `{new_ndb}`).")
            i.ndb = new_ndb
            if new_text:
                i.text = new_text
            if g_:
                i.grams = float(g_[0])
            if new_ndb == "11206" and not new_text:
                i.text = _re.sub(r"with peel", "washed and peeled", i.text)
    for ndb in o.get("remove", []):
        before = len(r.ingredients)
        gone = [i.text for i in r.ingredients if i.ndb == ndb]
        r.ingredients = [i for i in r.ingredients if i.ndb != ndb]
        if len(r.ingredients) == before:
            raise ValueError(f"{r.slug}: neutropenic remove {ndb} not found")
        r.changes.append(f"Neutropenia: removed {', '.join(gone)}.")
    for old, new in o.get("text", []):
        hit = [i for i in r.ingredients if old in i.text]
        if not hit:
            raise ValueError(f"{r.slug}: neutropenic ingredient text {old!r} not found")
        for i in hit:
            i.text = i.text.replace(old, new)
    for txt, ndb, g in o.get("add_ingredients", []):
        r.ingredients.append(I(txt, ndb, float(g)))
        r.changes.append(f"Neutropenia: added “{txt}” (USDA `{ndb}`), used in the cooking step.")
    method_before = list(r.steps)
    for old, new in o.get("step_edits", []):
        idx = [k for k, st in enumerate(r.steps) if old in st]
        if not idx:
            raise ValueError(f"{r.slug}: neutropenic step edit {old!r} not found")
        for k in idx:
            r.steps[k] = r.steps[k].replace(old, new)
    for k in sorted(o.get("drop_steps", []), reverse=True):
        del r.steps[k]
    r.steps += o.get("add_steps", [])
    if r.steps != method_before:
        r.changes.append("Neutropenia: Method changed so that produce, herbs, spices and finishers are cooked (see Method).")
    if o.get("title"):
        r.changes.append(f"Neutropenia: retitled from “{r.title}”.")
        r.title = o["title"]
    if o.get("change"):
        r.changes.append("Neutropenia: " + o["change"])


_WATER_RE = _re.compile(r"(?<![\d.])(\d+(?:\.\d+)?)\s*g\s+(?:of\s+)?(?:the\s+)?(?:measured\s+)?(?:\w+\s+)?water\b", _re.I)
WATER_NDBS = {"14411", "14429", "14555"}


def water_mismatches(r):
    """Water named in the Method that is not on the ingredient list.
    Gram amounts must match a water line (or the sum of all of them); spoon/cup or unmeasured amounts
    ("2 Tbsp water", "a splash of water") need some water line unless the step says the water is counted
    in a cooked/brewed weight. Washing, soaking-and-draining and mold-release water are ignored."""
    have = [i.grams for i in r.ingredients if i.ndb in WATER_NDBS]
    ok = set(round(g, 1) for g in have) | {round(sum(have), 1)}
    bad, ms = [], []
    for st in r.steps:
        if _re.search(r"\bcounted\b", st, _re.I):   # C31: "uncounted" must not exempt a step
            continue
        ms += list(_WATER_RE.finditer(st))
        if not have and _re.search(r"(tsp|Tbsp|cups?|splash|spoonful|as needed)\b[^.]{0,15}\bwater\b", st, _re.I):
            bad.append(st[:60])
    gs = [float(m.group(1)) for m in ms]
    if gs and round(sum(gs), 1) not in ok and any(round(g, 1) not in ok for g in gs):
        bad += [m.group(0) for m in ms]
    return bad


WITHDRAWN = []   # (recipe, reason) removed under the user's v2 food rules


_V4_NOTE_WORDS = re.compile(r"\b(cabbage|celery(?! seed)|scallions?|green onions?|leeks?|grapes|asparagus|snow peas|"
                            r"snap peas|okra|raisins|dried cranberries|bok choy|pak-choi|frozen peas)\b", re.I)


def _v4_note(n):
    """v4: drop proposer double-check clauses about produce that has been swapped out (it is no longer on the page)."""
    head = "Proposer's double-check notes: "
    if not n.startswith(head):
        return n
    keep = [c for c in n[len(head):].split(" · ") if not _V4_NOTE_WORDS.search(c)]
    return head + " · ".join(keep) if keep else None


def load_specs():
    approved, rejected = [], []
    global EXTERNAL
    EXTERNAL = []
    WITHDRAWN.clear()
    for path in sorted(glob.glob(os.path.join(SPECS, "*.py"))):
        name = os.path.splitext(os.path.basename(path))[0]
        spec = importlib.util.spec_from_file_location(f"spec_{name}", path)
        mod = importlib.util.module_from_spec(spec)
        mod.I, mod.Recipe = I, Recipe   # specs use these names without importing
        sys.modules[spec.name] = mod
        spec.loader.exec_module(mod)
        for r in getattr(mod, "RECIPES", []):
            r._batch = name
            apply_neutropenic_overlay(r)
            _orig_slug = r.slug
            why = rules_v2.apply(r, I)
            for _ing in r.ingredients:
                _ing.text = labels.tidy(_ing.text, _ing.ndb)
            r.notes = [n.replace("fish or shellfish: cholesterol;", "fish: cholesterol (fish is user-approved; shellfish is not allowed);")
                       for n in ([r.notes] if isinstance(r.notes, str) else r.notes)]
            r.notes = [n for n in (_v4_note(n) for n in r.notes) if n]
            _V4_STEP = [("(neutropenia rule: no raw herbs, juice or spices added after the heat is off)",
                         "(the juice or vinegar is simmered in; packaged herbs and spices may also go in after cooking, "
                         "per your 20:44Z answer)"),
                        ("(neutropenia rule: nothing raw is stirred in off the heat)",
                         "(packaged herbs and spices may also go in after cooking, per your 20:44Z answer)"),
                        ("Yogurt is assumed allowed under the new rule and listed for double-check; it is part of the fat total.",
                         "Fat-free yogurt is approved by the user (18:14Z); it is part of the fat total."),
                        ("Yogurt is assumed allowed and listed for double-check.",
                         "Fat-free yogurt is approved by the user (18:14Z).")]
            for _a, _b in _V4_STEP:
                r.steps = [st.replace(_a, _b) for st in r.steps]
            for _ndb, _txt in rules_v2.overlay().get(_orig_slug, {}).get("relabel", {}).items():
                _hit = [i for i in r.ingredients if i.ndb == _ndb]
                if not _hit:
                    raise ValueError(f"{r.slug}: relabel {_ndb} not found")
                for _ing in _hit:
                    _ing.text = _txt
            if any(c.startswith(("Neutropenia", "User rules")) for c in r.changes):
                r.changes = [_re.sub(r"^None — passed as (\w+)", r"Fat audit: no fat changes needed (passed as \1). "
                                     r"The later food-rule changes are listed below", c) for c in r.changes]
            if why:
                WITHDRAWN.append((r, why))
                continue
            approved.append(r)
        for r in getattr(mod, "REJECTED", []):
            r._batch = name
            rejected.append(r)
        for e in getattr(mod, "EXTERNAL_REJECTS", []):
            e = dict(e)
            e["batch"] = name
            EXTERNAL.append(e)
    return approved, rejected


# Rejections whose fat was already computed (and self-reported as failing) by the submitting agent
# with the same SR28 data; recorded without re-encoding every line. dict(title, origin, fat, reason, fix)
EXTERNAL = []


# ---------------------------------------------------------------------------
# Rendering helpers
# ---------------------------------------------------------------------------
def g(x, nd=2):
    return "n/a" if x is None else f"{x:.{nd}f}"


def course_label(r):
    return f"{'meal' if r.course_kind() == 'meal' else 'snack / dessert / side'} (limit ≤ {r.limit():g} g)"


def badge(v, r=None):
    lim = f"≤ {r.limit():g} g fat per {'meal' if r.course_kind() == 'meal' else 'snack/side'} serving" if r else ""
    return {"TRACE": "🟢 **TRACE** (< 0.10 g fat/serving)",
            "PASS": f"✅ **PASS** ({lim})",
            "REJECT": "🔴 **REJECTED**",
            "NO-DATA": "⚫ **INSUFFICIENT DATA** (an ingredient has no USDA fat value)"}[v]


_SERV_G = _re.compile(r"\s*\((?:about|~|≈)?\s*[\d.]+\s*g(?:,\s*|\))|(?:about|~|≈)\s*[\d.]+\s*g,?\s*", _re.I)


def serving_text(r):
    """A84: serving descriptions show volume/count/fraction only. Gram figures in them were raw-input
    estimates, not finished weights, so they are removed. The 'How to portion' line gives the weigh-and-divide rule."""
    if r.slug in SERVING_OVERRIDES:
        return SERVING_OVERRIDES[r.slug]
    t = _SERV_G.sub(lambda m: " (" if m.group(0).rstrip().endswith(",") and "(" in m.group(0) else "", r.serving_desc or "")
    t = _re.sub(r"\(\s*\)", "", t)
    t = _re.sub(r"\(\s*", "(", t)
    t = _re.sub(r"\s{2,}", " ", t).strip(" ,") or f"1/{r.servings} of the batch"
    if r.servings > 1 and not _re.search(r"of (the )?(batch|pot|pan|skillet|recipe|tray|loaf)|\b1/\d|[¼½⅓⅙⅛]\s*(of|the)", t):
        t += f" (1/{r.servings} of the batch)"
    return t


SERVING_OVERRIDES = {
    "ginger-pollock-fish-balls-with-tamari-lime-dip": "half the cooked balls by weight (about 4) + half the dip",
    "adzuki-bean-rice-bowl-pico": "1/4 of the batch: divide the beans, the rice and the pico each into 4 equal parts",
    "egg-white-garden-scramble": "1 plate (the whole recipe)",
    "smoky-split-pea-and-potato-soup-with-whole-wheat-pita": "1/2 of the cooked soup by weight + 1/2 pita (32 g) on the side",
    "cucumber-chips-with-ranch": "1 cup cucumber + all of the quick yogurt-onion dip",
    "no-oil-oven-fries-ketchup": "1/2 of the fries + 1/2 of the quick ketchup",
    "fat-free-layered-bean-dip": "1/8 of the layered dip + 1/8 of the steamed carrots (from 480 g raw)",
    "balsamic-citrus-vegetable-marinade": "1/6 of the mixed marinade (about 1 Tbsp, not a measured yield); the vegetables are counted separately",
}


def _grams_cell(x):
    """B21: weights under 10 g get 2 decimals so per-line fat can be reproduced from the table."""
    if x >= 10:
        return g(x, 1)
    return f"{x:.2f}".rstrip("0").rstrip(".")


def ingredient_table(r: Recipe):
    lines = [
        "| Ingredient (as you measure it) | Grams in batch | USDA SR28 match (NDB) | Fat g/100 g | Fat in batch (g) |",
        "|---|---:|---|---:|---:|",
    ]
    for ing in r.ingredients:
        u, f, _, _ = ing.row()
        flag = " ⛔" if ing.ban_reason() else ""
        lines.append(
            f"| {ing.text}{flag} | {_grams_cell(ing.grams)} | {u['desc']} (`{ing.ndb}`) | "
            f"{g(u['fat'])} | {g(f, 3)} |")
    t = r.totals()
    lines.append(f"| **Whole batch** | **{g(t['batch_g'], 0)}** | | | **{g(t['batch_fat'], 3)}** |")
    lines.append(f"| **Per serving (÷ {g(r.servings, 0) if float(r.servings).is_integer() else r.servings})** "
                 f"| **≈ {g(t['g'], 0)}** raw input | | | **{g(t['fat'], 3)}** |")
    lines += ["", "*Grams are raw or dry input weights as weighed before cooking, not finished portion weights (D61).*"]
    d = r.legume_dry_basis_fat()
    if d is not None:
        lines += ["", f"**Cooked/dry cross-check:** {g(d, 3)} g per serving when every grain or legume is counted on "
                      f"both USDA bases and the higher one is kept. A cooked item is also counted at its dry value ÷ yield "
                      f"(beans/lentils 2.4, couscous 3.03, soba 2.0, rice noodles 2.4). A dry item is also counted at its "
                      f"cooked value × yield (pasta 2.5, rice 3.0, oats 5.78, couscous 3.03, beans/lentils 2.4). USDA's cooked "
                      f"and dry entries are separate analyses that don't always agree, so a recipe must pass on both bases."]
    return "\n".join(lines)


def top_contributors(r: Recipe, k=3):
    rows = []
    for ing in r.ingredients:
        _, f, _, _ = ing.row()
        rows.append((f or 0.0, ing.text))
    rows.sort(reverse=True)
    tot = sum(f for f, _ in rows) or 1.0
    return ", ".join(f"{t.split(',')[0]} ({100*f/tot:.0f}%)" for f, t in rows[:k] if f > 0)


DISCLAIMER = (
    "> **What this audit does and does not prove.** Fat values are computed from USDA SR28 "
    "per-100 g data multiplied by the gram weight of each ingredient. They are *estimates of "
    "real fat*, not lab assays and not chemical proof of zero — virtually every whole food contains a "
    "trace of natural fat. The user's limits (2026-12-03) are **at most 3 g fat per meal** and **at most 1 g per "
    "snack, dessert, side, sauce or drink**; each page is checked against its own limit using the more conservative of "
    "the cooked and dry-basis estimates. Anything you add that is not listed (sides, toppings, dippers, bigger portions) "
    "adds fat that is **not** included. A whole plate (main + side + sauce) should stay within 3 g. Brands vary: compare "
    "labels and prefer products with no added oil, butter or cream. This is not medical advice — very high cholesterol "
    "needs a clinician; the AHA advises limiting saturated fat and dietary cholesterol."
)


PORTION_OVERRIDES = {
    "fat-free-layered-bean-dip": (
        "**How to portion (A116):** this makes 8 servings. Don't stir the layers together: cut or spoon out 1/8 of the dip, keeping the layers even. "
        "Weigh the steamed carrots separately and serve 1/8 of them by weight. Eating two portions doubles the fat."),
    "ginger-pollock-fish-balls-with-tamari-lime-dip": (
        "**How to portion (D78/D79):** this makes 2 servings. Divide the cooked fish balls into 2 equal shares by weight "
        "(about 4 balls each) and the simmered dip into 2 equal shares by weight, keeping them separate. Eating both portions doubles the fat."),
    "smoky-split-pea-and-potato-soup-with-whole-wheat-pita": (
        "**How to portion (A82/A98/A99):** this makes 2 servings. Weigh the cooked soup alone and serve half of it; "
        "serve half of the pita (32 g) on the side, and don't weigh the pita in with the soup. Eating two portions doubles the fat."),
    "balsamic-citrus-vegetable-marinade": (
        "**How to portion (A82/D59/A90):** this makes 6 servings of marinade. Divide the mixed marinade into 6 equal "
        "portions BEFORE it touches any vegetables; one portion is one serving, and the fat figures cover the marinade only. "
        "The vegetables are not included: count them separately toward the plate. Keep unused portions covered in the "
        "fridge, and throw away any marinade that has touched raw vegetables."),
}


# D82: packaged compound foods whose ingredient list (not just fat) must be checked against the v3 NO list.
V3_LABEL_NDBS = {"18088", "19867", "19235", "20120", "20114", "20133", "20134", "16082", "04636", "06112", "08038",
                 "08148", "08020", "19116", "19175", "06164", "09525", "19047", "19816", "18079"}


def render_recipe(r: Recipe):
    t = r.totals()
    v = r.verdict()
    sf = r.screened_fat()
    checks = rules_v2.check_items(r, usda())
    rules_line = ("✅ every ingredient is allowed under the user's rules" if not checks else
                  f"🟡 allowed, but {len(checks)} item(s) are on the user's double-check list (see below)")
    out = [f"# {r.title}", "", rules_v2.BANNER.format(rel="../../"), "",
           f"**Fat:** {badge(v, r)} — estimated **{sf:.3f} g total fat** per serving"
           + (f" (screened basis: cooked/dry cross-check and a 0.5 g/100 g sensitivity allowance for fat-free products that USDA lists at 0 g (an assumption, not a maximum); as-listed basis {t['fat']:.3f} g)" if sf > t["fat"] + 0.0005 else "")
           + f" · saturated fat {g(t['sat'], 2)} g · cholesterol "
           f"{(g(t['chol'], 1) + ' mg') if t['chol'] is not None else 'not listed in USDA for every ingredient'}", "",
           f"**Food rules:** {rules_line}.", ""]
    if r.near_limit() and v != "REJECT":
        out += [f"> ⚠️ **Near the limit** ({sf:.3f} of {r.limit():g} g). Measure portions and add nothing extra.", ""]
    if r.summary:
        out += [r.summary, ""]
    out += [
        "| | |", "|---|---|",
        f"| **Category** | {CATEGORY_TITLES.get(r.category, r.category)} — counts as a {course_label(r)} |",
        f"| **Servings** | {r.servings} — {serving_text(r)} |",
        (f"| **One serving is** | {serving_text(r)}; see **How to portion** under the method (the gram total in the audit "
         f"table is raw/dry input weight, not a portion size) |" if r.slug in PORTION_OVERRIDES else
         (f"| **One serving is** | the whole recipe: eat all of it; anything added (a side, sauce or topping) counts toward the limit (D59/A84: the gram total in the audit "
          f"table below is the raw/dry input weight, not a cooked portion size) |" if r.servings == 1 else
          f"| **One serving is** | 1/{g(r.servings, 0) if float(r.servings).is_integer() else r.servings} of the whole batch "
          f"(by finished weight; D59/A84: the gram total in the audit table below is the raw/dry input weight, not a cooked "
          f"portion size). Divide the finished batch equally: stir mixed dishes first, but keep layered or separate items "
          f"(parfaits, pops, toast and topping) as they are and share each part equally (A116); cup sizes are "
          f"approximate |")),
        f"| **Fat budget left** | {math.floor(max(0.0, r.limit() - sf) * 100) / 100:.2f} g (estimate, rounded down) of this {course_label(r).split(' (')[0]}'s {r.limit():g} g"
        + (" — room for a side or sauce, as long as the whole plate stays ≤ 3 g" if r.course_kind() == "meal" else "") + " |",
        f"| **Proposed by** | {r.origin} |",
    ]
    if r.source_url:
        out.append(f"| **Original source** | {r.source_url} |")
    out += [
        f"| **Audited by** | Agent E (auditor), {AUDIT_DATE} |",
        f"| **Biggest fat contributors** | {top_contributors(r)} |",
        "",
        "## Ingredients",
        "",
    ]
    flagged = {txt for txt, _ in checks}
    for ing in r.ingredients:
        out.append(f"- {ing.text}" + (" 🟡" if ing.text in flagged else ""))
    out += ["", "## Method", ""]
    for i, s in enumerate(r.steps, 1):
        out.append(f"{i}. {s}")
    if r.slug in PORTION_OVERRIDES:
        out += ["", PORTION_OVERRIDES[r.slug]]
    elif r.servings > 1:
        out += ["", f"**How to portion (A82):** this makes {r.servings} servings, and the fat figures are per serving. Divide the "
                    f"finished dish evenly: weigh it and serve 1/{r.servings} of the weight, splitting sauces, toppings and liquid "
                    "evenly too. If the serving lists separate items (toast, bread, fruit, jam), divide each one by "
                    f"{r.servings} on its own rather than weighing them together (A102). Cup and count amounts are approximate. "
                    "Eating two portions doubles the fat."]
    if r.category == "sauces-and-condiments":
        out += ["", "**Serving it with something (D74):** the fat figure covers only this sauce or seasoning. Anything you put it "
                    "on or dip into it is extra; add that food's own fat to the plate."]
    if r.flavor:
        out += ["", "## Why it tastes good with so little fat", "", r.flavor]
    label_lines = [f"- **{ing.text.split(',')[0]}** — {ing.label or DEFAULT_LABELS[ing.ndb]}" for ing in r.ingredients
                   if ing.label or ing.ndb in DEFAULT_LABELS]
    v3 = [ing for ing in r.ingredients if ing.ndb in V3_LABEL_NDBS or ing.ndb[:2] == "18"]
    if v3:
        label_lines.append("- **Ingredient list (v3, D82):** for " + ", ".join(sorted({i.text.split(',')[0] for i in v3}))
                           + ", read the full ingredient list as well as the fat line. It must contain **no whole egg or "
                           "yolk** (egg whites or egg substitute are fine), **no nuts or peanuts** and **no shellfish**, "
                           "per your 18:14Z decisions. Many products are fine (for example, plain dry pasta is usually "
                           "egg-free and angel food cake uses egg whites), but recipes vary by brand. If a product fails, "
                           "choose another brand.")
    if label_lines:
        out += ["", "## Label checks (when shopping)", ""] + label_lines
    if r.changes:
        out += ["", "## Auditor changes vs. the submitted version", ""]
        out += [f"- {c}" for c in r.changes]
    if r.notes:
        out += ["", "## Notes", ""] + [f"- {n}" for n in r.notes]
    out += ["", f"## Food rules check ({rules_v2.UPDATE})", ""]
    if checks:
        out += ["🟡 **On the user's double-check list** (assumed allowed until the user says otherwise):", ""]
        out += [f"- {txt} — {why}" for txt, why in checks] + [""]
    else:
        extra = (" The proposer's own cautions (see Notes) still apply." if any(n.startswith("Proposer's double-check")
                                                                              for n in r.notes) else "")
        out += ["✅ No ingredient-specific item on the user's double-check list, and all produce is easy to scrub clean, peeled, "
                "or canned. The general questions in [USER_DOUBLE_CHECK.md](../../audit/USER_DOUBLE_CHECK.md) (for example, dried "
                "spices and tap water) still apply." + extra, ""]
    out += ["Handling:", ""] + [f"- {x}" for x in nfs.handling_lines(r)] + [f"- {rules_v2.leftovers(r)}"]
    out += ["- **Any packaged food (v3, D84):** read the whole ingredient list, not just the fat line. No whole egg or yolk, "
            "nuts or peanuts, shellfish or sauerkraut, and deli meat only if it is low-fat chicken or turkey. Products change, "
            "so recheck when you buy a new brand or package."]
    out += ["", "## Fat audit (USDA SR28, line by line)", "", ingredient_table(r), "", DISCLAIMER, ""]
    return "\n".join(out)


CHOL_FLAG = 100.0   # mg per serving (C36 attention flag, adjustable)
SAT_FLAG = 1.0      # g per serving


def _flag_cell(v, thr, unit, nd):
    if v is None:
        return f"? {unit}"
    return f"{g(v, nd)} {unit}" + (" 🔎" if v >= thr else "")


def render_index(approved):
    meals = [r for r in approved if r.course_kind() == "meal"]
    with_checks = [r for r in approved if rules_v2.check_items(r, usda())]
    out = [
        "# Approved Recipes (≤ 3 g fat per meal · ≤ 1 g per snack/dessert/side)",
        "",
        rules_v2.BANNER.format(rel="../"),
        "",
        "Every recipe in this folder passed **Agent E's fat audit** under the user's limits (issue #1, 2026-12-03). "
        "Meals (breakfast, mains, soups served as a meal) have at most **3 g** of fat per serving. Snacks, desserts, sides, "
        "sauces, drinks and side-portion soups have at most **1 g**. Fat is recalculated line by line from USDA SR28 data, "
        "not taken from rounded “0 g” labels. See [`../audit/AUDIT_STANDARD.md`](../audit/AUDIT_STANDARD.md).",
        "",
        "> **Building a plate:** add up the fat column. Main + side + sauce together should stay within 3 g, "
        "e.g. a 1.8 g main + 0.6 g side + 0.2 g sauce = 2.6 g.",
        "",
        "- 🟢 **TRACE**: under 0.10 g fat per serving",
        "- ✅ **PASS**: within the limit (3 g for a meal, 1 g for anything else)",
        "- ⚠️ 80 % of the limit or more: measure portions carefully",
        "- 🟡 contains an item on the user's [double-check list](../audit/USER_DOUBLE_CHECK.md)",
        f"- 🔎 attention flag (C36): cholesterol ≥ {CHOL_FLAG:g} mg or saturated fat ≥ {SAT_FLAG:g} g per serving. "
        "These are adjustable project thresholds, not clinical cut-offs, and a flag doesn't mean the page offers an "
        "alternative. **?** means the USDA entry has no value for that nutrient (unknown, not zero).",
        "",
        "> **Planning for cholesterol (C39/C55):** under your 18:14Z decisions, shellfish is excluded and the former shrimp, "
        "crab and scallop dishes now use cod. Compare the **Chol.** and **Sat.** columns below, and ask the care team for "
        "individual portion and frequency advice.",
        "",
        f"**{len(approved)} recipes passed**: {len(meals)} meals and {len(approved) - len(meals)} snacks, desserts, sides, "
        f"sauces and drinks. **{len(with_checks)}** include an item on the double-check list.",
        "",
    ]
    for cat, title in CATEGORY_TITLES.items():
        rs = sorted([r for r in approved if r.category == cat], key=lambda r: r.screened_fat())
        if not rs:
            continue
        out += [f"## {title}", "", "| Recipe | Counts as | Fat / serving | Sat fat | Chol. | Serving | Proposed by |",
                "|---|---|---:|---:|---:|---|---|"]
        for r in rs:
            t = r.totals()
            v = r.verdict()
            tier = "🟢" if v == "TRACE" else "✅"
            warn = " ⚠️" if r.near_limit() else ""
            chk = " 🟡" if rules_v2.check_items(r, usda()) else ""
            out.append(f"| [{r.title}]({cat}/{r.slug}.md){chk} | {course_label(r)} | {tier} {r.screened_fat():.3f} g{warn} | "
                       f"{_flag_cell(t['sat'], SAT_FLAG, 'g', 2)} | {_flag_cell(t['chol'], CHOL_FLAG, 'mg', 0)} | {serving_text(r)} | {r.origin.split(' — ')[0]} |")
        out.append("")
    out += [DISCLAIMER, ""]
    return "\n".join(out)


_SPICE_EXCL = ("mustard", "vinegar", "salt", "vanilla", "capers")


def _cq_groups(approved):
    """C44 selectors: unique recipe slugs per care-team question (live counts)."""
    U = usda()
    def has(r, pred):
        return any(pred(i) for i in r.ingredients)
    sel = [
        ("May commercially packaged dried herbs and spices be used, including those added after cooking?",
         lambda r: has(r, lambda i: (U[i.ndb]["desc"].startswith("Spices,") or i.ndb == "02066")
                       and not any(k in U[i.ndb]["desc"].lower() for k in _SPICE_EXCL))),
        ("Is our local tap water acceptable for these recipes, including any use without a final boil? "
         "(Counts only recipes that list water as an ingredient; washing and discarded cooking water are not counted.)",
         lambda r: has(r, lambda i: i.ndb == "14429")),
        ("May sealed, pasteurized cultured fat-free sour cream be used? (You have approved fat-free yogurt.)",
         lambda r: has(r, lambda i: i.ndb == "01180")),
        ("Do the listed borderline produce items, in the forms used, meet your 'easy to scrub' rule? (Please name any exceptions.)",
         lambda r: any(w.startswith("borderline produce") for _, w in rules_v2.check_items(r, U))),
        ("May sealed nonfat mozzarella made with pasteurized milk be used? (You have approved fat-free cottage cheese and cream cheese.)",
         lambda r: has(r, lambda i: i.ndb == "42304")),
        ("May paper-filtered coffee, including decaf, be used in the listed amounts?",
         lambda r: has(r, lambda i: i.ndb == "14209")),
        ("May sealed, commercial hard fat-free ice cream be used (not soft-serve)?",
         lambda r: has(r, lambda i: i.ndb == "19867")),
    ]
    rows = [(q, sum(1 for r in approved if f(r))) for q, f in sel]
    return sorted(rows, key=lambda x: -x[1])


def care_team_questions(approved):
    out = ["## Your answers so far", "",
           "**18:14Z:** approved: fat-free cottage cheese, fat-free cream cheese and fat-free yogurt; honey; fish; jarred salsa; "
           "tuna canned in water; cooked meat (beef, chicken, pork and others). Not allowed: seafood other than fish, nuts, "
           "sauerkraut, whole eggs (egg whites or egg substitute only), and deli meat other than low-fat chicken or turkey. The "
           "13 pages that conflicted were changed (shellfish → cod, nuts removed, whole egg → egg whites, sauerkraut → a tangy "
           "braise, ham and Canadian bacon → low-fat deli turkey) and recounted.", "",
           "**20:44Z:** approved: commercially packaged herbs and spices (even added after cooking), local tap water, sealed "
           "pasteurized cultured fat-free sour cream, sealed nonfat mozzarella made with pasteurized milk, paper-filtered coffee "
           "(including decaf) in the listed amounts, and sealed commercial hard fat-free ice cream. Produce: no cooked or "
           "frozen-then-cooked forms of hard-to-scrub produce; many-part produce such as cabbage and peas is excluded; "
           "few-part produce with an easily cleaned outside, such as watermelon, is included.", "",
           f"**What E changed for 20:44Z (Standard v4):** {_v4_pages(approved)} pages were reworked and recounted. The build "
           "now refuses cabbage (all kinds), bok choy, celery, scallions, leeks, grapes, cherries, asparagus, fresh or frozen "
           "green beans and peas, snow peas and okra. As a **conservative interim choice (not your explicit ban)**, E also "
           "removed raisins and dried cranberries, as dried forms of excluded produce. Canned forms were kept under your 14:02Z "
           "rule but are marked 🟡 where the fresh food is now excluded (see the questions below). Swaps: cabbage → turnip (stuffed cabbage rolls → stuffed peppers; red cabbage → red bell "
           "pepper), celery → green bell pepper, scallions and leeks → onion, bok choy, asparagus and okra → zucchini, snow "
           "peas → red bell pepper, fresh green beans → canned green beans, frozen peas → canned peas, grapes → canned "
           "pineapple, raisins → dried apricots, dried cranberries → canned whole-berry cranberry sauce. Watermelon and "
           "honeydew no longer carry a 🟡.", "",
           "**Your 20:44Z answers settled six item questions** (spices, tap water, sour cream, mozzarella, coffee, ice cream) "
           "**and most of the produce questions.** Three follow-ups remain from the 20:44Z wording:", "",
           "| # | Yes/no question | Pages |", "|---:|---|---:|"]
    U = usda()
    def n_with(ndbs):
        return sum(1 for r in approved if any(i.ndb in ndbs for i in r.ingredients))
    qs = [("Are **canned** forms of many-part produce still OK (canned green peas, canned green beans, canned cherries)? "
           "Your 14:02Z rule allows canned vegetables and fruit; your 20:44Z answer didn't mention canned forms.",
           n_with({"11311", "11813", "11056", "11729", "09072"})),
          ("Are **dried split peas** (a dried legume cooked like lentils) OK?", n_with({"16085"})),
          ("Are commercially dried **raisins and dried cranberries** OK? E removed them for now (0 pages use them); a yes "
           "lets them come back.", 0)]
    out += [f"| {k} | {q} | {n} |" for k, (q, n) in enumerate(qs, 1)]
    out += ["", "Canned berries, canned mushrooms and canned spinach are not on this list: your 20:44Z answer replied to a "
            "question that described E using them in place of fresh, and it kept that approach.", ""]
    return out


def _v4_pages(approved):
    return sum(1 for r in approved if any(c.startswith("User rules v4") for c in r.changes)
               or any(i.ndb == "09525" and "v4" in i.text for i in r.ingredients))


def status_block(approved):
    flagged = sum(1 for r in approved if rules_v2.check_items(r, usda()))
    meals = sum(1 for r in approved if r.course_kind() == "meal")
    return ["## Where things stand (updated 2026-12-03, after your 20:44Z answers)", "",
            f"- **{len(approved)} approved recipes** ({meals} meals, {len(approved) - meals} snacks, desserts, sides, sauces "
            f"and drinks). **{flagged}** of them use at least one item in the *Items in use* table below (marked 🟡 on the page).",
            "- **Every page already follows your 18:14Z decisions.** The build refuses any page with shellfish, nuts or peanuts, "
            "sauerkraut, whole egg or yolk, or deli meat other than low-fat chicken or turkey.",
            "- **Your 20:44Z answers are applied (Standard v4).** Every page follows them. Where the wording left a question "
            "(canned peas, green beans and cherries; dried split peas), E kept the item provisionally and marked it 🟡.",
            "- **Newest meals (B35):** pepper steak (lean beef eye of round), pork tenderloin rice bowl, chicken souvlaki pita, "
            "mini turkey meatloaves, and yellowfin tuna steak. All are cooked meat or fish, which you approved. The yellowfin "
            "page asks the care team how often to eat it (mercury).",
            "- **Still open:** the items in the *Items in use* table, plus the optional produce check below.", ""]


def scrub_ok_produce(approved):
    """Fresh produce E treats as easy to scrub (not flagged), so the user's produce list can confirm or veto it."""
    U = usda()
    cnt = {}
    for r in approved:
        for i in {i.ndb for i in r.ingredients}:
            d = U[i]["desc"] if i in U else ""
            if i[:2] in ("09", "11") and ", raw" in d.lower() and rules_v2.rule(i)[0] == "OK":
                cnt.setdefault(i, set()).add(r.slug)
    if not cnt:
        return []
    def nm(n):
        d = U[n]["desc"]
        d = re.sub(r",? ?(raw|fresh)\b.*$", "", d, flags=re.I).strip(" ,")
        for a, b in ((", flesh and skin", " (skin on)"), (", includes skin", ""), (", red, ripe", ""),
                     (", with peel", " (unpeeled)"), ("Squash, summer, ", ""), ("Squash, winter, ", "squash, "),
                     ("Peppers, sweet, ", "bell pepper, "), ("Peppers, hot chili, ", "chili pepper, "),
                     ("Peppers, ", "pepper, "), ("Yambean (jicama)", "jicama"), ("Radishes, oriental", "daikon radish")):
            d = d.replace(a, b)
        return d[:1].lower() + d[1:]
    names = {}
    for n, s in cnt.items():
        names.setdefault(nm(n), set()).update(s)
    items = sorted(names.items(), key=lambda kv: (-len(kv[1]), kv[0]))
    return ["**Fresh produce E treats as few-part and easy to scrub, so it carries no 🟡** (for you to confirm or veto; "
            "number of pages in parentheses): " + "; ".join(f"{k} ({len(v)})" for k, v in items) + ". "
            "If any of these is not on your approved list, tell E and every page that uses it will be swapped or withdrawn."]


def render_double_check(approved):
    by_item = {}
    for r in approved:
        for txt, why in rules_v2.check_items(r, usda()):
            key = why if txt == "(recipe)" else why.split(" — ")[0] if why.startswith("borderline") else why
            name = txt if txt != "(recipe)" else why
            by_item.setdefault(why, []).append((r, txt))
    out = ["# Ingredients for the user to double-check", "",
           f"Generated by `audit/tools/fat_audit.py` under the {rules_v2.UPDATE}. The user said: *“If there is an ingredient "
           "that you think is especially likely to not be allowed; assume it is allowed, make recipes with it, but include it "
           "in a list of ingredients for me to double check.”* Everything in **Items in use** below is used in approved recipes. If you rule "
           "an item out, tell Agent E, and every recipe that uses it will be swapped or withdrawn.", "",
           ] + status_block(approved) + care_team_questions(approved) + [
           "## Produce in use (optional check)", "",
           ] + scrub_ok_produce(approved) + [
           "",
           "## Items in use", "", "| Item | Why it is on the list | Used in |", "|---|---|---|"]
    for why, uses in sorted(by_item.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        items = sorted({t for _, t in uses if t != "(recipe)"})
        name = "; ".join(items[:3]) + (f" (+{len(items) - 3} more wordings)" if len(items) > 3 else "") if items else "—"
        _seen = {}
        for r, _ in uses:
            _seen.setdefault(r.slug, r)   # C54: one link per recipe
        links = ", ".join(f"[{r.title}](../approved-recipes/{r.category}/{r.slug}.md)" for r in _seen.values())
        out.append(f"| {name} | {why} | {links} |")
    out += ["", "## Withdrawn under the v2 rules", ""]
    if WITHDRAWN:
        out += [f"- **{r.title}** ({r.origin}): {why}" for r, why in WITHDRAWN]
    else:
        out.append("- none")
    out.append("")
    return "\n".join(out)


def v2_status(r):
    """For a v1 rejection: would the as-submitted recipe pass the user's v2 limits?"""
    try:
        bad = [i.text for i in r.ingredients if rules_v2.rule(i.ndb)[0] == "NO"]
    except Exception:  # noqa: BLE001
        bad = []
    f = r.screened_fat()
    if bad:
        return f"✖ still fails: not-easy-to-scrub produce ({', '.join(x.split(',')[0] for x in bad)})"
    if f <= r.limit() + 1e-9:
        return f"✔ would pass v2 ({f:.2f} ≤ {r.limit():g} g as a {r.course_kind()}); the approved fixed version is kept"
    return f"✖ still over: {f:.2f} > {r.limit():g} g"


def _is_v2_batch(r):
    m = _re.match(r"batch(\d+)", getattr(r, "_batch", "") or "")
    return bool(m) and int(m.group(1)) >= 9


def render_rejections(rejected, approved):
    by_slug = {r.slug: r for r in approved}
    out = [
        "# Rejection Log",
        "",
        "The first table lists recipes that **failed** Agent E's audit *as submitted* under **Standard v1** "
        "(< 0.5 g fat per serving and no fat-containing ingredient types). Where possible the auditor produced a corrected "
        "version that passes. Follow the link. The last column re-checks each submission against the user's **v2** limits "
        "(2026-12-03: at most 3 g per meal, at most 1 g per snack/dessert/side). Recipes rejected under v2 are in their own "
        "table below.",
        "",
        "| Submitted recipe | From | Computed fat / serving | Reason(s) under v1 | Fixed version | Under v2 |",
        "|---|---|---:|---|---|---|",
    ]
    v2_rej = [r for r in rejected if _is_v2_batch(r)]
    for r in rejected:
        if r in v2_rej:
            continue
        t = r.totals()
        reasons = list(r.reject_reasons)
        for i in r.ingredients:
            why = v1_ban_reason(i.ndb, i.usda_row()["desc"], i.label) or i.banned
            if why:
                reasons.append(f"⛔ {i.text.split(',')[0]}: {why}")
        if r.screened_fat() >= V1_LIMIT and t["fat"] < V1_LIMIT:
            reasons.append(f"Dry-basis cross-check {g(r.screened_fat(), 3)} g/serving ≥ 0.50 g "
                           f"(cooked basis {g(t['fat'], 3)} g)")
        if t["fat"] >= V1_LIMIT:
            reasons.append(f"Computed {g(t['fat'])} g/serving ≥ 0.50 g "
                           f"(top: {top_contributors(r)})")
        fix = ""
        if r.fixed_by and r.fixed_by in by_slug:
            fx = by_slug[r.fixed_by]
            fix = f"[{fx.title}](../approved-recipes/{fx.category}/{fx.slug}.md) — {fx.screened_fat():.2f} g"
        elif r.fixed_by:
            fix = r.fixed_by
        out.append(f"| {r.title} | {r.origin} | {g(t['fat'])} g | {'<br>'.join(reasons)} | {fix or '—'} | {v2_status(r)} |")
    if v2_rej:
        out += ["", "## Rejected under Standard v2 (≤ 3 g per meal, ≤ 1 g per snack/side; screened basis)", "",
                "| Submitted recipe | From | Screened fat / serving (as listed) | Reason | Fixed version |",
                "|---|---|---:|---|---|"]
        for r in v2_rej:
            fix = ""
            if r.fixed_by and r.fixed_by in by_slug:
                fx = by_slug[r.fixed_by]
                fix = f"[{fx.title}](../approved-recipes/{fx.category}/{fx.slug}.md) — {fx.screened_fat():.2f} g"
            elif r.fixed_by:
                fix = r.fixed_by
            why = list(r.reject_reasons) or [f"{r.screened_fat():.3f} g > {r.limit():g} g"]
            out.append(f"| {r.title} | {r.origin} | {r.screened_fat():.3f} g ({r.totals()['fat']:.3f} g) | "
                       f"{'<br>'.join(why)} | {fix or '—'} |")
    if EXTERNAL:
        out += ["", "### Also rejected — computed by the submitting agent with the same SR28 data and confirmed by E", "",
                "| Submitted recipe | From | Reported fat / serving | Reason | Fixed version / alternative |",
                "|---|---|---:|---|---|"]
        for e in EXTERNAL:
            fix = e.get("fix", "")
            if fix in by_slug:
                fx = by_slug[fix]
                fix = f"[{fx.title}](../approved-recipes/{fx.category}/{fx.slug}.md) — {fx.screened_fat():.2f} g"
            out.append(f"| {e['title']} | {e['origin']} | {e['fat']} | {e['reason']} | {fix or '—'} |")
    out += ["", "## Detail", ""]
    for r in rejected:
        out += [f"### {r.title}", "", f"From: {r.origin}" + (f" · Source: {r.source_url}" if r.source_url else ""),
                f"Servings as submitted: {r.servings} ({r.serving_desc})", "", ingredient_table(r), ""]
        if r.notes:
            out += [f"- {n}" for n in r.notes] + [""]
    return "\n".join(out)


def render_audit_log(approved, rejected):
    out = [
        "# Audit Log",
        "",
        f"Generated by `audit/tools/fat_audit.py`. Pass line (Standard v2, 2026-12-03): estimated fat per serving, using the "
        f"more conservative of the cooked and dry bases, is **≤ {MEAL_LIMIT:g} g for a meal** or **≤ {SNACK_LIMIT:g} g for a "
        f"snack / dessert / side / sauce / drink**, and the user's produce rules hold.",
        "",
        f"- Approved: **{len(approved)}** "
        f"(🟢 TRACE: {sum(1 for r in approved if r.verdict()=='TRACE')}, "
        f"✅ PASS: {sum(1 for r in approved if r.verdict()=='PASS')}; "
        f"{sum(1 for r in approved if r.screened_fat() < V1_LIMIT)} of them also meet the old v1 line of < 0.5 g)",
        f"- Rejected as submitted under v1: **{len(rejected) + len(EXTERNAL)}** (see [REJECTION_LOG.md](REJECTION_LOG.md))",
        f"- Withdrawn under the v2 produce rules: **{len(WITHDRAWN)}** (see [USER_DOUBLE_CHECK.md](USER_DOUBLE_CHECK.md))",
        "",
        "| Verdict | Recipe | Counts as | Fat/serving (screened) | Sat fat | Chol. | Batch file | Proposed by |",
        "|---|---|---|---:|---:|---:|---|---|",
    ]
    for r in sorted(approved, key=lambda r: r.screened_fat()):
        t = r.totals()
        v = r.verdict()
        icon = {"TRACE": "🟢", "PASS": "✅", "REJECT": "🔴", "NO-DATA": "⚫"}[v]
        out.append(f"| {icon} {v} | {r.title} | {course_label(r)} | {r.screened_fat():.3f} g | {g(t['sat'])} g | "
                   f"{g(t['chol'],1)} mg | `{r._batch}` | {r.origin.split(' — ')[0]} |")
    out.append("")
    return "\n".join(out)


def render_registry(approved, rejected):
    """Every USDA item that appears in an approved recipe, ranked by fat density."""
    used = {}
    for r in approved:
        for ing in r.ingredients:
            used.setdefault(ing.ndb, set()).add(r.title)
    rows = []
    for ndb, titles in used.items():
        u = usda()[ndb]
        rows.append((u["fat"] if u["fat"] is not None else 99.0, ndb, u, len(titles)))
    rows.sort()
    out = [
        "# Ingredient Registry (auto-generated)",
        "",
        "Every USDA SR28 food used in at least one **approved** recipe, ranked from leanest to fattiest "
        "per 100 g. For the ban list and rules see "
        "[AUDIT_STANDARD.md](AUDIT_STANDARD.md).",
        "",
        "| Fat g/100 g | Sat g/100 g | USDA SR28 food | NDB | Used in # approved recipes |",
        "|---:|---:|---|---|---:|",
    ]
    for fat, ndb, u, n in rows:
        out.append(f"| {g(u['fat'])} | {g(u['sat'], 3)} | {u['desc']} | `{ndb}` | {n} |")
    out.append("")
    return "\n".join(out)


def lookup(q):
    terms = [t.strip().lower() for t in q.split("&")]
    for ndb, u in usda().items():
        if all(t in u["desc"].lower() for t in terms):
            print(f"{ndb} | fat {u['fat']} | sat {u['sat']} | {u['desc']}")


def main(argv):
    if len(argv) > 1 and argv[1] == "--lookup":
        lookup(argv[2])
        return 0
    approved, rejected = load_specs()
    unused = sorted(set(rules_v2.overlay()) - rules_v2.USED)
    if unused:
        raise SystemExit(f"user_rules_v2 overlay keys match no recipe (use the ORIGINAL spec slug): {unused}")
    # Sanity: every approved spec must actually pass.
    bad = [r for r in approved if r.verdict() in ("REJECT", "NO-DATA")]
    slugs = [r.slug for r in approved]
    dup = {s for s in slugs if slugs.count(s) > 1}
    for r in sorted(approved, key=lambda r: r.screened_fat()):
        t = r.totals()
        print(f"{r.verdict():9s} {r.screened_fat():.3f}/{r.limit():g} g  {r.title}  [{r._batch}]")
    if bad or dup:
        for r in bad:
            print(f"!! APPROVED LIST CONTAINS FAILING RECIPE: {r.slug} ({r.verdict()}, {r.totals()['fat']:.3f} g) "
                  f"banned={r.banned()} missing={r.missing_fat()}")
        for s in dup:
            print(f"!! DUPLICATE SLUG: {s}")
        return 1
    if len(argv) > 1 and argv[1] == "--check":
        return 0
    # Write files
    for cat in CATEGORY_TITLES:
        os.makedirs(os.path.join(OUT_APPROVED, cat), exist_ok=True)
    # clear old generated recipe files
    for p in glob.glob(os.path.join(OUT_APPROVED, "*", "*.md")):
        os.remove(p)
    for r in approved:
        with open(os.path.join(OUT_APPROVED, r.category, r.slug + ".md"), "w", encoding="utf-8") as f:
            f.write(render_recipe(r))
    with open(os.path.join(OUT_APPROVED, "README.md"), "w", encoding="utf-8") as f:
        f.write(render_index(approved))
    with open(os.path.join(OUT_AUDIT, "REJECTION_LOG.md"), "w", encoding="utf-8") as f:
        f.write(render_rejections(rejected, approved))
    with open(os.path.join(OUT_AUDIT, "AUDIT_LOG.md"), "w", encoding="utf-8") as f:
        f.write(render_audit_log(approved, rejected))
    with open(os.path.join(OUT_AUDIT, "INGREDIENT_REGISTRY.md"), "w", encoding="utf-8") as f:
        f.write(render_registry(approved, rejected))
    with open(os.path.join(OUT_AUDIT, "USER_DOUBLE_CHECK.md"), "w", encoding="utf-8") as f:
        f.write(render_double_check(approved))
    # remove empty category folders
    for cat in CATEGORY_TITLES:
        d = os.path.join(OUT_APPROVED, cat)
        if not os.listdir(d):
            os.rmdir(d)
    print(f"\nWrote {len(approved)} approved recipes, {len(rejected)} rejections, {len(WITHDRAWN)} withdrawn (v2).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
