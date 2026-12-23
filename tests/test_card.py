"""The card of a chart: its corners, its type and its spectrum. The charts are made up here."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / 'tools')]
from c2s import RES, Chart, Note
from fingers import perform
try:
    import card
    from PIL import Image, ImageDraw
except ImportError: card = None


def marks(**relative):
    names = dict(zip(('fingers', 'trill', 'jacks', 'stamina', 'hands', 'small'), card.PLAYER_AXES))
    return {a: {'relative': relative.get(k, 0)} for k, a in names.items()}


def trills():
    """8 quiet measures, 8 of a fast trill, and 8 with one tap at the end."""
    c = Chart(bpms=[(0, 180.0)], mets=[(0, 4, 4)], sfl=[])
    c.notes = [Note('TAP', m * RES, 6, 4, air='') for m in (*range(8), 23)]
    c.notes += [Note('TAP', 8 * RES + i * RES // 16, 3 if i % 2 else 10, 3, air='') for i in range(128)]
    return c.sort()


@unittest.skipIf(card is None, 'needs Pillow')
class Card(unittest.TestCase):
    def test_type_needs_more_than_others_have(self):
        first, second = list(card.PLAYER_AXES)[:2]
        self.assertEqual(card.kind_of(marks(fingers=19)), [])
        self.assertEqual(card.kind_of(marks(fingers=40, trill=10)), [first])
        self.assertEqual(card.kind_of(marks(fingers=30, trill=40)), [second, first])
        self.assertEqual(card.kind_of(marks(fingers=40, trill=27)), [first])

    def test_shares_stay_on_the_stone(self):
        self.assertEqual([card.part_of({'relative': v}) for v in (-50, 0, 50)], [0.01, 0.5, 0.99])
        self.assertEqual((card.reach(0), card.reach(1), card.reach(3), card.reach(-1)), (card.CORE, 1, 1, card.CORE))
        x, y = card.at((100, 100), 50, 0)
        self.assertAlmostEqual(x, 100); self.assertAlmostEqual(y, 50)   # the first corner is at the top
        self.assertGreater(card.at((100, 100), 50, 1)[0], 100)          # and the next to the right

    def test_a_high_corner_is_drawn_and_a_low_one_is_not(self):
        img = Image.new('RGB', (400, 400), (0, 0, 0)); g = ImageDraw.Draw(img)
        card.stone(g, (100, 100), 80, [0.99, 0, 0, 0, 0, 0])
        def coloured(k):   # is there the stone's colour 0.4 of the way to the corner, beside the line in the middle?
            x, y = card.at((100, 100), 80 * 0.4, k); p = img.getpixel((round(x * card.FINE) + 8, round(y * card.FINE)))
            return max(p) - min(p) > 60
        self.assertTrue(coloured(0)); self.assertFalse(coloured(3))

    def test_spectrum_shows_where_and_what(self):
        chart = trills(); perf = perform(chart); parts = card.spectrum(chart, perf, 24)
        self.assertEqual(len(parts), 24)
        quiet, fast = parts[2:7], parts[10:15]
        self.assertGreater(min(v for v, _ in fast), max(v for v, _ in quiet))
        self.assertEqual({a for _, a in fast}, {'交互'}); self.assertEqual({a for _, a in quiet}, {None})

    def test_every_axis_has_a_colour_and_a_picture(self):
        self.assertEqual(list(card.COLORS), list(card.PLAYER_AXES)); self.assertEqual(set(card.PICTURES), set(card.PLAYER_AXES))
        for notes in card.PICTURES.values():
            for left, width, below, height in notes: self.assertTrue(left >= 0 and below >= 0 and left + width <= 7.01 and below + height <= 7.01)

    def test_card_is_drawn_without_a_model(self):
        facts = {'axes': marks(small=45, trill=40), 'constant': '14.6', 'level': 14.6, 'said': '', 'line': '900 键，2:00', 'spectrum': [(14.0, '米粒'), (0.0, None)] * 36, 'seconds': 120.0,
                 'hard': [(118.0, 120.0, '米粒')], 'tags': [('配置', '很长的一串' * 40)], 'foot': ('一', '二')}
        img = card.card(facts, '很长的曲名' * 30)
        self.assertEqual(img.width, card.WIDTH)
        r, g, b = img.getpixel((5, 5)); self.assertTrue(b > r and g > r)   # the card has the colour of its first axis


if __name__ == '__main__': unittest.main()
