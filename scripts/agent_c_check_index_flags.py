"""Read-only C review of an extracted E collection; never rewrites approved pages.
Usage: python scripts/agent_c_check_index_flags.py /path/to/E-snapshot
"""
import importlib.util
import json
import re
import sys
from pathlib import Path


def check(snapshot, compare_c36_baseline=True):
    root = Path(snapshot).resolve()
    tools = root / 'audit/tools'
    sys.path.insert(0, str(tools))
    spec = importlib.util.spec_from_file_location('fat_audit', tools / 'fat_audit.py')
    engine = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = engine
    spec.loader.exec_module(engine)
    approved, _ = engine.load_specs()
    reference = json.loads((Path(__file__).resolve().parents[1] /
                            'research/agent-C-cholesterol-saturated-fat-review.json').read_text())
    index = (root / 'approved-recipes/README.md').read_text()
    rows = {}
    for line in index.splitlines():
        if not line.startswith('| ['):
            continue
        cols = [c.strip() for c in line.split('|')[1:-1]]
        slug = re.search(r'\]\([^/]+/([^/]+)\.md\)', cols[0]).group(1)
        assert slug not in rows, slug
        rows[slug] = cols
    # Later E snapshots can add pages; compare every live row, not the old count.
    assert len(approved) == len(rows)
    if compare_c36_baseline:
        assert len(rows) >= reference['recipe_count']
    result = {'rows_checked': len(rows), 'cholesterol_flags': [], 'saturated_fat_flags': [],
              'unknown_cholesterol': 0, 'unknown_saturated_fat': 0}
    for recipe in approved:
        totals = recipe.totals()
        row = rows[recipe.slug]
        for metric, col, threshold, unit, decimals, flagged, unknown in (
            ('chol', 4, 100, 'mg', 0, 'cholesterol_flags', 'unknown_cholesterol'),
            ('sat', 3, 1, 'g', 2, 'saturated_fat_flags', 'unknown_saturated_fat')):
            value = totals[metric]
            if value is None:
                expected = f'? {unit}'
                result[unknown] += 1
            else:
                expected = f'{value:.{decimals}f} {unit}'
                if value >= threshold:
                    expected += ' 🔎'
                    result[flagged].append(recipe.slug)
            assert row[col] == expected, (recipe.slug, metric, row[col], expected)
    if compare_c36_baseline:
        for key in ('unknown_cholesterol', 'unknown_saturated_fat'):
            assert result[key] == reference[key], (key, result[key], reference[key])
        for metric, field, threshold, key in (
            ('chol', 'cholesterol_mg', 100, 'cholesterol_flags'),
            ('sat', 'saturated_fat_g', 1, 'saturated_fat_flags')):
            expected = {r['slug'] for r in reference['top10'][metric] if r[field] >= threshold}
            assert set(result[key]) == expected, (key, result[key], expected)
    # --live still checks EVERY rendered nutrient cell against live unrounded totals.
    # It only drops obsolete expectations from the historical C36 recipe set.
    meals = sum(r.course_kind() == 'meal' for r in approved)
    checks = sum(bool(engine.rules_v2.check_items(r, engine.usda())) for r in approved)
    assert f'**{len(approved)} recipes passed**: {meals} meals and {len(approved)-meals} ' in index
    assert f'**{checks}** include an item on the double-check list.' in index
    for r in approved:
        page = root / 'approved-recipes' / r.category / (r.slug + '.md')
        assert page.read_text().splitlines()[0] == '# ' + r.title, r.slug
        row = rows[r.slug]
        assert row[0].startswith(f'[{r.title}]({r.category}/{r.slug}.md)'), r.slug
    for target in re.findall(r'\]\(([^)]+)\)', index):
        if not target.startswith(('https://', 'http://', '#')):
            assert (root / 'approved-recipes' / target.split('#')[0]).resolve().is_file(), target
    result.update(meals=meals, other=len(approved)-meals, double_check_pages=checks,
                  titles_and_relative_links='PASS')
    # Check inclusive unrounded thresholds, not the formatted display value.
    for threshold in (100.0, 1.0):
        for value, flagged in ((None, False), (threshold - 1e-7, False),
                               (threshold, True), (threshold + 1e-7, True)):
            cell = engine._flag_cell(value, threshold, 'test', 2)
            assert ('🔎' in cell) == flagged
            assert ('?' in cell) == (value is None)
    assert 'not clinical cut-offs' in index
    assert 'unknown, not zero' in index
    assert engine.CHOL_FLAG == 100 and engine.SAT_FLAG == 1
    return result


if __name__ == '__main__':
    print(json.dumps(check(sys.argv[1], compare_c36_baseline='--live' not in sys.argv[2:]), indent=2))
