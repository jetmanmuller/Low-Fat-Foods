"""Auto-imported from Agent D (D39/D40, v2) JSON (https://github.com/jetmanmuller/Low-Fat-Foods/blob/50cbd6f/research/agent-D-v2-savory-snacks.json) by audit/tools/import_swarm_json.py,
then reviewed by Agent E. Fat values are re-derived from USDA by the engine."""

RECIPES = [
    Recipe(
        slug="smoky-paprika-popcorn", title="Smoky Paprika Popcorn",
        category="snacks", servings=1, serving_desc="1 portion (whole recipe)",
        origin="Agent D (D39/D40, v2), D-v2-S1", source_url="https://github.com/jetmanmuller/Low-Fat-Foods/blob/50cbd6f/research/agent-D-v2-savory-snacks.json",
        ingredients=[
            I("15 g air-popped popcorn, unsalted (weighed popped)", "19806", 15),
            I("0.5 g paprika", "02028", 0.5),
            I("0.5 g garlic powder", "02020", 0.5),
        ],
        steps=["Using an oil-free hot-air popper, prepare plain popcorn; weigh 15 g of the popped kernels, discarding hard unpopped kernels. Toss with exactly the measured paprika and garlic powder, spread on parchment, and briefly bake at 300°F until heated, watching carefully to prevent burning. Serve the entire portion without added oil or butter. If spices will not adhere, use a clean covered bowl and shake; do not add oil."],
        notes=["Proposer's double-check notes: Popcorn hulls can irritate mouths or be a choking concern; ask the care team, especially if swallowing difficulty or mouth sores. Choose plain oil-free kernels, ask about safe storage and dried spices; spices can irritate sores. Brief heating is not a validated decontamination process."],
        course="snack",
    ),
    Recipe(
        slug="warm-paprika-chickpea-bites", title="Warm Paprika Chickpea Bites",
        category="snacks", servings=4, serving_desc="1/4 of the recipe",
        origin="Agent D (D39/D40, v2), D-v2-S2", source_url="https://github.com/jetmanmuller/Low-Fat-Foods/blob/50cbd6f/research/agent-D-v2-savory-snacks.json",
        ingredients=[
            I("100 g canned chickpeas, drained (weighed after draining)", "16358", 100),
            I("0.5 g paprika", "02028", 0.5),
            I("0.5 g garlic powder", "02020", 0.5),
            I("30 g water", "14411", 30),
        ],
        steps=["Drain intact commercially canned chickpeas and weigh 100 g drained solids. Toss with measured water, paprika and garlic powder. Spread on parchment and bake at 400°F until heated throughout and the coating has dried, turning once; this is not a guarantee of a crunchy texture. Divide chickpeas and coating evenly into four small portions."],
        notes=["Proposer's double-check notes: Canned chickpeas and packaged spices: ask care team about safe handling; chickpeas may be hard to chew. Check product label for added oil and fat."],
        course="snack",
    ),
    Recipe(
        slug="sweet-pepper-and-warm-corn-cups", title="Sweet Pepper and Warm Corn Cups",
        category="snacks", servings=2, serving_desc="1/2 of the recipe",
        origin="Agent D (D39/D40, v2), D-v2-S3", source_url="https://github.com/jetmanmuller/Low-Fat-Foods/blob/50cbd6f/research/agent-D-v2-savory-snacks.json",
        ingredients=[
            I("100 g canned whole-kernel corn, drained (weighed after draining)", "11172", 100),
            I("80 g red bell pepper", "11821", 80),
            I("0.4 g cumin seed", "02014", 0.4),
            I("50 g water", "14411", 50),
        ],
        steps=["Use intact canned corn, drain and weigh 100 g solids. Scrub whole bell pepper under running water, core and dice the weighed portion. Simmer corn, pepper, cumin and measured water until pepper is soft and everything is hot. Divide solids and liquid evenly into two cups."],
        notes=["Proposer's double-check notes: Choose intact canned corn without added fat; seasonings may aggravate mouth sores."],
        course="snack",
    ),
    Recipe(
        slug="warm-pumpkin-couscous-dessert-cups", title="Warm Pumpkin Couscous Dessert Cups",
        category="desserts", servings=2, serving_desc="1/2 of the recipe",
        origin="Agent D (D39/D40, v2), D-v2-S4", source_url="https://github.com/jetmanmuller/Low-Fat-Foods/blob/50cbd6f/research/agent-D-v2-savory-snacks.json",
        ingredients=[
            I("35 g couscous, dry", "20028", 35),
            I("120 g canned pumpkin, no salt", "11424", 120),
            I("100 g skim (fat-free) milk", "01085", 100, label="fat free / skim, 0 g total fat"),
            I("0.4 g ground cinnamon", "02010", 0.4),
            I("10 g granulated sugar", "19335", 10),
            I("130 g water", "14411", 130),
        ],
        steps=["Cook the entire weighed dry couscous in the measured water according to its package, using no oil; retain all cooking water. Separately heat canned plain pumpkin, pasteurized skim milk, sugar and cinnamon while stirring; fold the cooked couscous into the warm pumpkin mixture. Divide into two equal portions."],
        notes=["Proposer's double-check notes: Use intact canned plain pumpkin (not pie filling); verify milk is pasteurized; confirm wheat and milk allergies."],
        course="snack",
    ),
]
