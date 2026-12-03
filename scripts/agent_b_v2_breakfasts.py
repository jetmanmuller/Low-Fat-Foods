"""Agent B — v2 breakfasts (E9/E10 assignment: breakfasts ≤ 3 g, built on oats, whole grains and egg whites).

These follow the same conventions as agent_b_v2_recipes.py:
- grams are as purchased (dry grains, raw meat, canned with the liquid described);
- every listed gram is counted;
- no oil, butter or spray is used.

Whole egg / yolk: one large yolk (17 g) is about 4.5 g fat and 184 mg cholesterol. That is more than
the 3 g meal limit on its own, so a single-serving breakfast cannot include one. The only way to fit
a whole egg is to spread one egg over a 4-serving bake (about 1.2 g fat and 47 mg cholesterol per
serving). The frittata below does this, and the egg is on the double-check list.

Oats are also screened on E's cooked basis (V2-1a: SR28 cooked oats × 5.78), which comes to about 8.8 g fat
per 100 g dry, 35 % more than the dry value. That is why each serving uses about 25 g of dry oats.

Egg dishes are cooked until set, to 160 °F. Poultry is cooked to 165 °F.
"""
from agent_b_v2_recipes import (EW, GREEK, MOZZ, ONION, PEP, RED_PEP, RUSSET, SALSA, SALT, SCRUBN, SKIM,
                                TOMATO, W, BLACKB, BROTH)

OATS = "Cereals, oats, regular and quick, not fortified, dry"
WWBREAD = "Bread, whole-wheat, commercially prepared"
REDPOT = "Potatoes, red, flesh and skin, raw"
CORN_TORT = "Tortillas, ready-to-bake or -fry, corn"
CIN = "Spices, cinnamon, ground"
MAPLE = "Syrups, maple"
VAN = "Vanilla extract"
PEACH_C = "Peaches, canned, juice pack, solids and liquids"

BREAKFASTS = [
    {
        "kind": "meal", "category": "breakfast", "name": "Baked Pumpkin-Spice Oatmeal Squares",
        "serves": 4, "serving": "1/4 of an 8-inch pan",
        "method": ["Heat the oven to 350 °F and line an 8-inch pan with parchment (no grease).",
                   "Whisk the pumpkin, skim milk, egg whites, maple syrup, vanilla, baking powder, cinnamon, ginger and salt. Stir in the oats.",
                   "Spread in the pan and bake 35–40 min, until set in the middle and 160 °F inside. Cut into 4."],
        "ingredients": [(OATS, 100, "1 1/4 cups dry oats (100 g)"), ("Pumpkin, canned, without salt", 240, "1 cup canned pumpkin"),
                        (SKIM, 360, "1 1/2 cups"), (EW, 99, "3 large egg whites"), (MAPLE, 40, "2 Tbsp + 2 tsp"),
                        (VAN, 4, "1 tsp"), ("Leavening agents, baking powder, double-acting, straight phosphate", 4, "1 tsp"),
                        (CIN, 2.6, "1 tsp"), ("Spices, ginger, ground", 0.5, "1/4 tsp"), (SALT, 1, "1/8 tsp")],
    },
    {
        "kind": "meal", "category": "breakfast", "name": "Potato & Pepper Egg-White Frittata (one whole egg) with Whole-Wheat Toast",
        "serves": 4, "serving": "1/4 frittata + 1 slice toast with jam",
        "method": [SCRUBN + "Dice the potatoes and simmer them in a separate pot of plain water for 8 min, until just tender. Drain (that water is discarded and not counted).",
                   "In a nonstick ovenproof skillet, soften the onion and red pepper in the 3 Tbsp listed water (no oil), 5 min. Add the potatoes.",
                   "Whisk the whole egg, egg whites, skim milk, oregano, salt and pepper. Pour over the vegetables, sprinkle with the mozzarella, and cook on low 5 min.",
                   "Bake at 375 °F for 15–18 min, until fully set and 160 °F in the center. Cut into 4 and serve each piece with a slice of toast and 1 Tbsp jam."],
        "ingredients": [("Egg, whole, raw, fresh", 50, "1 large egg"), (EW, 396, "12 large egg whites (or 1 2/3 cups carton whites)"),
                        (REDPOT, 400, "3 medium red potatoes"), (RED_PEP, 150, "1 large red pepper"), (ONION, 110, "1 medium onion"), (W, 45, "3 Tbsp water for the sauté"),
                        (SKIM, 60, "1/4 cup"), (MOZZ, 56, "1/2 cup shredded nonfat mozzarella"),
                        ("Spices, oregano, dried", 0.5, "1/2 tsp"), (SALT, 2, "1/3 tsp"), (PEP, 0.3, "pinch"),
                        (WWBREAD, 128, "4 slices whole-wheat bread"), ("Jams and preserves", 80, "4 Tbsp jam")],
    },
    {
        "kind": "meal", "category": "breakfast", "name": "Cream of Wheat with Maple Peaches",
        "serves": 1, "serving": "1 large bowl",
        "method": ["Bring the skim milk and salt to a gentle simmer. Whisk in the farina and cook 2–3 min, stirring, until thick.",
                   "Top with the canned peaches (and a spoonful of their juice), the maple syrup and the cinnamon."],
        "ingredients": [("Cereals, farina, enriched, assorted brands including CREAM OF WHEAT, quick (1-3 minutes), dry", 45, "3 Tbsp + 1 tsp dry farina"),
                        (SKIM, 300, "1 1/4 cups"), (PEACH_C, 124, "1/2 cup canned in juice"), (MAPLE, 10, "2 tsp"),
                        (CIN, 0.5, "1/4 tsp"), (SALT, 0.3, "pinch")],
    },
    {
        "kind": "meal", "category": "breakfast", "name": "Egg-White, Potato & Black Bean Breakfast Tacos",
        "serves": 1, "serving": "2 corn-tortilla tacos",
        "method": [SCRUBN + "Dice the potato and red pepper. Cook them covered in a nonstick pan with the 3 Tbsp listed water for 8–10 min, until the potato is tender.",
                   "Add the beans with their canning liquid and cook 2 min until the liquid is absorbed, then pour in the egg whites and scramble until fully set (160 °F).",
                   "Warm the tortillas in a dry pan. Fill with the eggs, mozzarella and salsa."],
        "ingredients": [(CORN_TORT, 52, "2 corn tortillas (6-inch)"), (EW, 132, "4 large egg whites"),
                        (RUSSET, 100, "1 small potato"), (RED_PEP, 40, "1/3 pepper"),
                        ("Beans, black turtle, mature seeds, canned", 60, "1/4 cup canned, with liquid"), (W, 45, "3 Tbsp water"),
                        (MOZZ, 20, "3 Tbsp shredded nonfat mozzarella"), (SALSA, 60, "1/4 cup jarred"), (SALT, 0.3, "pinch")],
    },
    {
        "kind": "meal", "category": "breakfast", "name": "Canadian Bacon & Egg-White English Muffin with an Orange",
        "serves": 1, "serving": "1 sandwich + 1 orange",
        "method": ["Brown the Canadian bacon in a dry nonstick pan until hot (165 °F).",
                   "Cook the egg whites as a flat round in the same pan until fully set (160 °F). Top with the mozzarella to melt.",
                   SCRUBN + "Toast the muffin and build the sandwich with the bacon, egg and tomato slice. Peel the orange to serve alongside."],
        "ingredients": [("English muffins, whole-wheat", 66, "1 whole-wheat English muffin"), ("Canadian bacon, unprepared", 28, "1 slice (1 oz)"),
                        (EW, 99, "3 large egg whites"), (MOZZ, 21, "1 slice nonfat mozzarella"), (TOMATO, 30, "1 slice"),
                        (PEP, 0.1, "pinch"), ("Oranges, raw, all commercial varieties", 140, "1 medium orange")],
    },
    {
        "kind": "meal", "category": "breakfast", "name": "Shredded Wheat with Skim Milk & Banana",
        "serves": 1, "serving": "1 bowl",
        "method": ["Put the cereal in a bowl, slice the peeled banana over it, sprinkle with the cinnamon, and pour on the skim milk."],
        "ingredients": [("Cereals ready-to-eat, POST, Shredded Wheat, original spoon-size", 50, "1 cup"), (SKIM, 245, "1 cup"),
                        ("Bananas, raw", 118, "1 medium banana"), (CIN, 0.3, "pinch")],
    },
    {
        "kind": "meal", "category": "breakfast", "name": "Savory Grits Bowl with Egg Whites, Tomato & Green Chiles",
        "serves": 1, "serving": "1 bowl",
        "method": ["Bring the water, skim milk and salt to a boil. Whisk in the grits, cover and simmer on low 5–7 min (quick grits), stirring often.",
                   "Meanwhile scramble the egg whites in a nonstick pan until fully set (160 °F). Warm the beans and chiles with their canning liquid (counted with liquid).",
                   SCRUBN + "Spoon the grits into a bowl and top with the eggs, beans, chiles, diced tomato and mozzarella."],
        "ingredients": [("Cereals, corn grits, white, regular and quick, enriched, dry", 40, "1/4 cup dry grits"), (W, 180, "3/4 cup"),
                        (SKIM, 120, "1/2 cup"), (EW, 99, "3 large egg whites"), (TOMATO, 120, "1 medium, diced"),
                        ("Peppers, hot chili, green, canned, pods, excluding seeds, solids and liquids", 30, "2 Tbsp canned chiles"),
                        ("Beans, black turtle, mature seeds, canned", 60, "1/4 cup, with liquid"), (MOZZ, 20, "3 Tbsp shredded nonfat mozzarella"),
                        (SALT, 0.5, "pinch")],
    },
    {
        "kind": "meal", "category": "breakfast", "name": "Apple-Raisin Oat Porridge with Greek Yogurt",
        "serves": 1, "serving": "1 bowl",
        "method": [SCRUBN + "Dice the apple (skin on). Simmer it with the water, raisins, cinnamon and salt for 3 min.",
                   "Stir in the oats and cook 5 min (old-fashioned) or 1–2 min (quick), stirring. Top with the Greek yogurt."],
        "ingredients": [(OATS, 25, "1/3 cup dry oats (25 g)"), (W, 240, "1 cup"), ("Apples, raw, with skin", 100, "1/2 large apple"),
                        ("Raisins, seedless", 10, "1 Tbsp"), (CIN, 0.5, "1/4 tsp"), (SALT, 0.3, "pinch"), (GREEK, 85, "1/3 cup nonfat Greek yogurt")],
    },
    {
        "kind": "meal", "category": "breakfast", "name": "Whole-Wheat French Toast with Warm Peach Compote",
        "serves": 1, "serving": "2 slices + compote",
        "method": ["Whisk the egg whites, skim milk, vanilla and cinnamon. Soak the bread 20 seconds per side.",
                   "Cook in a nonstick pan over medium heat, 3–4 min per side, until golden and no liquid egg remains (160 °F).",
                   "Warm the canned peaches with their juice and the maple syrup for 3 min and spoon over the toast."],
        "ingredients": [(WWBREAD, 64, "2 slices whole-wheat bread"), (EW, 66, "2 large egg whites"), (SKIM, 60, "1/4 cup"),
                        (VAN, 2, "1/2 tsp"), (CIN, 0.5, "1/4 tsp"), (PEACH_C, 124, "1/2 cup canned in juice"), (MAPLE, 20, "1 Tbsp")],
    },
    {
        "kind": "meal", "category": "breakfast", "name": "Whole-Wheat Egg-White Pancakes with Greek Yogurt & Pears",
        "serves": 4, "serving": "3 pancakes + yogurt + pears",
        "method": ["Whisk the flours, baking powder, sugar and salt. Separately whisk the skim milk, egg whites, applesauce and vanilla, then stir into the dry mix until just combined.",
                   "Cook 1/4-cup pours on a hot nonstick griddle (no oil) for 2–3 min per side, until cooked through. Makes 12.",
                   "Serve 3 pancakes with 1/3 cup Greek yogurt, 1/2 cup canned pears and 1 Tbsp maple syrup each."],
        "ingredients": [("Wheat flour, whole-grain", 120, "1 cup whole-wheat flour"), ("Wheat flour, white, all-purpose, enriched, bleached", 60, "1/2 cup all-purpose flour"),
                        ("Leavening agents, baking powder, double-acting, straight phosphate", 10, "2 1/2 tsp"), ("Sugars, granulated", 12, "1 Tbsp"),
                        (SALT, 1.5, "1/4 tsp"), (SKIM, 360, "1 1/2 cups"), (EW, 99, "3 large egg whites"),
                        ("Applesauce, canned, unsweetened, without added ascorbic acid (includes USDA commodity)", 60, "1/4 cup"), (VAN, 4, "1 tsp"),
                        (GREEK, 340, "1 1/3 cups nonfat Greek yogurt"), ("Pears, canned, juice pack, solids and liquids", 496, "2 cups canned in juice"),
                        (MAPLE, 80, "1/4 cup")],
    },
    {
        "kind": "meal", "category": "breakfast", "name": "Cottage Cheese & Pineapple Whole-Wheat Toast with Skim Milk",
        "serves": 1, "serving": "1 toast + 1 cup milk",
        "method": ["Toast the bread. Top with the cottage cheese, the drained pineapple and a pinch of cinnamon. Serve with a glass of cold skim milk."],
        "ingredients": [(WWBREAD, 32, "1 slice whole-wheat bread"), ("Cheese, cottage, nonfat, uncreamed, dry, large or small curd", 113, "1/2 cup nonfat cottage cheese"),
                        ("Pineapple, canned, juice pack, drained", 90, "1/2 cup canned, drained (juice discarded)"), (CIN, 0.2, "pinch"), (SKIM, 245, "1 cup")],
    },
    {
        "kind": "meal", "category": "breakfast", "name": "Ginger Chicken Rice Congee",
        "serves": 2, "serving": "about 2 cups",
        "method": ["Rinse the rice. Simmer it with the broth, water and ginger, partly covered, for 45–60 min, stirring now and then, until creamy.",
                   "Dice the chicken small and stir it in for the last 10 min, until it reaches 165 °F.",
                   "Season with the soy sauce and white pepper and top with the thinly sliced scallions (simmer them 1 min if you prefer them cooked)."],
        "ingredients": [("Rice, white, long-grain, regular, raw, enriched", 90, "1/2 cup dry rice"), (BROTH, 720, "3 cups reduced-sodium broth"),
                        (W, 480, "2 cups"), ("Ginger root, raw", 12, "1-inch piece, peeled and sliced"),
                        ("Chicken, broiler or fryers, breast, skinless, boneless, meat only, raw", 120, "4 oz chicken breast"),
                        ("Soy sauce made from soy and wheat (shoyu)", 10, "2 tsp"), ("Spices, pepper, white", 0.3, "pinch"),
                        ("Onions, spring or scallions (includes tops and bulb), raw", 20, "2 scallions")],
    },
    {
        "kind": "meal", "category": "breakfast", "name": "Turkey & Red Potato Breakfast Hash with Egg Whites",
        "serves": 1, "serving": "1 plate",
        "method": [SCRUBN + "Dice the potato and simmer it 6 min in a separate pot of plain water. Drain (that water is discarded and not counted).",
                   "Brown the diced turkey in a nonstick pan with 2 Tbsp of the listed water until 165 °F. Add the potato, onion, red pepper and paprika and cook 6–8 min, adding the rest of the water in splashes as needed.",
                   "In a separate clean nonstick pan (no oil), scramble the egg whites until fully set (160 °F), then fold them into the hot hash."],
        "ingredients": [("Turkey, retail parts, breast, meat only, raw", 85, "3 oz turkey breast"), (REDPOT, 200, "2 small red potatoes"),
                        (RED_PEP, 60, "1/2 pepper"), (ONION, 50, "1/2 small onion"), ("Spices, paprika", 0.5, "1/4 tsp"),
                        (EW, 66, "2 large egg whites"), (W, 60, "1/4 cup water"), (SALT, 0.5, "pinch"), (PEP, 0.1, "pinch")],
    },
    {
        "kind": "meal", "category": "breakfast", "name": "Greek Yogurt Parfait with Mandarins & Grape-Nuts",
        "serves": 1, "serving": "1 parfait",
        "method": ["Layer the yogurt, the mandarins with their juice, and the cereal in a glass and drizzle with the honey. Eat right away so the cereal stays crunchy."],
        "ingredients": [(GREEK, 170, "6 oz nonfat Greek yogurt"), ("Tangerines, (mandarin oranges), canned, juice pack", 124, "1/2 cup canned, with juice"),
                        ("Cereals ready-to-eat, POST, GRAPE-NUTS Cereal", 30, "1/4 cup"), ("Honey", 7, "1 tsp")],
    },
]
