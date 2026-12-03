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
}

BORDERLINE = {
    "09326": "watermelon: smooth rind that can be scrubbed, but melons are a classic risk food",
    "09184": "honeydew: smooth rind, but melons are a classic risk food",
    "11143": "celery: grooved stalks are harder to scrub",
    "11052": "fresh green beans: small, rinse rather than scrub",
    "11300": "snow peas: small, rinse rather than scrub",
    "11011": "asparagus: tips can trap grit",
    "09132": "grapes: smooth but small and in clusters",
    "09078": "fresh cranberries: firm and smooth, but they are berries",
    "11487": "frozen butternut cubes: frozen, so they can't be scrubbed (commercially blanched)",
    "11280": "frozen okra: frozen, can't be scrubbed",
    "11313": "frozen peas: frozen, can't be scrubbed",
    "09291": "prunes (dried fruit, can't be scrubbed)", "09298": "raisins (dried fruit)",
    "09032": "dried apricots (dried fruit)",
    "09152": "fresh-squeezed lemon juice: from a scrubbed lemon, but not pasteurized",
    "09160": "fresh-squeezed lime juice: not pasteurized", "09206": "fresh-squeezed orange juice: not pasteurized",
    # aligned with E's Standard v2 CHECK class (audit/data/user_rules_v2.csv @dcdf70b)
    "11109": "cabbage: remove outer leaves and rinse; a tight head is hard to scrub",
    "11112": "red cabbage: remove outer leaves and rinse",
    "11116": "bok choy (pak-choi): leafy stalks with soil at the base",
    "11291": "scallions: leafy tops are hard to scrub",
    "11246": "leeks: soil between layers; split and rinse",
    "11278": "okra: fuzzy skin; rinse and rub",
    "09236": "fresh peaches: fuzzy skin; scrub or peel",
    "09148": "kiwi: fuzzy skin; peel",
    "09070": "cherries: small fruit; rinse well",
    "09079": "dried cranberries: a commercially dried berry product",
}

NOT = {
    "09316": "strawberries", "09318": "frozen strawberries", "09050": "blueberries", "09054": "frozen blueberries",
    "09302": "raspberries", "09042": "blackberries", "09181": "cantaloupe (netted rind)",
    "11092": "frozen broccoli", "11090": "broccoli", "11135": "cauliflower",
    "11457": "spinach (fresh)", "11233": "kale", "11147": "Swiss chard", "11252": "iceberg lettuce",
    "11266": "crimini mushrooms (fresh)", "11260": "white mushrooms (fresh)", "11043": "raw sprouts",
    "11156": "chives", "11165": "cilantro", "02044": "fresh basil", "02045": "fresh dill", "11297": "fresh parsley",
    "02065": "fresh spearmint", "02049": "fresh thyme",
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
}

# Non-produce items that are allowed under "assume all other ingredients are OK", but that the user
# should double-check with the care team. NDB -> reason.
DOUBLE_CHECK = {
    "19296": "honey: raw or unpasteurized honey is often restricted with low white-cell counts; buy commercial pasteurized",
    "01118": "plain skim yogurt: live and active cultures; some care teams restrict them",
    "01256": "nonfat Greek yogurt: live cultures (same question)",
    "42304": "nonfat mozzarella: a fresh, soft-style cheese; must be pasteurized",
    "01186": "fat-free cream cheese: soft cheese; must be pasteurized",
    "01014": "nonfat cottage cheese: soft cheese; must be pasteurized",
    "01180": "fat-free sour cream: pasteurized cultured dairy",
    "15149": "shrimp: about 126 mg cholesterol per 100 g raw (high for very high cholesterol); cook to 145 °F, opaque",
    "15270": "shrimp: cholesterol (same note)",
    "15172": "scallops: shellfish; cook until opaque (145 °F)",
    "15136": "king crab: shellfish; buy cooked or cook to 145 °F",
    "01123": "whole egg: 372 mg cholesterol per 100 g (about 186 mg per large egg); cook to 160 °F",
    "06164": "jarred salsa: shelf-stable only, not refrigerated fresh salsa",
    "19867": "fat-free ice cream: must be a sealed commercial carton, not soft-serve; SR28 lists 0 g, but it is screened at 0.5 g/100 g for product variation",
    "10130": "Canadian bacon: processed (cured) pork; high sodium; heat until steaming (165 °F)",
    "01125": "egg yolk: about 4.5 g fat and 184 mg cholesterol per large yolk",
    "19165": "cocoa powder: 13.7 % fat, so it is portioned carefully; its fat is mostly stearic acid, but it counts in full",
}


def produce_class(ndb: str) -> str:
    if ndb in SCRUB:
        return "SCRUB"
    if ndb in BORDERLINE:
        return "BORDERLINE"
    if ndb in NOT:
        return "NOT"
    return "OTHER"  # canned/bottled/pasteurized produce, juices, and non-produce: allowed


# E's Standard v2 (V2-3) puts every meat, poultry and fish item on the double-check list automatically,
# because of the cholesterol and the food-safety temperatures. NDB food-group prefixes:
AUTO_CHECK_GROUPS = {
    "05": "poultry: cholesterol; cook to 165 °F",
    "07": "processed meat (deli or cured): sodium and processing; heat until steaming (165 °F)",
    "10": "pork: cholesterol; cook to 145 °F with a 3-minute rest (cured pork: heat to 165 °F)",
    "13": "beef: saturated fat and cholesterol; cook to 145 °F (ground beef 160 °F)",
    "15": "fish or shellfish: cholesterol; cook to 145 °F, opaque and flaky",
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
