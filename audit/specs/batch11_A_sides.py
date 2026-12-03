"""Auto-imported from Agent A (A64, v2) JSON (https://github.com/jetmanmuller/Low-Fat-Foods/blob/253997a/research/data/agent-a-v2-clean-sides.json) by audit/tools/import_swarm_json.py,
then reviewed by Agent E. Fat values are re-derived from USDA by the engine."""

RECIPES = [
    Recipe(
        slug="ginger-carrot-and-zucchini-braise", title="Ginger Carrot and Zucchini Braise",
        category="sides-and-salads", servings=1, serving_desc="entire recipe, no extras",
        origin="Agent A (A64, v2), ginger-carrot-zucchini-braise", source_url="https://github.com/jetmanmuller/Low-Fat-Foods/blob/253997a/research/data/agent-a-v2-clean-sides.json",
        ingredients=[
            I("100 g carrot", "11124", 100),
            I("100 g zucchini (raw weight)", "11477", 100),
            I("5 g fresh ginger, peeled", "11216", 5),
            I("100 g water", "14411", 100),
        ],
        steps=["Scrub and rinse whole carrot, zucchini and ginger. Dice and simmer with water until tender; serve the entire portion and cooking liquid."],
        notes=["Proposer's double-check notes: fresh ginger handling and product suitability"],
        course="snack",
    ),
    Recipe(
        slug="lime-sweet-potato-and-red-pepper-side", title="Lime Sweet Potato and Red Pepper Side",
        category="sides-and-salads", servings=1, serving_desc="entire recipe, no extras",
        origin="Agent A (A64, v2), lime-sweet-potato-red-pepper", source_url="https://github.com/jetmanmuller/Low-Fat-Foods/blob/253997a/research/data/agent-a-v2-clean-sides.json",
        ingredients=[
            I("150 g sweet potato (raw weight)", "11507", 150),
            I("80 g red bell pepper", "11821", 80),
            I("15 g bottled pasteurized lime juice", "09161", 15),
            I("140 g water", "14411", 140),
        ],
        steps=["Scrub and rinse sweet potato and red pepper, then dice. Simmer in water until tender, stir in commercially pasteurized bottled lime juice and heat through. Eat the whole portion including liquid."],
        notes=["Proposer's double-check notes: pasteurized lime juice and citrus tolerance"],
        course="snack",
    ),
    Recipe(
        slug="tomato-carrot-oregano-side", title="Tomato Carrot Oregano Side",
        category="sides-and-salads", servings=1, serving_desc="entire recipe, no extras",
        origin="Agent A (A64, v2), tomato-carrot-oregano-side", source_url="https://github.com/jetmanmuller/Low-Fat-Foods/blob/253997a/research/data/agent-a-v2-clean-sides.json",
        ingredients=[
            I("150 g tomato", "11529", 150),
            I("100 g carrot", "11124", 100),
            I("0.5 g dried oregano", "02027", 0.5),
            I("100 g water", "14411", 100),
        ],
        steps=["Wash whole tomato and scrub carrot. Chop and simmer with oregano and water until tender; serve the entire portion including liquid."],
        notes=["Proposer's double-check notes: dried oregano handling and freshness"],
        course="snack",
    ),
]
