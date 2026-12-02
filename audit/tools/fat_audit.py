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

Pass rule (see audit/AUDIT_STANDARD.md):
    * no hard-banned ingredient, AND
    * computed total fat per serving  < 0.50 g   -> FAT-FREE
    * computed total fat per serving  < 0.10 g   -> TRACE (best tier)
"""
from __future__ import annotations

import csv
import json
import glob
import importlib.util
import os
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

PASS_LIMIT = 0.50   # g fat per serving, strictly less than (21 CFR 101.62(b)(1))
TRACE_LIMIT = 0.10  # g fat per serving, strictly less than
NEAR_LIMIT = 0.40   # flag recipes with little safety margin

AUDIT_DATE = "2026-12-02"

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
        """Per-serving fat if every cooked legume is counted at max(cooked value, dry value / DRY_YIELD).
        USDA's cooked and dry legume entries are separate analyses that don't always agree (adzuki: cooked 0.10,
        dry 0.53 ≈ 0.22 per 100 g cooked) — E5/E6 ruling: a recipe must pass on BOTH bases. None if no legumes."""
        if not any(i.ndb in LEGUME_DRY for i in self.ingredients):
            return None
        fat = 0.0
        for i in self.ingredients:
            _, f, _, _ = i.row()
            f = f or 0.0
            if i.ndb in LEGUME_DRY:
                dry_ndb, yld = LEGUME_DRY[i.ndb]
                f = max(f, i.grams * usda()[dry_ndb]["fat"] / 100.0 / yld)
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
        if f < PASS_LIMIT:
            return "FAT-FREE"
        return "REJECT"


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
        if "counted" in st:
            continue
        ms += list(_WATER_RE.finditer(st))
        if not have and _re.search(r"(tsp|Tbsp|cups?|splash|spoonful|as needed)\b[^.]{0,15}\bwater\b", st, _re.I):
            bad.append(st[:60])
    gs = [float(m.group(1)) for m in ms]
    if gs and round(sum(gs), 1) not in ok and any(round(g, 1) not in ok for g in gs):
        bad += [m.group(0) for m in ms]
    return bad


def load_specs():
    approved, rejected = [], []
    global EXTERNAL
    EXTERNAL = []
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
            if any(c.startswith("Neutropenia") for c in r.changes):
                r.changes = [_re.sub(r"^None — passed as (\w+)", r"Fat audit: no fat changes needed (passed as \1). "
                                     r"The neutropenia changes below were made afterwards", c) for c in r.changes]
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


def badge(v):
    return {"TRACE": "🟢 **TRACE** (< 0.10 g fat/serving)",
            "FAT-FREE": "🟡 **FAT-FREE** (< 0.50 g fat/serving)",
            "REJECT": "🔴 **REJECTED**",
            "NO-DATA": "⚫ **INSUFFICIENT DATA** (an ingredient has no USDA fat value)"}[v]


def ingredient_table(r: Recipe):
    lines = [
        "| Ingredient (as you measure it) | Grams in batch | USDA SR28 match (NDB) | Fat g/100 g | Fat in batch (g) |",
        "|---|---:|---|---:|---:|",
    ]
    for ing in r.ingredients:
        u, f, _, _ = ing.row()
        flag = " ⛔" if ing.ban_reason() else ""
        lines.append(
            f"| {ing.text}{flag} | {g(ing.grams, 1)} | {u['desc']} (`{ing.ndb}`) | "
            f"{g(u['fat'])} | {g(f, 3)} |")
    t = r.totals()
    lines.append(f"| **Whole batch** | **{g(t['batch_g'], 0)}** | | | **{g(t['batch_fat'], 3)}** |")
    lines.append(f"| **Per serving (÷ {g(r.servings, 0) if float(r.servings).is_integer() else r.servings})** "
                 f"| **≈ {g(t['g'], 0)}** | | | **{g(t['fat'], 3)}** |")
    d = r.legume_dry_basis_fat()
    if d is not None:
        lines += ["", f"**Dry-basis cross-check:** {g(d, 3)} g per serving when each cooked legume, couscous, soba or "
                      f"rice noodle is counted at the higher of its cooked USDA value or its dry USDA value ÷ cooking yield "
                      f"(beans/lentils 2.4, couscous 3.03, soba 2.0, rice noodles 2.4). USDA's cooked and dry entries "
                      f"don't always agree, so a recipe must pass on both bases."]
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
    "trace of natural fat. Our screening threshold is **< 0.5 g estimated fat per serving**, borrowed from "
    "the FDA's fat-free cut-off; passing it does **not** establish eligibility for an FDA nutrient claim "
    "(21 CFR 101.62 has further conditions). Anything you add that is not listed (sides, toppings, "
    "dippers, bigger portions) adds fat that is **not** included. Brands vary: buy products whose label says **0 g total fat** *and* whose "
    "ingredient list contains **no oil, butter, cream, egg yolk, nuts, seeds, coconut, cocoa "
    "or chocolate**. This is not medical advice — very high cholesterol needs a clinician; "
    "the AHA advises limiting saturated fat rather than eliminating all fat."
)


def render_recipe(r: Recipe):
    t = r.totals()
    v = r.verdict()
    ns = nfs.screen(r, usda())
    out = [f"# {r.title}", "", nfs.HOLD_BANNER.format(rel="../../"), "",
           f"**Neutropenic screen:** {nfs.badge(ns)}. *(source: {ns['source']})*", ""]
    out.append(f"**Fat screen:** {badge(v)} — estimated **{g(t['fat'], 2)} g total fat** per serving "
               f"· saturated fat {g(t['sat'], 2)} g · cholesterol "
               f"{(g(t['chol'], 1) + ' mg') if t['chol'] is not None else 'not listed in USDA for every ingredient'}")
    out.append("")
    if r.screened_fat() >= NEAR_LIMIT and v != "REJECT":
        out.append("> ⚠️ **Near the limit** — measure portions and do not add extras; "
                   "a bigger portion or an extra topping can push this over 0.5 g.")
        out.append("")
    if r.summary:
        out += [r.summary, ""]
    out += [
        "| | |", "|---|---|",
        f"| **Category** | {CATEGORY_TITLES.get(r.category, r.category)} |",
        f"| **Servings** | {r.servings} — {r.serving_desc} |",
        f"| **One serving is** | 1/{g(r.servings, 0) if float(r.servings).is_integer() else r.servings} of the whole batch "
        f"(≈ {g(t['g'], 0)} g = total raw/dry ingredient weight ÷ servings — not the cooked weight, since rice and noodles absorb "
        f"water and simmering evaporates it). Stir well and divide the finished batch equally, splitting solids and liquid evenly; "
        f"cup sizes are approximate |",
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
    for ing in r.ingredients:
        out.append(f"- {ing.text}")
    out += ["", "## Method", ""]
    for i, s in enumerate(r.steps, 1):
        out.append(f"{i}. {s}")
    if r.flavor:
        out += ["", "## Why it tastes good without fat", "", r.flavor]
    label_lines = [f"- **{ing.text.split(',')[0]}** — {ing.label}" for ing in r.ingredients if ing.label]
    if label_lines:
        out += ["", "## Label checks (required when shopping)", ""] + label_lines
    if r.changes:
        out += ["", "## Auditor changes vs. the submitted version", ""]
        out += [f"- {c}" for c in r.changes]
    if r.notes:
        out += ["", "## Notes", ""] + [f"- {n}" for n in r.notes]
    out += ["", "## Neutropenic food-safety screen (preliminary)", "", f"Verdict: {nfs.badge(ns)}.", ""]
    if ns["items"]:
        out += ["Items eaten without being cooked in this recipe:", ""]
        out += [f"- {t} — class **{c}**" + (f" ({how})" if how != "raw" else "") + (f"; {note}" if note else "")
                for _, t, c, note, how in ns["items"]]
        out.append("")
    if ns["reasons"]:
        out += [f"- {x}" for x in ns["reasons"]] + [""]
    man = nfs.handling().get(r.slug, {})
    for n in (man.get("notes") or []):
        if n not in ns["reasons"]:
            out.append(f"- {n}")
    out += ["", "Handling rules for this recipe:", ""] + [f"- {x}" for x in nfs.handling_lines(r)]
    out += ["", "## Fat audit (USDA SR28, line by line)", "", ingredient_table(r), "", DISCLAIMER, ""]
    return "\n".join(out)


def render_index(approved):
    out = [
        "# Approved Fat-Free Recipes",
        "",
        "Every recipe in this folder passed **Agent E's fat audit**: no hard-banned ingredient and "
        "an **estimated** total fat of **< 0.5 g per serving**, recalculated line by line from USDA "
        "SR28 data (not from rounded “0 g” labels). This is a screening threshold, not an FDA claim. "
        "See [`../audit/AUDIT_STANDARD.md`](../audit/AUDIT_STANDARD.md).",
        "",
        "> **Do not combine dishes without re-adding.** Each recipe is audited on its own. Two FAT-FREE dishes "
        "eaten together can exceed 0.5 g (e.g. 0.45 g + 0.30 g = 0.75 g). Use the fat column to plan a meal.",
        "",
        "- 🟢 **TRACE** — computed < 0.10 g fat per serving (the leanest tier)",
        "- 🟡 **FAT-FREE** — computed < 0.50 g fat per serving (same number as the FDA “fat free” cut-off)",
        "- ⚠️ — 0.40 g or more: measure portions carefully",
        "",
        f"**{len(approved)} recipes passed the fat screen.**",
        "",
    ]
    ns = {r.slug: nfs.screen(r, usda())["verdict"] for r in approved}
    cnt = {k: sum(1 for v in ns.values() if v == k) for k in ("N-OK", "N-CARE-TEAM", "N-HOLD")}
    out[2:2] = [nfs.HOLD_BANNER.format(rel="../"), "",
                f"**Neutropenic screen (preliminary): {cnt['N-OK']} N-OK · {cnt['N-CARE-TEAM']} N-CARE-TEAM · "
                f"{cnt['N-HOLD']} N-HOLD.** N-OK means no raw-produce concern was found in the method under the stated "
                f"handling; it is **not** a clearance. N-HOLD recipes must not be used during neutropenia as written.", ""]
    for cat, title in CATEGORY_TITLES.items():
        rs = sorted([r for r in approved if r.category == cat], key=lambda r: r.totals()["fat"])
        if not rs:
            continue
        out += [f"## {title}", "", "| Recipe | Neutropenic screen | Tier | Fat / serving | Sat fat | Serving | Proposed by |",
                "|---|---|---|---:|---:|---|---|"]
        for r in rs:
            t = r.totals()
            v = r.verdict()
            tier = "🟢 TRACE" if v == "TRACE" else "🟡 FAT-FREE"
            warn = " ⚠️" if r.screened_fat() >= NEAR_LIMIT else ""
            nv = {"N-OK": "✅ N-OK (prelim.)", "N-CARE-TEAM": "🟠 N-CARE-TEAM", "N-HOLD": "⛔ N-HOLD"}[ns[r.slug]]
            out.append(f"| [{r.title}]({cat}/{r.slug}.md) | {nv} | {tier} | {g(t['fat'])} g{warn} | "
                       f"{g(t['sat'])} g | {r.serving_desc} | {r.origin.split(' — ')[0]} |")
        out.append("")
    out += [DISCLAIMER, ""]
    return "\n".join(out)


def render_rejections(rejected, approved):
    by_slug = {r.slug: r for r in approved}
    out = [
        "# Rejection Log",
        "",
        "Recipes submitted by the swarm that **failed** Agent E's audit *as submitted*. "
        "Where possible the auditor produced a corrected version that passes — follow the link.",
        "",
        "| Submitted recipe | From | Computed fat / serving | Reason(s) | Fixed version |",
        "|---|---|---:|---|---|",
    ]
    for r in rejected:
        t = r.totals()
        reasons = list(r.reject_reasons)
        for txt, why in r.banned():
            reasons.append(f"⛔ {txt.split(',')[0]}: {why}")
        if r.screened_fat() >= PASS_LIMIT and t["fat"] < PASS_LIMIT:
            reasons.append(f"Dry-basis cross-check {g(r.screened_fat(), 3)} g/serving ≥ 0.50 g "
                           f"(cooked basis {g(t['fat'], 3)} g)")
        if t["fat"] >= PASS_LIMIT:
            reasons.append(f"Computed {g(t['fat'])} g/serving ≥ 0.50 g "
                           f"(top: {top_contributors(r)})")
        fix = ""
        if r.fixed_by and r.fixed_by in by_slug:
            fx = by_slug[r.fixed_by]
            fix = f"[{fx.title}](../approved-recipes/{fx.category}/{fx.slug}.md) — {g(fx.totals()['fat'])} g"
        elif r.fixed_by:
            fix = r.fixed_by
        out.append(f"| {r.title} | {r.origin} | {g(t['fat'])} g | {'<br>'.join(reasons)} | {fix or '—'} |")
    if EXTERNAL:
        out += ["", "### Also rejected — computed by the submitting agent with the same SR28 data and confirmed by E", "",
                "| Submitted recipe | From | Reported fat / serving | Reason | Fixed version / alternative |",
                "|---|---|---:|---|---|"]
        for e in EXTERNAL:
            fix = e.get("fix", "")
            if fix in by_slug:
                fx = by_slug[fix]
                fix = f"[{fx.title}](../approved-recipes/{fx.category}/{fx.slug}.md) — {g(fx.totals()['fat'])} g"
            out.append(f"| {e['title']} | {e['origin']} | {e['fat']} | {e['reason']} | {fix or '—'} |")
    out += ["", "## Detail", ""]
    for r in rejected:
        t = r.totals()
        out += [f"### {r.title}", "", f"From: {r.origin}" + (f" · Source: {r.source_url}" if r.source_url else ""),
                f"Servings as submitted: {r.servings} ({r.serving_desc})", "", ingredient_table(r), ""]
        if r.notes:
            out += [f"- {n}" for n in r.notes] + [""]
    return "\n".join(out)


def render_audit_log(approved, rejected):
    out = [
        "# Audit Log",
        "",
        f"Generated by `audit/tools/fat_audit.py`. Pass line: computed total fat **< {PASS_LIMIT} g/serving** "
        "and no hard-banned ingredient.",
        "",
        f"- Approved: **{len(approved)}** "
        f"(🟢 TRACE: {sum(1 for r in approved if r.verdict()=='TRACE')}, "
        f"🟡 FAT-FREE: {sum(1 for r in approved if r.verdict()=='FAT-FREE')})",
        f"- Rejected as submitted: **{len(rejected) + len(EXTERNAL)}** (see [REJECTION_LOG.md](REJECTION_LOG.md))",
        "",
        "| Verdict | Recipe | Fat/serving | Sat fat | Chol. | Batch file | Proposed by |",
        "|---|---|---:|---:|---:|---|---|",
    ]
    for r in sorted(approved + rejected, key=lambda r: (r.verdict() == "REJECT", r.totals()["fat"])):
        t = r.totals()
        v = r.verdict()
        icon = {"TRACE": "🟢", "FAT-FREE": "🟡", "REJECT": "🔴", "NO-DATA": "⚫"}[v]
        out.append(f"| {icon} {v} | {r.title} | {g(t['fat'])} g | {g(t['sat'])} g | {g(t['chol'],1)} mg | "
                   f"`{r._batch}` | {r.origin.split(' — ')[0]} |")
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
    # Sanity: every approved spec must actually pass.
    bad = [r for r in approved if r.verdict() in ("REJECT", "NO-DATA")]
    slugs = [r.slug for r in approved]
    dup = {s for s in slugs if slugs.count(s) > 1}
    for r in sorted(approved + rejected, key=lambda r: r.totals()["fat"]):
        t = r.totals()
        print(f"{r.verdict():9s} {t['fat']:.3f} g/serv  {r.title}  [{r._batch}]")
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
    # remove empty category folders
    for cat in CATEGORY_TITLES:
        d = os.path.join(OUT_APPROVED, cat)
        if not os.listdir(d):
            os.rmdir(d)
    print(f"\nWrote {len(approved)} approved recipes, {len(rejected)} rejections.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
