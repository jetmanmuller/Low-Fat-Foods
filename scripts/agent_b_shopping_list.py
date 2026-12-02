#!/usr/bin/env python3
"""Agent B — grocery list of the lowest-fat staples, by store aisle (USDA SR28 values).

Writes research/agent-B-shopping-list.md. Fat per serving is computed from SR28 g/100 g
and a household weight. These are generic USDA proxies; check each brand's label and ingredients.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from agent_b_recipe_fat_calc import load_nutrients  # noqa: E402

REPO = Path(__file__).resolve().parent.parent
AISLES = {
    "Produce: vegetables": [
        ("Potatoes, russet, flesh and skin, raw", 213, "1 medium"), ("Sweet potato, raw, unprepared", 130, "1 medium"),
        ("Cabbage, raw", 89, "1 cup shredded"), ("Onions, raw", 160, "1 cup chopped"), ("Carrots, raw", 128, "1 cup chopped"),
        ("Celery, raw", 101, "1 cup chopped"), ("Cucumber, with peel, raw", 104, "1 cup slices"),
        ("Lettuce, iceberg (includes crisphead types), raw", 72, "1 cup shredded"), ("Asparagus, raw", 134, "1 cup"),
        ("Eggplant, raw", 82, "1 cup cubes"), ("Peppers, sweet, green, raw", 149, "1 cup chopped"),
        ("Tomatoes, red, ripe, raw, year round average", 180, "1 cup chopped"), ("Squash, winter, butternut, raw", 140, "1 cup cubes"),
        ("Beets, raw", 136, "1 cup"), ("Radishes, raw", 116, "1 cup slices"), ("Yambean (jicama), raw", 120, "1 cup strips"),
        ("Beans, snap, green, raw", 100, "1 cup"), ("Spinach, raw", 30, "1 cup"), ("Ginger root, raw", 6, "1 Tbsp"),
        ("Garlic, raw", 3, "1 clove"),
    ],
    "Produce: fruit": [
        ("Apples, raw, with skin", 182, "1 medium"), ("Pears, raw", 178, "1 medium"), ("Oranges, raw, all commercial varieties", 131, "1 medium"),
        ("Grapefruit, raw, pink and red and white, all areas", 123, "1/2 fruit"), ("Pineapple, raw, all varieties", 165, "1 cup"),
        ("Watermelon, raw", 152, "1 cup"), ("Melons, honeydew, raw", 170, "1 cup"), ("Melons, cantaloupe, raw", 160, "1 cup"),
        ("Grapes, red or green (European type, such as Thompson seedless), raw", 151, "1 cup"),
        ("Cranberries, raw", 100, "1 cup"), ("Strawberries, raw", 152, "1 cup"), ("Bananas, raw", 118, "1 medium"),
        ("Mangos, raw", 165, "1 cup"), ("Lime juice, raw", 30, "2 Tbsp"), ("Lemon juice, raw", 30, "2 Tbsp"),
    ],
    "Dairy & eggs (skim/fat-free only)": [
        ("Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim)", 245, "1 cup"),
        ("Yogurt, plain, skim milk, 13 grams protein per 8 ounce", 245, "1 cup"),
        ("Yogurt, Greek, plain, nonfat", 170, "6 oz cup"), ("Sour cream, fat free", 30, "2 Tbsp"),
        ("Cheese, cottage, nonfat, uncreamed, dry, large or small curd", 113, "1/2 cup"),
        ("Milk, canned, evaporated, nonfat, with added vitamin A and vitamin D", 32, "2 Tbsp"),
        ("Egg, white, raw, fresh", 33, "1 large white"), ("Egg substitute, liquid or frozen, fat free", 61, "1/4 cup"),
        ("Ice creams, vanilla, fat free", 71, "1/2 cup"),
    ],
    "Grains & starches": [
        ("Rice, white, short-grain, enriched, cooked", 186, "1 cup cooked"),
        ("Rice, white, long-grain, regular, enriched, cooked", 158, "1 cup cooked"),
        ("Cereals, CREAM OF RICE, cooked with water, without salt", 244, "1 cup cooked"),
        ("Cereals, MALT-O-MEAL, original, plain, prepared with water, without salt", 240, "1 cup cooked"),
        ("Noodles, chinese, cellophane or long rice (mung beans), dehydrated", 56, "2 oz dry"),
        ("Rice noodles, cooked", 176, "1 cup cooked"), ("Noodles, japanese, soba, cooked", 114, "1 cup cooked"),
        ("Couscous, cooked", 157, "1 cup cooked"), ("Wild rice, cooked", 164, "1 cup cooked"),
        ("Tapioca, pearl, dry", 38, "1/4 cup"), ("Cornstarch", 8, "1 Tbsp"),
        ("Cereals ready-to-eat, KELLOGG, KELLOGG'S Corn Flakes", 28, "1 cup"),
    ],
    "Canned & dry beans": [
        ("Beans, adzuki, mature seeds, cooked, boiled, without salt", 230, "1 cup"),
        ("Beans, kidney, red, mature seeds, canned, solids and liquids", 256, "1 cup"),
        ("Lentils, mature seeds, cooked, boiled, without salt", 198, "1 cup"),
        ("Peas, split, mature seeds, cooked, boiled, without salt", 196, "1 cup"),
        ("Beans, black turtle, mature seeds, cooked, boiled, without salt", 185, "1 cup"),
        ("Refried beans, canned, fat-free", 121, "1/2 cup"),
    ],
    "Canned tomatoes, sauces & condiments": [
        ("Tomatoes, red, ripe, canned, with green chilies", 241, "1 cup"),
        ("Tomatoes, red, ripe, canned, packed in tomato juice, no salt added", 240, "1 cup"),
        ("Tomato products, canned, paste, without salt added", 33, "2 Tbsp"),
        ("Tomato juice, canned, without salt added", 243, "1 cup"), ("Sauce, salsa, ready-to-serve", 36, "2 Tbsp"),
        ("Catsup", 17, "1 Tbsp"), ("Vinegar, balsamic", 16, "1 Tbsp"), ("Vinegar, cider", 15, "1 Tbsp"),
        ("Soy sauce made from soy and wheat (shoyu), low sodium", 16, "1 Tbsp"),
        ("Horseradish, prepared", 15, "1 Tbsp"), ("Sauce, teriyaki, ready-to-serve", 18, "1 Tbsp"),
        ("Applesauce, canned, unsweetened, without added ascorbic acid (includes USDA commodity)", 122, "1/2 cup"),
        ("Pineapple, canned, juice pack, solids and liquids", 124, "1/2 cup"),
        ("Peaches, canned, juice pack, solids and liquids", 124, "1/2 cup"),
        ("Tangerines, (mandarin oranges), canned, juice pack", 124, "1/2 cup"),
        ("Pumpkin, canned, without salt", 122, "1/2 cup"),
    ],
    "Baking, sweeteners & seasonings": [
        ("Sugars, granulated", 4, "1 tsp"), ("Sugars, brown", 4.5, "1 tsp"), ("Honey", 21, "1 Tbsp"),
        ("Syrups, maple", 20, "1 Tbsp"), ("Molasses", 20, "1 Tbsp"), ("Jams and preserves", 20, "1 Tbsp"),
        ("Gelatin desserts, dry mix, reduced calorie, with aspartame", 2.5, "1 serving mix"),
        ("Gelatins, dry powder, unsweetened", 7, "1 envelope"), ("Candies, marshmallows", 7.2, "1 regular"),
        ("Vanilla extract", 4.2, "1 tsp"), ("Salt, table", 6, "1 tsp"),
        ("Spices, garlic powder", 3.1, "1 tsp"), ("Spices, onion powder", 2.4, "1 tsp"),
        ("Spices, cinnamon, ground", 2.6, "1 tsp"), ("Spices, pepper, white", 2.4, "1 tsp"),
    ],
    "Drinks": [
        ("Beverages, coffee, brewed, prepared with tap water", 237, "1 cup"),
        ("Beverages, tea, black, brewed, prepared with tap water", 237, "1 cup"),
        ("Orange juice, raw", 248, "1 cup"),
        ("Apple juice, canned or bottled, unsweetened, without added ascorbic acid", 248, "1 cup"),
        ("Cranberry juice, unsweetened", 253, "1 cup"),
    ],
}
SKIP = [
    ("Seed spices: cumin 22.3, celery seed 25, mustard seed 36, nutmeg 36, mace 32, coriander seed 18", "15–36", "Use pinches only (count them)"),
    ("Rolled oats (dry)", "6.5", "Heart-healthy soluble fiber, but fails this screen. Cream of Rice / Malt-O-Meal pass"),
    ("White bread", "3.3", "~0.9 g/slice; whole-wheat 3.5"),
    ("Saltine crackers", "8.6", "even 'fat-free' saltines 1.6"),
    ("Chickpeas", "2.6", "Good fiber source, but fails this screen; hummus (~10 %) usually contains tahini and oil"),
    ("Tortillas", "2.9 corn / 7–8 flour", ""),
    ("Quinoa, brown rice, whole-wheat pasta", "1.9 / 0.97 / 1.7", "choose white rice 0.28, soba 0.10"),
    ("Kellogg's Rice Krispies", "2.0", "Corn Flakes are 0.40"),
    ("Kale / arugula / collards", "0.93 / 0.66 / 0.61", "spinach 0.39, iceberg 0.14"),
    ("Sweet corn", "1.35", ""),
    ("Worcestershire sauce", "0", "0 g fat but contains anchovy: E's fish ban"),
    ("'Fat-free' whipped topping", "Reddi-wip FF 5.0", "E hard ban"),
    ("Tofu / miso / edamame", "8.7 / 6.0 / 4.7", "E hard ban (whole soy foods)"),
]


def main() -> None:
    by_desc, nut = load_nutrients()
    out = ["# Agent B — lowest-fat grocery list (by aisle)", "",
           "Each staple below is ≤ ~0.5 g fat per 100 g in USDA SR28. Garlic, ginger (0.75) and dried seasonings run higher, so they are listed per clove, tablespoon or teaspoon.",
           "Fat per serving is computed from SR28 g/100 g × the household weight. These are generic USDA proxies,",
           "so **check each brand's Nutrition Facts and ingredient list**. A '0 g' label means < 0.5 g per labeled serving.",
           "No oils, butter, nuts, seeds, avocado, olives, coconut, cocoa, yolks, meat/fish, soy foods, or non-skim dairy.",
           "Generated by `scripts/agent_b_shopping_list.py`.", "",
           "> ⚠️ This list serves a deliberately extreme near-zero-fat screen. It is not general heart-health advice;",
           "> see the note above the last table. Diet changes for very high LDL should be supervised by a clinician.", ""]
    for aisle, items in AISLES.items():
        out += [f"## {aisle}", "", "| Item (USDA SR28) | NDB | Fat g/100 g | Serving | Fat g/serving | Chol mg/serving |",
                "|---|---|---|---|---|---|"]
        rows = []
        for d, g, h in items:
            ndb = by_desc.get(d)
            if ndb is None:
                raise SystemExit(f"unmatched: {d}")
            n = nut[ndb]
            rows.append((n.get("fat", 0) * g / 100, d, ndb, n.get("fat", 0), h, g, n.get("chol", 0) * g / 100))
        for f, d, ndb, f100, h, g, ch in sorted(rows):
            out.append(f"| {d} | {ndb} | {f100:.2f} | {h} ({g:g} g) | {f:.3f} | {ch:.0f} |")
        out.append("")
    out += ["## Outside this project's screening rules (not \"foods to avoid\" in general)", "",
            "These items fail this project's **very restrictive < 0.5 g/serving screen**, or are on auditor E's ban list.",
            "That does **not** mean people with high LDL should generally avoid them. Oats, whole grains, chickpeas,",
            "and (outside this project) nuts, seeds and unsaturated oils can be heart-healthy: they supply soluble fiber and essential fats.",
            "AHA/ACC guidance emphasizes **replacing saturated fat with unsaturated fat** and adding soluble fiber, not avoiding",
            "all fat (https://www.acc.org/Latest-in-Cardiology/Articles/2025/07/01/01/Prioritizing-Health-Dietary-Approaches-For-Elevated-LDL-C).",
            "A truly zero-fat diet needs specific clinician supervision (per A22).", "",
            "| Food | Fat g/100 g | Note |", "|---|---|---|"]
    out += [f"| {a} | {b} | {c} |" for a, b, c in SKIP]
    out += ["", "Brand-level 0 g label checks (Fage 0%, Egg Beaters, Old El Paso FF refried, etc.) are in",
            "`agent-B-zero-fat-ingredients-and-recipes.md` §3.", ""]
    p = REPO / "research" / "agent-B-shopping-list.md"
    p.write_text("\n".join(out))
    print(f"wrote {p}")


if __name__ == "__main__":
    main()
