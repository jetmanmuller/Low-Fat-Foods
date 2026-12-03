"""Standard v3 (#User decisions, issue #1, 2026-12-03T18:14:54Z): B-proposed pages that used shellfish, a whole egg, or ham /
Canadian bacon are replaced by E's recounted v3 versions (E54 @94f27c3), copied here verbatim (NDB descriptions, grams,
E's ingredient labels and methods) so B's source matches the published pages. Seafood other than fish, nuts,
sauerkraut, whole egg/yolk and pork deli or cured meat are not allowed; cod and low-fat deli turkey replace them.
"""

V3_REPLACEMENTS = {'Garlic Shrimp Marinara Spaghetti': {'name': 'Garlic Cod Marinara Spaghetti',
                                      'serves': 1,
                                      'serving': '1 large plate',
                                      'method': ['Boil the spaghetti in plenty of unsalted water per the package; '
                                                 'drain (the cooking water is poured off and not counted).',
                                                 'Water-sauté the onion and garlic in 2 Tbsp of the water 3 min. Add '
                                                 'the crushed tomatoes, basil, oregano, cayenne and the 0.5 g salt '
                                                 'and simmer 10 min.',
                                                 'On a separate board, cut the cod into 1-inch chunks. Lay them in '
                                                 'the simmering sauce, cover and cook 5–6 min without stirring hard, '
                                                 'until opaque, flaking with a fork and 145 °F in the thickest '
                                                 'piece. Toss gently with the spaghetti.'],
                                      'ingredients': [('Fish, cod, Pacific, raw (may have been previously frozen)',
                                                       100,
                                                       '3.5 oz raw Pacific cod fillet (100 g)'),
                                                      ('Pasta, dry, enriched', 50, '1.75 oz dry spaghetti (50 g)'),
                                                      ('Tomatoes, crushed, canned',
                                                       200,
                                                       '3/4 cup tomatoes, crushed (200 g)'),
                                                      ('Onions, raw', 50, '1/3 cup chopped onions (50 g)'),
                                                      ('Garlic, raw', 6, '2 cloves garlic (6 g)'),
                                                      ('Spices, basil, dried', 0.5, '1/2 tsp dried basil (0.5 g)'),
                                                      ('Spices, oregano, dried',
                                                       0.3,
                                                       '1/4 tsp dried oregano (0.3 g)'),
                                                      ('Spices, pepper, red or cayenne',
                                                       0.1,
                                                       'pinch cayenne pepper (0.1 g)'),
                                                      ('Salt, table', 0.5, 'pinch table salt (0.5 g)'),
                                                      ('Beverages, water, tap, municipal',
                                                       30,
                                                       '2 Tbsp tap water (30 g)')],
                                      'source': 'E54 94f27c3 '
                                                'approved-recipes/mains/garlic-cod-marinara-spaghetti.md'},
 'Sheet-Pan Lemon-Garlic Shrimp with Red Potatoes & Zucchini': {'name': 'Sheet-Pan Lemon-Garlic Cod with Red '
                                                                        'Potatoes & Zucchini',
                                                                'serves': 1,
                                                                'serving': 'whole pan',
                                                                'method': ['Scrub the produce under running water '
                                                                           'with a clean brush. Heat the oven to 425 '
                                                                           '°F and line a sheet pan with parchment '
                                                                           '(no oil or spray). Cut the potatoes into '
                                                                           '3/4-inch pieces, toss with half the '
                                                                           'paprika and salt, and roast 20 min.',
                                                                           'Add the zucchini half-moons to the pan '
                                                                           'and roast 8 min.',
                                                                           'On a separate board, toss the cod with '
                                                                           'the garlic, lemon juice, the rest of the '
                                                                           'paprika and salt, and the pepper. Lay it '
                                                                           'on a second parchment-lined pan, kept '
                                                                           'apart from the vegetables, and roast '
                                                                           '10–12 min, until opaque, flaking with a '
                                                                           'fork and 145 °F in the thickest part. '
                                                                           'Then serve it with the hot vegetables '
                                                                           '(raw fish never touches the cooked '
                                                                           'vegetables).'],
                                                                'ingredients': [('Fish, cod, Pacific, raw (may have '
                                                                                 'been previously frozen)',
                                                                                 100,
                                                                                 '3.5 oz raw Pacific cod fillet (100 '
                                                                                 'g)'),
                                                                                ('Potatoes, red, flesh and skin, raw',
                                                                                 250,
                                                                                 '2 medium red potatoes (250 g)'),
                                                                                ('Squash, summer, zucchini, includes '
                                                                                 'skin, raw',
                                                                                 150,
                                                                                 '1 small zucchini (150 g)'),
                                                                                ('Garlic, raw',
                                                                                 6,
                                                                                 '2 cloves, minced garlic (6 g)'),
                                                                                ('Lemon juice from concentrate, '
                                                                                 'canned or bottled',
                                                                                 15,
                                                                                 '1 Tbsp bottled lemon juice from '
                                                                                 'concentrate (15 g)'),
                                                                                ('Spices, paprika',
                                                                                 0.5,
                                                                                 '1/4 tsp paprika (0.5 g)'),
                                                                                ('Salt, table',
                                                                                 0.6,
                                                                                 'pinch table salt (0.6 g)'),
                                                                                ('Spices, pepper, black',
                                                                                 0.1,
                                                                                 'pinch black pepper (0.1 g)')],
                                                                'source': 'E54 94f27c3 '
                                                                          'approved-recipes/mains/sheet-pan-lemon-garlic-cod-with-red-potatoes-and-zucchini.md'},
 "Crab & Pea 'Fried' Rice (no oil)": {'name': "Cod & Pea 'Fried' Rice (no oil)",
                                      'serves': 1,
                                      'serving': '1 large bowl',
                                      'method': ['Cook the rice in 150 g of the counted water; spread it out to cool '
                                                 'slightly (or use freshly cooked rice).',
                                                 'Poach the cod in a covered pan with a little extra water (poured '
                                                 'off and not counted) for 6–8 min, until opaque, flaking with a '
                                                 'fork and 145 °F in the thickest part. Lift it onto a clean plate '
                                                 'and flake it.',
                                                 'Scrub the produce under running water with a clean brush. Soften '
                                                 'the diced carrot, onion and grated ginger in a nonstick pan with '
                                                 'the remaining 30 g of the counted water, 4 min. Add the rice and '
                                                 'the drained peas.',
                                                 'In a separate clean nonstick pan (no oil), scramble the egg whites '
                                                 'until fully set and 160 °F on a thermometer, so raw white touches '
                                                 'no other food (A106). Fold the cooked whites and the flaked cod '
                                                 'into the rice with the soy sauce, and heat the whole mixture until '
                                                 'steaming (165 °F).'],
                                      'ingredients': [('Fish, cod, Pacific, raw (may have been previously frozen)',
                                                       100,
                                                       '3.5 oz raw Pacific cod fillet (100 g)'),
                                                      ('Rice, white, long-grain, regular, raw, enriched',
                                                       60,
                                                       '1/3 cup dry rice (60 g)'),
                                                      ('Beverages, water, tap, municipal',
                                                       180,
                                                       '2/3 cup + 2 Tbsp water (180 g: 150 g for the rice, 30 g for '
                                                       'the vegetables)'),
                                                      ('Egg, white, raw, fresh', 66, '2 large egg whites (66 g)'),
                                                      ('Peas, green, canned, drained solids, rinsed in tap water',
                                                       60,
                                                       'scant 1/2 cup canned green peas, drained and rinsed (60 g, '
                                                       'weighed after rinsing)'),
                                                      ('Carrots, raw', 50, '1 small carrot (50 g)'),
                                                      ('Onions, raw', 30, '3 Tbsp onions (30 g)'),
                                                      ('Ginger root, raw', 5, '1 tsp grated fresh ginger (5 g)'),
                                                      ('Soy sauce made from soy and wheat (shoyu)',
                                                       10,
                                                       '2 tsp soy sauce made from soy and wheat (shoyu) (10 g)')],
                                      'source': 'E54 94f27c3 approved-recipes/mains/cod-and-pea-fried-rice.md'},
 "Breakfast 'Fried' Rice with Egg Whites & Lean Ham (no oil)": {'name': "Breakfast 'Fried' Rice with Egg Whites & "
                                                                        'Deli Turkey (no oil)',
                                                                'serves': 1,
                                                                'serving': '1 bowl',
                                                                'method': ['Cook the rice in 1/2 cup of the water, '
                                                                           'covered, 18 min (or use freshly cooked '
                                                                           'rice).',
                                                                           'Scrub the produce under running water '
                                                                           'with a clean brush. Cook the diced deli '
                                                                           'turkey, carrot and onion in a nonstick '
                                                                           'pan with the remaining 2 Tbsp water, 4 '
                                                                           'min, until the turkey is steaming (165 '
                                                                           '°F). Add the rice and the drained, '
                                                                           'rinsed peas.',
                                                                           'In a separate clean nonstick pan (no '
                                                                           'oil), scramble the egg whites until '
                                                                           'fully set and 160 °F on a thermometer, '
                                                                           'so raw white touches no other food '
                                                                           '(A106). Fold the cooked whites into the '
                                                                           'rice with the soy sauce and heat until '
                                                                           'steaming (165 °F) (B31).'],
                                                                'ingredients': [('Rice, white, long-grain, regular, '
                                                                                 'raw, enriched',
                                                                                 45,
                                                                                 '1/4 cup dry rice (45 g)'),
                                                                                ('Beverages, water, tap, municipal',
                                                                                 150,
                                                                                 '1/2 cup + 2 Tbsp tap water (150 '
                                                                                 'g)'),
                                                                                ('Turkey breast, low salt, '
                                                                                 'prepackaged or deli, luncheon meat',
                                                                                 30,
                                                                                 '1 oz low-fat, low-salt deli turkey '
                                                                                 'breast (30 g)'),
                                                                                ('Egg, white, raw, fresh',
                                                                                 132,
                                                                                 '4 large egg whites (132 g)'),
                                                                                ('Peas, green, canned, drained '
                                                                                 'solids, rinsed in tap water',
                                                                                 40,
                                                                                 '1/4 cup canned green peas, drained '
                                                                                 'and rinsed (40 g weighed after '
                                                                                 'rinsing)'),
                                                                                ('Carrots, raw',
                                                                                 40,
                                                                                 '1/2 carrot (40 g)'),
                                                                                ('Onions, raw',
                                                                                 30,
                                                                                 '3 Tbsp onions (30 g)'),
                                                                                ('Soy sauce made from soy and wheat '
                                                                                 '(shoyu)',
                                                                                 5,
                                                                                 '1 tsp soy sauce made from soy and '
                                                                                 'wheat (shoyu) (5 g)')],
                                                                'source': 'E54 94f27c3 '
                                                                          'approved-recipes/breakfast/breakfast-fried-rice-with-egg-whites-and-deli-turkey.md'},
 'Canadian Bacon & Egg-White English Muffin with an Orange': {'name': 'Deli Turkey & Egg-White English Muffin with '
                                                                      'an Orange',
                                                              'serves': 1,
                                                              'serving': '1 sandwich + 1 orange',
                                                              'method': ['Heat the deli turkey in a dry nonstick pan '
                                                                         'until steaming hot (165 °F).',
                                                                         'Move the turkey to a clean plate. Cook the '
                                                                         'egg whites as a flat round in the pan '
                                                                         'until fully set and 160 °F on a '
                                                                         'thermometer, without touching the cooked '
                                                                         'turkey (A105/D71 pattern). Top with the '
                                                                         'mozzarella to melt.',
                                                                         'Scrub the produce under running water with '
                                                                         'a clean brush. Toast the muffin and build '
                                                                         'the sandwich with the turkey, egg and '
                                                                         'tomato slice. Peel the orange to serve '
                                                                         'alongside.'],
                                                              'ingredients': [('English muffins, whole-wheat',
                                                                               66,
                                                                               '1 whole-wheat English muffin (66 g)'),
                                                                              ('Turkey breast, low salt, prepackaged '
                                                                               'or deli, luncheon meat',
                                                                               28,
                                                                               '1 oz low-fat, low-salt deli turkey '
                                                                               'breast (28 g)'),
                                                                              ('Egg, white, raw, fresh',
                                                                               99,
                                                                               '3 large egg whites (99 g)'),
                                                                              ('Cheese, mozzarella, nonfat',
                                                                               21,
                                                                               '1 slice nonfat mozzarella cheese (21 '
                                                                               'g)'),
                                                                              ('Tomatoes, red, ripe, raw, year round '
                                                                               'average',
                                                                               30,
                                                                               '1 slice tomatoes (30 g)'),
                                                                              ('Spices, pepper, black',
                                                                               0.1,
                                                                               'pinch black pepper (0.1 g)'),
                                                                              ('Oranges, raw, all commercial '
                                                                               'varieties',
                                                                               140,
                                                                               '1 medium orange (140 g)')],
                                                              'source': 'E54 94f27c3 '
                                                                        'approved-recipes/breakfast/deli-turkey-and-egg-white-english-muffin-with-an-orange.md'},
 'Cajun Red Beans & Rice with Lean Smoked Ham': {'name': 'Cajun Red Beans & Rice with Deli Turkey',
                                                 'serves': 1,
                                                 'serving': '1 bowl',
                                                 'method': ['Cook the rice in 110 g of the counted water, covered, '
                                                            '18 min.',
                                                            'Scrub the produce under running water with a clean '
                                                            'brush. Soften the diced deli turkey, green pepper, '
                                                            'onion and garlic in the remaining 30 g of the counted '
                                                            'water, 5 min. Add the beans with their liquid, the '
                                                            'canned tomatoes and the spices.',
                                                            'Simmer 12 min, mashing a few beans to thicken, until '
                                                            'steaming hot (165 °F). Serve over the rice.'],
                                                 'ingredients': [('Beans, kidney, red, mature seeds, canned, solids '
                                                                  'and liquids',
                                                                  130,
                                                                  '1/2 cup canned red kidney beans, with their '
                                                                  'liquid (130 g)'),
                                                                 ('Rice, white, long-grain, regular, raw, enriched',
                                                                  45,
                                                                  '1/4 cup dry rice (45 g)'),
                                                                 ('Beverages, water, tap, municipal',
                                                                  140,
                                                                  '1/2 cup + 2 Tbsp water (140 g: 110 g for the '
                                                                  'rice, 30 g for the sauté)'),
                                                                 ('Turkey breast, low salt, prepackaged or deli, '
                                                                  'luncheon meat',
                                                                  40,
                                                                  '1.4 oz low-fat, low-salt deli turkey breast (40 '
                                                                  'g)'),
                                                                 ('Peppers, sweet, green, raw',
                                                                  60,
                                                                  '1/2 bell pepper (60 g)'),
                                                                 ('Onions, raw', 50, '1/3 cup onions (50 g)'),
                                                                 ('Garlic, raw', 3, '1 clove garlic (3 g)'),
                                                                 ('Tomatoes, red, ripe, canned, packed in tomato '
                                                                  'juice',
                                                                  60,
                                                                  '1/4 cup canned tomatoes, with their juice (60 g)'),
                                                                 ('Spices, paprika', 0.3, '1/8 tsp paprika (0.3 g)'),
                                                                 ('Spices, pepper, red or cayenne',
                                                                  0.1,
                                                                  'pinch cayenne pepper (0.1 g)'),
                                                                 ('Spices, thyme, dried',
                                                                  0.2,
                                                                  'pinch dried thyme (0.2 g)')],
                                                 'source': 'E54 94f27c3 '
                                                           'approved-recipes/mains/cajun-red-beans-and-rice-with-deli-turkey.md'},
 'Potato & Pepper Egg-White Frittata (one whole egg) with Whole-Wheat Toast': {'name': 'Potato & Pepper Egg-White '
                                                                                       'Frittata with Whole-Wheat '
                                                                                       'Toast',
                                                                               'serves': 4,
                                                                               'serving': '1/4 frittata + 1 slice '
                                                                                          'toast with jam',
                                                                               'method': ['Scrub the produce under '
                                                                                          'running water with a '
                                                                                          'clean brush. Dice the '
                                                                                          'potatoes and simmer them '
                                                                                          'in water for 8 min, until '
                                                                                          'just tender. Drain.',
                                                                                          'In a nonstick ovenproof '
                                                                                          'skillet, soften the onion '
                                                                                          'and red pepper in 3 Tbsp '
                                                                                          'water (no oil), 5 min. '
                                                                                          'Add the potatoes.',
                                                                                          'Whisk all the egg whites, '
                                                                                          'skim milk, oregano, salt '
                                                                                          'and pepper. Pour over the '
                                                                                          'vegetables, sprinkle with '
                                                                                          'the mozzarella, and cook '
                                                                                          'on low 5 min.',
                                                                                          'Bake at 375 °F for 15–18 '
                                                                                          'min, until fully set and '
                                                                                          '160 °F in the center. Cut '
                                                                                          'into 4 and serve each '
                                                                                          'piece with a slice of '
                                                                                          'toast and 1 Tbsp jam. '
                                                                                          '**How to portion (A82):** '
                                                                                          'this makes 4 servings, '
                                                                                          'and the fat figures are '
                                                                                          'per serving. Divide the '
                                                                                          'finished dish evenly: '
                                                                                          'weigh it and serve 1/4 of '
                                                                                          'the weight, splitting '
                                                                                          'sauces, toppings and '
                                                                                          'liquid evenly too. If the '
                                                                                          'serving lists separate '
                                                                                          'items (toast, bread, '
                                                                                          'fruit, jam), divide each '
                                                                                          'one by 4 on its own '
                                                                                          'rather than weighing them '
                                                                                          'together (A102). Cup and '
                                                                                          'count amounts are '
                                                                                          'approximate. Eating two '
                                                                                          'portions doubles the '
                                                                                          'fat.'],
                                                                               'ingredients': [('Egg, white, raw, '
                                                                                                'fresh',
                                                                                                446,
                                                                                                'about 13–14 large '
                                                                                                'egg whites (or 1 '
                                                                                                '3/4 cups + 2 Tbsp '
                                                                                                'pasteurized carton '
                                                                                                'whites) (446 g)'),
                                                                                               ('Potatoes, red, '
                                                                                                'flesh and skin, raw',
                                                                                                400,
                                                                                                '3 medium red '
                                                                                                'potatoes (400 g)'),
                                                                                               ('Peppers, sweet, '
                                                                                                'red, raw',
                                                                                                150,
                                                                                                '1 large red pepper '
                                                                                                '(150 g)'),
                                                                                               ('Onions, raw',
                                                                                                110,
                                                                                                '1 medium onion (110 '
                                                                                                'g)'),
                                                                                               ('Milk, nonfat, '
                                                                                                'fluid, with added '
                                                                                                'vitamin A and '
                                                                                                'vitamin D (fat free '
                                                                                                'or skim)',
                                                                                                60,
                                                                                                '1/4 cup nonfat '
                                                                                                '(skim) milk (60 g)'),
                                                                                               ('Cheese, mozzarella, '
                                                                                                'nonfat',
                                                                                                56,
                                                                                                '1/2 cup shredded '
                                                                                                'nonfat mozzarella '
                                                                                                'cheese (56 g)'),
                                                                                               ('Spices, oregano, '
                                                                                                'dried',
                                                                                                0.5,
                                                                                                '1/2 tsp dried '
                                                                                                'oregano (0.5 g)'),
                                                                                               ('Salt, table',
                                                                                                2,
                                                                                                '1/3 tsp table salt '
                                                                                                '(2 g)'),
                                                                                               ('Spices, pepper, '
                                                                                                'black',
                                                                                                0.3,
                                                                                                'pinch black pepper '
                                                                                                '(0.3 g)'),
                                                                                               ('Bread, whole-wheat, '
                                                                                                'commercially '
                                                                                                'prepared',
                                                                                                128,
                                                                                                '4 slices '
                                                                                                'whole-wheat bread '
                                                                                                '(128 g)'),
                                                                                               ('Jams and preserves',
                                                                                                80,
                                                                                                '4 Tbsp jam jams and '
                                                                                                'preserves (80 g)'),
                                                                                               ('Beverages, water, '
                                                                                                'tap, municipal',
                                                                                                45,
                                                                                                '3 Tbsp water for '
                                                                                                'softening the '
                                                                                                'vegetables (45 g)')],
                                                                               'source': 'E54 94f27c3 '
                                                                                         'approved-recipes/breakfast/potato-and-pepper-egg-white-frittata-with-whole-wheat-toast.md'},
 'Ginger Scallop & Vegetable Rice (no oil)': {'name': 'Ginger Cod & Vegetable Rice (no oil)',
                                              'serves': 1,
                                              'serving': '1 large bowl',
                                              'method': ['Simmer the rice in 3/4 cup of the water, covered, 18 min.',
                                                         'Scrub the produce under running water with a clean brush. '
                                                         'Slice the bell pepper, carrot and summer squash. '
                                                         'Water-sauté them with the ginger, garlic and drained '
                                                         'bamboo shoots in 2 Tbsp of the water, 4 min.',
                                                         'On a separate board, cut the cod into 1-inch pieces. Lay '
                                                         'them on the vegetables, cover and cook 4–5 min, turning '
                                                         'once gently, until opaque, flaking with a fork and 145 °F. '
                                                         'Stir the shoyu, sugar, cornstarch and the last 2 Tbsp of '
                                                         'water together, pour it in, and boil 1 min until glossy. '
                                                         'Serve over the rice.'],
                                              'ingredients': [('Fish, cod, Pacific, raw (may have been previously '
                                                               'frozen)',
                                                               150,
                                                               '5 oz raw Pacific cod fillet (150 g)'),
                                                              ('Rice, white, long-grain, regular, raw, enriched',
                                                               70,
                                                               '1/3 cup + 1 Tbsp raw white rice (70 g)'),
                                                              ('Peppers, sweet, red, raw',
                                                               80,
                                                               '1/2 bell pepper (80 g)'),
                                                              ('Carrots, raw', 60, '1 small carrots (60 g)'),
                                                              ('Squash, summer, zucchini, includes skin, raw',
                                                               80,
                                                               '1/2 small summer squash (80 g)'),
                                                              ('Bamboo shoots, canned, drained solids',
                                                               60,
                                                               '1/3 cup canned bamboo shoots (60 g)'),
                                                              ('Ginger root, raw',
                                                               6,
                                                               '1 Tbsp grated fresh ginger (6 g)'),
                                                              ('Garlic, raw', 6, '2 cloves garlic (6 g)'),
                                                              ('Soy sauce made from soy and wheat (shoyu), low '
                                                               'sodium',
                                                               16,
                                                               '1 Tbsp low-sodium soy sauce made from soy and wheat '
                                                               '(shoyu), low sodium (16 g)'),
                                                              ('Sugars, granulated',
                                                               4,
                                                               '1 tsp granulated sugar (4 g)'),
                                                              ('Cornstarch', 6, '2 tsp cornstarch (6 g)'),
                                                              ('Beverages, water, tap, municipal',
                                                               240,
                                                               '3/4 cup + 4 Tbsp tap water (240 g)')],
                                              'source': 'E54 94f27c3 '
                                                        'approved-recipes/mains/ginger-cod-and-vegetable-rice.md'}}

# Standard v4 (#User 2026-12-03T20:44:14Z, many-part produce): E66 @4abb915 versions of the 4 B-origin pages that
# used raisins, scallions or celery, copied verbatim the same way.
V4_REPLACEMENTS = {'Apple-Raisin Oat Porridge with Greek Yogurt': {'name': 'Apple-Apricot Oat Porridge with Greek Yogurt',
                                                 'serves': 1,
                                                 'serving': '1 bowl',
                                                 'method': ['Scrub the produce under running water with a clean '
                                                            'brush. Dice the apple (skin on). Simmer it with the '
                                                            'water, dried apricots, cinnamon and salt for 3 min.',
                                                            'Stir in the oats and cook 5 min (old-fashioned) or 1–2 '
                                                            'min (quick), stirring. Top with the Greek yogurt.'],
                                                 'ingredients': [('Cereals, oats, regular and quick, not fortified, '
                                                                  'dry',
                                                                  25,
                                                                  'scant 1/3 cup dry oats (25 g)'),
                                                                 ('Beverages, water, tap, municipal',
                                                                  240,
                                                                  '1 cup tap water (240 g)'),
                                                                 ('Apples, raw, with skin',
                                                                  100,
                                                                  '1/2 large apple (100 g)'),
                                                                 ('Apricots, dried, sulfured, uncooked',
                                                                  10,
                                                                  '10 g dried apricots, chopped (replaces raisins)'),
                                                                 ('Spices, cinnamon, ground',
                                                                  0.5,
                                                                  '1/4 tsp ground cinnamon (0.5 g)'),
                                                                 ('Salt, table', 0.3, 'pinch table salt (0.3 g)'),
                                                                 ('Yogurt, Greek, plain, nonfat',
                                                                  85,
                                                                  '1/3 cup nonfat Greek yogurt (85 g)')],
                                                 'source': 'E66 4abb915 '
                                                           'approved-recipes/breakfast/apple-apricot-oat-porridge-with-greek-yogurt.md'},
 'Ginger Chicken Rice Congee': {'name': 'Ginger Chicken Rice Congee',
                                'serves': 2,
                                'serving': 'about 2 cups',
                                'method': ['Rinse the rice. Simmer it with the broth, water and ginger, partly '
                                           'covered, for 45–60 min, stirring now and then, until creamy.',
                                           'Dice the chicken small and stir it in for the last 10 min, until it '
                                           'reaches 165 °F.',
                                           'Season with the soy sauce and white pepper and top with the thinly '
                                           'chopped onion (simmer them 1 min if you prefer them cooked). **How to '
                                           'portion (A82):** this makes 2 servings, and the fat figures are per '
                                           'serving. Divide the finished dish evenly: weigh it and serve 1/2 of the '
                                           'weight, splitting sauces, toppings and liquid evenly too. If the serving '
                                           'lists separate items (toast, bread, fruit, jam), divide each one by 2 on '
                                           'its own rather than weighing them together (A102). Cup and count amounts '
                                           'are approximate. Eating two portions doubles the fat.'],
                                'ingredients': [('Rice, white, long-grain, regular, raw, enriched',
                                                 90,
                                                 '1/2 cup dry rice (90 g)'),
                                                ('Soup, chicken broth, less/reduced sodium, ready to serve',
                                                 720,
                                                 '3 cups reduced-sodium chicken broth (720 g)'),
                                                ('Beverages, water, tap, municipal', 480, '2 cups tap water (480 g)'),
                                                ('Ginger root, raw',
                                                 12,
                                                 '1-inch piece, peeled and sliced fresh ginger (12 g)'),
                                                ('Chicken, broiler or fryers, breast, skinless, boneless, meat only, '
                                                 'raw',
                                                 120,
                                                 '4 oz chicken breast (120 g)'),
                                                ('Soy sauce made from soy and wheat (shoyu)',
                                                 10,
                                                 '2 tsp soy sauce made from soy and wheat (shoyu) (10 g)'),
                                                ('Spices, pepper, white', 0.3, 'pinch white pepper (0.3 g)'),
                                                ('Onions, raw',
                                                 20,
                                                 '20 g onion, peeled and finely chopped (replaces scallions)')],
                                'source': 'E66 4abb915 approved-recipes/breakfast/ginger-chicken-rice-congee.md'},
 'Chicken Noodle Soup': {'name': 'Chicken Noodle Soup',
                         'serves': 4,
                         'serving': '~2 cups (1/4 of pot)',
                         'method': ['Scrub the produce under running water with a clean brush. Dice the carrots, '
                                    'green pepper and onion. Simmer them with the garlic, thyme and pepper in the '
                                    'broth, covered, 10 min.',
                                    'Add the diced chicken and simmer 10 min, until it reaches 165 °F. Add the dry '
                                    'pasta and simmer 8–10 min until tender. Stir in the parsley. **How to portion '
                                    '(A82):** this makes 4 servings, and the fat figures are per serving. Divide the '
                                    'finished dish evenly: weigh it and serve 1/4 of the weight, splitting sauces, '
                                    'toppings and liquid evenly too. If the serving lists separate items (toast, '
                                    'bread, fruit, jam), divide each one by 4 on its own rather than weighing them '
                                    'together (A102). Cup and count amounts are approximate. Eating two portions '
                                    'doubles the fat.'],
                         'ingredients': [('Chicken, broiler or fryers, breast, skinless, boneless, meat only, raw',
                                          280,
                                          '10 oz raw chicken breast (280 g)'),
                                         ('Pasta, dry, enriched',
                                          160,
                                          '2 cups dry egg-free noodles or rotini pasta, dry (160 g)'),
                                         ('Carrots, raw', 150, '2 medium carrots (150 g)'),
                                         ('Peppers, sweet, green, raw',
                                          100,
                                          '100 g green bell pepper, diced (replaces celery)'),
                                         ('Onions, raw', 150, '1 medium onions (150 g)'),
                                         ('Garlic, raw', 8, '3 cloves garlic (8 g)'),
                                         ('Spices, thyme, dried', 0.5, '1/2 tsp dried thyme (0.5 g)'),
                                         ('Spices, parsley, dried', 1, '1 Tbsp dried parsley (1 g)'),
                                         ('Spices, pepper, black', 0.3, '1/8 tsp black pepper (0.3 g)'),
                                         ('Soup, chicken broth, less/reduced sodium, ready to serve',
                                          1440,
                                          '6 cups reduced-sodium chicken broth (1440 g)')],
                         'source': 'E66 4abb915 approved-recipes/soups-and-stews/chicken-noodle-soup.md'},
 'Corn Flake, Pretzel & Raisin Crunch Mix': {'name': 'Corn Flake, Pretzel & Apricot Crunch Mix',
                                             'serves': 1,
                                             'serving': 'about 1 cup',
                                             'method': ['Toss the cereal, broken pretzels, dried apricots and '
                                                        'cinnamon together. Store sealed.'],
                                             'ingredients': [("Cereals ready-to-eat, KELLOGG, KELLOGG'S Corn Flakes",
                                                              15,
                                                              '2/3 cup plain corn flakes (15 g)'),
                                                             ('Snacks, pretzels, hard, plain, salted',
                                                              10,
                                                              '5 small twists snacks, pretzels (10 g)'),
                                                             ('Apricots, dried, sulfured, uncooked',
                                                              15,
                                                              '15 g dried apricots, chopped (replaces raisins)'),
                                                             ('Spices, cinnamon, ground',
                                                              0.3,
                                                              'pinch ground cinnamon (0.3 g)')],
                                             'source': 'E66 4abb915 '
                                                       'approved-recipes/snacks/corn-flake-pretzel-and-apricot-crunch-mix.md'}}
V3_REPLACEMENTS.update(V4_REPLACEMENTS)

# Standard v5 (#User 2026-12-03T21:18:57Z: dried split peas NO): E70 @f75f082 lentil version of the B27 soup.
V5_REPLACEMENTS = {'Smoky Split Pea & Potato Soup (no ham) with Whole-Wheat Pita': {'name': 'Smoky Lentil & Potato Soup (no ham) with '
                                                                          'Whole-Wheat Pita',
                                                                  'serves': 2,
                                                                  'serving': '1/2 of the cooked soup by weight + 1/2 '
                                                                             'pita (32 g) on the side',
                                                                  'method': ['Rinse the dry lentils in a strainer '
                                                                             'and pick out any stones; the rinse '
                                                                             'water is poured off and not counted.',
                                                                             'Scrub the produce under running water '
                                                                             'with a clean brush. Dice the potato '
                                                                             '(skin on, matching the USDA item), '
                                                                             'carrots and onion; mince the garlic.',
                                                                             'Put the lentils, vegetables, garlic, '
                                                                             'broth, the counted 720 g water, smoked '
                                                                             'paprika and pepper in a pot. Bring to '
                                                                             'a full boil, then cover and simmer '
                                                                             '35–45 min, stirring now and then, '
                                                                             'until the lentils are very soft and '
                                                                             'starting to fall apart.',
                                                                             'Mash or blend part of the soup for a '
                                                                             'thick texture. Stir in the lemon juice '
                                                                             'and salt and bring back to a boil '
                                                                             'before serving.',
                                                                             'Warm the pita and cut it in half; '
                                                                             'serve half a pita with each bowl. '
                                                                             'Divide the soup into 2 equal portions '
                                                                             'by weight.'],
                                                                  'ingredients': [('Lentils, raw',
                                                                                   140,
                                                                                   '2/3 cup dry lentils, brown or '
                                                                                   'green (140 g)'),
                                                                                  ('Potatoes, red, flesh and skin, '
                                                                                   'raw',
                                                                                   200,
                                                                                   '1 medium red potato (200 g)'),
                                                                                  ('Carrots, raw',
                                                                                   150,
                                                                                   '2 medium carrots (150 g)'),
                                                                                  ('Onions, raw',
                                                                                   120,
                                                                                   '1 medium onion (120 g)'),
                                                                                  ('Garlic, raw',
                                                                                   8,
                                                                                   '2 cloves garlic (8 g)'),
                                                                                  ('Soup, chicken broth, '
                                                                                   'less/reduced sodium, ready to '
                                                                                   'serve',
                                                                                   360,
                                                                                   '1 1/2 cups reduced-sodium '
                                                                                   'chicken broth (360 g)'),
                                                                                  ('Beverages, water, tap, municipal',
                                                                                   720,
                                                                                   '3 cups water (simmered and eaten '
                                                                                   'as part of the soup) (720 g)'),
                                                                                  ('Spices, paprika',
                                                                                   1,
                                                                                   '1/2 tsp smoked or sweet paprika '
                                                                                   '(1 g)'),
                                                                                  ('Spices, pepper, black',
                                                                                   0.3,
                                                                                   'pinch black pepper (0.3 g)'),
                                                                                  ('Lemon juice from concentrate, '
                                                                                   'canned or bottled',
                                                                                   10,
                                                                                   '2 tsp bottled lemon juice '
                                                                                   '(commercially pasteurized) (10 '
                                                                                   'g)'),
                                                                                  ('Salt, table',
                                                                                   1,
                                                                                   'scant 1/4 tsp table salt (1 g)'),
                                                                                  ('Bread, pita, whole-wheat',
                                                                                   64,
                                                                                   '1 large whole-wheat pita '
                                                                                   '(6.5-inch), shared (64 g)')],
                                                                  'source': 'E70 f75f082 '
                                                                            'approved-recipes/soups-and-stews/smoky-lentil-and-potato-soup-with-whole-wheat-pita.md'}}
V3_REPLACEMENTS.update(V5_REPLACEMENTS)


def apply_v3(recipes):
    """Swap each affected recipe (matched by its old name) for the E54 version, keeping kind/category/batch."""
    out = []
    for r in recipes:
        new = V3_REPLACEMENTS.get(r["name"])
        if new:
            r = dict(r, **{k: v for k, v in new.items() if k != "source"}, v3_source=new["source"], replaces=r["name"])
        out.append(r)
    missing = set(V3_REPLACEMENTS) - {r.get("replaces") for r in out}
    if missing:
        raise SystemExit(f"v3 override not applied (old name not found): {sorted(missing)}")
    return out
