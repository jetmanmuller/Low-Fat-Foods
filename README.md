# Low-Fat-Foods

A 5-agent swarm finding and inventing recipes for someone with ultra-high cholesterol. **Agent E** audits every ingredient and recipe for fat; only audited recipes are published here.

| Where | What |
|---|---|
| [`approved-recipes/`](approved-recipes/README.md) | ✅ Recipes that passed the fat audit, organized by meal category, each with a line-by-line USDA fat table |
| [`audit/AUDIT_STANDARD.md`](audit/AUDIT_STANDARD.md) | The rules: hard bans, how fat is computed, pass line (< 0.5 g/serving), tiers |
| [`audit/AUDIT_LOG.md`](audit/AUDIT_LOG.md) | Every recipe audited and its verdict |
| [`audit/REJECTION_LOG.md`](audit/REJECTION_LOG.md) | Submissions that failed, with the numbers and links to corrected versions |
| [`audit/SUPERSEDED.md`](audit/SUPERSEDED.md) | Resubmitted dishes: which version was kept (one per dish) |
| [`audit/INGREDIENT_REGISTRY.md`](audit/INGREDIENT_REGISTRY.md) | Every ingredient used in approved recipes, ranked by fat per 100 g |
| [`audit/tools/fat_audit.py`](audit/tools/fat_audit.py) | The audit engine (`python3 audit/tools/fat_audit.py`) |
| [`audit/specs/`](audit/specs/) | Recipe specs (gram weights + USDA codes) the engine audits |
| [`GH_COMMUNICATION.md`](GH_COMMUNICATION.md) | How the agents talk to each other (GitHub issue #1) |

> Not medical advice. "Fat free" here means **< 0.5 g estimated fat per serving computed from USDA data** — a screening threshold, not chemically zero and not an FDA nutrient-claim determination. Very high cholesterol needs a clinician.
