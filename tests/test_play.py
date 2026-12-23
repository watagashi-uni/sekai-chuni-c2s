"""tools/play.py on charts made up here: 120 BPM, so a measure is 2 s. Without Pillow there is nothing to test."""
import contextlib
import io
import random
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / 'tools'), str(ROOT / 'examples')]
try: import PIL   # noqa: F401
except ImportError: raise unittest.SkipTest('needs Pillow') from None
import patterns   # noqa: E402
import play   # noqa: E402
from c2s import RES, Chart, Line, Long, Note, save_c2s   # noqa: E402
from fingers import INDEX, LITTLE, MIDDLE, RING, THUMB, Performance, Touch, perform   # noqa: E402
from play import ABOVE, CELL, COLORS, CROSS, FIELD, GOLD, HANDS, KEY, LINE, SIDE, WHITE, mix   # noqa: E402

S16 = RES // 16
PX = 576   # a measure in the fields drawn here


def chart(notes=(), longs=(), lines=()):
    c = Chart(bpms=[(0, 120.0)], mets=[(0, 4, 4)])
    c.notes, c.longs, c.lines = list(notes), list(longs), list(lines)
    return c.sort()


def taps(step, *cells, width=4, start=RES, kind='TAP', air=''): return [Note(kind, start + k * step, c, width, air=air) for k, c in enumerate(cells)]
def touch(tick, cell, width, hand, *fingers, kind='TAP', **more): return Touch(tick, tick, cell, width, kind, hand, fingers, **more)


def held(long, *by):
    """A long note and who holds it: (from tick, hand, finger) ..."""
    return Touch(long.tick, long.last, *long.points[0][1:3], long.kind, by[0][1], (by[0][2],), held=[(t, hand, (f,)) for t, hand, f in by], source=long)


def played(*touches, lifts=()): return Performance(sorted(touches, key=lambda x: (x.tick, x.cell)), list(lifts), [], [])
def scene(c, perf): return play.Scene(c, perf, PX, CELL, play.font(play.SMALL)[0], True)


def at(img, m, cell, dx=0, dy=0):
    """The pixel at measure m (the field ends at measure 2) and at a place on the keys, or so many beside and below it."""
    return img.getpixel((round(SIDE + cell * CELL) + dx, round(ABOVE + (2 - m) * PX) + dy))


def count(img, color): return sum(n for n, c in img.getcolors(1 << 24) if c == color)


def some(seed, notes=30):
    """A chart of random keys, long notes and AIRs: not one a person would write."""
    r = random.Random(seed)
    out, longs, t = [], [], RES
    for _ in range(notes):
        w = r.choice((1, 1, 2, 3, 4, 8, 16))
        out.append(Note(r.choice(('TAP', 'CHR', 'FLK')), t, r.randrange(17 - w), w, air=r.choice(('', '', 'AIR', 'AUL', 'ADR'))))
        if r.random() < 0.3: longs.append(Long('SLD', [(t, r.randrange(12), 3, True), (t + 48, r.randrange(12), 4, True), (t + 900, r.randrange(12), 3, True)]))
        t += r.choice((3, 6, 16, 24, 48, 96))
    return chart(out, longs, [Line('TAP', [(RES, 4, 4, 5.0, False), (2 * RES, 8, 4, 5.0, True)])])


class Keys(unittest.TestCase):
    def test_a_key_has_the_colour_of_its_finger(self):
        perf = played(touch(RES + 96, 0, 4, 0, MIDDLE), touch(RES + 96, 12, 4, 1, RING))
        img = scene(chart(), perf).column(1, 2)
        self.assertEqual(at(img, 1.25, 0.5), COLORS[0][MIDDLE])
        self.assertEqual(at(img, 1.25, 12.5), COLORS[1][RING])
        self.assertEqual(at(img, 1.3, 0.5), FIELD)

    def test_a_wide_key_is_divided_as_the_fingers_lie(self):
        perf = played(touch(RES + 96, 0, 6, 0, INDEX, MIDDLE), touch(RES + 96, 8, 6, 1, MIDDLE, INDEX))
        img = scene(chart(), perf).column(1, 2)
        self.assertEqual([at(img, 1.25, x) for x in (0.4, 5.6, 8.4, 13.6)], [COLORS[0][MIDDLE], COLORS[0][INDEX], COLORS[1][INDEX], COLORS[1][MIDDLE]])

    def test_a_narrow_key_lies_on_a_wide_one(self):
        perf = played(touch(RES + 96, 6, 2, 1, INDEX), touch(RES + 96, 0, 16, 0, THUMB))
        self.assertEqual(at(scene(chart(), perf).column(1, 2), 1.25, 6.3), COLORS[1][INDEX])

    def test_keys_on_one_place_get_lower_where_they_come_fast(self):
        slow, fast, aside = (played(*(touch(k * d, k % 2 * c, 2, 0, INDEX) for k in range(6))).touches for d, c in ((24, 0), (6, 0), (6, 4)))
        self.assertEqual(set(play.room(slow, PX).values()), {KEY})
        for h in play.room(fast, PX).values(): self.assertLess(2 * h + 1, 6 * PX / RES)
        self.assertLess(max(play.room(fast, PX).values()), min(play.room(aside, PX).values()))

    def test_a_long_note_changes_colour_where_it_is_passed_on(self):
        l = Long('HLD', [(RES, 4, 4, True), (2 * RES, 4, 4, True)])
        img = scene(chart(longs=[l]), played(held(l, (RES, 0, LITTLE), (RES + 192, 1, THUMB)))).column(1, 2)
        below, above = at(img, 1.3, 5), at(img, 1.8, 5)
        for got, (h, f) in ((below, (0, LITTLE)), (above, (1, THUMB))):
            for a, b in zip(got, mix(FIELD, COLORS[h][f], 105 / 255)): self.assertAlmostEqual(a, b, delta=2)

    def test_what_kind_of_key_it_is_shows_on_its_edge(self):
        edge = {}
        for kind in ('TAP', 'CHR', 'FLK'):
            img = scene(chart(), played(touch(RES + 96, 4, 4, 0, INDEX, kind=kind))).column(1, 2)
            edge[kind] = {at(img, 1.25, 6, dy=-KEY - 1), at(img, 1.25, 6, dy=KEY + 1), at(img, 1.25, 4, dx=1), at(img, 1.25, 8, dx=-1)}
        self.assertEqual(edge['CHR'], {GOLD}); self.assertEqual(edge['FLK'], {WHITE}); self.assertFalse(edge['TAP'] & {GOLD, WHITE})
        l = Long('HLD', [(RES + 96, 4, 4, True), (2 * RES, 4, 4, True)], ex=True)
        self.assertEqual(at(scene(chart(longs=[l]), played(held(l, (RES + 96, 0, INDEX)))).column(1, 2), 1.25, 6, dy=KEY + 1), GOLD)

    def test_red_corners_where_the_hands_are_crossed_white_ends_where_either_may(self):
        for more, color in (({'crossed': True}, CROSS), ({'both': True}, WHITE)):
            with_, without = (scene(chart(), played(touch(RES + 96, 4, 8, 0, INDEX, **m))).column(1, 2) for m in (more, {}))
            for cell, dx in ((4, 2), (12, -3)): self.assertEqual(at(with_, 1.25, cell, dx, -KEY - 4), color)
            self.assertEqual(count(without, color), 0)

    def test_an_arrow_has_the_colour_of_the_hand_that_lifts(self):
        t = RES + 96
        for lifts, hand in (((), 0), (((t, 0),), 0), (((t, 1),), 1), (((t, 0), (t, 1)), 0)):
            img = scene(chart(), played(touch(t, 4, 4, 0, INDEX, air='AIR'), lifts=lifts)).column(1, 2)
            self.assertEqual(at(img, 1.25, 6, dy=-KEY - 8), HANDS[hand]); self.assertEqual(count(img, HANDS[1 - hand]), 0)
        l = Long('HLD', [(RES, 4, 4, True), (t, 4, 4, True)])   # the AIR of a long note is at its end
        x = held(l, (RES, 0, INDEX), (RES + 48, 1, THUMB)); x.air = 'AIR'
        self.assertEqual(at(scene(chart(longs=[l]), played(x)).column(1, 2), 1.25, 6, dy=-KEY - 8), HANDS[1])
        down = scene(chart(), played(touch(t, 4, 4, 1, INDEX, air='ADW'))).column(1, 2)
        self.assertNotEqual(at(down, 1.25, 6, dy=-KEY - 12), HANDS[1]); self.assertGreater(count(down, HANDS[1]), 20)

    def test_the_way_of_an_air_line(self):
        img = scene(chart(lines=[Line('TAP', [(RES, 2, 4, 5.0, False), (2 * RES, 10, 4, 5.0, True)])]), played()).column(1, 2)
        for m in (1.3, 1.55, 1.8):   # (between the lines of the field)
            for a, b in zip(at(img, m, 4 + 8 * (m - 1)), mix(FIELD, LINE, 150 / 255)): self.assertAlmostEqual(a, b, delta=2)
            self.assertEqual(at(img, m, 2), FIELD)

    def test_the_context_of_a_stretch_is_darker(self):
        perf = played(*(touch(RES + k * 96, 0, 4, 0, INDEX) for k in range(4)))
        img = scene(chart(), perf).column(1, 2, (RES + 96, RES + 192))
        self.assertEqual([at(img, m, 0.5) == COLORS[0][INDEX] for m in (1, 1.25, 1.5, 1.75)], [False, True, True, False])


class Names(unittest.TestCase):
    """Of the fingers on long notes."""
    def test_lie_neither_on_each_other_nor_on_a_key(self):
        r, near = random.Random(3), 2 * play.TAB + 2
        for _ in range(50):
            tracks = [[(r.randrange(20, 300), y - 6 * k) for k in range(r.choice((1, 5, 40)))] for y in (r.randrange(300, 330) for _ in range(5))]
            keys = [(x, y, x + 80, y + 18) for x, y in ((r.randrange(0, 240), r.randrange(100, 330)) for _ in range(4))]
            put = [p for p in play.settle(tracks, keys, 0, 320) if p]
            self.assertGreater(len(put), 0)
            for i, (x, y) in enumerate(put):
                self.assertTrue(play.TAB <= x <= 320 - play.TAB)
                for a, b, c, d in keys: self.assertTrue(x + play.TAB <= a or c <= x - play.TAB or y + play.TAB <= b or d <= y - play.TAB)
                for u, v in put[i + 1:]: self.assertTrue(abs(x - u) >= near or abs(y - v) >= near)

    def test_stay_where_they_are_if_nothing_is_in_the_way(self):
        self.assertEqual(play.settle([[(50, 100), (50, 94)], [(200, 100)]], [], 0, 320), [(50, 100), (200, 100)])
        step = 2 * play.TAB + 2
        self.assertEqual(play.settle([[(50, 100)]] * 4, [], 0, 320), [(50, 100), (50 + step, 100), (50 - step, 100), (50 + 2 * step, 100)])
        self.assertEqual(play.settle([[(50, 100)]], [(0, 0, 320, 320)], 0, 320), [None])

    def test_lie_on_their_long_note_where_no_other_one_is(self):
        one, two = Long('SLD', [(0, 0, 16, True), (2 * RES, 0, 4, True)]), Long('SLD', [(0, 0, 16, True), (2 * RES, 12, 4, True)])
        s = scene(chart(longs=[one, two]), played(held(one, (0, 0, LITTLE)), held(two, (0, 1, LITTLE))))
        X, Y = lambda c: c, lambda t: 10000 - t
        for x, other in ((0, 1), (1, 0)):
            a, b = s.perf.touches[x], s.perf.touches[other]
            place, y = s.track(48, 2 * RES, a, X, Y)[0]
            c, w = b.source.at(10000 - y)
            self.assertFalse(c < place < c + w)
        img = s.column(1, 2)
        for h in (0, 1): self.assertGreater(count(img, COLORS[h][LITTLE]), 100)   # both can be seen


class Beside(unittest.TestCase):
    def place(self, notes, most=3): return play.beside(notes, lambda t: 14 * len(t), 1, 3, PX, most)

    def test_names_neither_cover_each_other_nor_leave_the_column(self):
        r = random.Random(1)
        for _ in range(50):
            notes = [(a, a + r.choice((0, 12, 96, 400, 900)), 'x' * r.randrange(1, 6)) for a in (r.randrange(0, 4 * RES) for _ in range(12))]
            put = self.place(notes)
            self.assertLessEqual({p[0] for p in put}, {0, 1, 2})
            for lane, top, foot, y, n in put:
                self.assertTrue(0 <= top <= foot <= 2 * PX and 0 <= y and y + 14 * len(n[2]) <= 2 * PX)
            for i, (lane, top, foot, y, n) in enumerate(put):
                for l2, t2, f2, y2, n2 in put[i + 1:]:
                    if lane == l2: self.assertTrue(max(foot, y + 14 * len(n[2])) < min(t2, y2) or max(f2, y2 + 14 * len(n2[2])) < min(top, y))

    def test_the_most_telling_three_stay(self):
        notes = [(RES, 2 * RES, t) for t in 'abcd']
        self.assertEqual({p[4][2] for p in self.place(notes)}, set('abc'))
        self.assertEqual({p[4][2] for p in self.place(notes, None)}, set('abcd'))   # what somebody wrote is all kept

    def test_what_is_elsewhere_is_not_named(self): self.assertEqual(self.place([(0, RES, 'a'), (3 * RES, 4 * RES, 'b')]), [])

    def test_only_passages_worth_it_are_named(self):
        c = chart(taps(S16, *(3, 9) * 16))
        perf = perform(c)
        notes = play.named(c, perf)
        self.assertIn(patterns.KINDS['Trill'], {n[2] for n in notes})
        self.assertIn('Trill', {n[2] for n in play.named(c, perf, False)})
        for a, b, _, *hand in notes: self.assertTrue(RES <= a <= b <= 3 * RES and all(h in (0, 1) for h in hand))

    def test_patterns_says_which_are_worth_a_word(self):
        c = chart(taps(S16, *(3, 9) * 16))
        with mock.patch.object(patterns, 'worth_naming', lambda passages: [p for p in passages if p.kind == 'Trill']):
            self.assertEqual({p[2] for p in play.techniques(c, perform(c))}, {'Trill'})

    def test_a_change_of_scroll_speed_is_no_technique(self):
        found = [patterns.Passage(k, RES, 2 * RES, (0, 1), 20, 3.0) for k in ('Gimmick', 'Trill')]
        with mock.patch.object(patterns, 'find', lambda *_: found): self.assertEqual([p[2] for p in play.techniques(chart(), None)], ['Trill'])


class Pictures(unittest.TestCase):
    def test_a_line_is_at_most_so_many_columns(self):
        c = chart(taps(96, *(0, 8) * 20))
        perf = perform(c)
        one, two = play.draw(c, perf, 0, 8, notes=(), across=4, px=PX), play.draw(c, perf, 0, 8, notes=(), px=PX)
        self.assertLess(two.width, one.width); self.assertGreater(two.height, one.height + PX)
        self.assertEqual(play.draw(c, perf, 0, 9, notes=()).width, one.width)   # more than 8 measures: for a larger screen
        self.assertEqual(play.draw(c, perf, 0, 80, notes=()).size, play.draw(c, perf, 0, 11, notes=()).size)   # (there is no more than that)

    def test_the_bars_beside_a_column_are_longer_where_it_is_harder(self):
        def bar(c):
            img = play.draw(c, perform(c), 1, 3, notes=(), px=PX)
            y = img.height - 6 - 8 - play.BELOW - PX
            return sum(img.getpixel((x, y)) == mix(play.BACK, HANDS[0], 0.3) for x in range(play.GUTTER + play.STRIP))
        self.assertGreater(bar(chart(taps(S16, *(0, 4) * 16))), bar(chart(taps(96, *(0, 4) * 4))) + 2)

    def test_the_scale_is_the_same_for_every_chart(self):
        self.assertEqual([play.share(x) for x in (9, 10, 13.5, 17, 19)], [0, 0, 0.5, 1, 1])

    def test_a_curve_beyond_the_scale_is_said_to_be_cut(self):
        c = chart(taps(96, *(0, 8) * 20)); perf = perform(c)
        def red(v):
            with mock.patch.object(play.strain, 'curve', lambda *_: [(s / 2, {'level': v, 'left': 12, 'right': 12}) for s in range(20)]): return count(play.overview(c, perf), CROSS)
        self.assertEqual(red(play.TOP - 0.1), 0); self.assertGreater(red(play.TOP + 0.1), 20)

    def test_the_highest_point_is_marked_if_no_place_has_it(self):
        c = chart(taps(96, *(0, 8) * 20)); perf = perform(c)
        def dot(at):
            curve = [(s / 2, {'level': 16 if s == at else 12, 'left': 12, 'right': 12}) for s in range(24)]
            with mock.patch.object(play.strain, 'curve', lambda *_: curve), mock.patch.object(play.strain, 'places', lambda *_: [(RES, 3 * RES, 13)]): img = play.overview(c, perf)
            return img.crop((60, 190, 1080, 440))
        self.assertGreater(count(dot(18), play.INK), count(dot(6), play.INK) + 60)   # at 9 s, and at 3 s, inside the place from 2 to 6

    def test_places_go_by_order_and_without_false_decimals(self):
        c = chart(taps(96, *(0, 8) * 20)); perf = perform(c)
        places = [(RES, 2 * RES, 17.31), (3 * RES, 4 * RES, 16.2), (5 * RES, 6 * RES, 14.33)]
        with mock.patch.object(play.strain, 'places', lambda *_: places), mock.patch.object(play, 'sheet') as sheet: play.hardest(c, perf, 3)
        said = [p[2] for p in sheet.call_args[0][2]]
        if play.font(play.SMALL)[1]: self.assertEqual(said, ['最难 1：1～3 小节，强度 16+', '最难 2：3～5 小节，强度 16', '最难 3：5～7 小节，强度 14.3'])
        else: self.assertEqual([t.split()[-1] for t in said], ['16+', '16', '14.3'])

    def test_a_second_is_as_high_at_any_tempo(self):
        heights = []
        for bpm in (100, 200):
            c = chart(taps(96, *(0, 8) * 20)); c.bpms = [(0, float(bpm))]
            heights.append(play.draw(c, perform(c), 0, bpm // 50, notes=(), rows=bpm // 50).height)
            self.assertEqual(play.pace(c, 0, 4), round(play.PACE * 240 / bpm))
        self.assertEqual(heights[0], heights[1])

    def test_two_columns_are_as_wide_as_a_phone(self):
        c = chart(taps(96, *(0, 8) * 20))
        names = [(0, 9 * RES, t) for t in 'abc']   # as many as there ever are side by side
        self.assertTrue(1000 < play.hardest(c, perform(c), notes=names).width <= 1080); self.assertEqual(play.MOST, len(names))

    def test_the_hardest_stretches_each_with_a_measure_around(self):
        c = chart(taps(S16, *(0, 4, 8, 12) * 16, start=4 * RES) + taps(96, *(0, 8) * 30, start=12 * RES))
        with mock.patch.object(play, 'sheet') as sheet: play.hardest(c, perform(c), 2)
        first, second = sheet.call_args[0][2]
        a, b = first[3]
        self.assertTrue(4 * RES <= a < b <= 8 * RES)
        self.assertEqual(first[:2], (a // RES - 1, b // RES + 2))
        self.assertGreater(second[0], first[0])

    def test_numbers_stand_apart(self):
        self.assertEqual(play.spread([10, 50, 90], 30, 0, 100), [10 + 5, 50, 85])
        out = play.spread([50, 51, 99], 30, 0, 100)
        self.assertTrue(all(b - a >= 30 for a, b in zip(out, out[1:])) and 15 <= out[0] and out[-1] <= 85)
        self.assertEqual(play.spread([200, 210, 220, 400], 30, 0, 500), [180, 210, 240, 400])   # to both sides alike

    def test_any_chart_can_be_drawn_with_and_without_chinese(self):
        plain = lambda size, path=None: (play.ImageFont.load_default(size), False)
        for c in [chart(), chart(taps(96, 4))] + [some(k) for k in range(2)]:
            perf = perform(c)
            for fonts in (play.font, plain):
                with mock.patch.object(play, 'font', fonts):
                    for img in (play.draw(c, perf, title='x'), play.hardest(c, perf, 2), play.overview(c, perf, 'x')): self.assertGreater(min(img.size), 300)
                    self.assertLessEqual(play.overview(c, perf).width, 1600)

    def test_a_long_title_is_cut(self):
        face = play.font(20)[0]
        self.assertEqual(play.fit('short', face, 300), 'short')
        cut = play.fit('a long title ' * 20, face, 300)
        self.assertTrue(cut.endswith('…') and 200 < face.getlength(cut) <= 300)

    def test_a_font_without_chinese_is_told(self):
        self.assertFalse(play.font(12, '/nowhere.ttf')[1])

    def test_command_line(self):
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
            save_c2s(chart(taps(S16, *(0, 4, 8, 12) * 16)), f'{tmp}/a.c2s')
            for more in ([], ['--overview'], ['--hardest'], ['--hardest', '2', '--rows', '3'], ['--from', '1', '--to', '3', '--rows', '1', '--across', '2'], ['--px', '64', '--cell', '4']):
                with mock.patch.object(sys, 'argv', ['play.py', f'{tmp}/a.png', f'{tmp}/a.c2s', '--title', 'made up', *more]): play.main()
                with play.Image.open(f'{tmp}/a.png') as img: self.assertGreater(img.width, 300)
                Path(f'{tmp}/a.png').unlink()

    def test_senseless_options_get_a_word_and_no_picture(self):
        with tempfile.TemporaryDirectory() as tmp:
            save_c2s(chart(taps(S16, *(0, 4, 8, 12) * 16)), f'{tmp}/a.c2s'); Path(f'{tmp}/none.c2s').write_text(''); Path(f'{tmp}/text.c2s').write_text('# not a chart\n')
            save_c2s(chart(), f'{tmp}/bare.c2s')
            def run(name, *more):
                argv = ['play.py', f'{tmp}/a.png', f'{tmp}/{name}.c2s', *more]
                with mock.patch.object(sys, 'argv', argv), contextlib.redirect_stderr(io.StringIO()) as said, self.assertRaises(SystemExit) as stop: play.main()
                self.assertFalse(Path(f'{tmp}/a.png').exists())
                return stop.exception.code, said.getvalue()
            for more in ('--px 0', '--px x', '--rows -1', '--rows 0', '--across 0', '--cell 1', '--cell nan', '--to 0', '--from -1', '--from 3 --to 2', '--from 90',
                         '--hardest 0', '--hardest 2 --overview', '--overview --from 2', '--hardest --to 3', '--overview --px 300'):
                code, said = run('a', *more.split())
                self.assertEqual(code, 2, more); self.assertIn(more.split()[0], said)
            for name in ('none', 'text', 'bare'): self.assertIn('不是谱面', run(name)[0])


if __name__ == '__main__':
    unittest.main()
