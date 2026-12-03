#!/usr/bin/env python3
"""Agent B — v2 generator for the #User UPDATE of 2026-12-03.

Rules:
- A meal is at most 3 g fat.
- A snack, dessert or drink is at most 1 g fat.
- Produce must be scrub-clean or canned.
- All other ingredients are OK, but doubtful ones go on a list for the user to double-check.

Writes:
- research/agent-B-v2-meals-and-snacks.md + research/data/agent-B-v2-recipes.json: new recipes.
- research/agent-B-v2-ingredient-guide.md + research/data/agent-B-v2-ingredients.csv: what each
  common ingredient costs out of the 3 g / 1 g budget.
- research/agent-B-v2-old-recipes-reclassified.md: B's 134 earlier recipes under the new produce
  rule, with swaps.
- research/agent-B-v2-double-check-list.md: the user's double-check list.

Fat is summed from USDA SR28 per-100 g values times grams, with no rounding. These are estimates,
not lab assays. Brands vary, so check the label on packaged items.
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from agent_b_recipe_fat_calc import load_nutrients, slug  # noqa: E402
from agent_b_v2_recipes import V2 as _V2  # noqa: E402
from agent_b_v2_breakfasts import BREAKFASTS  # noqa: E402
from agent_b_v2_batch2 import BATCH2  # noqa: E402
from agent_b_v2_batch3 import BATCH3  # noqa: E402
from agent_b_v2_batch4 import BATCH4  # noqa: E402
from agent_b_v2_batch5 import BATCH5  # noqa: E402
from agent_b_v2_batch6 import BATCH6  # noqa: E402
from agent_b_v3_overrides import apply_v3  # noqa: E402
from agent_b_v3_batch7 import BATCH7  # noqa: E402
from agent_b_v2_rules import (BORDERLINE, DOUBLE_CHECK, MEAL_MAX_G, NOT, SCRUB, SNACK_MAX_G, SWAPS,  # noqa: E402
                              COOKED_TO_DRY, DRY_TO_COOKED, SENSITIVITY_FLOOR, double_check_note, produce_class,
                              v3_no_reason)

REPO = Path(__file__).resolve().parent.parent
RES = REPO / "research"
KEYS = ("fat", "sat", "chol", "protein", "kcal", "fiber", "sodium")
LIMIT = {"meal": MEAL_MAX_G, "snack": SNACK_MAX_G, "dessert": SNACK_MAX_G, "drink": SNACK_MAX_G}
BREAKFAST_NAMES = ("Banana-Cinnamon Oatmeal", "Veggie Egg-White Omelet", "Egg-White & Tomato Breakfast Bagel")


def _category(r):
    if r.get("category"):
        return r["category"]
    if r["kind"] != "meal":
        return {"snack": "snacks", "dessert": "desserts", "drink": "drinks"}[r["kind"]]
    if r["name"].startswith(BREAKFAST_NAMES):
        return "breakfast"
    return "soups-and-stews" if any(w in r["name"] for w in ("Soup", "Chili")) else "mains"


V2 = ([dict(r, category=_category(r), batch="B17") for r in BREAKFASTS + _V2]
      + [dict(r, category=_category(r), batch="B18") for r in BATCH2]
      + [dict(r, category=_category(r), batch="B20") for r in BATCH3]
      + [dict(r, category=_category(r), batch="B27") for r in BATCH4]
      + [dict(r, category=_category(r), batch="B29") for r in BATCH5]
      + [dict(r, category=_category(r), batch="B32") for r in BATCH6]
      + [dict(r, category=_category(r), batch="B35") for r in BATCH7])
V2 = apply_v3(V2)
UPDATE = "#User UPDATE, issue #1, 2026-12-03T14:02:39Z"


def per_serving(ings, serves, by_desc, nut):
    tot = dict.fromkeys(KEYS, 0.0)
    rows = []
    for d, g, h in ings:
        n = by_desc.get(d)
        if n is None:
            raise SystemExit(f"Unmatched USDA description: {d}")
        v = nut.get(n, {})
        for k in KEYS:
            tot[k] += v.get(k, 0) * g / 100
        rows.append((n, d, g, h, v.get("fat", 0) * g / 100))
    out = {k: x / serves for k, x in tot.items()}
    out["screened"] = sum(screened_line(n, g, f, nut) for n, _d, g, _h, f in rows) / serves
    return out, rows


def screened_line(n, g, f, nut):
    """E's V2-1a: max of the as-listed basis and the other USDA basis (cooked × yield, or dry ÷ yield).
    Also applies the product-variation floor for fat-free items whose SR28 value is 0."""
    if n in SENSITIVITY_FLOOR:
        return max(f, g * SENSITIVITY_FLOOR[n] / 100)
    if n in DRY_TO_COOKED:
        ck, y = DRY_TO_COOKED[n]
        return max(f, g * y * nut[ck]["fat"] / 100)
    if n in COOKED_TO_DRY:
        dr, y = COOKED_TO_DRY[n]
        return max(f, g * nut[dr]["fat"] / 100 / y)
    return f


def flags(ndbs):
    bad = [(n, NOT[n]) for n in ndbs if n in NOT]
    border = [(n, BORDERLINE[n]) for n in ndbs if n in BORDERLINE]
    dc = [(n, double_check_note(n)) for n in dict.fromkeys(ndbs) if n not in BORDERLINE and double_check_note(n)]
    return bad, border, dc


def recipes_v2(by_desc, nut):
    out, errors = [], []
    for r in V2:
        per, rows = per_serving(r["ingredients"], r["serves"], by_desc, nut)
        lim = LIMIT[r["kind"]]
        bad, border, dc = flags([x[0] for x in rows])
        if per["screened"] > lim + 1e-9:
            errors.append(f"{r['name']}: screened {per['screened']:.3f} g (as listed {per['fat']:.3f}) > {lim} g ({r['kind']})")
        if bad:
            errors.append(f"{r['name']}: not-allowed produce {bad}")
        v3 = [f"{i[0]} ({why})" for i in r["ingredients"] if (why := v3_no_reason(by_desc[i[0]], i[0]))]
        if v3:
            errors.append(f"{r['name']}: not allowed under the user's decisions (18:14Z / 20:44Z): {v3}")
        out.append(dict(r, per=per, rows=rows, limit=lim, border=border, dc=dc))
    if errors:
        raise SystemExit("v2 check failed:\n" + "\n".join(errors))
    return out


def render_recipes(recs) -> str:
    L = ["# Agent B — v2 meals, snacks & desserts (new fat limits)", "",
         f"Written to the {UPDATE}:", "",
         f"- **Meal: at most {MEAL_MAX_G:.0f} g fat for the whole plate.** Every component listed is counted: protein, starch, vegetables, sauce, bread and fruit.",
         f"- **Snack, dessert or drink: at most {SNACK_MAX_G:.0f} g fat.**",
         "- **Produce:** only fruit and vegetables that are easy to scrub clean, plus canned produce and pasteurized juice. Fresh herbs, berries, broccoli, leafy greens and fresh mushrooms are not used; dried herbs and canned versions stand in for them.",
         "- **Standard v3/v4 (the user's decisions of 18:14Z and 20:44Z):** fish only (no shrimp, crab, scallops or other seafood); egg whites or egg substitute only; deli meat only if low-fat chicken or turkey; cooked lean meat is fine; no nuts or peanuts; no sauerkraut. No many-part produce (cabbage, bok choy, celery, scallions, leeks, grapes, cherries, asparagus, okra, Brussels sprouts, fresh or frozen green beans and peas, snow peas). Canned produce is generally allowed (14:02Z), but canned peas, canned green beans, canned cherries and dry split peas are ⚠️ pending your confirmation, because 20:44Z did not mention canned forms. Raisins and dried cranberries are out as a conservative interim choice, not an explicit user ban. Watermelon and honeydew are allowed. Packaged spices, tap water, fat-free sour cream, nonfat mozzarella, paper-filtered coffee and hard fat-free ice cream are approved. The generator fails if a recipe contains a banned item. The pages replaced under these rules are E's recounted versions, copied exactly (`scripts/agent_b_v3_overrides.py`).",
         "- **Other ingredients:** lean fish, lean cooked meat and poultry, egg whites and fat-free dairy are used. Items still uncertain are flagged ⚠️ and collected in [`agent-B-v2-double-check-list.md`](agent-B-v2-double-check-list.md).",
         "",
         "Fat is summed from USDA SR28 values for the exact gram weights, with nothing rounded. Following E's V2-1a, dry pasta, rice, oats, couscous and lentils are also counted on the SR28 cooked basis × yield (pasta 2.5, rice 3.0, oats 5.78, couscous 3.03, lentils 2.4), and the higher figure is the one shown and checked. These are estimates, not lab assays, and brands vary, so pick products whose label shows 0 g fat or the lowest fat available. No oil, butter or spray is used.",
         "Because the person has very high cholesterol, saturated fat and cholesterol are shown too, and lean, low-saturated-fat choices are favored.",
         "Safe internal temperatures (USDA FSIS): poultry 165 °F; fish and shellfish 145 °F; pork 145 °F plus a 3-minute rest; egg dishes 160 °F.",
         "Chill leftovers within 2 h and follow the care team's time limit.", "",
         "| Category | Recipe | Serving | Fat g (screened) | Limit | Sat fat g | Chol mg | Protein g | kcal | Sodium mg | Notes |",
         "|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|"]
    body = []
    for r in recs:
        p = r["per"]
        note = "⚠️ double-check" if (r["border"] or r["dc"]) else ""
        if r.get("e_status"):
            note = (note + " · " if note else "") + "**not imported (E skip)**"
        aslisted = "" if p["screened"] - p["fat"] < 0.005 else " (%.2f as listed)" % p["fat"]
        L.append(f"| {r['category']} | [{r['name']}](#{slug(r['name'])}) | {r['serving']} | **{p['screened']:.2f}**{aslisted} | ≤ {r['limit']:.0f} | "
                 f"{p['sat']:.2f} | {p['chol']:.0f} | {p['protein']:.0f} | {p['kcal']:.0f} | {p['sodium']:.0f} | {note} |")
        body += [f"## {r['name']}", "",
                 *( [f"> **{r['e_status']}**", ""] if r.get("e_status") else [] ),
                 f"**{r['kind'].capitalize()}** · serves {r['serves']} ({r['serving']}) · **{p['screened']:.2f} g fat per serving** "
                 + ("" if p['screened'] - p['fat'] < 0.0005 else f"(cooked/dry screen; {p['fat']:.2f} g as listed) ") +
                 f"(limit {r['limit']:.0f} g) · {p['sat']:.2f} g sat fat · {p['chol']:.0f} mg cholesterol · {p['protein']:.0f} g protein · "
                 f"{p['kcal']:.0f} kcal · {p['fiber']:.1f} g fiber · {p['sodium']:.0f} mg sodium", "",
                 "| Ingredient | Amount | USDA SR28 item (NDB) | Fat in batch (g) |", "|---|---:|---|---:|"]
        for n, d, g, h, f in r["rows"]:
            mark = " ⚠️" if double_check_note(n) else ""
            body.append(f"| {h}{mark} | {g:g} g | {d} ({n}) | {f:.3f} |")
        body += ["", "**Method**", ""] + [f"{i}. {m}" for i, m in enumerate(r["method"], 1)] + [""]
        if r["border"] or r["dc"]:
            body += ["**Double-check:** " + "; ".join(t for _n, t in r["border"] + r["dc"]) + ".", ""]
        top = max(r["rows"], key=lambda x: x[4])
        body += [f"_Largest fat source: {top[1]} ({top[4] / r['serves']:.2f} g per serving). Every listed gram is used and nothing else is added._", ""]
    return "\n".join(L + [""] + body)


# ----------------------------------------------------------------------------- ingredient guide
# Standard v3/v4 (#User 18:14Z and 20:44Z): shellfish, whole egg, nuts/peanut butter and non-fat-free cheese rows were
# removed from the guide; fish only, egg whites only, fat-free cottage cheese and nonfat mozzarella.
GUIDE = [
    # (group, SR28 description, serving grams, serving label)
    ("Lean fish", "Fish, cod, Pacific, raw (may have been previously frozen)", 113, "4 oz raw"),
    ("Lean fish", "Fish, cod, Atlantic, raw", 113, "4 oz raw"),
    ("Lean fish", "Fish, pollock, Alaska, raw (may have been previously frozen)", 113, "4 oz raw"),
    ("Lean fish", "Fish, haddock, raw", 113, "4 oz raw"),
    ("Lean fish", "Fish, mahimahi, raw", 113, "4 oz raw"),
    ("Lean fish", "Fish, pike, northern, raw", 113, "4 oz raw"),
    ("Lean fish", "Fish, grouper, mixed species, raw", 113, "4 oz raw"),
    ("Lean fish", "Fish, halibut, Atlantic and Pacific, raw", 113, "4 oz raw"),
    ("Lean fish", "Fish, tilapia, raw", 113, "4 oz raw"),
    ("Lean fish", "Fish, tuna, light, canned in water, drained solids", 113, "4 oz drained (1 can ≈ 4 oz)"),
    ("Lean fish", "Fish, Salmon, pink, canned, drained solids, without skin and bones", 85, "3 oz drained"),
    ("Poultry & meat", "Chicken, broiler or fryers, breast, skinless, boneless, meat only, raw", 85, "3 oz raw"),
    ("Poultry & meat", "Turkey, retail parts, breast, meat only, raw", 85, "3 oz raw"),
    ("Poultry & meat", "Pork, fresh, loin, tenderloin, separable lean only, raw", 85, "3 oz raw"),
    ("Poultry & meat", "Beef, round, eye of round roast, boneless, separable lean only, trimmed to 0\" fat, select, raw", 85, "3 oz raw"),
    ("Eggs & dairy", "Egg, white, raw, fresh", 100, "3 large whites"),
    ("Eggs & dairy", "Milk, nonfat, fluid, with added vitamin A and vitamin D (fat free or skim)", 245, "1 cup"),
    ("Eggs & dairy", "Milk, lowfat, fluid, 1% milkfat, with added vitamin A and vitamin D", 244, "1 cup"),
    ("Eggs & dairy", "Yogurt, Greek, plain, nonfat", 170, "6 oz"),
    ("Eggs & dairy", "Yogurt, plain, skim milk, 13 grams protein per 8 ounce", 227, "1 cup"),
    ("Eggs & dairy", "Cheese, cottage, nonfat, uncreamed, dry, large or small curd", 113, "1/2 cup"),
    ("Eggs & dairy", "Cheese, mozzarella, nonfat", 28, "1 oz"),
    ("Eggs & dairy", "Cheese, cream, fat free", 30, "2 Tbsp"),
    ("Eggs & dairy", "Sour cream, fat free", 30, "2 Tbsp"),
    ("Eggs & dairy", "Ice creams, vanilla, fat free", 66, "1/2 cup"),
    ("Beans & lentils", "Lentils, raw", 50, "1/4 cup dry (~1/2 cup cooked)"),
    ("Beans & lentils", "Beans, black turtle, mature seeds, canned", 130, "1/2 cup with liquid"),
    ("Beans & lentils", "Beans, white, mature seeds, canned", 130, "1/2 cup with liquid"),
    ("Beans & lentils", "Beans, kidney, red, mature seeds, canned, solids and liquids", 130, "1/2 cup with liquid"),
    ("Beans & lentils", "Beans, pinto, mature seeds, canned, solids and liquids", 130, "1/2 cup with liquid"),
    ("Beans & lentils", "Refried beans, canned, fat-free", 120, "1/2 cup"),
    ("Beans & lentils", "Chickpeas (garbanzo beans, bengal gram), mature seeds, canned, drained solids", 82, "1/2 cup drained"),
    ("Grains, bread & cereal", "Rice, white, long-grain, regular, raw, enriched", 45, "1/4 cup dry (~3/4 cup cooked)"),
    ("Grains, bread & cereal", "Pasta, dry, enriched", 56, "2 oz dry (~1 cup cooked)"),
    ("Grains, bread & cereal", "Pasta, whole-wheat, dry", 56, "2 oz dry"),
    ("Grains, bread & cereal", "Couscous, dry", 45, "1/4 cup dry"),
    ("Grains, bread & cereal", "Barley, pearled, raw", 50, "1/4 cup dry"),
    ("Grains, bread & cereal", "Bulgur, dry", 35, "1/4 cup dry"),
    ("Grains, bread & cereal", "Cereals, oats, regular and quick, not fortified, dry", 40, "1/2 cup dry"),
    ("Grains, bread & cereal", "Cereals, CREAM OF RICE, dry", 40, "1/4 cup dry"),
    ("Grains, bread & cereal", "Cereals ready-to-eat, KELLOGG, KELLOGG'S Corn Flakes", 28, "1 cup"),
    ("Grains, bread & cereal", "Cereals ready-to-eat, POST, Shredded Wheat, original spoon-size", 50, "1 cup"),
    ("Grains, bread & cereal", "Bread, french or vienna (includes sourdough)", 50, "1 slice (50 g)"),
    ("Grains, bread & cereal", "Bread, whole-wheat, commercially prepared", 32, "1 slice"),
    ("Grains, bread & cereal", "Bread, pita, white, enriched", 60, "1 pita (6.5-inch)"),
    ("Grains, bread & cereal", "English muffins, plain, enriched, with ca prop (includes sourdough)", 57, "1 muffin"),
    ("Grains, bread & cereal", "Bagels, plain, enriched, with calcium propionate (includes onion, poppy, sesame)", 95, "1 medium"),
    ("Grains, bread & cereal", "Tortillas, ready-to-bake or -fry, corn", 26, "1 tortilla (6-inch)"),
    ("Grains, bread & cereal", "Tortillas, ready-to-bake or -fry, flour, shelf stable", 45, "1 tortilla (8-inch)"),
    ("Snack staples", "Snacks, popcorn, air-popped", 16, "2 cups popped"),
    ("Snack staples", "Snacks, pretzels, hard, plain, salted", 28, "1 oz"),
    ("Snack staples", "Snacks, rice cakes, brown rice, plain, unsalted", 9, "1 cake"),
    ("Snack staples", "Crackers, matzo, plain", 28, "1 board"),
    ("Snack staples", "Cake, angelfood, dry mix, prepared", 50, "1/12 cake"),
    ("Snack staples", "Puddings, chocolate, ready-to-eat, fat free", 113, "1 cup (4 oz)"),
    ("Snack staples", "Cocoa, dry powder, unsweetened", 5, "1 Tbsp"),
    ("Snack staples", "Syrups, chocolate, HERSHEY'S Genuine Chocolate Flavored Lite Syrup", 15, "1 Tbsp"),
    ("Sauces & condiments", "Sauce, salsa, ready-to-serve", 60, "1/4 cup"),
    ("Sauces & condiments", "Sauce, barbecue", 36, "2 Tbsp"),
    ("Sauces & condiments", "Sauce, teriyaki, ready-to-serve", 18, "1 Tbsp"),
    ("Sauces & condiments", "Sauce, pasta, spaghetti/marinara, ready-to-serve", 125, "1/2 cup"),
    ("Sauces & condiments", "Salad dressing, italian dressing, fat-free", 30, "2 Tbsp"),
    ("Sauces & condiments", "Salad dressing, french dressing, fat-free", 32, "2 Tbsp"),
    ("Sauces & condiments", "Salad Dressing, mayonnaise-like, fat-free", 16, "1 Tbsp"),
    ("Sauces & condiments", "Mustard, prepared, yellow", 5, "1 tsp"),
    ("Sauces & condiments", "Soup, chicken broth, less/reduced sodium, ready to serve", 240, "1 cup"),
    ("Scrub-clean produce", "Potatoes, russet, flesh and skin, raw", 213, "1 medium"),
    ("Scrub-clean produce", "Sweet potato, raw, unprepared", 130, "1 medium"),
    ("Scrub-clean produce", "Apples, raw, with skin", 182, "1 medium"),
    ("Scrub-clean produce", "Pears, raw", 178, "1 medium"),
    ("Scrub-clean produce", "Bananas, raw", 118, "1 medium"),
    ("Scrub-clean produce", "Oranges, raw, all commercial varieties", 140, "1 medium"),
    ("Scrub-clean produce", "Tomatoes, red, ripe, raw, year round average", 123, "1 medium"),
    ("Scrub-clean produce", "Cucumber, with peel, raw", 150, "1/2 large"),
    ("Scrub-clean produce", "Squash, summer, zucchini, includes skin, raw", 196, "1 medium"),
    ("Scrub-clean produce", "Carrots, raw", 61, "1 medium"),
    ("Scrub-clean produce", "Peppers, sweet, red, raw", 119, "1 medium"),
    ("Scrub-clean produce", "Onions, raw", 110, "1 medium"),
    ("Canned produce (allowed)", "Beans, snap, green, canned, regular pack, drained solids", 135, "1 cup drained"),
    ("Canned produce (allowed)", "Corn, sweet, yellow, canned, no salt added, solids and liquids", 128, "1/2 cup"),
    ("Canned produce (allowed)", "Peas, green, canned, drained solids, rinsed in tap water", 80, "1/2 cup"),
    ("Canned produce (allowed)", "Spinach, canned, regular pack, drained solids", 107, "1/2 cup"),
    ("Canned produce (allowed)", "Mushrooms, canned, drained solids", 78, "1/2 cup"),
    ("Canned produce (allowed)", "Tomatoes, crushed, canned", 121, "1/2 cup"),
    ("Canned produce (allowed)", "Peaches, canned, juice pack, solids and liquids", 124, "1/2 cup"),
    ("Canned produce (allowed)", "Tangerines, (mandarin oranges), canned, juice pack", 124, "1/2 cup"),
    ("Canned produce (allowed)", "Strawberries, canned, heavy syrup pack, solids and liquids", 127, "1/2 cup"),
    ("Canned produce (allowed)", "Blueberries, canned, light syrup, drained", 122, "1/2 cup"),
    ("Fats (for scale only)", "Oil, olive, salad or cooking", 4.5, "1 tsp"),
    ("Fats (for scale only)", "Avocados, raw, all commercial varieties", 30, "2 Tbsp mashed"),
]


def guide(by_desc, nut):
    rows = []
    for grp, d, g, lab in GUIDE:
        n = by_desc.get(d)
        if n is None:
            raise SystemExit(f"guide: unmatched {d}")
        v = nut.get(n, {})
        f = v.get("fat", 0) * g / 100
        rows.append(dict(group=grp, ndb=n, sr28_description=d, serving=lab, grams=g, fat_g=round(f, 3),
                         sat_g=round(v.get("sat", 0) * g / 100, 3), chol_mg=round(v.get("chol", 0) * g / 100),
                         protein_g=round(v.get("protein", 0) * g / 100, 1), kcal=round(v.get("kcal", 0) * g / 100),
                         pct_meal_budget=round(100 * f / MEAL_MAX_G), pct_snack_budget=round(100 * f / SNACK_MAX_G),
                         protein_per_g_fat=round(v.get("protein", 0) / v["fat"], 1) if v.get("fat") else None,
                         produce=produce_class(n), double_check=DOUBLE_CHECK.get(n, BORDERLINE.get(n, ""))))
    with open(REPO / "research" / "data" / "agent-B-v2-ingredients.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    L = ["# Agent B — v2 ingredient guide: what each food costs out of the fat budget", "",
         f"For the {UPDATE}: **a meal can use 3 g fat in total, and a snack, dessert or drink 1 g.**",
         "Each row shows the fat in one realistic serving as a share of those budgets. Values come from USDA SR28 for the",
         "exact grams shown: raw weight for meat and fish, dry weight for grains. A 120 % share means one serving alone goes over that budget.", "",
         "How to use it: pick one protein, one starch and as many low-fat produce items as you like, and add up the fat column.",
         "Lean white fish, egg whites, nonfat dairy and canned beans give the most protein per gram of fat. Chicken, turkey and",
         "pork tenderloin fit a meal only at about 3 oz. Oats, corn tortillas and bread are fine in a meal but cost a lot of a snack's budget.",
         "Ingredients marked ⚠️ are on the double-check list.", ""]
    for grp in dict.fromkeys(r["group"] for r in rows):
        L += [f"## {grp}", "", "| Food | Serving | Fat g | % of 3 g meal | % of 1 g snack | Sat g | Chol mg | Protein g | kcal | Protein g per g fat |",
              "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
        for r in rows:
            if r["group"] == grp:
                mk = " ⚠️" if r["double_check"] else ""
                L.append(f"| {r['sr28_description']} ({r['ndb']}){mk} | {r['serving']} | {r['fat_g']:.2f} | {r['pct_meal_budget']} % | "
                         f"{r['pct_snack_budget']} % | {r['sat_g']:.2f} | {r['chol_mg']} | {r['protein_g']} | {r['kcal']} | {r['protein_per_g_fat'] or '—'} |")
        L.append("")
    L += ["## Produce rule (user update)", "",
          "- **Allowed: scrub-clean whole produce.** " + ", ".join(sorted(set(SCRUB.values()))) + ".",
          "- **Allowed: canned fruit and vegetables, and pasteurized juices.**",
          "- **Not allowed: hard-to-clean produce, fresh or frozen.** " + ", ".join(sorted(set(NOT.values()))) +
          ". Use the canned or dried swaps in the reclassification file.",
          "- **Borderline: we allow these, but they are on the double-check list.** " + ", ".join(sorted(v.split(':')[0] for v in BORDERLINE.values())) + ".", ""]
    (RES / "agent-B-v2-ingredient-guide.md").write_text("\n".join(L))
    return rows


# ----------------------------------------------------------------------------- old recipes
RENAME = [("Crimini Mushroom", "Mushroom"), ("Crimini", "Mushroom"), ("Broccoli &", "Green Bean &"),
          ("Strawberry", "Canned-Strawberry"), ("Spinach", "Canned-Spinach")]
WITHDRAW = {"Smoky Crimini 'Jerky' Chips": "canned mushrooms are too soft and wet to bake into chips; B recommends withdrawing it"}

def reclassify(by_desc, nut):
    old = json.loads((REPO / "research" / "data" / "agent-B-recipes.json").read_text())
    old = [r for r in old if not r["group"].startswith("v2")]
    out = []
    for r in old:
        ndbs = [i["ndb"] for i in r["ingredients"]]
        bad, border, dc = flags(ndbs)
        ings = [(i["sr28_description"], i["grams"], i["household"]) for i in r["ingredients"]]
        per, _ = per_serving(ings, r["serves"], by_desc, nut)
        swapped, notes = [], []
        for i in r["ingredients"]:
            if i["ndb"] in SWAPS:
                d2, fac, note = SWAPS[i["ndb"]]
                swapped.append((d2, i["grams"] * fac, note))
                notes.append(f"{NOT[i['ndb']]} ({i['household']}) → {note}")
            else:
                swapped.append((i["sr28_description"], i["grams"], i["household"]))
        per2, _ = per_serving(swapped, r["serves"], by_desc, nut)
        status = "NEEDS SWAP" if bad else ("OK, double-check" if (border or dc) else "OK as written")
        out.append(dict(group=r["group"], name=r["name"], fat=max(per["fat"], per["screened"]), fat_after=max(per2["fat"], per2["screened"]), status=status,
                        swaps=notes, border=[t.split(":")[0] for _n, t in border], dc=[t.split(":")[0] for _n, t in dc]))
    cnt = {s: sum(1 for o in out if o["status"] == s) for s in ("OK as written", "OK, double-check", "NEEDS SWAP")}
    L = ["# Agent B — the 134 earlier B recipes under the new rules", "",
         f"Rules from the {UPDATE}. Every earlier B recipe was built for < 0.5 g fat, so **all 134 pass the new fat limits**,",
         "whether they count as a meal (≤ 3 g) or as a snack or dessert (≤ 1 g). Many are small portions that can now be scaled up or",
         "paired with a lean protein; see the ingredient guide. The only remaining issue is **produce that is hard to clean**.",
         "For those, the swap column gives an allowed canned or dried substitute and the fat after the swap.",
         "", "Swaps change only the ingredient: use the dried or canned item in the same method step. Fresh herbs become dried herbs",
         "at one third the weight, fresh mushrooms become canned, and spinach becomes canned spinach.",
         "The fat-after-swap number already includes the higher fat of dried herbs.", "",
         f"**Summary:** {cnt['OK as written']} OK as written · {cnt['OK, double-check']} OK but on the double-check list · "
         f"{cnt['NEEDS SWAP']} need a swap.", "",
         "| Group | Recipe | Fat g/serving now | After swap | Status | Swaps | Double-check |", "|---|---|---:|---:|---|---|---|"]
    for o in out:
        L.append(f"| {o['group']} | {o['name']} | {o['fat']:.3f} | {o['fat_after']:.3f} | {o['status']} | "
                 f"{'; '.join(o['swaps']) or '—'} | {', '.join(o['border'] + o['dc']) or '—'} |")
    (RES / "agent-B-v2-old-recipes-reclassified.md").write_text("\n".join(L) + "\n")
    remap = []
    for r, o in zip(old, out):
        if o["status"] != "NEEDS SWAP":
            continue
        ings, swaps = [], []
        for i in r["ingredients"]:
            if i["ndb"] in SWAPS:
                d2, fac, note = SWAPS[i["ndb"]]
                g2 = round(i["grams"] * fac, 1)
                swaps.append({"from_ndb": i["ndb"], "from": i["sr28_description"], "from_grams": i["grams"],
                              "to_ndb": by_desc[d2], "to": d2, "to_grams": g2, "note": note})
                ings.append({"ndb": by_desc[d2], "sr28_description": d2, "grams": g2,
                             "household": f"{note} (replaces {i['household']} {NOT[i['ndb']]})"})
            else:
                ings.append({k: i[k] for k in ("ndb", "sr28_description", "grams", "household")})
        name = r["name"]
        for a_, b_ in RENAME:
            name = name.replace(a_, b_)
        method = [f"v2 produce swap: {'; '.join(NOT[x['from_ndb']] + ' → ' + x['note'] for x in swaps)}. "
                  "Use the replacement wherever the steps below name the original. Drain canned items; add canned mushrooms, "
                  "spinach and green beans for the last 5 minutes of cooking; add dried herbs with the liquid so they soften."] + r["method"]
        remap.append({"replaces": r["name"], "name": name, "group": r["group"], "course": "snack",
                      "course_note": "≤ 1 g, so it passes as a meal or as a snack",
                      "serves": r["serves"], "serving": r["serving"], "fat_g_per_serving_before": round(o["fat"], 3),
                      "fat_g_per_serving_after": round(o["fat_after"], 3), "swaps": swaps,
                      "double_check": o["border"] + o["dc"], "withdraw_recommended": WITHDRAW.get(r["name"]),
                      "ingredients": ings, "method": method})
    (REPO / "research" / "data" / "agent-B-v2-remap.json").write_text(json.dumps(remap, indent=1, ensure_ascii=False))
    worst = max(o["fat_after"] for o in out)
    if worst > SNACK_MAX_G:
        raise SystemExit(f"an old recipe exceeds 1 g after swaps: {worst}")
    return out, cnt


def double_check_list(recs, old, gl):
    used = {}
    for r in recs:
        for n, t in r["border"] + r["dc"]:
            used.setdefault((n, t), []).append(r["name"])
    L = ["# Agent B — ingredients for the user to double-check", "",
         f"The {UPDATE} says: if an ingredient seems especially likely to be disallowed, use it anyway but list it for the user to check.",
         "These are B's candidates. Every recipe that uses one still meets the fat limits. Your care team decides.", "",
         "## Used in B's v2 recipes", "", "| Ingredient (NDB) | Why check | Used in |", "|---|---|---|"]
    for (n, t), names in sorted(used.items(), key=lambda kv: kv[0][1]):
        item, _, why = t.partition(":")
        L.append(f"| {item} ({n}) | {why.strip() or item} | {', '.join(names)} |")
    L += ["", "## Borderline produce (allowed on our reading of 'easy to scrub clean')", "", "| NDB | Item and reason |", "|---|---|"]
    L += [f"| {n} | {t} |" for n, t in BORDERLINE.items()]
    L += ["", "## Other allowed ingredients worth confirming", "", "| NDB | Item and reason |", "|---|---|"]
    L += [f"| {n} | {t} |" for n, t in DOUBLE_CHECK.items() if not any(k[0] == n for k in used)]
    L += ["", "## Not allowed (hard to scrub clean, or many-part produce per your 20:44Z decision)", "",
          ", ".join(sorted(set(NOT.values()))) + ".",
          "", "Canned peas, canned green beans, canned cherries and dry split peas are kept provisionally and flagged ⚠️ above, pending your confirmation. Raisins and dried cranberries are excluded as a conservative interim choice (your",
          "20:44Z message did not name dried fruit); say if they should come back. Also not allowed under your 18:14Z decisions:",
          "shellfish and other non-fish seafood, nuts and peanuts, sauerkraut, whole egg or yolk, and deli meat other than",
          "low-fat chicken or turkey.", ""]
    (RES / "agent-B-v2-double-check-list.md").write_text("\n".join(L))


def main() -> None:
    by_desc, nut = load_nutrients()
    recs = recipes_v2(by_desc, nut)
    (RES / "agent-B-v2-meals-and-snacks.md").write_text(render_recipes(recs))
    spec = [{"course": "meal" if r["kind"] == "meal" else "snack", "category": r["category"], "batch": r["batch"], **({"e_status": r["e_status"]} if r.get("e_status") else {}), "kind": r["kind"], "name": r["name"], "serves": r["serves"], "serving": r["serving"],
             "fat_g_per_serving": round(r["per"]["fat"], 3), "fat_g_screened": round(r["per"]["screened"], 3), "limit_g": r["limit"],
             "per_serving": {k: round(v, 2) for k, v in r["per"].items()},
             "double_check": [t for _n, t in r["border"] + r["dc"]],
             "ingredients": [{"ndb": n, "sr28_description": d, "grams": g, "household": h, "fat_g": round(f, 3)}
                             for n, d, g, h, f in r["rows"]], "method": r["method"]} for r in recs]
    (REPO / "research" / "data" / "agent-B-v2-recipes.json").write_text(json.dumps(spec, indent=1, ensure_ascii=False))
    gl = guide(by_desc, nut)
    old, cnt = reclassify(by_desc, nut)
    double_check_list(recs, old, gl)
    meals = [r for r in recs if r["kind"] == "meal"]
    snacks = [r for r in recs if r["kind"] != "meal"]
    print(f"v2: {len(meals)} meals (max screened {max(r['per']['screened'] for r in meals):.3f} g), {len(snacks)} snacks/desserts/drinks "
          f"(max screened {max(r['per']['screened'] for r in snacks):.3f} g); guide {len(gl)} items; old recipes {cnt}")


if __name__ == "__main__":
    main()
