#!/usr/bin/env python3
"""
Convert another agent's machine-readable recipe JSON into an audit spec file (audit/specs/*.py).

The generated file is a *starting point*: Agent E then reviews every line (NDB match, food state,
hidden banned ingredients, label conditions) before it is committed. The audit engine re-derives
every fat value from the USDA table — the per-100 g numbers in the source JSON are ignored.

Usage:
  git show <ref>:<path.json> > /tmp/in.json
  python3 audit/tools/import_swarm_json.py --format B --origin "Agent B (B3)" --source "..." \
      --map map.json /tmp/in.json > audit/specs/batchNN_x.py
"""
import argparse
import json

import re
import sys


def _load(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)

# Label conditions the auditor requires whenever these USDA foods are used.
DEFAULT_LABELS = {
    "01085": "fat free / skim, 0 g total fat",
    "01118": "plain nonfat (skim) yogurt, 0 g fat; ingredients only cultured nonfat milk (+ pectin/cultures)",
    "01180": "fat-free sour cream, 0 g fat (prefer brands without 'cream' in the ingredient list)",
    "01172": "pasteurized liquid/frozen 100% egg whites (carton) — never whole eggs",
    "01124": "100% egg whites — never whole eggs or yolk",
    "06164": "jarred salsa, 0 g fat, no oil in ingredient list",
    "06971": "fish-free (vegan) Worcestershire only — regular Worcestershire contains anchovies",
    "16172": "must say FAT FREE; no lard/oil in ingredient list",
    "11885": "no-salt-added canned tomatoes, 0 g fat, no oil",
    "11537": "canned tomatoes with green chilies, 0 g fat, no oil",
    "11546": "no-salt-added tomato paste, 0 g fat, no oil",
    "11693": "canned crushed tomatoes, 0 g fat, no oil",
    "11935": "ketchup, 0 g fat",
    "11945": "sweet pickle relish, 0 g fat, no oil",
    "02046": "prepared yellow mustard (mustard seed is fatty — measure it)",
    "18088": "angel food mix whose ingredient list has no oil/shortening",
    "19175": "sugar-free gelatin mix, 0 g fat",
    "16082": "pure mung-bean (cellophane) noodles; no oil",
    "08020": "plain corn flakes (not frosted/with nuts)",
    "20115": "plain soba noodles, 0 g fat on the label; cooked in water only",
    "01014": "NONFAT (fat-free) cottage cheese, 0 g fat — 1% cottage cheese is about 1 g fat/100 g",
    "43382": "100% unsweetened cranberry juice, 0 g fat",
    "09016": "100% apple juice, 0 g fat",
    "20029": "plain refined couscous cooked in water only (no oil, not a seasoned mix); weigh AFTER cooking",
    "20066": "plain enriched (refined) semolina; weigh DRY",
    "19867": "fat-free vanilla ice cream: label 0 g fat; ingredients start with skim/nonfat milk; no cream, oil or mono- and diglycerides",
    "01097": "evaporated FAT-FREE (skim) milk, 0 g fat",
    "19116": "plain marshmallows, 0 g fat",
    "11549": "canned tomato sauce, 0 g fat, no oil",
    "16424": "low-sodium soy sauce, 0 g fat, no sesame oil",
    "08511": "original plain Malt-O-Meal, 0 g fat",
    "09238": "peaches packed in 100% juice, 0 g fat",
    "09268": "pineapple packed in 100% juice, 0 g fat",
    "09254": "pears packed in 100% juice, 0 g fat",
}


# USDA entries whose 0.00 fat is a database value, not a guarantee: audit with a conservative proxy.
PROXY = {
    "01226": ("01124", "fresh egg white"),
    "01172": ("01124", "fresh egg white"),
}


def slugify(name):
    s = name.lower()
    s = re.sub(r"\(.*?\)", "", s)
    s = s.replace("&", "and").replace("'", "")
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s[:60].strip("-")


def q(x):
    return json.dumps(x, ensure_ascii=False)


UNIT_WORDS = {"cup", "cups", "tbsp", "tsp", "tablespoon", "tablespoons", "teaspoon", "teaspoons", "oz", "lb",
              "g", "ml", "pinch", "dash", "large", "medium", "small", "whole", "chopped", "sliced", "diced",
              "minced", "grated", "shredded", "packed", "crushed", "cubes", "cube", "pieces", "piece", "strips",
              "about", "approx", "of", "or", "and", "to", "a", "an", "fresh", "raw", "cooked", "can", "cans",
              "fl", "leaf", "leaves", "cloves", "clove", "sprigs", "sprig", "halves", "rings", "chunks", "coarsely",
              "finely", "thinly", "loosely", "mashed", "dry", "juiced", "zest", "pepper"}


def short_desc(desc):
    parts = [p.strip() for p in desc.split(",")]
    if parts[0].lower() in ("spices", "beverages", "tomato products", "sauce", "cereals") and len(parts) > 1:
        parts = parts[1:]
    return ", ".join(parts[:2]).lower()


def needs_desc(house, desc=""):
    words = re.findall(r"[A-Za-z]+", house.lower())
    if not [w for w in words if w not in UNIT_WORDS]:
        return True
    # USDA head noun (e.g. "Tomatoes", "Vinegar", "Spices, cumin") should appear in the household text
    head = desc.split(",")[0].strip().lower()
    if head in ("spices", "beverages", "tomato products", "sauce", "cereals") and "," in desc:
        head = desc.split(",")[1].strip().lower()
    head = re.sub(r"[^a-z]", "", head.split()[0])[:5] if head else ""
    return bool(head) and head not in house.lower()


def fmt_num(x):
    return f"{x:g}"


def records(data, fmt):
    if fmt == "B":
        for r in data:
            yield dict(name=r["name"], servings=r["serves"], serving=r.get("serving", ""),
                       method=r.get("method", []),
                       ings=[(i["ndb"], i["grams"], i.get("household", ""), i.get("sr28_description", ""))
                             for i in r["ingredients"]])
    elif fmt == "C":
        for r in data["recipes"]:
            yield dict(name=r["name"], id=r.get("id", ""), servings=r["servings"],
                       serving=r.get("serving", "1 portion (whole recipe)"),
                       method=r.get("method", []) if isinstance(r.get("method"), list) else
                       ([r["method"]] if r.get("method") else []),
                       ings=[(i["ndb_no"], i["grams"], i.get("household", ""), i.get("description", ""))
                             for i in r["ingredients"]])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("json")
    ap.add_argument("--format", choices=["B", "C"], required=True)
    ap.add_argument("--origin", required=True)
    ap.add_argument("--source", default="")
    ap.add_argument("--map", help="JSON {recipe name: {slug, category, skip, title}}")
    a = ap.parse_args()
    data = _load(a.json)
    mp = _load(a.map) if a.map else {}
    out = [f'"""Auto-imported from {a.origin} JSON ({a.source}) by audit/tools/import_swarm_json.py,',
           'then reviewed by Agent E. Fat values are re-derived from USDA by the engine."""', "",
           "RECIPES = ["]
    for r in records(data, a.format):
        m = mp.get(r["name"], {})
        if m.get("skip"):
            out.append(f"    # SKIPPED {q(r['name'])}: {m['skip']}")
            continue
        slug = m.get("slug") or slugify(r["name"])
        cat = m.get("category", "mains")
        title = m.get("title", r["name"])
        origin = a.origin + (f", {r['id']}" if r.get("id") else "")
        out.append("    Recipe(")
        out.append(f"        slug={q(slug)}, title={q(title)},")
        out.append(f"        category={q(cat)}, servings={r['servings']}, serving_desc={q(r['serving'])},")
        out.append(f"        origin={q(origin)}, source_url={q(a.source)},")
        out.append("        ingredients=[")
        for ndb, grams, house, desc in r["ings"]:
            if ndb in m.get("grams", {}):
                new = m["grams"][ndb]
                house = m.get("household", {}).get(ndb, house)
                grams = new
            proxy = PROXY.get(ndb)
            if proxy:
                house = (house or desc) + f" — audited with USDA {proxy[0]} {proxy[1]} as a conservative proxy"
                ndb = proxy[0]
            if house and not needs_desc(house, desc):
                text = f"{house} ({fmt_num(grams)} g)"
            elif house:
                text = f"{house} {short_desc(desc)} ({fmt_num(grams)} g)"
            else:
                text = f"{fmt_num(grams)} g {short_desc(desc)}"
            lab = DEFAULT_LABELS.get(ndb, "")
            extra = f", label={q(lab)}" if lab else ""
            out.append(f"            I({q(text)}, {q(ndb)}, {fmt_num(grams)}{extra}),")
        out.append("        ],")
        steps = [st for st in r["method"] if not any(k in st for k in m.get("drop_steps_containing", []))]
        steps += m.get("add_steps", [])
        out.append(f"        steps={q(steps)},")
        if m.get("changes"):
            out.append(f"        changes={q(m['changes'])},")
        if m.get("notes"):
            out.append(f"        notes={q(m['notes'])},")
        out.append("    ),")
    out.append("]")
    print("\n".join(out))


if __name__ == "__main__":
    sys.exit(main())
