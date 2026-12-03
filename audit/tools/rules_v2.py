"""
Standard v2: the user's rules from issue #1, 2026-12-03 14:02Z.

    - Fat: at most 3 g per meal and at most 1 g per snack/dessert/etc. (limits live in fat_audit.py).
    - Fruit and vegetables that are easy to scrub clean (apple, tomato, zucchini, ...) are allowed;
      ones that are not easy to scrub clean (blackberries, broccoli, ...) are not.
      Canned vegetables and fruit, and pasteurized fruit juice, are OK.
    - Assume all other ingredients are OK. An ingredient E thinks is especially likely to be disallowed is
      still used, but it goes on the user's double-check list (audit/USER_DOUBLE_CHECK.md).

This module has three parts:
    * classification of every NDB as NO, CHECK or OK (audit/data/user_rules_v2.csv; OK by default);
    * GENERIC_SWAPS, which replace each NO item with an allowed product (dried herb, canned item or a similar
      vegetable), rewriting the ingredient line, method text and title;
    * per-recipe overlays in audit/specs/user_rules_v2/*.json (keys: swap, text, step_edits, drop_steps, add_steps,
      title, new_slug, check, notes, withdraw), which are applied after the generic swaps.
A recipe that still contains a NO item after the swaps fails loudly. It is never published.
"""
from __future__ import annotations

import csv
import glob
import json
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
RULES_CSV = os.path.join(ROOT, "audit", "data", "user_rules_v2.csv")
OVERLAY_DIR = os.path.join(ROOT, "audit", "specs", "user_rules_v2")
UPDATE = "#User updates, issue #1, 2026-12-03 (14:02Z rules; 18:14Z and 20:44Z ingredient decisions)"

_RULES = None
_OVERLAY = None


def rules():
    global _RULES
    if _RULES is None:
        with open(RULES_CSV, newline="", encoding="utf-8") as f:
            _RULES = {r["ndb"]: (r["rule"], r["reason"]) for r in csv.DictReader(f)}
    return _RULES


# A75: fail closed. An SR28 entry that is not listed in user_rules_v2.csv but names hard-to-scrub produce is NO
# (CHECK if commercially dried), unless it is canned. This catches frozen or cooked variants such as frozen
# raspberries 09306 or frozen broccoli 11094 before they can be imported.
HARD_TO_SCRUB = re.compile(
    r"\b(blackberr|raspberr|strawberr|blueberr|boysenberr|loganberr|mulberr|elderberr|gooseberr|huckleberr|cloudberr|"
    r"broccoli|cauliflower|spinach|kale|chard|collards?|mustard greens|turnip greens|beet greens|dandelion greens|"
    r"mushrooms?|sprouts?|sprouted|cantaloupe|lettuce|arugula|watercress|endive|radicchio|"
    r"basil, fresh|dill weed, fresh|parsley, fresh|coriander \(cilantro\) leaves|thyme, fresh|spearmint, fresh|"
    r"peppermint, fresh|rosemary, fresh|chives, raw)", re.I)
_DESC = None


def _desc(ndb):
    global _DESC
    if _DESC is None:
        _DESC = {}
        for path in (os.path.join(os.path.dirname(RULES_CSV), "usda_sr28_fat.csv"),
                     os.path.join(os.path.dirname(RULES_CSV), "supplemental_fdc.csv")):
            if os.path.exists(path):
                with open(path, newline="", encoding="utf-8") as fh:
                    for row in csv.reader(fh):
                        if row and row[0] not in _DESC:
                            _DESC[row[0]] = row[1] if len(row) > 1 else ""
    return _DESC.get(ndb, "")


# Standard v3 (#User, issue #1, 2026-12-03 18:14Z): explicit ingredient decisions. These guards catch any SR28 entry
# not already listed in user_rules_v2.csv, so a new import can't slip a disallowed food through.
V3_UPDATE = "#User decisions, issue #1, 2026-12-03 18:14Z"
_V3_NO = "not allowed by the user (" + V3_UPDATE + ")"


def _fat100(ndb):
    try:
        with open(os.path.join(os.path.dirname(RULES_CSV), "usda_sr28_fat.csv"), newline="", encoding="utf-8") as fh:
            for row in csv.reader(fh):
                if row and row[0] == ndb:
                    return float(row[2])
    except (OSError, ValueError, IndexError):
        pass
    return None


def v3_rule(ndb, d):
    """NO rule from the user's 18:14Z decisions, or None."""
    low = d.lower()
    if low.startswith(("crustaceans", "mollusks")):
        return ("NO", f"{_V3_NO}: seafood other than fish")
    if low.startswith(("nuts,", "peanut", "peanuts")) or "peanut butter" in low:
        return ("NO", f"{_V3_NO}: nuts (peanuts treated as nuts)")
    if low.startswith("sauerkraut"):
        return ("NO", f"{_V3_NO}: sauerkraut")
    if low.startswith("egg,") and not low.startswith("egg, white"):
        return ("NO", f"{_V3_NO}: eggs must be egg whites or egg substitute")
    if ndb[:2] == "07":
        fat = _fat100(ndb)
        poultry_only = re.search(r"chicken|turkey", low) and not re.search(r"pork|beef|ham\b|bacon|veal|lamb", low)
        if not poultry_only or fat is None or fat > 3.0:
            return ("NO", f"{_V3_NO}: deli or processed meat must be low-fat chicken or turkey")
    if ndb[:2] == "10" and re.search(r"cured|bacon|\bham\b|sausage", low):
        return ("NO", f"{_V3_NO}: deli or cured meat must be low-fat chicken or turkey")
    return None


# Standard v4 (#User, issue #1, 2026-12-03 20:44Z): "No cooked or frozen-then-cooked forms of hard-to-scrub produce
# are allowed. For the Borderline produce, things like cabbage and peas where there are many individual parts that need
# to be washed; do not include them. For things like watermelon ... include them." Canned forms stay allowed (14:02Z).
V4_UPDATE = "#User decisions, issue #1, 2026-12-03 20:44Z"
_V4_MANY = re.compile(r"^(cabbage|celery,|onions, spring|scallion|leeks|grapes,|cherries|asparagus|beans, snap|"
                      r"peas, edible-podded|peas, green(?!, split)|okra|brussels|raisins|currants|cranberries)", re.I)


def v4_rule(ndb, d):
    """NO rule from the user's 20:44Z produce decision, or None. Canned forms are exempt."""
    low = d.lower()
    if ndb[:2] in ("09", "11") and _V4_MANY.search(low) and "canned" not in low:
        return ("NO", f"many-part produce (or a dried or frozen form of it) is not allowed ({V4_UPDATE})")
    return None


def rule(ndb):
    r = rules().get(ndb)
    if r is not None:
        return r
    d = _desc(ndb)
    v3 = v3_rule(ndb, d) if d else None
    if v3:
        return v3
    v4 = v4_rule(ndb, d) if d else None
    if v4:
        return v4
    if d and HARD_TO_SCRUB.search(d) and "canned" not in d.lower():
        if re.search(r"dried|dehydrated", d, re.I):
            return ("CHECK", "commercially dried form of hard-to-scrub produce (auto-flagged, A75)")
        return ("NO", "hard-to-scrub produce, any frozen or cooked form (auto-guard, A75; user rule 2026-12-03)")
    return ("OK", "")


USED = set()   # overlay keys looked up by apply(); fat_audit fails on unused keys (E52)


def overlay():
    global _OVERLAY
    if _OVERLAY is None:
        _OVERLAY = {}
        for path in sorted(glob.glob(os.path.join(OVERLAY_DIR, "*.json"))):
            with open(path, encoding="utf-8") as fh:
                data = json.load(fh)
            for slug, entry in data.items():
                if slug in _OVERLAY:
                    raise ValueError(f"duplicate v2 overlay entry {slug} ({path})")
                _OVERLAY[slug] = entry
    return _OVERLAY


# ---------------------------------------------------------------------------
# Generic swaps for NO items
# ---------------------------------------------------------------------------
def _herb(name, new_ndb, tsp_g):
    def make(grams):
        f = 0.1 if grams > 10 else 0.2          # dried ≈ ⅕ the fresh weight (⅒ for big handfuls; dried is stronger)
        g = max(0.2, round(grams * f, 1))
        tsp = g / tsp_g
        if tsp >= 3:
            meas = f"about {round(tsp / 3 * 2) / 2:g} Tbsp"
        else:
            meas = f"about {max(0.25, round(tsp * 4) / 4):g} tsp"
        return new_ndb, g, f"{g:g} g ({meas}) dried {name}"
    return make


def _same(new_ndb, text):
    return lambda grams: (new_ndb, grams, f"{grams:g} g {text}")


def _scaled(new_ndb, factor, text):
    def make(grams):
        g = round(grams * factor)
        return new_ndb, g, f"{g:g} g {text}"
    return make


HERB_WORDS = r"(?:basil|dill(?: weed)?|thyme|spearmint|mint|parsley|cilantro|coriander(?: \(cilantro\))?(?: leaves)?|chives)"
GENERIC_SWAPS = {
    # ndb: (maker(grams)->(ndb, grams, text), [(step regex, replacement)], [(title regex, replacement)], why)
    "02044": (_herb("basil", "02003", 0.7), [(r"\bfresh basil\b", "dried basil"), (r"\bbasil leaves\b", "dried basil"),
                                              (r"\btorn basil\b", "dried basil"), (r"\bminced basil\b", "dried basil")], [], "fresh basil"),
    "02045": (_herb("dill", "02017", 1.0), [(r"\bfresh dill\b", "dried dill")], [], "fresh dill"),
    "02049": (_herb("thyme", "02042", 1.0), [(r"\bfresh thyme\b", "dried thyme"), (r"\bthyme leaves\b", "dried thyme")], [], "fresh thyme"),
    "02065": (_herb("mint (spearmint)", "02066", 0.5), [(r"\bfresh (?:spear)?mint\b", "dried mint"), (r"\b(?:spear)?mint leaves\b", "dried mint")], [], "fresh mint"),
    "11297": (_herb("parsley", "02029", 0.5), [(r"\bfresh parsley\b", "dried parsley")], [], "fresh parsley"),
    "11165": (_herb("cilantro (coriander leaf)", "02012", 0.6), [(r"\bfresh cilantro\b", "dried cilantro"), (r"\bcilantro leaves\b", "dried cilantro")], [], "fresh cilantro"),
    "11156": (lambda g: ("11615", max(0.2, round(g * 0.07, 1)),
                         f"{max(0.2, round(g * 0.07, 1)):g} g (about {max(0.5, round(max(0.2, round(g * 0.07, 1)) / 0.2 * 2) / 2):g} Tbsp) freeze-dried chives"),
              [(r"\bfresh chives\b", "freeze-dried chives")], [], "fresh chives"),
    "11260": (_same("11264", "canned sliced mushrooms, drained (weighed after draining)"),
              [(r"\b(?:fresh |raw )?white mushrooms\b", "canned mushrooms"), (r"\bfresh mushrooms\b", "canned mushrooms")], [], "fresh mushrooms"),
    "11266": (_same("11264", "canned sliced mushrooms, drained (weighed after draining)"),
              [(r"\bCRIMINI mushrooms\b", "canned mushrooms"), (r"\bcrimini mushrooms\b", "canned mushrooms"), (r"\bcrimini\b", "canned mushroom"),
               (r"\bCRIMINI\b", "canned mushroom")], [(r"\bCrimini\b", "Mushroom")], "fresh crimini mushrooms"),
    "11457": (_scaled("11461", 0.4, "canned spinach, drained (replaces fresh spinach)"),
              [(r"\b(?:baby |fresh )?spinach\b", "canned spinach")], [], "fresh spinach"),
    "09316": (_same("09317", "canned strawberries, weighed WITH their syrup (fruit and syrup are used together; not drained)"),
              [(r"\bfresh strawberries\b", "canned strawberries"), (r"\bhulled,? (?:raw )?strawberries\b", "canned strawberries"),
               (r"\bwashed, hulled strawberries\b", "canned strawberries"), (r"\braw strawberries\b", "canned strawberries")], [], "fresh strawberries"),
    "09318": (_same("09317", "canned strawberries, weighed WITH their syrup (fruit and syrup are used together; not drained) (replaces frozen strawberries)"),
              [(r"\bfrozen (?:unsweetened )?strawberries\b", "canned strawberries")], [], "frozen strawberries"),
    "09050": (_same("09052", "canned blueberries, weighed WITH their syrup (fruit and syrup are used together; not drained)"), [(r"\b(?:fresh |raw )?blueberries\b", "canned blueberries")], [], "fresh blueberries"),
    "09302": (_same("09304", "canned raspberries, weighed WITH their syrup (fruit and syrup are used together; not drained)"), [(r"\b(?:fresh |raw )?raspberries\b", "canned raspberries")], [], "fresh raspberries"),
    "09181": (_same("09176", "peeled ripe mango, cubed (replaces cantaloupe)"),
              [(r"\bcantaloupe\b", "mango"), (r"\bmelon\b", "mango")], [(r"\bCantaloupe\b", "Mango"), (r"\bMelon\b", "Mango")], "cantaloupe"),
    "11090": (_same("11477", "zucchini, diced (replaces broccoli)"),
              [(r"\bbroccoli florets\b", "diced zucchini"), (r"\bbroccoli\b", "zucchini")], [(r"\bBroccoli\b", "Zucchini")], "broccoli"),
    "11092": (_same("11477", "zucchini, diced (replaces frozen broccoli)"),
              [(r"\b(?:frozen )?(?:chopped )?broccoli florets\b", "diced zucchini"), (r"\b(?:frozen )?(?:chopped )?broccoli\b", "zucchini")],
              [(r"\bBroccoli\b", "Zucchini")], "frozen broccoli"),
    "11135": (_same("11564", "turnip, peeled and cubed (replaces cauliflower)"),
              [(r"\bcauliflower florets\b", "turnip chunks"), (r"\bcauliflower\b", "turnip")], [(r"\bCauliflower\b", "Turnip")], "cauliflower"),
    "11252": (_same("11205", "cucumber, thinly sliced (replaces lettuce)"),
              [(r"\blettuce leaves\b", "cucumber slices"), (r"\blettuce\b", "cucumber")], [(r"\bLettuce\b", "Cucumber")], "lettuce"),
    # ---- v4 (#User 20:44Z): many-part produce ----
    "11109": (_same("11564", "turnip, scrubbed, peeled and shredded or chopped (replaces cabbage)"),
              [(r"\b(?:the )?outer (?:cabbage )?leaves\b", "the turnip peel"),
               (r"\b(?:shredded |chopped |sliced )?(?:green |savoy |napa )?cabbage(?: leaves| head| wedges?| ribbons| shreds)?\b", "turnip")],
              [(r"\bCabbage\b", "Turnip"), (r"\bcabbage\b", "turnip")], "v4:cabbage"),
    "11112": (_same("11821", "red bell pepper, finely chopped (replaces red cabbage)"),
              [(r"\b(?:shredded |chopped )?red cabbage\b", "red bell pepper"), (r"\bcabbage\b", "red pepper")],
              [(r"\bRed Cabbage\b", "Red Pepper"), (r"\bCabbage\b", "Red Pepper")], "v4:red cabbage"),
    "11116": (_same("11477", "zucchini, cut in half-moons (replaces bok choy)"),
              [(r"\b(?:shredded )?bok choy(?: \(pak-choi\))?(?: leaves| stems| stalks)?\b", "zucchini"), (r"\bpak-choi\b", "zucchini")],
              [(r"\bBok Choy\b", "Zucchini")], "v4:bok choy"),
    "11143": (_same("11333", "green bell pepper, diced (replaces celery)"),
              [(r"\b(?:chopped |diced |sliced )?celery(?: stalks?| ribs?)?\b", "green pepper")],
              [(r"\bCelery\b", "Green Pepper")], "v4:celery"),
    "11291": (_same("11282", "onion, peeled and finely chopped (replaces scallions)"),
              [(r"\b(?:sliced |chopped )?(?:scallions?|green onions?)(?: \(?greens?\)?| \(?whites?\)?| tops?)?\b", "chopped onion")],
              [(r"\bScallions?\b", "Onion"), (r"\bGreen Onions?\b", "Onion")], "v4:scallions"),
    "11246": (_same("11282", "onion, peeled and sliced (replaces leeks)"),
              [(r"\b(?:sliced )?leeks?\b", "onion")], [(r"\bLeeks?\b", "Onion")], "v4:leeks"),
    "09132": (_same("09354", "canned pineapple chunks in juice, drained (replaces grapes)"),
              [(r"\bgrapes\b", "pineapple chunks")], [(r"\bGrapes\b", "Pineapple")], "v4:grapes"),
    "11011": (_same("11477", "zucchini, cut in 1-inch pieces (replaces asparagus)"),
              [(r"\basparagus (?:spears|tips|pieces)\b", "zucchini"), (r"\basparagus\b", "zucchini")],
              [(r"\bAsparagus\b", "Zucchini")], "v4:asparagus"),
    "11052": (_same("11056", "canned green beans, drained (replaces fresh green beans; already cooked, so just heat through)"),
              [(r"\b(?:raw |fresh )?green beans\b", "canned green beans")], [], "v4:fresh green beans"),
    "11300": (_same("11821", "red bell pepper, cut in strips (replaces snow peas)"),
              [(r"\b(?:snow|snap|sugar snap) peas\b", "red pepper strips")], [(r"\b(?:Snow|Snap) Peas\b", "Red Pepper")], "v4:snow peas"),
    "11278": (_same("11477", "zucchini, sliced (replaces okra)"),
              [(r"\b(?:sliced )?okra\b", "zucchini")], [(r"\bOkra\b", "Zucchini")], "v4:okra"),
    "11280": (_same("11477", "zucchini, sliced (replaces frozen okra)"),
              [(r"\b(?:frozen )?(?:sliced )?okra\b", "zucchini")], [(r"\bOkra\b", "Zucchini")], "v4:frozen okra"),
    "11313": (_same("11813", "canned green peas, no salt added, drained (replaces frozen peas; already cooked, so just heat through)"),
              [(r"\bfrozen (?:green )?peas\b", "canned peas")], [], "v4:frozen peas"),
    "09298": (_same("09032", "dried apricots, chopped (replaces raisins)"),
              [(r"\b(?:seedless )?raisins\b", "chopped dried apricots")], [(r"\bRaisins?\b", "Apricot")], "v4:raisins"),
    "09079": (_same("09032", "dried apricots, chopped (replaces dried cranberries)"),
              [(r"\b(?:sweetened )?dried cranberries\b", "chopped dried apricots"), (r"\bcranberries\b", "dried apricots")],
              [(r"\bCranberry\b", "Apricot")], "v4:dried cranberries"),
}

# v4: when a swap changes the title, the page is renamed too (the ORIGINAL slug stays the overlay key)
V4_SLUG = {"11109": [("cabbage", "turnip")], "11112": [("cabbage", "red-pepper")], "11116": [("bok-choy", "zucchini")],
           "11143": [("celery", "green-pepper")], "11291": [("scallions", "onion"), ("scallion", "onion")],
           "11246": [("leek", "onion")], "09132": [("grapes", "pineapple")], "11011": [("asparagus", "zucchini")],
           "11278": [("okra", "zucchini")], "11280": [("okra", "zucchini")], "09298": [("raisin", "apricot")],
           "09079": [("cranberry", "apricot")]}


_HERB_NAME = {"02044": "basil", "02045": "dill", "02049": "thyme", "11297": "parsley", "11165": "cilantro", "11156": "chives"}
_CLEANUP = [(r"\bdried dried\b", "dried"), (r"\bchopped dried\b", "dried"), (r"\bwashed,? (?:and )?canned\b", "canned"),
            (r"\b(?<!dried )spearmint\b", "dried mint"), (r"\bdried mint \(dried mint\)", "dried mint (spearmint)"),
            (r"\bcanned canned\b", "canned"), (r"\(replaces canned spinach\)", "(replaces fresh spinach)")]


def _sub_all(pairs, s):
    for pat, rep in pairs:
        s = re.sub(pat, rep, s, flags=re.I if pat.lower() == pat else 0)
    return s


def apply(r, I):
    """Apply generic NO-item swaps and the per-recipe v2 overlay. Returns a withdraw reason, or None."""
    o = overlay().get(r.slug, {})
    USED.add(r.slug)
    r.v2_checks = list(o.get("check", []))
    if o.get("withdraw"):
        return o["withdraw"]
    manual = set(o.get("swap", {}))
    v4_subs = []
    for ing in list(r.ingredients):
        if ing.ndb in GENERIC_SWAPS and ing.ndb not in manual:
            swapped_from = ing.ndb
            make, steps, titles, why = GENERIC_SWAPS[ing.ndb]
            if why.startswith("v4:"):
                v4_subs += steps
            new_ndb, grams, text = make(ing.grams)
            old = ing.text
            ing.ndb, ing.grams, ing.text, ing.label = new_ndb, float(grams), text, ""
            if why.startswith("v4:"):
                r.changes.append(f"User rules v4 (20:44Z): “{old}” → “{text}” (USDA `{new_ndb}`); {why[3:]} is not allowed "
                                 f"(many-part produce, or a dried or frozen form of it). Fat recomputed.")
            else:
                r.changes.append(f"User rules v2: “{old}” → “{text}” (USDA `{new_ndb}`); {why} is not easy to scrub clean. "
                                 f"Fat recomputed.")
            herb = _HERB_NAME.get(ing.ndb)
            extra = ([(rf"\bchopped (?:fresh )?{herb}\b", f"dried {herb}")] if herb else []) + _CLEANUP
            if why.startswith("v4:"):   # don't let the regexes rewrite the new text's own "(replaces …)" note
                r.steps = [_sub_all(steps + extra, s.replace(old, "\x00")).replace("\x00", text) for s in r.steps]
            else:
                r.steps = [_sub_all(steps + extra, s.replace(old, text)) for s in r.steps]
            t0 = r.title
            r.title = _sub_all(titles, r.title)
            if why.startswith("v4:") and r.title != t0 and not o.get("new_slug"):
                s0 = r.slug
                for a, b in V4_SLUG.get(swapped_from, []):
                    r.slug = r.slug.replace(a, b)
                if r.slug != s0:
                    r.changes.append(f"User rules v4: page renamed from `{s0}`.")
            r.flavor = _sub_all(steps + titles, r.flavor or "")
            r.summary = _sub_all(steps + titles, r.summary or "")
    for old, new in o.get("swap", {}).items():
        hit = [i for i in r.ingredients if i.ndb == old]
        if not hit:
            raise ValueError(f"{r.slug}: v2 swap {old} not found")
        new_ndb, new_text, grams = new
        for i in hit:
            r.changes.append(f"User rules v2: “{i.text}” → “{new_text}” (USDA `{new_ndb}`).")
            i.ndb, i.text, i.grams, i.label = new_ndb, new_text, float(grams), ""
    for ndb in o.get("remove", []):
        gone = [i.text for i in r.ingredients if i.ndb == ndb]
        if not gone:
            raise ValueError(f"{r.slug}: v2 remove {ndb} not found")
        r.ingredients = [i for i in r.ingredients if i.ndb != ndb]
        r.changes.append(f"User rules v2: removed {', '.join(gone)}.")
    for txt, ndb, g in o.get("add_ingredients", []):
        r.ingredients.append(I(txt, ndb, float(g)))
        r.changes.append(f"User rules v2: added “{txt}” (USDA `{ndb}`).")
    for old, new in o.get("text", []):
        hit = [i for i in r.ingredients if old in i.text]
        if not hit:
            raise ValueError(f"{r.slug}: v2 ingredient text {old!r} not found")
        for i in hit:
            i.text = i.text.replace(old, new)
    for old, new in o.get("step_edits", []):
        idx = [k for k, st in enumerate(r.steps) if old in st]
        if not idx and v4_subs:
            # v4: the generic swap already rewrote the step text; rewrite the edit the same way
            old, new = _sub_all(v4_subs, old), _sub_all(v4_subs, new)
            idx = [k for k, st in enumerate(r.steps) if old in st]
        if not idx:
            raise ValueError(f"{r.slug}: v2 step edit {old!r} not found")
        for k in idx:
            r.steps[k] = r.steps[k].replace(old, new)
    if o.get("replace_steps") is not None:
        r.steps = list(o["replace_steps"])
    for k in sorted(o.get("drop_steps", []), reverse=True):
        del r.steps[k]
    r.steps += o.get("add_steps", [])
    if o.get("flavor") is not None:
        r.flavor = o["flavor"]
    if o.get("serving_desc"):
        r.serving_desc = o["serving_desc"]
    if o.get("title"):
        r.changes.append(f"User rules v2: retitled from “{r.title}”.")
        r.title = o["title"]
    if o.get("new_slug"):
        r.changes.append(f"User rules v2: page renamed from `{r.slug}`.")
        r.slug = o["new_slug"]
    if isinstance(r.notes, str):
        r.notes = [r.notes]
    if o.get("replace_notes") is not None:
        r.notes = []
    r.notes = list(r.notes) + list(o.get("replace_notes") or []) + o.get("notes", [])
    left = [i.text for i in r.ingredients if rule(i.ndb)[0] == "NO"]
    if left:
        raise ValueError(f"{r.slug}: still contains a not-allowed item {left}")
    return None


# ---------------------------------------------------------------------------
# Double-check items (allowed, but flagged for the user)
# ---------------------------------------------------------------------------
CHOL_GROUPS = {"05": "poultry", "07": "processed meat", "10": "pork", "13": "beef", "15": "fish / shellfish",
               "17": "lamb, veal or game"}
_SAT_PAT = re.compile(r"\bbutter\b|\blard\b|\bcream\b|cheese|coconut|palm|egg, whole|egg, yolk|whole egg", re.I)
_SAT_SKIP = ("fat free", "nonfat", "fat-free", "cream of tartar", "cream of rice", "cream of wheat", "fruit butter",
             "cream style", "cream-style")   # C53: cream-style corn is corn, not dairy


def check_items(r, usda):
    """[(ingredient text, reason)] for the user's double-check list."""
    out = []
    for i in r.ingredients:
        rl, why = rule(i.ndb)
        if rl == "CHECK":
            out.append((i.text, why))
            continue
        desc = usda[i.ndb]["desc"]
        # v3: the user approved fish, cooked meat and low-fat chicken/turkey deli meat (18:14Z), so the old
        # cholesterol 🟡 for these groups is retired. Cholesterol is still shown in every page headline.
        if i.ndb[:2] in CHOL_GROUPS:
            continue
        if _SAT_PAT.search(desc) and not any(k in desc.lower() for k in _SAT_SKIP):
            out.append((i.text, "saturated fat / cholesterol source (USDA: " + desc + ")"))
    for c in getattr(r, "v2_checks", []):
        out.append(("(recipe)", c))
    return out


BANNER = ("> 🍽️ **Food rules ({upd}).** Limits: **≤ 3 g fat per meal** and **≤ 1 g fat per snack, dessert, side, "
          "sauce or drink**. Produce must be easy to scrub clean, or canned. Canned fruit and vegetables and pasteurized juice "
          "are generally OK, but **canned peas, canned green beans and canned cherries are 🟡, pending your confirmation** after 20:44Z. **Approved by the user (18:14Z, 20:44Z):** fat-free cottage cheese, cream cheese and yogurt, honey, fish, jarred salsa, tuna canned in water, cooked meat, commercially packaged herbs and spices (even added after cooking), local tap water, sealed pasteurized cultured fat-free sour cream, sealed nonfat mozzarella made with pasteurized milk, paper-filtered coffee (including decaf) in the listed amounts, sealed commercial hard fat-free ice cream, and watermelon (honeydew is included by E as the same kind of few-part, easily cleaned fruit). **Not allowed:** seafood other than fish, nuts, sauerkraut, whole eggs (use egg whites or egg substitute), deli meat other than low-fat chicken or turkey, and fresh or frozen many-part produce such as cabbage, celery, scallions, leeks, grapes, asparagus, green beans, peas and okra. E has also removed raisins and dried cranberries for now (an interim choice, not your ban). All other ingredients are assumed OK. Items E thinks may still be disallowed are marked 🟡 and "
          "collected in [`audit/USER_DOUBLE_CHECK.md`]({rel}audit/USER_DOUBLE_CHECK.md) for the user to confirm. "
          "Fat values are USDA SR28 estimates, not lab assays. This is not medical advice; the person's care team has the "
          "final say.").replace("{upd}", UPDATE)

LEFTOVERS = ("**Leftovers:** refrigerate within 2 hours (1 hour above 90 °F); eat within 2 days; reheat once until steaming, "
             "to 165 °F, with soups and sauces brought to a boil. Single servings are best eaten right away; frozen treats stay frozen.")


DRY_SNACK_NDBS = {"19806", "19034", "19047", "08020", "19816", "18217", "08038", "08148",
                  "09298", "09291", "09032", "09079"}
_DRY_EXTRAS = {"19335", "19334", "19336", "19340", "14411", "14429"}   # sugars, misting water: don't make a dry snack perishable
LEFTOVERS_DRY = ("**Storage:** eat it promptly. Keep the dry ingredients sealed and dry, and follow the care team's rules for "
                 "packaged snacks. No shelf-life claim is made.")


def leftovers(r):
    """D42: cooked-food reheating rules don't fit dry snacks."""
    o = overlay().get(r.slug, {})
    if o.get("leftovers"):
        return o["leftovers"]
    wet = [i for i in r.ingredients if i.ndb not in DRY_SNACK_NDBS and i.ndb not in _DRY_EXTRAS and i.grams >= 5
           and i.ndb[:2] != "02"]
    if any(i.ndb in DRY_SNACK_NDBS for i in r.ingredients) and not wet:
        return LEFTOVERS_DRY
    if not any(_HEAT.search(st) for st in r.steps):
        return LEFTOVERS_COLD
    return LEFTOVERS


# D53: no-cook dishes (assembled cold) shouldn't be told to "reheat to 165 °F".
_HEAT = re.compile(r"\b(simmer|boil|bake|baked|cook|roast|microwave|heat|heated|toast|toasted|warm|warmed|saut[eé]|poach|"
                   r"grill|broil|steam|brew|scald|scramble|fry)", re.I)
LEFTOVERS_COLD = ("**No-cook dish:** assemble it right before eating and eat it right away. Don't leave it out more than "
                  "2 hours (1 hour above 90 °F). Refrigerate any leftovers at once and eat them within 1 day; frozen treats stay "
                  "frozen.")
