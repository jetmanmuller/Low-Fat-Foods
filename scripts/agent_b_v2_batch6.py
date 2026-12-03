"""Agent B — v2 batch 6 (B32), answering E42: up to 3 snacks or desserts ≤ 0.8 g that fill a gap (hot savory
snacks). Checked against the published index @3a51232: no egg-drop soup, no pizza, no fish balls.

Conventions as in the other v2 files: as-purchased grams, everything counted, no oil, canned items in the stated
form, drained preparation water said to be discarded. No uncounted dippers or toppings: everything eaten is listed.
Temperatures: dishes with egg white 160 °F; fish mixed with egg white 160 °F (not the 145 °F fish-only endpoint); sauces 165 °F.
"""
from agent_b_v2_recipes import BROTH, EW, GARLIC, LIME, MOZZ, ONION, PEP, SALT, W

BATCH6 = [
    {
        "kind": "snack", "category": "snacks", "name": "Egg-Drop Soup Cup with Creamed Corn",
        "serves": 1, "serving": "1 large mug (about 1 1/2 cups)",
        "method": ["Bring the broth, the 120 g soup water, cream-style corn, grated ginger, onion powder, tamari and pepper to a boil in a small pan (the pepper is cooked in, not sprinkled on afterwards).",
                   "Stir the cornstarch into the counted 15 g cold water and stir it into the boiling soup; simmer 1 min until lightly thickened.",
                   "Beat the egg whites with a fork. With the soup at a steady boil, pour them in a thin stream while stirring slowly, then keep it boiling 1 min more, until the ribbons are fully set and the soup reads 160 °F or higher. Eat hot."],
        "ingredients": [(BROTH, 180, "3/4 cup reduced-sodium chicken broth"), (W, 120, "1/2 cup water (part of the soup)"),
                        ("Corn, sweet, yellow, canned, cream style, regular pack", 60, "1/4 cup canned cream-style corn"),
                        (EW, 66, "2 large egg whites (pasteurized)"), ("Cornstarch", 6, "2 tsp"), (W, 15, "1 Tbsp cold water"),
                        ("Ginger root, raw", 3, "1/2 tsp grated (scrubbed and peeled)"), ("Spices, onion powder", 0.3, "pinch"),
                        ("Soy sauce made from soy (tamari)", 3, "1/2 tsp tamari"), (PEP, 0.1, "pinch")],
    },
    {
        "kind": "snack", "category": "snacks", "name": "English-Muffin Mini Pizza (nonfat mozzarella)",
        "serves": 1, "serving": "1 pizza (half an English muffin)",
        "method": ["Heat the oven or toaster oven to 425 °F.",
                   "Split the English muffin and use one half. Save the other half, sealed, for another day: it is not part of this snack, and eating it too would add about 0.5 g (about 1.2 g in total, over the 1 g snack limit). Toast the half lightly.",
                   "Spread the tomato sauce on the cut side, sprinkle with the oregano and garlic powder, and top with the mozzarella.",
                   "Bake 5–7 min, until the cheese is melted and the sauce is bubbling and steaming (165 °F). Eat hot."],
        "ingredients": [("English muffins, plain, enriched, without calcium propionate(includes sourdough)", 28.5,
                         "1/2 plain English muffin (half of a 57 g muffin)"),
                        ("Tomato products, canned, sauce", 30, "2 Tbsp canned tomato sauce"),
                        (MOZZ, 15, "2 Tbsp shredded nonfat mozzarella (pasteurized, sealed)"),
                        ("Spices, oregano, dried", 0.2, "pinch"), ("Spices, garlic powder", 0.2, "pinch")],
    },
    {
        "kind": "snack", "category": "snacks", "name": "Ginger Pollock Fish Balls with Tamari-Lime Dip",
        "serves": 2, "serving": "half the cooked fish balls by weight (about 4) + half the dip",
        "method": ["Keep the raw fish cold and separate; wash hands, board and tools after handling it.",
                   "Finely chop the pollock, or pulse it in a food processor, with the egg white, cornstarch, half the ginger, the garlic, onion and salt to a sticky paste. With wet hands, roll it into 8 balls of equal raw weight.",
                   "Lower the balls into a pot of gently simmering plain water and poach 5–6 min, until they float, are firm and white all the way through, and the center of the thickest ball reads 160 °F on a thermometer (fish mixed with egg white: 160 °F, not 145 °F). Clean the thermometer between tests. Lift them out with a clean slotted spoon onto a clean plate; the poaching water is discarded and not counted.",
                   "For the dip, using clean tools that have not touched raw fish or egg, simmer the tamari, lime juice, sugar, the rest of the ginger and the counted 10 g water for 1 min. Divide the cooked balls into 2 equal shares by weight (about 4 each) and the dip separately into 2 equal portions."],
        "ingredients": [("Fish, pollock, Alaska, raw (may have been previously frozen)", 120, "about 4 oz Alaska pollock fillet"),
                        (EW, 33, "1 large egg white (pasteurized)"), ("Cornstarch", 10, "1 Tbsp"),
                        ("Ginger root, raw", 6, "1 tsp grated, divided"), (GARLIC, 3, "1 small clove"),
                        (ONION, 15, "1 Tbsp very finely minced"), (SALT, 0.5, "pinch"),
                        ("Soy sauce made from soy (tamari)", 8, "1 1/2 tsp tamari"), (LIME, 10, "2 tsp bottled"),
                        ("Sugars, granulated", 4, "1 tsp"), (W, 10, "2 tsp water for the dip")],
    },
]
