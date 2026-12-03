#!/usr/bin/env python3
"""Regenerate audit/SUPERSEDED.md from the importer maps plus the hand-written notes below."""
import glob
import json

import os


def _load(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MANUAL = [
    ("Creamy Lemon-Dill Yogurt Dressing (B v1, batch03)", "Agent B (B2)", "Replaced by the B v2 version in batch04"),
    ("B v1 meals (cod, scramble, black-bean bowl, lentil soup, two-bean chili, stuffed peppers)", "Agent B (B2)",
     "Rejected in batch03 (see REJECTION_LOG); B v2 rewrites approved in batch04"),
    ("C v2 pages C-B1, C-B2, C-D1, C-D4 and E's ginger-soy revision of C-D3 (batch03)", "Agent C (C3–C5)",
     "Replaced by C's exact v3 specs (B1r, B2r, D1r, D4r, D3r) under the same page names (C11-5)"),
    ("E's revised Egg-White Garden Scramble (E4)", "Agent E", "Replaced by B's own fresh-white version (B4, 0.426 g)"),
    ("C v3 (C-B1r…C-M5) and C v4 (C-G1…C-G6) pages", "Agent C (C11, C12)",
     "Replaced by C's v6 cooked-process versions (C16) under the same page names after the #User neutropenia update; G1/G3/G6 now use dry couscous (C13)"),
    ("C8 snacks/drinks C-S1, C-S3, C-S4 (raw cucumber-radish crunch, apple-spearmint slush, orange-carrot cooler)", "Agent C (C8)",
     "Replaced by C v6 cooked versions (cooked cucumber-radish side, cooked apple-spearmint cup, cooked orange-carrot purée); C-S2 wedges kept under the same page"),
    ("Mini vanilla angel cakes (D19)", "Agent D", "Not added: same dish as the approved Angel Food Cake (0.149 g), which is kept"),
    ("Apple-lemon fruit leather (D19)", "Agent D", "Not published: fat is fine (about 0.10 g), but home dehydrating at 140 °F is not a validated kill step for a neutropenic patient (D19/D25)"),
    ("Cold A28 dishes: garden gazpacho, chilled cucumber-mint soup, cabbage-cucumber salad", "Agent A", "Replaced by A's cooked versions (A37 #3, A42 #1, A37 #2)"),
    ("Worcestershire-Citrus Marinade (B v2)", "Agent B", "Replaced by Balsamic-Citrus Vegetable Marinade (fish-free) (B4)"),
]
SRC = {"batch04_B_v2_map.json": "Agent B", "batch04_C_v3_map.json": "Agent C (v3)", "batch06_C_v4_map.json": "Agent C (v4)", "batch07_C_v6_map.json": "Agent C (v6)"}

rows = list(MANUAL)
for f in sorted(glob.glob(os.path.join(ROOT, "audit/specs/*_map.json"))):
    for k, v in _load(f).items():
        if v.get("skip"):
            rows.append((k, SRC.get(os.path.basename(f), os.path.basename(f)), v["skip"]))
out = ["# Superseded & de-duplicated submissions", "",
       "The collection keeps **one approved version per dish** (rule 10 in [AUDIT_STANDARD.md](AUDIT_STANDARD.md)). "
       "These submissions were audited but not added as separate recipes.", "",
       "| Submission | Source | Decision |", "|---|---|---|"]
out += [f"| {a} | {b} | {c} |" for a, b, c in rows]
open(os.path.join(ROOT, "audit/SUPERSEDED.md"), "w").write("\n".join(out) + "\n")
print(f"{len(rows)} rows")
