"""
Batch 07 — auditor revisions made in response to review comments.
"""

B_JSON = "`research/data/agent-B-recipes.json` (commit 98f13b7, branch `arena/481f69e4-low-fat-foods`)"

RECIPES = [
    Recipe(
        slug="cold-soba-noodle-salad-with-cucumber-and-ginger", title="Cold Soba Noodle Salad with Cucumber & Ginger",
        category="mains", servings=4, serving_desc="¼ of the batch", origin="Agent B (B7) — auditor-revised",
        source_url=B_JSON,
        ingredients=[
            I("170 g DRY soba noodles (weighed dry, before cooking)", "20114", 170,
              label="plain wheat-buckwheat soba; 0 g fat on the label; no oil, no tempura bits or seasoning packet"),
            I("133 g (1 cup) julienned cucumber with peel", "11205", 133),
            I("64 g (½ cup) julienned carrot", "11124", 64),
            I("25 g (¼ cup) sliced scallions", "11291", 25),
            I("32 g (2 Tbsp) low-sodium soy sauce", "16424", 32, label="low-sodium soy sauce, 0 g fat, no sesame oil"),
            I("30 g (2 Tbsp) cider vinegar", "02048", 30),
            I("8 g (2 tsp) granulated sugar", "19335", 8),
            I("6 g (1 Tbsp) grated fresh ginger", "11216", 6),
        ],
        steps=["Cook the soba in plenty of boiling water per the package, rinse under cold water and drain well.",
               "Whisk the soy sauce, vinegar, sugar and ginger. Toss with the noodles, cucumber, carrot and scallions.",
               "Divide every component evenly into 4 portions. Nothing else is added."],
        changes=["Audited on the **dry** soba weight with USDA 20114 (0.71 g/100 g) instead of cooked soba 20115 "
                 "(0.10 g/100 g). The two USDA entries don't agree, so the higher one is used (A27/D17).",
                 "Soba 456 g cooked → 170 g dry (about 3½–4 cups cooked) so it passes on the dry basis.",
                 "Only plain wheat-buckwheat soba with a 0 g fat label. 100 % buckwheat soba was not audited."],
    ),
]
