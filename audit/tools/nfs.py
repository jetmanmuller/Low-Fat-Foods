"""
Neutropenic food-safety screen (NFS) — added after the #User update (chemotherapy-induced neutropenia).

Every ingredient has a class (audit/data/neutropenic_ingredient_class.csv). Every recipe needs to know which
ingredients are eaten WITHOUT being heated after they are added ("raw"). That comes from:
  1. audit/specs/neutropenic_handling.json — manual, authoritative (E-confirmed; built with Agent B's review), or
  2. an automatic first pass over the method text (provisional, conservative).

Recipe verdicts:
  N-OK         nothing eaten raw except SHELF / PRECOOKED items; no OUT items; not a frozen-uncooked blend
  N-CARE-TEAM  the only raw items are PEEL or WASHED-RAW produce — only if the care team allows washed raw produce
  N-HOLD       anything raw from COOK / NEVER-RAW, any OUT item, any frozen-uncooked fruit blend, or unknown class

This is a risk screen, not a clinical clearance: the patient's oncology team's rules override it.
"""
import csv
import glob
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLASS_CSV = os.path.join(ROOT, "data", "neutropenic_ingredient_class.csv")
HANDLING_DIR = os.path.join(ROOT, "specs", "neutropenic")

RAW_OK = {"SHELF", "PRECOOKED", "SHELF-COND"}
RAW_CARE = {"PEEL", "WASHED-RAW"}
RAW_HOLD = {"COOK", "NEVER-RAW"}

HEAT = re.compile(r"\b(simmer|boil|bak(e|ed|ing)|roast|steam|cook|microwav|saut[eé]|heat|poach|blanch|grill|"
                  r"stir-fr|scrambl|broil|\bchar\b|toast|brown|wilt|reduce|dehydrat|dry at|until (tender|soft|thick))",
                  re.I)
NO_HEAT_CUE = re.compile(r"off the heat|top (each|with|it)|garnish|sprinkle|serve (with|over|on)|finish(ed)? with|"
                         r"after (cooking|heating)|stir(red)? in at the end|at the end|once cool|when cool|"
                         r"\bchill(ed)?\b|cool,? then|cold\b|dust with|drizzle", re.I)
FROZEN_BLEND = re.compile(r"\bfreez|\bfrozen\b", re.I)

_CLASS = None
_HANDLING = None


def classes():
    global _CLASS
    if _CLASS is None:
        _CLASS = {}
        with open(CLASS_CSV, newline="") as f:
            for row in csv.DictReader(f):
                _CLASS[row["ndb"]] = (row["nfs_class"], row["note"])
    return _CLASS


def handling():
    global _HANDLING
    if _HANDLING is None:
        _HANDLING = {}
        for path in sorted(glob.glob(os.path.join(HANDLING_DIR, "*.json"))):
            with open(path, encoding="utf-8") as fh:
                data = json.load(fh)
            for slug, entry in data.items():
                if slug in _HANDLING:
                    raise ValueError(f"duplicate neutropenic handling entry {slug} ({path})")
                entry = dict(entry)
                entry["_file"] = os.path.basename(path)
                _HANDLING[slug] = entry
    return _HANDLING


def _keywords(ing, desc):
    words = set()
    d = desc.lower()
    head = d.split(",")[0]
    if head in ("spices", "beverages", "sauce", "cereals", "tomato products", "leavening agents", "syrups", "sugars"):
        head = d.split(",")[1] if "," in d else head
    for w in re.findall(r"[a-z]{3,}", head):
        words.add(w.rstrip("s"))
    special = {"coriander": "cilantro", "onions": "onion", "spring": "scallion", "dill": "dill", "spearmint": "mint",
               "mung": "sprout", "pak-choi": "bok choy"}
    for k, v in special.items():
        if k in d:
            words.add(v)
    if "lime juice" in d:
        words |= {"lime"}
    if "lemon juice" in d:
        words |= {"lemon"}
    if "lemon peel" in d or "orange peel" in d:
        words |= {"zest", "peel"}
    t = ing.text.lower()
    for w in ("cilantro", "parsley", "basil", "mint", "dill", "chive", "scallion", "lime", "lemon", "orange",
              "berr", "strawberr", "blueberr", "raspberr", "cranberr", "melon", "watermelon", "cantaloupe",
              "honeydew", "grape", "banana", "mango", "pineapple", "apple", "pear", "peach", "tomato",
              "cucumber", "carrot", "cabbage", "spinach", "pepper", "jalape", "onion", "garlic", "ginger",
              "radish", "mushroom", "sprout", "cinnamon", "paprika", "yogurt", "zest", "egg white", "whites"):
        if w in t:
            words.add(w)
    words.discard("raw")
    return {w for w in words if len(w) >= 3}


def auto_raw(recipe, usda):
    """Conservative first pass. Returns (raw_ndbs, post_cook_ndbs, frozen_uncooked, reasons)."""
    steps = [s for s in recipe.steps]
    heat_idx = [i for i, s in enumerate(steps) if HEAT.search(s)]
    any_heat = bool(heat_idx)
    last_heat = max(heat_idx) if heat_idx else -1
    raw, post, reasons = set(), set(), []
    for ing in recipe.ingredients:
        desc = usda[ing.ndb]["desc"]
        cls = classes().get(ing.ndb, ("UNKNOWN", ""))[0]
        if cls in RAW_OK:
            continue
        if "stirred in at the end" in ing.text.lower() or "garnish" in ing.text.lower():
            raw.add(ing.ndb)
            post.add(ing.ndb)
            continue
        if not any_heat:
            raw.add(ing.ndb)
            continue
        kws = _keywords(ing, desc)
        mentions = [i for i, s in enumerate(steps) if any(k in s.lower() for k in kws)]
        if not mentions:
            # unmentioned: cooked only if a heated step refers to everything / all ingredients
            if any(re.search(r"\b(everything|all (the )?ingredients|all of it|the vegetables|these)\b", steps[i], re.I)
                   for i in heat_idx):
                continue
            raw.add(ing.ndb)
            reasons.append(f"{ing.text}: not named in the method")
            continue
        first = mentions[0]
        s = steps[first]
        heated_here = bool(HEAT.search(s)) and not NO_HEAT_CUE.search(s)
        heated_later = any(i > first for i in heat_idx)
        if heated_here or heated_later:
            # mentioned in a step that heats it or before a later heating step
            if first > last_heat or (NO_HEAT_CUE.search(s) and not heated_later):
                raw.add(ing.ndb)
                post.add(ing.ndb)
            continue
        raw.add(ing.ndb)
        if first > last_heat:
            post.add(ing.ndb)
    frozen = bool(FROZEN_BLEND.search(" ".join(steps))) and not any(
        re.search(r"\b(simmer|boil|bake|cook|poach|heat)\b", steps[i], re.I) for i in heat_idx)
    if recipe.category == "desserts" and re.search(r"pop|ice|sorbet|granita|whip|nice cream|bark|slush",
                                                   recipe.title, re.I) and frozen:
        reasons.append("frozen-uncooked blend")
    return raw, post, frozen, reasons


def screen(recipe, usda):
    """Returns dict(verdict, source, raw=[(ndb, text, class, note)], frozen, reasons)."""
    man = handling().get(recipe.slug)
    if man:
        raw = set(man.get("raw_ndbs", []))
        post = set(man.get("post_cook_additions", []))
        frozen = bool(man.get("frozen_uncooked", False))
        source = "manual (" + man.get("reviewed_by", "E") + ")"
        reasons = list(man.get("notes", [])) if isinstance(man.get("notes"), list) else (
            [man["notes"]] if man.get("notes") else [])
    else:
        raw, post, frozen, reasons = auto_raw(recipe, usda)
        source = "automatic first pass (provisional — pending manual review)"
    items, worst, care_reason = [], "N-OK", None
    rank = {"N-OK": 0, "N-CARE-TEAM": 1, "N-HOLD": 2}
    for ing in recipe.ingredients:
        cls, note = classes().get(ing.ndb, ("UNKNOWN", "not yet classified"))
        if cls == "OUT":
            items.append((ing.ndb, ing.text, cls, note, "OUT"))
            worst = "N-HOLD"
            continue
        if ing.ndb not in raw:
            continue
        if cls in RAW_OK:
            continue
        v = "N-CARE-TEAM" if cls in RAW_CARE else "N-HOLD"
        items.append((ing.ndb, ing.text, cls, note, "raw" + (" (added after cooking)" if ing.ndb in post else "")))
        if rank[v] > rank[worst]:
            worst = v
    if man and man.get("care_team") and worst == "N-OK":
        worst = "N-CARE-TEAM"
        reasons.append(man["care_team"])
        care_reason = man.get("care_team_headline", man["care_team"])
    if frozen:
        worst = "N-HOLD"
        reasons.append("Frozen, uncooked fruit/dairy blend — freezing does not kill pathogens.")
    if not man:
        auto = worst
        worst = "N-HOLD"
        reasons.insert(0, f"Not yet manually reviewed for neutropenia (automatic first pass suggests {auto}); "
                          f"on hold until E confirms the cooking of every ingredient.")
    return {"verdict": worst, "source": source, "items": items, "frozen": frozen, "reasons": reasons,
            "manual": bool(man), "care_reason": care_reason}


BADGE = {
    "N-OK": "✅ **N-OK (preliminary)** — every fresh ingredient is cooked in the method, or is a sealed canned/pasteurized "
            "product; no concern identified under the stated handling. Still needs the care team's approval",
    "N-CARE-TEAM": "🟠 **N-CARE-TEAM** — contains washed and peeled raw produce; only if the care team allows raw produce",
    "N-HOLD": "⛔ **N-HOLD** — do not use during neutropenia as written",
}

def badge(ns):
    """Headline verdict. A care-team flag without raw produce shows its own reason instead of the produce wording."""
    if ns["verdict"] == "N-CARE-TEAM" and ns.get("care_reason") and not ns["items"]:
        return f"🟠 **N-CARE-TEAM** — {ns['care_reason'].rstrip('.')}; only with the care team's approval"
    return BADGE[ns["verdict"]]


HOLD_BANNER = ("> ⛔ **NEUTROPENIA HOLD (#User update, 2026-12-02).** The person this project serves has "
               "chemotherapy-induced neutropenia. Every recipe here passed a *fat* screen, but **no recipe is cleared "
               "for this patient** until their oncology care team approves it. The neutropenic food-safety screen (NFS) "
               "below is a preliminary risk screen by Agent E, cross-checked against Agent B's independent review ([`audit/NFS_CROSSCHECK.md`]({rel}audit/NFS_CROSSCHECK.md)). It is **not** a clinical clearance or a safety guarantee. "
               "Centers' rules differ, and the care team's rules override ours. Also ask the care team whether an "
               "ultra-low-fat diet meets calorie, protein and essential-fat needs during treatment. "
               "See [`audit/NEUTROPENIC_STANDARD.md`]({rel}audit/NEUTROPENIC_STANDARD.md).")

# Handling rules shown on every page whose recipe uses the ingredient (by NDB or class).
def _rice_ndbs():
    out = set()
    path = os.path.join(ROOT, "data", "usda_sr28_fat.csv")
    with open(path, newline="", encoding="utf-8") as fh:
        for row in csv.reader(fh):
            if row and row[1].startswith("Rice, "):
                out.add(row[0])
    return out


RICE_NDBS = _rice_ndbs()

HANDLING = [
    (lambda n, c: n in RICE_NDBS, "**Rice:** cook it fresh and eat it hot (NCI favors freshly cooked rice during treatment). Cooked rice can grow *Bacillus cereus* if it sits warm, so cool any leftover rice fast, refrigerate it within 1 hour, eat it within 1 day, and reheat it only once, until steaming hot (165 °F)."),
    (lambda n, c: n == "01124", "**Egg whites:** use whites labelled pasteurized (carton or pasteurized shell eggs) and cook until firm and 160 °F (71 °C), checked with a food thermometer where the food is thick enough. No raw batter or meringue tasting."),
    (lambda n, c: n[:2] == "05" and c == "COOK", "**Raw poultry:** keep it cold and separate from other foods, on its own board; don't rinse it; cook to 165 °F (74 °C) checked with a food thermometer; wash hands, board and knife with hot soapy water afterwards."),
    (lambda n, c: n[:2] == "15" and c == "COOK", "**Raw fish:** keep it cold and separate; cook to 145 °F (63 °C), until opaque and it flakes with a fork (shellfish is not allowed: user decision, 18:14Z). **If the fish is mixed with egg or egg white** (fish cakes, fish balls), cook the mixture to 160 °F (71 °C) in the center instead (D78). Wash hands, tools and the thermometer probe after raw contact."),
    (lambda n, c: n[:2] in ("13", "23") and c == "COOK", "**Raw beef:** keep it cold and separate, on its own board; cook whole cuts and strips to 145 °F (63 °C) and rest 3 minutes (ground beef to 160 °F), checked with a food thermometer; wash hands, board, knife and probe afterwards."),
    (lambda n, c: n == "10060", "**Raw pork:** keep it cold and separate; cook to 145 °F (63 °C) and rest 3 minutes; wash hands and tools afterwards."),
    (lambda n, c: n[:2] == "07", "**Deli turkey or chicken:** use only low-fat chicken or turkey deli meat (user decision, 18:14Z), from a sealed package within date. Heat it until steaming hot, 165 °F (74 °C), right before eating; many neutropenic diets do not allow cold deli meats."),
    (lambda n, c: n == "15121", "**Canned tuna:** intact, undented can; heat it through in the dish; refrigerate any opened leftovers in a covered container and use within 2 days."),
    (lambda n, c: n == "01123", "**Whole egg:** pasteurized eggs are preferred; cook or bake until the dish reaches 160 °F (71 °C) and no runny egg remains."),
    (lambda n, c: n == "16427", "**Tofu:** buy sealed, pasteurized tofu; cook it until steaming hot."),
    (lambda n, c: n[:2] == "12", "**Nuts:** use roasted, shelled nuts from a sealed package and cook or bake them into the dish, not sprinkled on raw afterwards."),
    (lambda n, c: n == "11439", "**Sauerkraut:** audited as canned (heat-processed) sauerkraut. Refrigerated raw or live-culture sauerkraut is a different product; ask the care team before using it (it is on the double-check list)."),
    (lambda n, c: n == "19296", "**Honey:** this recipe was audited with commercially pasteurized honey (check the label). Whether raw or unpasteurized honey is acceptable is a question for the care team (it is on the user's double-check list), so use pasteurized honey unless they say otherwise."),
    (lambda n, c: n in ("01085", "01118", "01314", "01097", "01014", "01256", "01180", "19867", "01186", "42304", "19235"), "**Dairy:** buy only if the label says pasteurized (or made from pasteurized milk); sealed, within date, kept at ≤ 40 °F. Ask the care team about live-culture yogurt (policies differ)."),
    (lambda n, c: n in ("09153", "09161", "09209", "09207", "09016", "09130", "09273", "11886", "43382"), "**Juice:** buy only juice labelled pasteurized, or shelf-stable canned or bottled juice, sealed and within date (refrigerate after opening). Never fresh-squeezed, unpasteurized, or fresh cider. Citrus can sting mouth sores; grapefruit interacts with some drugs."),
    (lambda n, c: n in ("09156", "09216"), "**Citrus zest:** the zest is the fruit's outer skin, so scrub the whole lemon or orange under running water with a clean brush and dry it before zesting (B26). Use an unbruised fruit."),
    (lambda n, c: n in ("11109", "11112"), "**Cabbage (A103):** throw away the outer leaves, separate the leaves (or quarter the head and fan the layers apart), and rinse each leaf under running water, rubbing it with clean hands, before cutting. Whether this counts as 'easy to scrub' is a question on the double-check list. Rinsing lowers germs but doesn't remove them all, and the cabbage is cooked in every recipe."),
    (lambda n, c: n == "11291", "**Scallions (A103):** remove the outer layer and root, then rinse the bulb and the hollow green tops under running water, rubbing them with clean hands. Whether this counts as 'easy to scrub' is on the double-check list."),
    (lambda n, c: n == "11011", "**Asparagus (A103):** snap off the woody ends, scrub the stalks, and swish the tips under running water. Whether the tips count as 'easy to scrub' is on the double-check list; the asparagus is cooked."),
    (lambda n, c: n == "14209", "**Coffee:** brew it through a paper filter (drip or pour-over). Unfiltered coffee (French press, boiled, Turkish, espresso-style) keeps coffee oils that can raise LDL cholesterol, decaf included (D62). This is on the double-check list."),
    (lambda n, c: n == "09160", "**Home-squeezed lime juice:** scrub the lime before cutting and squeeze it right before cooking, so the juice is simmered in the dish. Bottled pasteurized lime juice is the safer swap, but it has a different fat value (09161) and needs a new count. This is on the double-check list."),
    (lambda n, c: c == "PRECOOKED", "**Cooked grains, beans, potatoes:** cook fresh; chill leftovers within 2 hours (1 hour above 90 °F); use within 2 days; reheat once to 165 °F."),
    (lambda n, c: n in ("14411", "14429"), "**Water and ice:** local tap water is approved (user decision, 20:44Z). Follow any local boil-water notice."),
    (lambda n, c: c in ("PEEL", "WASHED-RAW", "NEVER-RAW", "COOK") and n[:2] in ("09", "11"), "**Fresh produce:** choose whole, unbruised produce (no pre-cut or deli produce); scrub it under running water before peeling or cutting; use clean boards and knives."),
]


def handling_lines(recipe):
    out = []
    C = classes()
    for test, line in HANDLING:
        if any(test(i.ndb, C.get(i.ndb, ("?", ""))[0]) for i in recipe.ingredients):
            out.append(line)
    ns = {i.ndb for i in recipe.ingredients}
    if "01124" in ns and any(n[:2] == "05" and C.get(n, ("?", ""))[0] == "COOK" for n in ns):
        out.append("**Egg white and raw poultry together (D85):** if the egg white is mixed into the poultry (a meatloaf, "
                   "patty or coating), the higher temperature applies: the whole mixture must reach **165 °F (74 °C)**, "
                   "not 160 °F.")
    return out
