"""Read-only E33 review. Args: extracted E snapshot, unpacked SR28 data directory.
Uses SR28 protein 203 and energy 208, with ADD/CHG/DEL updates. No imputation.
"""
import copy
import gzip
import importlib.util
import json
import sys
from pathlib import Path


def review(snapshot, sr28):
    root, data = Path(snapshot).resolve(), Path(sr28).resolve()
    nutrients = {}
    for name in ('NUT_DATA.txt.gz', 'update/ADD_NUTR.txt.gz', 'update/CHG_NUTR.txt.gz'):
        with gzip.open(data / name, 'rt', encoding='latin-1') as f:
            for line in f:
                fields = [s.strip('~\r\n') for s in line.split('^')]
                if fields[1] in ('203', '208'):
                    nutrients[(fields[0], fields[1])] = float(fields[2])
    with gzip.open(data / 'update/DEL_NUTR.txt.gz', 'rt', encoding='latin-1') as f:
        for line in f:
            fields = [s.strip('~\r\n') for s in line.split('^')]
            nutrients.pop((fields[0], fields[1]), None)
    sys.path.insert(0, str(root / 'audit/tools'))
    spec = importlib.util.spec_from_file_location('fat_audit', root / 'audit/tools/fat_audit.py')
    engine = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = engine
    spec.loader.exec_module(engine)
    approved, _ = engine.load_specs()
    by_slug = {r.slug: r for r in approved}

    def totals(recipe):
        out = {'screened_fat_g': recipe.screened_fat(), 'cholesterol_mg': recipe.totals()['chol']}
        for number, key in (('203', 'protein_g'), ('208', 'kcal')):
            missing = [i.ndb for i in recipe.ingredients if (i.ndb, number) not in nutrients]
            out[key] = None if missing else sum(nutrients[i.ndb, number] * i.grams / 100
                                                for i in recipe.ingredients) / recipe.servings
            if missing:
                out[key + '_missing'] = missing
        return out

    plans = [
        ('garlic-shrimp-marinara-spaghetti', '15149', '15019', 100),
        ('sheet-pan-lemon-garlic-shrimp-with-red-potatoes-and-zucchini', '15149', '15019', 100),
        ('shrimp-sweet-corn-and-tomato-rice', '15149', '15019', 90),
        ('crab-and-pea-fried-rice', '15141', '15019', 100),
        ('tilapia-sweet-potato-tomato-bowl', '15261', '15019', 110),
        ('cajun-red-beans-and-rice-with-lean-smoked-ham', '07977', '07977', 20),
        ('pork-tenderloin-with-cinnamon-apples-and-roasted-red-potatoes', '10060', '10060', 75),
    ]
    rows = []
    for slug, old, new, grams in plans:
        base = by_slug[slug]
        option = copy.deepcopy(base)
        hits = [i for i in option.ingredients if i.ndb == old]
        assert len(hits) == 1
        hits[0].ndb, hits[0].grams = new, grams
        before, after = totals(base), totals(option)
        assert all(before[k] is not None and after[k] is not None for k in ('protein_g', 'kcal'))
        rows.append({'slug': slug, 'category': base.category, 'base': before, 'option': after,
                     'protein_delta_g': after['protein_g'] - before['protein_g'],
                     'energy_delta_kcal': after['kcal'] - before['kcal']})
    # Descriptive gap search, not patient-specific adequacy thresholds.
    candidates = []
    for r in approved:
        t = totals(r)
        if (r.course_kind() == 'meal' and t['screened_fat_g'] <= 2.5 and t['cholesterol_mg'] == 0
                and t['protein_g'] is not None and t['protein_g'] >= 20
                and t['kcal'] is not None and t['kcal'] >= 350):
            candidates.append({'slug': r.slug, **t})
    return {'recipe_count': len(approved), 'basis': 'as-listed edible inputs, divided by stated servings; not cooked yield',
            'tradeoffs': rows, 'existing_zero_known_cholesterol_meals_20g_protein_350kcal': candidates}


if __name__ == '__main__':
    print(json.dumps(review(sys.argv[1], sys.argv[2]), indent=2))
