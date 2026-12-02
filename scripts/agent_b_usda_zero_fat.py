#!/usr/bin/env python3
"""Agent B — extract (near-)zero-fat foods from USDA SR28 (Standard Reference).

Data source: USDA National Nutrient Database for Standard Reference, Release 28
(May 2016 revision; the April 2018 "SR Legacy" release in FoodData Central is the
same data set with minor corrections). The raw ASCII files are mirrored on GitHub
at https://github.com/grf/sr28 (data/*.txt.gz) and are downloaded on demand into
/tmp so no raw data is committed to this repo.

Outputs (written to research/data/):
  agent-B-usda-zero-fat-foods.csv   every food with total fat <= 0.5 g / 100 g
  agent-B-usda-summary.md           tiered, grouped tables for humans

Tiers (all per 100 g edible portion, i.e. independent of serving size):
  Z  = 0.00 g fat (USDA reports zero)
  T  = 0.01-0.20 g fat (trace)
  L  = 0.21-0.49 g fat (still prints "0 g" on a label for any serving <= 100 g,
       because FDA allows "0 g" when a serving has < 0.5 g; 21 CFR 101.9(c)(2))
"""
from __future__ import annotations

import csv
import gzip
import io
import os
import sys
import tarfile
import urllib.request
from collections import defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
OUT = REPO / "research" / "data"
CACHE = Path("/tmp/sr28-agent-b")
TARBALL = "https://codeload.github.com/grf/sr28/tar.gz/HEAD"

# Food groups that are irrelevant or misleading for a home-cooking list.
EXCLUDE_GROUPS = {
    "0300",  # Baby Foods
    "0400",  # Fats and Oils (only zero-fat items here are weird sprays/imitations)
    "2100",  # Fast Foods
    "3500",  # American Indian/Alaska Native Foods (regional, hard to source)
    "3600",  # Restaurant Foods
}
# Words that flag non-foods, supplements, or items that can't be bought/cooked.
EXCLUDE_WORDS = (
    "alcoholic", "beer", "wine", "liqueur", "distilled", "whiskey", "rum,", "vodka",
    "gin,", "daiquiri", "cocktail mix", "pina colada", "tequila", "infant formula",
    "babyfood", "leavening", "baking soda", "cream of tartar", "yeast extract spread",
)


def ensure_data() -> Path:
    data_dir = CACHE / "data"
    if (data_dir / "NUT_DATA.txt.gz").exists():
        return data_dir
    CACHE.mkdir(parents=True, exist_ok=True)
    print("Downloading SR28 mirror from GitHub ...", file=sys.stderr)
    raw = urllib.request.urlopen(TARBALL, timeout=120).read()
    with tarfile.open(fileobj=io.BytesIO(raw), mode="r:gz") as tf:
        for m in tf.getmembers():
            if "/data/" in m.name and m.isfile():
                rel = m.name.split("/data/", 1)[1]
                dest = data_dir / rel
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(tf.extractfile(m).read())
    return data_dir


def rows(path: Path):
    with gzip.open(path, "rt", encoding="latin-1") as fh:
        for line in fh:
            line = line.rstrip("\r\n")
            if not line:
                continue
            yield [f.strip("~") for f in line.split("^")]


def main() -> None:
    d = ensure_data()
    groups = {r[0]: r[1] for r in rows(d / "FD_GROUP.txt.gz")}
    foods = {}
    for r in rows(d / "FOOD_DES.txt.gz"):
        foods[r[0]] = {"ndb": r[0], "group_id": r[1], "desc": r[2]}
    for r in rows(d / "update" / "ADD_FOOD.txt.gz"):
        foods[r[0]] = {"ndb": r[0], "group_id": r[1], "desc": r[2]}
    for r in rows(d / "update" / "CHG_FOOD.txt.gz"):
        if r[0] in foods:
            foods[r[0]].update(group_id=r[1], desc=r[2])

    wanted = {"204": "fat", "606": "satfat", "605": "transfat", "601": "chol",
              "208": "kcal", "203": "protein", "291": "fiber"}
    nut: dict[str, dict[str, float]] = defaultdict(dict)
    for fname in ("NUT_DATA.txt.gz", "update/ADD_NUTR.txt.gz", "update/CHG_NUTR.txt.gz"):
        for r in rows(d / fname):
            if r[1] in wanted and r[2] != "":
                nut[r[0]][wanted[r[1]]] = float(r[2])

    weights: dict[str, list[tuple[float, str, float]]] = defaultdict(list)
    for fname in ("WEIGHT.txt.gz", "update/ADD_WGT.txt.gz", "update/CHG_WGT.txt.gz"):
        for r in rows(d / fname):
            try:
                weights[r[0]].append((float(r[2]), r[3], float(r[4])))
            except (ValueError, IndexError):
                pass

    out = []
    for ndb, f in foods.items():
        n = nut.get(ndb, {})
        if "fat" not in n or n["fat"] > 0.49:
            continue
        if f["group_id"] in EXCLUDE_GROUPS:
            continue
        low = f["desc"].lower()
        if any(w in low for w in EXCLUDE_WORDS):
            continue
        fat = n["fat"]
        tier = "Z" if fat == 0 else ("T" if fat <= 0.20 else "L")
        w = weights.get(ndb)
        serving, serving_g, fat_serv = "", "", ""
        if w:
            amt, unit, grams = w[0]
            serving = f"{amt:g} {unit}"
            serving_g = f"{grams:g}"
            fat_serv = f"{fat * grams / 100:.2f}"
        out.append({
            "tier": tier,
            "food_group": groups.get(f["group_id"], f["group_id"]),
            "ndb_no": ndb,
            "description": f["desc"],
            "fat_g_per_100g": f"{fat:.2f}",
            "satfat_g_per_100g": "" if "satfat" not in n else f"{n['satfat']:.3f}",
            "cholesterol_mg_per_100g": "" if "chol" not in n else f"{n['chol']:g}",
            "kcal_per_100g": "" if "kcal" not in n else f"{n['kcal']:g}",
            "protein_g_per_100g": "" if "protein" not in n else f"{n['protein']:.1f}",
            "fiber_g_per_100g": "" if "fiber" not in n else f"{n['fiber']:.1f}",
            "household_serving": serving,
            "serving_g": serving_g,
            "fat_g_per_serving": fat_serv,
        })

    out.sort(key=lambda r: (r["food_group"], float(r["fat_g_per_100g"]), r["description"]))
    OUT.mkdir(parents=True, exist_ok=True)
    csv_path = OUT / "agent-B-usda-zero-fat-foods.csv"
    with csv_path.open("w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(out[0].keys()))
        wr.writeheader()
        wr.writerows(out)

    # Human summary: Tier Z and T in full, grouped; Tier L counted only.
    by_group: dict[str, list[dict]] = defaultdict(list)
    for r in out:
        by_group[r["food_group"]].append(r)
    counts = defaultdict(int)
    for r in out:
        counts[r["tier"]] += 1

    lines = [
        "# Agent B — USDA SR28 foods with (near-)zero total fat",
        "",
        "Generated by `scripts/agent_b_usda_zero_fat.py` from USDA SR28 (same data as FoodData",
        "Central *SR Legacy*). Values are **per 100 g edible portion**, so they do not depend on",
        "a manufacturer's chosen serving size.",
        "",
        f"* **Tier Z** (0.00 g fat/100 g): {counts['Z']} foods",
        f"* **Tier T** (0.01–0.20 g fat/100 g): {counts['T']} foods",
        f"* **Tier L** (0.21–0.49 g fat/100 g — would still label as 0 g at any serving ≤100 g): {counts['L']} foods",
        "",
        "Only Tier Z and Tier T are listed below. Tier L is in the CSV",
        "(`research/data/agent-B-usda-zero-fat-foods.csv`).",
        "",
        "Excluded: baby foods, fats & oils, fast-food/restaurant items, alcoholic drinks, leavening agents.",
        "Chol = cholesterol mg/100 g. Many *Z* rows in Beverages/Sweets are plain sugar, soda, or",
        "candy — fat-free is not the same as heart-healthy.",
        "",
    ]
    for g in sorted(by_group):
        items = [r for r in by_group[g] if r["tier"] in ("Z", "T")]
        if not items:
            continue
        lines += [f"## {g} ({len(items)})", "",
                  "| Tier | Food | Fat g/100g | Sat g/100g | Chol mg/100g | kcal/100g | Serving → fat g |",
                  "|---|---|---|---|---|---|---|"]
        for r in items:
            serv = f"{r['household_serving']} ({r['serving_g']} g) → {r['fat_g_per_serving']}" if r["serving_g"] else ""
            lines.append(f"| {r['tier']} | {r['description']} | {r['fat_g_per_100g']} | {r['satfat_g_per_100g']} | "
                         f"{r['cholesterol_mg_per_100g']} | {r['kcal_per_100g']} | {serv} |")
        lines.append("")
    (OUT / "agent-B-usda-summary.md").write_text("\n".join(lines))
    print(f"wrote {csv_path} ({len(out)} rows) Z={counts['Z']} T={counts['T']} L={counts['L']}")


if __name__ == "__main__":
    main()
