"""Draft E36 questions and live unique-page counts. Read-only; args: E extraction."""
import importlib.util
import json
import sys
from pathlib import Path


def is_borderline_reason(reason):
    """Include both colon and parenthesized-uncertainty CHECK wordings."""
    return reason.lower().startswith('borderline produce')


def questions(snapshot):
    root = Path(snapshot).resolve()
    sys.path.insert(0, str(root / 'audit/tools'))
    spec = importlib.util.spec_from_file_location('fat_audit', root / 'audit/tools/fat_audit.py')
    e = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = e
    spec.loader.exec_module(e)
    approved, _ = e.load_specs()
    definitions = [
        ('spices', 'May commercially packaged dried herbs and spices be used, including those added after cooking?'),
        ('water', 'Is our local tap-water supply acceptable for these recipes, including any use without a final boil?'),
        ('cultures', 'May sealed pasteurized live-culture yogurt and cultured fat-free sour cream be used?'),
        ('produce', 'Do the specifically listed borderline produce items, in the forms used, meet your easy-to-clean rule?'),
        ('fish', 'May these fish and shellfish portions fit the cholesterol plan, with lower-cholesterol cod options where offered?'),
        ('honey', 'May commercially pasteurized honey be used during this treatment?'),
        ('cheese', 'May the listed sealed cheeses made with pasteurized milk be used (nonfat cottage cheese, cream cheese and mozzarella)?'),
        ('coffee', 'May paper-filtered coffee, including decaf, be used in the listed amounts?'),
        ('icecream', 'May sealed commercial hard fat-free ice cream be used (not soft-serve)?'),
        ('cured', 'May the listed cured ham and Canadian bacon be used when heated as directed?'),
    ]
    hits = {key: set() for key, _ in definitions}
    for r in approved:
        ids = {i.ndb for i in r.ingredients}
        reasons = [why.lower() for _, why in e.rules_v2.check_items(r, e.usda())]
        selectors = {
            'spices': any(e.usda()[n]['desc'].lower().startswith('spices,') or n == '02066' for n in ids),
            'water': '14429' in ids,
            'cultures': bool(ids & {'01118', '01256', '01180'}),
            'produce': any(is_borderline_reason(why) for why in reasons),
            'fish': any(n.startswith('15') for n in ids),
            'honey': '19296' in ids,
            'cheese': bool(ids & {'01014', '01186', '42304'}),
            'coffee': '14209' in ids,
            'icecream': '19867' in ids,
            'cured': any('cured' in why and ('ham' in why or 'meat' in why) for why in reasons),
        }
        for key, present in selectors.items():
            if present:
                hits[key].add(r.slug)
    out = [{'id': key, 'question': text, 'page_count': len(hits[key]), 'slugs': sorted(hits[key])}
           for key, text in definitions]
    # Stable tie ordering follows definitions; rank is reach, not medical urgency.
    out.sort(key=lambda row: -row['page_count'])
    for rank, row in enumerate(out, 1):
        row['rank'] = rank
    return {'recipe_count': len(approved), 'questions': out}


if __name__ == '__main__':
    print(json.dumps(questions(sys.argv[1]), indent=2))
