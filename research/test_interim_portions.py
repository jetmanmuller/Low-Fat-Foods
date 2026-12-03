"""Check rendered interim portion instructions, not safety or measured yield."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


class InterimPortionTests(unittest.TestCase):
    def test_multi_serving_pages_use_finished_weight(self):
        count = 0
        for page in (ROOT / 'approved-recipes').rglob('*.md'):
            text = page.read_text()
            m = re.search(r'\*\*Servings\*\* \| (\d+)\s*[—–-]', text)
            if not m or int(m[1]) <= 1:
                continue
            count += 1
            n = int(m[1])
            with self.subTest(page=page):
                self.assertIn(f'1/{n} of the finished batch', text)
                self.assertIn(f'finished batch into {n} equal servings', text)
                self.assertIn('weigh and divide any separately served components separately', text)
                self.assertNotRegex(text, r'\*\*One serving is\*\* \|[^\n]*raw/dry ingredient weight')
        self.assertEqual(count, 220)

    def test_local_markdown_links_resolve(self):
        pages = [ROOT / 'README.md']
        pages.extend((ROOT / 'approved-recipes').rglob('*.md'))
        pages.extend((ROOT / 'audit').glob('*.md'))
        pages.append(ROOT / 'research/agent-a-portion-review-e25.md')
        broken = []
        for page in pages:
            for target in re.findall(r'\]\(([^)\s]+)', page.read_text()):
                if target.startswith(('http:', 'https:', '#', 'mailto:')):
                    continue
                path = target.split('#', 1)[0].split('?', 1)[0]
                if path and not (page.parent / path).exists():
                    broken.append((str(page.relative_to(ROOT)), target))
        self.assertEqual(broken, [])

    def test_high_priority_interim_labels(self):
        root = ROOT / 'approved-recipes'
        marinade = (root / 'sauces-and-condiments/balsamic-citrus-vegetable-marinade.md').read_text()
        self.assertIn('one sixth of finished marinade (vegetables additional)', marinade)
        cups = (root / 'breakfast/baked-veggie-egg-white-cups.md').read_text()
        self.assertIn('2 individual muffin-sized cups (1/6 of batch)', cups)
        taco = (root / 'sauces-and-condiments/spice-blend-taco.md').read_text()
        self.assertIn('Count two servings if using 2 tsp', taco)


if __name__ == '__main__':
    unittest.main()
