"""Agent B — v2 batch 5 (B29), answering E34: up to 3 cholesterol-focused breakfasts ≤ 2.5 g screened.

Titles were reserved in B28 and checked against the published index @e77db5a (no kedgeree, no barley, no beans on
toast). Conventions are the same as the other v2 files: as-purchased grams, everything counted, no oil, canned items
in the stated form, and drained preparation water said to be discarded and not counted.
Cooking temperatures: fish 145 °F; egg whites 160 °F; beans and porridge served steaming (165 °F).
"""
from agent_b_v2_recipes import BROTH, EW, LEMON, ONION, PEP, SALT, SCRUBN, SKIM, TOMATO, W

RICE = "Rice, white, long-grain, regular, raw, enriched"
COD = "Fish, cod, Pacific, raw (may have been previously frozen)"
CIN = "Spices, cinnamon, ground"

BATCH5 = [
    {
        "kind": "meal", "category": "breakfast", "name": "Cod Kedgeree (curried rice with flaked cod, egg whites & peas)",
        "serves": 1, "serving": "1 bowl",
        "method": ["Rinse the rice (rinse water discarded, not counted), then cook it in the counted 165 g water until tender and the water is absorbed (fresh, eat hot).",
                   "Meanwhile bring the broth to a simmer in a small covered pan, add the cod and poach gently 6–8 min, until it flakes and reaches 145 °F on a thermometer. Lift out the fish and keep the broth.",
                   SCRUBN + "Dice the onion and soften it in a nonstick pan with 2 Tbsp of the poaching broth, 4 min. Stir in the curry powder for 30 seconds.",
                   "Add the rice, the drained peas (canning liquid discarded) and the rest of the poaching broth; stir until hot and the broth is absorbed.",
                   "In a separate clean nonstick pan (no oil), scramble the egg whites until fully set and 160 °F. Fold them into the hot rice, flake in the cod, add the lemon juice, salt and pepper, and fold together."],
        "ingredients": [(COD, 110, "about 4 oz Pacific cod fillet"), (RICE, 55, "generous 1/4 cup dry long-grain rice"),
                        (W, 165, "2/3 cup water for the rice"), (BROTH, 120, "1/2 cup reduced-sodium chicken broth (for poaching; all used in the dish)"),
                        (EW, 99, "3 large egg whites (pasteurized)"),
                        ("Peas, green, canned, no salt added, drained solids", 50, "1/3 cup canned no-salt-added peas, drained"),
                        (ONION, 60, "1/2 small onion"), ("Spices, curry powder", 1.5, "3/4 tsp mild curry powder"),
                        (LEMON, 10, "2 tsp bottled"), (SALT, 0.5, "pinch"), (PEP, 0.2, "pinch")],
    },
    {
        "kind": "meal", "category": "breakfast",
        "name": "Warm Pearled-Barley Breakfast Porridge with Apple, Cinnamon & Skim Milk",
        "serves": 1, "serving": "1 large bowl",
        "method": ["Rinse the barley (rinse water poured off, not counted). Simmer it in the counted 300 g water, covered, 40–45 min, stirring now and then, until tender and most of the water is absorbed. Cook it fresh; do not hold cooked barley warm.",
                   SCRUBN + "Core and dice the apple, skin on. Add it with the cinnamon and brown sugar for the last 10 min.",
                   "Whisk the dry milk into the skim milk, stir it into the barley, and heat until steaming (165 °F), stirring. Add the vanilla and eat hot."],
        "ingredients": [("Barley, pearled, raw", 45, "scant 1/4 cup dry pearled barley"),
                        (W, 300, "1 1/4 cups water (simmered and absorbed)"),
                        ("Apples, raw, with skin", 120, "1 small apple"), (CIN, 0.5, "1/4 tsp"), ("Sugars, brown", 8, "2 tsp"),
                        (SKIM, 245, "1 cup skim milk"),
                        ("Milk, dry, nonfat, instant, with added vitamin A and vitamin D", 15, "3 Tbsp instant nonfat dry milk"),
                        ("Vanilla extract", 2, "1/2 tsp")],
    },
    {
        "kind": "meal", "category": "breakfast",
        "name": "Beans on Whole-Wheat Toast with an Egg-White Scramble & Warm Tomato",
        "serves": 1, "serving": "1 plate",
        "method": ["Heat the vegetarian baked beans in a small pan until bubbling all the way through (165 °F).",
                   SCRUBN + "Halve the tomato and warm it cut-side down in a nonstick pan (no oil), 3–4 min; lift it onto the plate.",
                   "In a separate clean nonstick pan (no oil), scramble the egg whites with the pepper and salt until fully set and 160 °F, so raw white never touches the tomato.",
                   "Toast the bread and spoon the beans over it; serve with the eggs and tomato."],
        "ingredients": [("Beans, baked, canned, plain or vegetarian", 200, "3/4 cup vegetarian baked beans (with their sauce)"),
                        ("Bread, whole-wheat, commercially prepared", 28, "1 slice whole-wheat bread"),
                        (EW, 99, "3 large egg whites (pasteurized)"), (TOMATO, 120, "1 medium tomato"),
                        (PEP, 0.2, "pinch"), (SALT, 0.3, "pinch")],
    },
]
