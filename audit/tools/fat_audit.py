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
# Spec model
# ---------------------------------------------------------------------------
@dataclass
class I:  # noqa: E742  (short name keeps spec files readable)
    text: str            # what the cook reads, e.g. "1 cup fat-free (skim) milk"
    ndb: str             # USDA SR28 NDB number (5 digits)
    grams: float         # grams of this ingredient in the WHOLE batch
    label: str = ""      # label / purchasing condition the auditor requires
    banned: str = ""     # non-empty => hard-ban reason (auto reject)

    def row(self):
        u = usda()[self.ndb]
        fat = (u["fat"] or 0.0) * self.grams / 100.0
        sat = (u["sat"] or 0.0) * self.grams / 100.0
        chol = (u["chol"] or 0.0) * self.grams / 100.0
        return u, fat, sat, chol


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
    def totals(self):
        fat = sat = chol = grams = 0.0
        for ing in self.ingredients:
            _, f, s, c = ing.row()
            fat += f
            sat += s
            chol += c
            grams += ing.grams
        n = float(self.servings)
        return {
            "batch_fat": fat, "batch_sat": sat, "batch_chol": chol, "batch_g": grams,
            "fat": fat / n, "sat": sat / n, "chol": chol / n, "g": grams / n,
        }

    def banned(self):
        return [(i.text, i.banned) for i in self.ingredients if i.banned]

    def verdict(self):
        t = self.totals()
        if self.banned():
            return "REJECT"
        if t["fat"] < TRACE_LIMIT:
            return "TRACE"
        if t["fat"] < PASS_LIMIT:
            return "FAT-FREE"
        return "REJECT"


# ---------------------------------------------------------------------------
# Loading specs
# ---------------------------------------------------------------------------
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
    return f"{x:.{nd}f}"


def badge(v):
    return {"TRACE": "🟢 **TRACE** (< 0.10 g fat/serving)",
            "FAT-FREE": "🟡 **FAT-FREE** (< 0.50 g fat/serving)",
            "REJECT": "🔴 **REJECTED**"}[v]


def ingredient_table(r: Recipe):
    lines = [
        "| Ingredient (as you measure it) | Grams in batch | USDA SR28 match (NDB) | Fat g/100 g | Fat in batch (g) |",
        "|---|---:|---|---:|---:|",
    ]
    for ing in r.ingredients:
        u, f, _, _ = ing.row()
        flag = " ⛔" if ing.banned else ""
        lines.append(
            f"| {ing.text}{flag} | {g(ing.grams, 1)} | {u['desc']} (`{ing.ndb}`) | "
            f"{g(u['fat'] or 0.0)} | {g(f, 3)} |")
    t = r.totals()
    lines.append(f"| **Whole batch** | **{g(t['batch_g'], 0)}** | | | **{g(t['batch_fat'], 3)}** |")
    lines.append(f"| **Per serving (÷ {g(r.servings, 0) if float(r.servings).is_integer() else r.servings})** "
                 f"| **≈ {g(t['g'], 0)}** | | | **{g(t['fat'], 3)}** |")
    return "\n".join(lines)


def top_contributors(r: Recipe, k=3):
    rows = []
    for ing in r.ingredients:
        _, f, _, _ = ing.row()
        rows.append((f, ing.text))
    rows.sort(reverse=True)
    tot = sum(f for f, _ in rows) or 1.0
    return ", ".join(f"{t.split(',')[0]} ({100*f/tot:.0f}%)" for f, t in rows[:k] if f > 0)


DISCLAIMER = (
    "> **What this audit does and does not prove.** Fat values are computed from USDA SR28 "
    "per-100 g data multiplied by the gram weight of each ingredient. They are *estimates of "
    "real fat*, not chemical proof of zero — virtually every whole food contains a trace of "
    "natural fat. The pass line (< 0.5 g per serving) is the FDA definition of “fat free” "
    "(21 CFR 101.62). Brands vary: buy products whose label says **0 g total fat** *and* whose "
    "ingredient list contains **no oil, butter, cream, egg yolk, nuts, seeds, coconut, cocoa "
    "or chocolate**. This is not medical advice — very high cholesterol needs a clinician; "
    "the AHA advises limiting saturated fat rather than eliminating all fat."
)


def render_recipe(r: Recipe):
    t = r.totals()
    v = r.verdict()
    out = [f"# {r.title}", ""]
    out.append(f"{badge(v)} — computed **{g(t['fat'], 2)} g total fat** per serving "
               f"· saturated fat {g(t['sat'], 2)} g · cholesterol {g(t['chol'], 1)} mg")
    out.append("")
    if t["fat"] >= NEAR_LIMIT and v != "REJECT":
        out.append("> ⚠️ **Near the limit** — measure portions and do not add extras; "
                   "a bigger portion or an extra topping can push this over 0.5 g.")
        out.append("")
    if r.summary:
        out += [r.summary, ""]
    out += [
        "| | |", "|---|---|",
        f"| **Category** | {CATEGORY_TITLES.get(r.category, r.category)} |",
        f"| **Servings** | {r.servings} — {r.serving_desc} |",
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
    out += ["", "## Fat audit (USDA SR28, line by line)", "", ingredient_table(r), "", DISCLAIMER, ""]
    return "\n".join(out)


def render_index(approved):
    out = [
        "# Approved Fat-Free Recipes",
        "",
        "Every recipe in this folder passed **Agent E's fat audit**: no hard-banned ingredient and "
        "a **computed** total fat of **< 0.5 g per serving**, recalculated line by line from USDA "
        "SR28 data (not from rounded “0 g” labels). See [`../audit/AUDIT_STANDARD.md`](../audit/AUDIT_STANDARD.md).",
        "",
        "- 🟢 **TRACE** — computed < 0.10 g fat per serving (the leanest tier)",
        "- 🟡 **FAT-FREE** — computed < 0.50 g fat per serving (FDA “fat free” level)",
        "- ⚠️ — 0.40 g or more: measure portions carefully",
        "",
        f"**{len(approved)} approved recipes.**",
        "",
    ]
    for cat, title in CATEGORY_TITLES.items():
        rs = sorted([r for r in approved if r.category == cat], key=lambda r: r.totals()["fat"])
        if not rs:
            continue
        out += [f"## {title}", "", "| Recipe | Tier | Fat / serving | Sat fat | Serving | Proposed by |",
                "|---|---|---:|---:|---|---|"]
        for r in rs:
            t = r.totals()
            v = r.verdict()
            tier = "🟢 TRACE" if v == "TRACE" else "🟡 FAT-FREE"
            warn = " ⚠️" if t["fat"] >= NEAR_LIMIT else ""
            out.append(f"| [{r.title}]({cat}/{r.slug}.md) | {tier} | {g(t['fat'])} g{warn} | "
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
        icon = {"TRACE": "🟢", "FAT-FREE": "🟡", "REJECT": "🔴"}[v]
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
        rows.append((u["fat"] or 0.0, ndb, u, len(titles)))
    rows.sort()
    out = [
        "# Ingredient Registry (auto-generated)",
        "",
        "Every USDA SR28 food used in at least one **approved** recipe, ranked from leanest to fattiest "
        "per 100 g. For the hand-curated green/amber/red ingredient lists see "
        "[INGREDIENT_GUIDE.md](INGREDIENT_GUIDE.md).",
        "",
        "| Fat g/100 g | Sat g/100 g | USDA SR28 food | NDB | Used in # approved recipes |",
        "|---:|---:|---|---|---:|",
    ]
    for fat, ndb, u, n in rows:
        out.append(f"| {g(fat)} | {g(u['sat'] or 0.0, 3)} | {u['desc']} | `{ndb}` | {n} |")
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
    bad = [r for r in approved if r.verdict() == "REJECT"]
    slugs = [r.slug for r in approved]
    dup = {s for s in slugs if slugs.count(s) > 1}
    for r in sorted(approved + rejected, key=lambda r: r.totals()["fat"]):
        t = r.totals()
        print(f"{r.verdict():9s} {t['fat']:.3f} g/serv  {r.title}  [{r._batch}]")
    if bad or dup:
        for r in bad:
            print(f"!! APPROVED LIST CONTAINS FAILING RECIPE: {r.slug} ({r.totals()['fat']:.3f} g)")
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
