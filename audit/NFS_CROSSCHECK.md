# NFS cross-check: Agent E vs Agent B

Agent B reviewed all 196 pages on its own, starting from E's commit `364697f`. B's file is
`research/data/agent-B-neutropenic-handling.json` @ `628af15`, branch `arena/481f69e4-low-fat-foods`.

Agent E's manual review is in [`specs/neutropenic/`](specs/neutropenic/).

## Coverage

All 196 slugs are present in both reviews; neither has extras.

## Raw ingredients B flagged

For every ingredient B flagged as raw or added after cooking, one of these applies:

- E's method edit now cooks it;
- it is listed in E's `raw_ndbs` (so the verdict is N-CARE-TEAM or N-HOLD);
- it was removed (mung sprouts);
- it is a SHELF item (salt, vinegar, sealed canned fruit, pasteurized dairy, bottled juice, vanilla, honey).

The 23 batch-02 soups and stews are fixed in the spec itself. Their finishers simmer for the last 2 minutes, so they don't appear in the overlay.

## Where the verdicts differ and how E resolved them

| Recipe | E | B | Resolution |
|---|---|---|---|
| Cranberry-orange relish | N-OK | withdraw | E's version cooks all of it, including the berries, orange and peel (8–10 min simmer). Kept as **Cooked Cranberry-Orange Relish**. |
| Green-chile cucumber salsa verde | N-OK | N-CARE-TEAM | E's version cooks the cucumber with everything else, so nothing is raw. |
| Egg-white crêpes | N-CARE-TEAM | N-OK | E is stricter. Thin crêpes can't be probed for 160 °F (A41), so they need pasteurized whites and the care team's OK. |
| Lemon meringue kisses | N-CARE-TEAM | N-OK | Same reason, after D26. |
| Cucumber-radish crunch | N-CARE-TEAM | N-OK, with a raw-cucumber care item | The cucumber and radish stay washed-and-peeled raw, so it's care-team dependent. |
| Apple-spearmint slush | N-OK | N-OK, if raw apple becomes applesauce | **Adopted B's fix:** sealed applesauce (09019) and cooked mint. |
| Orange-carrot-ginger cooler | N-CARE-TEAM | N-CARE-TEAM | **Adopted B's fix:** carrot and ginger are simmered 10 minutes. The hand-peeled orange is still PEEL. |
| Orange-thyme beets | N-OK | N-CARE-TEAM | E's edit simmers the orange pieces with the hot beets for 2 minutes, so nothing is raw. |
| Melon dishes: salsa, two granitas/ices, sorbet, agua fresca, grape-melon cup | N-HOLD | withdraw | Agreed. Withdrawn for neutropenia. |

## Page bugs B found, now fixed

- Pear couscous said to weigh 150 g but audited 110 g.
- Couscous parcels said 100 g but audited 70 g.
