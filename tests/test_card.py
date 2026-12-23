"""The card of a chart: its corners, its type and its curve. The charts are made up here."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / 'tools')]
from c2s import RES, Chart, Note
from fingers import perform
from patterns import KINDS
from scores import AROUND
try:
    import card
    from PIL import Image
except ImportError: card = None


def mark(relative, score=50): return {'relative': relative, 'score': score}


def trills():
    """8 quiet measures, 8 of a fast trill, and 8 with one tap at the end."""
    c = Chart(bpms=[(0, 180.0)], mets=[(0, 4, 4)], sfl=[])
    c.notes = [Note('TAP', m * RES, 6, 4, air='') for m in (*range(8), 23)]
    c.notes += [Note('TAP', 8 * RES + i * RES // 16, 3 if i % 2 else 10, 3, air='') for i in range(128)]
    return c.sort()


@unittest.skipIf(card is None, 'needs Pillow')
class Card(unittest.TestCase):
    def test_every_technique_has_a_corner(self): self.assertEqual(sorted(AROUND), sorted(set(KINDS) - {'Gimmick'}))   # that is not in the notes

    def test_type_is_what_the_chart_has_most_of_beside_others(self):
        kinds = lambda tags=(), **m: card.kind_of(list(tags), {k: mark(v) for k, v in m.items()})
        self.assertEqual(kinds(Trill=28, Jacks=5, Rolls=40, speed=50), ['Rolls', 'Trill'])   # speed is told poorly
        self.assertEqual(kinds(Trill=27, Rolls=40), ['Rolls'])
        self.assertEqual(kinds(['Jacks', 'Trill'], Trill=49, Rolls=50, Jacks=49), ['Jacks', 'Trill'])   # all at .99: the clearer tags
        self.assertEqual(kinds(Rolls=25, Cyaegha=40), ['Rolls'])   # a trace of what most charts have none of
        self.assertEqual(kinds(['Cyaegha'], Rolls=25, Cyaegha=40), ['Cyaegha'])
        self.assertEqual(kinds(['Trill'], Trill=19, move=50), []); self.assertEqual(kinds(), [])

    def test_shares(self):
        self.assertEqual([card.part_of(mark(v)) for v in (-50, 0, 50)], [0.01, 0.5, 0.99])
        self.assertEqual(card.part_of(mark(-4, 0)), 0)   # most charts have none either: that makes it no 46
        self.assertEqual((card.reach(0), card.reach(1), card.reach(3), card.reach(-1)), (card.CORE, 1, 1, card.CORE))
        x, y = card.at((100, 100), 50, 0, 21)
        self.assertAlmostEqual(x, 100); self.assertAlmostEqual(y, 50)   # the first corner is at the top
        self.assertGreater(card.at((100, 100), 50, 1, 21)[0], 100)      # and the next to the right

    def test_a_high_corner_is_drawn_and_a_low_one_is_not(self):
        img = Image.new('RGB', (400, 400), (0, 0, 0)); n = 7
        card.polygon(img, (100, 100), 80, [0.99] + [0] * (n - 1))
        def coloured(k):   # is there the polygon's colour half of the way to the corner?
            x, y = card.at((100, 100), 80 * 0.4, k, n); p = img.getpixel((round(x * card.FINE), round(y * card.FINE)))
            return max(p) - min(p) > 60
        self.assertTrue(coloured(0)); self.assertFalse(coloured(3))

    def test_curve_shows_where(self):
        chart = trills(); high = card.curve(chart, perform(chart), 24)
        self.assertEqual(len(high), 24); self.assertGreater(min(high[10:15]), max(high[2:7]))

    def test_slow_parts_have_a_corner_and_a_line(self):
        c = trills(); f = card.facts_of(c, perform(c)); self.assertEqual((f['shares'][-1], f['slow'], f['slowly']), (('慢速', 0), [], ''))
        c.sfl = [(8 * RES, 6 * RES, 0.5), (14 * RES, 2 * RES, 0.7)]; self.assertLess(card.facts_of(c, perform(c))['shares'][-1][1], 0.1)   # a trill is read once
        for k, n in enumerate(c.notes): n.cell = (2, 10, 0, 12, 4, 8)[k % 6]
        f = card.facts_of(c, perform(c))
        self.assertGreater(f['shares'][-1][1], 0.5); self.assertEqual(f['slowly'], '蓝线：慢速 0.5～0.7 倍')
        self.assertAlmostEqual(f['slow'][0][0], c.seconds(8 * RES), delta=0.2); self.assertEqual(len(f['shares']), len(AROUND) + 1)

    def test_card_is_drawn_without_a_model(self):
        facts = {'shares': [(KINDS[k], i / 20) for i, k in enumerate(AROUND)], 'kind': '米粒＋米粒大划型', 'constant': '14.6', 'level': 14.6, 'said': '', 'line': '900 键，2:00',
                 'curve': [14.0, 0.0] * 36, 'seconds': 120.0, 'hard': [(118.0, 120.0, '很长的一串' * 40)], 'tags': list(KINDS.values()), 'slow': [(0.0, 9.0), (119.9, 120.0)], 'slowly': '蓝线：慢速 0.5 倍'}
        for change in ({}, {'hard': [], 'tags': [], 'curve': [0.0] * 72, 'slow': [], 'slowly': ''}):
            img = card.card({**facts, **change}, '很长的曲名' * 30)
            self.assertEqual(img.size, (card.WIDTH, card.HEIGHT))


if __name__ == '__main__': unittest.main()
