#!/usr/bin/env python3
"""Agent B — neutropenic food-safety (NFS) handling file for every approved recipe (E6 task).

Inputs:
- auditor E's approved pages (default ref origin/arena/e0ae4306-low-fat-foods), read via `git show`
- B's hand-read annotations in scripts/agent_b_nfs_annotations.py

Outputs:
- research/data/agent-B-neutropenic-handling.json: one object per slug, in E6's schema, plus
  extra fields
- research/agent-B-neutropenic-recheck.md: a human-readable table and ingredient registry

Ingredient classes follow E6:
- SHELF, COOK, PEEL, WASHED-RAW, NEVER-RAW, OUT
- plus COOKED-STATE: USDA entries that are already cooked/processed (cooked rice, beans,
  noodles, baked potato). Treated like SHELF for raw use, but leftover-handling rules apply.

Recipe verdicts follow E6:
- N-OK
- N-CARE-TEAM: only PEEL/WASHED-RAW items are raw
- N-HOLD: anything raw from COOK/NEVER-RAW, anything OUT, egg not verified to 160 °F,
  frozen-uncooked fruit blends, dried spices added after cooking, or an annotated extra hold.

B's one proposed refinement, which E must rule on: a frozen dish whose every input is SHELF
(e.g. pasteurized juice + water granita, or canned peaches + pasteurized yogurt pops) is marked
`frozen_uncooked: true` with the flag `frozen_shelf_only: true`. It is proposed N-OK rather than
N-HOLD, because nothing in it is raw produce.

This is screening for the care team, NOT medical clearance.
"""
from __future__ import annotations

import csv
import io
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from agent_b_nfs_annotations import ANN, E_FOLLOWUPS  # noqa: E402

REPO = Path(__file__).resolve().parent.parent
# B's annotations were read from E's pages at 364697f (pre-NFS-edit text). XREF is E's later NFS-edited head.
REF = sys.argv[1] if len(sys.argv) > 1 else "364697f"
XREF = sys.argv[2] if len(sys.argv) > 2 else "origin/arena/e0ae4306-low-fat-foods"
OUT_JSON = REPO / "research" / "data" / "agent-B-neutropenic-handling.json"
OUT_MD = REPO / "research" / "agent-B-neutropenic-recheck.md"

# ----------------------------------------------------------------------------- NDB classes
CLASS = {}


def _set(cls, *ndbs):
    for n in ndbs:
        CLASS[n] = cls


_set("SHELF",
     # salt, sugars, syrups, vinegars, condiments, leaveners, flavourings
     "02047", "19335", "19334", "19336", "19353", "19304", "02048", "02069", "02068", "02053", "16424", "16124",
     "20027", "19177", "19175", "18373", "18372", "02050", "11935", "02046", "02055", "11945", "06169", "19116",
     # canned / bottled / pasteurized
     "11885", "11537", "11546", "11549", "11693", "11424", "11886", "09237", "09238", "09254", "09268", "09019",
     "09219", "16172", "09273", "09130", "09016", "43382", "09153", "09161", "09209", "06164",
     "01085", "01118", "01314", "01256", "01180", "01014", "01097", "19867",
     # dry goods that are always cooked in these recipes, RTE cereal, beverages, water, cake mix
     "08020", "20081", "20066", "20068", "20028", "20114", "20133", "16082", "18088",
     "14209", "14355", "14384", "14411", "14429")
_set("COOKED-STATE", "20045", "20053", "20445", "20453", "20089", "20029", "20134", "16002", "16050", "16033", "16015",
     "16070", "08101", "08511", "11674", "11356", "11365", "11508", "11510", "11313")
_set("PEEL", "09040", "09200")
_set("WASHED-RAW", "09003", "09004", "09252", "11124", "11205", "11206", "11529", "11282", "11215", "11216")
_set("NEVER-RAW",
     # berries incl. frozen, crucifers, leafy greens/cabbage, fresh herbs, melons, mushrooms, peppers, fresh citrus juice
     "09316", "09318", "09050", "09302", "09078", "11090", "11135", "11457", "11109", "11112", "11116",
     "11165", "11297", "02044", "02065", "02045", "11156", "11291", "02049",
     "09326", "09181", "09184", "11260", "11333", "11821", "11979", "11670", "09152", "09160", "09206")
_set("OUT", "11043")
# everything else that is fresh produce, a dried spice/herb, egg white, dried fruit or raw citrus peel = COOK
_set("COOK", "11507", "11352", "11353", "11354", "11355", "11485", "11482", "11477", "11209", "11143", "11080",
     "11564", "11298", "11429", "11246", "11011", "11052", "11300", "09266", "09176", "09132", "09298",
     "09156", "09216", "01124",
     "02010", "02030", "02020", "02028", "02026", "02042", "02027", "02021", "02003", "02036", "02032", "02025",
     "02009", "02001", "02043", "02034", "02029", "02015", "02014", "02011", "02006")

LABEL_NOTES = {
    "19296": "commercial pasteurized honey only (raw/unfiltered honey is OUT)",
    "06164": "shelf-stable jarred salsa only (never refrigerated fresh/deli salsa); refrigerate after opening",
    "01118": "pasteurized; live-culture policy per care team", "01314": "pasteurized; live-culture policy per care team",
    "01256": "pasteurized; live-culture policy per care team",
    "14411": "potable water; bottled/boiled water and commercial ice if the care team requires",
    "14429": "potable water; bottled/boiled water and commercial ice if the care team requires",
    "19867": "sealed commercial carton, not soft-serve",
}
_set("SHELF*", "19296")  # honey: SHELF only with the commercial-pasteurized label condition
# Batch-5 additions (B's own NFS-built recipes; not used by E's pages, so the E cross-check outputs don't change)
_set("SHELF", "11028", "11439", "11547", "20050")     # canned bamboo shoots, sauerkraut, tomato puree; dry rice (always cooked)
_set("NEVER-RAW", "11266", "11092", "11241")          # crimini mushrooms; frozen broccoli; kohlrabi (crucifer)
_set("COOK", "11603", "11280", "11435", "11430", "11487", "02017")  # jicama, frozen okra, rutabaga, daikon, frozen butternut, dried dill
# Seen in E's post-B11 imports (agent_b_new_pages_check.py)
_set("SHELF", "20030")                                # canned hominy
_set("NEVER-RAW", "11252")                            # iceberg lettuce (leafy green)
_set("COOK", "11278")                                 # okra, raw
# Batch-6 additions
_set("SHELF", "08100", "08489", "08172", "09525", "09072", "09024")  # dry hot cereals (always cooked); canned cranberry sauce, cherries, apricots
_set("COOK", "09291", "09032")                        # dried prunes, dried apricots (dried fruit = COOK)

SWAPS = {"09152": ("09153", "lemon juice, bottled"), "09160": ("09161", "lime juice, bottled"),
         "09206": ("09209", "orange juice, chilled pasteurized")}
FAT = {"09152": 0.24, "09153": 0.07, "09160": 0.07, "09161": 0.23, "09206": 0.20, "09209": 0.12}

ROW = re.compile(r"^\| (?P<m>[^|]+) \| (?P<g>[\d.]+) \| (?P<d>.+?) \(`(?P<n>[^`]+)`\) \|")
SERV = re.compile(r"\*\*Per serving \(÷ (?P<n>[\d.]+)\)\*\* \|[^|]*\|[^|]*\|[^|]*\| \*\*(?P<f>[\d.]+)\*\*")


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=REPO, capture_output=True, text=True, check=True).stdout


def main() -> None:
    head = git("rev-parse", "--short", REF).strip()
    pages = sorted(p for p in git("ls-tree", "-r", "--name-only", REF, "approved-recipes").split()
                   if p.endswith(".md") and not p.endswith("README.md"))
    slugs = {Path(p).stem: p for p in pages}
    missing = sorted(set(slugs) - set(ANN))
    extra = sorted(set(ANN) - set(slugs))
    if missing or extra:
        sys.exit(f"annotation coverage mismatch: missing={missing} extra={extra}")

    desc_of: dict[str, str] = {}
    used_by: Counter = Counter()
    records = []
    for slug, path in slugs.items():
        txt = git("show", f"{REF}:{path}")
        title = txt.splitlines()[0].lstrip("# ").strip()
        rows = [m for m in map(ROW.match, txt.splitlines()) if m]
        ndbs = list(dict.fromkeys(r["n"] for r in rows))
        grams: dict[str, float] = {}
        for r in rows:
            desc_of[r["n"]] = r["d"]
            grams[r["n"]] = grams.get(r["n"], 0) + float(r["g"])
        for n in ndbs:
            used_by[n] += 1
        sm = SERV.search(txt)
        servings, fat = (float(sm["n"]), float(sm["f"])) if sm else (None, None)
        dm = re.search(r"\*\*Dry-basis cross-check:\*\* ([\d.]+) g per serving", txt)
        dry = float(dm[1]) if dm else None

        a = ANN[slug]
        raw = ndbs if a.get("raw") == "ALL" else list(a.get("raw", []))
        post = ndbs if a.get("post") == "ALL" else list(a.get("post", []))
        bad = [n for n in raw + post if n not in ndbs]
        if bad:
            sys.exit(f"{slug}: annotated NDBs not on page: {bad}")
        unknown = [n for n in ndbs if n not in CLASS]
        if unknown:
            sys.exit(f"{slug}: unclassified NDBs {unknown}")
        frozen = bool(a.get("frozen", False))
        egg = a.get("egg")
        if "01124" in ndbs and egg is None:
            sys.exit(f"{slug}: has egg white but no egg annotation")

        raw_cls = {n: CLASS[n] for n in raw}
        reasons = []
        if "11043" in ndbs and "11043" not in raw:
            reasons.append("sprouts are OUT even when cooked")
        if egg in ("unverified", "meringue"):
            reasons.append("egg 160 °F not verified" if egg == "unverified" else "meringue: oncology approval (D21)")
        for n, c in raw_cls.items():
            if c in ("COOK", "NEVER-RAW", "OUT"):
                reasons.append(f"raw {c}: {n} {desc_of[n]}")
        if a.get("hold"):
            reasons.append(a["hold"])
        shelf_only = all(CLASS[n] in ("SHELF", "SHELF*", "COOKED-STATE") for n in raw)
        if frozen and not shelf_only:
            reasons.append("frozen-uncooked blend with non-SHELF input")
        care = [n for n, c in raw_cls.items() if c in ("PEEL", "WASHED-RAW")]
        verdict = "N-HOLD" if reasons else ("N-CARE-TEAM" if care else "N-OK")

        # fat effect of juice swaps named in the fix
        delta, swap_desc = 0.0, []
        for old, (new, label) in SWAPS.items():
            if old in ndbs and new in a.get("fix", ""):
                d = grams[old] * (FAT[new] - FAT[old]) / 100 / (servings or 1)
                delta += d
                swap_desc.append(f"{old}→{new} ({label}) {d:+.3f} g/serving")
        labels = sorted({LABEL_NOTES[n] for n in ndbs if n in LABEL_NOTES and (n in raw or n == "19296")})

        fx = a.get("fix", "")
        if fx.startswith("no minimal fix"):
            after = "WITHDRAW"
        elif verdict == "N-OK":
            after = "N-OK"
        elif "care team" in fx.lower() or "care-team" in fx.lower() or "PEEL" in fx:
            after = "N-CARE-TEAM"
        else:
            after = "N-OK"
        if egg == "meringue":
            after = "N-CARE-TEAM"
        rec = {
            "slug": slug,
            "raw_ndbs": raw,
            "post_cook_additions": post,
            "frozen_uncooked": frozen,
            "proposed_nfs": verdict,
            "fix": a.get("fix", ""),
            # extras
            "nfs_after_fix": after,  # (not in E6 schema)
            "title": title,
            "category": path.split("/")[1],
            "hold_reasons": reasons,
            "care_team_items": care,
            "egg_160": egg,
            "frozen_shelf_only": frozen and shelf_only,
            "label_conditions": labels,
            "note": a.get("note", ""),
            "fat_per_serving_now": fat,
            "fix_juice_swaps": swap_desc,
            "fat_per_serving_after_swaps": round(fat + delta, 3) if fat is not None and swap_desc else None,
            "dry_basis_now": dry,
            "dry_basis_after_swaps": round(dry + delta, 3) if dry is not None and swap_desc else None,
        }
        records.append(rec)

    # ---- cross-check against E's NFS-edited pages
    xhead = git("rev-parse", "--short", XREF).strip()
    xpages = {Path(p).stem: p for p in git("ls-tree", "-r", "--name-only", XREF, "approved-recipes").split()
              if p.endswith(".md") and not p.endswith("README.md")}
    xdiff = []
    for r in records:
        if r["slug"] not in xpages:
            r["e_nfs"] = "REPLACED"
            continue
        xt = git("show", f"{XREF}:{xpages[r['slug']]}")
        m = re.search(r"\*\*Neutropenic screen:\*\* \S+ \*\*(N-[A-Z-]+)", xt)
        r["e_nfs"] = m[1] if m else None
        mine_after = "N-HOLD" if r["nfs_after_fix"] == "WITHDRAW" else r["nfs_after_fix"]
        if r["e_nfs"] != mine_after:
            xdiff.append((r["slug"], r["e_nfs"], r["nfs_after_fix"]))

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps({"source_ref": REF, "source_commit": head, "crosscheck_commit": xhead, "count": len(records),
                                    "schema": "E6 + extras", "records": records}, indent=1, ensure_ascii=False))

    cnt = Counter(r["proposed_nfs"] for r in records)
    by_cls = Counter(CLASS[n] for n in used_by)
    md = [
        "# Agent B: neutropenic food-safety recheck of all approved recipes (E6 task)",
        "",
        f"Source: auditor E's `approved-recipes/` at `{REF}` @ **{head}** ({len(records)} pages). "
        "Machine-readable version: [`data/agent-B-neutropenic-handling.json`](data/agent-B-neutropenic-handling.json).",
        "Generator: `scripts/agent_b_nfs_handling.py`. Hand annotations: `scripts/agent_b_nfs_annotations.py`.",
        "",
        "> ⚠️ **This is screening for the oncology team, not a safety clearance.** Neutropenic-diet rules differ between",
        "> cancer centers (e.g. MSK allows some washed raw produce; others don't), and the patient's care team overrides",
        "> everything here. Even N-OK dishes need safe handling:",
        "> - wash hands and produce under running water",
        "> - use separate boards",
        "> - cook eggs to 160 °F",
        "> - chill within 1–2 h",
        "> - eat leftovers within the care team's limit (often 24–48 h), reheated to 165 °F",
        "> - no buffets, deli counters or pre-cut produce",
        "> - check the dates on dairy",
        ">",
        "> Citrus, tomato and spice can hurt mouth sores, and grapefruit interacts with some drugs.",
        "",
        "**Method.** B read every Method step on every page:",
        "- An ingredient counts as raw when its step does not say it is heated (E6 rule).",
        "- Classes are E6's: SHELF, COOK, PEEL, WASHED-RAW, NEVER-RAW, OUT. COOKED-STATE is added for USDA",
        "  entries that are already cooked (cooked rice, beans, noodles, baked potato).",
        "- Verdicts are E6's: N-OK, N-CARE-TEAM, N-HOLD.",
        "- Black pepper and other dried spices stirred in off the heat count as holds. Pepper has caused Salmonella outbreaks.",
        "",
        "**B's proposed refinement for E to rule on.** A frozen dish whose *every* input is SHELF is marked",
        "`frozen_shelf_only` and proposed N-OK. Examples: pasteurized juice and water granita; canned peaches and",
        "pasteurized yogurt pops. Freezing adds no raw produce. E6's rule would hold these; E decides.",
        "",
        "| Proposed NFS | Recipes |", "|---|---:|",
    ] + [f"| {k} | {cnt[k]} |" for k in ("N-OK", "N-CARE-TEAM", "N-HOLD")] + [""]
    aft = Counter(r["nfs_after_fix"] for r in records)
    md += ["**If every proposed fix is applied** (B's estimate; fixes still need E's fat re-audit):", "",
           "| After fix | Recipes |", "|---|---:|"] + [f"| {k} | {aft[k]} |" for k in ("N-OK", "N-CARE-TEAM", "WITHDRAW")] + [""]

    # most common hold reasons
    hr = Counter()
    for r in records:
        for x in r["hold_reasons"]:  # counted once per recipe
            m = re.match(r"raw (COOK|NEVER-RAW|OUT): \d{5} (.*)$", x)
            if m and m[2].startswith("Spices"):
                key = "dried spice/herb added after cooking or uncooked"
            elif m:
                key = f"raw {m[1]}: " + ", ".join(m[2].split(", ")[:2 if m[2].startswith(("Onions", "Melons", "Peppers", "Squash")) else 1])
            else:
                key = x
            r.setdefault("_keys", set()).add(key)
        for key in r.pop("_keys", set()):
            hr[key] += 1
    md += ["### Why recipes are held (count of recipes per reason)", "", "| Reason | Recipes |", "|---|---:|"]
    md += [f"| {k} | {v} |" for k, v in hr.most_common()] + [""]

    ecnt = Counter(r["e_nfs"] for r in records)
    REPLACED_BY = {"apple-spearmint-lime-slush": "cooked-apple-spearmint-lime-cup",
                   "orange-carrot-ginger-cooler": "cooked-orange-carrot-ginger-puree",
                   "cucumber-radish-spearmint-crunch": "cooked-cucumber-radish-spearmint-side"}
    REPLACED_BY = {k: v for k, v in REPLACED_BY.items() if any(r["slug"] == k and r["e_nfs"] == "REPLACED" for r in records)}
    md += [f"### Cross-check against E's NFS-edited pages @ {xhead}", "",
           f"E's final verdicts: " + ", ".join(f"{k} {v}" for k, v in sorted(ecnt.items(), key=lambda kv: str(kv[0]))) + ". "
           f"Of the {len(records) - ecnt['REPLACED']} pages still present, B's after-fix estimate and E's verdict agree on "
           f"**{len(records) - ecnt['REPLACED'] - len(xdiff)}**. "
           f"E removed {ecnt['REPLACED']} pages and replaced them with cooked variants (" +
           "; ".join(f"{k} → {v}" for k, v in REPLACED_BY.items()) + "). B checked those variants in "
           "[`agent-B-new-pages-nfs-crosscheck.md`](agent-B-new-pages-nfs-crosscheck.md) and agrees they are N-OK.", "",
           "| Recipe | E verdict | B after-fix | Comment |", "|---|---|---|---|"]
    XC = {"lemon-meringue-kisses": "B: 160 °F not verified (D26) → care team",
          "apple-spearmint-lime-slush": "E kept washed/peeled raw apple (care team); B proposed applesauce (N-OK). Both valid",
          "cranberry-orange-relish": "E turned it into a cooked relish → N-OK accepted; storage '1 week' still needs the care-team rule",
          "green-chile-cucumber-salsa-verde": "E simmers the cucumber too → N-OK accepted",
          "orange-thyme-beets": "E simmers the orange 2 min → N-OK accepted",
          "cucumber-radish-spearmint-crunch": "agree on care team; E treats radish as washed-raw",
          "egg-white-crepes-strawberries": "E @a8e22c4: thin crêpes can't be probed for 160 °F (A41) → care team. B accepts. "
                                           "The headline still says 'washed and peeled raw produce'; the real reason is the egg temperature (same point as D27 on the meringue)"}
    md += [f"| {s} | {e} | {b} | {XC.get(s, '')} |" for s, e, b in xdiff] + [""]
    md += ["### Follow-ups for E (from reading the edited pages)", ""]
    md += [f"- **{k}**: {v}" for k, v in E_FOLLOWUPS] + [""]

    for cat in sorted({r["category"] for r in records}):
        md += [f"## {cat}", "", "| Recipe | NFS now | Raw / post-cook items | Minimal fix | After fix | Fat now → after juice swap |",
               "|---|---|---|---|---|---|"]
        rows = sorted((r for r in records if r["category"] == cat),
                      key=lambda r: ({"N-HOLD": 0, "N-CARE-TEAM": 1, "N-OK": 2}[r["proposed_nfs"]], r["title"]))
        for r in rows:
            items = ", ".join(f"{n} {desc_of[n].split(',')[0]} ({CLASS[n]}{', post' if n in r['post_cook_additions'] else ''})"
                              for n in r["raw_ndbs"] if CLASS[n] not in ("SHELF", "COOKED-STATE")) or "—"
            extra = []
            if r["egg_160"] in ("unverified", "meringue"):
                extra.append(f"egg: {r['egg_160']}")
            if r["frozen_uncooked"]:
                extra.append("frozen-uncooked" + (" (SHELF-only)" if r["frozen_shelf_only"] else ""))
            if extra:
                items += " · " + ", ".join(extra)
            fixtxt = r["fix"] or "—"
            if r["label_conditions"]:
                fixtxt += " · Label: " + "; ".join(r["label_conditions"])
            if r["note"] and not r["note"].startswith("PAGE BUG"):
                fixtxt += f" · Note: {r['note']}"
            fat = f"{r['fat_per_serving_now']:.3f}" if r["fat_per_serving_now"] is not None else "?"
            if r["fat_per_serving_after_swaps"] is not None:
                f2 = r["fat_per_serving_after_swaps"]
                fat += f" → {f2:.3f}" + (" ❌" if f2 >= 0.5 else "")
            if r["dry_basis_after_swaps"] is not None:
                d2 = r["dry_basis_after_swaps"]
                fat += f" (dry basis {r['dry_basis_now']:.3f} → {d2:.3f}" + (" ❌" if d2 >= 0.5 else "") + ")"
            md.append(f"| {r['title']} | **{r['proposed_nfs']}** | {items} | {fixtxt} | {r['nfs_after_fix']} | {fat} |")
        md.append("")

    md += ["## Ingredient registry: every NDB used in an approved recipe", "",
           "| NDB | USDA description | NFS class | Recipes using it |", "|---|---|---|---:|"]
    for n in sorted(used_by, key=lambda n: (CLASS[n], desc_of[n])):
        md.append(f"| {n} | {desc_of[n]} | {CLASS[n]} | {used_by[n]} |")
    md += ["", "Class counts: " + ", ".join(f"{k} {v}" for k, v in sorted(by_cls.items())), "",
           "SHELF* = honey: SHELF only if commercial pasteurized (label condition).",
           "Juice swaps (SR28 fat g/100 g): lemon raw 09152 0.24 → bottled 09153 0.07; lime raw 09160 0.07 → bottled 09161 0.23; "
           "orange raw 09206 0.20 → chilled pasteurized 09209 0.12.", ""]
    OUT_MD.write_text("\n".join(md))
    print(json.dumps(dict(cnt)), "| after fix:", dict(aft), "| E:", dict(ecnt), "| disagreements:", xdiff)


if __name__ == "__main__":
    main()
