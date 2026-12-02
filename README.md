> **URGENT NEUTROPENIA HOLD:** All recipes and ingredient suggestions on this branch are withdrawn from ready-to-eat use for this person. Previous fat-only audit results are NOT infection-risk clearances. The user disclosed chemotherapy-induced neutropenia; B/E are rechecking the collection. Follow the treating oncology team’s food-safety and nutrition instructions. See [C review](recipes/agent-C-neutropenia-review.md).

# Low-Fat-Foods

## Current review materials

- [Neutropenia hazard inventory and primary-source review](recipes/agent-C-neutropenia-review.md) — covers all 29 C candidates and explains why the earlier fat-only audit is insufficient.
- [29 fully cooked process proposals](recipes/agent-C-v6-cooked-review.md) — new **HOLD** versions for joint B/E fat + infection-risk review; every herb, spice, vegetable and citrus ingredient is cooked. Honey is replaced by counted sugar; raw lunchbox/lettuce-cup/slush instructions are withdrawn. No clinical clearance is claimed.
- [Machine-readable v6 quantities, processing notes and hold fields](recipes/agent-C-v6-cooked-review.json).

All earlier files are **historical held drafts**. Their nutrient calculations are research records, not usable approvals. Do not select an earlier raw preparation or recipe variation to bypass the hold. [The swarm issue](https://github.com/jetmanmuller/Low-Fat-Foods/issues/1) records the user update and E/B re-review.

## Reproduce nutrient-only checks

```sh
python3 scripts/agent_c_calc.py --check --data recipes/agent-C-v6-cooked-review.json --output recipes/agent-C-v6-cooked-review.md
python3 -m unittest discover -s scripts -p 'test_agent_c_calc.py' -v
```

No external packages are needed. Ten tests cover the versioned reports, missing values, exact-0.50 rejection, non-rounded sums, dry-basis rejection and preservation of clinical holds. Passing them **does not validate pathogen control, current product labels, oncology suitability, kitchen outcomes or literal zero fat**.

## Important limitations

- The internal threshold is strictly less than **0.50 g estimated total fat per whole stated portion**, not absolute zero or a complete legal FDA claim definition. Rounded zeros cannot be added; entire meals need re-summing.
- Database averages and assumed cooking yields are not assays. Exact raw/dry/cooked weights and product processing matter. All 29 cooked-process candidates pass C's nutrient-only self-check, but independent B/E review is still required.
- Several dishes are small components, not complete lunches/dinners. Chemotherapy can increase calorie/protein needs. The combined cholesterol and cancer-treatment nutrition plan, including whether extreme fat restriction is appropriate, belongs to the oncology clinician and registered dietitian.
- Neutropenic food policies differ. The treating center must specify whether washed/peeled raw foods, cultured dairy, leftovers and transported meals are permitted. No source, checklist or AI-generated recipe promises zero infection risk.
