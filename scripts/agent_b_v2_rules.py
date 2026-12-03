"""Agent B — the v2 rules from the #User UPDATE on 2026-12-03 (issue #1, 14:02:39Z).

User's words, summarized:
- Fat: at most 3 g per meal, and at most 1 g per snack, dessert, drink etc.
- Produce: any fruit or vegetable that is easy to scrub clean is allowed (apple, tomato, zucchini...).
  Fruit and vegetables that are NOT easy to scrub clean (blackberries, broccoli...) are not allowed.
  Canned vegetables and fruit, and pasteurized fruit juices, are OK.
- Assume all other ingredients are OK. If an ingredient seems especially likely to be disallowed,
  still use it, but put it on a list for the user to double-check.

How B applies this:
- PRODUCE maps fresh or frozen produce NDBs to one of three classes:
  - SCRUB: allowed.
  - BORDERLINE: allowed on our reading, but goes on the double-check list.
  - NOT: not allowed, cooked or not. Like C21, we don't assume cooking fixes hard-to-clean produce.
- Canned, bottled and pasteurized produce, juices and everything that isn't produce are allowed.
- DOUBLE_CHECK lists non-produce items that are allowed but should be confirmed by the user and
  their care team.
- SWAPS gives allowed substitutes for the NOT items, with a gram factor, so older recipes can be
  adapted.
"""
from __future__ import annotations

import re

MEAL_MAX_G = 3.00   # "at most 3 grams of fat per meal": inclusive
SNACK_MAX_G = 1.00  # "1 gram per snack/dessert/etc.": inclusive

SCRUB = {
    "09003": "apple", "09004": "apple (peeled)", "09040": "banana (peeled)", "09200": "orange (peeled)",
    "09156": "lemon peel (from a scrubbed lemon)", "09216": "orange peel (from a scrubbed orange)",
    "09176": "mango (smooth skin, peeled)", "09252": "pear", "11080": "beet", "11124": "carrot",
    "11205": "cucumber", "11206": "cucumber (peeled)", "11209": "eggplant", "11215": "garlic (peeled)",
    "11216": "ginger root (scrubbed/peeled)", "11241": "kohlrabi (peeled)", "11282": "onion (peeled)",
    "11298": "parsnip", "11333": "green bell pepper", "11821": "red bell pepper", "11979": "jalapeño",
    "11670": "green chili pepper", "11352": "potato", "11353": "russet potato", "11354": "white potato",
    "11355": "red potato", "11674": "baked potato", "11365": "boiled potato", "11356": "baked russet potato",
    "11430": "daikon radish", "11429": "radish", "11435": "rutabaga", "11477": "zucchini",
    "11482": "acorn squash", "11485": "butternut squash", "11493": "spaghetti squash", "11507": "sweet potato",
    "11508": "sweet potato (baked)", "11510": "sweet potato (boiled)", "11529": "tomato",
    "11527": "green tomato", "11603": "jicama (peeled)", "09266": "pineapple (rind cut off)",
    # Standard v4 (#User 2026-12-03T20:44:14Z): watermelon and honeydew are allowed (easily cleaned rind)
    "09326": "watermelon (rind scrubbed)", "09184": "honeydew (rind scrubbed)",
    "11564": "turnip (peeled)",
}

# Still borderline (pending the user / care team). The v4 many-part produce (cabbage, bok choy, celery, scallions,
# leeks, grapes, cherries, asparagus, okra, fresh or frozen green beans and peas, snow peas, raisins, dried
# cranberries) moved to NOT on 2026-12-03T20:44:14Z; watermelon and honeydew moved to SCRUB.
BORDERLINE = {
    "11487": "frozen butternut cubes: frozen, so they can't be scrubbed (commercially blanched)",
    "09291": "prunes (dried fruit, can't be scrubbed)",
    "09032": "dried apricots (dried fruit)",
    "09152": "fresh-squeezed lemon juice: from a scrubbed lemon, but not pasteurized",
    "09160": "fresh-squeezed lime juice: not pasteurized", "09206": "fresh-squeezed orange juice: not pasteurized",
    "09236": "fresh peaches: fuzzy skin; scrub or peel",
    "09148": "kiwi: fuzzy skin; peel",
    # E67/E68: canned forms of the newly excluded many-part produce, and dry split peas, are CHECK pending the user
    # (14:02Z said canned is OK; 20:44Z did not mention canned forms).
    "11311": "canned peas: canned form of many-part produce; pending your confirmation (20:44Z did not mention canned)",
    "11813": "canned no-salt peas: canned form of many-part produce; pending your confirmation",
    "11056": "canned green beans: canned form of many-part produce; pending your confirmation",
    "11729": "canned green beans (no salt): canned form of many-part produce; pending your confirmation",
    "09072": "canned sweet cherries: canned form of many-part produce; pending your confirmation",
    "16085": "dry split peas: dried peas; pending your confirmation",
}

NOT = {
    "09316": "strawberries", "09318": "frozen strawberries", "09050": "blueberries", "09054": "frozen blueberries",
    "09302": "raspberries", "09042": "blackberries", "09181": "cantaloupe (netted rind)",
    "11092": "frozen broccoli", "11090": "broccoli", "11135": "cauliflower",
    "11457": "spinach (fresh)", "11233": "kale", "11147": "Swiss chard", "11252": "iceberg lettuce",
    "11266": "crimini mushrooms (fresh)", "11260": "white mushrooms (fresh)", "11043": "raw sprouts",
    "11156": "chives", "11165": "cilantro", "02044": "fresh basil", "02045": "fresh dill", "11297": "fresh parsley",
    "02065": "fresh spearmint", "02049": "fresh thyme",
    # Standard v4 (#User 2026-12-03T20:44:14Z): many-part produce, fresh, frozen, cooked or dried; canned is exempt.
    # (Dried raisins/cranberries: E65 conservative interim reading, per D89, not an explicit user ban.)
    "11109": "cabbage", "11112": "red cabbage", "11116": "bok choy", "11143": "celery", "11291": "scallions",
    "11246": "leeks", "09132": "grapes", "09070": "cherries", "11011": "asparagus", "11278": "okra",
    "11280": "frozen okra", "11052": "fresh green beans", "11300": "snow peas", "11313": "frozen peas",
    "11312": "frozen peas (cooked)", "11304": "fresh green peas", "11098": "Brussels sprouts", "09078": "fresh cranberries",
    "09298": "raisins (interim)", "09079": "dried cranberries (interim)",
}

# NOT item -> (replacement SR28 description, gram factor, note)
SWAPS = {
    "02044": ("Spices, basil, dried", 1 / 3, "dried basil, 1/3 the weight"),
    "02045": ("Spices, dill weed, dried", 1 / 3, "dried dill, 1/3 the weight"),
    "11297": ("Spices, parsley, dried", 1 / 3, "dried parsley, 1/3 the weight"),
    "11165": ("Spices, coriander leaf, dried", 1 / 3, "dried cilantro, 1/3 the weight"),
    "02065": ("Spearmint, dried", 1 / 3, "dried mint, 1/3 the weight"),
    "02049": ("Spices, thyme, dried", 1 / 3, "dried thyme, 1/3 the weight"),
    "11156": ("Spices, onion powder", 1 / 4, "onion powder, 1/4 the weight"),
    "11266": ("Mushrooms, canned, drained solids", 1.0, "canned mushrooms"),
    "11260": ("Mushrooms, canned, drained solids", 1.0, "canned mushrooms"),
    "11457": ("Spinach, canned, regular pack, drained solids", 0.5, "canned spinach, half the weight"),
    "11092": ("Beans, snap, green, canned, regular pack, drained solids", 1.0, "canned green beans"),
    "11090": ("Beans, snap, green, canned, regular pack, drained solids", 1.0, "canned green beans"),
    "11135": ("Potatoes, white, flesh and skin, raw", 1.0, "potato"),
    "09316": ("Strawberries, canned, heavy syrup pack, solids and liquids", 1.0, "canned strawberries"),
    "09050": ("Blueberries, canned, light syrup, drained", 1.0, "canned blueberries"),
    "09302": ("Raspberries, canned, red, heavy syrup pack, solids and liquids", 1.0, "canned raspberries"),
    "09181": ("Peaches, canned, juice pack, solids and liquids", 1.0, "canned peaches"),
    "11043": ("Bamboo shoots, canned, drained solids", 1.0, "canned bamboo shoots"),
    "11252": ("Cucumber, with peel, raw", 1.0, "cucumber"),
    "09054": ("Blueberries, canned, light syrup, drained", 1.0, "canned blueberries"),
    "09318": ("Strawberries, canned, heavy syrup pack, solids and liquids", 1.0, "canned strawberries"),
    "09042": ("Raspberries, canned, red, heavy syrup pack, solids and liquids", 1.0, "canned raspberries"),
    "11233": ("Spinach, canned, regular pack, drained solids", 0.5, "canned spinach, half the weight"),
    "11147": ("Spinach, canned, regular pack, drained solids", 0.5, "canned spinach, half the weight"),
    # v4 swaps, following E65's table
    "11109": ("Turnips, raw", 1.0, "peeled turnip"), "11112": ("Peppers, sweet, red, raw", 1.0, "red bell pepper"),
    "11116": ("Squash, summer, zucchini, includes skin, raw", 1.0, "zucchini"),
    "11011": ("Squash, summer, zucchini, includes skin, raw", 1.0, "zucchini"),
    "11278": ("Squash, summer, zucchini, includes skin, raw", 1.0, "zucchini"),
    "11280": ("Squash, summer, zucchini, includes skin, raw", 1.0, "zucchini"),
    "11098": ("Squash, summer, zucchini, includes skin, raw", 1.0, "zucchini"),
    "11143": ("Peppers, sweet, green, raw", 1.0, "green bell pepper"),
    "11291": ("Onions, raw", 1.0, "onion"), "11246": ("Onions, raw", 1.0, "onion"),
    "11052": ("Beans, snap, green, canned, regular pack, drained solids", 1.0, "canned green beans"),
    "11300": ("Peppers, sweet, red, raw", 1.0, "red bell pepper strips"),
    "11313": ("Peas, green, canned, no salt added, drained solids", 1.0, "canned no-salt peas"),
    "11312": ("Peas, green, canned, no salt added, drained solids", 1.0, "canned no-salt peas"),
    "11304": ("Peas, green, canned, no salt added, drained solids", 1.0, "canned no-salt peas"),
    "09132": ("Pineapple, canned, juice pack, drained", 1.0, "canned pineapple"),
    "09070": ("Cherries, sweet, canned, juice pack, solids and liquids", 1.0, "canned sweet cherries"),
    "09078": ("Cranberry sauce, canned, sweetened", 1.0, "canned cranberry sauce"),
    "09298": ("Apricots, dried, sulfured, uncooked", 1.0, "chopped dried apricots"),
    "09079": ("Apricots, dried, sulfured, uncooked", 1.0, "chopped dried apricots"),
}

# Non-produce items that are allowed under "assume all other ingredients are OK", but that the user
# should double-check with the care team. NDB -> reason.
# Standard v3 (#User decisions, issue #1, 2026-12-03T18:14:54Z; E53/E54): fat-free cottage cheese, cream cheese and
# yogurt, honey, fish, jarred salsa, water-packed tuna and cooked meat are APPROVED, so they are no longer listed here.
# Standard v4 (#User 20:44:14Z) also approved packaged spices and herbs, local tap water, sealed pasteurized fat-free
# sour cream (01180), sealed pasteurized nonfat mozzarella (42304), paper-filtered coffee (14209) and sealed commercial
# hard fat-free ice cream (19867). Their 0.5 g/100 g fat sensitivity floors stay (that is fat screening, not permission).
DOUBLE_CHECK = {
    "19165": "cocoa powder: 13.7 % fat, so it is portioned carefully; its fat is mostly stearic acid, but it counts in full",
}

# Standard v3 NOT ALLOWED (user decisions 18:14:54Z): seafood other than fish, nuts (peanuts treated as nuts),
# sauerkraut, whole egg or yolk (egg whites or egg substitute only), and deli/cured meat other than low-fat chicken or
# turkey. The generator fails if a recipe contains one.
V3_NO = {
    "15149": "shrimp (seafood other than fish)", "15270": "shrimp (seafood other than fish)",
    "15141": "crab (seafood other than fish)", "15136": "king crab (seafood other than fish)",
    "15172": "scallops (seafood other than fish)", "12063": "almonds (nuts)", "16390": "peanuts (treated as nuts)",
    "11439": "sauerkraut", "01123": "whole egg (whites or substitute only)", "01125": "egg yolk",
    "07977": "ham (deli/cured pork)", "10130": "Canadian bacon (cured pork)",
}


# E66 rules_v2._V4_MANY (canned forms exempt)
V4_MANY = re.compile(r"^(cabbage|celery,|onions, spring|scallion|leeks|grapes,|cherries|asparagus|beans, snap|"
                     r"peas, edible-podded|peas, green(?!, split)|okra|brussels|raisins|currants|cranberries)", re.I)


def v3_no_reason(ndb: str, desc: str) -> str | None:
    """E54 rules_v2.v3_rule(), applied by description as well as by NDB."""
    if ndb in V3_NO:
        return V3_NO[ndb]
    d = desc.lower()
    if d.startswith(("crustaceans", "mollusks")):
        return "seafood other than fish"
    if ndb.startswith("12") or "peanut" in d:
        return "nuts or peanuts"
    if "sauerkraut" in d:
        return "sauerkraut"
    if d.startswith("egg") and "white" not in d and "substitute" not in d:
        return "egg other than whites or substitute"
    if ndb.startswith("07") and not (("chicken" in d or "turkey" in d) and "pork" not in d and "beef" not in d):
        return "deli or processed meat other than chicken or turkey"
    if ndb.startswith("10") and any(w in d for w in ("cured", "ham", "bacon", "sausage")):
        return "cured pork"
    if ndb[:2] in ("09", "11") and V4_MANY.search(d) and "canned" not in d:
        return "many-part produce (or a dried or frozen form of it), user decision 20:44Z"
    return None


def produce_class(ndb: str) -> str:
    if ndb in SCRUB:
        return "SCRUB"
    if ndb in BORDERLINE:
        return "BORDERLINE"
    if ndb in NOT:
        return "NOT"
    return "OTHER"  # canned/bottled/pasteurized produce, juices, and non-produce: allowed


# Standard v3: cooked meat and fish are user-approved, so only deli meat keeps an automatic note.
AUTO_CHECK_GROUPS = {
    "07": "deli turkey or chicken: low-fat only (no pork or beef deli meat); heat until steaming (165 °F)",
}


def double_check_note(ndb: str) -> str | None:
    if ndb in DOUBLE_CHECK:
        return DOUBLE_CHECK[ndb]
    if ndb in BORDERLINE:
        return BORDERLINE[ndb]
    if ndb[:2] in AUTO_CHECK_GROUPS:
        return AUTO_CHECK_GROUPS[ndb[:2]]
    return None


# E's V2-1a (E11, audit/tools/fat_audit.py @1c8d4a6): count each grain or legume on both USDA bases and keep
# the higher one.
# - A dry input is also counted at its cooked SR28 value times the yield.
# - A cooked input is also counted at its dry value divided by the yield.
LEGUME_YIELD = 2.4
DRY_TO_COOKED = {
    "20120": ("20121", 2.5), "20044": ("20045", 3.0), "08120": ("08121", 5.78), "20028": ("20029", 3.03),
    "16069": ("16070", LEGUME_YIELD), "16049": ("16050", LEGUME_YIELD), "16014": ("16015", LEGUME_YIELD),
    "16001": ("16002", LEGUME_YIELD), "16032": ("16033", LEGUME_YIELD), "16027": ("16028", LEGUME_YIELD),
    "16085": ("16086", LEGUME_YIELD),  # split peas (B27); the dry value is the higher one anyway
    # Barley (B29): SR28 gives no household yield; 2.86 is the energy ratio raw 352 / cooked 123 kcal per 100 g.
    "20005": ("20006", 2.86),
}
COOKED_TO_DRY = {
    "16002": ("16001", LEGUME_YIELD), "16070": ("16069", LEGUME_YIELD), "16050": ("16049", LEGUME_YIELD),
    "16015": ("16014", LEGUME_YIELD), "16033": ("16032", LEGUME_YIELD), "16028": ("16027", LEGUME_YIELD),
    "20029": ("20028", 3.03), "20115": ("20114", 2.0), "20134": ("20133", 2.4),
    # E35: canned low-sodium great northern beans (form unspecified in SR28) also counted at dry 16024 / 2.4 as a
    # sensitivity scenario, not a proven upper bound.
    "16326": ("16024", LEGUME_YIELD),
}

# Product-variation floors in the screen. E4/D44: a "fat free" label means < 0.5 g per serving, so fat-free ice
# cream (SR28 0.00) is also screened at 0.5 g per 100 g.
SENSITIVITY_FLOOR = {"19867": 0.5, "01180": 0.5, "42304": 0.5}  # ice cream, sour cream, mozzarella (E16)
