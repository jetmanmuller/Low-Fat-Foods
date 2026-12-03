"""Agent B — batch 7 (B35), Standard v3, answering E54: cooked lean-meat meals ≤ 2.7 g screened now that the user
allows cooked meat (#User 2026-12-03T18:14:54Z) — one each of beef eye of round, pork tenderloin, chicken breast and
fat-free ground turkey (breast) — plus one fish meal. Checked against the index @94f27c3: no beef dish, no pork bowl,
no pita/souvlaki, no meatloaf and no yellowfin tuna steak exist there.

Conventions as in the other files: raw as-purchased grams, everything eaten is counted, no oil, canned items in the
stated form, drained preparation water said to be discarded. Raw meat and fish are cut on their own board and kept
apart from ready-to-eat food. Temperatures: beef and pork whole cuts 145 °F plus a 3-minute rest; poultry and
ground poultry 165 °F; fish 145 °F (cooked through, never rare).
"""
from agent_b_v2_recipes import BROTH, EW, GARLIC, GREEK, LEMON, LIME, ONION, PEP, SALSA, SALT, SCRUBN, SKIM, TOMATO, W, ZUC

RICE = "Rice, white, long-grain, regular, raw, enriched"
GINGER = "Ginger root, raw"
TAMARI = "Soy sauce made from soy (tamari)"
SEPARATE = "Keep the raw meat cold and on its own board; wash hands, board, knife and the thermometer probe after touching it. "

BATCH7 = [
    {
        "kind": "meal", "category": "mains", "name": "Pepper Steak (lean eye of round) with Rice",
        "serves": 1, "serving": "1 plate",
        "method": ["Cook the rice in the counted 150 g water until tender and absorbed (fresh, eat hot).",
                   SEPARATE + "Trim every bit of visible fat from the beef, weigh 55 g, and slice it across the grain into thin strips.",
                   SCRUBN + "Slice the green pepper and onion; grate the ginger and mince the garlic.",
                   "Simmer the pepper, onion, ginger and garlic in the broth in a nonstick pan, covered, 5 min.",
                   "Add the beef strips in one layer and simmer, turning, 3–4 min, until no longer red and a thermometer pushed into a stack of strips reads 145 °F. Take the pan off the heat and let it stand 3 min.",
                   "Stir the cornstarch into the counted 15 g cold water with the tamari and pepper, stir it in, and bring back to a boil until glossy. Serve over the rice."],
        "ingredients": [("Beef, round, eye of round roast, boneless, separable lean only, trimmed to 0\" fat, all grades, raw", 55,
                         "about 2 oz eye of round, all visible fat trimmed"),
                        (RICE, 50, "1/4 cup dry long-grain rice"), (W, 165, "2/3 cup water (150 g for the rice, 15 g for the cornstarch)"),
                        ("Peppers, sweet, green, raw", 90, "1 small green bell pepper"), (ONION, 60, "1/2 small onion"),
                        (GINGER, 5, "1 tsp grated"), (GARLIC, 5, "1 clove"), (BROTH, 100, "scant 1/2 cup reduced-sodium chicken broth"),
                        (TAMARI, 8, "1 1/2 tsp tamari"), ("Cornstarch", 5, "1 1/2 tsp"), (PEP, 0.3, "1/8 tsp")],
    },
    {
        "kind": "meal", "category": "mains", "name": "Pork Tenderloin 'Al Pastor' Rice Bowl with Roasted Pineapple & Salsa",
        "serves": 1, "serving": "1 bowl",
        "method": ["Heat the oven to 425 °F and line two small pans with parchment (no oil or spray). Cook the rice in the counted 150 g water (fresh, eat hot).",
                   SEPARATE + "Trim the pork of visible fat and silver skin, weigh 70 g, and rub it with the chili powder, cumin, oregano, garlic and salt.",
                   "Roast the pork on one pan 14–18 min, until a thermometer in the center reads 145 °F; rest it 3 min, then slice.",
                   SCRUBN + "Drain the pineapple (juice discarded, not counted) and slice the onion. Roast them on the second pan, apart from the raw pork, 12–15 min until browned at the edges.",
                   "Fill the bowl with the rice, sliced pork, pineapple and onion, then add the jarred salsa and the lime juice."],
        "ingredients": [("Pork, fresh, loin, tenderloin, separable lean only, raw", 70, "about 2 1/2 oz pork tenderloin, trimmed"),
                        (RICE, 50, "1/4 cup dry long-grain rice"), (W, 150, "2/3 cup water for the rice"),
                        ("Pineapple, canned, juice pack, drained", 80, "1/2 cup canned pineapple chunks, drained"),
                        (ONION, 40, "1/3 small onion"), ("Spices, chili powder", 0.8, "1/4 tsp"),
                        ("Spices, cumin seed", 0.2, "pinch ground cumin"), ("Spices, oregano, dried", 0.2, "pinch"),
                        (GARLIC, 4, "1 small clove, grated"), (SALT, 0.4, "pinch"), (SALSA, 40, "2 1/2 Tbsp jarred salsa"),
                        (LIME, 10, "2 tsp bottled")],
    },
    {
        "kind": "meal", "category": "mains", "name": "Chicken Souvlaki Pita Half with Tzatziki & Tomato-Cucumber Salad",
        "serves": 1, "serving": "1 filled pita half + salad",
        "method": ["Heat the oven to 425 °F and line a pan with parchment (no oil or spray).",
                   SEPARATE + "Cut the chicken into 1-inch cubes, toss with half the lemon juice, the oregano, salt and pepper, and thread onto a skewer (or spread on the pan).",
                   "Bake 12–15 min, turning once, until a thermometer in the thickest cube reads 165 °F.",
                   SCRUBN + "For the tzatziki, weigh 30 g of the cucumber (peel on) before grating, squeeze it, and stir ALL of the squeezed pulp into the yogurt with the grated garlic and the rest of the lemon juice. Dice the remaining cucumber, the tomato and the onion for the salad.",
                   "Warm the pita half, fill it with the chicken and tzatziki, and serve the salad alongside. Assemble just before eating."],
        "ingredients": [("Chicken, broiler or fryers, breast, skinless, boneless, meat only, raw", 60, "about 2 oz boneless skinless chicken breast"),
                        ("Bread, pita, whole-wheat", 32, "1/2 large whole-wheat pita"), (GREEK, 50, "3 Tbsp nonfat Greek yogurt"),
                        ("Cucumber, with peel, raw", 80, "1/3 cucumber (30 g grated for the tzatziki, 50 g diced)"),
                        (TOMATO, 60, "1/2 small tomato"), (ONION, 15, "1 Tbsp finely diced"), (LEMON, 10, "2 tsp bottled, divided"),
                        (GARLIC, 2, "1/2 small clove"), ("Spices, oregano, dried", 0.3, "1/4 tsp"), (SALT, 0.4, "pinch"),
                        (PEP, 0.1, "pinch")],
    },
    {
        "kind": "meal", "category": "mains",
        "name": "Mini Turkey Meatloaves with Ketchup Glaze, Mashed Potatoes & Green Beans",
        "serves": 2, "serving": "2 mini meatloaves + half the mash + half the green beans",
        "method": ["Heat the oven to 375 °F and line a pan with parchment (no oil or spray).",
                   SEPARATE + "Mix the fat-free ground turkey with the egg white, crushed corn flakes, finely chopped onion, grated carrot, garlic powder, pepper and half the salt. Shape into 4 equal mini loaves and brush the tops with the ketchup.",
                   "Bake 25–30 min, until a thermometer in the center of the thickest loaf reads 165 °F (ground poultry with egg white).",
                   SCRUBN + "Meanwhile cube the potatoes, skin on (weighed raw with skin, matching the USDA item), and boil them in a separate pot of plain water until tender. Drain (water discarded) and mash with the skim milk and the rest of the salt.",
                   "Heat the drained canned green beans (canning liquid discarded) until steaming.",
                   "Serve 2 loaves each, and divide the mash and the green beans into 2 equal portions by weight."],
        "ingredients": [("Ground turkey, fat free, raw", 170, "6 oz fat-free ground turkey (breast)"), (EW, 33, "1 large egg white (pasteurized)"),
                        ("Cereals ready-to-eat, KELLOGG, KELLOGG'S Corn Flakes", 15, "1/2 cup corn flakes, crushed"),
                        (ONION, 60, "1/2 small onion"), ("Carrots, raw", 40, "1 small carrot"), ("Catsup", 30, "2 Tbsp ketchup"),
                        ("Spices, garlic powder", 0.5, "1/4 tsp"), (PEP, 0.2, "pinch"), (SALT, 1, "scant 1/4 tsp, divided"),
                        ("Potatoes, russet, flesh and skin, raw", 400, "2 medium russet potatoes"), (SKIM, 80, "1/3 cup skim milk"),
                        ("Beans, snap, green, canned, regular pack, drained solids", 160, "1 cup canned green beans, drained")],
    },
    {
        "kind": "meal", "category": "mains",
        "name": "Yellowfin Tuna Steak with Pineapple-Ginger Glaze, Rice & Roasted Zucchini",
        "serves": 1, "serving": "1 plate",
        "method": ["Heat the oven to 425 °F and line two pans with parchment (no oil or spray). Cook the rice in the counted 165 g water (fresh, eat hot).",
                   SCRUBN + "Cut the zucchini into half-moons and roast on one pan 15 min.",
                   "Keep the raw fish cold and on its own board. Lay the tuna on the second pan and bake 10–14 min, until opaque all the way through and 145 °F in the center (cooked through, never rare or seared-pink).",
                   "Meanwhile simmer the pineapple with its juice, the grated ginger, garlic and tamari 3 min. Stir the cornstarch into the counted 10 g cold water, stir it in, and boil until glossy.",
                   "Spoon the glaze over the cooked tuna, add the lime juice, and serve with the rice and zucchini."],
        "ingredients": [("Fish, tuna, fresh, yellowfin, raw", 140, "5 oz yellowfin tuna steak"),
                        (RICE, 55, "generous 1/4 cup dry long-grain rice"), (W, 175, "3/4 cup water (165 g for the rice, 10 g for the cornstarch)"),
                        (ZUC, 150, "1 small zucchini"),
                        ("Pineapple, canned, juice pack, solids and liquids", 60, "1/4 cup crushed canned pineapple with its juice"),
                        (GINGER, 5, "1 tsp grated"), (GARLIC, 3, "1 small clove"), (TAMARI, 6, "1 tsp tamari"),
                        ("Cornstarch", 3, "1 tsp"), (LIME, 10, "2 tsp bottled")],
    },
]


# E59–E62 (A126, D85, A128) tightened the handling on all 5 pages after import; mirrored verbatim from E @fc90738
# (approved-recipes/mains/*). NDBs and grams are unchanged (checked equal), so fat is unchanged.
E_FINAL = {'Pepper Steak (lean eye of round) with Rice': {'serving': '1 plate',
                                                'method': ['Heat the oven to 400 °F and line a small pan with '
                                                           'parchment (no oil or spray). Cook the rice in the '
                                                           'counted 150 g water until tender and absorbed (fresh, '
                                                           'eat hot).',
                                                           'Scrub the produce under running water with a clean '
                                                           'brush. Peel and slice the onion, slice the green pepper, '
                                                           'and peel and grate the ginger and garlic. Set them aside '
                                                           'before touching the raw meat.',
                                                           'Keep the raw meat cold and on its own board. Trim every '
                                                           'bit of visible fat from the beef and weigh 55 g as one '
                                                           'compact block about 1½ inches across (thick enough to '
                                                           "probe; don't cut it into strips raw). Lay it on the "
                                                           'lined pan, then wash hands, board, knife and the '
                                                           'thermometer probe with hot soapy water.',
                                                           'Roast the beef about 15–20 min, until a thermometer in '
                                                           'the center of the block reads 145 °F (A126/D85). Let it '
                                                           'rest 3 min, then slice it thinly with a clean knife on a '
                                                           'clean board.',
                                                           'Meanwhile simmer the pepper, onion, ginger and garlic in '
                                                           'the broth in a nonstick pan, covered, 5 min.',
                                                           'Stir the cornstarch into the counted 15 g cold water '
                                                           'with the tamari and pepper, stir it into the vegetables, '
                                                           'and bring back to a boil until glossy. Add the sliced '
                                                           'cooked beef, toss to warm through, and serve over the '
                                                           'rice.']},
 "Pork Tenderloin 'Al Pastor' Rice Bowl with Roasted Pineapple & Salsa": {'serving': '1 bowl',
                                                                          'method': ['Heat the oven to 425 °F and '
                                                                                     'line two small pans with '
                                                                                     'parchment (no oil or spray). '
                                                                                     'Cook the rice in the counted '
                                                                                     '150 g water (fresh, eat hot).',
                                                                                     'Scrub the produce under '
                                                                                     'running water with a clean '
                                                                                     'brush. Peel and slice the '
                                                                                     'onion, and peel and grate the '
                                                                                     'garlic. Drain the pineapple '
                                                                                     '(juice discarded, not '
                                                                                     'counted). Set the onion and '
                                                                                     'pineapple on the second pan '
                                                                                     'before touching the raw meat.',
                                                                                     'Keep the raw meat cold and on '
                                                                                     'its own board. Trim the pork '
                                                                                     'of visible fat and silver '
                                                                                     'skin, weigh 70 g as one piece, '
                                                                                     'and rub it with the chili '
                                                                                     'powder, cumin, oregano, garlic '
                                                                                     'and salt. Lay it on the first '
                                                                                     'pan, then wash hands, board, '
                                                                                     'knife and the thermometer '
                                                                                     'probe with hot soapy water.',
                                                                                     'Roast both pans, keeping them '
                                                                                     'apart: the pork 14–18 min, '
                                                                                     'until a thermometer in the '
                                                                                     'center reads 145 °F, and the '
                                                                                     'pineapple and onion 12–15 min, '
                                                                                     'until browned at the edges. '
                                                                                     'Rest the pork 3 min, then '
                                                                                     'slice it with a clean knife on '
                                                                                     'a clean board.',
                                                                                     'Fill the bowl with the rice, '
                                                                                     'sliced pork, pineapple and '
                                                                                     'onion, then add the jarred '
                                                                                     'salsa and the lime juice.']},
 'Chicken Souvlaki Pita Half with Tzatziki & Tomato-Cucumber Salad': {'serving': '1 filled pita half + salad',
                                                                      'method': ['Heat the oven to 425 °F and line a '
                                                                                 'pan with parchment (no oil or '
                                                                                 'spray).',
                                                                                 'Scrub the produce under running '
                                                                                 'water with a clean brush. Peel the '
                                                                                 'garlic and onion. For the '
                                                                                 'tzatziki, weigh 30 g of the '
                                                                                 'cucumber (peel on), grate and '
                                                                                 'squeeze it. Simmer the grated '
                                                                                 'garlic with half the lemon juice '
                                                                                 'for 1 min, let it cool, and stir '
                                                                                 'it and ALL of the squeezed '
                                                                                 'cucumber pulp into the yogurt '
                                                                                 '(D85: the garlic is heated, not '
                                                                                 'raw). Refrigerate it. Dice the '
                                                                                 'remaining cucumber, the tomato and '
                                                                                 'the onion for the salad, and '
                                                                                 'refrigerate.',
                                                                                 'Keep the raw meat cold and on its '
                                                                                 'own board. Toss the chicken, as '
                                                                                 'one piece at least 1 inch thick, '
                                                                                 'with the rest of the lemon juice, '
                                                                                 'the oregano, salt and pepper, and '
                                                                                 'lay it on the pan. Then wash '
                                                                                 'hands, board, knife and the '
                                                                                 'thermometer probe with hot soapy '
                                                                                 'water.',
                                                                                 'Bake 18–22 min, until a '
                                                                                 'thermometer in the thickest part '
                                                                                 'reads 165 °F (D85: one thick piece '
                                                                                 "can be probed; small cubes can't "
                                                                                 'be). Slice it with a clean knife '
                                                                                 'on a clean board.',
                                                                                 'Warm the pita half, fill it with '
                                                                                 'the chicken and tzatziki, and '
                                                                                 'serve the salad alongside. '
                                                                                 'Assemble just before eating.']},
 'Mini Turkey Meatloaves with Ketchup Glaze, Mashed Potatoes & Green Beans': {'serving': 'half the cooked meatloaf '
                                                                                         'by weight (about 2 loaves) '
                                                                                         '+ half the mash by weight '
                                                                                         '+ half the green beans by '
                                                                                         'weight',
                                                                              'method': ['Heat the oven to 375 °F '
                                                                                         'and line a pan with '
                                                                                         'parchment (no oil or '
                                                                                         'spray).',
                                                                                         'Scrub the produce under '
                                                                                         'running water with a clean '
                                                                                         'brush. Peel and finely '
                                                                                         'chop the onion, peel and '
                                                                                         'grate the carrot, and set '
                                                                                         'them aside. Cube the '
                                                                                         'potatoes, skin on (weighed '
                                                                                         'raw with skin, matching '
                                                                                         'the USDA item), and keep '
                                                                                         'them apart from the raw '
                                                                                         'meat (A126: all produce is '
                                                                                         'prepared before the raw '
                                                                                         'turkey comes out).',
                                                                                         'Keep the raw meat cold and '
                                                                                         'on its own board, with its '
                                                                                         'own bowl and tools. Mix '
                                                                                         'the fat-free ground turkey '
                                                                                         'with the egg white, '
                                                                                         'crushed corn flakes, '
                                                                                         'onion, carrot, garlic '
                                                                                         'powder, pepper and half '
                                                                                         'the salt. Weigh the '
                                                                                         'mixture and shape it into '
                                                                                         '4 loaves of equal weight, '
                                                                                         'then brush the tops with '
                                                                                         'the ketchup. Then wash '
                                                                                         'hands, board, knife and '
                                                                                         'the thermometer probe with '
                                                                                         'hot soapy water, and wash '
                                                                                         'the bowl and tools too.',
                                                                                         'Bake 25–30 min, until a '
                                                                                         'thermometer in the center '
                                                                                         'of the thickest loaf reads '
                                                                                         '165 °F. Turkey mixed with '
                                                                                         'egg white follows the '
                                                                                         'poultry temperature, 165 '
                                                                                         '°F, not the egg 160 °F '
                                                                                         '(D85). Lift the loaves '
                                                                                         'with a clean spatula.',
                                                                                         'Meanwhile boil the '
                                                                                         'potatoes in a separate pot '
                                                                                         'of plain water until '
                                                                                         'tender. Drain (water '
                                                                                         'discarded) and mash with '
                                                                                         'the skim milk and the rest '
                                                                                         'of the salt.',
                                                                                         'Heat the drained canned '
                                                                                         'green beans (canning '
                                                                                         'liquid discarded) until '
                                                                                         'steaming.',
                                                                                         'Weigh the 4 cooked loaves '
                                                                                         'together and give each '
                                                                                         'person half of that weight '
                                                                                         '(about 2 loaves; cut a '
                                                                                         'slice from one if needed). '
                                                                                         'Divide the mash and the '
                                                                                         'green beans separately, '
                                                                                         'each into 2 equal portions '
                                                                                         'by weight (A128). **How to '
                                                                                         'portion (A82):** this '
                                                                                         'makes 2 servings, and the '
                                                                                         'fat figures are per '
                                                                                         'serving. Divide the '
                                                                                         'finished dish evenly: '
                                                                                         'weigh it and serve 1/2 of '
                                                                                         'the weight, splitting '
                                                                                         'sauces, toppings and '
                                                                                         'liquid evenly too. If the '
                                                                                         'serving lists separate '
                                                                                         'items (toast, bread, '
                                                                                         'fruit, jam), divide each '
                                                                                         'one by 2 on its own rather '
                                                                                         'than weighing them '
                                                                                         'together (A102). Cup and '
                                                                                         'count amounts are '
                                                                                         'approximate. Eating two '
                                                                                         'portions doubles the '
                                                                                         'fat.']},
 'Yellowfin Tuna Steak with Pineapple-Ginger Glaze, Rice & Roasted Zucchini': {'serving': '1 plate',
                                                                               'method': ['Heat the oven to 425 °F '
                                                                                          'and line two pans with '
                                                                                          'parchment (no oil or '
                                                                                          'spray). Cook the rice in '
                                                                                          'the counted 165 g water '
                                                                                          '(fresh, eat hot).',
                                                                                          'Scrub the produce under '
                                                                                          'running water with a '
                                                                                          'clean brush. Cut the '
                                                                                          'zucchini into half-moons, '
                                                                                          'and peel and grate the '
                                                                                          'ginger and garlic. Roast '
                                                                                          'the zucchini on one pan '
                                                                                          '15 min.',
                                                                                          'Keep the raw fish cold '
                                                                                          'and on its own board. Lay '
                                                                                          'the tuna on the second '
                                                                                          'pan, then wash hands, '
                                                                                          'board, knife and the '
                                                                                          'thermometer probe with '
                                                                                          'hot soapy water. Bake '
                                                                                          '10–14 min, until opaque '
                                                                                          'all the way through and '
                                                                                          '145 °F in the center '
                                                                                          '(cooked through, never '
                                                                                          'rare or seared-pink).',
                                                                                          'Meanwhile simmer the '
                                                                                          'pineapple with its juice '
                                                                                          '(all 60 g used), the '
                                                                                          'ginger, garlic and tamari '
                                                                                          '3 min. Stir the '
                                                                                          'cornstarch into the '
                                                                                          'counted 10 g cold water, '
                                                                                          'stir it in, and boil '
                                                                                          'until glossy.',
                                                                                          'Lift the tuna with a '
                                                                                          'clean spatula, spoon the '
                                                                                          'glaze over it, add the '
                                                                                          'bottled lime juice, and '
                                                                                          'serve with the rice and '
                                                                                          'zucchini.']}}

for _r in BATCH7:
    _r.update(E_FINAL[_r["name"]])
