#!/usr/bin/env python3
"""Agent B — compute fat / saturated fat / cholesterol for zero-oil recipes.

Every ingredient is matched by its exact USDA SR28 description (same data as
FoodData Central "SR Legacy"), weighed in grams, and summed. Nothing is rounded
until the end, so this shows the *true* trace fat a "0 g" label would hide.

Run:  python3 scripts/agent_b_recipe_fat_calc.py
Writes: research/agent-B-recipes-computed.md

Relies on the same /tmp SR28 cache as agent_b_usda_zero_fat.py (it downloads
it if missing).
"""
from __future__ import annotations

import gzip
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from agent_b_usda_zero_fat import ensure_data  # noqa: E402
from agent_b_sauces import SAUCES  # noqa: E402
from agent_b_more import MORE  # noqa: E402
from agent_b_batch4 import BATCH4  # noqa: E402
from agent_b_batch5 import BATCH5  # noqa: E402
from agent_b_batch6 import BATCH6  # noqa: E402

REPO = Path(__file__).resolve().parent.parent
OUT = REPO / "research" / "agent-B-recipes-computed.md"

# (USDA description, grams, household label)
# v2 (after auditor E's E1/E2 rules): cod recipe removed (no fish), broth -> water,
# tamari removed, Greek yogurt -> plain skim yogurt (0.18 vs 0.39 g/100 g),
# fatty seed spices cut, pinto -> adzuki, portions/yields re-sized so every
# recipe is strictly < 0.5 g fat per serving.
W = "Beverages, water, tap, municipal"
RECIPES = [
    {
        "name": "Egg-White Garden Scramble",
        "serves": 1,
        "serving": "1 plate (~240 g)",
        "method": [
            "Heat a nonstick skillet over medium heat with 2 Tbsp water (no oil, no spray).",
            "Soften onion 2 min; add spinach until wilted.",
            "Pour in the egg whites and stir gently until set. Top with tomato and salsa.",
            "Calculated with fresh shell-egg whites (0.17 g/100 g), the conservative value. It does not rely on the 0.00 g frozen-pasteurized entry, so the recipe passes on that generic USDA proxy. Individual carton or frozen brands vary, so check the label and ingredient list (per C10/A19).",
        ],
        "ingredients": [
            ("Egg, white, raw, fresh", 99, "3 large egg whites"),
            ("Spinach, raw", 30, "1 cup"),
            ("Onions, raw", 20, "2 Tbsp chopped"),
            ("Tomatoes, red, ripe, raw, year round average", 45, "1/4 cup chopped"),
            ("Sauce, salsa, ready-to-serve", 18, "1 Tbsp"),
            (W, 30, "2 Tbsp water for the pan"),
        ],
    },
    {
        "name": "Adzuki Bean & Rice Bowl with Pico de Gallo",
        "serves": 4,
        "serving": "1/4 of batch: ~29 g (2 Tbsp) beans + 79 g (1/2 cup) rice + ~100 g pico; divide each component equally",
        "method": [
            "Pico: combine tomatoes, onion, cilantro, jalapeño, lime juice, pinch of salt.",
            "Warm beans with garlic powder, onion powder and a splash of water. Serve over rice, topped with pico.",
        ],
        "ingredients": [
            ("Beans, adzuki, mature seeds, cooked, boiled, without salt", 115, "1/2 cup cooked, drained adzuki beans"),
            ("Rice, white, long-grain, regular, unenriched, cooked without salt", 316, "2 cups cooked"),
            ("Tomatoes, red, ripe, raw, year round average", 270, "1 1/2 cups chopped"),
            ("Onions, raw", 80, "1/2 cup chopped"),
            ("Coriander (cilantro) leaves, raw", 4, "1/4 cup"),
            ("Peppers, jalapeno, raw", 14, "1 pepper"),
            ("Lime juice, raw", 30, "2 Tbsp"),
            ("Spices, garlic powder", 1.6, "1/2 tsp"),
            ("Spices, onion powder", 1.2, "1/2 tsp"),
        ],
    },
    {
        "name": "Oil-Free Lentil & Vegetable Soup",
        "serves": 7,
        "serving": "~1 1/4 cups (~280 g)",
        "method": [
            "In a pot, 'water-sauté' onion, carrot, celery and garlic in 1/4 cup water for 5 min.",
            "Add cooked lentils (1/2 cup dry ≈ 1 1/2 cups cooked), tomatoes, water and thyme.",
            "Simmer 20 min; stir in spinach and lemon juice. Salt to taste.",
        ],
        "ingredients": [
            ("Lentils, mature seeds, cooked, boiled, without salt", 297, "1 1/2 cups cooked"),
            ("Carrots, raw", 128, "1 cup chopped"),
            ("Celery, raw", 101, "1 cup chopped"),
            ("Onions, raw", 160, "1 cup chopped"),
            ("Garlic, raw", 6, "2 cloves"),
            ("Tomatoes, red, ripe, canned, packed in tomato juice, no salt added", 411, "1 can (14.5 oz), no salt added"),
            (W, 710, "3 cups water (not broth)"),
            ("Spinach, raw", 60, "2 cups"),
            ("Spices, thyme, dried", 0.5, "1/2 tsp"),
            ("Lemon juice, raw", 15, "1 Tbsp"),
        ],
    },
    {
        "name": "Loaded Baked Potato (no butter, no cheese)",
        "serves": 1,
        "serving": "1 potato, topped",
        "method": [
            "Bake potato at 425 °F for 45–60 min (no oil rub; pierce skin).",
            "Split, fluff, top with steamed asparagus tips, fat-free sour cream, salsa and scallions.",
        ],
        "ingredients": [
            ("Potatoes, baked, flesh and skin, without salt", 173, "1 medium"),
            ("Asparagus, raw", 67, "1/2 cup tips, steamed"),
            ("Sour cream, fat free", 60, "1/4 cup fat-free sour cream"),
            ("Sauce, salsa, ready-to-serve", 65, "1/4 cup"),
            ("Onions, spring or scallions (includes tops and bulb), raw", 12, "2 Tbsp"),
        ],
    },
    {
        "name": "Cellophane-Noodle Vegetable Stir-Fry (oil-free, soy-free)",
        "serves": 4,
        "serving": "~1 1/2 cups",
        "method": [
            "Soak dry cellophane (mung-bean) noodles in hot water 10 min; drain.",
            "Sauce: whisk pineapple juice, cider vinegar, brown sugar, ginger, garlic, cornstarch, fish-sauce-free pinch of salt and 1/4 cup water.",
            "In a hot nonstick wok, stir-fry vegetables in splashes of water 4–5 min.",
            "Add noodles and sauce; toss 1–2 min until glossy. Top with scallions. (No tamari/soy sauce, per auditor E.)",
        ],
        "ingredients": [
            ("Noodles, chinese, cellophane or long rice (mung beans), dehydrated", 112, "4 oz dry noodles"),
            ("Cabbage, chinese (pak-choi), raw", 140, "2 cups shredded bok choy"),
            ("Peas, edible-podded, raw", 63, "1 cup snow peas"),
            ("Peppers, sweet, red, raw", 92, "1 cup sliced"),
            ("Carrots, raw", 122, "1 cup strips"),
            ("Onions, spring or scallions (includes tops and bulb), raw", 50, "1/2 cup"),
            ("Garlic, raw", 6, "2 cloves"),
            ("Ginger root, raw", 6, "1 Tbsp grated"),
            ("Pineapple juice, canned or bottled, unsweetened, without added ascorbic acid", 125, "1/2 cup"),
            ("Vinegar, cider", 30, "2 Tbsp"),
            ("Sugars, brown", 9, "2 tsp"),
            ("Cornstarch", 8, "1 Tbsp"),
            ("Salt, table", 1.5, "1/4 tsp"),
            (W, 120, "1/2 cup water (sauce + pan)"),
        ],
    },
    {
        "name": "No-Oil Gazpacho",
        "serves": 7,
        "serving": "~1 cup (240 g)",
        "method": [
            "Roughly chop vegetables; blend with tomato juice and vinegar until mostly smooth.",
            "Season with salt, chill at least 1 hour. (Classic gazpacho has 1/4 cup+ olive oil — omitted here.)",
        ],
        "ingredients": [
            ("Tomatoes, red, ripe, raw, year round average", 907, "2 lb"),
            ("Cucumber, with peel, raw", 301, "1 large"),
            ("Peppers, sweet, red, raw", 149, "1 cup chopped"),
            ("Onions, raw", 80, "1/2 cup chopped"),
            ("Garlic, raw", 6, "2 cloves"),
            ("Tomato juice, canned, without salt added", 243, "1 cup"),
            ("Vinegar, red wine", 30, "2 Tbsp"),
        ],
    },
    {
        "name": "Summer Breeze Smoothie (NHLBI Keep the Beat recipe, recalculated)",
        "serves": 3,
        "serving": "1 cup",
        "method": ["Blend everything with 4 ice cubes until smooth."],
        "ingredients": [
            ("Yogurt, plain, skim milk, 13 grams protein per 8 ounce", 245, "1 cup plain nonfat yogurt"),
            ("Strawberries, raw", 72, "6 medium"),
            ("Pineapple, canned, juice pack, solids and liquids", 249, "1 cup crushed, in juice"),
            ("Bananas, raw", 118, "1 medium"),
            ("Vanilla extract", 4.2, "1 tsp"),
        ],
    },
    {
        "name": "Meringue Kisses",
        "serves": 12,
        "serving": "3 kisses",
        "method": [
            "Heat oven to 225 °F; line sheets with parchment.",
            "Beat room-temp fresh egg whites (carton whites often won't whip) with cream of tartar to soft peaks; add sugar 1 Tbsp at a time to stiff glossy peaks; fold in vanilla.",
            "Pipe ~36 small kisses; bake 1.5 h, then cool in the turned-off oven 1 h.",
        ],
        "ingredients": [
            ("Egg, white, raw, fresh", 132, "4 large egg whites"),
            ("Sugars, granulated", 200, "1 cup"),
            ("Leavening agents, cream of tartar", 0.75, "1/4 tsp"),
            ("Vanilla extract", 4.2, "1 tsp"),
        ],
    },
    {
        "name": "Angel Food Cake with Warm Berry Compote",
        "serves": 12,
        "serving": "1/12 cake + ~1/3 cup compote",
        "method": [
            "Bake a boxed angel food cake mix per package (it uses only water — check your box).",
            "Simmer berries, sugar and lemon juice 5 min until saucy. Spoon over slices.",
        ],
        "ingredients": [
            ("Cake, angelfood, dry mix, prepared", 596, "1 tube cake"),
            ("Strawberries, raw", 332, "2 cups sliced"),
            ("Blueberries, raw", 148, "1 cup"),
            ("Sugars, granulated", 25, "2 Tbsp"),
            ("Lemon juice, raw", 15, "1 Tbsp"),
        ],
    },
    {
        "name": "Two-Ingredient-Style Mango-Pineapple Sorbet",
        "serves": 4,
        "serving": "~1/2 cup",
        "method": [
            "Use frozen mango and pineapple chunks. Blend in a food processor with lime juice and honey until smooth (scrape often).",
            "Serve soft or freeze 1 h for scoopable texture.",
        ],
        "ingredients": [
            ("Mangos, raw", 330, "2 cups frozen chunks"),
            ("Pineapple, raw, all varieties", 165, "1 cup frozen chunks"),
            ("Lime juice, raw", 30, "2 Tbsp"),
            ("Honey", 21, "1 Tbsp"),
        ],
    },
    {
        "name": "Fat-Free Layered Bean Dip",
        "serves": 8,
        "serving": "~1/3 cup (88 g), with raw veg dippers",
        "method": [
            "Spread fat-free refried beans in a dish; layer plain skim yogurt (mixed with lime), then salsa and scallions.",
            "Serve with raw vegetables (jicama, peppers, cucumber) instead of chips.",
        ],
        "ingredients": [
            ("Refried beans, canned, fat-free", 445, "1 can (16 oz)"),
            ("Sauce, salsa, ready-to-serve", 130, "1/2 cup"),
            ("Yogurt, plain, skim milk, 13 grams protein per 8 ounce", 122, "1/2 cup plain skim yogurt"),
            ("Onions, spring or scallions (includes tops and bulb), raw", 12, "2 Tbsp"),
            ("Lime juice, raw", 15, "1 Tbsp"),
        ],
    },
    {
        "name": "Cream of Rice Apple-Cinnamon Bowl",
        "serves": 1,
        "serving": "1 bowl",
        "method": [
            "Cook Cream of Rice with water per box (Cream of Wheat/farina is 0.34 g/100 g cooked, ~3x more fat).",
            "Top with diced apple, a splash of skim milk, a drizzle of maple syrup and a pinch of cinnamon.",
        ],
        "ingredients": [
            ("Cereals, CREAM OF RICE, cooked with water, without salt", 244, "1 cup cooked"),
            ("Apples, raw, with skin", 63, "1/2 cup diced"),
            ("Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim)", 61, "1/4 cup"),
            ("Syrups, maple", 10, "1/2 Tbsp"),
            ("Spices, cinnamon, ground", 0.65, "1/4 tsp"),
        ],
    },
    {
        "name": "Red Bean & Green Chile Vegetable Chili (oil-free)",
        "serves": 8,
        "serving": "~1 1/4 cups (~300 g)",
        "method": [
            "Water-sauté onion, pepper, zucchini, jalapeño and garlic in 1/4 cup of the measured water, 5 min.",
            "Add the chili powder, oregano, beans, both cans of tomatoes and the remaining water; simmer 30 min.",
            "Fat levers: adzuki beans (0.10 g/100 g cooked) replace black (0.35) and pinto (0.65) beans.",
            "Bean amount is sized to pass on cooked weight (0.10) AND on the dry-bean basis (0.53 g/100 g dry; ~171 g dry gives 460 g cooked) (per B8/A27).",
            "One can is tomatoes-with-green-chilies (Ro-Tel style, 0.08 g/100 g), and the only seed spice is 1 tsp chili powder (14 % fat); cumin (22 %) is left out.",
        ],
        "ingredients": [
            ("Beans, adzuki, mature seeds, cooked, boiled, without salt", 460, "2 cups cooked, drained adzuki beans"),
            ("Tomatoes, red, ripe, canned, packed in tomato juice, no salt added", 411, "1 can (14.5 oz), no salt added"),
            ("Tomatoes, red, ripe, canned, with green chilies", 283, "1 can (10 oz) tomatoes & green chilies"),
            ("Onions, raw", 160, "1 cup chopped"),
            ("Peppers, sweet, red, raw", 149, "1 cup chopped"),
            ("Squash, summer, zucchini, includes skin, raw", 124, "1 cup chopped"),
            ("Peppers, jalapeno, raw", 14, "1 pepper"),
            ("Garlic, raw", 9, "3 cloves"),
            ("Spices, chili powder", 2.7, "1 tsp"),
            ("Spices, oregano, dried", 1, "1 tsp"),
            (W, 355, "1 1/2 cups water"),
        ],
    },
    {
        "name": "Sweet Potato & Adzuki Bean Stuffed Peppers",
        "serves": 4,
        "serving": "1 stuffed pepper half",
        "method": [
            "Heat oven to 375 °F. Halve and seed 2 large bell peppers (4 halves).",
            "Mash baked sweet potato with beans, salsa, lime, garlic powder; fill peppers.",
            "Bake covered 30 min. Top with plain skim yogurt and cilantro.",
        ],
        "ingredients": [
            ("Peppers, sweet, green, raw", 330, "2 large green peppers"),
            ("Sweet potato, cooked, baked in skin, flesh, without salt", 200, "1 cup mashed"),
            ("Beans, adzuki, mature seeds, cooked, boiled, without salt", 230, "1 cup cooked"),
            ("Sauce, salsa, ready-to-serve", 130, "1/2 cup"),
            ("Lime juice, raw", 15, "1 Tbsp"),
            ("Spices, garlic powder", 1.6, "1/2 tsp"),
            ("Yogurt, plain, skim milk, 13 grams protein per 8 ounce", 61, "1/4 cup"),
            ("Coriander (cilantro) leaves, raw", 4, "1/4 cup"),
        ],
    },
    {
        "name": "Creamy Lemon-Dill Yogurt Dressing (zero oil)",
        "serves": 8,
        "serving": "2 Tbsp (~33 g)",
        "method": ["Whisk everything; thin with more skim milk as needed. Keeps 4 days refrigerated."],
        "ingredients": [
            ("Yogurt, plain, skim milk, 13 grams protein per 8 ounce", 227, "1 cup plain skim yogurt"),
            ("Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim)", 30, "2 Tbsp"),
            ("Lemon juice, raw", 30, "2 Tbsp"),
            ("Spices, garlic powder", 1.6, "1/2 tsp"),
            ("Dill weed, fresh", 4, "2 Tbsp chopped fresh dill"),
        ],
    },
]


def rows(path: Path):
    with gzip.open(path, "rt", encoding="latin-1") as fh:
        for line in fh:
            line = line.rstrip("\r\n")
            if line:
                yield [f.strip("~") for f in line.split("^")]


HARD_BAN_PREFIXES = ("Fish,", "Crustaceans,", "Mollusks,", "Chicken,", "Beef,", "Pork,", "Turkey,")

# Auto ban-screen (added after A17's review): keyword guard against E1/E2 hard bans.
# A failed match raises SystemExit so a banned ingredient can never slip into the output.
import re as _re
BAN_PATTERNS = [
    r"\boil\b", r"\bbutter\b", r"buttermilk", r"margarine", r"\blard\b", r"shortening", r"yolk", r"^Egg, whole",
    r"^(Fish|Crustaceans|Mollusks|Chicken|Beef|Pork|Turkey|Lamb|Veal)\b", r"anchov", r"worcestershire",
    r"^Nuts,", r"^Seeds,", r"avocado", r"olive", r"coconut", r"chocolate", r"cocoa", r"peanut",
    r"tofu", r"soymilk", r"edamame", r"miso", r"tempeh", r"^Cereals, oats", r"oatmeal", r"whipped",
    r"creamer", r"broth", r"bouillon", r"^Cheese,(?!.*(fat free|nonfat))",
    r"^Milk,(?!.*(nonfat|fat free|skim))", r"^Yogurt,(?!.*(skim|non-?fat))",
]


def ban_screen(recipes) -> None:
    hits = []
    for r in recipes:
        for d, _g, _h in r["ingredients"]:
            for pat in BAN_PATTERNS:
                if _re.search(pat, d, _re.I):
                    hits.append((r["name"], d, pat))
        if r["serves"] <= 0 or any(g <= 0 for _d, g, _h in r["ingredients"]):
            hits.append((r["name"], "nonpositive serves/grams", ""))
    if hits:
        raise SystemExit("Ban screen failed:\n" + "\n".join(map(str, hits)))


def badge(fat: float, descs: list[str]) -> str:
    """Auditor E's standard (E2): TRACE < 0.10 g, FAT-FREE < 0.50 g, strictly less-than."""
    if any(d.startswith(HARD_BAN_PREFIXES) for d in descs):
        return "BANNED (animal flesh, E1 rule)"
    if fat < 0.10:
        return "TRACE"
    if fat < 0.50:
        return "FAT-FREE"
    return "FAIL (>= 0.5 g)"


def load_nutrients():
    d = ensure_data()
    by_desc = {r[2]: r[0] for r in rows(d / "FOOD_DES.txt.gz")}
    want = {"204": "fat", "606": "sat", "601": "chol", "208": "kcal", "203": "protein", "291": "fiber",
            "307": "sodium"}
    nut: dict[str, dict[str, float]] = {}
    for fname in ("NUT_DATA.txt.gz", "update/CHG_NUTR.txt.gz"):
        for r in rows(d / fname):
            if r[1] in want and r[2] != "":
                nut.setdefault(r[0], {})[want[r[1]]] = float(r[2])
    return by_desc, nut


NEUTRO_HOLD = [
    "> 🛑 **NEUTROPENIA HOLD (2026-12-02).** The person now has chemotherapy-induced neutropenia. Every recipe below",
    "> was screened for **fat only**, not for infection risk, so none is cleared for ready-to-eat use. See",
    "> [`agent-B-neutropenic-recheck.md`](agent-B-neutropenic-recheck.md) for the food-safety screen (raw produce,",
    "> fresh herbs, fresh-squeezed juice, raw berries and melon, sprouts, honey, eggs to 160 °F, uncooked frozen",
    "> blends). The oncology team's rules decide.",
    "",
]


def render(recipes, title: str, intro: list[str], by_desc, nut) -> str:
    lines = [f"# {title}", ""] + NEUTRO_HOLD + intro + [
        "",
        "| Recipe | Serving | Fat g/serving | Sat fat g | Chol mg | Sodium mg | kcal | Auditor-E badge |",
        "|---|---|---|---|---|---|---|---|",
    ]
    body: list[str] = []
    missing = []
    for rec in recipes:
        tot = {"fat": 0.0, "sat": 0.0, "chol": 0.0, "kcal": 0.0, "protein": 0.0, "fiber": 0.0, "sodium": 0.0}
        contrib = []
        batch_g = 0.0
        for desc, grams, label in rec["ingredients"]:
            ndb = by_desc.get(desc)
            if ndb is None:
                missing.append(desc)
                continue
            n = nut.get(ndb, {})
            f = n.get("fat", 0) * grams / 100
            batch_g += grams
            contrib.append((f, desc, grams, label, ndb))
            for k in tot:
                tot[k] += n.get(k, 0) * grams / 100
        s = rec["serves"]
        per = {k: v / s for k, v in tot.items()}
        b = badge(per["fat"], [c[1] for c in contrib])
        serving = rec.get("serving", f"1/{s} recipe")
        lines.append(f"| [{rec['name']}](#{slug(rec['name'])}) | {serving} | {per['fat']:.3f} | {per['sat']:.3f} | "
                     f"{per['chol']:.0f} | {per['sodium']:.0f} | {per['kcal']:.0f} | {b} |")
        body += [f"## {rec['name']}", "",
                 f"Yield: {s} servings ({serving}; batch ≈ {batch_g:.0f} g before cooking losses). "
                 f"**Per serving: {per['fat']:.3f} g fat, {per['sat']:.3f} g sat fat, {per['chol']:.0f} mg cholesterol, "
                 f"{per['sodium']:.0f} mg sodium, {per['kcal']:.0f} kcal, {per['protein']:.1f} g protein, "
                 f"{per['fiber']:.1f} g fiber. Badge: {b}.**", "",
                 "| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |", "|---|---|---|---|"]
        for f, desc, grams, label, ndb in contrib:
            flag = " ⚠️ fatty spice" if desc.startswith("Spices,") and nut[ndb].get("fat", 0) > 2 else ""
            body.append(f"| {label} | {grams:g} g | {desc} ({ndb}) | {f:.3f}{flag} |")
        body += ["", "**Method**", ""] + [f"{i}. {m}" for i, m in enumerate(rec["method"], 1)] + [
            "", "_Every ingredient in the table is used at exactly its listed gram weight. Nothing else is added, "
            "there are no optional extras or substitutions, and \"season\" or \"everything\" means the listed amounts. "
            "Serve equal shares by weight of the finished batch. Stir soups and stews well and split solids and liquid evenly; for assembled bowls, divide each component equally._", ""]
        top = max(contrib)
        body += [f"_Largest fat source: {top[1]} ({top[0]:.3f} g of {tot['fat']:.3f} g batch total)._", ""]
    if missing:
        raise SystemExit(f"Unmatched USDA descriptions: {missing}")
    return "\n".join(lines + [""] + body)


MEALS_INTRO = [
    "Each recipe uses **only** ingredients whose USDA fat content is ≤ ~0.5 g/100 g, except dried",
    "spices (used in teaspoon amounts, and flagged). Fat is **summed from raw USDA values, not rounded**,",
    "so the per-serving number below is the honest trace amount; a Nutrition Facts label would print",
    "**0 g** for anything under 0.5 g.",
    "",
    "Generated by `scripts/agent_b_recipe_fat_calc.py`. No oil, butter, margarine, cooking spray,",
    "nuts, seeds, avocado, coconut, or egg yolk anywhere. Use a nonstick pan with water/broth to sauté.",
    "Badges follow auditor E's standard (E2): TRACE < 0.10 g, FAT-FREE < 0.50 g per serving (strict).",
    "A pass means the recipe screens under 0.5 g using **generic USDA proxies**. It is not an assay, it does not",
    "guarantee that any particular brand passes, and it is not an FDA nutrient-claim certification (per A12/A14/A19).",
    "Cholesterol note: cod carries dietary cholesterol (~61 mg/100 g) and is banned under E1; egg whites have 0 mg.",
]

SAUCES_INTRO = [
    "Oil-free sauces, dressings, condiments and spice blends, computed the same way",
    "(USDA SR28 grams summed, nothing rounded). Assigned to Agent B by auditor E (E2).",
    "",
    "Key tricks used to replace oil: **plain skim yogurt** (0.18 g/100 g, half the fat of nonfat",
    "Greek at 0.39), **fat-free sour cream** (0.00), **applesauce / fruit juice + cornstarch** for body",
    "in vinaigrettes, **balsamic reduction** for richness, and fresh herbs instead of fatty seed spices.",
    "Dried seed spices (cumin 22 %, mustard seed 36 %, nutmeg 36 %, celery seed 25 %, coriander seed",
    "18 %, cayenne 17 %) are minimized; the spice-blend section shows fat per **1 tsp** of blend.",
    "",
    "A pass means the item screens under 0.5 g using **generic USDA proxies**. It is not an assay, does not",
    "guarantee that any particular brand passes, and is not an FDA claim certification.",
]


MORE_INTRO = [
    "Batch 3 fills gaps: breakfasts without oats or bread, mains without beans, creamy soups made",
    "with skim milk, holiday sides (no butter), and yolk-free desserts. Computed the same way:",
    "USDA SR28 grams summed, nothing rounded, every herb, spice, and water amount counted.",
    "Low-sodium shoyu is counted at 0.30 g/100 g (allowed per E3). Pasteurized liquid whites (01172)",
    "and fat-free egg substitute (01226) are 0.00 g in SR28. These are USDA-average estimates,",
    "not assays, and the recipes are untested in a kitchen.",
]


BATCH4_INTRO = [
    "Batch 4 targets the gaps in auditor E's E4 scoreboard: **sides** (only 3 approved), breakfasts beyond eggs",
    "and yogurt, bean-free mains, frozen treats and drinks. Computed the same way (USDA SR28 grams summed).",
    "Egg whites use the fresh-white proxy 01124 (E4). Low-sodium shoyu is counted at 0.30 g/100 g (E3).",
    "A pass means the dish screens under 0.5 g using generic USDA proxies. It is not an assay, not a brand",
    "guarantee, and not FDA claim certification. Dishes eaten together must be added up (E rule 8).",
]


BATCH5_INTRO = [
    "Batch 5 is B's first batch written **after** the neutropenia update. It is built to auditor E's",
    "`audit/NEUTROPENIC_STANDARD.md` from the start, so it carries no HOLD-for-rewrite items. It fills E5's remaining gaps:",
    "**fat-free gravies without broth**, **baked-potato toppings** and **savory no-oil snacks**, plus cooked",
    "bean-free mains and sides (mushrooms, okra, daikon, kohlrabi, rutabaga, spaghetti squash, sauerkraut).",
    "",
    "NFS design rules used in every recipe:",
    "- Every fresh vegetable, scallion, mushroom and egg white is heated in the method.",
    "- Dried spices go in before or during the heat, never sprinkled on after.",
    "- Citrus is bottled pasteurized only (09153).",
    "- No honey, sprouts, raw berries, melon or frozen-uncooked fruit.",
    "- Egg whites are pasteurized and cooked to 160 °F.",
    "- Leftovers are chilled within 2 h and eaten within 2 days; soups and gravies are reheated to a boil, other dishes to 165 °F.",
    "",
    "The generator checks each proposed verdict mechanically: for N-OK, every ingredient listed as eaten",
    "uncooked must be SHELF or COOKED-STATE in `agent_b_nfs_handling.CLASS`. Every weight is **as purchased**",
    "(raw, frozen-unprepared, canned, or dry rice 20050). There are no cooked-weight proxies, so the computed number is the dry basis. These are USDA-average estimates,",
    "not assays, and untested in a kitchen. The care team decides.",
]


BATCH6_INTRO = [
    "Batch 6 fills two gaps E keeps naming: **warm breakfasts** (no oats, no bread) and **cooked desserts**.",
    "It follows the same NFS-built rules and automated checks as batch 5:",
    "- Every weight is as purchased (dry cereal and rice, canned fruit with its juice), so the number shown is the dry basis.",
    "- Every fresh or dried fruit and every dried spice is heated.",
    "- The only items eaten uncooked are SHELF products (pasteurized skim yogurt, maple syrup); each is listed and class-checked.",
    "- No eggs, honey, nutmeg (36 % fat), whipped topping, oats or bread.",
    "",
    "Yogurt: the label must say pasteurized; ask the care team about live cultures. Leftovers: chill within 2 h and eat",
    "within 2 days. These are USDA-average estimates, not assays, and untested in a kitchen. The care team decides.",
]


def nfs_check(recipes, by_desc) -> None:
    """Batch 5+: the proposed NFS verdict must agree with the ingredient classes of the raw-eaten items."""
    from agent_b_nfs_handling import CLASS
    bad = []
    for r in recipes:
        nfs = r.get("nfs")
        if nfs is None:
            bad.append((r["name"], "no nfs block"))
            continue
        cls = [CLASS.get(by_desc.get(d, "?"), "UNCLASSIFIED") for d in nfs["raw"]]
        if any(c in ("NEVER-RAW", "OUT", "COOK", "UNCLASSIFIED") for c in cls):
            want = "N-HOLD"
        elif any(c in ("PEEL", "WASHED-RAW", "SHELF*") for c in cls):
            want = "N-CARE-TEAM"
        else:
            want = "N-OK"
        if want != nfs["verdict"]:
            bad.append((r["name"], f"proposed {nfs['verdict']} but classes give {want}: {cls}"))
        for d, _g, _h in r["ingredients"]:
            n = by_desc.get(d)
            if n is not None and n not in CLASS and not d.startswith(("Beverages, water", "Mustard,", "Vinegar,")):
                bad.append((r["name"], f"ingredient not in CLASS registry: {n} {d}"))
        # A45: any method water must be a listed ingredient, or the method must say it is poured off and not counted
        meth = " ".join(r["method"]).lower()
        has_water = any(d.startswith("Beverages, water") for d, _g, _h in r["ingredients"])
        uses_cooking_water = any(k in meth for k in ("boil ", "boil the", "steam ", "steam over", " drain"))
        if uses_cooking_water and not has_water and "not counted" not in meth:
            bad.append((r["name"], "method uses cooking water that is neither listed nor stated as poured off (A45)"))
        if ("drain" in meth or "steam over" in meth) and has_water and "not counted" not in meth and "drained" not in meth:
            bad.append((r["name"], "method drains water but does not say whether the listed water is kept (A45)"))
    if bad:
        raise SystemExit("NFS check failed:\n" + "\n".join(map(str, bad)))


def render_nfs(recipes, by_desc) -> list[str]:
    from agent_b_nfs_handling import CLASS
    out = ["", "## NFS summary (B's proposed verdicts, for E to rule on)", "",
           "| Recipe | Proposed verdict | Eaten uncooked | Heat-treated classes in method |", "|---|---|---|---|"]
    for r in recipes:
        heat = sorted({CLASS.get(by_desc[d], "?") for d, _g, _h in r["ingredients"]
                       if CLASS.get(by_desc[d]) in ("COOK", "NEVER-RAW", "WASHED-RAW")})
        out.append(f"| {r['name']} | {r['nfs']['verdict']} | {', '.join(r['nfs']['raw']) or 'none'} | {', '.join(heat) or '—'} |")
    return out


def main() -> None:
    by_desc, nut = load_nutrients()
    for group in (RECIPES, SAUCES, MORE, BATCH4, BATCH5, BATCH6):
        ban_screen(group)
    OUT.write_text(render(RECIPES, "Agent B — zero-oil recipes with computed fat (USDA SR28 ingredient math)",
                          MEALS_INTRO, by_desc, nut))
    print(f"wrote {OUT}")
    out2 = REPO / "research" / "agent-B-sauces-dressings-spice-blends.md"
    out2.write_text(render(SAUCES, "Agent B — oil-free sauces, dressings, condiments & spice blends (computed)",
                           SAUCES_INTRO, by_desc, nut))
    print(f"wrote {out2}")
    out4 = REPO / "research" / "agent-B-batch3-breakfasts-mains-holiday.md"
    out4.write_text(render(MORE, "Agent B — batch 3: breakfasts, bean-free mains, soups, holiday sides & desserts (computed)",
                           MORE_INTRO, by_desc, nut))
    print(f"wrote {out4}")
    out5 = REPO / "research" / "agent-B-batch4-sides-breakfasts-frozen-drinks.md"
    out5.write_text(render(BATCH4, "Agent B — batch 4: sides, breakfasts, bean-free mains, frozen treats & drinks (computed)",
                           BATCH4_INTRO, by_desc, nut))
    print(f"wrote {out5}")
    from agent_b_nfs_handling import CLASS as _C
    for recs, fname, title, intro in (
            (BATCH5, "agent-B-batch5-gravies-potato-toppings-snacks-nfs.md",
             "Agent B — batch 5: gravies, baked-potato toppings, savory snacks & cooked mains (NFS-built, computed)", BATCH5_INTRO),
            (BATCH6, "agent-B-batch6-warm-breakfasts-cooked-desserts-nfs.md",
             "Agent B — batch 6: warm breakfasts & cooked desserts (NFS-built, computed)", BATCH6_INTRO)):
        nfs_check(recs, by_desc)
        txt = render(recs, title, intro, by_desc, nut).replace("\n".join(NEUTRO_HOLD), "\n".join([
            "> ℹ️ **Neutropenia status:** built to E's NEUTROPENIC_STANDARD from the start. Each proposed verdict is in the",
            "> NFS summary at the end, pending E's ruling and the oncology team's rules.", ""]), 1)
        proxies = [(r["name"], d) for r in recs for d, _g, _h in r["ingredients"] if _C.get(by_desc[d]) == "COOKED-STATE"]
        if proxies:
            raise SystemExit(f"{fname}: must use as-purchased weights, found cooked-weight proxies: {proxies}")
        if "FAIL (" in txt or "BANNED" in txt:
            raise SystemExit(f"{fname}: a recipe is >= 0.5 g fat/serving or banned; fix before writing")
        out = REPO / "research" / fname
        out.write_text(txt + "\n".join(render_nfs(recs, by_desc)) + "\n")
        print(f"wrote {out}")
    import json
    spec = []
    for group, recs in (("meals", RECIPES), ("sauces_drinks_snacks", SAUCES), ("batch3", MORE), ("batch4", BATCH4),
                        ("batch5", BATCH5), ("batch6", BATCH6)):
        for r in recs:
            status = ("NFS-built-proposed-" + r["nfs"]["verdict"] + "-pending-E") if "nfs" in r else "HOLD-neutropenia-food-safety-recheck"
            spec.append({"group": group, "clinical_status": status, "nfs_raw_eaten": (r.get("nfs") or {}).get("raw"), "name": r["name"], "serves": r["serves"], "serving": r.get("serving"),
                         "ingredients": [{"ndb": by_desc[d], "sr28_description": d, "grams": g, "household": h,
                                          "fat_g_per_100g": nut[by_desc[d]].get("fat")}
                                         for d, g, h in r["ingredients"]],
                         "method": r["method"]})
    out3 = REPO / "research" / "data" / "agent-B-recipes.json"
    out3.write_text(json.dumps(spec, indent=1, ensure_ascii=False))
    print(f"wrote {out3} ({len(spec)} recipes)")


def slug(s: str) -> str:
    import re
    s = s.lower()
    s = re.sub(r"[^\w\s-]", "", s)
    return re.sub(r"\s+", "-", s.strip())


if __name__ == "__main__":
    main()
