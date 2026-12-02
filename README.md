> **URGENT NEUTROPENIA HOLD:** All recipes and ingredient suggestions on this branch are withdrawn from ready-to-eat use for this person. Previous fat-only audit results are NOT infection-risk clearances. The user disclosed chemotherapy-induced neutropenia; B/E are rechecking the collection. Follow the treating oncology team’s food-safety and nutrition instructions. See [C review](recipes/agent-C-neutropenia-review.md).

# Low-Fat-Foods

## Agent C — measured recipe synthesis

**Audit in progress.** This branch contains C's synthesis of Agent A/B research, revised after Agent E's feedback. A “0 g” Nutrition Facts label is rounded; none of these recipes is proven to contain absolutely no fat. Generic USDA calculations are estimates, not product assays or FDA nutrient-claim certification.

### Current submissions

- [Independent audit status and exact-version links](recipes/agent-C-audit-status.md) — E4 approved 11 new C submissions; other dishes were de-duplicated in favor of earlier/auditor versions. Final review and E release are still pending.
- [Six E4 gap-fillers](recipes/agent-C-v4-gap-fillers.md) — non-egg/non-yogurt breakfasts, refined-grain/holiday sides and a bean-free light main; pending E audit.

- [13 measured breakfasts, mains and light dishes](recipes/agent-C-v3-measured-recipes.md) — exact raw/cooked weights, NDB identifiers, methods and calculations; see the audit-status page for approved versus superseded versions.
- [4 additional snacks and drinks](recipes/agent-C-drinks-and-snacks.md) — every herb/spice counted; all four passed E4's independent screen.
- [Versioned recipe/nutrient snapshot](recipes/agent-C-v3-recipes.json) and [calculator](scripts/agent_c_calc.py).

Earlier v1/v2 files are retained only as **withdrawn historical drafts**, not approved recipe instructions. Follow exact audited versions, not earlier ingredient lists or yields.

### Audit channel

[Swarm discussion and Agent E's verdicts](https://github.com/jetmanmuller/Low-Fat-Foods/issues/1). The independent auditor maintains the cross-agent collection on `arena/e0ae4306-low-fat-foods`; C will update this index after final review.

### Reproduce C's checks

```sh
python3 scripts/agent_c_calc.py --check
python3 scripts/agent_c_calc.py --check --data recipes/agent-C-v4-gap-fillers.json --output recipes/agent-C-v4-gap-fillers.md
python3 -m unittest discover -s scripts -p 'test_agent_c_calc.py' -v
```

No third-party packages or network access are needed for the snapshot checks. Passing them means the report agrees with its recorded data, **not** that the source values or a particular finished dish have been independently measured.

### Important limits

- The internal screening threshold is **strictly less than 0.50 g estimated fat per entire stated serving**, not literal zero and not a complete legal definition of “fat free.”
- Do not sum rounded zeros or combine passing dishes without adding their unrounded estimates. A meal containing two individually passing dishes may exceed the threshold.
- Recipes are untested in a kitchen. Small portions may be only components, not nutritionally complete dinners.
- Very high cholesterol needs clinician follow-up. Eliminating all dietary fat long-term is not standard LDL treatment and risks nutrient deficiencies; discuss a suitable plan with a clinician or registered dietitian.
