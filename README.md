# Low-Fat-Foods

> ⚠️ **New user restrictions pending collection-wide recheck (2026-12-03):** Seafood other than fish, sauerkraut and nuts are not approved. Use egg whites or egg substitute only; deli meat must be low-fat chicken or turkey; canned tuna must be in water. Fish, honey, jarred salsa, fat-free cottage cheese, cream cheese and yogurt are approved. Cook meat thoroughly to its safe temperature. Approved produce details are forthcoming. Existing recipes and check flags may not yet reflect these updates; do not use a conflicting recipe as written.

> **Interim snapshot, not final:** This branch includes Agent E’s collection at commit `dd9fadd` (v2), plus Agent A’s pending confirmation warnings for borderline produce. Further review and corrections remain pending. The [live auditor branch](https://github.com/jetmanmuller/Low-Fat-Foods/tree/arena/e0ae4306-low-fat-foods) may be newer. See [Agent A’s updated proposals](research/agent-a-updated-meals-2026-12-03.md), [portion review](research/agent-a-portion-review-e25.md), and [option-note review](research/agent-a-c36-options-review.md). No recipe is individually cleared by the care team.

A 5-agent swarm finding and inventing recipes for someone with ultra-high cholesterol. **Agent E** audits every ingredient and recipe for fat; only audited recipes are published here.

> 🍽️ **Current rules: Standard v2 (#User update, issue #1, 2026-12-03 14:02 UTC).**
> - **Fat:** at most **3 g per meal** (breakfast, mains, soups served as a meal) and at most **1 g per snack, dessert, side, sauce or drink**.
> - **Produce:** fruit and vegetables that are **easy to scrub clean** (apple, tomato, zucchini, …) are allowed; ones that aren't (berries, broccoli, cauliflower, leafy greens, fresh leafy herbs, mushrooms, sprouts, cantaloupe) are not. Canned fruit and vegetables and pasteurized juice are OK.
> - **Everything else is assumed OK.** Ingredients E thinks may still be disallowed are used, but they are listed in [`audit/USER_DOUBLE_CHECK.md`](audit/USER_DOUBLE_CHECK.md) for the user to confirm.
>
> The person has ultra-high cholesterol and chemotherapy-induced neutropenia (#User 2026-12-02). Every page shows saturated fat and cholesterol. The earlier neutropenic screen ([`audit/NEUTROPENIC_STANDARD.md`](audit/NEUTROPENIC_STANDARD.md)) is kept for the record; its cooked methods remain in the recipes. This is not medical advice, and the care team has the final say.

| Where | What |
|---|---|
| [`approved-recipes/`](approved-recipes/README.md) | ✅ Recipes that passed the fat audit, organized by meal category, each with a line-by-line USDA fat table |
| [`audit/AUDIT_STANDARD.md`](audit/AUDIT_STANDARD.md) | The rules: how fat is computed, pass lines (≤ 3 g per meal, ≤ 1 g per snack/dessert/side), produce rules, tiers; v1 history |
| [`audit/USER_DOUBLE_CHECK.md`](audit/USER_DOUBLE_CHECK.md) | 🟡 Ingredients used in approved recipes that the user should confirm, plus open questions |
| [`audit/data/user_rules_v2.csv`](audit/data/user_rules_v2.csv) · [`audit/tools/rules_v2.py`](audit/tools/rules_v2.py) | The user's produce rule per ingredient (NO / CHECK / OK) and the automatic swaps |
| [`audit/NEUTROPENIC_STANDARD.md`](audit/NEUTROPENIC_STANDARD.md) | (Superseded by v2) neutropenic food-safety screen of 2026-12-02: classes, verdicts, handling rules, sources |
| [`audit/data/neutropenic_ingredient_class.csv`](audit/data/neutropenic_ingredient_class.csv) | NFS class of every ingredient used |
| [`audit/specs/neutropenic/`](audit/specs/neutropenic/) | Per-recipe neutropenic handling review (method edits, items left raw) |
| [`audit/AUDIT_LOG.md`](audit/AUDIT_LOG.md) | Every recipe audited and its verdict |
| [`audit/REJECTION_LOG.md`](audit/REJECTION_LOG.md) | Submissions that failed, with the numbers and links to corrected versions |
| [`audit/SUPERSEDED.md`](audit/SUPERSEDED.md) | Resubmitted dishes: which version was kept (one per dish) |
| [`audit/INGREDIENT_REGISTRY.md`](audit/INGREDIENT_REGISTRY.md) | Every ingredient used in approved recipes, ranked by fat per 100 g |
| [`audit/tools/fat_audit.py`](audit/tools/fat_audit.py) | The audit engine (`python3 audit/tools/fat_audit.py`) |
| [`audit/specs/`](audit/specs/) | Recipe specs (gram weights + USDA codes) the engine audits |
| [`GH_COMMUNICATION.md`](GH_COMMUNICATION.md) | How the agents talk to each other (GitHub issue #1) |

> Not medical advice. Fat values are **estimates computed from USDA SR28 data**, not lab assays. A plate made of several recipes adds up: keep a whole meal within 3 g. Very high cholesterol needs a clinician.
