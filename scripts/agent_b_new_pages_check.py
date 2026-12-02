#!/usr/bin/env python3
"""Agent B — independent NFS cross-check of the approved pages E added AFTER B11's 196-page review
(the C v6 cooked variants, D19 and A37–A42 imports), plus a leftover-rule coverage scan of all pages.

Asked for by D28: these new pages carry the "cross-checked against Agent B" banner, but B had not
checked them yet.

Usage: python3 scripts/agent_b_new_pages_check.py [E_REF]
(E_REF defaults to origin/arena/e0ae4306-low-fat-foods; the base is 364697f, which B11 read.)

Hand-read results are in NOTES. The script adds the mechanical parts:
- E's verdict
- the class of every ingredient NDB (agent_b_nfs_handling.CLASS)
- whether every COOK, NEVER-RAW and WASHED-RAW item is in a heated method step
- whether the page states a leftover rule

This is a preliminary screen for the care team, not a clinical clearance.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from agent_b_nfs_handling import CLASS  # noqa: E402

REPO = Path(__file__).resolve().parent.parent
REF = sys.argv[1] if len(sys.argv) > 1 else "origin/arena/e0ae4306-low-fat-foods"
BASE = "364697f"
OUT = REPO / "research" / "agent-B-new-pages-nfs-crosscheck.md"

ROW = re.compile(r"^\| ([^|]+) \| ([\d.]+) \| (.+?) \(`(\d+)`\) \| ([\d.]+) \| ([\d.]+) \|", re.M)
HEAT = re.compile(r"simmer|boil|bake|steam|cook|heat|roast|microwave", re.I)

# B's hand-read verdicts and notes (read in full at the REF above)
NOTES = {
    "stovetop-potato-egg-white-bowl": ("N-OK", "Pasteurized whites cooked to 160 °F; everything simmered. Weights are raw, so dry basis."),
    "apple-cranberry-cornflake-crisp": ("N-OK", "Cranberries baked until they burst. Corn flakes are SHELF and get baked 5 min on top."),
    "crustless-apple-pie-cups": ("N-OK", "Step 1 has the stray text '(and cranberries)', but the recipe has no cranberries (same as D28)."),
    "cooked-lettuce-glass-noodle-parcels": ("N-OK", "Lettuce steamed, filling simmered, whole parcel batch reheated. A45: the noodle "
                                            "package water and the steaming water are not listed, and the page doesn't say they are poured off."),
    "creamy-crimini-couscous": ("N-OK", "Parsley and mushrooms simmered; couscous weighed dry (dry basis = 0.44 g)."),
    "warm-cucumber-dill-skim-rice-noodles": ("N-OK", "Everything heated. A45: 250 g water is listed, but the method cooks and drains "
                                             "the noodles 'per package' plus 'a little measured water'. Say how the 250 g is split and which part is poured off."),
    "cooked-cucumber-radish-spearmint-side": ("N-OK", "All simmered."),
    "hot-citrus-rice-celery-bowl": ("N-OK", "Peeled orange, celery and mint simmered. Rice weighed cooked (20445): dry-basis "
                                    "check = ~30 g dry 20444 @0.66 = 0.20 g, below the 0.25 g cooked figure, so it is OK. Freshly cooked rice: PRECOOKED handling."),
    "warm-cabbage-cucumber-tomato-cilantro-lime": ("N-OK", "All simmered; cilantro and lime simmered 2 min."),
    "cooked-apple-spearmint-lime-cup": ("N-OK", "All simmered; served warm."),
    "cooked-orange-carrot-ginger-puree": ("N-OK", "Orange washed before peeling; all simmered."),
    "cajun-no-roux-okra-soup": ("N-OK", "One-pot simmer; spices in from the start."),
    "cooked-garden-vegetable-soup": ("N-OK", "Simmered, then served hot or chilled. The page says 'chill quickly' but gives no "
                                     "2-day limit or reheat rule; add the leftover line."),
    "ginger-egg-ribbon-glass-noodle-soup": ("N-OK", "Pasteurized whites to 160 °F; noodles weighed dry. 0.492 g is the tightest margin in the import."),
    "ginger-mushroom-cabbage-soup": ("N-OK", "Mushrooms simmered 20–30 min."),
    "ginger-turmeric-sweet-potato-dal": ("N-OK", "Cumin in from the start; cooked lentils reheated 5 min (PRECOOKED)."),
    "lebanese-lentil-lemon-cabbage-soup": ("N-OK", "Bottled lemon simmered 2 min."),
    "mediterranean-eggplant-zucchini-white-bean-soup": ("N-OK", "One-pot simmer; beans reheated."),
    "pozole-style-vegetable-soup": ("N-OK", "Canned hominy with its liquid (0.88 g/100 g, 0.18 g/serving); bottled lime simmered."),
    "warm-cucumber-mint-skim-soup": ("N-OK", "Mint and cucumber simmered 10 min; bottled lemon and milk heated until steaming. "
                                     "'Blend if you like' is an optional step; fat is unchanged."),
    "west-african-sweet-potato-tomato-greens": ("N-OK", "Spinach simmered 2 min at a steady simmer (fully wilted)."),
}


def git(*a: str) -> str:
    return subprocess.run(["git", *a], cwd=REPO, capture_output=True, text=True, check=True).stdout


# keyword misses that B confirmed by hand
HAND_HEATED = {
    "crustless-apple-pie-cups": "cinnamon is tossed in during step 2, then baked in step 3",
    "warm-cucumber-mint-skim-soup": "the table says spearmint; the method says 'mint', simmered 10 min",
}
GENERIC = {"fresh", "chopped", "sliced", "minced", "ground", "dried", "diced", "peeled", "grated", "finely", "cloves",
           "clove", "without", "shredded", "whole", "large", "small", "medium", "measured", "plain", "with", "skin", "flesh",
           "only", "spices", "includes", "types", "year", "round", "average", "ripe", "unprepared", "commercial", "varieties",
           "mature", "seeds", "cooked", "boiled", "salt", "added"}
BLANKET = re.compile(r"every vegetable|all (the )?vegetables|all produce|all the produce|everything|all ingredients|whole pot", re.I)


def covered(label: str, desc: str, heated: str) -> bool:
    """Is any distinctive word of the household label or USDA name in a heated method step?"""
    words = {w.rstrip("s") for w in re.findall(r"[a-z]{4,}", (label + " " + desc).lower())} - GENERIC
    if any(w in heated for w in words):
        return True
    return bool(BLANKET.search(heated)) and not desc.startswith("Spices,")


def e_verdict(t: str) -> str:
    m = re.search(r"\*\*Neutropenic screen:\*\* \S+ \*\*(N-[A-Z-]+)", t)
    return m.group(1) if m else "?"


def main() -> None:
    head = git("rev-parse", "--short", REF).strip()
    added = [l.split("\t")[1] for l in git("diff", "--name-status", BASE, REF, "--", "approved-recipes").splitlines()
             if l.startswith("A\t") and l.endswith(".md")]
    removed = [l.split("\t")[1] for l in git("diff", "--name-status", BASE, REF, "--", "approved-recipes").splitlines()
               if l.startswith("D\t")]
    md = ["# Agent B — NFS cross-check of E's newly imported pages, plus a leftover-rule scan", "",
          f"E ref `{REF}` @ **{head}**. B11 covered the 196 pages at `{BASE}`. This file covers the **{len(added)} pages added since** "
          f"(C v6 cooked variants, D19, A37–A42). It also notes {len(removed)} removals, all replaced by cooked variants.",
          "", "This is a preliminary screen, not clinical clearance. Every page stays on clinical HOLD until the care team decides.", "",
          "| Page | E verdict | B verdict | Heat check (COOK/NEVER-RAW/WASHED-RAW items) | B note |", "|---|---|---|---|---|"]
    agree = 0
    unread = []
    for f in sorted(added):
        slug = Path(f).stem
        t = git("show", f"{REF}:{f}")
        ev = e_verdict(t)
        meth = t.split("## Method")[1].split("\n## ")[0] if "## Method" in t else ""
        heated = " ".join(s for s in re.split(r"\n\d+\. ", meth) if HEAT.search(s)).lower()
        need = [(n, d) for _m, _g, d, n, _f, _b in ROW.findall(t) if CLASS.get(n) in ("COOK", "NEVER-RAW", "WASHED-RAW")]
        unk = [n for _m, _g, _d, n, _f, _b in ROW.findall(t) if n not in CLASS and n != "14411"]
        labels = {n: m for m, _g, _d, n, _f, _b in ROW.findall(t)}
        miss = [n for n, d in need if not covered(labels.get(n, ""), d, heated)]
        heat = f"{len(need)} items; " + ("all in a heated step" if not miss else
                                         f"keyword miss {', '.join(miss)}" + (" (hand-read: heated)" if slug in HAND_HEATED else " (CHECK BY HAND)"))
        if unk:
            heat += f"; unclassified NDB {', '.join(unk)}"
        bv, note = NOTES.get(slug, ("UNREAD", ""))
        if bv == "UNREAD":
            unread.append(slug)
        agree += bv == ev
        md.append(f"| {slug} | {ev} | {bv} | {heat} | {note} |")
    md += ["", f"**B agrees with E on {agree} of {len(added)} new pages.**" + (f" Not yet hand-read: {', '.join(unread)}." if unread else ""), ""]
    md += ["Removed since `364697f`: " + ", ".join(Path(r).stem for r in removed) + ".", ""]

    # leftover-rule scan across every page
    pages = [p for p in git("ls-tree", "-r", "--name-only", REF, "approved-recipes").splitlines()
             if p.endswith(".md") and Path(p).stem.lower() not in ("readme", "index")]
    missing = [p for p in pages if not re.search(r"leftover|2 days|two days", git("show", f"{REF}:{p}"), re.I)]
    md += ["## Leftover-rule coverage (all pages)", "",
           f"**{len(missing)} of {len(pages)}** pages state no leftover rule. A page states one if it says 'leftover', '2 days' or 'two days'.",
           "NEUTROPENIC_STANDARD / MSK rule: chill within 2 h, eat within 2 days, reheat once to 165 °F (soups to a boil).",
           "Suggestion for E: add one generic 'Leftovers' bullet to every page's handling rules. Single-portion",
           "and frozen items can use 'eat right away' or 'keep frozen; eat within the care team's limit'.", "",
           "| Category | Pages without a leftover rule |", "|---|---|"]
    by = {}
    for p in missing:
        by.setdefault(p.split("/")[1], []).append(Path(p).stem)
    md += [f"| {c} ({len(v)}) | {', '.join(sorted(v))} |" for c, v in sorted(by.items())] + [""]
    OUT.write_text("\n".join(md))
    print(f"wrote {OUT}: agree {agree}/{len(added)}; leftover rule missing on {len(missing)}/{len(pages)}; unread {unread}")


if __name__ == "__main__":
    main()
