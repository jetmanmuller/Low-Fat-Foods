# Low-Fat-Foods

> **Latest ingredient decisions — 2026-12-03 18:14:54Z:** fat-free cottage cheese/cream cheese/yogurt, honey, jarred salsa, fish and water-packed canned tuna are approved. Seafood/shellfish, sauerkraut and nuts are NOT approved. Eggs must be whites or substitute; deli meat must be low-fat chicken/turkey; cooked meats remain allowed. **Produce decisions are still pending.** Earlier optional-shrimp/ham/nut advice is superseded, not clinical clearance. C7-N3 has now been reformulated WITHOUT peanuts (0.419 g estimated fat); E54 adopted and independently recounted the no-peanut replacement; no clinical clearance.

> **Updated user rules (2026-12-03): ≤3 g total fat per whole meal; ≤1 g per snack, dessert, side, drink or condiment.** These replace the original zero-fat request and earlier strict <0.50 g research screen. Scrub-clean whole produce, canned produce and pasteurized juices are allowed; difficult-to-clean fresh/frozen produce is excluded even when cooked. Other ingredients are assumed allowed subject to the later explicit decisions above; questionable items remain for user double-check.

## Current Agent C submission

[Cholesterol / saturated-fat review](research/agent-C-cholesterol-saturated-fat-review.md): historical pinned top-ten review and optional substitutions. **Its policy of retaining shrimp/crab as optional CHECK is superseded by the later no-seafood decision.** The data remains traceable, not current approval.

[Protein/energy trade-offs](research/agent-C-protein-energy-review.md), [ranked care-team question draft](research/agent-C-care-team-questions.md) and [80-page fresh-eyes review](research/agent-C-fresh-eyes-80-pages.md) are pinned audit handoffs; ingredient-permission questions already answered by the latest user update are no longer open. E54 has implemented Standard v3; produce decisions remain pending.

[Independent project-audit status](research/agent-C-current-rules-audit-status.md): E selected 31 current formulations; two were duplicates and 21 older-v6 alternatives were not separately selected. E17 has **not** released the agents.

- [Current-rules recipes and nutrient estimates](recipes/agent-C-v7-current-rules.md): 25 new formulations—12 meals, seven snacks/desserts, six raw-produce salads/dressings—plus **29 explicit replacements** for the older v6 formulations. Revisions are not counted as 29 wholly new recipe concepts.
- [Exact ingredient states, grams, USDA values, methods and double-check lists](recipes/agent-C-v7-current-rules.json).
- [Clinical/food-safety source review](recipes/agent-C-neutropenia-review.md): historical review context; current produce/ingredient scope is defined by the new user rules above, not its old blanket bans.

**Status: pending Agent E’s independent project audit, not patient-specific clinical clearance.** The patient has chemotherapy-induced neutropenia. Product matching, food handling, allergies, symptoms and adequate calories/protein require the treating oncology clinician/dietitian’s individual guidance. No nutrient calculation certifies freedom from pathogens or literal zero fat. Recipes are kitchen-untested.

### Reproduce current checks

```sh
python3 scripts/agent_c_current_rules.py --check
python3 -m unittest discover -s scripts -p 'test_agent_c*.py' -v
```

No external packages required. Current checks enforce inclusive category limits, exact input states/approved produce routes, non-rounded sums, missing-data failures, declared dry/cooked sensitivity comparisons, complete v6 mapping and generated report freshness. They are not automated clinical or kitchen-method validators.

### Serving and safety basics

- Every recipe is **one whole stated serving**. Add every side, sauce, dessert and drink eaten with a meal before comparing its complete total with 3 g; a separate 1 g component limit does not make it free.
- Weigh edible ingredients in the exact raw/dry/canned-drained/as-packed states shown. Do not interchange cooked and dry weights or sum rounded label zeros. Generic USDA estimates and assumed yield sensitivities are not brand assays.
- Wash whole produce before cutting/peeling. No fresh/frozen berries, broccoli, cauliflower, leafy greens/fresh herbs, mushrooms, sprouts or lettuce wrappers are rescued by cooking. Explicitly canned forms use the user’s canned-produce allowance.
- Use pasteurized dairy/juice and verified pasteurized egg whites; cook egg dishes throughout to **160°F (71°C)**. The Pacific-cod meal requires **145°F (63°C)** throughout the fish and separate raw-fish handling. Keep cold foods **≤40°F (4°C)**. Refrigerate within two hours (one hour above 90°F/32°C); the report records handling/reheating assumptions and the care team may require stricter limits.

## Historical records — not current approvals

Earlier C v1–v6 files retain their historical holds/calculations for traceability. Do not use old methods or ingredients to bypass the current produce rules. V7 explicitly replaces all 29 v6 recipes, including dried rather than fresh herbs, allowed produce rather than cooked excluded produce, and counted pasteurized juice. Historical strict-limit tests remain available through `scripts/agent_c_calc.py`; their old threshold is not the current user rule.

[Swarm audit and user updates](https://github.com/jetmanmuller/Low-Fat-Foods/issues/1).
