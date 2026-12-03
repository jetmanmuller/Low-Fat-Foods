"""Auto-imported from Agent A (A66/A67, v2) JSON (https://github.com/jetmanmuller/Low-Fat-Foods/blob/dbe6fa1/research/data/agent-a-v2-fish-meals.json) by audit/tools/import_swarm_json.py,
then reviewed by Agent E. Fat values are re-derived from USDA by the engine."""

RECIPES = [
    Recipe(
        slug="cod-with-couscous-carrot-and-red-pepper", title="Cod with Couscous, Carrot and Red Pepper",
        category="mains", servings=1, serving_desc="entire recipe, no extras",
        origin="Agent A (A66/A67, v2), cod-couscous-carrot-pepper", source_url="https://github.com/jetmanmuller/Low-Fat-Foods/blob/dbe6fa1/research/data/agent-a-v2-fish-meals.json",
        ingredients=[
            I("160 g Atlantic cod (raw weight)", "15015", 160),
            I("60 g couscous, dry", "20028", 60),
            I("100 g carrot", "11124", 100),
            I("100 g red bell pepper", "11821", 100),
            I("5 g garlic, peeled", "11215", 5),
            I("300 g water", "14411", 300),
        ],
        steps=["Scrub and wash whole carrot and pepper, chop and simmer with garlic in some of the measured water until tender. Bring remaining measured water to a boil, add dry couscous, cover and let stand as the package directs. Bake cod separately until 145 °F in its thickest part, measured by thermometer. Serve all fish, couscous, vegetables and cooking liquid."],
        notes=["Proposer's double-check notes: fish handling and specific product fat · wheat allergy and couscous product"],
        course="meal",
    ),
    Recipe(
        slug="pollock-sweet-potato-tomato-plate", title="Pollock, Sweet Potato and Tomato Plate",
        category="mains", servings=1, serving_desc="entire recipe, no extras",
        origin="Agent A (A66/A67, v2), pollock-sweet-potato-tomato-plate", source_url="https://github.com/jetmanmuller/Low-Fat-Foods/blob/dbe6fa1/research/data/agent-a-v2-fish-meals.json",
        ingredients=[
            I("170 g Alaska pollock (raw weight)", "15066", 170),
            I("240 g sweet potato (raw weight)", "11507", 240),
            I("150 g tomato", "11529", 150),
            I("50 g onion, peeled", "11282", 50),
            I("200 g water", "14411", 200),
        ],
        steps=["Scrub and rinse whole sweet potato and tomato, dice and simmer with chopped onion until tender. Bake Alaska pollock separately to 145 °F in the thickest part, measured by thermometer; serve with all the vegetables and cooking liquid."],
        notes=["Proposer's double-check notes: fish handling, species and product fat · onion tolerance"],
        course="meal",
    ),
]
