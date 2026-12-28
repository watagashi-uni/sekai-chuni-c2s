"""tools/rate.py with the committed rating.json, on charts made up here: 150 BPM, so a measure is 1.6 s and 1/16 is 0.1 s."""
import contextlib
import hashlib
import io
import json
import math
import pickle
import random
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / 'tools')]
import rate   # noqa: E402
import strain   # noqa: E402
from c2s import RES, Chart, Line, Long, Note, save_c2s   # noqa: E402
from fingers import perform   # noqa: E402
from patterns import HINTS, KINDS   # noqa: E402
from scores import AXES, GROUPS   # noqa: E402
try: import train_rating   # noqa: E402
except ImportError: train_rating = None   # (it needs numpy, the tools for a chart do not)

MODEL = rate.table()
S16 = RES // 16


def chart(notes=(), longs=(), bpm=150.0):
    c = Chart(bpms=[(0, bpm)], mets=[(0, 4, 4)])
    c.notes, c.longs = list(notes), list(longs)
    return c.sort()


def song(bpm=150.0, measures=40, seed=1, mirror=False):
    """1/16 all through, the hands mostly in turn, a chord each beat, a long note now and then: something like a song."""
    r = random.Random(seed)
    notes, longs = [], []
    for k in range(measures * 16):
        t, side = RES + k * S16, k % 2
        cell = r.randrange(5) + 8 * side
        if k % 64 == 0: longs.append(Long('HLD', [(t, cell, 3, True), (t + 4 * S16, cell, 3, True)])); continue
        if k % 64 in (2, 4): continue   # (the hand that holds)
        notes.append(Note('CHR' if k % 16 == 0 else 'TAP', t, cell, 3))
        if k % 4 == 0 and k % 64 > 4: notes.append(Note('TAP', t, r.randrange(5) + 8 * (1 - side), 3))
    if mirror:
        for n in notes: n.cell = 16 - n.cell - n.width
        for l in longs: l.points = [(t, 16 - c - w, w, s) for t, c, w, s in l.points]
    return chart(notes, longs, bpm)


def rated(c): return rate.rate(c, perform(c))
def pairs(first, last, step): return [Note('TAP', k * step, (1, 10)[k % 2], 4) for k in range(first * RES // step, last * RES // step)]


def command(*args):
    """(what rate.py prints, what it complains of, its exit code)"""
    out, bad, code = io.StringIO(), io.StringIO(), 0
    with mock.patch.object(sys, 'argv', ['rate.py', *map(str, args)]), contextlib.redirect_stdout(out), contextlib.redirect_stderr(bad):
        try: rate.main()
        except SystemExit as e: code = e.code
    return out.getvalue(), bad.getvalue(), int(code) if isinstance(code, (bool, int)) else code


class SameAsTraining(unittest.TestCase):
    def test_the_number_the_training_side_got(self):
        for x, want in zip(MODEL['check']['numbers'], MODEL['check']['constant'], strict=True):
            numbers = dict(zip(MODEL['constant']['columns'], x, strict=True))
            self.assertAlmostEqual(rate.constant(rate.scaled(numbers, MODEL['constant']), MODEL['constant']), want, delta=1e-6)

    def test_by_hand(self):
        m = {'columns': ['a', 'level'], 'add': [1.0, 0.5], 'mean': [0.0, 0.0], 'sd': [1.0, 2.0], 'width': 0.1, 'base': 13.0, 'one': 1.0,
            'line': [2.0, 0.0], 'square': [[0.5, 0.25], [1.0]], 'levels': [0.0, 0.3]}
        z = rate.scaled({'a': math.e - 1, 'level': math.exp(4) - 0.5}, m)
        self.assertAlmostEqual(z[0], 1); self.assertAlmostEqual(z[1], 2)
        self.assertAlmostEqual(rate.constant(z, m), 13 + math.exp(-0.5) * (1 + 2 + 0.5 + 0.25 * 2 + 4) + 0.6)
        self.assertEqual(rate.scaled({'a': 1e9, 'level': -5}, m)[0], rate.LIMIT)

    def test_the_code_counts_as_it_did_when_this_was_trained(self):
        """If not: the constants and marks are silently wrong until tools/train_rating.py has run again."""
        now = rate.changed(MODEL)
        self.assertEqual(now, [], f'{len(now)} numbers of rate.made_up() are not those rating.json was trained on: train again, tools/train_rating.py')

    def test_the_made_up_chart_has_something_of_everything(self):
        c = rate.made_up()
        for f, numbers in rate.counted().items(): self.assertEqual([k for k, v in numbers.items() if not v], [], f)
        ticks = sorted({n.tick for n in c.notes})
        self.assertGreater(max(c.seconds(b) - c.seconds(a) for a, b in zip(ticks, ticks[1:])), 0.6)
        self.assertTrue(any(x.crossed for x in perform(c).touches) and c.longs and c.lines and c.crushes and len(c.bpms) > 1)

    def test_what_changed_is_named(self):
        m = {'made up': rate.counted()}
        m['made up']['features']['trill peak'] *= 1.01; m['made up']['dimensions']['Jacks'] += 1
        del m['made up']['features']['tempo']
        got = rate.changed(m)
        self.assertEqual([x.split(':')[0] for x in got], ['features() trill peak (单手交互)', 'features() tempo (BPM)', 'dimensions() Jacks (叠)'])

    def test_other_columns_than_it_was_trained_on_are_refused(self):
        numbers = dict.fromkeys(MODEL['constant']['columns'], 1.0)
        with self.assertRaisesRegex(rate.Stale, '重新训练'): rate.scaled({**numbers, 'one more': 1.0}, MODEL['constant'])
        del numbers['crush']
        with self.assertRaises(rate.Stale): rate.scaled(numbers, MODEL['constant'])


class Today(unittest.TestCase):
    """The game put nearly all its charts from 14.5 up on a new scale and left the others: a new chart stands higher there than an old one like it."""

    def test_more_below_and_nothing_from_15_on(self):
        of = lambda c: rate.today(c, MODEL['today']) - c
        self.assertTrue(all(0 < of(c) < 0.5 for c in (12, 12.5, 13, 13.5, 14)), MODEL['today'])
        self.assertGreater(of(13), of(14)); self.assertGreater(of(14), of(14.7))
        self.assertEqual([of(c) for c in (15, 15.6, 17)], [0, 0, 0])

    def test_what_is_harder_stays_harder(self):
        got = [rate.today(c / 20, MODEL['today']) for c in range(9 * 20, 17 * 20)]
        self.assertGreater(min(b - a for a, b in zip(got, got[1:])), 0.02)

    def test_a_chart_gets_it_and_is_compared_without_it(self):
        r = rated(song(100, measures=20))
        self.assertAlmostEqual(r['constant'], rate.today(r['among all'], MODEL['today']))
        self.assertGreater(r['constant'], r['among all'])
        self.assertAlmostEqual(sum(r['interval']['80']) / 2, r['constant'])
        self.assertEqual(r['scores'], rate.scores.score(rate.dimensions(*(lambda c: (c, perform(c)))(song(100, measures=20))), r['among all'], MODEL['scores']))


class Constant(unittest.TestCase):
    def test_faster_is_harder_and_goes_on(self):
        got = [rated(song(bpm))['constant'] for bpm in (100, 125, 150, 175, 200)]
        self.assertGreater(min(b - a for a, b in zip(got, got[1:])), 0.1, got)
        self.assertTrue(12 < got[0] < 14.3 and 15.5 < got[-1] < 17, got)

    def test_no_tempo_is_a_cliff(self):
        for cells in ((6,), (2, 2, 10, 10)):   # jacks; from 222 BPM on their notes are closer than 4 frames, and one press takes two
            notes = [Note('TAP', RES + k * S16, cells[k % len(cells)], 4) for k in range(400)]
            got = [rated(chart(notes, bpm=bpm))['constant'] for bpm in (200, 215, 230, 245, 300)]
            self.assertGreater(min(b - a for a, b in zip(got, got[1:])), -0.1, got)   # (the polynomial waves by this much; it once fell by 1.5 to 2.4)

    def test_left_and_right_are_alike(self):
        self.assertAlmostEqual(rated(song())['constant'], rated(song(mirror=True))['constant'], delta=0.15)

    def test_what_is_no_chart_gets_a_number_and_a_warning(self):
        wall = [Note('TAP', RES + k * 12, c, 1) for k in range(40) for c in range(16)]
        for c in (chart(), chart([Note('TAP', RES, 4, 4)]), chart(wall, bpm=300.0), chart([Note('FLK', RES + k, k % 16, 1) for k in range(400)])):
            r = rated(c)
            self.assertTrue(math.isfinite(r['constant']) and 5 < r['constant'] < 20, r['constant'])
            self.assertIn('不像', ''.join(r['warnings']))


class VeryLong(unittest.TestCase):
    """A chart longer than official ones: what its hardest part alone would be."""

    def test_what_lies_over_the_edges_is_cut(self):
        a, b = 4 * RES, 6 * RES
        c = chart(pairs(3, 7, 48), [Long('HLD', [(a - 96, 5, 2, True), (a + 96, 5, 2, True)], air='AIR'), Long('SLD', [(b - 192, 4, 4, True), (b + 192, 8, 2, True)], air='AIR'),
            Long('HLD', [(RES, 0, 2, True), (a, 0, 2, True)]), Long('HLD', [(b, 0, 2, True), (b + 96, 0, 2, True)])])
        c.bpms = [(0, 150.0), (5 * RES, 200.0), (9 * RES, 90.0)]
        c.lines = [Line('TAP', [(a - 96, 0, 4, 5.0, False), (a, 4, 4, 5.0, True), (a + 96, 8, 4, 5.0, True)])]
        perf = perform(c)
        for x in perf.touches:   # the first long note goes from hand to hand on both sides of the edge
            if x.source is c.longs[1]: x.held = [(a - 96, 0, (2,)), (a - 48, 1, (3,)), (a + 48, 0, (4,))]
        d, cut = rate.cut(c, perf, a, b)
        self.assertEqual(d.bpms, [(a, 150.0), (5 * RES, 200.0)])
        self.assertAlmostEqual(d.seconds(b) - d.seconds(a), c.seconds(b) - c.seconds(a))
        self.assertEqual([(l.points, l.air) for l in d.longs], [([(a, 5, 2, True), (a + 96, 5, 2, True)], 'AIR'), ([(b - 192, 4, 4, True), (b, 6, 3, True)], '')])
        self.assertEqual(d.lines[0].points, [(a, 4, 4, 5.0, True), (a + 96, 8, 4, 5.0, True)])
        self.assertEqual({n.tick for n in d.notes}, set(range(a, b, 48)))
        x, y = (x for x in cut.touches if x.held)
        self.assertEqual((x.tick, x.end, x.cell, x.hand, x.fingers, x.held, x.air), (a, a + 96, 5, 1, (3,), [(a, 1, (3,)), (a + 48, 0, (4,))], 'AIR'))
        self.assertEqual((y.tick, y.end, y.cell, y.air, y.source), (b - 192, b, 4, '', d.longs[1]))
        self.assertTrue(all(a <= t < b for t, _ in cut.lifts) and all(a <= x.tick < b for x in cut.touches))

    def test_a_part_counts_as_if_it_were_all(self):
        slow, quick, held = pairs(1, 9, 96), pairs(12, 20, 24), [Long('HLD', [(20 * RES, 2, 3, True), (21 * RES, 2, 3, True)])]
        whole, alone = chart(slow + quick, held), chart(quick, held, bpm=163.0)   # (no gap on a boundary of what is counted)
        whole.bpms = [(0, 120.0), (11 * RES, 163.0)]
        got, want = strain.features(*rate.cut(whole, perform(whole), 12 * RES, 21 * RES)), strain.features(alone, perform(alone))
        for k in want: self.assertAlmostEqual(got[k], want[k], places=6, msg=k)
        perf = perform(whole)
        got, want = strain.features(*rate.cut(whole, perf, 0, 21 * RES)), strain.features(whole, perf)
        for k in want: self.assertAlmostEqual(got[k], want[k], places=6, msg=k)

    def test_a_long_easy_half_is_told(self):
        c = song(measures=100)
        c.bpms = [(0, 60.0), (28 * RES, 170.0)]   # 112 s, and 103 s at nearly three times the speed
        r = rated(c)
        self.assertGreater(r['alone']['constant'], r['constant'] + 0.2)
        self.assertTrue(17 <= r['alone']['from'] < 28 and 99 < r['alone']['to'] <= 101, r['alone'])
        self.assertIn('比官方谱都长', ''.join(r['warnings']))
        self.assertRegex(rate.told(r, MODEL)[1], r'^最难的 140 秒单独算：\d\d')
        self.assertIsNone(rated(chart(pairs(1, 20, 48)))['alone'])


class Interval(unittest.TestCase):
    def test_wider_where_charts_are_easy_or_unlike_the_others(self):
        of = lambda c, far: rate.interval(c, far, MODEL['spread'])
        for c in (12.5, 13.5, 14.5, 15.3):
            self.assertLess(of(c, 0.9)['50'], of(c, 0.9)['80'])
            self.assertLess(of(c, 0.9)['80'], of(c, 1.6)['80'])
        self.assertGreater(of(12.5, 0.9)['80'], 1.8 * of(14.8, 0.9)['80'])
        self.assertEqual(of(14, 2.5), of(14, 99))
        self.assertTrue(0.1 < of(15.3, 0.9)['80'] < 0.4 < of(12.5, 0.9)['80'] < 1)

    def test_an_ordinary_chart_is_near(self):
        z = [a for a, _, _ in MODEL['usual']['line']]   # what is ordinary at 13.5
        far, away = rate.unlike(z, 13.5, MODEL['usual'])
        self.assertAlmostEqual(far, 0); self.assertEqual(rate.warnings(13.5, far, away, MODEL['usual']), [])
        z[MODEL['usual']['columns'].index('FLK')] += 9 * MODEL['usual']['sd'][MODEL['usual']['columns'].index('FLK')]
        far, away = rate.unlike(z, 13.5, MODEL['usual'])
        self.assertEqual(away[0][1], 'FLK')
        self.assertIn('FLK 的比例偏多', rate.warnings(13.5, far, away, MODEL['usual'])[0])

    def test_what_is_ordinary_bends_with_the_level(self):
        usual = {'columns': ['a'], 'line': [[1.0, 0.5, 0.25]], 'sd': [0.5]}
        self.assertAlmostEqual(rate.unlike([1 + 0.5 * 2 + 0.25 * 4], 15.5, usual)[0], 0)
        self.assertAlmostEqual(rate.unlike([1 + 0.5 * 2], 15.5, usual)[0], 2)


class Words(unittest.TestCase):
    def said(self, c, seconds=120.0): return ''.join(rate.warnings(c, 0.9, [(0.0, 'FLK')], MODEL['usual'], seconds))

    def test_warnings_by_level(self):
        self.assertIn('低于 12.5', self.said(12.4)); self.assertEqual(self.said(13.0), ''); self.assertEqual(self.said(15.3), '')
        self.assertIn('高于 15.4', self.said(15.5)); self.assertIn('不给小数', self.said(15.8)); self.assertNotIn('高于 15.4', self.said(16.2))
        self.assertEqual(self.said(15.44) + self.said(12.46), '')   # printed as 15.4 and 12.5
        self.assertIn('200 秒', self.said(14.0, 200.0)); self.assertEqual(self.said(14.0, 170.0), '')

    def test_first_line(self):
        r = {**rated(song(measures=8)), 'constant': 14.52, 'interval': {'80': [14.12, 14.92], '50': [14.32, 14.72]}}
        self.assertEqual(rate.told(r, MODEL)[0], '定数 14.5（八成把握 14.1～14.9，五成把握 14.3～14.7）')
        r = {**r, 'constant': 16.23, 'interval': {'80': [16.03, 16.43], '50': [16.13, 16.33]}}
        self.assertEqual(rate.told(r, MODEL)[0], '定数 16')

    def test_a_question_mark_on_what_is_told_poorly(self):
        lines = rate.told(rated(song(measures=8)), MODEL)
        poor = {k for k, v in MODEL['scores']['kinds'].items() if v['reliable'] < rate.UNSURE}
        self.assertTrue(0 < len(poor) < 8)
        for k in MODEL['scores']['kinds']:
            [line] = [x for x in lines if f' {KINDS[k]} ' in x or f' {KINDS[k]}? ' in x]
            self.assertEqual('?' in line, k in poor, k)

    def test_every_column_has_a_name(self):
        for k in MODEL['constant']['columns']: self.assertRegex(rate.named(k), '[一-鿿]|FLK|BPM', k)

    def test_hardest_places_say_what_they_ask_for(self):
        slow = [Note('TAP', RES + k * RES // 4, (0, 12)[k % 2], 4) for k in range(64)]
        fast = [Note('TAP', 20 * RES + k * S16, (2, 10)[k % 2], 3) for k in range(128)]
        r = rated(chart(slow + fast))
        self.assertTrue(20 <= r['hardest'][0]['from'] < r['hardest'][0]['to'] <= 28)
        self.assertIn('Trill', r['hardest'][0]['kinds'])

    def test_a_scroll_makes_no_place_hard(self):
        c = chart([Note('TAP', RES + k * S16, (2, 10)[k % 2], 3) for k in range(64)])
        c.sfl = [(RES + k * RES, RES // 2, 0.0) for k in range(4)]
        self.assertIn('Gimmick', {p.kind for p in rate.find(c, perform(c))})
        r = rated(c)
        self.assertNotIn('Gimmick', [k for x in r['hardest'] for k in x['kinds']] + [x['kind'] for x in r['passages']])

    def test_slow_parts_are_told(self):
        c = chart([Note('TAP', RES + k * S16, (2, 10, 0, 12, 4, 8)[k % 6], 3) for k in range(128)])
        self.assertIn('慢速：没有要打的慢速段', rate.told(rated(c), MODEL))
        c.sfl = [(RES, 8 * RES, 0.5)]
        r = rated(c); [i] = [i for i, x in enumerate(rate.told(r, MODEL)) if x.startswith('慢速：')]
        self.assertRegex(rate.told(r, MODEL)[i], r'慢速：[1-9]\d?（'); self.assertRegex(rate.told(r, MODEL)[i + 1], r'  1.06～8.94 小节，0.5 倍，慢 \d+ 秒，127 键')
        self.assertEqual(json.loads(json.dumps(r['slow'])), r['slow'])

    def test_the_command(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder, 'made_up.c2s')
            save_c2s(song(measures=20), path)
            text, bad, code = command(path, path)
            for word in ('made_up.c2s', '定数', '八成把握', '标签', '最难的几处', *GROUPS): self.assertIn(word, text)
            self.assertEqual((bad, code, text.count('强度：')), ('', 0, 1))   # what the words mean: once, at the end
            text, bad, code = command('--json', path)
            got = json.loads(text)
            self.assertEqual((got['chart'], bad, code), ('made_up.c2s', '', 0))
            self.assertEqual(set(got['scores']), {k for k in KINDS if k not in HINTS}); self.assertEqual(set(got['axes']), set(AXES))
            self.assertTrue(got['interval']['80'][0] < got['interval']['50'][0] < got['constant'] < got['interval']['50'][1] < got['interval']['80'][1])

    def test_a_file_that_is_no_chart(self):
        with tempfile.TemporaryDirectory() as folder:
            good, empty, words, silent, broken = (Path(folder, n) for n in ('good.c2s', 'empty.c2s', 'words.md', 'silent.c2s', 'broken.c2s'))
            save_c2s(song(measures=4), good); save_c2s(chart([Note('AIR', RES, 4, 4, air='AIR')]), silent)
            empty.write_text(''); words.write_text('# 说明\n\nBPM\n'); broken.write_text('BPM\t0\t0\t150.0\nTAP\t1\t0\tx\t4\n')
            text, bad, code = command(empty, words, silent, broken, good)
            self.assertEqual((bad.count('不是谱面，或者没有键'), code), (4, 1))
            self.assertIn('good.c2s', text); self.assertEqual(text.count('标签：'), 1)
            self.assertEqual(command(Path(folder, 'none.c2s'))[1:], (f"{Path(folder, 'none.c2s')}：打不开\n", 1))
            self.assertEqual(command(empty)[0], '')

    def test_the_command_says_when_to_train_again(self):
        with tempfile.TemporaryDirectory() as folder, mock.patch.object(rate, 'features', lambda chart, perf: {'one': 1.0}):
            save_c2s(song(measures=4), Path(folder, 'x.c2s'))
            self.assertIn('重新训练', command(Path(folder, 'x.c2s'))[2])


class NoChartInIt(unittest.TestCase):
    """rating.json: only names of columns and techniques, and lists as long as there are columns, not charts."""
    ROWS = {'constant', 'today', 'check', 'made up', 'usual', 'spread', 'scores'}

    def test_small_and_only_what_is_meant(self):
        self.assertLess(rate.MODEL.stat().st_size, 600 * 1024)
        self.assertEqual(set(MODEL), self.ROWS)
        self.assertEqual(set(MODEL['check']), {'numbers', 'constant'})
        self.assertEqual(set(MODEL['scores']), {'levels', 'kinds', 'axes'})

    def test_no_words_but_the_names(self):
        known = {*MODEL['constant']['columns'], 'at', *KINDS, *AXES, *self.ROWS, 'at 0', *('columns add mean sd width base one line square levels numbers constant far error '
            'most least slope times 80 50 kinds axes reliable whole fall falls score relative features dimensions').split()}
        found = set()

        def walk(x):
            if isinstance(x, dict):
                for k, v in x.items(): found.add(k); walk(v)
            elif isinstance(x, list):
                for v in x: walk(v)
            elif isinstance(x, str): found.add(x)
        walk(MODEL)
        self.assertEqual(found - known, set())

    def test_no_list_as_long_as_there_are_charts(self):
        n = len(MODEL['constant']['columns'])
        self.assertEqual([len(r) for r in MODEL['constant']['square']], list(range(n, 0, -1)))

        def longest(x): return max([len(x) if isinstance(x, list) else 0] + [longest(v) for v in (x.values() if isinstance(x, dict) else x)]) if isinstance(x, (dict, list)) else 0
        self.assertEqual(longest(MODEL), n)


@unittest.skipUnless(train_rating, 'needs numpy')
class Training(unittest.TestCase):
    """train_rating.py on numbers made up here: 240 charts of 80 songs, 12 songs set aside."""

    def setUp(self):
        import numpy as np
        r = np.random.RandomState(1)
        kinds = [k for k in KINDS if k not in HINTS]
        y = np.round(12 + 3.5 * r.rand(240), 1)
        x = np.exp(np.c_[y / 4, y / 6, r.randn(240)] + 0.05 * r.randn(240, 3))
        raw = np.exp(3.5 + r.randn(240, len(kinds)))
        song = np.array([f'song {k // 3}' for k in range(240)])
        self.opened, self.shut = [], range(204, 240)

        def charts(split, locked=False):
            self.opened.append(locked)
            if locked and self.fails == 'reading': raise OSError('a locked chart')
            at = [k for k in range(240) if (k in self.shut and bool(split['locked'])) == locked]
            return train_rating.Charts([f'{k}_3' for k in at], y[at], song[at], x[at], raw[at], {'columns': ['level', 'level 50', 'trill'], 'kinds': kinds, 'rows': [{}] * len(at)})
        folder = tempfile.TemporaryDirectory(); self.addCleanup(folder.cleanup)
        self.folder, self.fails, self.wrote = Path(folder.name), '', 0
        self.split, self.out, self.kept = (Path(folder.name, n) for n in ('split.json', 'rating.json', 'split_final.json'))
        self.split.write_text(json.dumps({'locked': ['204_3'], 'group': {}}))
        write = train_rating.write

        def once(c, path):
            self.wrote += 1
            if self.fails == 'the last training' and len(c.y) == 240: raise MemoryError
            return write(c, path)
        for name, value in (('charts', charts), ('write', once), ('SHUFFLES', 1), ('FOLDS', 4), ('JOBS', 1)):
            p = mock.patch.object(train_rating, name, value); p.start(); self.addCleanup(p.stop)
        p = mock.patch.object(rate, 'counted', dict); p.start(); self.addCleanup(p.stop)

    def run_it(self, *flags, out=None):
        said = io.StringIO()
        with mock.patch.object(sys, 'argv', ['train_rating.py', *flags, '--jobs', '1', '--split', str(self.split), '--out', str(out or self.out)]), contextlib.redirect_stdout(said):
            try: train_rating.main()
            except (Exception, SystemExit) as e: return said.getvalue(), e
        return said.getvalue(), None

    def charts_in(self, text): return int(text.split('trained on ')[-1].split()[0])

    def test_an_expert_chart_counts_as_one_and_a_chart_of_no_kind_as_master(self):
        import numpy as np
        r = np.random.RandomState(2)
        level = 12 + 3 * r.rand(300)
        kinds = train_rating.kinds_of([{'diff': (3, 3, 2, 4)[k % 4]} for k in range(300)])
        x, y = np.exp(np.c_[level / 4, level / 6, r.randn(300)]), level - 0.5 * kinds[:, 0] + 0.2 * kinds[:, 1]
        m, own = train_rating.train(x, y, ['level', 'level 50', 'trill'], kinds=kinds)
        self.assertLess(abs(train_rating.predict(m, x) - level).mean(), 0.05)
        self.assertLess(abs(train_rating.predict(m, x, kinds, own) - y).mean(), 0.05)
        self.assertLess(abs((train_rating.predict(m, x) - level).mean()), 0.02)
        self.assertLess((train_rating.predict(train_rating.train(x, y, ['level', 'level 50', 'trill']), x) - level).mean(), -0.05)   # not told, it is taken in between

    def test_todays_scale_is_that_of_the_newest_version(self):
        import numpy as np
        r = np.random.RandomState(3)
        guess, release = 12 + 3.5 * r.rand(2000), r.randint(0, 22, 2000)
        kinds = train_rating.kinds_of([{'diff': 4 if k % 9 == 0 else 3} for k in range(2000)])
        y = guess + 0.2 * r.randn(2000) + 0.4 * (release > 19) * (guess < 14) + 5 * kinds[:, 1]   # (what ULTIMA charts do is not looked at)
        table = train_rating.today(guess, y, release, kinds)
        got = [rate.today(c, table) - c for c in (12.5, 13, 14.7, 15, 16)]
        self.assertTrue(0.25 < got[0] < 0.45 and 0.25 < got[1] < 0.45 and abs(got[2]) < 0.1 and got[3:] == [0, 0], got)
        self.assertLess(max(map(abs, train_rating.today(guess, guess, release, kinds)['add'])), 1e-9)
        self.assertEqual(set(train_rating.today(guess, y, train_rating.releases([{}] * 2000), kinds)['add']), {0})   # versions not known

    def test_ahead_adds_todays_scale_once(self):
        import numpy as np
        r = np.random.RandomState(4)
        level = 12 + 3 * r.rand(400)
        release = np.repeat(np.arange(4), 100)
        x, y = np.exp(np.c_[level / 4, level / 6, r.randn(400)]), level + 0.3 * (release > 1) * (level < 14)
        c = train_rating.Charts([str(k) for k in range(400)], y, np.arange(400).astype(str), x, x,
            {'columns': ['level', 'level 50', 'trill'], 'rows': [{'diff': 3, 'release': int(k)} for k in release]})
        said = io.StringIO()
        with mock.patch.object(train_rating, 'cross', lambda b: (np.array([b.x[:, 0]]) * 0 + 4 * np.log(b.x[:, 0]), None, None)), contextlib.redirect_stdout(said): train_rating.ahead(c, 1)
        plain, moved = (float(k) for k in re.findall(r'off by ([0-9.]+)', said.getvalue()))
        self.assertLess(moved, plain)

    def test_the_songs_set_aside_are_not_opened_without_final(self):
        text, e = self.run_it()
        self.assertIsNone(e); self.assertEqual((self.opened, self.charts_in(text), self.kept.exists()), ([False], 204, False))

    def test_final_once_and_then_they_are_like_the_others(self):
        text, e = self.run_it('--final')
        self.assertIsNone(e); self.assertEqual((self.opened, self.wrote, self.charts_in(text)), ([False, True], 2, 240))
        self.assertIn('tried on 36 of 12 songs set aside', text)
        self.assertIn(json.loads(self.kept.read_text())['said'], text)
        text, e = self.run_it('--final')
        self.assertIsInstance(e, SystemExit); self.assertIn('only honest once', str(e)); self.assertEqual((text, len(self.opened)), ('', 2))
        self.assertEqual(self.charts_in(self.run_it()[0]), 240)

    def test_final_opens_nothing_before_the_rest_is_known_to_work(self):
        text, e = self.run_it('--final', out=self.folder / 'no such folder/rating.json')
        self.assertIsInstance(e, OSError); self.assertEqual(self.opened, [False])
        self.kept.mkdir()   # what is to be kept cannot be written
        with mock.patch.object(train_rating, 'looked', lambda told: {}): text, e = self.run_it('--final')
        self.assertIsInstance(e, OSError); self.assertEqual(self.opened, [False, False]); self.assertNotIn('set aside:', text)

    def test_final_goes_on_where_it_stopped_and_does_not_look_again(self):
        self.fails = 'reading'
        text, e = self.run_it('--final')   # they could not be read: nothing was seen, so it starts again
        self.assertIsInstance(e, OSError); self.assertNotIn('set aside:', text)
        self.fails = 'the last training'
        text, e = self.run_it('--final')
        self.assertIsInstance(e, MemoryError); self.assertIn('set aside:', text)
        kept, self.fails = json.loads(self.kept.read_text()), ''
        with mock.patch.object(train_rating, 'predict', wraps=train_rating.predict) as predict:
            text, e = self.run_it('--final')
        self.assertIsNone(e); self.assertNotIn('set aside:', text); self.assertEqual(self.charts_in(text), 240)
        self.assertNotIn(36, [len(x.args[1]) for x in predict.call_args_list])
        self.assertEqual(json.loads(self.kept.read_text()), {**kept, 'written': True})
        self.assertIsInstance(self.run_it('--final')[1], SystemExit)

    def test_hands_that_were_kept_are_used_only_if_they_are_the_present_ones(self):
        (self.folder / 'perf').mkdir()
        path, kept = self.folder / 'x.c2s', self.folder / 'perf/x_3.pkl'
        save_c2s(chart(pairs(1, 2, 48)), path)
        hands = hashlib.sha256(b''.join((ROOT / f'tools/{f}.py').read_bytes() for f in ('fingers', 'hands', 'c2s'))).hexdigest()[:12]
        key = hands + hashlib.sha256(path.read_bytes()).hexdigest()[:12]
        with mock.patch.object(train_rating, 'HOME', self.folder):
            self.assertFalse(train_rating.played('x_3', path)[2])
            for this, same in ((key, True), ('0' * 12 + key[12:], False), (key[:12] + '0' * 12, False)):
                kept.write_bytes(pickle.dumps(this) + pickle.dumps(('chart', 'hands')))
                got = train_rating.played('x_3', path)
                self.assertEqual((got[2], got[0] == 'chart'), (same, same))


if __name__ == '__main__':
    unittest.main()
