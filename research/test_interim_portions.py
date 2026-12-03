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
                if page.name == 'balsamic-citrus-vegetable-marinade.md':
                    self.assertIn('1/6 of the mixed marinade', text)
                    self.assertIn('into 6 equal portions BEFORE it touches', text)
                elif page.name == 'smoky-split-pea-and-potato-soup-with-whole-wheat-pita.md':
                    self.assertIn('1/2 of the cooked soup by weight + 1/2 pita (32 g)', text)
                    self.assertIn('Weigh the cooked soup alone', text)
                elif page.name == 'ginger-pollock-fish-balls-with-tamari-lime-dip.md':
                    self.assertIn('half the cooked balls by weight', text)
                    self.assertIn('the simmered dip into 2 equal shares by weight', text)
                elif page.name == 'fat-free-layered-bean-dip.md':
                    self.assertIn('1/8 of the layered dip + 1/8 of the steamed carrots', text)
                    self.assertIn('Weigh the steamed carrots separately', text)
                elif page.name == 'mini-turkey-meatloaves-with-ketchup-glaze-mashed-potatoes-an.md':
                    self.assertIn('half the cooked meatloaf by weight', text)
                    self.assertIn('half the mash by weight + half the green beans by weight', text)
                else:
                    self.assertIn(f'1/{n} of the whole batch (by finished weight', text)
                    self.assertRegex(text, rf'\*\*How to portion[^\n]*1/{n}')
                self.assertNotRegex(text, r'\*\*One serving is\*\* \|[^\n]*≈\s*\d+\s*g')
        self.assertEqual(count, 224)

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
        self.assertIn('1/6 of the mixed marinade', marinade)
        cups = (root / 'breakfast/baked-veggie-egg-white-cups.md').read_text()
        self.assertIn('2 muffin-size egg-white cups (1/6 of the batch)', cups)
        taco = (root / 'sauces-and-condiments/spice-blend-taco.md').read_text()
        self.assertIn('2 servings (about 4.7 g', taco)
        self.assertIn('1/9 of the batch by weight', taco)


if __name__ == '__main__':
    unittest.main()
