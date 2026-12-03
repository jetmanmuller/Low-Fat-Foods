"""Display-only tidy-up of ingredient labels (C48 follow-up, E52).

Some importer labels ended with raw USDA SR28 description fragments ("salt, table",
"canned, paste", "cereals ready-to-eat, kellogg"). This module rewrites them into plain
kitchen wording for the page. It runs AFTER every overlay, so overlays still match the
original labels. It changes only the words shown: NDB numbers and grams are untouched,
and the USDA match column in each audit table still shows the exact SR28 description.
"""
import re

# Longest and most specific patterns first. Each entry is (old fragment, new fragment).
PAIRS = [
    ("reduced-sodium chicken broth soup, chicken broth", "reduced-sodium chicken broth"),
    ("reduced-sodium broth soup, chicken broth", "reduced-sodium chicken broth"),
    ("broth soup, chicken broth", "chicken broth"),
    ("all-purpose flour wheat flour, white", "all-purpose flour"),
    ("flour wheat flour, white", "flour"),
    ("wheat flour, white", "all-purpose white flour"),
    ("tomato paste canned, paste", "tomato paste"),
    ("canned, paste", "canned tomato paste"),
    ("tomato sauce canned, sauce", "canned tomato sauce"),
    ("canned, sauce", "canned tomato sauce"),
    ("no-salt tomato puree canned, puree", "no-salt-added canned tomato puree"),
    ("cereals ready-to-eat, kellogg", "plain corn flakes"),
    ("sea scallops mollusks, scallop", "sea scallops"),
    ("crustaceans, shrimp", ""),
    ("drained crustaceans, crab", "drained canned crab"),
    ("fillet fish, pollock", "fillet"),
    ("fillet fish, haddock", "fillet"),
    ("fillet fish, cod", "fillet"),
    ("cod fish, cod", "cod"),
    ("nonfat mozzarella cheese, mozzarella", "nonfat mozzarella cheese"),
    ("muffin english muffins, plain", "plain English muffin"),
    ("scallions onions, spring or scallions", "scallions"),
    ("onions, spring or scallions", "scallions"),
    ("pepper peppers, sweet", "bell pepper"),
    ("peppers, sweet", "bell peppers"),
    ("pepper peppers, jalapeno", "jalapeño pepper"),
    ("peppers, jalapeno", "jalapeño"),
    ("peppers, hot chili", "hot chili peppers"),
    ("pepper, red or cayenne", "cayenne pepper"),
    ("pepper, black", "black pepper"),
    ("pepper, white", "white pepper"),
    ("russets potatoes, russet", "russet potatoes"),
    ("russet potatoes, russet", "russet potatoes"),
    ("potatoes, russet", "russet potatoes"),
    ("baby reds potatoes, red", "baby red potatoes"),
    ("potatoes, red", "red potatoes"),
    ("potatoes, white", "white potatoes"),
    ("potatoes, flesh and skin", "potatoes, with skin"),
    ("zucchini squash, summer", "zucchini"),
    ("squash, summer", "summer squash"),
    ("frozen cubes squash, winter", "frozen winter squash cubes"),
    ("bok choy cabbage, chinese", "bok choy"),
    ("radishes, oriental", "daikon radish"),
    ("jicama, peeled yambean", "jicama, peeled"),
    ("cubes melons, honeydew", "honeydew cubes"),
    ("whole-berry sauce cranberry sauce, whole", "whole-berry cranberry sauce"),
    ("sweet relish pickle relish, sweet", "sweet pickle relish"),
    ("pickle relish, sweet", "sweet pickle relish"),
    ("fat-free vanilla ice creams, vanilla", "fat-free vanilla ice cream"),
    ("ice creams, vanilla", "vanilla ice cream"),
    ("mini marshmallows candies, marshmallows", "mini marshmallows"),
    ("small pearl tapioca, pearl", "small pearl tapioca"),
    ("gelatin desserts, dry mix", "gelatin dessert dry mix"),
    ("leavening agents, baking powder", "baking powder"),
    ("dry grits corn grits, white", "dry white corn grits"),
    ("dry cream of rice, dry", "dry cream of rice"),
    ("cream of rice, cooked with water", "cream of rice (cooked with water)"),
    ("malt-o-meal, original", "Malt-O-Meal (original)"),
    ("farina, unenriched", "farina (unenriched)"),
    ("canadian bacon, unprepared", "Canadian bacon"),
    ("cooked wild rice, cooked", "cooked wild rice"),
    ("dry spaghetti pasta, dry", "dry spaghetti"),
    ("soba noodles, japanese", "Japanese soba noodles"),
    ("raw tenderloin pork, fresh", "raw pork tenderloin"),
    ("canned bamboo shoots, canned", "canned bamboo shoots"),
    ("canned mushrooms, canned", "canned mushrooms"),
    ("canned peaches, canned", "canned peaches"),
    ("canned in juice peaches, canned", "canned peaches in juice"),
    ("with juice peaches, canned", "canned peaches with juice"),
    ("peaches, canned", "canned peaches"),
    ("diced with juice pears, canned", "diced canned pears with juice"),
    ("canned in juice pears, canned", "canned pears in juice"),
    ("with juice pears, canned", "canned pears with juice"),
    ("crushed in juice pineapple, canned", "crushed canned pineapple in juice"),
    ("canned in juice pineapple, canned", "canned pineapple in juice"),
    ("with juice pineapple, canned", "canned pineapple with juice"),
    ("drained pineapple, canned", "drained canned pineapple"),
    ("frozen chunks pineapple, raw", "frozen pineapple chunks"),
    ("with juice apricots, canned", "canned apricots with juice"),
    ("with juice cherries, sweet", "canned sweet cherries with juice"),
    ("halves apricots, dried", "dried apricot halves"),
    ("prunes, chopped plums, dried", "chopped prunes"),
    ("prunes plums, dried", "prunes"),
    ("plums, dried", "prunes"),
    ("evaporated skim milk, canned", "canned evaporated skim milk"),
    ("applesauce, canned", "canned applesauce"),
    ("pumpkin, canned", "canned pumpkin"),
    ("sauerkraut, canned", "canned sauerkraut"),
    ("capers, canned", "canned capers"),
    ("beets, canned", "canned beets"),
    ("pear pears, raw", "pear"),
    ("apple juice, canned or bottled", "bottled apple juice"),
    ("pineapple juice, canned or bottled", "canned pineapple juice"),
    ("bottled lime juice, canned or bottled", "bottled lime juice"),
    ("lime juice, canned or bottled", "bottled lime juice"),
    ("lemon juice from concentrate, canned or bottled", "lemon juice from concentrate"),
    ("teriyaki, ready-to-serve", "bottled teriyaki sauce"),
    ("salsa, ready-to-serve", "salsa"),
    ("zest lemon peel, raw", "lemon zest"),
    ("zest orange peel, raw", "orange zest"),
    ("ginger root, raw", "fresh ginger"),
    ("sour cream, fat free", "fat-free sour cream"),
    ("cocoa, dry powder", "unsweetened cocoa powder"),
    ("english muffins, plain", "plain English muffins"),
    ("bread, pita", "pita bread"),
    ("beans, black turtle", "black turtle beans"),
    ("beans, kidney", "kidney beans"),
    ("beans, adzuki", "adzuki beans"),
    ("beans, snap", "green beans"),
    ("beans, black", "black beans"),
    ("corn, sweet", "sweet corn"),
    ("peas, green", "green peas"),
    ("egg, white", "egg white"),
    ("rice, white", "white rice"),
    ("milk, nonfat", "nonfat (skim) milk"),
    ("yogurt, plain", "plain yogurt"),
    ("water, tap", "tap water"),
    ("salt, table", "table salt"),
    ("sugars, granulated", "granulated sugar"),
    ("sugars, brown", "brown sugar"),
    ("sugars, powdered", "powdered sugar"),
    ("syrups, maple", "maple syrup"),
    ("vinegar, cider", "cider vinegar"),
    ("vinegar, balsamic", "balsamic vinegar"),
    ("vinegar, distilled", "distilled white vinegar"),
    ("mustard, prepared", "prepared mustard"),
    ("horseradish, prepared", "prepared horseradish"),
    ("dill weed, dried", "dried dill"),
    ("raisins, seedless", "seedless raisins"),
]
for _spice in ("cinnamon", "ginger", "cloves", "nutmeg", "allspice", "turmeric"):
    PAIRS.append((f"{_spice}, ground", f"ground {_spice}"))
for _herb in ("oregano", "thyme", "basil", "parsley"):
    PAIRS.append((f"{_herb}, dried", f"dried {_herb}"))
# ", raw" after these whole foods only states the USDA form; drop it.
for _food in ("onions", "garlic", "carrots", "parsnips", "celery", "cabbage", "beets", "radishes", "kohlrabi",
              "rutabagas", "eggplant", "mangos", "pineapple", "watermelon", "apples", "pears", "oranges",
              "asparagus", "sweet potato", "bananas"):
    PAIRS.append((f"{_food}, raw", _food))
PAIRS.append(("tomatoes, red", "tomatoes"))


POST = [
    ("canned, canned ", "canned "),
    ("canned, drained canned ", "drained canned "),
    ("canned, with liquid black turtle beans", "canned black turtle beans with their liquid"),
    ("canned, with liquid sweet corn", "canned sweet corn with its liquid"),
    ("canned, with liquid hot chili peppers", "canned hot chili peppers with their liquid"),
]


def tidy(text: str, ndb: str = "") -> str:
    out = text
    if "cereals ready-to-eat, post" in out:
        out = out.replace("cereals ready-to-eat, post", {"08148": "plain spoon-size shredded wheat",
                                                          "08038": "Grape-Nuts cereal"}.get(ndb, "cereal"))
    for old, new in PAIRS + POST:
        if old in out:
            # A121: match whole words only, so "apple juice" never fires inside "pineapple juice".
            out = re.sub(r"(?<![A-Za-z])" + re.escape(old), lambda _m, n=new: n, out)
    # D83: say "nonfat" / "fat-free" on the line itself for the user-approved fat-free products.
    if ndb == "01118" and "plain yogurt" in out and "nonfat" not in out and "skim" not in out:
        out = out.replace("plain yogurt", "plain nonfat (skim) yogurt")
    if ndb == "19867" and "fat-free" not in out and "fat free" not in out:
        out = out.replace("vanilla ice cream", "fat-free vanilla ice cream")
    out = re.sub(r"\s{2,}", " ", out).replace(" ,", ",").replace(" )", ")").strip()
    return out
