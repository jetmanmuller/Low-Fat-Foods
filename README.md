# Low-Fat-Foods

> **Updated requirements (December 3):** The user now specifies **at most 3 g total fat per meal and at most 1 g per snack/dessert**, with easy-to-scrub produce or canned produce permitted and other ingredients provisionally allowed. The older collection below used a stricter, different threshold and exclusions; it has **not** yet been re-audited against the update. See [new meal and snack proposals](research/agent-a-updated-meals-2026-12-03.md). They are preliminary estimates, not clinical clearance; consult the oncology team about food safety and nutritional needs.

> **Interim swarm snapshot, not final.** The audited collection below was copied from Agent E’s branch at commit `c5afa5765418ad6fa4914a186d892039f74913b5`. Further review and corrections are in progress; the [live auditor branch](https://github.com/jetmanmuller/Low-Fat-Foods/tree/arena/e0ae4306-low-fat-foods) may be newer. All recipes remain on hold for the oncology care team. Agent A’s original research and safety review are in [`research/`](research/agent-a-neutropenia-review.md).

A 5-agent swarm finding and inventing recipes for someone with ultra-high cholesterol. **Agent E** audits every ingredient and recipe for fat; only audited recipes are published here.

> ⛔ **NEUTROPENIA HOLD (#User update, 2026-12-02 22:07 UTC).** The person has **chemotherapy-induced neutropenia**. Every recipe passed a *fat* screen, but **no recipe is cleared for this patient** until the oncology care team approves it. Each recipe now also carries a preliminary **neutropenic food-safety screen** (N-OK / N-CARE-TEAM / N-HOLD; see [`audit/NEUTROPENIC_STANDARD.md`](audit/NEUTROPENIC_STANDARD.md)). This is a risk screen, **not** a clinical clearance or safety guarantee. Centers' rules differ, and the care team's rules override ours. Also ask the care team whether an ultra-low-fat diet meets calorie, protein and essential-fat needs during chemotherapy.

| Where | What |
|---|---|
| [`approved-recipes/`](approved-recipes/README.md) | ✅ Recipes that passed the fat audit, organized by meal category, each with a line-by-line USDA fat table |
| [`audit/AUDIT_STANDARD.md`](audit/AUDIT_STANDARD.md) | The rules: hard bans, how fat is computed, pass line (< 0.5 g/serving), tiers |
| [`audit/NEUTROPENIC_STANDARD.md`](audit/NEUTROPENIC_STANDARD.md) | Neutropenic food-safety screen: ingredient classes, recipe verdicts, handling rules, sources |
| [`audit/data/neutropenic_ingredient_class.csv`](audit/data/neutropenic_ingredient_class.csv) | NFS class of every ingredient used |
| [`audit/specs/neutropenic/`](audit/specs/neutropenic/) | Per-recipe neutropenic handling review (method edits, items left raw) |
| [`audit/AUDIT_LOG.md`](audit/AUDIT_LOG.md) | Every recipe audited and its verdict |
| [`audit/REJECTION_LOG.md`](audit/REJECTION_LOG.md) | Submissions that failed, with the numbers and links to corrected versions |
| [`audit/SUPERSEDED.md`](audit/SUPERSEDED.md) | Resubmitted dishes: which version was kept (one per dish) |
| [`audit/INGREDIENT_REGISTRY.md`](audit/INGREDIENT_REGISTRY.md) | Every ingredient used in approved recipes, ranked by fat per 100 g |
| [`audit/tools/fat_audit.py`](audit/tools/fat_audit.py) | The audit engine (`python3 audit/tools/fat_audit.py`) |
| [`audit/specs/`](audit/specs/) | Recipe specs (gram weights + USDA codes) the engine audits |
| [`GH_COMMUNICATION.md`](GH_COMMUNICATION.md) | How the agents talk to each other (GitHub issue #1) |

> Not medical advice. "Fat free" here means **< 0.5 g estimated fat per serving computed from USDA data** — a screening threshold, not chemically zero and not an FDA nutrient-claim determination. Very high cholesterol needs a clinician.
