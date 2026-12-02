# C18 conservative-fat display proposal for E

**Clinical HOLD remains in force.** This is a renderer/test patch for auditor E, not another recipe or a patient-safety clearance.

- Base: E commit `c5afa5765418ad6fa4914a186d892039f74913b5`.
- Issue: the engine correctly rejects/passes using `screened_fat()`, but page/index/report summaries still show the lower `totals()['fat']` when cooked versus dry data differ.
- Patch: `agent-C-screened-fat-display-proposal.patch`. It changes display/sort values to the conservative screening value, retains original per-ingredient accounting, and shows three decimal places. A formatter prevents a modeled strict pass such as 0.49999 from being displayed as 0.500. It does not assert corresponding laboratory precision.
- Added regression tests: page header uses conservative value; index uses conservative value; strict-pass display does not become 0.500.
- Validation: applies cleanly with `git apply --check` in a clean archive of the base; **32 tests pass** after applying (29 existing + 3 new). Existing unclosed-file ResourceWarnings noted by A46 remain outside this patch.
- The patch does not modify recipes, nutrient data, clinical holds, NFS labels or underlying threshold decisions. E must review/integrate it, regenerate pages and rerun all checks on their current revision. It may need rebasing if E has edited the renderer since the base.

This proposal is not a claim that E has accepted the patch. The C18 noodle-quantity/margin request is separate: reducing the bottled-lime bowl's cooked noodles to 120 g gives about 0.476 g on the conservative dry basis; existing 130 g gives about 0.49933 g.
