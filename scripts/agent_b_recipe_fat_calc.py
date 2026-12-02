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

REPO = Path(__file__).resolve().parent.parent
OUT = REPO / "research" / "agent-B-recipes-computed.md"

# (USDA description, grams, household label)
RECIPES = [
    {
        "name": "Egg-White Garden Scramble",
        "serves": 1,
        "method": [
            "Heat a nonstick skillet over medium heat with 2 Tbsp water or vegetable broth (no oil, no spray).",
            "Soften onion and mushrooms 3 min; add spinach until wilted.",
            "Pour in egg whites; stir gently until set. Top with tomato and salsa; season with pepper.",
        ],
        "ingredients": [
            ("Egg, white, raw, fresh", 132, "4 large egg whites (or 1/2 cup carton whites)"),
            ("Spinach, raw", 30, "1 cup"),
            ("Mushrooms, white, raw", 35, "1/2 cup sliced"),
            ("Onions, raw", 20, "2 Tbsp chopped"),
            ("Tomatoes, red, ripe, raw, year round average", 90, "1/2 cup chopped"),
            ("Sauce, salsa, ready-to-serve", 36, "2 Tbsp"),
            ("Spices, pepper, black", 0.2, "pinch"),
        ],
    },
    {
        "name": "Black Bean & Rice Bowl with Pico de Gallo",
        "serves": 4,
        "method": [
            "Pico: combine tomatoes, onion, cilantro, jalapeño, lime juice, pinch of salt.",
            "Warm beans with cumin and a splash of water. Serve over rice, topped with pico.",
        ],
        "ingredients": [
            ("Beans, black turtle, mature seeds, cooked, boiled, without salt", 370, "2 cups cooked (or 1 can, rinsed)"),
            ("Rice, white, long-grain, regular, unenriched, cooked without salt", 316, "2 cups cooked"),
            ("Tomatoes, red, ripe, raw, year round average", 360, "2 cups chopped"),
            ("Onions, raw", 80, "1/2 cup chopped"),
            ("Coriander (cilantro) leaves, raw", 4, "1/4 cup"),
            ("Peppers, jalapeno, raw", 14, "1 pepper"),
            ("Lime juice, raw", 30, "2 Tbsp"),
            ("Spices, cumin seed", 2.1, "1 tsp"),
        ],
    },
    {
        "name": "Oil-Free Lentil & Vegetable Soup",
        "serves": 6,
        "method": [
            "In a pot, 'water-sauté' onion, carrot, celery and garlic in 1/4 cup of the broth for 5 min.",
            "Add rinsed dry lentils (about 1 cup dry = 3 cups cooked), tomatoes, remaining broth, thyme, bay leaf.",
            "Simmer 25–30 min until lentils are tender; stir in spinach, season with pepper. Remove bay leaf.",
        ],
        "ingredients": [
            ("Lentils, mature seeds, cooked, boiled, without salt", 594, "3 cups cooked (1 cup dry)"),
            ("Carrots, raw", 128, "1 cup chopped"),
            ("Celery, raw", 101, "1 cup chopped"),
            ("Onions, raw", 160, "1 cup chopped"),
            ("Garlic, raw", 9, "3 cloves"),
            ("Tomatoes, red, ripe, canned, packed in tomato juice", 411, "1 can (14.5 oz)"),
            ("Soup, vegetable broth, ready to serve", 884, "4 cups"),
            ("Spinach, raw", 60, "2 cups"),
            ("Spices, thyme, dried", 1, "1 tsp"),
            ("Spices, bay leaf", 0.6, "1 leaf"),
            ("Spices, pepper, black", 1.2, "1/2 tsp"),
        ],
    },
    {
        "name": "Loaded Baked Potato (no butter, no cheese)",
        "serves": 1,
        "method": [
            "Bake potato at 425 °F for 45–60 min (no oil rub; pierce skin).",
            "Split, fluff, top with steamed broccoli, nonfat Greek yogurt, salsa and scallions.",
        ],
        "ingredients": [
            ("Potatoes, baked, flesh and skin, without salt", 173, "1 medium"),
            ("Broccoli, raw", 45, "1/2 cup, steamed"),
            ("Yogurt, Greek, plain, nonfat", 57, "1/4 cup"),
            ("Sauce, salsa, ready-to-serve", 65, "1/4 cup"),
            ("Onions, spring or scallions (includes tops and bulb), raw", 12, "2 Tbsp"),
        ],
    },
    {
        "name": "Lemon-Herb Cod en Papillote",
        "serves": 4,
        "method": [
            "Heat oven to 400 °F. Lay each cod portion on parchment; surround with zucchini and tomatoes.",
            "Top with lemon juice, garlic, parsley, pepper. Fold parchment into sealed packets.",
            "Bake 12–15 min until fish flakes. (Steam does the cooking — no oil needed.)",
        ],
        "ingredients": [
            ("Fish, cod, Pacific, cooked (not previously frozen)", 340, "1 lb raw → ~12 oz cooked"),
            ("Squash, summer, zucchini, includes skin, raw", 226, "2 cups sliced"),
            ("Tomatoes, red, ripe, raw, year round average", 149, "1 cup cherry tomatoes"),
            ("Lemon juice, raw", 30, "2 Tbsp"),
            ("Garlic, raw", 6, "2 cloves"),
            ("Parsley, fresh", 7.6, "2 Tbsp"),
            ("Spices, pepper, black", 0.6, "1/4 tsp"),
        ],
    },
    {
        "name": "Rice-Noodle Vegetable Stir-Fry (oil-free)",
        "serves": 4,
        "method": [
            "Whisk tamari, vinegar, ginger, garlic and cornstarch with 2 Tbsp water.",
            "In a hot nonstick wok, stir-fry vegetables in 1/4 cup broth (add splashes as needed) 4–5 min.",
            "Add cooked rice noodles and sauce; toss 1–2 min until glossy. Top with scallions.",
        ],
        "ingredients": [
            ("Rice noodles, cooked", 704, "4 cups cooked"),
            ("Cabbage, chinese (pak-choi), raw", 140, "2 cups shredded bok choy"),
            ("Peas, edible-podded, raw", 63, "1 cup snow peas"),
            ("Peppers, sweet, red, raw", 92, "1 cup sliced"),
            ("Carrots, raw", 122, "1 cup strips"),
            ("Onions, spring or scallions (includes tops and bulb), raw", 50, "1/2 cup"),
            ("Garlic, raw", 9, "3 cloves"),
            ("Ginger root, raw", 6, "1 Tbsp grated"),
            ("Soy sauce made from soy (tamari)", 54, "3 Tbsp (low-sodium if possible)"),
            ("Vinegar, cider", 15, "1 Tbsp (or rice vinegar)"),
            ("Cornstarch", 2.7, "1 tsp"),
            ("Soup, vegetable broth, ready to serve", 55, "1/4 cup"),
        ],
    },
    {
        "name": "No-Oil Gazpacho",
        "serves": 6,
        "method": [
            "Roughly chop vegetables; blend with tomato juice and vinegar until mostly smooth.",
            "Season, chill at least 1 hour. (Classic gazpacho has 1/4 cup+ olive oil — omitted here.)",
        ],
        "ingredients": [
            ("Tomatoes, red, ripe, raw, year round average", 907, "2 lb"),
            ("Cucumber, with peel, raw", 301, "1 large"),
            ("Peppers, sweet, red, raw", 149, "1 cup chopped"),
            ("Onions, raw", 80, "1/2 cup chopped"),
            ("Garlic, raw", 6, "2 cloves"),
            ("Tomato juice, canned, without salt added", 243, "1 cup"),
            ("Vinegar, red wine", 30, "2 Tbsp"),
            ("Spices, pepper, black", 0.6, "1/4 tsp"),
        ],
    },
    {
        "name": "Summer Breeze Smoothie (NHLBI Keep the Beat recipe, recalculated)",
        "serves": 3,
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
        "method": [
            "Heat oven to 225 °F; line sheets with parchment.",
            "Beat room-temp egg whites with cream of tartar to soft peaks; add sugar 1 Tbsp at a time to stiff glossy peaks; fold in vanilla.",
            "Pipe ~36 small kisses; bake 1.5 h, then cool in the turned-off oven 1 h. Serving = 3 kisses.",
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
        "method": [
            "Spread fat-free refried beans in a dish; layer nonfat Greek yogurt (mixed with lime), then salsa and scallions.",
            "Serve with raw vegetables (jicama, peppers, cucumber) instead of chips. Serving ≈ 1/3 cup.",
        ],
        "ingredients": [
            ("Refried beans, canned, fat-free", 445, "1 can (16 oz)"),
            ("Sauce, salsa, ready-to-serve", 130, "1/2 cup"),
            ("Yogurt, Greek, plain, nonfat", 113, "1/2 cup"),
            ("Onions, spring or scallions (includes tops and bulb), raw", 12, "2 Tbsp"),
            ("Lime juice, raw", 15, "1 Tbsp"),
        ],
    },
    {
        "name": "Creamy Lemon-Dill Yogurt Dressing (zero oil)",
        "serves": 8,
        "method": ["Whisk everything; thin with more skim milk as needed. Serving = 2 Tbsp. Keeps 4 days refrigerated."],
        "ingredients": [
            ("Yogurt, Greek, plain, nonfat", 227, "1 cup"),
            ("Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim)", 30, "2 Tbsp"),
            ("Lemon juice, raw", 30, "2 Tbsp"),
            ("Spices, garlic powder", 1.6, "1/2 tsp"),
            ("Spices, dill weed, dried", 1, "1 tsp"),
            ("Spices, pepper, black", 0.6, "1/4 tsp"),
        ],
    },
    {
        "name": "Cream of Wheat Berry Bowl",
        "serves": 1,
        "method": ["Cook Cream of Wheat with water per box. Top with blueberries, banana, a splash of skim milk and cinnamon."],
        "ingredients": [
            ("Cereals, CREAM OF WHEAT, regular (10 minute), cooked with water, without salt", 251, "1 cup cooked"),
            ("Blueberries, raw", 74, "1/2 cup"),
            ("Bananas, raw", 59, "1/2 medium"),
            ("Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim)", 61, "1/4 cup"),
            ("Spices, cinnamon, ground", 0.65, "1/4 tsp"),
        ],
    },
    {
        "name": "Two-Bean Vegetable Chili (oil-free)",
        "serves": 6,
        "method": [
            "Water-sauté onion, pepper, zucchini and garlic in 1/4 cup of the broth, 5 min.",
            "Add spices, beans, tomatoes, remaining broth; simmer 30 min.",
            "Note: chili powder and cumin are ~14–22 % fat by weight — they are the biggest fat source here.",
        ],
        "ingredients": [
            ("Beans, black turtle, mature seeds, cooked, boiled, without salt", 370, "2 cups cooked"),
            ("Beans, pinto, mature seeds, cooked, boiled, without salt", 256, "1 1/2 cups cooked"),
            ("Tomatoes, red, ripe, canned, packed in tomato juice", 822, "2 cans (14.5 oz)"),
            ("Onions, raw", 160, "1 cup chopped"),
            ("Peppers, sweet, red, raw", 149, "1 cup chopped"),
            ("Squash, summer, zucchini, includes skin, raw", 124, "1 cup chopped"),
            ("Garlic, raw", 12, "4 cloves"),
            ("Spices, chili powder", 8, "1 Tbsp"),
            ("Spices, cumin seed", 2.1, "1 tsp"),
            ("Spices, oregano, dried", 1, "1 tsp"),
            ("Soup, vegetable broth, ready to serve", 221, "1 cup"),
        ],
    },
    {
        "name": "Sweet Potato & Black Bean Stuffed Peppers",
        "serves": 4,
        "method": [
            "Heat oven to 375 °F. Halve and seed 2 large bell peppers (4 halves).",
            "Mash baked sweet potato with beans, salsa, lime and cumin; fill peppers.",
            "Bake covered 30 min. Top with nonfat Greek yogurt and cilantro.",
        ],
        "ingredients": [
            ("Peppers, sweet, red, raw", 330, "2 large peppers"),
            ("Sweet potato, cooked, baked in skin, flesh, without salt", 200, "1 cup mashed"),
            ("Beans, black turtle, mature seeds, cooked, boiled, without salt", 185, "1 cup cooked"),
            ("Sauce, salsa, ready-to-serve", 130, "1/2 cup"),
            ("Lime juice, raw", 15, "1 Tbsp"),
            ("Spices, cumin seed", 1, "1/2 tsp"),
            ("Yogurt, Greek, plain, nonfat", 57, "1/4 cup"),
            ("Coriander (cilantro) leaves, raw", 4, "1/4 cup"),
        ],
    },
]


def rows(path: Path):
    with gzip.open(path, "rt", encoding="latin-1") as fh:
        for line in fh:
            line = line.rstrip("\r\n")
            if line:
                yield [f.strip("~") for f in line.split("^")]


def main() -> None:
    d = ensure_data()
    by_desc = {r[2]: r[0] for r in rows(d / "FOOD_DES.txt.gz")}
    want = {"204": "fat", "606": "sat", "601": "chol", "208": "kcal", "203": "protein", "291": "fiber"}
    nut: dict[str, dict[str, float]] = {}
    for fname in ("NUT_DATA.txt.gz", "update/CHG_NUTR.txt.gz"):
        for r in rows(d / fname):
            if r[1] in want and r[2] != "":
                nut.setdefault(r[0], {})[want[r[1]]] = float(r[2])

    lines = [
        "# Agent B — zero-oil recipes with computed fat (USDA SR28 ingredient math)",
        "",
        "Each recipe uses **only** ingredients whose USDA fat content is ≤ ~0.5 g/100 g, except dried",
        "spices (used in teaspoon amounts, and flagged). Fat is **summed from raw USDA values, not rounded**,",
        "so the per-serving number below is the honest trace amount; a Nutrition Facts label would print",
        "**0 g** for anything under 0.5 g.",
        "",
        "Generated by `scripts/agent_b_recipe_fat_calc.py`. No oil, butter, margarine, cooking spray,",
        "nuts, seeds, avocado, coconut, or egg yolk anywhere. Use a nonstick pan with water/broth to sauté.",
        "",
        "| Recipe | Serves | Fat g/serving | Sat fat g/serving | Chol mg/serving | kcal/serving | Label would say |",
        "|---|---|---|---|---|---|---|",
    ]
    body: list[str] = []
    missing = []
    for rec in RECIPES:
        tot = {"fat": 0.0, "sat": 0.0, "chol": 0.0, "kcal": 0.0, "protein": 0.0, "fiber": 0.0}
        contrib = []
        for desc, grams, label in rec["ingredients"]:
            ndb = by_desc.get(desc)
            if ndb is None:
                missing.append(desc)
                continue
            n = nut.get(ndb, {})
            f = n.get("fat", 0) * grams / 100
            contrib.append((f, desc, grams, label, ndb))
            for k in tot:
                tot[k] += n.get(k, 0) * grams / 100
        s = rec["serves"]
        per = {k: v / s for k, v in tot.items()}
        label_txt = "0 g" if per["fat"] < 0.5 else f"{round(per['fat'] * 2) / 2:g} g"
        lines.append(f"| [{rec['name']}](#{slug(rec['name'])}) | {s} | {per['fat']:.2f} | {per['sat']:.2f} | "
                     f"{per['chol']:.0f} | {per['kcal']:.0f} | {label_txt} |")
        body += [f"## {rec['name']}", "",
                 f"Serves {s}. **Per serving: {per['fat']:.2f} g fat, {per['sat']:.2f} g sat fat, "
                 f"{per['chol']:.0f} mg cholesterol, {per['kcal']:.0f} kcal, {per['protein']:.1f} g protein, "
                 f"{per['fiber']:.1f} g fiber.**", "",
                 "| Ingredient | Amount | USDA item (NDB) | Fat in whole recipe (g) |", "|---|---|---|---|"]
        for f, desc, grams, label, ndb in contrib:
            flag = " ⚠️ spice" if desc.startswith("Spices,") and nut[ndb].get("fat", 0) > 2 else ""
            body.append(f"| {label} | {grams:g} g | {desc} ({ndb}) | {f:.2f}{flag} |")
        body += ["", "**Method**", ""] + [f"{i}. {m}" for i, m in enumerate(rec["method"], 1)] + [""]
        top = max(contrib)
        body += [f"_Largest fat source: {top[1]} ({top[0]:.2f} g of {tot['fat']:.2f} g total)._", ""]

    if missing:
        raise SystemExit(f"Unmatched USDA descriptions: {missing}")
    lines += ["", "Cholesterol note: cod and egg whites are fat-free-ish, but cod still carries dietary",
              "cholesterol (~61 mg/100 g). Egg whites have 0 mg.", ""] + body
    OUT.write_text("\n".join(lines))
    print(f"wrote {OUT}")


def slug(s: str) -> str:
    import re
    s = s.lower()
    s = re.sub(r"[^\w\s-]", "", s)
    return re.sub(r"\s+", "-", s.strip())


if __name__ == "__main__":
    main()
