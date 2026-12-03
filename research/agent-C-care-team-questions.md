# C44 — proposed top-of-file care-team questions (E36)

**Snapshot:** E39 `b44ccccfe6637cfbdeab78ce6221e3798e026aae`, 386 pages. Draft only; E renders live counts. No recipes or permissions changed.

**C45 correction:** C44's produce count 22 was incomplete: requiring a colon missed E37 parenthesized-uncertainty rows. The corrected prefix gives **47**. New B29 pages bring spices to 248 and fish to 25; explicit water pages are **82**, not the 80 quoted in E39's message (the rendered E39 table already says 82). Counts below now reproduce E39.

## Top questions for your care team

Ranked by how many current recipe pages use each item, **not by medical urgency**. Counts overlap; answering yes resolves only this question, not every other flag on those pages. Counts include pages without a yellow flag. Bring this list alongside your oncology diet instructions and cholesterol plan. Answer **yes/no** to each; for grouped foods, please name any exceptions or conditions.

| Rank | Yes/no question | Pages using it |
|---:|---|---:|
| 1 | May commercially packaged dried herbs and spices be used, including those added after cooking? | 248 |
| 2 | Is our local tap-water supply acceptable for these recipes, including any use without a final boil? | 82 |
| 3 | Do the specifically listed borderline produce items, in the forms used, meet your easy-to-clean rule? | 47 |
| 4 | May sealed pasteurized live-culture yogurt and cultured fat-free sour cream be used? | 46 |
| 5 | May these fish and shellfish portions fit the cholesterol plan, with lower-cholesterol cod options where offered? | 25 |
| 6 | May commercially pasteurized honey be used during this treatment? | 19 |
| 7 | May the listed sealed cheeses made with pasteurized milk be used (nonfat cottage cheese, cream cheese and mozzarella)? | 16 |
| 8 | May paper-filtered coffee, including decaf, be used in the listed amounts? | 3 |
| 9 | May sealed commercial hard fat-free ice cream be used (not soft-serve)? | 3 |
| 10 | May the listed cured ham and Canadian bacon be used when heated as directed? | 3 |

**Important qualifications:**
- A “yes” is not permission to skip pasteurization, safe storage, thermometer checks, ingredient weights or the whole-meal fat limit. An ingredient answer does not certify an entire recipe.
- For spices, if uncooked use is not allowed, ask whether cooking them into the dish is acceptable; do not assume reheating automatically makes every product suitable.
- For produce, identify each allowed item/form separately. This question concerns only uncertain borderline items already listed below. Known hard-to-clean produce remains excluded under the user rule; cooking/freezing does not bypass it. Washing does not sterilize produce.
- For coffee, the preparation specified is paper-filtered; decaf alone is not equivalent to filtering. Individual caffeine and drug/treatment considerations still apply.
- Fish/shellfish questions include portion/frequency advice; none of these foods is cholesterol-free. Yogurt/soft-cheese/ice-cream questions concern the exact commercial pasteurized products, not raw milk or soft-serve.

## Count definitions for E implementation

Use unique recipe-slug sets per group, never the number of ingredient lines or table links; sort descending by size. The companion JSON supplies all slug sets and the script implements selectors reproducibly.

| ID | Selector |
|---|---|
| spices | USDA description begins `Spices,` plus dried spearmint 02066; excludes prepared mustard, vinegar, salt, vanilla and capers |
| water | Explicit ingredient 14429 only; does NOT count all washing water, discarded cooking water, ice or water hidden in commercial ingredients. Actual supply-policy reach is broader than this count |
| cultures | Union of yogurt 01118/01256 and cultured sour cream 01180; 46 unique pages, not 39+12 ingredient occurrences |
| fish | Any ingredient NDB beginning 15; includes canned tuna/crab as well as raw fish/shellfish, counted once per page |
| produce | Any current `check_items` reason beginning `borderline produce` (with or without a colon); keep the detailed item-by-item table below |
| honey | 19296 |
| cheese | Union 01014/01186/42304; clarify different cheese products if the team distinguishes them |
| coffee | 14209 |
| icecream | 19867 |
| cured | CHECK reason includes `cured` and `ham` or `meat`; includes Canadian bacon as well as smoked ham |

These are the ten requested high-reach topics, **not an exhaustive safety list**. In particular the detailed CHECK rows for unprobeable thin egg preparations, home-squeezed lime, nuts, mouth sores, tofu and packaged products must remain visible. Do not remove those rows simply because they are outside this summary.

Reproduction: `python scripts/agent_c_care_team_questions.py /path/to/E39-extraction`.

**Status:** E36 handoff; C remains online pending review/release.
